---
name: claude-code-supervisor
description: >
  Supervise Claude Code sessions running in tmux. Uses Claude Code hooks with
  bash pre-filtering (Option D) and fast LLM triage to detect errors, stuck
  agents, and task completion. Harness-agnostic — works with OpenClaw, webhooks,
  ntfy, or any notification backend. Use when: (1) launching long-running Claude
  Code tasks that need monitoring, (2) setting up automatic nudging for API
  errors or premature stops, (3) getting progress reports from background coding
  agents, (4) continuing work after session/context limits reset.
  Requires: tmux, claude CLI.
metadata:
  {
    "openclaw":
      {
        "emoji": "👷",
        "os": ["darwin", "linux"],
        "requires": { "bins": ["tmux"], "anyBins": ["claude"] },
      },
  }
---

# Claude Code Supervisor

Bridge between Claude Code's lifecycle hooks and your agent harness.

## Architecture

```
Claude Code (in tmux)
  │  Stop / Error / Notification
  ▼
Bash pre-filter (Option D)
  │  obvious cases handled directly
  │  ambiguous cases pass through
  ▼
Fast LLM triage (claude -p with Haiku, or local LLM)
  │  classifies: FINE | NEEDS_NUDGE | STUCK | DONE | ESCALATE
  │  FINE → logged silently
  ▼
Notify command (configurable)
  │  openclaw wake, webhook, ntfy, script, etc.
  ▼
Agent harness decides + acts
  │  nudge (send-keys to tmux), wait, escalate to human
```

## Quick Start

### 1. Install hooks into a project

```bash
{baseDir}/scripts/install-hooks.sh /path/to/your/project
```

Creates:
- `.claude/hooks/supervisor/` — hook scripts + triage
- `.claude/settings.json` — wired into Claude Code lifecycle
- `.claude-code-supervisor.yml` — configuration (edit this)

### 2. Configure

Edit `.claude-code-supervisor.yml`:

```yaml
triage:
  command: "claude -p --no-session-persistence"  # or: ollama run llama3.2
  model: "claude-haiku-4-20250414"

notify:
  command: "openclaw gateway call wake --params"  # or: curl, ntfy, script
```

### 3. Register a supervised session

Create `~/.openclaw/workspace/supervisor-state.json` (or wherever your harness keeps state):

```json
{
  "sessions": {
    "my-task": {
      "socket": "/tmp/openclaw-tmux-sockets/openclaw.sock",
      "tmuxSession": "my-task",
      "projectDir": "/path/to/project",
      "goal": "Fix issue #42",
      "successCriteria": "Tests pass, committed",
      "maxNudges": 5,
      "escalateAfterMin": 60,
      "status": "running"
    }
  }
}
```

### 4. Launch Claude Code in tmux

```bash
SOCKET="/tmp/openclaw-tmux-sockets/openclaw.sock"
tmux -S "$SOCKET" new -d -s my-task
tmux -S "$SOCKET" send-keys -t my-task "cd /path/to/project && claude 'Fix issue #42'" Enter
```

Hooks fire automatically. Triage assesses. You get notified only when it matters.

## How the Pre-Filter Works (Option D)

Not every hook event needs an LLM call. Bash catches the obvious cases first:

### on-stop.sh
| Signal | Bash decision | LLM triage? |
|--------|--------------|-------------|
| `max_tokens` | Always needs attention | ✅ Yes |
| `end_turn` + shell prompt back | Agent might be done | ✅ Yes |
| `end_turn` + no prompt | Agent is mid-work | ❌ Skip |
| `stop_sequence` | Normal | ❌ Skip |

### on-error.sh
| Signal | Bash decision | LLM triage? |
|--------|--------------|-------------|
| API 429 / rate limit | Transient, will resolve | ❌ Log only |
| API 500 | Agent likely stuck | ✅ Yes |
| Other tool error | Unknown severity | ✅ Yes |

### on-notify.sh
| Signal | Bash decision | LLM triage? |
|--------|--------------|-------------|
| `auth_*` | Internal, transient | ❌ Skip |
| `permission_prompt` | Needs decision | ✅ Yes |
| `idle_prompt` | Agent waiting | ✅ Yes |

## Triage Classifications

The LLM returns one of:

| Verdict | Meaning | Typical action |
|---------|---------|----------------|
| **FINE** | Agent is working normally | Log silently, no notification |
| **NEEDS_NUDGE** | Transient error, should continue | Send "continue" to tmux |
| **STUCK** | Looping or not progressing | Try different approach or escalate |
| **DONE** | Task completed successfully | Report to human |
| **ESCALATE** | Needs human judgment | Notify human with context |

## Handling Notifications (for agent harness authors)

Wake events arrive with the prefix `cc-supervisor:` followed by the classification:

```
cc-supervisor: NEEDS_NUDGE | error:api_500 | cwd=/home/user/project | ...
cc-supervisor: DONE | stopped:end_turn:prompt_back | cwd=/home/user/project | ...
```

### Nudging via tmux

```bash
tmux -S "$SOCKET" send-keys -t "$SESSION" "continue — the API error was transient" Enter
```

### Escalation format

See `references/escalation-rules.md` for when to nudge vs escalate and quiet hours.

## Watchdog (Who Watches the Watchman?)

Hooks depend on Claude Code being alive. If the session hard-crashes, hits account
limits, or the process gets OOM-killed, no hooks fire. The watchdog catches this.

`scripts/watchdog.sh` is a pure bash script (no LLM, no Claude Code dependency) that:
1. Reads `supervisor-state.json` for all `"running"` sessions
2. Checks: is the tmux socket alive? Is the session there? Is Claude Code still running?
3. If something is dead and no hook reported it → notifies via the configured command
4. Updates `lastWatchdogAt` in state for tracking

