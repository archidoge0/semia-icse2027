---
name: ralph-loop
description: Generate copy-paste bash scripts for Ralph Wiggum/AI agent loops (Codex, Claude Code, OpenCode, Goose). Use when asked for a "Ralph loop", "Ralph Wiggum loop", or an AI loop to plan/build code via PROMPT.md + AGENTS.md, SPECS, and IMPLEMENTATION_PLAN.md, including PLANNING vs BUILDING modes, backpressure, sandboxing, and completion conditions.
---

# Ralph Loop (Event-Driven)

Enhanced Ralph pattern with **event-driven notifications** — Codex/Claude calls OpenClaw when it needs attention instead of polling.

## Key Concepts

### Clean Sessions
Each iteration spawns a **fresh agent session** with clean context. This is intentional:
- Avoids context window limits
- Each `codex exec` is a new process with no memory of previous runs
- Memory persists via files: `IMPLEMENTATION_PLAN.md`, `AGENTS.md`, git history

### File-Based Notification Fallback
If OpenClaw is rate-limited when Codex sends a wake notification:
1. The notification is written to `.ralph/pending-notification.txt`
2. Wake is attempted (may fail)
3. When OpenClaw recovers, it checks for pending notifications
4. Work is never lost — it's all in git/files

## File Structure

```
project/
├── PROMPT.md                      # Loaded each iteration (mode-specific)
├── AGENTS.md                      # Project context, test commands, learnings
├── IMPLEMENTATION_PLAN.md         # Task list with status
├── specs/                         # Requirements specs
│   ├── overview.md
│   └── <feature>.md
└── .ralph/
    ├── ralph.log                  # Execution log
    ├── pending-notification.txt   # Current pending notification (if any)
    └── last-notification.txt      # Previous notification (for reference)
```

## Notification Format

`.ralph/pending-notification.txt`:
```json
{
  "timestamp": "2026-02-07T02:30:00+01:00",
  "project": "/home/user/my-project",
  "message": "DONE: All tasks complete.",
  "iteration": 15,
  "max_iterations": 20,
  "cli": "codex",
  "status": "pending"
}
```

Status values:
- `pending` — Wake failed or not attempted
- `delivered` — Wake succeeded

---

## OpenClaw Recovery Procedure

When coming back online after rate limit or downtime, **check for pending notifications**:

```bash
# Find all pending notifications across projects
find ~/projects -name "pending-notification.txt" -path "*/.ralph/*" 2>/dev/null

# Or check a specific project
cat /path/to/project/.ralph/pending-notification.txt
```

### Recovery Actions by Message Prefix

| Prefix | Action |
|--------|--------|
| `DONE:` | Report completion to user, summarize what was built |
| `PLANNING_COMPLETE:` | Inform user, ask if ready for BUILDING mode |
| `PROGRESS:` | Log it, update user if significant |
| `DECISION:` | Present options to user, wait for answer, inject into AGENTS.md |
| `ERROR:` | Check logs (`.ralph/ralph.log`), analyze, help or escalate |
| `BLOCKED:` | Escalate to user immediately with full context |
| `QUESTION:` | Present to user, get clarification, inject into AGENTS.md |

### Injecting Responses

To answer a decision/question for the next iteration:
```bash
echo "## Human Decisions
- [$(date '+%Y-%m-%d %H:%M')] Q: <question>? A: <answer>" >> AGENTS.md
```

The next Codex session will read AGENTS.md and see the answer.

### Clearing Notifications

After processing a notification, clear it:
```bash
mv .ralph/pending-notification.txt .ralph/last-notification.txt
```

---

## Workflow

### 1. Collect Requirements

Ask for (if not provided):
- **Goal/JTBD**: What outcome is needed?
- **CLI**: `codex`, `claude`, `opencode`, `goose`
- **Mode**: `PLANNING`, `BUILDING`, or `BOTH`
- **Tech stack**: Language, framework, database
- **Test command**: How to verify correctness
- **Max iterations**: Default 20

