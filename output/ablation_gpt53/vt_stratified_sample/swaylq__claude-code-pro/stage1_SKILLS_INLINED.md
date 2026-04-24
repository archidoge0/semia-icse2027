---
name: claude-code-pro
description: >
  Token-efficient Claude Code workflow. Other skills burn tokens polling tmux every 30s — 
  this one uses completion callbacks and only checks when notified. Observable tmux sessions,
  smart dispatch rules (know when NOT to spawn Claude Code), and structured JSON monitoring.
  Saves 80%+ supervision tokens vs polling-based approaches.
  Use when: multi-file coding tasks that need background execution.
  NOT for: simple single-file fixes (just read+edit directly — that's the point).
  Requires: tmux, claude CLI.
metadata:
  {
    "openclaw":
      {
        "emoji": "⚡",
        "os": ["darwin", "linux"],
        "requires": { "bins": ["tmux", "bash"], "anyBins": ["claude"] },
      },
  }
---

# Claude Code Pro ⚡

Production-grade Claude Code workflow that doesn't waste your tokens.

## The Problem with Other Skills

Most Claude Code tmux skills work like this:
```
Start task → Poll every 30s → Poll → Poll → Poll → Done
                 🔥 tokens      🔥       🔥       🔥
```

Each poll reads 100-200 lines of terminal output, feeds it to your agent, and burns tokens deciding "is it done yet?" A 20-minute task = 40 polls = thousands of wasted tokens.

## How This Skill Works

```
Start task (with callback) → Wait → 📩 Notification → Read result (50 lines)
                               😴 zero tokens          ⚡ one read
```

**The task itself tells you when it's done.** Your agent sleeps until notified. One lightweight check confirms the result. That's it.

### Token Savings Breakdown

| Approach | 20-min task | Tokens burned |
|----------|-------------|---------------|
| Poll every 30s | 40 reads × ~500 tokens | **~20,000** |
| Poll every 60s | 20 reads × ~500 tokens | **~10,000** |
| **This skill** | 1 notification + 1 read | **~500** |

**80-97% token savings** on supervision alone.

## Smart Dispatch: Know When NOT to Start

Before spawning Claude Code, ask:

| Situation | Action |
|-----------|--------|
| < 3 files involved | **Don't start CC.** Just read + edit directly. |
| Single bug fix | **Don't start CC.** Faster to fix inline. |
| Need extensive context exploration | ✅ Start CC |
| Multi-file refactor | ✅ Start CC |
| New feature (5+ files) | ✅ Start CC |

The fastest token savings come from not spawning a session at all.

## Quick Start

```bash
# Start a task — note the callback at the end
bash {baseDir}/scripts/start.sh --label auth-refactor --workdir ~/project --task "Refactor auth module to use JWT.

When completely finished, run: openclaw system event --text \"Done: JWT auth refactor complete\" --mode now"
```

That's the key line: `openclaw system event --text "Done: ..." --mode now`. The task notifies your agent on completion. No polling needed.

### Task from file (complex requirements)

```bash
bash {baseDir}/scripts/start.sh --label my-feature --workdir ~/project \
  --task-file /path/to/requirements.md --mode auto
```

Write detailed requirements once upfront → fewer mid-task corrections → fewer tokens.

## Monitor (Only When Needed)

```bash
# Lightweight check — 50 lines, minimal tokens
bash {baseDir}/scripts/monitor.sh --session my-task --lines 50

# JSON mode — structured, even fewer tokens for agent parsing
bash {baseDir}/scripts/monitor.sh --session my-task --json

# Send follow-up (use sparingly — write requirements upfront instead)
bash {baseDir}/scripts/send.sh --session my-task --text "Also add unit tests"

# Compact context when running long
bash {baseDir}/scripts/send.sh --session my-task --compact
```

## Manage Sessions

```bash
# List all active sessions
bash {baseDir}/scripts/list.sh          # human-readable
bash {baseDir}/scripts/list.sh --json   # structured

# Stop sessions
bash {baseDir}/scripts/stop.sh --session my-task
bash {baseDir}/scripts/stop.sh --all
```

## Attach (Human SSH Access)

```bash
tmux -L cc attach -t cc-<label>
```

## Agent Workflow

```
1. DECIDE — Is this a 3+ file task? No → just edit. Yes → continue.
2. START — start.sh with detailed task + completion callback
3. WAIT — Do other work. Zero tokens spent watching.
4. NOTIFIED — Receive "Done: ..." event
5. CHECK — monitor.sh --lines 50 to confirm result
6. CLEANUP — stop.sh to end session
```

**Fallback:** If no notification after 15 minutes, one lightweight poll with `--json`.

## Completion Callback Template

Always append to your task prompt:

```
When completely finished, run this command to notify:
openclaw system event --text "Done: [brief description]" --mode now
```

This is what makes the whole approach work. The task signals completion; your agent doesn't need to guess.

## Modes

| Mode | Flag | Behavior |
|------|------|----------|
| auto | `--mode auto` | Full permissions, runs freely (default) |

## Design Choices

- **Isolated tmux socket** (`-L cc`) — doesn't interfere with your tmux sessions
- **`cc-` prefix** on all sessions — easy to list/filter
- **Bracketed paste** for multi-line prompts — no escaping issues
- **JSON output** from list/monitor — agent-friendly, fewer tokens to parse

## Files

| Script | Purpose |
|--------|---------|
| `scripts/start.sh` | Launch CC in tmux with task |
| `scripts/monitor.sh` | Lightweight output capture |
| `scripts/send.sh` | Send prompts / compact / approve |
| `scripts/list.sh` | List active sessions |
| `scripts/stop.sh` | Kill sessions |

## [Additional Markdown]

### README.md

# Claude Code Pro ⚡

Token-efficient Claude Code workflow for AI agents.

## The Problem

Most Claude Code supervision skills poll tmux every 30-60 seconds, reading hundreds of lines each time. A 20-minute task burns **10,000-20,000 tokens** just on supervision.

## The Solution

```
Start task (with callback) → Wait (zero tokens) → 📩 Notification → Read result once
```

The task itself signals completion via `openclaw system event`. Your agent sleeps until notified. **80-97% token savings.**

## Install

```bash
# Via ClawHub (for OpenClaw agents)
clawhub install claude-code-pro

# Or clone
git clone https://github.com/voidborne-d/claude-code-pro
```

## Requirements

- `tmux`
- `claude` CLI (Claude Code)
- bash 4+

## Usage

### Start a task

```bash
bash scripts/start.sh --label auth-refactor --workdir ~/project \
  --task "Refactor auth to use JWT.

When completely finished, run: openclaw system event --text \"Done: JWT refactor\" --mode now"
```

### Monitor (only when needed)

```bash
bash scripts/monitor.sh --session auth-refactor --lines 50
bash scripts/monitor.sh --session auth-refactor --json
```

### Send follow-up

```bash
bash scripts/send.sh --session auth-refactor --text "Also add tests"
bash scripts/send.sh --session auth-refactor --compact
```

### Manage sessions

```bash
bash scripts/list.sh              # human-readable
bash scripts/list.sh --json       # structured
bash scripts/stop.sh --session auth-refactor
bash scripts/stop.sh --all
```

### Attach (human access)

```bash
tmux -L cc attach -t cc-auth-refactor
```

## Smart Dispatch

Don't start Claude Code for everything:

| Task | Action |
|------|--------|
| < 3 files, simple fix | Just edit directly |
| Multi-file refactor | ✅ Start CC |
| New feature (5+ files) | ✅ Start CC |
| Needs exploration | ✅ Start CC |

## Token Comparison

| Approach | 20-min task | Supervision tokens |
|----------|-------------|-------------------|
| Poll every 30s | 40 reads | ~20,000 |
| Poll every 60s | 20 reads | ~10,000 |
| **claude-code-pro** | 1 read | **~500** |

## Modes

| Mode | Flag | Behavior |
|------|------|----------|
| auto (default) | `--mode auto` | `--dangerously-skip-permissions` — full autonomy |
| plan | `--mode plan` | Asks permission before file changes |

> ⚠️ **auto mode** skips all permission prompts. Use only in trusted environments with version-controlled code.

## Design

- **Isolated socket** (`tmux -L cc`) — doesn't touch your tmux sessions
- **`cc-` prefix** — all sessions are namespaced
- **Safe paste** — uses `tmux load-buffer + paste-buffer` for multi-line prompts
- **No jq dependency** — JSON output via pure bash/python3 fallback
- **Zero external deps** — just tmux + claude CLI

## License

MIT

---

*Part of [Voidborne](https://voidborne.org) · Available on [ClawHub](https://clawhub.com)*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "swaylq",
  "slug": "claude-code-pro",
  "displayName": "Claude Code Pro",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771929027723,
    "commit": "https://github.com/openclaw/skills/commit/1d410f667975b0eaaec723b4821adc4f17ba9e4e"
  },
  "history": []
}
```

### scripts/list.sh

```shell
#!/usr/bin/env bash
# List all active Claude Code tmux sessions
# Usage: list.sh [--json]

