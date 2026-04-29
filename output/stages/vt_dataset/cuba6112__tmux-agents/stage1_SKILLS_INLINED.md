---
name: tmux-agents
description: Manage background coding agents in tmux sessions. Spawn Claude Code or other agents, check progress, get results.
version: 1.0.0
author: Jose Munoz
homepage: https://clawdhub.com/skills/tmux-agents
triggers:
  - spawn agent
  - coding task
  - background task
  - tmux session
  - run codex
  - run gemini
  - local agent
  - ollama agent
metadata:
  clawdbot:
    emoji: "🖥️"
    requires:
      bins: ["tmux"]
    install:
      - id: brew-tmux
        kind: brew
        formula: tmux
        bins: ["tmux"]
        label: "Install tmux (brew)"
---

# Tmux Agents

Run coding agents in persistent tmux sessions. They work in the background while you do other things.

## Available Agents

### ☁️ Cloud Agents (API credits)

| Agent | Command | Best For |
|-------|---------|----------|
| **claude** | Claude Code | Complex coding, refactoring, full projects |
| **codex** | OpenAI Codex | Quick edits, auto-approve mode |
| **gemini** | Google Gemini | Research, analysis, documentation |

### 🦙 Local Agents (FREE via Ollama)

| Agent | Command | Best For |
|-------|---------|----------|
| **ollama-claude** | Claude Code + Ollama | Long experiments, heavy refactoring |
| **ollama-codex** | Codex + Ollama | Extended coding sessions |

Local agents use your Mac's GPU — no API costs, great for experimentation!

## Quick Commands

### Spawn a new agent session
```bash
./skills/tmux-agents/scripts/spawn.sh <name> <task> [agent]

# Cloud (uses API credits)
./skills/tmux-agents/scripts/spawn.sh fix-bug "Fix login validation" claude
./skills/tmux-agents/scripts/spawn.sh refactor "Refactor the auth module" codex
./skills/tmux-agents/scripts/spawn.sh research "Research caching strategies" gemini

# Local (FREE - uses Ollama)
./skills/tmux-agents/scripts/spawn.sh experiment "Rewrite entire test suite" ollama-claude
./skills/tmux-agents/scripts/spawn.sh big-refactor "Refactor all services" ollama-codex
```

### List running sessions
```bash
tmux list-sessions
# or
./skills/tmux-agents/scripts/status.sh
```

### Check on a session
```bash
./skills/tmux-agents/scripts/check.sh session-name
```

### Attach to watch live
```bash
tmux attach -t session-name
# Detach with: Ctrl+B, then D
```

### Send additional instructions
```bash
tmux send-keys -t session-name "additional instruction here" Enter
```

### Kill a session when done
```bash
tmux kill-session -t session-name
```

## When to Use Local vs Cloud

| Scenario | Recommendation |
|----------|----------------|
| Quick fix, time-sensitive | ☁️ Cloud (faster) |
| Expensive task, budget matters | 🦙 Local |
| Long experiment, might fail | 🦙 Local |
| Production code review | ☁️ Cloud (smarter) |
| Learning/exploring | 🦙 Local |
| Heavy refactoring | 🦙 Local |

## Parallel Agents

Run multiple agents simultaneously:

```bash
# Mix and match cloud + local
./scripts/spawn.sh backend "Implement user API" claude           # Cloud
./scripts/spawn.sh frontend "Build login form" ollama-codex      # Local
./scripts/spawn.sh docs "Write API documentation" gemini         # Cloud
./scripts/spawn.sh tests "Write all unit tests" ollama-claude    # Local
```

Check all at once:
```bash
./skills/tmux-agents/scripts/status.sh
```

## Ollama Setup

Local agents require Ollama with a coding model:

```bash
# Pull recommended model
ollama pull glm-4.7-flash

# Configure tools (one-time)
ollama launch claude --model glm-4.7-flash --config
ollama launch codex --model glm-4.7-flash --config
```

## Tips

- Sessions persist even if Clawdbot restarts
- Use local agents for risky/experimental work
- Use cloud for production-critical tasks
- Check `tmux ls` to see all active work
- Kill sessions when done to free resources

## [Additional Markdown]

### README.md

# tmux-agents 🖥️

Run coding agents in persistent tmux sessions. They work in the background while you do other things.

## Features

