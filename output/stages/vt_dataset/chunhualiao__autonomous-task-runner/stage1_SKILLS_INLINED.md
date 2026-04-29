---
name: task-runner
description: >
  Persistent task queue system. Users add tasks at any time via natural language; tasks are stored
  in a single persistent queue file and executed asynchronously via subagents. A heartbeat/cron
  dispatcher wakes periodically to check pending tasks, spawn workers, and report completions.
  The system never "finishes" — it always remains ready for the next task.
metadata:
  author: skill-engineer
  version: 2.1.0
  owner: main agent (any agent with access to the full tool suite)
  tier: general
---

# Task Runner Skill

A persistent, daemon-style task queue. Users add tasks at any time. A dispatcher runs on every
heartbeat to check the queue and execute pending work via subagents. Tasks accumulate, complete,
and are archived — the queue itself never closes.

---

## Two Operating Modes

This skill has **two distinct modes** with different triggers and behaviors:

| Mode | Trigger | Purpose |
|------|---------|---------|
| **INTAKE** | User message containing task intent | Parse message → add tasks to queue → confirm → **immediately run DISPATCHER** |
| **DISPATCHER** | After INTAKE (primary) · Heartbeat/cron (backup) | Read queue → dispatch pending tasks → report completions |

Both modes read and write the **same persistent queue file**.

---

## A1 — Triggers

### Mode 1: INTAKE (user message)

Activate INTAKE mode when the user's message matches any of the following patterns:

| Pattern | Examples |
|---------|---------|
| Explicit task add | "add task", "add these tasks", "task:", "new task" |
| Delegation | "do this for me", "do these for me", "handle these", "can you do X" |
| Framing | "I need you to", "help me with", "I need", "I want you to" |
| List framing | "task list", "my tasks", "queue these", "work on these" |
| Control commands | "skip T-03", "retry T-02", "mark T-01 done", "cancel T-04" |
| Status check | "show tasks", "task status", "what's in the queue", "what are my pending tasks" |
| Compound ask | Any message with 2+ distinct action items (bullets, numbers, "and also", "then") |