set -euo pipefail

JSON=false
[[ "${1:-}" == "--json" ]] && JSON=true

sessions=$(tmux -L cc list-sessions -F '#{session_name} #{session_created} #{session_activity}' 2>/dev/null | grep '^cc-' || true)

if [[ -z "$sessions" ]]; then
  if [[ "$JSON" == true ]]; then
    echo "[]"
  else
    echo "No active Claude Code sessions."
  fi
  exit 0
fi

if [[ "$JSON" == true ]]; then
  echo "["
  first=true
  while IFS= read -r line; do
    name=$(echo "$line" | awk '{print $1}')
    created=$(echo "$line" | awk '{print $2}')
    activity=$(echo "$line" | awk '{print $3}')
    last_line=$(tmux -L cc capture-pane -p -J -t "$name" -S -5 2>/dev/null | tail -1 | sed 's/\\/\\\\/g; s/"/\\"/g' || echo "")

    [[ "$first" == true ]] && first=false || echo ","
    printf '  {"session":"%s","created":%s,"lastActivity":%s,"lastLine":"%s"}' \
      "$name" "$created" "$activity" "$last_line"
  done <<< "$sessions"
  echo ""
  echo "]"
else
  echo "Active Claude Code sessions:"
  echo "---"
  while IFS= read -r line; do
    name=$(echo "$line" | awk '{print $1}')
    label=${name#cc-}
    last_line=$(tmux -L cc capture-pane -p -J -t "$name" -S -3 2>/dev/null | tail -1 || echo "")
    echo "⚡ $label → $last_line"
  done <<< "$sessions"
fi
```

### scripts/monitor.sh

```shell
#!/usr/bin/env bash
# Monitor a Claude Code tmux session
# Usage: monitor.sh --session <name> [--lines <n>] [--watch] [--json]

set -euo pipefail

SESSION=""
LINES=100
WATCH=false
JSON=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --session) SESSION="$2"; shift 2;;
    --lines) LINES="$2"; shift 2;;
    --watch) WATCH=true; shift;;
    --json) JSON=true; shift;;
    *) echo "Unknown option: $1"; exit 1;;
  esac