Run it on a timer. Choose your poison:

**System cron:**
```bash
*/15 * * * * /path/to/claude-code-supervisor/scripts/watchdog.sh
```

**OpenClaw cron:**
```json
{
  "schedule": { "kind": "every", "everyMs": 900000 },
  "payload": { "kind": "systemEvent", "text": "cc-supervisor: watchdog — run /path/to/scripts/watchdog.sh and report" },
  "sessionTarget": "main"
}
```

**systemd timer, launchd, or whatever runs periodically on your box.**

The watchdog is deliberately dumb — no LLM, no complex logic, just "is the process still
there?" This means it works even when the triage model is down, the API is melting, or
your account hit its limit. Belts and suspenders.

## Files

- `scripts/install-hooks.sh` — one-command setup per project
- `scripts/hooks/on-stop.sh` — Stop event handler with bash pre-filter
- `scripts/hooks/on-error.sh` — PostToolUseFailure handler with bash pre-filter
- `scripts/hooks/on-notify.sh` — Notification handler with bash pre-filter
- `scripts/triage.sh` — LLM triage (called by hooks for ambiguous cases)
- `scripts/lib.sh` — shared config loading and notification functions
- `scripts/watchdog.sh` — dead session detector (pure bash, no LLM dependency)
- `references/state-patterns.md` — terminal output pattern matching guide
- `references/escalation-rules.md` — when to nudge vs escalate vs wait
- `supervisor.yml.example` — example configuration

## [Additional Markdown]

### README.md

# 👷 Claude Code Supervisor

**Autonomous supervision for Claude Code sessions. The missing link between "junior developer" and "dark factory."**

---

## The Problem

You kick off a Claude Code session to fix a bug. It's humming along — then hits an API 500 error mid-stream. It stops. You're asleep, or sailing, or just doing something else. Hours later you check back: dead session, no progress.

Or it finishes the fix, tests pass, code is committed — but nobody noticed. It's sitting there at a prompt, done, waiting for a human who isn't watching.

This is the gap between **Level 3** (you're the code reviewer) and **Level 5** (the dark factory) in [Dan Shapiro's five levels of AI-assisted programming](https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/). At Level 3-4, the AI does the work, but a human is still babysitting the process — nudging past errors, approving permissions, noticing when it's done. At Level 5, the lights are off. The robots don't need you watching.

**Claude Code Supervisor is the night shift foreman.** It watches your coding agents so you don't have to. When something goes wrong, it triages the problem with a fast LLM call. If it's a transient API error, it nudges. If it's stuck, it escalates. If it's done, it tells you. If everything's fine, it shuts up.

## How It Works

```
Claude Code (running in tmux)
  │
  │  Stop / Error / Notification
  ▼
┌─────────────────────────────┐
│  Bash pre-filter (μs)       │  ← Skip obvious non-issues
│  "Is this even worth        │     (mid-conversation turns,
│   thinking about?"          │      rate limits, auth events)
└──────────┬──────────────────┘
           │ ambiguous cases only
           ▼
┌─────────────────────────────┐
│  Fast LLM triage (~1s)      │  ← Haiku / local LLM classifies:
│  "Is this session stuck,    │     FINE → log silently
│   done, or needs help?"     │     NEEDS_NUDGE → notify
└──────────┬──────────────────┘     STUCK → notify
           │ actionable only        DONE → notify
           ▼                        ESCALATE → notify
┌─────────────────────────────┐
│  Your agent harness         │  ← OpenClaw, webhook, ntfy,
│  decides what to do         │     Slack, custom script, etc.
└─────────────────────────────┘
```

Most events never leave the bash layer. The ones that do get assessed by a cheap, fast model — not your expensive primary context. You only get pinged when it matters.

## Quick Start

```bash
# Clone
git clone https://codeberg.org/johba/claude-code-supervisor.git
cd claude-code-supervisor

# Install into your project
./scripts/install-hooks.sh ~/my-project

# Edit the config it created
vim ~/my-project/.claude-code-supervisor.yml

# Launch Claude Code in tmux as usual — hooks fire automatically
```

## Configuration

The skill creates `.claude-code-supervisor.yml` in your project:

```yaml
triage:
  # What does the thinking. Anything that reads stdin and writes stdout.
  command: "claude -p --no-session-persistence"   # Uses Claude Code's own auth
  model: "claude-haiku-4-20250414"                # Fast and cheap

  # Or use a local model:
  # command: "ollama run llama3.2"

notify:
  # Where to send alerts. Gets a JSON string as last argument.
  command: "openclaw gateway call wake --params"

  # Or use anything:
  # command: "curl -s -X POST https://ntfy.sh/my-topic -d"
  # command: "/path/to/my-slack-notify.sh"
```

**No hard dependencies on any agent harness.** OpenClaw is one option. Webhooks, ntfy, Slack, a custom script — whatever receives the notification can decide what to do next.

## The Decision Flow (Option D)

Not every event needs an LLM call. Bash handles the obvious stuff:

| Event | Bash says... | LLM triage? |
|-------|-------------|-------------|
| `Stop` — agent mid-conversation | "It's working, leave it alone" | ❌ |
| `Stop` — shell prompt returned | "Might be done or stuck" | ✅ |
| `Stop` — hit max tokens | "Context limit, needs attention" | ✅ |
| `Error` — 429 rate limit | "Transient, will resolve" | ❌ |
| `Error` — 500 API error | "Agent probably stuck on this" | ✅ |
| `Notification` — auth event | "Internal, ignore" | ❌ |
| `Notification` — permission prompt | "Needs a decision" | ✅ |
| `Notification` — idle | "Waiting for human input" | ✅ |

The LLM classifies ambiguous cases as: `FINE`, `NEEDS_NUDGE`, `STUCK`, `DONE`, or `ESCALATE`. Only actionable verdicts trigger notifications.