### 2. Generate Specs

Break the goal into **topics of concern** → `specs/*.md`:

```markdown
# specs/overview.md
## Goal
<one-sentence JTBD>

## Tech Stack
- Language: Python 3.11
- Framework: FastAPI
- Database: SQLite
- Frontend: HTMX + Tailwind

## Success Criteria
- [ ] Criterion 1
- [ ] Criterion 2
```

### 3. Generate AGENTS.md

```markdown
# AGENTS.md

## Project
<brief description>

## Commands
- **Install**: `pip install -e .`
- **Test**: `pytest`
- **Lint**: `ruff check .`
- **Run**: `python -m app`

## Backpressure
Run after each implementation:
1. `ruff check . --fix`
2. `pytest`

## Human Decisions
<!-- Decisions made by humans are recorded here -->

## Learnings
<!-- Agent appends operational notes here -->
```

### 4. Generate PROMPT.md (Mode-Specific)

#### PLANNING Mode

```markdown
# Ralph PLANNING Loop

## Goal
<JTBD>

## Context
- Read: specs/*.md
- Read: Current codebase structure
- Update: IMPLEMENTATION_PLAN.md

## Rules
1. Do NOT implement code
2. Do NOT commit
3. Analyze gaps between specs and current state
4. Create/update IMPLEMENTATION_PLAN.md with prioritized tasks
5. Each task should be small (< 1 hour of work)
6. If requirements are unclear, list questions

## Notifications
When you need input or finish planning:
```bash
openclaw gateway wake --text "PLANNING: <your message>" --mode now
```

Use prefixes:
- `DECISION:` — Need human input on a choice
- `QUESTION:` — Requirements unclear
- `DONE:` — Planning complete

## Completion
When plan is complete and ready for building, add to IMPLEMENTATION_PLAN.md:
```
STATUS: PLANNING_COMPLETE
```
Then notify:
```bash
openclaw gateway wake --text "DONE: Planning complete. X tasks identified." --mode now
```
```

#### BUILDING Mode

```markdown
# Ralph BUILDING Loop

## Goal
<JTBD>

## Context
- Read: specs/*.md, IMPLEMENTATION_PLAN.md, AGENTS.md
- Implement: One task per iteration
- Test: Run backpressure commands from AGENTS.md

## Rules
1. Pick the highest priority incomplete task from IMPLEMENTATION_PLAN.md
2. Investigate relevant code before changing
3. Implement the task
4. Run backpressure commands (lint, test)
5. If tests pass: commit with clear message, mark task done
6. If tests fail: try to fix (max 3 attempts), then notify
7. Update AGENTS.md with any operational learnings
8. Update IMPLEMENTATION_PLAN.md with progress

## Notifications
Call OpenClaw when needed:
```bash
openclaw gateway wake --text "<PREFIX>: <message>" --mode now
```

Prefixes:
- `DECISION:` — Need human input (e.g., "SQLite vs PostgreSQL?")
- `ERROR:` — Tests failing after 3 attempts
- `BLOCKED:` — Missing dependency, credentials, or unclear spec
- `PROGRESS:` — Major milestone complete (optional)
- `DONE:` — All tasks complete

## Completion
When all tasks are done:
1. Add to IMPLEMENTATION_PLAN.md: `STATUS: COMPLETE`
2. Notify:
```bash
openclaw gateway wake --text "DONE: All tasks complete. Summary: <what was built>" --mode now
```
```

### 5. Run the Loop

Use the provided `scripts/ralph.sh`:

```bash
# Default: 20 iterations with Codex
./scripts/ralph.sh 20

# With Claude Code
RALPH_CLI=claude ./scripts/ralph.sh 10

# With tests
RALPH_TEST="pytest" ./scripts/ralph.sh
```

---

## Parallel Execution

For independent tasks, use git worktrees:

