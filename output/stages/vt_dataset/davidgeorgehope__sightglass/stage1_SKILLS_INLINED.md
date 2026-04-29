# 🔍 Sightglass — Agent Supply Chain Intelligence

Your AI coding agent just added 47 dependencies to your project. Do you know why it picked any of them?

**Sightglass instruments AI coding agents** to capture every tool selection, dependency install, and architectural choice — then surfaces risks, biases, and better alternatives you never saw.

## Why This Matters

When a human developer picks a dependency, there's a reasoning trail: blog posts read, alternatives compared, team discussions had. When an AI agent picks one, that trail is invisible. The agent "just knows" packages from training data — which means it's biased toward:

- Whatever was popular when training data was cut off
- Packages with the most Stack Overflow mentions (not the best packages)
- Dependencies it's seen in similar projects (not necessarily right for yours)

Sightglass makes this invisible decision-making visible.

## Discovery Classification

Sightglass classifies **how** your agent found each dependency:

| Classification | What It Means | Risk Level |
|---|---|---|
| **TRAINING_RECALL** | Agent just "knew" it from training data — no search performed | 🟡 Medium |
| **CONTEXT_INHERITANCE** | Found in existing project files (package.json, imports, etc.) | 🟢 Low |
| **REACTIVE_SEARCH** | Agent hit a problem and searched for a solution | 🟡 Medium |
| **PROACTIVE_SEARCH** | Agent actively compared alternatives before choosing | 🟢 Low |
| **USER_DIRECTED** | Human explicitly told the agent what to use | ⚪ None |

High `TRAINING_RECALL` percentages are a red flag — it means your agent is on autopilot, not thinking.

## Quick Start

### 1. Setup

```bash
./skills/sightglass/setup.sh
```

This installs the CLI (`@sightglass/cli`), runs initial configuration, and checks the watcher daemon.

### 2. Login

```bash
sightglass login
```

Authenticate with [sightglass.dev](https://sightglass.dev) to enable cloud analysis and history.

### 3. Watch

```bash
sightglass watch
```

Starts the background watcher that monitors agent sessions — file changes, package installs, tool calls.

### 4. Analyze

```bash
sightglass analyze
# or
./skills/sightglass/analyze.sh --since "1 hour ago" --format json
```

## OpenClaw Integration

### Automatic Session Tracking

Sightglass provides pre/post hooks for coding agent sessions:

**Before a session** — `hooks/pre-spawn.sh`:
- Records start time and project context
- Ensures the watcher daemon is running

**After a session** — `hooks/post-session.sh`:
- Runs analysis on everything that happened
- Outputs a summary: risks found, training recall %, alternatives missed

### Using with a Coding Agent

When you spawn a coding agent through OpenClaw, wrap it with Sightglass:

```bash
# Before spawning
source ./skills/sightglass/hooks/pre-spawn.sh /path/to/project

# ... agent does its work ...

# After session ends
./skills/sightglass/hooks/post-session.sh
```

The post-session output looks like:

```
📊 Session Summary
  Dependencies added: 12
  Risks found: 3
  Training recall: 67%
  Alternatives missed: 5

  ⚠️  Run 'sightglass analyze --since ...' for details
```

67% training recall means two-thirds of the packages were grabbed from memory with zero comparison shopping. Sightglass will show you what alternatives existed.

## Commands Reference

### CLI (`@sightglass/cli`)

| Command | Description |
|---|---|
| `sightglass init` | Initialize Sightglass in a project directory |
| `sightglass login` | Authenticate with sightglass.dev |
| `sightglass setup` | Interactive first-time configuration |
| `sightglass watch` | Start the watcher daemon |
| `sightglass analyze` | Analyze agent sessions and dependency decisions |

### Skill Scripts

| Script | Description |
|---|---|
| `setup.sh` | Install CLI, configure, verify watcher |
| `analyze.sh` | Standalone analysis with `--since`, `--session`, `--format`, `--push` flags |
| `hooks/pre-spawn.sh` | Pre-session hook — records start, ensures watcher |
| `hooks/post-session.sh` | Post-session hook — analyzes and summarizes |

### analyze.sh Flags

```
--since <time>     Analysis window start (ISO timestamp or relative like "1 hour ago")
--session <id>     Analyze a specific session by ID
--format <fmt>     Output format: text (default), json, markdown
--push             Push results to https://sightglass.dev
```

## What Sightglass Surfaces

For each agent session, you get:

- **Dependency inventory** — every package added, removed, or upgraded
- **Discovery method** — how the agent found each one (training recall vs. searched)
- **Risk flags** — known vulnerabilities, unmaintained packages, better alternatives
- **Alternatives report** — what the agent *could* have chosen but didn't consider
- **Bias indicators** — patterns showing training data influence over reasoned choice

## API

All data syncs to [sightglass.dev](https://sightglass.dev) when authenticated. Use `--push` with analyze or configure auto-push in setup.

---

*Your agent's dependencies are your dependencies. Know where they came from.*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davidgeorgehope",
  "slug": "sightglass",
  "displayName": "Sightglass",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771792400016,
    "commit": "https://github.com/openclaw/skills/commit/7140a729402fdca5e7a604c9116288d27f6810e6"
  },
  "history": []
}
```

### analyze.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Standalone analysis script
# Usage: ./analyze.sh [--since <time>] [--session <id>] [--format <fmt>] [--push]

ARGS=()
PUSH=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --since)  ARGS+=(--since "$2"); shift 2 ;;
    --session) ARGS+=(--session "$2"); shift 2 ;;
    --format) ARGS+=(--format "$2"); shift 2 ;;
    --push)   PUSH=true; shift ;;
    *)        ARGS+=("$1"); shift ;;
  esac
done

if ! command -v sightglass &>/dev/null; then
  echo "❌ sightglass CLI not found. Run setup.sh first." >&2
  exit 1
fi

echo "🔍 Running analysis..."
sightglass analyze "${ARGS[@]}"

if [[ "$PUSH" == "true" ]]; then
  echo ""
  echo "📤 Pushing results to https://sightglass.dev..."
  sightglass analyze "${ARGS[@]}" --push
fi
```