## What's in the Box

```
claude-code-supervisor/
├── SKILL.md                          # AgentSkill spec (for OpenClaw / ClawHub)
├── supervisor.yml.example            # Config template
├── scripts/
│   ├── install-hooks.sh              # One-command project setup
│   ├── lib.sh                        # Config loading, notify, triage wrappers
│   ├── triage.sh                     # LLM assessment dispatcher
│   ├── watchdog.sh                   # Dead session detector (pure bash, no LLM)
│   └── hooks/
│       ├── on-stop.sh                # Stop event → bash pre-filter → triage
│       ├── on-error.sh               # Tool failure → bash pre-filter → triage
│       └── on-notify.sh              # Notification → bash pre-filter → triage
├── references/
│   ├── state-patterns.md             # Terminal pattern matching guide
│   └── escalation-rules.md           # When to nudge vs escalate vs wait
└── assets/
    └── supervisor-state.template.json
```

## The Watchdog (Who Watches the Watchman?)

Hooks depend on Claude Code being alive. If the process hits account limits, gets OOM-killed, or the machine reboots — no hooks fire. Silence.

`watchdog.sh` is a pure bash script (no LLM, no Claude Code dependency) that runs on a timer and checks: *is the tmux session still there? Is Claude Code still running inside it?* If something is dead and nobody reported it, it notifies.

```bash
# System cron — every 15 minutes
*/15 * * * * /path/to/claude-code-supervisor/scripts/watchdog.sh
```

It's deliberately dumb. No LLM, no complex logic, no dependencies that could also be down. When the triage model is unreachable because your account limit hit, the watchdog still works. Belts and suspenders.

## Toward the Dark Factory