```bash
# Create worktrees for parallel work
git worktree add /tmp/task-auth main
git worktree add /tmp/task-upload main

# Spawn parallel sessions (each is clean/fresh)
exec pty:true background:true workdir:/tmp/task-auth command:"codex exec --full-auto 'Implement user authentication...'"
exec pty:true background:true workdir:/tmp/task-upload command:"codex exec --full-auto 'Implement image upload...'"
```

Track sessions:

| Session ID | Worktree | Task | Status |
|------------|----------|------|--------|
| abc123 | /tmp/task-auth | Auth module | running |
| def456 | /tmp/task-upload | Image upload | running |

Each Codex notifies independently. Check `.ralph/pending-notification.txt` in each worktree.

---

## CLI-Specific Notes

### Codex
- Requires git repository
- **Each `codex exec` is a fresh session** — no memory between calls
- `--full-auto`: Auto-approve in workspace (sandboxed)
- `--yolo`: No sandbox, no approvals (dangerous but fast)
- Default model: gpt-5.2-codex

### Claude Code
- `--dangerously-skip-permissions`: Auto-approve (use in sandbox)
- No git requirement
- Each invocation is fresh

### OpenCode
- `opencode run "$(cat PROMPT.md)"`

### Goose
- `goose run "$(cat PROMPT.md)"`

---

## Safety

⚠️ **Auto-approve flags are dangerous.** Always:
1. Run in a dedicated directory/branch
2. Use a sandbox (Docker/VM) for untrusted projects
3. Have `git reset --hard` ready as escape hatch
4. Review commits before pushing

---

## Quick Start

```bash
# 1. Create project directory
mkdir my-project && cd my-project && git init

# 2. Copy templates from skill
cp /path/to/ralph-loop/templates/* .
mv PROMPT-PLANNING.md PROMPT.md

# 3. Create specs
mkdir specs
cat > specs/overview.md << 'EOF'
## Goal
Build a web app that...

## Tech Stack
- Python 3.11 + FastAPI
- SQLite
- HTMX + Tailwind

## Features
1. Feature one
2. Feature two
EOF

# 4. Edit PROMPT.md with your goal

# 5. Run the loop
./ralph.sh 20
```

---

## Example: Antique Catalogue

```markdown
# specs/overview.md
## Goal
Web app for cataloguing antique items with metadata, images, and categories.

## Tech Stack
- Python 3.11 + FastAPI
- SQLite + SQLAlchemy
- HTMX + Tailwind CSS
- Local file storage for images

## Features
1. CRUD for items (name, description, age, purchase info, dimensions)
2. Image upload (multiple per item)
3. Tags and categories
4. Search and filter
5. Multiple view modes (grid, list, detail)
```

The agent will:
1. (PLANNING) Break this into 10-15 tasks
2. (BUILDING) Implement each task, one per iteration
3. Commit after each successful implementation
4. Notify on completion or if blocked

## [Additional Markdown]

### README.md

# 🐺 Ralph Loop (Event-Driven)