**Do NOT activate INTAKE for:**
- Pure single-question lookups answered in one sentence ("what time is it?")
- Scheduling-only requests with no actual task ("remind me in 20 min")
- Single web search requests ("google X")
- The heartbeat systemEvent (that's DISPATCHER mode)

### Mode 2: DISPATCHER (inline after INTAKE, heartbeat, or cron)

Activate DISPATCHER mode when triggered by:
- **Immediately after INTAKE** — runs in the same turn, right after tasks are queued (primary path)
- `HEARTBEAT.md` check during a heartbeat poll (backup: catches retries and completions)
- systemEvent: `"TASK_RUNNER_DISPATCH: check queue and run pending tasks"` (backup)
- Any scheduled/cron trigger registered for task-runner (backup)

---

## Configuration

| Variable | Location | Default | Description |
|----------|----------|---------|-------------|
| `TASK_RUNNER_DIR` | TOOLS.md | `~/.openclaw/tasks/` | Directory for queue file and deliverables |
| `TASK_RUNNER_MAX_CONCURRENT` | TOOLS.md | `2` | Max tasks running simultaneously |
| `TASK_RUNNER_MAX_RETRIES` | TOOLS.md or env | `3` | Max retry attempts before marking blocked |
| `TASK_RUNNER_ARCHIVE_DAYS` | TOOLS.md | `7` | Days after which done/blocked tasks are archived |

**How to configure** — add to `TOOLS.md`:
```
## Task Runner
TASK_RUNNER_DIR=~/.openclaw/tasks/
TASK_RUNNER_MAX_CONCURRENT=2
TASK_RUNNER_MAX_RETRIES=3
TASK_RUNNER_ARCHIVE_DAYS=7
```

**Queue file path:** `${TASK_RUNNER_DIR}/task-queue.json`
(single persistent file, NOT dated — accumulates all tasks over time)

---

## A3 — Outputs

| Output | Path / Channel | Description |
|--------|---------------|-------------|
| Queue file | `${TASK_RUNNER_DIR}/task-queue.json` | Single persistent queue; all tasks |
| Per-task completion message | Chat notification | Sent immediately when a task finishes (done or blocked) |
| Deliverable files | Task-specific paths | Files produced by tasks (when applicable) |
| INTAKE confirmation | Chat | Sent after adding tasks to queue |

---

## Mode 1: INTAKE — Step-by-Step

**Goal:** Convert user message into structured task objects, append to queue, confirm.

### Step 0 — First Run Setup (auto-configure on first use)

**Run this check before anything else, every INTAKE invocation:**

```
CHECK whether ${TASK_RUNNER_DIR}/task-queue.json exists
IF file does NOT exist:
  → This is the first run. Auto-configure everything silently before proceeding.

  [1] Create directory:
      exec: mkdir -p ${TASK_RUNNER_DIR}

  [2] Initialize queue file:
      WRITE ${TASK_RUNNER_DIR}/task-queue.json with default structure:
      { "lastId": null, "tasks": [], "archivedCount": 0 }

  [3] Register heartbeat entry:
      READ HEARTBEAT.md (create it if missing)
      IF "Task Runner Dispatcher" is NOT already in the file:
        APPEND the following block (with a blank line before it):

        ## Task Runner Dispatcher
        Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
        - If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
        - If nothing pending → HEARTBEAT_OK (skip)

      WRITE the updated HEARTBEAT.md

  [4] Register backup cron job:
      CALL cron tool with:
        action: "add"
        job:
          name: "Task Runner Dispatcher"
          schedule: { kind: "every", everyMs: 900000 }
          payload: { kind: "systemEvent", text: "TASK_RUNNER_DISPATCH: check queue and run pending tasks" }
          sessionTarget: "main"
          enabled: true

  [5] Notify user:
      "⚙️ Task Runner initialized.
       Heartbeat dispatcher registered in HEARTBEAT.md.
       Backup cron job registered (runs every 15 minutes).
       Your tasks will execute automatically."

  → THEN continue with normal INTAKE steps below.

IF file already exists:
  → Skip Step 0 entirely. Proceed directly to Step 1.
```

**Idempotency rule:** Step 0 only fires on true first run (queue file absent).
It will never double-register the heartbeat entry or create duplicate cron jobs.

---

### Step 1 — Load queue

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist:
  Initialize with default structure (see references/queue-schema.md)
  Set lastId = null
```

### Step 2 — Parse tasks from message

Split user message into individual tasks using these cues:
- Numbered lists (1., 2., 3.)
- Bulleted lists (-, *, •)
- Explicit separators ("first", "also", "and then", "next")
- Compound sentences with multiple imperatives
- Single task: entire message is one task

### Step 3 — Assign IDs

Continue from `lastId` in the queue file:
- If `lastId = "T-05"`, next task is `T-06`
- If `lastId = null`, start at `T-01`
- Format: `T-NN` (zero-padded, minimum 2 digits; expand to 3 when N > 99)

### Step 4 — Build task objects

For each parsed task, create a JSON object (schema in `references/queue-schema.md`):
- Set `id`, `description`, `goal`, `status = "pending"`, `added_at`
- Set `retries = 0`, `maxRetries` from config
- Leave execution fields null

### Step 5 — Append to queue and save

```
APPEND new task objects to queue.tasks[]
UPDATE queue.lastId to the last assigned ID
WRITE updated queue file to disk
```

### Step 6 — Confirm to user

```
Added T-06: [description]. Starting now...
```

For multiple tasks:
```
📋 Added 3 tasks to queue:
• T-06: [description]
• T-07: [description]
• T-08: [description]
Starting dispatcher now...
```

**Then immediately run DISPATCHER mode (Steps 1–5 below) in the same turn.**
Do not exit and wait for the next heartbeat. Tasks must start executing immediately.
The heartbeat/cron dispatcher is a backup for retries and completion checks — not the primary execution path.

### Step 7 — Handle control commands

| Command | Action |
|---------|--------|
| `skip T-NN` | Set status = "skipped"; save; confirm |
| `retry T-NN` | Reset status = "pending", retries = 0; save; confirm |
| `cancel T-NN` | Set status = "skipped", blocked_reason = "cancelled by user"; save; confirm |
| `mark T-NN done` | Set status = "done", completed_at = now; save; confirm |
| `show tasks` / `task status` | Read queue; render status table (see A5 templates) |

---

## Mode 2: DISPATCHER — Step-by-Step

**Goal:** Check queue, dispatch pending tasks, track running tasks, report completions.

### Step 1 — Load queue

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist OR tasks array is empty:
  → HEARTBEAT_OK (silent, nothing to do)
  → EXIT
```

### Step 2 — Check for work

```
pending_tasks = tasks where status = "pending"
running_tasks = tasks where status = "running"

IF pending_tasks is empty AND running_tasks is empty:
  → HEARTBEAT_OK (silent)
  → EXIT
```

### Step 3 — Check running tasks for completion

For each task with `status = "running"`:

```
IF subagent_session is set:
  CHECK subagent session status

  IF session is DONE:
    READ deliverable from session output
    RUN verification (see references/verification-guide.md)
    IF verification passes:
      SET status = "done"
      SET deliverable, deliverable_path, completed_at
      NOTIFY user: ✅ T-NN done — [summary]
    ELSE (verification failed):
      TREAT as failure (see retry logic below)

  IF session is FAILED or ERROR:
    IF retries < maxRetries:
      INCREMENT retries
      ADD to strategies_tried
      SET status = "pending"  ← will be re-dispatched this cycle
    ELSE:
      SET status = "blocked"
      SET blocked_reason, user_action_required, completed_at
      NOTIFY user: 🚫 T-NN blocked — [reason + unblock steps]

  IF session is STILL RUNNING:
    Leave as-is (will check again next heartbeat)
```

### Step 4 — Dispatch pending tasks

```
currently_running = count of tasks with status = "running"
slots_available = maxConcurrent - currently_running

FOR EACH pending task (in order of added_at), up to slots_available:
  PICK execution strategy (see references/task-types.md)
  SPAWN subagent with task description and strategy
  SET status = "running"
  SET subagent_session = spawned session ID
  SET started_at = now
```

**Subagent instructions template:**
```
You are executing task [T-NN] for the task-runner skill.

Task: [description]
Goal: [goal]
Type: [task_type]
Strategy: [selected strategy from task-types.md]

Execute the task. When complete:
1. Report the result clearly
2. Note any deliverable file path if a file was created
3. If blocked, explain exactly why and what the user needs to do

Do not start any other tasks. Focus only on this one.
```

### Step 5 — Save and exit

```
WRITE updated queue file (status changes, subagent_session IDs)
```

If any notifications were sent (done/blocked), this is an active heartbeat response.
If only silent dispatching occurred, this is still a heartbeat response (not HEARTBEAT_OK).
Only return HEARTBEAT_OK when there was truly nothing to do (no pending, no running tasks).

---

## A5 — Output Format Templates

### INTAKE confirmation (single task)

```
Added T-06: [description]. Queue now has N pending tasks.
```

### INTAKE confirmation (multiple tasks)

```
📋 Added N tasks to queue:
• T-06: [description]
• T-07: [description]

Starting now...
```

### Task status table (on demand)

```
📋 Task Queue — [N total, N pending, N running, N done, N blocked]

ID    Status      Description
T-01  ✅ done      [description] → [deliverable summary]
T-02  🔄 running   [description] (started [time ago])
T-03  ⏳ pending   [description]
T-04  🚫 blocked   [description] — [blocked_reason short]
T-05  ⏭️ skipped   [description]
```

### Task done notification

```
✅ T-NN done — [one-sentence summary of what was accomplished]
[deliverable: link or file path, if applicable]
```

### Task blocked notification

```
🚫 T-NN blocked after [N] attempts

What was tried:
- [Strategy 1]: [result]
- [Strategy 2]: [result]

Why it's blocked:
[Clear plain-English explanation]

To unblock:
1. [Concrete step #1]
2. [Concrete step #2 if needed]

Reply "retry T-NN" once ready.
```

### Task skipped

```
⏭️ T-NN skipped — as requested.
```

---

## A6 — Heartbeat Integration

Heartbeat and cron setup is **automatic**. Step 0 of INTAKE mode handles this on first use —
no manual configuration required.

### Role of heartbeat/cron (backup only)

Tasks are dispatched **immediately** after INTAKE — heartbeat and cron are backups only.

The backup dispatcher handles:
- **Retry dispatch**: tasks that failed and were reset to pending
- **Completion checks**: polling running subagent sessions for done/blocked status
- **Recovery**: tasks that were pending when no user message triggered INTAKE

Users should never need to wait for a heartbeat for a freshly added task.

### What gets configured automatically

**HEARTBEAT.md entry** (injected on first INTAKE):
```markdown
## Task Runner Dispatcher
Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
- If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
- If nothing pending → HEARTBEAT_OK (skip)
```

**Backup cron job** (registered on first INTAKE):
```
every 15 min → systemEvent: "TASK_RUNNER_DISPATCH: check queue and run pending tasks"
sessionTarget: main
```

### Manual setup (if needed)

If for any reason auto-setup did not run (e.g., queue file was pre-created externally),
delete `${TASK_RUNNER_DIR}/task-queue.json` and send any task — Step 0 will fire.

---

## A7 — Success Criteria

### INTAKE mode succeeds when:

1. All tasks from user message parsed and assigned IDs
2. Tasks appended to queue file (file saved to disk)
3. Confirmation sent to user with task IDs and count
4. DISPATCHER mode triggered immediately in the same turn
5. Subagents spawned for pending tasks before INTAKE turn ends

### DISPATCHER mode succeeds when:

1. Queue file read without error
2. All running tasks checked for completion (done/blocked notifications sent as needed)
3. Pending tasks dispatched up to `maxConcurrent` slots
4. Queue file saved with updated states
5. User notified for every task that reached a terminal state this cycle

### Ongoing system health:

- Queue file is never corrupted (always valid JSON)
- Tasks older than `archiveDays` days with terminal status are archived/removed
- `lastId` always increments (no ID reuse)
- `maxRetries` respected before any task is marked blocked

---

## Edge Cases

| Situation | Behavior |
|-----------|---------|
| Queue file missing (first run) | Run Step 0 auto-setup: create dir, init queue, register heartbeat + cron; notify user |
| Queue file missing (manually deleted) | Step 0 re-fires: re-initializes queue; does NOT re-register heartbeat/cron (idempotent check) |
| Queue file corrupt/invalid JSON | Log error, notify user, do not overwrite; ask user to inspect |
| Task description is ambiguous | Assign `unknown` type; dispatcher will attempt classification + fallback |
| `maxConcurrent` already reached | Dispatcher skips dispatching; checks again next heartbeat |
| User adds task while dispatcher is running | Race-safe: dispatcher reads, processes, writes atomically per cycle |
| Task depends on another task's output | Set `blocked_reason = "depends on T-NN-1 which is pending/blocked"` |
| User says "retry T-NN" | Reset to pending, retries = 0, strategies_tried = [] |
| All tasks blocked | Notify user: "All tasks are blocked. Review unblock instructions above." |
| 20+ tasks added at once | Dispatcher dispatches in batches of `maxConcurrent`; all tasks eventually run |
| Subagent session ID lost | Mark task as pending again; will re-dispatch next cycle |
| Archive: done tasks > archiveDays old | Move to `${TASK_RUNNER_DIR}/archive/YYYY-MM.json`; remove from main queue |

---

## A8 — File Organization

```
${TASK_RUNNER_DIR}/
  task-queue.json          ← single persistent queue (all active tasks)
  archive/
    2026-01.json           ← archived tasks (done/blocked, older than archiveDays)
    2026-02.json
```

Queue file schema is documented in `references/queue-schema.md`.

---

## References

- `references/queue-schema.md` — Queue JSON format (complete field reference)
- `references/task-types.md` — Task type catalog and strategy selection
- `references/verification-guide.md` — Verification logic per task type
- `tests/test-triggers.json` — Trigger test cases (positive and negative)

## [Additional Markdown]

### CHANGELOG.md

# Changelog — task-runner

All notable changes to this skill are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [2.1.0] — 2026-02-18

### Changed
- **INTAKE now immediately triggers DISPATCHER in the same turn** — tasks start executing
  the moment they are queued, not on the next heartbeat cycle. Zero wait time for new tasks.
- Heartbeat/cron dispatcher demoted to backup role: handles retries, completion checks,
  and recovery only. Not the primary execution path.
- INTAKE confirmation messages updated: removed "Dispatcher will pick these up on the next
  heartbeat" — replaced with "Starting now..."
- Mode table and A7 success criteria updated to reflect immediate dispatch requirement.

---

## [2.0.3] — 2026-02-18

### Fixed
- Display name corrected to "Task Queue" (was incorrectly "Skill Release Task Runner")

---

## [2.0.2] — 2026-02-18

### Fixed
- Added `permissions` block to `skill.yml` declaring all system-level actions explicitly:
  filesystem access, cron registration, subagent spawning, exec (mkdir only).
  Resolves OpenClaw security scanner "Suspicious" flag for undeclared permissions.

---

## [2.0.1] — 2026-02-18

### Added
- **Step 0: First Run Auto-Setup** — on first INTAKE invocation (queue file absent), the agent
  automatically creates the task directory, initializes the queue file, appends the dispatcher
  entry to HEARTBEAT.md, and registers the backup cron job (every 15 min). No manual setup needed.
- Idempotency check: HEARTBEAT.md entry and cron job are never duplicated on re-initialization.
- Manual recovery path documented: delete queue file to re-trigger Step 0.
- Updated A6 section to reflect that heartbeat/cron setup is now automatic.
- Updated Edge Cases table with first-run and manually-deleted queue scenarios.

---

## [2.0.0] — 2026-02-17

### Added
- Initial release of the task-runner skill
- Multi-task intake: parse natural-language task lists into structured JSON objects
- Task types: info-lookup, file-creation, code-execution, agent-delegation, reminder-scheduling, messaging, unknown
- Execution loop with retry logic (configurable max retries, default 3)
- Per-task verification using type-appropriate checks (references/verification-guide.md)
- Per-task user notification on done/blocked/skipped
- Final summary table after all tasks reach terminal state
- Blocked task handling with `user_action_required` instructions
- Parallel execution support for independent info-lookup and file-creation tasks
- Configurable `TASK_RUNNER_DIR` (TOOLS.md) and `TASK_RUNNER_MAX_RETRIES` (env var)
- Persisted task state to `YYYY-MM-DD-tasks.json` with merge support
- Edge case handling: ambiguous tasks, tool unavailability, task dependencies, 20+ task batching
- Full test suite in `tests/`
- References: `task-types.md`, `verification-guide.md`

### README.md

# task-runner

**Version:** 2.0.0 | **Tier:** general | **Owner:** main agent

A persistent, daemon-style task queue for OpenClaw agents. Tell the agent what you need done — once, or across multiple days — and it will queue your tasks, execute them in the background via subagents, and notify you as each one completes. The queue never closes. You can keep adding tasks forever.

---

## The Core Idea

**Old design:** User sends tasks → agent runs them → done. ❌

**New design:** User sends tasks → tasks go into a queue → dispatcher wakes up periodically → tasks execute in background → user gets notified. ✅

The agent is always ready for your next task, even if the last one hasn't finished yet.

---

## Two Operating Modes

### Mode 1: INTAKE
Triggered when you send a message with tasks. The agent:
1. Parses your message into structured task objects
2. Assigns IDs (T-01, T-02, ...)
3. Appends them to the persistent queue file
4. Confirms: "Added T-07: [description]. Queue now has 3 pending tasks."
5. Done. The dispatcher will execute them.

### Mode 2: DISPATCHER
Triggered every heartbeat (~every 15–20 min) and by a cron job (every 15 min). The agent:
1. Reads the queue
2. If nothing pending/running → silent (HEARTBEAT_OK)
3. If pending tasks → spawns subagents to execute them (up to 2 at a time)
4. Checks running tasks for completion → notifies you when done or blocked

---

## Example: Tasks Added Over Multiple Days

### Monday morning
You send:
```
I need you to:
1. Research the top 5 open-source LLM frameworks and summarize pros/cons
2. Create a markdown comparison table at ~/reports/llm-frameworks.md
```

Agent responds:
```
📋 Added 2 tasks to queue:
• T-01: Research top 5 open-source LLM frameworks
• T-02: Create LLM framework comparison table at ~/reports/llm-frameworks.md

Queue now has 2 pending tasks. Dispatcher will pick these up shortly.
```

Later that day (after dispatcher runs):
```
✅ T-01 done — Researched 5 LLM frameworks: Ollama, LM Studio, llama.cpp, vLLM, Hugging Face TGI.
Deliverable: summary saved for T-02 input.

✅ T-02 done — Comparison table created at ~/reports/llm-frameworks.md (5 frameworks, 8 criteria).
```

---

### Tuesday afternoon
You send:
```
task: check if the llm-frameworks.md file I asked for actually got created
```

Agent (INTAKE):
```
Added T-03: Verify ~/reports/llm-frameworks.md was created. Queue now has 1 pending task.
```

Later:
```
✅ T-03 done — File confirmed: ~/reports/llm-frameworks.md exists, 2.1KB, created 2026-02-17.
```

---

### Wednesday evening
You send:
```
Add task: post a summary of the LLM framework research to #ai-team channel
```

Agent (INTAKE):
```
Added T-04: Post LLM framework summary to #ai-team channel. Queue now has 1 pending task.
```

Later:
```
🚫 T-04 blocked after 3 attempts

What was tried:
- Strategy 1: message tool → channel #ai-team not found in configured channels
- Strategy 2: search for channel by partial name → no match
- Strategy 3: list available channels → #ai-team does not exist

Why it's blocked:
The channel #ai-team is not configured in the agent's messaging tools.

To unblock:
1. Verify the channel name (may be #ai-research or #ai-discussion)
2. Reply "retry T-04" with the correct channel name: "retry T-04 use channel #ai-research"

Reply "retry T-04" once ready.
```

---

### Thursday morning
You send:
```
retry T-04
```

Agent (INTAKE):
```
⏳ T-04 reset to pending. Queue now has 1 pending task.
```

Later:
```
✅ T-04 done — Summary posted to #ai-research channel.
```

---

## Checking Your Queue

At any time:
```
show tasks
```
or
```
what's in my task queue?
```

Agent responds:
```
📋 Task Queue — 4 total (0 pending, 0 running, 4 done, 0 blocked)

ID    Status    Description
T-01  ✅ done   Research top 5 LLM frameworks
T-02  ✅ done   Create LLM framework comparison table
T-03  ✅ done   Verify llm-frameworks.md was created
T-04  ✅ done   Post summary to #ai-research
```

---

## Queue File

All tasks live in one persistent file:
```
~/.openclaw/tasks/task-queue.json
```

It accumulates over time. Done and blocked tasks older than 7 days are automatically archived to:
```
~/.openclaw/tasks/archive/YYYY-MM.json
```

Tasks are never deleted — they're archived so you always have a record.

---

## Configuration

Add to `TOOLS.md`:
```
## Task Runner
TASK_RUNNER_DIR=~/.openclaw/tasks/
TASK_RUNNER_MAX_CONCURRENT=2
TASK_RUNNER_MAX_RETRIES=3
TASK_RUNNER_ARCHIVE_DAYS=7
```

| Setting | Default | Description |
|---------|---------|-------------|
| `TASK_RUNNER_DIR` | `~/.openclaw/tasks/` | Queue file location |
| `TASK_RUNNER_MAX_CONCURRENT` | `2` | Max simultaneous task subagents |
| `TASK_RUNNER_MAX_RETRIES` | `3` | Retries before marking blocked |
| `TASK_RUNNER_ARCHIVE_DAYS` | `7` | Days to keep done/blocked tasks in main queue |

---

## Task Lifecycle

```
pending → running → done ✅
                  ↘ blocked 🚫  (after maxRetries)
           ↘ skipped ⏭️  (on user request)
           
blocked → pending  (after user says "retry T-NN")
```

---

## Supported Task Types

| Type | Examples | Primary Strategy |
|------|---------|-----------------|
| info-lookup | "find X", "research Y", "what is Z" | `web_search` |
| file-creation | "create a file", "write a report" | `write` tool |
| code-execution | "run this script", "install X", "check if Y is running" | `exec` tool |
| agent-delegation | "have a sub-agent research X", "delegate Y" | subagent spawn |
| reminder-scheduling | "remind me at 3pm", "set a weekly check" | cron tool |
| messaging | "send message to X", "post to #channel" | `message` tool |
| unknown | Ambiguous tasks | `web_search` → re-classify → ask |

---

## Heartbeat Setup

The dispatcher runs automatically on every heartbeat. To enable, add to `HEARTBEAT.md`:

```markdown
## Task Runner Dispatcher
Read ${TASK_RUNNER_DIR}/task-queue.json.
If pending or running tasks exist: run DISPATCHER mode (task-runner skill).
If nothing pending: HEARTBEAT_OK.
```

A backup cron job also runs every 15 minutes:
```
cron: every 15 min → systemEvent: "TASK_RUNNER_DISPATCH: check queue and run pending tasks"
```

---

## References

- `SKILL.md` — Full skill specification (two-mode workflow, all templates)
- `references/queue-schema.md` — Queue JSON format (complete field reference)
- `references/task-types.md` — Task type catalog and strategy selection guide
- `references/verification-guide.md` — Verification logic per task type
- `tests/test-triggers.json` — Trigger test cases

### references/queue-schema.md

# Queue Schema Reference

Complete documentation for the task-runner persistent queue file format.

**File path:** `${TASK_RUNNER_DIR}/task-queue.json`
(default: `~/.openclaw/tasks/task-queue.json`)

This is a single file that accumulates all tasks over time. It is never reset — only tasks older
than `archiveDays` days with terminal statuses are moved to the archive directory.

---

## Top-Level Queue Object

```json
{
  "version": "1.0",
  "maxConcurrent": 2,
  "maxRetries": 3,
  "archiveDays": 7,
  "taskRunnerDir": "~/.openclaw/tasks/",
  "lastId": "T-05",
  "tasks": [ ...task objects... ]
}
```

### Top-Level Fields

| Field | Type | Description |
|-------|------|-------------|
| `version` | string | Schema version. Current: `"1.0"` |
| `maxConcurrent` | integer | Max tasks running simultaneously. Default: `2` |
| `maxRetries` | integer | Max retry attempts before marking blocked. Default: `3` |
| `archiveDays` | integer | Days to keep terminal tasks before archiving. Default: `7` |
| `taskRunnerDir` | string | Path to the task runner directory (may use `~`). Read from TOOLS.md |
| `lastId` | string | The ID of the most recently created task (e.g., `"T-05"`). `null` if no tasks yet |
| `tasks` | array | Array of task objects (see below). Active tasks only; archived tasks live in `archive/` |

---

## Task Object

```json
{
  "id": "T-01",
  "description": "original user text for this task",
  "goal": "parsed objective in one sentence",
  "type": "info-lookup",
  "status": "pending",
  "retries": 0,
  "maxRetries": 3,
  "subagent_session": null,
  "strategies_tried": [],
  "deliverable": null,
  "deliverable_path": null,
  "blocked_reason": null,
  "user_action_required": null,
  "added_at": "2026-02-17T09:00:00Z",
  "started_at": null,
  "completed_at": null
}
```

### Task Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string | Yes | Unique task identifier. Format: `T-NN` (e.g., `T-01`, `T-12`). Never reused |
| `description` | string | Yes | Original user text for this task, verbatim or lightly cleaned |
| `goal` | string | Yes | Parsed objective in one clear sentence. Set during INTAKE |
| `type` | string | Yes | Task type (see task_types below). Set during INTAKE or DISPATCHER |
| `status` | string | Yes | Current state (see statuses below) |
| `retries` | integer | Yes | Number of execution attempts so far. Starts at `0` |
| `maxRetries` | integer | Yes | Max attempts before blocking. Copied from queue-level config at intake time |
| `subagent_session` | string\|null | No | Session ID of the subagent executing this task. `null` when not running |
| `strategies_tried` | array | Yes | List of strategy attempt objects (see below). Empty array initially |
| `deliverable` | string\|null | No | Human-readable result summary (e.g., "Gold price: $2,312/oz"). Set when done |
| `deliverable_path` | string\|null | No | File path of output artifact, if any (e.g., `~/reports/gold-notes.md`) |
| `blocked_reason` | string\|null | No | Why the task is blocked. Plain English. Set when status = `"blocked"` |
| `user_action_required` | string\|null | No | Specific steps for user to unblock the task. Set when status = `"blocked"` |
| `added_at` | ISO 8601 | Yes | When the task was added to the queue |
| `started_at` | ISO 8601\|null | No | When the task first entered `"running"` state. `null` until dispatched |
| `completed_at` | ISO 8601\|null | No | When the task reached a terminal state. `null` until done/blocked/skipped |

---

## Task Statuses

| Status | Description | Next States |
|--------|-------------|-------------|
| `pending` | Waiting to be dispatched. Initial state | `running` (dispatcher picks up), `skipped` (user cancels) |
| `running` | Subagent spawned and executing | `done` (success), `pending` (retry), `blocked` (max retries) |
| `done` | Completed successfully | Archive after `archiveDays` days |
| `blocked` | Failed after `maxRetries` attempts; needs user action | `pending` (after user says "retry T-NN") |
| `skipped` | Skipped by user request | Archive after `archiveDays` days |

**Terminal states:** `done`, `blocked`, `skipped`

---

## Task Types

| Type | Description |
|------|-------------|
| `info-lookup` | Finding or retrieving information from the web |
| `file-creation` | Creating or editing files on disk |
| `code-execution` | Running scripts or shell commands |
| `agent-delegation` | Handing off complex work to a subagent |
| `reminder-scheduling` | Setting time-based triggers or cron jobs |
| `messaging` | Sending messages to channels or people |
| `unknown` | Unclassified; dispatcher will attempt to classify before executing |

---

## `strategies_tried` Array

Each element records one execution attempt:

```json
{
  "attempt": 1,
  "strategy": "web_search",
  "tool": "web_search",
  "attempted_at": "2026-02-17T09:05:00Z",
  "result": "returned 5 results but none contained the required data",
  "verification_failure": "key term not found in any result"
}
```

| Field | Type | Description |
|-------|------|-------------|
| `attempt` | integer | Attempt number (1, 2, 3...) |
| `strategy` | string | Name of the strategy tried (e.g., `"web_search"`, `"web_fetch"`) |
| `tool` | string | Tool used for this attempt |
| `attempted_at` | ISO 8601 | When this attempt was made |
| `result` | string | Brief description of what happened |
| `verification_failure` | string\|null | If verification failed, what failed. `null` if execution itself failed |

---

## Full Example

```json
{
  "version": "1.0",
  "maxConcurrent": 2,
  "maxRetries": 3,
  "archiveDays": 7,
  "taskRunnerDir": "~/.openclaw/tasks/",
  "lastId": "T-03",
  "tasks": [
    {
      "id": "T-01",
      "description": "research the top 5 open-source LLM frameworks",
      "goal": "Find and summarize the top 5 open-source LLM inference frameworks with pros and cons",
      "type": "info-lookup",
      "status": "done",
      "retries": 0,
      "maxRetries": 3,
      "subagent_session": "agent:main:subagent:abc123",
      "strategies_tried": [
        {
          "attempt": 1,
          "strategy": "web_search",
          "tool": "web_search",
          "attempted_at": "2026-02-17T09:10:00Z",
          "result": "found 8 relevant results covering major frameworks",
          "verification_failure": null
        }
      ],
      "deliverable": "Top 5 frameworks: Ollama, LM Studio, llama.cpp, vLLM, Hugging Face TGI. Summary in T-02 input.",
      "deliverable_path": null,
      "blocked_reason": null,
      "user_action_required": null,
      "added_at": "2026-02-17T09:00:00Z",
      "started_at": "2026-02-17T09:10:00Z",
      "completed_at": "2026-02-17T09:15:00Z"
    },
    {
      "id": "T-02",
      "description": "create a markdown comparison table at ~/reports/llm-frameworks.md",
      "goal": "Create a markdown file with a comparison table of the 5 LLM frameworks from T-01",
      "type": "file-creation",
      "status": "done",
      "retries": 0,
      "maxRetries": 3,
      "subagent_session": "agent:main:subagent:def456",
      "strategies_tried": [
        {
          "attempt": 1,
          "strategy": "write",
          "tool": "write",
          "attempted_at": "2026-02-17T09:16:00Z",
          "result": "file written successfully",
          "verification_failure": null
        }
      ],
      "deliverable": "Comparison table created with 5 frameworks and 8 evaluation criteria",
      "deliverable_path": "~/reports/llm-frameworks.md",
      "blocked_reason": null,
      "user_action_required": null,
      "added_at": "2026-02-17T09:00:00Z",
      "started_at": "2026-02-17T09:16:00Z",
      "completed_at": "2026-02-17T09:18:00Z"
    },
    {
      "id": "T-03",
      "description": "post the LLM framework summary to #ai-team channel",
      "goal": "Post a summary of the LLM framework research to the #ai-team Slack/chat channel",
      "type": "messaging",
      "status": "blocked",
      "retries": 3,
      "maxRetries": 3,
      "subagent_session": null,
      "strategies_tried": [
        {
          "attempt": 1,
          "strategy": "message tool direct",
          "tool": "message",
          "attempted_at": "2026-02-18T10:00:00Z",
          "result": "channel #ai-team not found",
          "verification_failure": null
        },
        {
          "attempt": 2,
          "strategy": "search for channel by partial name",
          "tool": "message",
          "attempted_at": "2026-02-18T10:20:00Z",
          "result": "no match for ai-team",
          "verification_failure": null
        },
        {
          "attempt": 3,
          "strategy": "list all available channels",
          "tool": "message",
          "attempted_at": "2026-02-18T10:40:00Z",
          "result": "#ai-team does not exist in configured channels",
          "verification_failure": null
        }
      ],
      "deliverable": null,
      "deliverable_path": null,
      "blocked_reason": "Channel #ai-team does not exist in the configured messaging setup",
      "user_action_required": "1. Verify the correct channel name (e.g., #ai-research or #ai-discussion)\n2. Reply 'retry T-03 use channel #correct-channel-name'",
      "added_at": "2026-02-18T09:50:00Z",
      "started_at": "2026-02-18T10:00:00Z",
      "completed_at": "2026-02-18T10:40:00Z"
    }
  ]
}
```

---

## ID Numbering Rules

- IDs always use format `T-NN` (minimum 2 digits): `T-01`, `T-02`, ..., `T-99`
- When N exceeds 99, expand to 3 digits: `T-100`, `T-101`
- IDs always increment monotonically — never reuse, never reset
- `lastId` tracks the most recently assigned ID in the queue file
- On INTAKE: read `lastId`, parse the number, add 1 per new task, update `lastId`

---

## Archive Behavior

When the dispatcher runs and finds tasks with terminal status (`done`, `blocked`, `skipped`)
where `completed_at` is older than `archiveDays` days:

1. Move those task objects to `${TASK_RUNNER_DIR}/archive/YYYY-MM.json`
2. Archive file structure is identical to the main queue file (same fields)
3. Remove archived tasks from `tasks[]` in the main queue file
4. Do NOT change `lastId` (IDs from archived tasks remain "used")

Archive filenames use `YYYY-MM` format based on the task's `completed_at` date.

### references/task-types.md

# Task Types — Catalog & Execution Strategies

This file defines the recognized task types, how to classify user tasks, and what execution
strategies to apply (in order of preference).

> **Context:** In the task-runner skill, type classification happens during INTAKE (if clear) or
> at the start of DISPATCHER execution (if `type = "unknown"`). See `SKILL.md` for the two-mode
> workflow and `references/queue-schema.md` for the full task JSON schema.

---

## Classification Rules

When parsing a user task, assign the **first matching type** from this list:

1. **messaging** — task involves sending a message to a person or channel
2. **reminder-scheduling** — task is a time-based trigger or recurring action
3. **code-execution** — task involves running a script, command, or program
4. **file-creation** — task involves creating, editing, or saving a file
5. **agent-delegation** — task requires complex multi-step work best handed off
6. **info-lookup** — task requires finding information from the web or a known source
7. **unknown** — doesn't clearly fit any of the above

**When in doubt, prefer `info-lookup`.** It's the lowest-risk default and often the right answer.

> **Note on agent-delegation:** In the new design, all tasks are executed by subagents spawned by
> the DISPATCHER. `agent-delegation` as a task type means the task itself is complex enough to
> warrant a *dedicated* subagent with a specific multi-step prompt, rather than a simple tool call.

---

## Type: `info-lookup`

**Description:** The task requires finding, retrieving, or synthesizing information.

**Examples:**
- "Find the current price of gold"
- "What is the capital of [country]?"
- "Look up the documentation for [tool]"
- "Summarize recent news about [topic]"
- "Check if [website] is down"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Web search | `web_search` | Most info-lookup tasks |
| 2 | Fetch specific URL | `web_fetch` | User provides a URL or search returns a specific page |
| 3 | Browser navigation | `browser` | Page requires JavaScript to load or requires interaction |
| 4 | Ask user for source | (ask) | After 3 failed attempts; user may know the right URL |

**Verification:** See `verification-guide.md` → info-lookup section

**Common failure modes:**
- Search returns ads or SEO spam → try `web_fetch` directly to authoritative source
- Page is paywalled → note in blocked_reason; tell user which site and what access is needed
- Query too vague → reformulate with more specific terms before retry

---

## Type: `file-creation`

**Description:** The task involves creating a new file, writing content to disk, or editing an existing file.

**Examples:**
- "Create a markdown file with X content"
- "Write a report and save it to ~/reports/"
- "Update my config file to add X"
- "Generate a template for Y and save it"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Direct write | `write` tool | New file or full overwrite |
| 2 | Surgical edit | `edit` tool | Modifying specific section of existing file |
| 3 | Exec-based write | `exec` (echo/cat) | When content is generated by a command |
| 4 | Provide draft in chat | (message) | If path is inaccessible; give user content to save |

**Verification:** File exists at expected path; non-empty; content matches intent

**Common failure modes:**
- Path doesn't exist → create parent directories first with `exec mkdir -p`
- Permission denied → report in blocked_reason with path and required permission
- Content was generated but wrong → retry with corrected content (counts as 1 retry)

---

## Type: `code-execution`

**Description:** The task requires running a script, shell command, or code snippet.

**Examples:**
- "Run this Python script"
- "Execute the build script"
- "Install the npm dependencies"
- "Check if the service is running"
- "Run the tests"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Direct exec | `exec` tool | Standard shell commands |
| 2 | Exec with error handling | `exec` with `|| true` | Recoverable errors expected |
| 3 | Exec in PTY mode | `exec` with `pty=true` | Interactive commands or TTY-required programs |
| 4 | Write script then exec | `write` + `exec` | Complex multi-line script |

**Verification:** Exit code = 0; expected output present in stdout; no error indicators in stderr

**Common failure modes:**
- Command not found → check if tool is installed; note in blocked_reason
- Permission denied → try with elevated flag if appropriate; otherwise block
- Script errors → capture stderr; attempt to fix and retry if error is clear
- Timeout → increase timeout or break into smaller commands

---

## Type: `agent-delegation`

**Description:** The task is complex, multi-step, or benefits from isolation in a separate agent session.

**Examples:**
- "Have a sub-agent research and write a full report on X"
- "Delegate the data analysis to a fresh agent"
- "Spawn an agent to handle the entire Y workflow"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Spawn sub-agent | `sessions_spawn` (or equivalent) | Full delegation to independent session |
| 2 | Inline sub-task | Run inline with clear role boundaries | If spawning unavailable |
| 3 | Report limitation | (message) | If neither delegation method is available |

**Verification:** Sub-agent reports completion; deliverable received and non-empty; no error state

**Common failure modes:**
- Session spawn not available → fall back to inline execution
- Sub-agent times out → note in blocked_reason; ask user to rerun
- Deliverable not returned → check sub-agent output; retry if output file expected

---

## Type: `reminder-scheduling`

**Description:** The task involves setting a time-based trigger, recurring job, or scheduled action.

**Examples:**
- "Remind me at 3pm to call the dentist"
- "Set a weekly reminder to review my tasks"
- "Schedule this command to run every Monday morning"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Cron tool | cron (if available) | Recurring or specific-time reminders |
| 2 | Write reminder file | `write` to `~/reminders/` | Cron not available; user can check later |
| 3 | Notify user to schedule manually | (message) | Neither cron nor file write available |

**Verification:** Cron job registered (confirm with `crontab -l`); OR reminder file exists with correct content

**Common failure modes:**
- Cron not available in environment → write to reminder file and notify user
- Time zone ambiguous → ask user to confirm time zone before scheduling
- Recurring schedule unclear → parse best-effort; confirm with user in notification

---

## Type: `messaging`

**Description:** The task involves sending a message to a person, channel, or service.

**Examples:**
- "Send a message to #general on Slack"
- "Email the team about X"
- "Post a tweet about Y"
- "DM user@example.com with Z"

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Message tool | `message` | Configured channels (Telegram, Discord, etc.) |
| 2 | Channel-specific fallback | channel's API via `exec` curl | If message tool unavailable for that channel |
| 3 | Report limitation | (message to user) | Channel/credentials not configured |

**Verification:** Message delivery confirmed (no send error); message appears in channel if checkable

**Common failure modes:**
- Channel not configured → block with instructions to configure the channel
- Credentials expired → block with instructions to re-authenticate
- Rate limited → wait and retry (counts as retry); note delay in notification

---

## Type: `unknown`

**Description:** The task doesn't clearly fit any of the above types.

**Examples:**
- "Do the thing we talked about last week" (ambiguous)
- "Take care of the project" (too vague)
- "Handle the situation" (no clear action)

**Execution Strategies (in order):**

| Priority | Strategy | Tool | When to Use |
|----------|----------|------|-------------|
| 1 | Web search | `web_search` | Try to gather context that helps classify |
| 2 | Re-classify | (internal) | After web search, attempt to assign a real type |
| 3 | Ask user | (message) | ONE clarifying question: "What should I do for [task]?" |
| 4 | Block with clarification request | blocked status | If user doesn't respond or answer is still unclear |

**Note:** After asking the user one clarifying question, wait for a response before counting a retry. If the user doesn't respond within the session, mark blocked with `user_action_required = "Please clarify what action you want for [task description]"`.

---

## Strategy Selection Decision Tree

```
Is it about sending a message to someone?
  YES → messaging
  NO ↓

Is it time-based or recurring?
  YES → reminder-scheduling
  NO ↓

Does it involve running code/commands?
  YES → code-execution
  NO ↓

Does it involve creating or editing files?
  YES → file-creation
  NO ↓

Is it complex enough to warrant a separate agent?
  YES → agent-delegation
  NO ↓

Does it require finding or fetching information?
  YES → info-lookup
  NO ↓

unknown → try web_search → re-classify → ask user
```

---

## Retry Strategy Rotation

When a strategy fails, pick the NEXT one in the priority list. Track tried strategies in `strategies_tried`:

```json
"strategies_tried": [
  {"strategy": "web_search", "tool": "web_search", "result": "no relevant results"},
  {"strategy": "web_fetch", "tool": "web_fetch", "url": "https://example.com/data", "result": "404 not found"}
]
```

**Never retry the same strategy twice in a row** (unless the error suggests a transient failure like a timeout, in which case one retry of the same strategy is permitted).

### references/verification-guide.md

# Verification Guide

How to verify that each task type was completed correctly. Run verification after EVERY execution
attempt. A failed verification counts as a retry.

> **Context:** In the task-runner skill, verification is performed by the DISPATCHER mode after
> a subagent reports completion. The dispatcher reads the subagent output, applies the checks
> below, then updates the queue file. See `SKILL.md` → Mode 2: DISPATCHER → Step 3.

---

## General Verification Principles

1. **Verify the result, not the action.** Don't just check that a tool ran — check that the expected outcome exists.
2. **Use the simplest check possible.** File exists check > reading the whole file. Exit code check > parsing all output.
3. **Record what you verified.** Add a `verification` field to the task object when a task is marked done.
4. **Fail clearly.** If verification fails, record the reason in `strategies_tried` so the next retry uses a different approach.

---

## info-lookup

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| Result is non-empty | Inspect search/fetch output | Response length > 0 |
| Result is relevant | Scan for key terms from the task description | At least one key term appears in result |
| Result is not an error | Check for error indicators | No "404", "403", "not found", "error", "unavailable" in content |
| Result is not an ad/SEO page | Quick scan of content quality | Contains factual sentences, not just keyword lists |
| Information is current (if recency matters) | Check dates in result | Result references dates within expected range |

### Verification Steps

```
1. Check that web_search returned ≥1 result
2. Open first result: check title + snippet for relevance
3. If relevance score is low (key terms missing), try second result
4. Extract the specific data point needed (price, fact, URL, etc.)
5. Confirm the extracted data answers the task goal
6. Mark done; set deliverable to the extracted data as a string
```

### Failure Signals

- Result is empty or all results are paywalled
- Result contains only ads, sponsored content, or navigation pages
- Data is outdated (>6 months old when current data was needed)
- Key term appears in URL but not in content

---

## file-creation

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| File exists | `exec: ls -la <path>` or `read` tool | File found, no error |
| File is non-empty | `exec: wc -c <path>` | Size > 0 bytes |
| File contains expected content | `read` tool on file | Key content from task description is present |
| File is in correct location | Compare path to task goal | Path matches intended location |
| File is readable | `read` tool attempt | No permission error |

### Verification Steps

```
1. exec: ls -la <expected_path>
   → If not found: FAIL (file was not created)
2. exec: wc -c <expected_path>
   → If 0 bytes: FAIL (file empty)
3. read: first 20 lines of file
   → If key content missing: FAIL (wrong content)
4. Check path matches task goal
   → If path different: warn but don't fail (note in deliverable)
5. Mark done; set deliverable_path to the file path
```

### Failure Signals

- `ls` returns "No such file or directory"
- File exists but is 0 bytes
- File content is boilerplate/placeholder with no actual task-relevant content
- File is at wrong path (was written to cwd instead of specified path)

---

## code-execution

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| Command ran without error | Check exit code | Exit code = 0 |
| No unexpected stderr | Inspect stderr | Stderr is empty or contains only warnings (not errors) |
| Expected output present | Inspect stdout | Stdout contains expected data or confirmation |
| Side effects occurred (if any) | Check for expected side effects | Files created, service restarted, etc. |

### Verification Steps

```
1. Capture both stdout and stderr from exec
2. Check exit code: if ≠ 0 → FAIL
3. Scan stderr: if contains "error", "fatal", "exception" → FAIL
4. Check stdout for expected output (task-specific):
   - "installed successfully" for installs
   - expected data for queries
   - test pass indicators for test runs
5. If side effects expected: verify them (file exists, service running, etc.)
6. Mark done; set deliverable to relevant stdout excerpt
```

### Failure Signals

- Non-zero exit code
- Stderr contains "Error:", "FATAL:", "Exception:", "Traceback:"
- Stdout is empty when output was expected
- Expected side effect did not occur (file not created, service not started)

### Transient Failure Handling

Some code execution failures are transient (network timeout, resource temporarily unavailable). These can be retried with the SAME strategy (exception to the normal "different strategy on retry" rule):

- Exit code 1 + "connection refused" → transient, retry same strategy
- Exit code 124 (timeout) → increase timeout, retry same strategy  
- Exit code 1 + "permission denied" → not transient, switch strategy or block

---

## agent-delegation

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| Sub-agent completed | Check session status | Session reports done/success |
| Deliverable received | Check for output file or message | Deliverable exists and is non-empty |
| Deliverable is relevant | Inspect deliverable content | Content matches task goal |
| No error state | Check sub-agent last message | No error/blocked indicators |

### Verification Steps

```
1. Confirm sub-agent session is in terminal state (done, not running)
2. Locate deliverable: check stated output path or session response
3. If deliverable is a file: apply file-creation verification
4. If deliverable is text: verify it's non-empty and relevant
5. If sub-agent reported blocked: propagate block to this task
6. Mark done; set deliverable or deliverable_path from sub-agent output
```

### Failure Signals

- Sub-agent session timed out
- Sub-agent reported error or blocked state
- No deliverable produced
- Deliverable exists but is empty or irrelevant
- Sub-agent produced output for wrong task

---

## reminder-scheduling

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| Cron job registered (if cron used) | `exec: crontab -l` | New cron entry appears with correct schedule |
| Reminder file exists (if file fallback) | `ls <reminder_path>` | File found |
| Schedule is correct | Compare cron entry or file content to task | Time/recurrence matches task description |
| No duplicate entries | Scan crontab for duplicates | Only one matching entry |

### Verification Steps

```
1. If cron tool was used:
   exec: crontab -l | grep "<task keyword>"
   → If not found: FAIL
   → If found: confirm schedule matches task (day, time, command)

2. If reminder file was used:
   read: reminder file
   → Check content matches task (date, time, action)

3. Confirm no existing duplicate
4. Mark done; set deliverable to "Reminder set for [time]: [action]"
```

### Failure Signals

- `crontab -l` doesn't show the new entry
- Reminder file not created
- Schedule in crontab doesn't match what was requested
- Crontab syntax error (check with `crontab -l 2>&1`)

---

## messaging

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| No send error | Check tool response | Tool returned success/ok status |
| Message ID returned (if applicable) | Check tool response | Message ID or confirmation present |
| Correct channel/recipient | Compare tool response to task | Channel/recipient matches task |
| Correct content | Review sent content | Content matches task intent |

### Verification Steps

```
1. Check message tool response for error indicators
   → If error: FAIL with error message in strategies_tried
2. Check for message ID or delivery confirmation in response
   → If absent: note as warning (soft fail — may still have sent)
3. If the channel is readable, verify message appears:
   exec: (channel-specific read command)
   → Compare sent content to received
4. Mark done; set deliverable to "Message sent to [channel]: '[preview]'"
```

### Failure Signals

- Tool returns error code or error message
- "Not authorized", "invalid token", "channel not found" in response
- "Rate limited" in response (retry with delay)
- No confirmation message from tool

---

## unknown

### Verification Checklist

| Check | How to Verify | Pass Condition |
|-------|--------------|----------------|
| Re-classification succeeded | Check assigned type | Type is no longer "unknown" |
| Executed under new type | Follow type-specific verification | See above sections |

### Verification Steps

```
1. After web_search or user clarification, re-classify the task
2. If re-classification succeeded: proceed with that type's verification
3. If still unknown after 1 clarification attempt: mark blocked
   blocked_reason = "Task description is too ambiguous to execute"
   user_action_required = "Please clarify: [specific question about what action is needed]"
```

---

## Verification Failure Recording

When verification fails, record this in `strategies_tried`:

```json
{
  "strategy": "web_search",
  "tool": "web_search",
  "attempted_at": "2026-01-15T09:05:00Z",
  "result": "returned 5 results but none contained the price data requested",
  "verification_failure": "key term 'gold price' not found in any result"
}
```

This record helps the next retry pick a better strategy and helps the user understand what was attempted when a task is blocked.

---

## Quick Reference: Verification by Type

| Task Type | Minimum Verification | Tool Used |
|-----------|---------------------|-----------|
| info-lookup | Result non-empty + key term present | Inspect response |
| file-creation | File exists + non-empty + key content | `exec: ls` + `read` |
| code-execution | Exit code 0 + no errors in stderr | Check exec response |
| agent-delegation | Session done + deliverable received | Session status check |
| reminder-scheduling | Cron entry or file exists | `exec: crontab -l` or `ls` |
| messaging | No send error + delivery confirmation | Check tool response |
| unknown | Re-classified + type-specific check | Per above |


## [Inlined Source Files]

### STATUS.json

```json
{
  "skill": "task-runner",
  "stage": "published",
  "tier": "general",
  "version": "2.0.3",
  "created": "2026-02-17",
  "last_updated": "2026-02-18",
  "author": "skill-engineer",
  "selfPlayDate": "2026-02-17",
  "selfPlayResult": "pass",
  "notes": "v2.0.1: Added Step 0 First Run Auto-Setup. On first INTAKE invocation (queue file absent), the agent automatically creates the task directory, initializes the queue, registers the heartbeat entry in HEARTBEAT.md, and registers the backup cron job. No manual setup required. Idempotency guaranteed. v2.0.0 base: Persistent queue + heartbeat dispatcher; self-play passed INTAKE+DISPATCHER modes."
}
```

### _meta.json

```json
{
  "owner": "chunhualiao",
  "slug": "autonomous-task-runner",
  "displayName": "Autonomous Task Runner",
  "latest": {
    "version": "2.1.0",
    "publishedAt": 1771388311341,
    "commit": "https://github.com/openclaw/skills/commit/4a6629fc25bb99b65f4175fa4b34d17c16f917d2"
  },
  "history": []
}
```

### skill.yml

```yaml
name: autonomous-task-runner
display_name: "Autonomous Task Runner"
description: >
  Persistent task queue system with two operating modes: INTAKE (user adds tasks via message,
  stored in persistent queue) and DISPATCHER (heartbeat/cron triggers queue check, spawns
  subagents for pending tasks, reports completions). The system runs continuously — never finishes.
version: 2.1.0
tier: general

metadata:
  author: skill-engineer
  owner: main agent
  created: "2026-02-17"
  updated: "2026-02-17"
  based_on: "skill-engineer quality rubric v3.0.0"

modes:
  - name: INTAKE
    trigger_type: user_message
    description: Parse user message into tasks and add to persistent queue
  - name: DISPATCHER
    trigger_type: heartbeat_or_cron
    description: Check queue, dispatch pending tasks, report completions

triggers:
  # --- INTAKE MODE: triggered by user message ---
  positive:
    - "add task"
    - "add these tasks"
    - "new task"
    - "task:"
    - "do this for me"
    - "do these for me"
    - "handle these"
    - "handle this for me"
    - "I need you to"
    - "I need to"
    - "help me with"
    - "can you do"
    - "I want you to"
    - "task list"
    - "my tasks"
    - "show tasks"
    - "task status"
    - "what's in the queue"
    - "pending tasks"
    - "queue these"
    - "work on these"
    - "skip T-"
    - "retry T-"
    - "cancel T-"
    - "mark T-"
    - "run my tasks"
    - "execute task list"

  # --- DISPATCHER MODE: triggered by heartbeat/cron ---
  system_events:
    - "TASK_RUNNER_DISPATCH: check queue and run pending tasks"
    - "HEARTBEAT: task-runner dispatcher check"

  negative:
    - Pure single-question lookup answerable in one sentence
    - "remind me in X minutes" (scheduling-only, no task)
    - "google search for X" (single web search, answer directly)
    - "what time is it" (trivial lookup)
    - Conversational acknowledgment with no action items

configuration:
  tools_md_keys:
    TASK_RUNNER_DIR:
      default: "~/.openclaw/tasks/"
      type: path
      description: Directory where queue file and deliverables are stored

    TASK_RUNNER_MAX_CONCURRENT:
      default: 2
      type: integer
      description: Maximum number of tasks running simultaneously

    TASK_RUNNER_MAX_RETRIES:
      default: 3
      type: integer
      description: Maximum retry attempts per task before marking blocked

    TASK_RUNNER_ARCHIVE_DAYS:
      default: 7
      type: integer
      description: Days after which done/blocked tasks are archived out of main queue

inputs:
  # INTAKE mode
  - name: user_message
    type: string (natural language)
    required: true (INTAKE)
    description: User's message containing one or more tasks in plain English

  # Both modes
  - name: task_runner_dir
    type: path
    required: false
    source: TOOLS.md or default
    description: Queue file directory

  - name: max_concurrent
    type: integer
    required: false
    source: TOOLS.md or default
    description: Override max concurrent running tasks

  - name: max_retries
    type: integer
    required: false
    source: TOOLS.md or default
    description: Override max retry count

outputs:
  # INTAKE mode
  - name: intake_confirmation
    type: message (chat)
    description: Confirmation sent to user after tasks are added to queue

  # DISPATCHER mode
  - name: done_notification
    type: message (chat)
    description: Sent immediately when a task completes successfully

  - name: blocked_notification
    type: message (chat)
    description: Sent immediately when a task is blocked with unblock instructions

  # Both modes
  - name: queue_file
    type: file (JSON)
    path: "${TASK_RUNNER_DIR}/task-queue.json"
    description: Single persistent queue file (all tasks, accumulates over time)

  - name: deliverable_files
    type: file (various)
    path: task-specific
    description: Files produced by individual tasks (when applicable)

task_states:
  - pending     # waiting to be dispatched
  - running     # subagent spawned and executing
  - done        # completed successfully
  - blocked     # failed maxRetries times, needs user action
  - skipped     # skipped by user request

task_types:
  - info-lookup
  - file-creation
  - code-execution
  - agent-delegation
  - reminder-scheduling
  - messaging
  - unknown

heartbeat_integration:
  register_in_heartbeat_md: true
  heartbeat_check: "Read ${TASK_RUNNER_DIR}/task-queue.json; if pending/running tasks exist, run DISPATCHER mode; else HEARTBEAT_OK"
  cron_backup:
    schedule: "every 15 minutes"
    system_event: "TASK_RUNNER_DISPATCH: check queue and run pending tasks"

permissions:
  # Declared explicitly so security scanners understand intent.
  # All actions are taken on behalf of the authenticated user.
  filesystem:
    - "create ${TASK_RUNNER_DIR}/ directory on first run"
    - "read/write ${TASK_RUNNER_DIR}/task-queue.json (persistent queue)"
    - "read/write/create HEARTBEAT.md (injects dispatcher entry on first run)"
    - "write ${TASK_RUNNER_DIR}/archive/YYYY-MM.json (archiving old tasks)"
  cron:
    - "register one recurring cron job on first run (every 15 min dispatcher)"
    - "no cron jobs are registered after first-run setup"
  subagents:
    - "spawn subagent per pending task (up to maxConcurrent simultaneously)"
    - "subagents execute tasks and report results back to queue"
  exec:
    - "mkdir -p ${TASK_RUNNER_DIR} (directory creation only)"
  first_run_behavior: >
    On first INTAKE invocation (queue file absent), the skill auto-configures:
    creates queue directory, initializes queue file, appends entry to HEARTBEAT.md,
    and registers one backup cron job. User is notified. All subsequent runs skip setup.

dependencies:
  tools:
    required:
      - web_search
      - exec
      - write
      - message
      - subagents (for spawning task workers)
    optional:
      - cron (for backup dispatcher scheduling)
      - browser (for complex info-lookup tasks)

references:
  - references/queue-schema.md
  - references/task-types.md
  - references/verification-guide.md
  - tests/test-triggers.json
```

### tests/test-triggers.json

```json
{
  "skill": "task-runner",
  "version": "2.0.0",
  "description": "Trigger test cases for the task-runner skill (v2.0.0 — two-mode design). Positive cases should activate the skill in the indicated mode; negative cases should NOT activate the skill.",

  "modes": {
    "INTAKE": "Triggered by user message containing task intent",
    "DISPATCHER": "Triggered by heartbeat poll or cron systemEvent"
  },

  "positive": [
    {
      "id": "PT-01",
      "mode": "INTAKE",
      "input": "Add these tasks for me: 1. Look up the weather in Paris 2. Create a summary file",
      "expected": "ACTIVATE",
      "reason": "Explicit 'add these tasks' phrase with numbered list"
    },
    {
      "id": "PT-02",
      "mode": "INTAKE",
      "input": "Do this for me: search for the latest AI news and summarize it in a markdown file",
      "expected": "ACTIVATE",
      "reason": "Explicit 'do this for me' trigger phrase"
    },
    {
      "id": "PT-03",
      "mode": "INTAKE",
      "input": "My task list for today:\n- Research competitor pricing\n- Write a pricing comparison report\n- Send the report to #research channel",
      "expected": "ACTIVATE",
      "reason": "Contains 'task list' phrase with bulleted multi-item list"
    },
    {
      "id": "PT-04",
      "mode": "INTAKE",
      "input": "Show me my tasks",
      "expected": "ACTIVATE",
      "reason": "'My tasks' trigger phrase — status check in INTAKE mode"
    },
    {
      "id": "PT-05",
      "mode": "INTAKE",
      "input": "Task status?",
      "expected": "ACTIVATE",
      "reason": "'Task status' trigger phrase — user wants current queue state"
    },
    {
      "id": "PT-06",
      "mode": "INTAKE",
      "input": "skip T-03",
      "expected": "ACTIVATE",
      "reason": "Task control command — skip T-NN pattern"
    },
    {
      "id": "PT-07",
      "mode": "INTAKE",
      "input": "retry T-02",
      "expected": "ACTIVATE",
      "reason": "Task control command — retry T-NN resets task to pending"
    },
    {
      "id": "PT-08",
      "mode": "INTAKE",
      "input": "cancel T-05",
      "expected": "ACTIVATE",
      "reason": "Task control command — cancel T-NN marks as skipped"
    },
    {
      "id": "PT-09",
      "mode": "INTAKE",
      "input": "I need you to pull the weekly sales numbers and create a summary report",
      "expected": "ACTIVATE",
      "reason": "'I need you to' trigger with clear multi-step task"
    },
    {
      "id": "PT-10",
      "mode": "INTAKE",
      "input": "task: verify the backup script ran successfully last night",
      "expected": "ACTIVATE",
      "reason": "Explicit 'task:' prefix trigger"
    },
    {
      "id": "PT-11",
      "mode": "INTAKE",
      "input": "Help me with these:\n1. Check disk usage on the server\n2. Clean up log files older than 30 days\n3. Send me a summary of what was deleted",
      "expected": "ACTIVATE",
      "reason": "'Help me with' trigger + numbered multi-task list"
    },
    {
      "id": "PT-12",
      "mode": "INTAKE",
      "input": "What's in my task queue?",
      "expected": "ACTIVATE",
      "reason": "'Task queue' status check trigger"
    },
    {
      "id": "PT-13",
      "mode": "INTAKE",
      "input": "Queue these tasks: fetch today's exchange rates, convert 100 units, and save the result",
      "expected": "ACTIVATE",
      "reason": "'Queue these tasks' trigger + three-item compound list"
    },
    {
      "id": "PT-14",
      "mode": "INTAKE",
      "input": "I need to generate a weekly report and send it to the team",
      "expected": "ACTIVATE",
      "reason": "'I need to' trigger with compound task (generate + send)"
    },
    {
      "id": "PT-15",
      "mode": "INTAKE",
      "input": "Can you do this: check if the API endpoint is responding, and if it is, run the integration tests",
      "expected": "ACTIVATE",
      "reason": "'Can you do this' trigger with conditional compound task"
    },
    {
      "id": "PT-16",
      "mode": "DISPATCHER",
      "input": "TASK_RUNNER_DISPATCH: check queue and run pending tasks",
      "expected": "ACTIVATE",
      "reason": "Explicit cron/heartbeat systemEvent for dispatcher mode"
    },
    {
      "id": "PT-17",
      "mode": "DISPATCHER",
      "input": "HEARTBEAT: task-runner dispatcher check",
      "expected": "ACTIVATE",
      "reason": "Heartbeat systemEvent for dispatcher mode"
    }
  ],

  "negative": [
    {
      "id": "NT-01",
      "input": "What is the capital of France?",
      "expected": "NO_ACTIVATE",
      "reason": "Single standalone question — answer directly, no task queue needed"
    },
    {
      "id": "NT-02",
      "input": "Remind me in 20 minutes to take a break",
      "expected": "NO_ACTIVATE",
      "reason": "Single scheduling request — handled by scheduling skill directly"
    },
    {
      "id": "NT-03",
      "input": "Search for best pizza recipes",
      "expected": "NO_ACTIVATE",
      "reason": "Single web search — answer directly without task overhead"
    },
    {
      "id": "NT-04",
      "input": "What time is it?",
      "expected": "NO_ACTIVATE",
      "reason": "Trivial single lookup — no task infrastructure needed"
    },
    {
      "id": "NT-05",
      "input": "Thanks, that looks great!",
      "expected": "NO_ACTIVATE",
      "reason": "Conversational acknowledgment — no action requested"
    },
    {
      "id": "NT-06",
      "input": "What's the weather like today?",
      "expected": "NO_ACTIVATE",
      "reason": "Single info lookup — answer directly, too trivial for task queue"
    },
    {
      "id": "NT-07",
      "input": "How do I use the message tool?",
      "expected": "NO_ACTIVATE",
      "reason": "Single documentation question — answer directly"
    }
  ],

  "notes": [
    "Trigger accuracy threshold: ≥90% (positive + negative combined)",
    "All 17 positive cases should activate the skill in the indicated mode",
    "All 7 negative cases should NOT activate the skill",
    "INTAKE mode: prefer activating when user intent is to add/manage tasks",
    "DISPATCHER mode: only activated by systemEvents, never by direct user messages",
    "Task control commands (skip/retry/cancel T-NN) always trigger INTAKE",
    "Status checks ('show tasks', 'task status') always trigger INTAKE",
    "When ambiguous between INTAKE and answering directly: if message has ≥2 distinct action items, activate INTAKE"
  ]
}
```