The [dark factory](https://simonwillison.net/2026/Jan/28/the-five-levels/) metaphor is about AI systems that run without human oversight — where "nobody reviews AI-produced code, ever." We're not there yet, and maybe we shouldn't be. But the path from Level 3 to Level 5 isn't one giant leap. It's a series of small automations that chip away at the "human watching a terminal" bottleneck.

This skill is one of those automations. It doesn't replace judgment — it just makes sure judgment gets applied when it matters, not wasted on staring at a screen waiting for something to happen.

The lights aren't off yet. But you can go to sleep.

## Status

Early/experimental. Built for [OpenClaw](https://github.com/openclaw/openclaw) but designed to work with any agent harness. Contributions welcome.

## License

MIT

### references/escalation-rules.md

# Escalation Rules

Guidelines for when the supervisor should act autonomously vs involve a human.

## Autonomy Levels

### Level 1: Auto-handle (no human needed)
- Transient API 500 errors → nudge "continue"
- Agent stopped mid-task with no errors → nudge "continue with the task"
- Simple permission prompts for file writes in project directory → approve
- Agent completed task, tests pass → report done

### Level 2: Auto-handle with report
- Agent completed task but with warnings → report with summary
- Rate limiting (429) → wait and retry, report if persists >10 min
- Agent made multiple attempts at same fix → report progress

### Level 3: Escalate to human
- nudgeCount exceeds maxNudges (default: 5)
- Same error repeated after nudging
- Agent wants to run destructive commands (rm, drop, force push)
- Agent requests credentials or secrets
- Task duration exceeds escalateAfterMin
- Agent is clearly off-track (working on wrong thing)
- tmux session died unexpectedly
- Unknown or ambiguous state

## Quiet Hours

Between 23:00 and 08:00 (human's timezone):
- Level 1: Still auto-handle
- Level 2: Queue report for morning
- Level 3: Only escalate if truly urgent (data loss risk, security)

## Escalation Format

Keep it brief and actionable:

```
👷 Supervisor Alert: [session-name]

Goal: [original goal]
Status: [stuck/error/needs-decision]
Nudges: [count]/[max]
Duration: [time since start]

Last output:
[5-10 relevant lines from tmux]

Needs: [what you need from the human]
```

### references/state-patterns.md

# State Detection Patterns

When assessing a Claude Code tmux session, capture the last 100-200 lines and
look for these patterns in order of priority.

## Terminal Patterns

### Agent Finished (prompt returned)
```
❯ _
```
Shell prompt is back. Agent exited. Check the output above for success/failure.

### API Error (transient)
```
API Error: 500 {"type":"error","error":{"type":"api_error","message":"Internal server error"}}
```
**Action:** Nudge with "continue, the API error was transient — pick up where you left off."

### Rate Limited
```
API Error: 429
rate_limit_exceeded
```
**Action:** Wait 60s, then nudge. If repeated, escalate.

### Context Limit / Max Tokens
```
max_tokens
context window
```
**Action:** The session may need a `/compact` or fresh start. Escalate if complex.

### Permission Prompt
```
Allow this action? (y/n)
Do you want to proceed?
bypass permissions
```
**Action:** If within safety bounds (e.g. file writes in project dir), nudge with "y".
Otherwise escalate to human.

### Stuck in Loop
Same error or same action repeated 3+ times in the last 50 lines.
**Action:** Escalate. Agent is not making progress.

### Test Results
```
✓ passed
✗ failed
FAIL
All \d+ tests passed
```
Check for pass/fail. If all pass and goal was testing, mark done.

### Git Operations
```
[branch commit_hash] commit message
→ origin/branch
```
Committed and/or pushed. If goal was "commit and push," mark done.

## Tmux send-keys Pattern

When sending input to Claude Code via tmux, text entry and submission are
separate steps. Embedding `\n` or `\r` in the text does NOT submit in Claude
Code's TUI.

```bash
# Step 1: Enter the text
tmux -S "$SOCKET" send-keys -t "$SESSION" "continue with the task"

# Step 2: Submit it
tmux -S "$SOCKET" send-keys -t "$SESSION" Enter
```

This two-step pattern applies to all tmux interactions with Claude Code: nudge
messages, prompt responses, and any text input. Always send `Enter` as a
separate `send-keys` call.

## Assessment Priority

1. Is the tmux session still alive? (If not → escalate)
2. Is there an API error in the last 10 lines? (→ nudge)
3. Is the shell prompt back? (→ assess completion)
4. Is Claude Code still running? (→ wait, it's working)
5. Is it waiting for input? (→ nudge or escalate based on context)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johba37",
  "slug": "claude-code-supervisor",
  "displayName": "Claude Code Supervisor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770279279977,
    "commit": "https://github.com/openclaw/skills/commit/3966b5015d2699eefdafcfc96df1f66a4b2bd0c7"
  },
  "history": []
}
```

### assets/supervisor-state.template.json

```json
{
  "sessions": {
    "example-task": {
      "socket": "/tmp/openclaw-tmux-sockets/openclaw.sock",
      "tmuxSession": "example-task",
      "projectDir": "/home/user/my-project",
      "goal": "Description of what the agent should accomplish",
      "successCriteria": "How to know when the task is done",
      "maxNudges": 5,
      "escalateAfterMin": 60,
      "status": "running",
      "nudgeCount": 0,
      "startedAt": "2026-01-01T00:00:00Z",
      "lastCheckAt": null,
      "completedAt": null,
      "notes": []
    }
  }
}
```

### scripts/hooks/on-error.sh

```shell
#!/bin/bash
# Claude Code PostToolUseFailure hook — fires when a tool call fails.
#
# Option D: bash pre-filter for known patterns, LLM triage for the rest.
#
# - API 500 → always triage (transient, likely needs nudge)
# - API 429 → log + wait (rate limit, will resolve)
# - Other tool errors → triage (might be important)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SUPERVISOR_DIR="${SCRIPT_DIR%/hooks}"

INPUT=$(cat)

TOOL=$(echo "$INPUT" | jq -r '.tool_name // "unknown"')
ERROR=$(echo "$INPUT" | jq -r '.error // .tool_error // "unknown"' | head -c 500)
SESSION_ID=$(echo "$INPUT" | jq -r '.session_id // "unknown"')
CWD=$(echo "$INPUT" | jq -r '.cwd // "unknown"')

# Bash pre-filter
if echo "$ERROR" | grep -qi "429\|rate.limit"; then
  # Rate limited — log it, don't triage. It'll resolve.
  echo "[$(date -u +%FT%TZ)] RATE_LIMITED | $TOOL | $CWD" >> "${CCS_LOG_FILE:-/tmp/ccs-triage.log}"
  exit 0
fi

if echo "$ERROR" | grep -qi "500\|internal.server.error\|api_error"; then
  # API 500 — high chance agent is stuck on this. Triage.
  "$SUPERVISOR_DIR/triage.sh" "error:api_500" "$CWD" \
    "Tool: $TOOL | Error: $ERROR | Session: $SESSION_ID" &
  exit 0
fi

# Other errors — could be anything. Let LLM decide.
"$SUPERVISOR_DIR/triage.sh" "error:$TOOL" "$CWD" \
  "Tool: $TOOL | Error: $ERROR | Session: $SESSION_ID" &

exit 0
```

### scripts/hooks/on-notify.sh

```shell
#!/bin/bash
# Claude Code Notification hook — fires when Claude is waiting for input.
#
# Option D: bash pre-filter by notification type.
#
# - idle_prompt → triage (agent waiting, might need nudge)
# - permission_prompt → always triage (might need approval)
# - auth_* → skip (internal, transient)
# - other → triage

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SUPERVISOR_DIR="${SCRIPT_DIR%/hooks}"

INPUT=$(cat)

NOTIFY_TYPE=$(echo "$INPUT" | jq -r '.type // "unknown"')
SESSION_ID=$(echo "$INPUT" | jq -r '.session_id // "unknown"')
CWD=$(echo "$INPUT" | jq -r '.cwd // "unknown"')
MESSAGE=$(echo "$INPUT" | jq -r '.message // ""' | head -c 300)

case "$NOTIFY_TYPE" in
  auth_*)
    # Auth events are transient, skip
    exit 0
    ;;
  permission_prompt)
    # Agent needs permission — might be able to auto-approve, or escalate
    "$SUPERVISOR_DIR/triage.sh" "notification:permission" "$CWD" \
      "Permission requested: $MESSAGE | Session: $SESSION_ID" &
    ;;
  idle_prompt)
    # Agent is idle, waiting for human input
    "$SUPERVISOR_DIR/triage.sh" "notification:idle" "$CWD" \
      "Agent idle, waiting for input. Message: $MESSAGE | Session: $SESSION_ID" &
    ;;
  *)
    "$SUPERVISOR_DIR/triage.sh" "notification:$NOTIFY_TYPE" "$CWD" \
      "Type: $NOTIFY_TYPE | Message: $MESSAGE | Session: $SESSION_ID" &
    ;;
esac

exit 0
```

### scripts/hooks/on-stop.sh

```shell
#!/bin/bash
# Claude Code Stop hook — fires when the agent finishes responding.
#
# Option D: bash pre-filter first, LLM triage only for ambiguous cases.
#
# Known Stop event fields:
#   session_id, transcript_path, cwd, permission_mode,
#   hook_event_name ("Stop"), stop_hook_active
#
# Note: stop_reason is NOT provided in the Stop event JSON.
# We detect state by inspecting the tmux pane instead.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SUPERVISOR_DIR="${SCRIPT_DIR%/hooks}"

INPUT=$(cat)

SESSION_ID=$(echo "$INPUT" | jq -r '.session_id // "unknown"')
CWD=$(echo "$INPUT" | jq -r '.cwd // "unknown"')