An enhanced [Ralph pattern](https://ghuntley.com/ralph/) implementation with **event-driven notifications** and **rate-limit resilience** for AI agent loops.

## Key Features

- 🔔 **Event-driven notifications** — Agent notifies OpenClaw on decisions, errors, completion
- 💾 **File-based fallback** — Notifications persist to `.ralph/pending-notification.txt` if wake fails
- 🔄 **Clean sessions** — Each iteration is a fresh agent context (avoids context limits)
- 📋 **PLANNING/BUILDING modes** — Separate phases for architecture and implementation
- 🧪 **Backpressure** — Run tests/lints after each implementation

## What's Different?

| Standard Ralph | This Version |
|----------------|--------------|
| Bash loop runs until done/fail | Agent notifies on events |
| Manual monitoring | Automatic escalation |
| Silent failures | Immediate error alerts |
| No rate-limit handling | File-based notification fallback |
| Lost notifications | Always recoverable |

## How It Works

1. **PLANNING phase**: Agent analyzes specs, creates `IMPLEMENTATION_PLAN.md`
2. **BUILDING phase**: Agent implements tasks one by one, tests, commits
3. **Notifications**: Agent writes to `.ralph/pending-notification.txt` + triggers OpenClaw via cron
4. **Triage**: OpenClaw receives notification, evaluates if it can help or needs to escalate to human

### Notification Flow

```
Codex/Claude ──► .ralph/pending-notification.txt
     │                        │
     └──► openclaw cron add ──┴──► OpenClaw (triage)
                                        │
                              ┌─────────┴─────────┐
                              ▼                   ▼
                        Can help?            Escalate
                              │                   │
                              ▼                   ▼
                        Fix & restart      Notify human
```

### Notification Prefixes

| Prefix | Meaning | Typical Action |
|--------|---------|----------------|
| `DONE` | All tasks complete | Notify human |
| `PLANNING_COMPLETE` | Ready for building | Notify human |
| `DECISION` | Need human input | Notify human |
| `PROGRESS` | Milestone reached | Log, maybe notify |
| `ERROR` | Tests failing | Triage: fix or escalate |
| `BLOCKED` | Can't proceed | Triage: resolve or escalate |

### Notification Format

`.ralph/pending-notification.txt`:
```json
{
  "timestamp": "2026-02-07T02:30:00+01:00",
  "project": "/home/user/my-project",
  "message": "DONE: All tasks complete.",
  "iteration": 15,
  "max_iterations": 20,
  "cli": "codex",
  "status": "pending"
}
```

### Message Prefixes

| Prefix | Meaning |
|--------|---------|
| `DECISION:` | Need human input on a choice |
| `ERROR:` | Tests failing after retries |
| `BLOCKED:` | Missing dependency or unclear spec |
| `PROGRESS:` | Major milestone complete |
| `DONE:` | All tasks finished |
| `PLANNING_COMPLETE:` | Ready for BUILDING mode |

## Quick Start

```bash
# 1. Set up project
mkdir my-project && cd my-project && git init

# 2. Copy templates
cp templates/PROMPT-PLANNING.md PROMPT.md
cp templates/AGENTS.md AGENTS.md
mkdir specs && echo "# Overview\n\nGoal: ..." > specs/overview.md

# 3. Edit files for your project
# - PROMPT.md: Set your goal
# - AGENTS.md: Set test commands
# - specs/*.md: Define requirements

# 4. Run the loop
./scripts/ralph.sh 20
```

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Full documentation for AI agents |
| `scripts/ralph.sh` | The bash loop script |
| `templates/PROMPT-PLANNING.md` | Template for planning phase |
| `templates/PROMPT-BUILDING.md` | Template for building phase |
| `templates/AGENTS.md` | Template for project context |

## Requirements

- **OpenClaw** running with cron enabled (default)
- **Git repository** (Ralph tracks changes via git)
- **Coding CLI**: codex, claude, opencode, or goose

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `RALPH_CLI` | `codex` | CLI to use (codex, claude, opencode, goose) |
| `RALPH_FLAGS` | (varies) | Flags for the CLI (auto-detected per CLI) |
| `RALPH_TEST` | (none) | Test command to run each iteration |

## Clean Sessions

Each iteration spawns a **fresh agent session**:
- `codex exec` starts a new process with no memory
- Context persists via files: `IMPLEMENTATION_PLAN.md`, `AGENTS.md`, git history
- This is intentional — avoids context window limits

## Recovery After Rate Limits

If OpenClaw is rate-limited when a notification is sent:

```bash
# Find pending notifications
find ~/projects -name "pending-notification.txt" -path "*/.ralph/*"

# Check a specific project
cat /path/to/project/.ralph/pending-notification.txt

# After processing, clear it
mv .ralph/pending-notification.txt .ralph/last-notification.txt
```

## System Requirements

⚠️ **Memory**: AI coding agents can spike memory usage significantly. Recommended:
- **8GB+ RAM** with **4GB+ swap**
- Without swap, OOM killer may terminate the loop silently (signal 9)

```bash
# Add swap if needed
sudo fallocate -l 4G /swapfile
sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

## Auto-Restart with systemd

For long-running loops, use systemd to auto-restart on crashes:

```bash
# Create service file
sudo tee /etc/systemd/system/ralph-loop.service << 'EOF'
[Unit]
Description=Ralph AI Loop
After=network.target

[Service]
Type=simple
User=YOUR_USER
WorkingDirectory=/path/to/project
ExecStart=/path/to/ralph.sh 50
Restart=on-failure
RestartSec=30
Environment=RALPH_CLI=codex

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable ralph-loop
sudo systemctl start ralph-loop
```

## Safety

⚠️ Auto-approve flags (`--full-auto`, `--dangerously-skip-permissions`) give the agent write access.

- Run in a dedicated branch
- Use a sandbox for untrusted code
- Keep `git reset --hard` ready
- Review commits before pushing

## Credits

Based on [Geoffrey Huntley's Ralph pattern](https://ghuntley.com/ralph/) and [snarktank/ralph](https://github.com/snarktank/ralph).

## License

MIT

### templates/AGENTS.md

# AGENTS.md

## Project
[Brief description of the project]

## Tech Stack
- Language: 
- Framework: 
- Database: 
- Other: 

## Commands
- **Install**: `pip install -e .` or `npm install`
- **Run**: `python -m app` or `npm start`
- **Test**: `pytest` or `npm test`
- **Lint**: `ruff check .` or `eslint .`

## Backpressure
Run these after EACH implementation (in order):
1. Lint/format: `...`
2. Type check: `...`  (if applicable)
3. Tests: `...`

## Project Structure
```
project/
├── src/           # Source code
├── tests/         # Tests
├── specs/         # Requirements specs
└── ...
```

## Conventions
- [Code style, naming conventions, etc.]
- [Commit message format]
- [Branch naming]

## Human Decisions
<!-- Record decisions made by humans here so future iterations have context -->

## Learnings
<!-- Agent appends operational notes here during execution -->

### templates/PROMPT-BUILDING.md

# Ralph BUILDING Loop

## Goal
[YOUR GOAL HERE - What are you building?]

## Context
- Read: specs/*.md
- Read: IMPLEMENTATION_PLAN.md (your task list)
- Read: AGENTS.md (test commands, project conventions, learnings, human decisions)

## Rules
1. Pick the highest priority incomplete task from IMPLEMENTATION_PLAN.md
2. Investigate the relevant code BEFORE making changes
3. Implement the task completely
4. Run the backpressure commands from AGENTS.md (lint, test)
5. If tests pass:
   - Commit with a clear, conventional message (feat:, fix:, refactor:, etc.)
   - Mark the task as done in IMPLEMENTATION_PLAN.md: `- [x] Task`
6. If tests fail:
   - Attempt to fix (max 3 tries per task)
   - If still failing after 3 attempts, notify for help
7. Update AGENTS.md with any operational learnings
8. Move to next task

## Error Handling
If you encounter issues:
- Missing dependency: Try to add it, if unsure notify
- Unclear requirement: Check specs/ and AGENTS.md (Human Decisions section), if still unclear notify
- Repeated test failures: Notify after 3 attempts
- Blocked by external factor: Notify immediately

## Notifications
When you need input or hit milestones, write to the notification file:

```bash
mkdir -p .ralph
cat > .ralph/pending-notification.txt << 'EOF'
{"timestamp":"$(date -Iseconds)","message":"<PREFIX>: <message>","status":"pending"}
EOF
```

Prefixes:
- `DECISION:` — Need human input (e.g., "Use REST or GraphQL?")
- `ERROR:` — Tests failing after 3 attempts on same task
- `BLOCKED:` — Missing credentials, unclear spec, external dependency
- `PROGRESS:` — Major milestone complete (e.g., "Auth module done")
- `DONE:` — All tasks complete

> The ralph.sh script will also try `openclaw gateway call cron.add` for immediate delivery.

## Completion
When ALL tasks in IMPLEMENTATION_PLAN.md are marked done:
1. Run final test suite to verify everything works
2. Add this line to IMPLEMENTATION_PLAN.md:
   ```
   STATUS: COMPLETE
   ```
3. Write completion notification:
   ```bash
   mkdir -p .ralph
   cat > .ralph/pending-notification.txt << 'EOF'
   {"timestamp":"$(date -Iseconds)","message":"DONE: All tasks complete.","status":"pending"}
   EOF
   ```

### templates/PROMPT-PLANNING.md

# Ralph PLANNING Loop

## Goal
[YOUR GOAL HERE - What are you building?]

## Context
- Read: specs/*.md
- Read: Current codebase structure
- Update: IMPLEMENTATION_PLAN.md

## Rules
1. Do NOT implement any code
2. Do NOT commit anything
3. Analyze gaps between specs and current codebase
4. Create/update IMPLEMENTATION_PLAN.md with prioritized tasks
5. Each task should be atomic and achievable in < 1 hour
6. If requirements are unclear, list specific questions

## Task Format
Use this format in IMPLEMENTATION_PLAN.md:
```markdown
## Tasks

### HIGH PRIORITY
- [ ] Task 1: Brief description
- [ ] Task 2: Brief description

### MEDIUM PRIORITY
- [ ] Task 3: Brief description

### LOW PRIORITY
- [ ] Task 4: Brief description

## Questions
- Question 1?
- Question 2?

## Notes
- Observation 1
- Observation 2
```

## Notifications
When you need input or finish planning, write to the notification file:

```bash
mkdir -p .ralph
cat > .ralph/pending-notification.txt << 'EOF'
{"timestamp":"$(date -Iseconds)","message":"<PREFIX>: <message>","status":"pending"}
EOF
```

Prefixes:
- `DECISION:` — Need human input on architectural choice
- `QUESTION:` — Requirements unclear, need clarification
- `PLANNING_COMPLETE:` — Planning finished

> The ralph.sh script will also try `openclaw gateway call cron.add` for immediate delivery.

## Completion
When the plan is complete and comprehensive:
1. Add this line to IMPLEMENTATION_PLAN.md:
   ```
   STATUS: PLANNING_COMPLETE
   ```
2. Write completion notification:
   ```bash
   mkdir -p .ralph
   cat > .ralph/pending-notification.txt << 'EOF'
   {"timestamp":"$(date -Iseconds)","message":"PLANNING_COMPLETE: X tasks identified. Ready for BUILDING.","status":"pending"}
   EOF
   ```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "endogen",
  "slug": "monitored-ralph-loop",
  "displayName": "Monitored Ralph Loop",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770590764834,
    "commit": "https://github.com/openclaw/skills/commit/5f040e8fab803c80647fdaeadca17948353ff3de"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770511284558,
      "commit": "https://github.com/openclaw/skills/commit/c534f4cfc72045d5a0eb34200e9ab91d916fa805"
    }
  ]
}
```

### scripts/ralph.sh

```shell
#!/usr/bin/env bash
#
# Ralph Loop - Event-Driven AI Agent Loop
# https://github.com/Endogen/ralph-loop
#
set -euo pipefail

# Defaults
MAX_ITERS=${1:-20}
CLI="${RALPH_CLI:-codex}"
# CLI-specific default flags
if [[ -z "${RALPH_FLAGS:-}" ]]; then
  case "${CLI}" in
    codex)  CLI_FLAGS="-s workspace-write" ;;
    claude) CLI_FLAGS="--dangerously-skip-permissions" ;;
    *)      CLI_FLAGS="" ;;
  esac
else
  CLI_FLAGS="${RALPH_FLAGS}"
fi
TEST_CMD="${RALPH_TEST:-}"
PLAN_FILE="IMPLEMENTATION_PLAN.md"
LOG_DIR=".ralph"
LOG_FILE="$LOG_DIR/ralph.log"
NOTIFY_FILE="$LOG_DIR/pending-notification.txt"

# Completion markers
PLANNING_DONE="STATUS: PLANNING_COMPLETE"
BUILDING_DONE="STATUS: COMPLETE"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m'

usage() {
  cat << EOF
Usage: $(basename "$0") [max_iterations]

Environment variables:
  RALPH_CLI    - CLI to use (codex, claude, opencode, goose) [default: codex]
  RALPH_FLAGS  - CLI flags [default: auto-detected per CLI]
  RALPH_TEST   - Test command to run after each iteration [optional]

Examples:
  ./ralph.sh 20                          # Run 20 iterations with Codex
  RALPH_CLI=claude ./ralph.sh 10         # Use Claude Code
  RALPH_TEST="pytest" ./ralph.sh         # Run pytest after each iteration
EOF
  exit 1
}

[[ "${1:-}" == "-h" || "${1:-}" == "--help" ]] && usage

# Setup
mkdir -p "$LOG_DIR"

log() {
  echo -e "[$(date '+%H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

# Send notification via OpenClaw cron + write details to file
# The orchestrating agent (OpenClaw) will triage and decide whether to
# forward to human or attempt to help.
notify() {
  local prefix="$1"
  local message="$2"
  local details="${3:-}"
  local timestamp
  timestamp="$(date -Iseconds)"
  local project_dir
  project_dir="$(pwd)"
  local project_name
  project_name="$(basename "$project_dir")"
  
  # Write detailed notification for the orchestrating agent to triage
  cat > "$NOTIFY_FILE" << EOF
{
  "timestamp": "$timestamp",
  "project": "$project_dir",
  "project_name": "$project_name",
  "prefix": "$prefix",
  "message": "$message",
  "details": "$details",
  "iteration": ${CURRENT_ITER:-0},
  "max_iterations": $MAX_ITERS,
  "cli": "$CLI",
  "log_tail": "$(tail -50 "$LOG_FILE" 2>/dev/null | base64 -w0)",
  "status": "pending"
}
EOF
  
  log "📝 Notification written to $NOTIFY_FILE"
  
  # Trigger OpenClaw via cron CLI (properly initializes scheduler state)
  if command -v openclaw &>/dev/null; then
    local event_text="[Ralph:${project_name}] ${prefix}: ${message}"
    if openclaw cron add \
      --name "ralph-${project_name}-notify" \
      --at "5s" \
      --session main \
      --system-event "$event_text" \
      --wake now \
      --delete-after-run >/dev/null 2>&1; then
      sed -i 's/"status": "pending"/"status": "delivered"/' "$NOTIFY_FILE" 2>/dev/null || true
      log "✅ OpenClaw notification scheduled"
    else
      log "⚠️ OpenClaw cron failed - notification saved to file for heartbeat pickup"
    fi
  else
    log "📋 openclaw not found - notification saved to $NOTIFY_FILE"
  fi
}

# Preflight checks
if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo -e "${RED}❌ Must run inside a git repository${NC}"
  exit 1
fi

if ! command -v "$CLI" &>/dev/null; then
  echo -e "${RED}❌ CLI not found: $CLI${NC}"
  exit 1
fi

if [[ ! -f "PROMPT.md" ]]; then
  echo -e "${YELLOW}⚠️ PROMPT.md not found. Creating template...${NC}"
  cat > PROMPT.md << 'EOF'
# Ralph Loop

## Goal
[Describe what you want to build]

## Context
- Read: specs/*.md, IMPLEMENTATION_PLAN.md, AGENTS.md

## Notifications
When you need input or hit a blocker, write to .ralph/pending-notification.txt:
```bash
mkdir -p .ralph
cat > .ralph/pending-notification.txt << 'NOTIFY'
{"prefix":"ERROR","message":"Brief description","details":"Full context..."}
NOTIFY
```

Prefixes:
- DECISION: Need human input on a choice
- ERROR: Tests failing after retries  
- BLOCKED: Missing dependency or unclear spec
- PROGRESS: Major milestone complete
- DONE: All tasks finished

## Completion
When finished, add to IMPLEMENTATION_PLAN.md: STATUS: COMPLETE
EOF
  echo -e "${BLUE}📝 Created PROMPT.md template. Edit it and run again.${NC}"
  exit 0
fi

touch AGENTS.md "$PLAN_FILE" 2>/dev/null || true

# Clear any stale pending notification from previous run
[[ -f "$NOTIFY_FILE" ]] && rm -f "$NOTIFY_FILE"

echo -e "${BLUE}🐺 Ralph Loop starting${NC}"
echo -e "   CLI: $CLI $CLI_FLAGS"
echo -e "   Max iterations: $MAX_ITERS"
echo -e "   Project: $(pwd)"
[[ -n "$TEST_CMD" ]] && echo -e "   Test command: $TEST_CMD"
echo ""

# Main loop
for i in $(seq 1 "$MAX_ITERS"); do
  CURRENT_ITER=$i
  export CURRENT_ITER
  
  log "${BLUE}=== Iteration $i/$MAX_ITERS ===${NC}"
  
  # Build the command based on CLI
  case "$CLI" in
    codex)
      CMD="codex exec $CLI_FLAGS"
      ;;
    claude)
      CMD="claude --print $CLI_FLAGS"
      ;;
    opencode)
      CMD="opencode run"
      ;;
    goose)
      CMD="goose run"
      ;;
    *)
      CMD="$CLI $CLI_FLAGS"
      ;;
  esac
  
  # Run the agent (fresh session each time!)
  log "Running: $CMD \"...\""
  if ! $CMD "$(cat PROMPT.md)" 2>&1 | tee -a "$LOG_FILE"; then
    EXIT_CODE=$?
    log "${YELLOW}⚠️ Agent exited with code $EXIT_CODE${NC}"
    notify "ERROR" "Agent crashed on iteration $i/$MAX_ITERS" "Exit code: $EXIT_CODE. Check log for details."
    sleep 5
    continue
  fi
  
  # Run tests if configured
  if [[ -n "$TEST_CMD" ]]; then
    log "Running tests: $TEST_CMD"
    if bash -lc "$TEST_CMD" 2>&1 | tee -a "$LOG_FILE"; then
      log "${GREEN}✅ Tests passed${NC}"
    else
      log "${YELLOW}⚠️ Tests failed${NC}"
    fi
  fi
  
  # Check completion markers
  if grep -Fq "$BUILDING_DONE" "$PLAN_FILE" 2>/dev/null; then
    log "${GREEN}✅ All tasks complete!${NC}"
    notify "DONE" "All tasks complete" "Ralph loop finished successfully."
    exit 0
  fi
  
  if grep -Fq "$PLANNING_DONE" "$PLAN_FILE" 2>/dev/null; then
    log "${GREEN}📋 Planning phase complete${NC}"
    notify "PLANNING_COMPLETE" "Ready for BUILDING mode" "Switch PROMPT.md to PROMPT-BUILDING.md and restart."
    exit 0
  fi
  
  # Brief pause between iterations
  sleep 2
done

log "${RED}❌ Max iterations ($MAX_ITERS) reached${NC}"
notify "BLOCKED" "Max iterations reached" "Completed $MAX_ITERS iterations without finishing. Manual review needed."
exit 1
```