- **5 agents**: Claude Code, Codex, Gemini + local Ollama variants
- **Cloud or Local**: Use API credits for speed, or run free on local Ollama
- **Parallel sessions**: Run multiple agents on different tasks
- **Persistent**: Sessions survive restarts
- **Simple workflow**: spawn → check → collect

## Installation

```bash
clawdhub install tmux-agents
```

Requires: `tmux` (auto-installs via brew if missing)

## Quick Start

```bash
# Spawn an agent with a task
./skills/tmux-agents/scripts/spawn.sh fix-bug "Fix the login validation" claude

# Check progress
./skills/tmux-agents/scripts/check.sh fix-bug

# Watch live
tmux attach -t fix-bug

# Kill when done
tmux kill-session -t fix-bug
```

## Available Agents

### ☁️ Cloud (API credits)
| Agent | Description |
|-------|-------------|
| `claude` | Claude Code (default) |
| `codex` | OpenAI Codex CLI |
| `gemini` | Google Gemini CLI |

### 🦙 Local (FREE via Ollama)
| Agent | Description |
|-------|-------------|
| `ollama-claude` | Claude Code + local model |
| `ollama-codex` | Codex + local model |

## Examples

```bash
# Quick cloud task
spawn.sh api-fix "Fix REST endpoint" claude

# Long experiment (free)
spawn.sh big-refactor "Refactor all services" ollama-claude

# Parallel agents
spawn.sh backend "Build user API" claude
spawn.sh frontend "Create dashboard" codex
spawn.sh tests "Write unit tests" ollama-claude
```

## Commands

| Script | Purpose |
|--------|---------|
| `spawn.sh <name> <task> [agent]` | Start a new agent session |
| `check.sh [name]` | Check session output |
| `status.sh` | Overview of all sessions |

## Local Setup (Optional)

For free local agents:

```bash
ollama pull glm-4.7-flash
ollama launch claude --model glm-4.7-flash --config
ollama launch codex --model glm-4.7-flash --config
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cuba6112",
  "slug": "tmux-agents",
  "displayName": "Tmux Agents",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769349998354,
    "commit": "https://github.com/clawdbot/skills/commit/21b8f016ea455fe8832fa6b8fb7e5be235a2691e"
  },
  "history": []
}
```

### scripts/check.sh

```shell
#!/bin/bash
# Check on a tmux agent session

SESSION_NAME="$1"
LINES="${2:-50}"

if [ -z "$SESSION_NAME" ]; then
  echo "Active sessions:"
  tmux list-sessions 2>/dev/null || echo "No sessions running"
  exit 0
fi

if ! tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
  echo "Session '$SESSION_NAME' not found"
  echo ""
  echo "Active sessions:"
  tmux list-sessions 2>/dev/null || echo "No sessions running"
  exit 1
fi

echo "=== Session: $SESSION_NAME (last $LINES lines) ==="
echo ""
tmux capture-pane -t "$SESSION_NAME" -p -S -$LINES
```

### scripts/spawn.sh