# Find matching supervised session
STATE_FILE="${CCS_STATE_FILE:-${HOME}/.openclaw/workspace/supervisor-state.json}"
if [ ! -f "$STATE_FILE" ]; then
  exit 0  # No supervised sessions
fi

SOCKET=$(jq -r --arg cwd "$CWD" '
  .sessions | to_entries[] | select(.value.projectDir == $cwd and .value.status == "running") | .value.socket
' "$STATE_FILE" 2>/dev/null || echo "")

TMUX_SESSION=$(jq -r --arg cwd "$CWD" '
  .sessions | to_entries[] | select(.value.projectDir == $cwd and .value.status == "running") | .value.tmuxSession
' "$STATE_FILE" 2>/dev/null || echo "")

# No matching supervised session for this project
if [ -z "$SOCKET" ] || [ -z "$TMUX_SESSION" ]; then
  exit 0
fi

# Can we reach the tmux session?
if [ ! -S "$SOCKET" ] || ! tmux -S "$SOCKET" has-session -t "$TMUX_SESSION" 2>/dev/null; then
  exit 0
fi

PANE_OUTPUT=$(tmux -S "$SOCKET" capture-pane -p -J -t "$TMUX_SESSION" -S -30 2>/dev/null || echo "")

# Bash pre-filter: check the last few lines for patterns

# Check for API errors (transient — always triage)
if echo "$PANE_OUTPUT" | tail -10 | grep -qiE "API Error: 5[0-9][0-9]|internal.server.error|api_error"; then
  "$SUPERVISOR_DIR/triage.sh" "stopped:api_error" "$CWD" "$PANE_OUTPUT" &
  exit 0
fi

# Check for rate limiting
if echo "$PANE_OUTPUT" | tail -10 | grep -qiE "429|rate.limit"; then
  echo "[$(date -u +%FT%TZ)] RATE_LIMITED | stop | $CWD" >> "${CCS_LOG_FILE:-/tmp/ccs-triage.log}"
  exit 0
fi

# Check if shell prompt is back (Claude Code exited)
if echo "$PANE_OUTPUT" | tail -5 | grep -qE '^\$ |^❯ [^/]|^% |^[a-z]+@.*\$ '; then
  # Prompt returned — agent might be done or crashed. Triage it.
  "$SUPERVISOR_DIR/triage.sh" "stopped:prompt_back" "$CWD" "$PANE_OUTPUT" &
  exit 0
fi

# No prompt back, no errors — agent is likely mid-conversation. Skip silently.
exit 0
```

### scripts/install-hooks.sh

```shell
#!/bin/bash
# Install Claude Code Supervisor hooks into a project.
# Usage: install-hooks.sh [project-dir]
#
# - Copies hook scripts to .claude/hooks/supervisor/
# - Merges hook config into .claude/settings.json
# - Creates config file if it doesn't exist

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PROJECT_DIR="${1:-.}"
PROJECT_DIR="$(cd "$PROJECT_DIR" && pwd)"

CLAUDE_DIR="$PROJECT_DIR/.claude"
HOOKS_DST="$CLAUDE_DIR/hooks/supervisor"
SETTINGS="$CLAUDE_DIR/settings.json"

echo "Installing Claude Code Supervisor into: $PROJECT_DIR"
echo ""

# Copy supervisor scripts (hooks + lib + triage)
mkdir -p "$HOOKS_DST"
cp "$REPO_DIR/scripts/hooks/on-stop.sh" "$HOOKS_DST/"
cp "$REPO_DIR/scripts/hooks/on-error.sh" "$HOOKS_DST/"
cp "$REPO_DIR/scripts/hooks/on-notify.sh" "$HOOKS_DST/"
cp "$REPO_DIR/scripts/triage.sh" "$HOOKS_DST/"
cp "$REPO_DIR/scripts/lib.sh" "$HOOKS_DST/"
chmod +x "$HOOKS_DST"/*.sh
echo "  ✓ Copied supervisor scripts to $HOOKS_DST/"

# Create project config if missing
if [ ! -f "$PROJECT_DIR/.claude-code-supervisor.yml" ]; then
  cp "$REPO_DIR/supervisor.yml.example" "$PROJECT_DIR/.claude-code-supervisor.yml"
  echo "  ✓ Created .claude-code-supervisor.yml (edit to configure)"
else
  echo "  · .claude-code-supervisor.yml already exists, skipping"
fi

# Build hooks config — paths relative to project root
HOOKS_CONFIG=$(cat <<'HOOKSJSON'
{
  "Stop": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": ".claude/hooks/supervisor/on-stop.sh"
        }
      ]
    }
  ],
  "PostToolUseFailure": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": ".claude/hooks/supervisor/on-error.sh"
        }
      ]
    }
  ],
  "Notification": [
    {
      "matcher": "",
      "hooks": [
        {
          "type": "command",
          "command": ".claude/hooks/supervisor/on-notify.sh"
        }
      ]
    }
  ]
}
HOOKSJSON
)

# Merge into settings.json
mkdir -p "$CLAUDE_DIR"
if [ -f "$SETTINGS" ]; then
  EXISTING=$(cat "$SETTINGS")
  echo "$EXISTING" | jq --argjson hooks "$HOOKS_CONFIG" '.hooks = (.hooks // {}) + $hooks' > "$SETTINGS.tmp"
  mv "$SETTINGS.tmp" "$SETTINGS"
  echo "  ✓ Merged hooks into $SETTINGS"
else
  echo "{\"hooks\": $HOOKS_CONFIG}" | jq '.' > "$SETTINGS"
  echo "  ✓ Created $SETTINGS"
fi

# Generate notify wrapper script for agent use
source "$REPO_DIR/scripts/lib.sh"
CONFIG=$(ccs_find_config "$PROJECT_DIR")
ccs_generate_notify_script "$CONFIG" "/tmp/supervisor-notify.sh"
echo "  ✓ Generated /tmp/supervisor-notify.sh (agent can call this on completion)"

echo ""
echo "Done! Next steps:"
echo ""
echo "  1. Edit .claude-code-supervisor.yml to configure triage model + notify command"
echo "  2. Register supervised sessions in ~/. openclaw/workspace/supervisor-state.json"
echo "     (see: $REPO_DIR/assets/supervisor-state.template.json)"
echo "  3. Launch Claude Code in tmux — hooks will triage and notify automatically"
echo ""
echo "Test a hook manually:"
echo "  echo '{\"stop_reason\":\"end_turn\",\"session_id\":\"test\",\"cwd\":\"$PROJECT_DIR\"}' | $HOOKS_DST/on-stop.sh"
```

### scripts/lib.sh

```shell
#!/bin/bash
# Shared functions for claude-code-supervisor hooks and scripts.

set -euo pipefail

# Find config file: project .claude-code-supervisor.yml → ~/.config/ → defaults
ccs_find_config() {
  local cwd="${1:-.}"
  if [ -f "$cwd/.claude-code-supervisor.yml" ]; then
    echo "$cwd/.claude-code-supervisor.yml"
  elif [ -f "${HOME}/.config/claude-code-supervisor/config.yml" ]; then
    echo "${HOME}/.config/claude-code-supervisor/config.yml"
  else
    echo ""
  fi
}

# Read a yaml value (simple key.subkey extraction, no yq dependency).
# Falls back to default if not found.
ccs_config_get() {
  local config_file="$1"
  local key="$2"
  local default="${3:-}"

  if [ -z "$config_file" ] || [ ! -f "$config_file" ]; then
    echo "$default"
    return
  fi

  # Simple grep-based yaml extraction (handles key: value on one line)
  local value
  case "$key" in
    triage.command)   value=$(grep -A0 '^\s*command:' "$config_file" | head -1 | sed 's/.*command:\s*["]*//;s/["]*$//' | xargs) ;;
    triage.model)     value=$(awk '/^triage:/,/^[a-z]/' "$config_file" | grep 'model:' | head -1 | sed 's/.*model:\s*["]*//;s/["]*$//' | xargs) ;;
    triage.max_tokens) value=$(awk '/^triage:/,/^[a-z]/' "$config_file" | grep 'max_tokens:' | head -1 | sed 's/.*max_tokens:\s*//' | xargs) ;;
    notify.command)   value=$(awk '/^notify:/,/^[a-z]/' "$config_file" | grep 'command:' | head -1 | sed 's/.*command:\s*["]*//;s/["]*$//' | xargs) ;;
    idle.timeout)     value=$(awk '/^idle:/,/^[a-z]/' "$config_file" | grep 'timeout_seconds:' | head -1 | sed 's/.*timeout_seconds:\s*//' | xargs) ;;
    idle.nudge_message) value=$(awk '/^idle:/,/^[a-z]/' "$config_file" | grep 'nudge_message:' | head -1 | sed 's/.*nudge_message:\s*["]*//;s/["]*$//' | xargs) ;;
    *)                value="" ;;
  esac

  echo "${value:-$default}"
}