done

if [[ -z "$SESSION" ]]; then
  echo "Usage: monitor.sh --session <name> [--lines <n>] [--watch] [--json]"
  exit 1
fi

# Add cc- prefix if not present
[[ "$SESSION" != cc-* ]] && SESSION="cc-${SESSION}"

capture() {
  local output
  output=$(tmux -L cc capture-pane -p -J -t "$SESSION" -S "-${LINES}" 2>/dev/null || echo "")

  if [[ "$JSON" == true ]]; then
    local alive="true"
    tmux -L cc has-session -t "$SESSION" 2>/dev/null || alive="false"

    # Pure bash JSON output — no jq dependency
    # Escape output for JSON string
    local escaped
    escaped=$(printf '%s' "$output" | python3 -c 'import sys,json; print(json.dumps(sys.stdin.read()))' 2>/dev/null \
      || printf '%s' "$output" | sed 's/\\/\\\\/g; s/"/\\"/g; s/\t/\\t/g' | awk '{printf "%s\\n", $0}' | sed 's/\\n$//')

    printf '{"session":"%s","alive":%s,"lines":%d,"output":%s}\n' \
      "$SESSION" "$alive" "$LINES" "$escaped"
  else
    echo "=== $SESSION (last $LINES lines) ==="
    echo "$output"
  fi
}