```shell
#!/bin/bash
# Spawn a coding agent in a tmux session

SESSION_NAME="${1:-agent-$(date +%s)}"
TASK="$2"
AGENT="${3:-claude}"

if [ -z "$TASK" ]; then
  echo "Usage: spawn.sh <session-name> <task> [agent]"
  echo ""
  echo "Cloud Agents (uses API credits):"
  echo "  claude        - Claude Code (default)"
  echo "  codex         - OpenAI Codex CLI"
  echo "  gemini        - Google Gemini CLI"
  echo ""
  echo "Local Agents (free, uses Ollama):"
  echo "  ollama-claude - Claude Code + local model"
  echo "  ollama-codex  - Codex + local model"
  echo ""
  echo "Examples:"
  echo "  spawn.sh fix-bug 'Fix login validation' claude"
  echo "  spawn.sh experiment 'Refactor entire codebase' ollama-claude"
  exit 1
fi

# Check if session already exists
if tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
  echo "⚠️  Session '$SESSION_NAME' already exists"
  echo "Use: tmux attach -t $SESSION_NAME"
  exit 1
fi

# Determine if using local or cloud
LOCAL_MODE=false
case "$AGENT" in
  ollama-*) LOCAL_MODE=true ;;
esac

# Create new detached session
tmux new-session -d -s "$SESSION_NAME" -x 200 -y 50

# Set up the environment
tmux send-keys -t "$SESSION_NAME" "cd ~/clawd" Enter
tmux send-keys -t "$SESSION_NAME" "clear" Enter
tmux send-keys -t "$SESSION_NAME" "echo '🚀 Agent Session: $SESSION_NAME'" Enter
tmux send-keys -t "$SESSION_NAME" "echo '🤖 Agent: $AGENT'" Enter
if [ "$LOCAL_MODE" = true ]; then
  tmux send-keys -t "$SESSION_NAME" "echo '🦙 Mode: LOCAL (Ollama - free!)'" Enter
else
  tmux send-keys -t "$SESSION_NAME" "echo '☁️  Mode: CLOUD (API credits)'" Enter
fi
tmux send-keys -t "$SESSION_NAME" "echo '📋 Task: $TASK'" Enter
tmux send-keys -t "$SESSION_NAME" "echo '⏰ Started: $(date)'" Enter
tmux send-keys -t "$SESSION_NAME" "echo '-------------------------------------------'" Enter
tmux send-keys -t "$SESSION_NAME" "echo ''" Enter

# Launch the appropriate agent
case "$AGENT" in
  claude)
    # Claude Code with auto-accept permissions (cloud)
    tmux send-keys -t "$SESSION_NAME" "claude --dangerously-skip-permissions \"$TASK\"" Enter
    ;;
  codex)
    # OpenAI Codex CLI with auto-approve (cloud)
    tmux send-keys -t "$SESSION_NAME" "codex --auto-edit --full-auto \"$TASK\"" Enter
    ;;
  gemini)
    # Google Gemini CLI (cloud)
    tmux send-keys -t "$SESSION_NAME" "gemini \"$TASK\"" Enter
    ;;
  ollama-claude)
    # Claude Code with local Ollama model (free!)
    tmux send-keys -t "$SESSION_NAME" "echo 'Launching Claude Code with local Ollama model...'" Enter
    tmux send-keys -t "$SESSION_NAME" "ollama launch claude" Enter
    sleep 2
    tmux send-keys -t "$SESSION_NAME" "\"$TASK\"" Enter
    ;;
  ollama-codex)
    # Codex with local Ollama model (free!)
    tmux send-keys -t "$SESSION_NAME" "echo 'Launching Codex with local Ollama model...'" Enter
    tmux send-keys -t "$SESSION_NAME" "ollama launch codex" Enter
    sleep 2
    tmux send-keys -t "$SESSION_NAME" "\"$TASK\"" Enter
    ;;
  *)
    # Custom command - pass task as argument
    tmux send-keys -t "$SESSION_NAME" "$AGENT \"$TASK\"" Enter
    ;;
esac

echo "✅ Session '$SESSION_NAME' spawned with $AGENT"
if [ "$LOCAL_MODE" = true ]; then
  echo "🦙 Running locally — no API costs!"
else
  echo "☁️  Using cloud API"
fi
echo ""
echo "📋 Task: $TASK"
echo ""
echo "Commands:"
echo "  👀 Watch:   tmux attach -t $SESSION_NAME"
echo "  📊 Check:   ./skills/tmux-agents/scripts/check.sh $SESSION_NAME"
echo "  💬 Send:    tmux send-keys -t $SESSION_NAME 'message' Enter"
echo "  🛑 Kill:    tmux kill-session -t $SESSION_NAME"
```

### scripts/status.sh

```shell
#!/bin/bash
# Show status of all tmux agent sessions

echo "🖥️  Tmux Agent Sessions"
echo "========================"
echo ""

SESSIONS=$(tmux list-sessions -F "#{session_name}" 2>/dev/null)

if [ -z "$SESSIONS" ]; then
  echo "No active sessions"
  exit 0
fi

for session in $SESSIONS; do
  echo "📍 Session: $session"
  echo "   Created: $(tmux display-message -t "$session" -p '#{session_created}' | xargs -I{} date -r {} '+%Y-%m-%d %H:%M')"
  
  # Get last few lines to show current state
  LAST_LINE=$(tmux capture-pane -t "$session" -p | grep -v '^$' | tail -1)
  if [ -n "$LAST_LINE" ]; then
    echo "   Status: ${LAST_LINE:0:60}..."
  fi
  echo ""
done

echo "Commands:"
echo "  Check:  ./skills/tmux-agents/scripts/check.sh <name>"
echo "  Attach: tmux attach -t <name>"
echo "  Kill:   tmux kill-session -t <name>"
```