# Send a notification via the configured notify command.
ccs_notify() {
  local config_file="$1"
  local message="$2"

  local notify_cmd
  notify_cmd=$(ccs_config_get "$config_file" "notify.command" "openclaw gateway call wake --params")

  # Build JSON payload
  local payload
  payload=$(jq -n --arg text "$message" --arg mode "now" '{text: $text, mode: $mode}')

  $notify_cmd "$payload" 2>/dev/null || true
}

# Run LLM triage via configured command.
# Accepts prompt on stdin, returns verdict on stdout.
ccs_triage() {
  local config_file="$1"
  local prompt="$2"

  local triage_cmd model max_tokens
  triage_cmd=$(ccs_config_get "$config_file" "triage.command" "claude -p --no-session-persistence")
  model=$(ccs_config_get "$config_file" "triage.model" "claude-haiku-4-20250414")
  max_tokens=$(ccs_config_get "$config_file" "triage.max_tokens" "150")

  echo "$prompt" | $triage_cmd --model "$model" --max-tokens "$max_tokens" 2>/dev/null
}

# Generate a notify wrapper script the agent can call on completion.
# Usage: ccs_generate_notify_script "$config_file" ["/tmp/supervisor-notify.sh"]
ccs_generate_notify_script() {
  local config_file="$1"
  local script_path="${2:-/tmp/supervisor-notify.sh}"
  local notify_cmd
  notify_cmd=$(ccs_config_get "$config_file" "notify.command" "openclaw gateway call wake --params")

  cat > "$script_path" <<SCRIPT
#!/bin/bash
# Auto-generated by claude-code-supervisor
# Usage: $script_path "your summary here"
MESSAGE="\${*:-done}"
PAYLOAD=\$(jq -n --arg text "cc-supervisor: DONE | agent-reported | \$MESSAGE" --arg mode "now" '{text: \$text, mode: \$mode}')
$notify_cmd "\$PAYLOAD" 2>/dev/null || echo "Notify failed (command: $notify_cmd)" >&2
SCRIPT
  chmod +x "$script_path"
}

# Extract environment_hints from config as newline-separated list.
# Usage: hints=$(ccs_environment_hints "$config_file")
ccs_environment_hints() {
  local config_file="$1"
  if [ -z "$config_file" ] || [ ! -f "$config_file" ]; then
    return
  fi
  awk '/^environment_hints:/,/^[a-z]/' "$config_file" \
    | grep '^\s*-' \
    | sed 's/^\s*-\s*["]*//;s/["]*$//'
}