if [[ "$WATCH" == true ]]; then
  while true; do
    clear
    capture
    sleep 5
  done
else
  capture
fi
```

### scripts/send.sh

```shell
#!/usr/bin/env bash
# Send input to a Claude Code tmux session
# Usage: send.sh --session <name> --text <message>
#        send.sh --session <name> --text-file <file>
#        send.sh --session <name> --approve
#        send.sh --session <name> --reject
#        send.sh --session <name> --compact

set -euo pipefail

SESSION=""
TEXT=""
TEXT_FILE=""
ACTION=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --session) SESSION="$2"; shift 2;;
    --text) TEXT="$2"; shift 2;;
    --text-file) TEXT_FILE="$2"; shift 2;;
    --approve) ACTION="approve"; shift;;
    --reject) ACTION="reject"; shift;;
    --compact) ACTION="compact"; shift;;
    *) echo "Unknown option: $1"; exit 1;;
  esac
done

if [[ -z "$SESSION" ]]; then
  echo "Usage: send.sh --session <name> --text <message> | --text-file <file> | --approve | --reject | --compact"
  exit 1
fi

[[ "$SESSION" != cc-* ]] && SESSION="cc-${SESSION}"

case "$ACTION" in
  approve)
    tmux -L cc send-keys -t "$SESSION" "y" Enter
    echo "✅ Approved"
    ;;
  reject)
    tmux -L cc send-keys -t "$SESSION" "n" Enter
    echo "❌ Rejected"
    ;;
  compact)
    tmux -L cc send-keys -t "$SESSION" -l "/compact"
    tmux -L cc send-keys -t "$SESSION" Enter
    echo "🗜️ Compact triggered"
    ;;
  "")
    # Load from file if specified
    if [[ -n "$TEXT_FILE" && -f "$TEXT_FILE" ]]; then
      TEXT=$(cat "$TEXT_FILE")
    fi
    if [[ -z "$TEXT" ]]; then
      echo "Error: --text or --text-file required"
      exit 1
    fi
    # Use tmux load-buffer + paste-buffer for safe multi-line input
    TMPFILE=$(mktemp /tmp/cc-send-XXXXXX.txt)
    printf '%s' "$TEXT" > "$TMPFILE"
    tmux -L cc load-buffer "$TMPFILE"
    tmux -L cc paste-buffer -t "$SESSION"
    rm -f "$TMPFILE"
    sleep 0.3
    tmux -L cc send-keys -t "$SESSION" Enter
    echo "📤 Sent"
    ;;
esac
```

### scripts/start.sh

```shell
#!/usr/bin/env bash
# Start a Claude Code task in a tmux session
# Usage: start.sh --label <name> --workdir <path> [--task <prompt>] [--task-file <file>] [--mode <plan|auto>] [--model <model>]

set -euo pipefail

LABEL=""
WORKDIR=""
TASK=""
TASK_FILE=""
MODE="auto"
MODEL=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --label) LABEL="$2"; shift 2;;
    --workdir) WORKDIR="$2"; shift 2;;
    --task) TASK="$2"; shift 2;;
    --task-file) TASK_FILE="$2"; shift 2;;
    --mode) MODE="$2"; shift 2;;
    --model) MODEL="$2"; shift 2;;
    *) echo "Unknown option: $1"; exit 1;;
  esac