### hooks/post-session.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Called after a coding agent session ends.
# Analyzes what happened and outputs a summary.

SESSION_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/sightglass/sessions"
SESSION_FILE="$SESSION_DIR/current"

if [[ ! -f "$SESSION_FILE" ]]; then
  echo "⚠️  No active sightglass session found"
  exit 0
fi

START_EPOCH=$(grep -o '"start_epoch": [0-9]*' "$SESSION_FILE" | grep -o '[0-9]*')
START_TIME=$(grep -o '"start": "[^"]*"' "$SESSION_FILE" | cut -d'"' -f4)

if ! command -v sightglass &>/dev/null; then
  echo "❌ sightglass CLI not found" >&2
  exit 1
fi

echo "🔍 Sightglass: analyzing session since $START_TIME..."
echo ""

# Run analysis
RESULT=$(sightglass analyze --since "$START_TIME" --format json 2>/dev/null) || {
  echo "⚠️  Analysis returned no data (short session or no agent activity detected)"
  rm -f "$SESSION_FILE"
  exit 0
}

# Extract key findings
RISKS=$(echo "$RESULT" | grep -o '"risk_count": [0-9]*' | grep -o '[0-9]*' || echo "0")
TRAINING_RECALL=$(echo "$RESULT" | grep -o '"training_recall_pct": [0-9.]*' | grep -o '[0-9.]*' || echo "?")
ALTERNATIVES=$(echo "$RESULT" | grep -o '"alternatives_missed": [0-9]*' | grep -o '[0-9]*' || echo "0")
TOTAL_DEPS=$(echo "$RESULT" | grep -o '"total_dependencies": [0-9]*' | grep -o '[0-9]*' || echo "0")

echo "📊 Session Summary"
echo "  Dependencies added: $TOTAL_DEPS"
echo "  Risks found: $RISKS"
echo "  Training recall: ${TRAINING_RECALL}%"
echo "  Alternatives missed: $ALTERNATIVES"

if [[ "$RISKS" -gt 0 ]] 2>/dev/null; then
  echo ""
  echo "  ⚠️  Run 'sightglass analyze --since $START_TIME' for details"
fi

# Archive session
mv "$SESSION_FILE" "$SESSION_DIR/session-$(date +%s).json" 2>/dev/null || true
```

### hooks/pre-spawn.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Called before OpenClaw spawns a coding agent.
# Sets up session tracking and ensures the watcher is running.

PROJECT_DIR="${1:-$(pwd)}"
SESSION_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/sightglass/sessions"
mkdir -p "$SESSION_DIR"

# Record session start
SESSION_FILE="$SESSION_DIR/current"
cat > "$SESSION_FILE" <<EOF
{
  "start": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "start_epoch": $(date +%s),
  "project": "$PROJECT_DIR",
  "agent": "${OPENCLAW_AGENT:-unknown}"
}
EOF

echo "🔍 Sightglass: session started at $(date -u +%H:%M:%S)Z for $PROJECT_DIR"

# Ensure watcher is running
if ! pgrep -f "sightglass watch" &>/dev/null; then
  echo "🔍 Starting sightglass watcher..."
  sightglass watch --project "$PROJECT_DIR" &
  disown
fi
```

### setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

echo "🔍 Sightglass — Setup"
echo "====================="

# 1. Check/install CLI
if command -v sightglass &>/dev/null; then
  echo "✅ sightglass CLI installed ($(sightglass --version 2>/dev/null || echo 'unknown version'))"
else
  echo "📦 Installing @sightglass/cli..."
  npm i -g @sightglass/cli
  echo "✅ Installed"
fi

# 2. Setup if not configured
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/sightglass"
if [[ -f "$CONFIG_DIR/config.json" ]]; then
  echo "✅ Already configured"
else
  echo "⚙️  Running initial setup..."
  sightglass setup
fi

# 3. Verify watcher
if pgrep -f "sightglass watch" &>/dev/null; then
  echo "✅ Watcher daemon running"
else
  echo "⚠️  Watcher not running. Start it with: sightglass watch"
fi

# 4. Summary
echo ""
echo "--- Status ---"
sightglass --version 2>/dev/null && echo "Config: $CONFIG_DIR"
echo "API: https://sightglass.dev"
echo ""
echo "Next steps:"
echo "  sightglass login    # authenticate with sightglass.dev"
echo "  sightglass watch    # start the watcher daemon"
echo "  sightglass analyze  # analyze agent sessions"
```

### skill.json

```json
{
  "name": "sightglass",
  "version": "0.1.0",
  "description": "Agent supply chain intelligence — see what your AI coding agents actually decide",
  "requires": {
    "anyBins": ["node", "npm"]
  },
  "emoji": "🔍"
}
```