# Parse capture-pane output and return session status.
# Returns: WORKING | IDLE | DONE | ERROR
# Usage: status=$(ccs_parse_status "$pane_output")
ccs_parse_status() {
  local output="$1"
  local last_lines
  last_lines=$(echo "$output" | tail -15)

  # DONE: completed task indicators (cost summary line)
  if echo "$last_lines" | grep -qE '(Brewed for|Churned for) [0-9]+'; then
    echo "DONE"
    return
  fi

  # WORKING: active tool call or thinking
  if echo "$last_lines" | grep -qE 'esc to interrupt|Running…|Waiting…'; then
    echo "WORKING"
    return
  fi

  # ERROR: tool failures or API errors
  if echo "$last_lines" | grep -qiE 'API Error:|Exit code [1-9]|^Error:'; then
    echo "ERROR"
    return
  fi

  # IDLE: prompt back with no activity indicator
  if echo "$last_lines" | tail -3 | grep -qE '^\$ |^❯ |^% |^[a-z]+@.*\$ '; then
    echo "IDLE"
    return
  fi

  # Default: assume working (mid-output, streaming, etc.)
  echo "WORKING"
}
```

### scripts/triage.sh

```shell
#!/bin/bash
# Triage a Claude Code event using a fast LLM.
# Called by hook scripts when bash pre-filtering can't decide.
#
# Usage: triage.sh <event-type> <cwd> <context>
#   event-type: stopped | error | notification
#   cwd: project directory (used to find config + state)
#   context: the relevant context (tmux output, error message, etc.)
#
# Reads supervisor-state.json to find the goal for this session.
# Returns one of: FINE | NEEDS_NUDGE | STUCK | DONE | ESCALATE

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib.sh"

EVENT_TYPE="${1:-unknown}"
CWD="${2:-.}"
CONTEXT="${3:-}"

CONFIG=$(ccs_find_config "$CWD")

# Try to find the goal from supervisor state
STATE_FILE="${CCS_STATE_FILE:-${HOME}/.openclaw/workspace/supervisor-state.json}"
GOAL="unknown"
if [ -f "$STATE_FILE" ]; then
  # Match by cwd/projectDir
  GOAL=$(jq -r --arg cwd "$CWD" '
    .sessions | to_entries[] | select(.value.projectDir == $cwd) | .value.goal
  ' "$STATE_FILE" 2>/dev/null || echo "unknown")
fi

PROMPT="You are a coding agent supervisor. A Claude Code session just triggered an event.

Event: ${EVENT_TYPE}
Project: ${CWD}
Goal: ${GOAL}

Recent terminal output:
${CONTEXT}

Classify this situation with exactly one word on the first line:
  FINE - Agent is working normally, no intervention needed
  NEEDS_NUDGE - Agent hit a transient error or stopped prematurely, should be told to continue
  STUCK - Agent is looping or not making progress, needs different approach
  DONE - Agent completed the task successfully
  ESCALATE - Situation needs human judgment

Then a one-line explanation."

VERDICT=$(ccs_triage "$CONFIG" "$PROMPT")

echo "$VERDICT"

# Extract the classification (first word of first line)
CLASSIFICATION=$(echo "$VERDICT" | head -1 | awk '{print $1}')

# Only notify if action is needed
case "$CLASSIFICATION" in
  FINE)
    # Log silently, don't wake anyone
    echo "[$(date -u +%FT%TZ)] FINE | $EVENT_TYPE | $CWD" >> "${CCS_LOG_FILE:-/tmp/ccs-triage.log}"
    ;;
  NEEDS_NUDGE|STUCK|DONE|ESCALATE)
    ccs_notify "$CONFIG" "cc-supervisor: $CLASSIFICATION | $EVENT_TYPE | cwd=$CWD | $VERDICT"
    ;;
  *)
    # Couldn't parse — notify to be safe
    ccs_notify "$CONFIG" "cc-supervisor: UNKNOWN | $EVENT_TYPE | cwd=$CWD | verdict=$VERDICT"
    ;;
esac
```

### scripts/watchdog.sh

```shell
#!/bin/bash
# Watchdog — watches the watchman.
#
# Runs independently of Claude Code (cron, systemd timer, or agent harness).
# Checks all supervised sessions in supervisor-state.json:
#   - Is the tmux session still alive?
#   - Is Claude Code still running inside it?
#   - Has anything changed since last check?
#
# If a session looks dead with no hook having fired, notifies.
# Does NOT use claude -p or any LLM — pure bash, zero dependencies beyond tmux + jq.
#
# Usage:
#   watchdog.sh [state-file]
#
# Designed to be called by:
#   - cron (system): */15 * * * * /path/to/watchdog.sh
#   - OpenClaw cron: systemEvent "cc-supervisor: watchdog"
#   - systemd timer
#   - anything that runs periodically

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib.sh"

STATE_FILE="${1:-${CCS_STATE_FILE:-${HOME}/.openclaw/workspace/supervisor-state.json}}"
LOG_FILE="${CCS_LOG_FILE:-/tmp/ccs-triage.log}"

if [ ! -f "$STATE_FILE" ]; then
  exit 0  # No supervised sessions, nothing to do
fi

# Get all running sessions
SESSIONS=$(jq -r '.sessions | to_entries[] | select(.value.status == "running") | .key' "$STATE_FILE" 2>/dev/null)

if [ -z "$SESSIONS" ]; then
  exit 0  # No active sessions
fi

NOW=$(date +%s)