done

if [[ -z "$LABEL" || -z "$WORKDIR" ]]; then
  echo "Usage: start.sh --label <name> --workdir <path> [--task <prompt>] [--task-file <file>] [--mode plan|auto] [--model <model>]"
  exit 1
fi

SESSION="cc-${LABEL}"

# Load task from file if specified
if [[ -n "$TASK_FILE" && -f "$TASK_FILE" ]]; then
  TASK=$(cat "$TASK_FILE")
fi

# Guard: must have a task
if [[ -z "$TASK" ]]; then
  echo "Error: --task or --task-file required (otherwise Claude Code starts with no input)"
  exit 1
fi

# Kill existing session if any
tmux -L cc kill-session -t "$SESSION" 2>/dev/null || true

# Build claude command
CLAUDE_CMD="claude"
case $MODE in
  plan) CLAUDE_CMD="$CLAUDE_CMD --permission-mode plan";;
  auto) CLAUDE_CMD="$CLAUDE_CMD --dangerously-skip-permissions";;
  *) echo "Unknown mode: $MODE"; exit 1;;
esac

# ⚠️  auto mode uses --dangerously-skip-permissions: Claude Code runs all tools
# without confirmation. Only use in trusted environments with version-controlled code.

if [[ -n "$MODEL" ]]; then
  CLAUDE_CMD="$CLAUDE_CMD --model $MODEL"
fi

# Create tmux session
tmux -L cc new-session -d -s "$SESSION" -c "$WORKDIR"
sleep 0.5

# Start claude in interactive mode
tmux -L cc send-keys -t "$SESSION" "$CLAUDE_CMD" Enter
sleep 3

# Send task via temp file + tmux load-buffer to handle multi-line safely
TMPFILE=$(mktemp /tmp/cc-task-XXXXXX.txt)
printf '%s' "$TASK" > "$TMPFILE"
tmux -L cc load-buffer "$TMPFILE"
tmux -L cc paste-buffer -t "$SESSION"
rm -f "$TMPFILE"
sleep 0.3
tmux -L cc send-keys -t "$SESSION" Enter

echo "✅ Session started: $SESSION"
echo "📂 Workdir: $WORKDIR"
echo "🔧 Mode: $MODE"
echo "⚠️  Permissions: $([ "$MODE" = "auto" ] && echo "SKIPPED (auto mode)" || echo "plan mode")"
echo "👁️ Attach: tmux -L cc attach -t $SESSION"
echo "📋 Monitor: $(dirname "$0")/monitor.sh --session $SESSION"
```

### scripts/stop.sh

```shell
#!/usr/bin/env bash
# Stop a Claude Code tmux session
# Usage: stop.sh --session <name> [--all]

set -euo pipefail

SESSION=""
ALL=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --session) SESSION="$2"; shift 2;;
    --all) ALL=true; shift;;
    *) echo "Unknown option: $1"; exit 1;;
  esac
done

if [[ "$ALL" == true ]]; then
  sessions=$(tmux -L cc list-sessions -F '#{session_name}' 2>/dev/null | grep '^cc-' || true)
  if [[ -z "$sessions" ]]; then
    echo "No active sessions."
    exit 0
  fi
  while IFS= read -r s; do
    tmux -L cc kill-session -t "$s" 2>/dev/null && echo "🛑 Killed $s" || echo "⚠️ Failed to kill $s"
  done <<< "$sessions"
  exit 0
fi

if [[ -z "$SESSION" ]]; then
  echo "Usage: stop.sh --session <name> | --all"
  exit 1
fi

[[ "$SESSION" != cc-* ]] && SESSION="cc-${SESSION}"
tmux -L cc kill-session -t "$SESSION" 2>/dev/null && echo "🛑 Killed $SESSION" || echo "⚠️ Session $SESSION not found"
```