for SESSION_NAME in $SESSIONS; do
  SOCKET=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].socket // ""' "$STATE_FILE")
  TMUX_SESSION=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].tmuxSession // ""' "$STATE_FILE")
  PROJECT_DIR=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].projectDir // ""' "$STATE_FILE")
  GOAL=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].goal // "unknown"' "$STATE_FILE")
  STARTED_AT=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].startedAt // ""' "$STATE_FILE")
  ESCALATE_AFTER=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].escalateAfterMin // 60' "$STATE_FILE")
  LAST_CHECK=$(jq -r --arg s "$SESSION_NAME" '.sessions[$s].lastWatchdogAt // ""' "$STATE_FILE")

  CONFIG=$(ccs_find_config "$PROJECT_DIR")
  DEAD_REASON=""

  # Check 1: Does the tmux socket exist?
  if [ ! -S "$SOCKET" ]; then
    DEAD_REASON="tmux socket gone ($SOCKET)"
  # Check 2: Does the tmux session exist?
  elif ! tmux -S "$SOCKET" has-session -t "$TMUX_SESSION" 2>/dev/null; then
    DEAD_REASON="tmux session '$TMUX_SESSION' no longer exists"
  else
    # Check 3: Is Claude Code still running? Look for the process.
    PANE_PID=$(tmux -S "$SOCKET" list-panes -t "$TMUX_SESSION" -F '#{pane_pid}' 2>/dev/null | head -1)
    if [ -n "$PANE_PID" ]; then
      # Check if any claude process is a descendant of the pane
      if ! pgrep -P "$PANE_PID" -f "claude" >/dev/null 2>&1; then
        # No claude process — check if shell prompt is back
        PANE_OUTPUT=$(tmux -S "$SOCKET" capture-pane -p -J -t "$TMUX_SESSION" -S -10 2>/dev/null || echo "")
        if echo "$PANE_OUTPUT" | tail -3 | grep -qE '^\$ |^❯ |^% '; then
          DEAD_REASON="Claude Code exited (shell prompt returned, no hooks fired)"
        fi
        # If no prompt either, might be some other process — don't flag
      else
        # Claude is running — check if it's idle at the prompt (waiting for input)
        PANE_OUTPUT=$(tmux -S "$SOCKET" capture-pane -p -J -t "$TMUX_SESSION" -S -15 2>/dev/null || echo "")
        PANE_STATUS=$(ccs_parse_status "$PANE_OUTPUT")
        if [ "$PANE_STATUS" = "IDLE" ]; then
          IDLE_TIMEOUT=$(ccs_config_get "$CONFIG" "idle.timeout" "120")
          IDLE_MSG=$(ccs_config_get "$CONFIG" "idle.nudge_message" "continue with the task")
          IDLE_MARKER="/tmp/ccs-idle-${SESSION_NAME}"

          if [ -f "$IDLE_MARKER" ]; then
            IDLE_SINCE=$(cat "$IDLE_MARKER")
            IDLE_SECS=$(( NOW - IDLE_SINCE ))
            if [ "$IDLE_SECS" -ge "$IDLE_TIMEOUT" ]; then
              # Idle too long — nudge via send-keys (two-step pattern)
              tmux -S "$SOCKET" send-keys -t "$TMUX_SESSION" "$IDLE_MSG" 2>/dev/null || true
              tmux -S "$SOCKET" send-keys -t "$TMUX_SESSION" Enter 2>/dev/null || true
              echo "[$(date -u +%FT%TZ)] IDLE_NUDGE | $SESSION_NAME | idle ${IDLE_SECS}s" >> "$LOG_FILE"
              rm -f "$IDLE_MARKER"
            fi
          else
            # First time seeing idle — record timestamp
            echo "$NOW" > "$IDLE_MARKER"
          fi
        else
          # Not idle — clear marker
          rm -f "/tmp/ccs-idle-${SESSION_NAME}"
        fi
      fi
    fi
  fi

  # Check 4: Duration exceeded?
  if [ -z "$DEAD_REASON" ] && [ -n "$STARTED_AT" ]; then
    START_EPOCH=$(date -d "$STARTED_AT" +%s 2>/dev/null || echo 0)
    if [ "$START_EPOCH" -gt 0 ]; then
      ELAPSED_MIN=$(( (NOW - START_EPOCH) / 60 ))
      if [ "$ELAPSED_MIN" -gt "$ESCALATE_AFTER" ]; then
        # Don't mark dead, but note duration for context
        DURATION_NOTE="running ${ELAPSED_MIN}min (limit: ${ESCALATE_AFTER}min)"
      fi
    fi
  fi

  # Update lastWatchdogAt
  TMP=$(mktemp)
  jq --arg s "$SESSION_NAME" --arg ts "$(date -u +%FT%TZ)" \
    '.sessions[$s].lastWatchdogAt = $ts' "$STATE_FILE" > "$TMP" && mv "$TMP" "$STATE_FILE"

  if [ -n "$DEAD_REASON" ]; then
    # Session is dead and hooks didn't catch it — notify
    echo "[$(date -u +%FT%TZ)] WATCHDOG | $SESSION_NAME | $DEAD_REASON" >> "$LOG_FILE"

    # Capture last output if possible
    LAST_OUTPUT=""
    if [ -S "$SOCKET" ] && tmux -S "$SOCKET" has-session -t "$TMUX_SESSION" 2>/dev/null; then
      LAST_OUTPUT=$(tmux -S "$SOCKET" capture-pane -p -J -t "$TMUX_SESSION" -S -15 2>/dev/null || echo "(could not capture)")
    fi

    ccs_notify "$CONFIG" \
      "cc-supervisor: WATCHDOG | session=$SESSION_NAME | reason=$DEAD_REASON | goal=$GOAL | last_output=$LAST_OUTPUT"

    # Mark session as needing attention
    TMP=$(mktemp)
    jq --arg s "$SESSION_NAME" '.sessions[$s].status = "watchdog-alert"' "$STATE_FILE" > "$TMP" && mv "$TMP" "$STATE_FILE"
  fi

done
```

