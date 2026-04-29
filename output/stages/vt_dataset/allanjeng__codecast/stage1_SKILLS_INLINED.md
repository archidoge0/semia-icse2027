---
version: 4.1.0
name: codecast
description: Stream coding agent sessions (Claude Code, Codex, Gemini CLI, etc.) to a Discord channel in real-time via webhook. Use when invoking coding agents and wanting transparent, observable dev sessions — no black box. Parses Claude Code's stream-json output into clean formatted Discord messages showing tool calls, file writes, bash commands, and results with zero AI token burn. Use when asked to "stream to Discord", "relay agent output", or "make dev sessions visible".
metadata: {"openclaw":{"emoji":"🎬","requires":{"anyBins":["unbuffer","python3"]}}}
---

# Codecast

Live-stream coding agent sessions to Discord. Zero AI tokens burned.

## Setup

First-time setup: see [references/setup.md](references/setup.md) for webhook creation, unbuffer install, bot token, and smoke test.

## Invocation

Launch with `exec background:true`. Background exec sessions survive agent turns and OpenClaw fires `notifyOnExit` automatically when the process ends.

```bash
exec background:true command:"{baseDir}/scripts/dev-relay.sh -w ~/projects/myapp -- claude -p --dangerously-skip-permissions --output-format stream-json --verbose 'Your task here'"
```

Note the session ID from the response — use it to monitor via `process`.

### Options

| Flag | Description | Default |
|------|------------|---------|
| `-w <dir>` | Working directory | Current dir |
| `-t <sec>` | Timeout | 1800 |
| `-h <sec>` | Hang threshold | 120 |
| `-n <name>` | Agent display name | Auto-detected |
| `-r <n>` | Rate limit (posts/60s) | 25 |
| `--thread` | Post into a Discord thread | Off |
| `--skip-reads` | Hide Read tool events | Off |
| `--review <url>` | PR review mode | — |
| `--parallel <file>` | Parallel tasks mode | — |
| `--resume <dir>` | Replay session | — |

For PR review, parallel tasks, Discord bridge, and Codex structured output: see [references/advanced-modes.md](references/advanced-modes.md).

## Agent Launch Checklist

1. **Start background session** → note session ID and PID from response
2. **Post to dev channel** → announce agent name, workdir, task
3. **Write breadcrumb** for completion routing:
   ```bash
   echo '{"channel":"<invoking-channel-id>","relayDir":"<relay-dir>","pid":<PID>}' > /tmp/codecast-pending-<PID>.json
   ```
4. **Log to daily memory** → session ID, relay dir, invoking channel

The breadcrumb file tells the heartbeat precheck where to post results when the session completes. It auto-detects completion by checking if the PID is still alive.

That's it. When the process ends, OpenClaw's `notifyOnExit` fires a system event + heartbeat request. The heartbeat handler reads the result from the relay dir's `stream.jsonl` and posts to the invoking channel.

## Completion Detection

OpenClaw handles this natively:
- `tools.exec.notifyOnExit: true` (default) — system event + heartbeat on process exit
- Heartbeat precheck script detects completed sessions via `/tmp/dev-relay-sessions/`
- No cron watcher needed

**Backup:** Append this to the inner agent's prompt for an additional signal:
```
When completely finished, run: openclaw system event --text "Done: <brief summary>" --mode now
```

## Monitoring

```
process poll sessionId:<id>        # Check status
process log sessionId:<id>         # View recent output
process kill sessionId:<id>        # Stop session
```

## Agent Support

| Agent | Output Mode | Status |
|-------|------------|--------|
| Claude Code | stream-json | Full support |
| Codex | --json JSONL | Full support |
| Any CLI | Raw ANSI | Basic support |

## Session Tracking

- **Active sessions:** `/tmp/dev-relay-sessions/<PID>.json` (auto-removed on end)
- **Event logs:** `/tmp/dev-relay.XXXXXX/stream.jsonl` (7-day auto-cleanup)
- **Interactive input:** `process submit sessionId:<id> data:"message"`

## Reference Docs

- [Setup guide](references/setup.md) — first-time install, webhook, bot token
- [Advanced modes](references/advanced-modes.md) — PR review, parallel tasks, Discord bridge, Codex
- [Discord output](references/discord-output.md) — message formats, architecture, env vars, troubleshooting

## [Additional Markdown]

### README.md

# Dev Session Relay

Streams coding agent (Claude Code, Codex, Gemini CLI, etc.) sessions to Discord #dev-session, enabling interactive pair programming.

## Phase 1: Nexus-Orchestrated (Current)

Nexus spawns the coding agent via `exec pty:true background:true`, polls output via `process:log`, and relays to #dev-session via `message` tool. Allan's messages in #dev-session are forwarded to the agent via `process:submit`.

### Protocol

1. **Start:** Nexus posts session header to #dev-session (command, workdir, agent)
2. **Stream:** Poll `process:log` every ~10s, post new output chunks (batched, ANSI stripped)
3. **Input:** Allan's messages in #dev-session during active session → `process:submit`
4. **Hang detection:** No output for 120s → post warning
5. **Completion:** Post exit code + summary
6. **Kill:** Allan says `!kill` → `process:kill`

### Commands (Allan types in #dev-session)

- Any text → forwarded to agent stdin
- `!kill` → kill the agent process
- `!status` → show session status (runtime, last output)
- `!log` or `!log 50` → show last N lines of output

## Phase 2: Standalone (Future)

Requires Discord webhook URL. Script spawns agent, tails output, posts via webhook, listens for input via Discord gateway.

## Location

- Protocol docs: this file + TOOLS.md
- Helper: `relay.sh` (ANSI stripping, output batching)
- Project: `~/projects/dev-session-relay/`

### references/advanced-modes.md

# Advanced Modes

## PR Review Mode

Review a pull request with a coding agent and stream the review to Discord:

```bash
bash {baseDir}/scripts/dev-relay.sh --review https://github.com/owner/repo/pull/123
```

This will:
1. Clone the repo to a temp directory
2. Checkout the PR branch
3. Run a coding agent with a review prompt
4. Stream the review to Discord as usual
5. Optionally post the review as a `gh pr comment`

**Options:**

| Flag | Description | Default |
|------|------------|---------|
| `-a <agent>` | Agent to use (claude, codex) | claude |
| `-p <prompt>` | Custom review prompt | Standard code review |
| `-c` | Post review as `gh pr comment` | Off |

**Examples:**
```bash
# Review with default Claude Code agent
bash {baseDir}/scripts/dev-relay.sh --review https://github.com/owner/repo/pull/123

# Review with Codex, post comment, in a thread
bash {baseDir}/scripts/dev-relay.sh --thread --review https://github.com/owner/repo/pull/123 -- -a codex -c

# Custom review prompt
bash {baseDir}/scripts/dev-relay.sh --review https://github.com/owner/repo/pull/123 -- -p "Focus on security vulnerabilities"
```

## Parallel Tasks Mode

Run multiple codecast sessions concurrently:

```bash
bash {baseDir}/scripts/dev-relay.sh --parallel tasks.txt
```

**Tasks file format** (one task per line: `directory | prompt`):
```
~/projects/api | Build user authentication endpoint
~/projects/web | Add dark mode toggle to settings page
```

Each task gets its own Discord thread, relay directory, and session.

**Options:**

| Flag | Description | Default |
|------|------------|---------|
| `-a <agent>` | Agent (claude, codex) | claude |
| `--worktree` | Use git worktrees | Off |
| `-r <n>` | Rate limit per task | 25 |
| `-t <sec>` | Timeout per task | 1800 |

## Discord Bridge (Interactive)

Run a companion process that forwards Discord messages to active agent sessions:

```bash
python3 {baseDir}/scripts/discord-bridge.py --channel CHANNEL_ID --users USER_ID1,USER_ID2
```

**Commands from Discord:**

| Command | Description |
|---------|------------|
| `!status` | Show active sessions |
| `!kill <PID>` | Kill a session |
| `!log [PID]` | Show recent output |
| `!send [PID] <msg>` | Forward to agent stdin |
| *(plain text)* | Auto-forwarded if one session active |

**Requires:** `websocket-client` (`pip install websocket-client`) and a Discord bot token.

## Session Resume

Replay a previous session's events:
```bash
bash {baseDir}/scripts/dev-relay.sh --resume /tmp/dev-relay.XXXXXX
```

## Codex Structured Output

Codex CLI supports `--json` for JSONL events. Auto-detected by parse-stream.py:
```bash
bash {baseDir}/scripts/dev-relay.sh -w ~/projects/myapp -- codex exec --json --full-auto 'Fix test failures'
```

### references/discord-output.md

# What Discord Sees

## Claude Code (stream-json)
- ⚙️ Model info and permission mode
- 📝 File writes with line count and smart content preview
- ✏️ File edits
- 🖥️ Bash commands
- 📤 Bash command output (truncated to 800 chars)
- 👁️ File reads (hide with `--skip-reads`)
- 🔍 Web searches
- 💬 Assistant messages
- ✅/❌ Completion summary with turns, duration, cost, and session stats

## Codex (--json)
- ⚙️ Session thread ID
- 🖥️ Command executions
- 📤 Command output (truncated)
- 📝 File creates / ✏️ File modifications
- 🧠 Reasoning traces
- 🔍 Web searches / 🔧 MCP tool calls / 📋 Plan updates
- 💬 Agent messages
- 📊 Token usage per turn
- ✅ Session summary with cost and stats

## Other agents (raw mode)
- Output in code blocks with ANSI stripping
- Hang detection warnings
- Completion/error status

## End Summary
Every session ends with: files created/edited, bash commands run, tool usage breakdown, total cost.

## Architecture

```
scripts/
├── dev-relay.sh          # Shell entry point, process management
├── parse-stream.py       # Multi-agent JSON stream parser
├── review-pr.sh          # PR review mode (--review)
├── parallel-tasks.sh     # Parallel worktree tasks (--parallel)
├── discord-bridge.py     # Discord → stdin bridge
├── codecast-watch.sh     # PID watcher for completion detection
├── test-smoke.sh         # Pre-flight validation
├── .webhook-url          # Discord webhook URL (gitignored)
└── platforms/
    ├── __init__.py       # Platform adapter loader
    └── discord.py        # Discord webhook + thread support
```

## Environment Variables

| Variable | Description | Default |
|----------|------------|---------|
| `CODECAST_BOT_TOKEN` | Discord bot token for --thread and bridge | `.bot-token` file |
| `CODECAST_RATE_LIMIT` | Max posts per 60s | `25` |
| `BRIDGE_CHANNEL_ID` | Channel for bridge to watch | All |
| `BRIDGE_ALLOWED_USERS` | User IDs for bridge | All |

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| Garbled/empty output | Missing PTY | Ensure `unbuffer` installed |
| Agent hangs | Idle beyond threshold | Increase with `-h <sec>` |
| Webhook rate limited | Too many posts | Auto-batched; lower with `-r 15` |
| No Discord messages | Bad webhook URL | Run `test-smoke.sh` |

### references/setup.md

# First-Time Setup

Run these steps once after installing the skill.

## 1. Make scripts executable

```bash
chmod +x {baseDir}/scripts/dev-relay.sh {baseDir}/scripts/parse-stream.py
```

## 2. Create a Discord webhook

Create a webhook in the target Discord channel via Server Settings → Integrations → Webhooks.

To create via API (if the bot has MANAGE_WEBHOOKS):
```bash
curl -s -X POST "https://discord.com/api/v10/channels/<CHANNEL_ID>/webhooks" \
  -H "Authorization: Bot <BOT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name":"Codecast"}'
```

Store the webhook URL:
```bash
echo "https://discord.com/api/webhooks/<ID>/<TOKEN>" > {baseDir}/scripts/.webhook-url
chmod 600 {baseDir}/scripts/.webhook-url
```

## 3. Skip the permissions prompt (Claude Code only)

Create `~/.claude/settings.json` if it doesn't exist:
```json
{
  "permissions": {
    "defaultMode": "bypassPermissions",
    "allow": ["*"]
  }
}
```

## 4. Install unbuffer (required)

```bash
brew install expect    # macOS
apt install expect     # Linux
```

## 5. Bot token (optional, for --thread mode)

**Recommended: macOS Keychain (no plaintext on disk)**
```bash
security add-generic-password -s discord-bot-token -a codecast -w YOUR_BOT_TOKEN
```

Then export before running codecast:
```bash
export CODECAST_BOT_TOKEN=$(security find-generic-password -s discord-bot-token -a codecast -w)
```

**Fallback: file-based storage**
```bash
echo "YOUR_BOT_TOKEN" > {baseDir}/scripts/.bot-token
chmod 600 {baseDir}/scripts/.bot-token
```

## 6. Validate setup

```bash
bash {baseDir}/scripts/test-smoke.sh
```

Checks webhook reachability, required binaries, script permissions, and platform adapter loading.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "allanjeng",
  "slug": "codecast",
  "displayName": "Codecast",
  "latest": {
    "version": "4.1.0",
    "publishedAt": 1771256363947,
    "commit": "https://github.com/openclaw/skills/commit/737f66cb097f5956033c8931f37277ccd97c9c19"
  },
  "history": [
    {
      "version": "3.2.0",
      "publishedAt": 1771136962827,
      "commit": "https://github.com/openclaw/skills/commit/8a2de15987aea27345ceffcf4de1fe3fd1cc86fd"
    },
    {
      "version": "3.1.0",
      "publishedAt": 1771136246409,
      "commit": "https://github.com/openclaw/skills/commit/c0c978b744c832f22431eba5f49db1508185c772"
    },
    {
      "version": "3.0.1",
      "publishedAt": 1771111034764,
      "commit": "https://github.com/openclaw/skills/commit/b08dfde6376a88d498287263a2bf772fcc1b8a24"
    },
    {
      "version": "2.0.2",
      "publishedAt": 1770698647024,
      "commit": "https://github.com/openclaw/skills/commit/e394e4248b6b1a7993e37777b1e0372d631820f8"
    }
  ]
}
```

### scripts/codecast-watch.sh

```shell
#!/bin/bash
# codecast-watch.sh — Poll a PID until it dies, then output the session summary.
# Called by a cron job. The cron job handles posting to the right channel + self-deletion.
# Usage: codecast-watch.sh <PID> <relay-dir>
set -uo pipefail

PID="${1:?Usage: codecast-watch.sh <PID> <relay-dir>}"
RELAY_DIR="${2:?Usage: codecast-watch.sh <PID> <relay-dir>}"

# Check if process is still alive
if kill -0 "$PID" 2>/dev/null; then
  echo "STILL_RUNNING"
  exit 0
fi

# Process is dead — extract results from stream.jsonl
if [[ ! -f "$RELAY_DIR/stream.jsonl" ]]; then
  echo "DONE_NO_DATA"
  exit 0
fi

# Extract result event
python3 -c "
import json, sys
with open('$RELAY_DIR/stream.jsonl') as f:
    for line in f:
        try:
            d = json.loads(line)
            if d.get('type') == 'result':
                turns = d.get('num_turns', '?')
                dur = d.get('duration_ms', 0) // 1000
                cost = d.get('total_cost_usd', 0)
                result = d.get('result', '')[:800]
                status = '✅' if d.get('subtype') == 'success' else '❌'
                print(f'{status} **{turns} turns | {dur}s | \${cost:.2f}**')
                print()
                print(result)
                break
        except:
            pass
    else:
        print('⚠️ Session ended but no result event found in stream.jsonl')
" 2>/dev/null || echo "⚠️ Failed to parse session results"
```

### scripts/dev-relay.sh

```shell
#!/bin/bash
# dev-relay.sh — Stream coding agent output to Discord #dev-session
#
# Usage: ./dev-relay.sh [options] -- <command>
#   ./dev-relay.sh -w ~/projects/foo -- claude -p --dangerously-skip-permissions --output-format stream-json --verbose 'build a REST API'
#   ./dev-relay.sh -w ~/project -- codex exec --full-auto 'fix tests'
#
# Options:
#   -w <dir>        Working directory (default: current dir)
#   -t <seconds>    Timeout (default: 1800 = 30min)
#   -h <seconds>    Hang threshold (default: 120)
#   -i <seconds>    Post interval (default: 10)
#   -n <name>       Agent display name (auto-detected from command)
#   -P <platform>   Chat platform: discord (default). Others error until implemented.
#   -r <n>          Rate limit (posts per 60s, default: 25)
#   --thread        Post into a Discord thread (first message creates the thread)
#   --skip-reads    Hide Read tool events from relay output
#   --resume <dir>  Replay a previous session from its stream.jsonl
#   --review <url>  PR review mode: clone, review, stream (see review-pr.sh)
#   --parallel <f>  Parallel tasks mode: run tasks from file across worktrees
#
# For Claude Code: uses -p --output-format stream-json --verbose for clean JSON output
# Prerequisites: ~/.claude/settings.json with defaultMode: "bypassPermissions"

set -uo pipefail

WORKDIR="$(pwd)"
TIMEOUT=1800
HANG_THRESHOLD=120
INTERVAL=10
AGENT_NAME=""
PLATFORM="discord"
THREAD_MODE=false
SKIP_READS=false
RESUME_DIR=""
RATE_LIMIT=""
REVIEW_PR=""
PARALLEL_FILE=""

# Parse long options first, converting them to positional args for getopts
ARGS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --thread)     THREAD_MODE=true; shift ;;
    --skip-reads) SKIP_READS=true; shift ;;
    --resume)     RESUME_DIR="$2"; shift 2 ;;
    --review)     REVIEW_PR="$2"; shift 2 ;;
    --parallel)   PARALLEL_FILE="$2"; shift 2 ;;
    --)           ARGS+=("--"); shift; ARGS+=("$@"); break ;;
    *)            ARGS+=("$1"); shift ;;
  esac
done
if [ ${#ARGS[@]} -gt 0 ]; then set -- "${ARGS[@]}"; else set --; fi

while getopts "w:t:h:i:n:P:r:" opt; do
  case $opt in
    w) WORKDIR="$OPTARG" ;;
    t) TIMEOUT="$OPTARG" ;;
    h) HANG_THRESHOLD="$OPTARG" ;;
    i) INTERVAL="$OPTARG" ;;
    n) AGENT_NAME="$OPTARG" ;;
    P) PLATFORM="$OPTARG" ;;
    r) RATE_LIMIT="$OPTARG" ;;
    *) exit 1 ;;
  esac
done
shift $((OPTIND - 1))
[ "${1:-}" = "--" ] && shift

COMMAND_ARGS=("$@")
COMMAND="$*"

# Resume mode: replay from existing stream.jsonl
if [ -n "$RESUME_DIR" ]; then
  STREAM_FILE="$RESUME_DIR/stream.jsonl"
  [ ! -f "$STREAM_FILE" ] && { echo "❌ Error: $STREAM_FILE not found" >&2; exit 1; }

  SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
  WEBHOOK_URL=$(cat "$SCRIPT_DIR/.webhook-url" 2>/dev/null | tr -d '\n')
  [ -z "$WEBHOOK_URL" ] && { echo "❌ Error: .webhook-url not found" >&2; exit 1; }

  export WEBHOOK_URL AGENT_NAME PLATFORM THREAD_MODE SKIP_READS BOT_TOKEN
  export RELAY_DIR="$RESUME_DIR"
  export REPLAY_MODE=true
  [ -n "$RATE_LIMIT" ] && export CODECAST_RATE_LIMIT="$RATE_LIMIT"

  echo "🔄 Replaying session from $STREAM_FILE"
  PARSER="$SCRIPT_DIR/parse-stream.py"
  python3 "$PARSER" < "$STREAM_FILE"
  echo "Done."
  exit 0
fi

# Review mode: delegate to review-pr.sh
if [ -n "$REVIEW_PR" ]; then
  REVIEW_FLAGS=""
  [ "$THREAD_MODE" = true ] && REVIEW_FLAGS="$REVIEW_FLAGS --thread"
  [ "$SKIP_READS" = true ] && REVIEW_FLAGS="$REVIEW_FLAGS --skip-reads"
  [ -n "$RATE_LIMIT" ] && REVIEW_FLAGS="$REVIEW_FLAGS -r $RATE_LIMIT"
  [ -n "$WORKDIR" ] && [ "$WORKDIR" != "$(pwd)" ] && REVIEW_FLAGS="$REVIEW_FLAGS -w $WORKDIR"
  REVIEW_FLAGS="$REVIEW_FLAGS -t $TIMEOUT"
  # Pass remaining args as review options (e.g., -a codex, -p "custom prompt", -c)
  exec bash "$SCRIPT_DIR/review-pr.sh" $REVIEW_FLAGS "${COMMAND_ARGS[@]}" "$REVIEW_PR"
fi

# Parallel mode: delegate to parallel-tasks.sh
if [ -n "$PARALLEL_FILE" ]; then
  PARA_FLAGS=""
  [ "$THREAD_MODE" = true ] && PARA_FLAGS="$PARA_FLAGS --thread"
  [ "$SKIP_READS" = true ] && PARA_FLAGS="$PARA_FLAGS --skip-reads"
  [ -n "$RATE_LIMIT" ] && PARA_FLAGS="$PARA_FLAGS -r $RATE_LIMIT"
  PARA_FLAGS="$PARA_FLAGS -t $TIMEOUT"
  exec bash "$SCRIPT_DIR/parallel-tasks.sh" $PARA_FLAGS "$PARALLEL_FILE"
fi

[ -z "$COMMAND" ] && { echo "Usage: dev-relay.sh [options] -- <command>" >&2; exit 1; }

# Auto-detect agent name and mode
IS_CLAUDE=false
IS_CODEX=false
if [ -z "$AGENT_NAME" ]; then
  case "$COMMAND" in
    claude*) AGENT_NAME="Claude Code"; IS_CLAUDE=true ;;
    codex*)  AGENT_NAME="Codex"; IS_CODEX=true ;;
    gemini*) AGENT_NAME="Gemini CLI" ;;
    pi*)     AGENT_NAME="Pi Agent" ;;
    *)       AGENT_NAME="Agent" ;;
  esac
fi
# Detect if Codex command includes --json for structured parsing
if [ "$IS_CODEX" = true ]; then
  case "$COMMAND" in
    *--json*|*--experimental-json*) IS_CODEX_JSON=true ;;
    *) IS_CODEX_JSON=false ;;
  esac
else
  IS_CODEX_JSON=false
fi

# Webhook
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WEBHOOK_URL=$(cat "$SCRIPT_DIR/.webhook-url" 2>/dev/null | tr -d '\n')
[ -z "$WEBHOOK_URL" ] && { echo "❌ Error: .webhook-url not found in $SCRIPT_DIR" >&2; echo "  Create it: echo 'https://discord.com/api/webhooks/ID/TOKEN' > $SCRIPT_DIR/.webhook-url" >&2; exit 1; }

# Validate webhook URL (GET returns 200 for valid webhooks)
if ! curl -s -o /dev/null -w "%{http_code}" "$WEBHOOK_URL" 2>/dev/null | grep -q "^200$"; then
  echo "❌ Error: Webhook URL appears invalid or unreachable" >&2
  echo "  Check: $SCRIPT_DIR/.webhook-url" >&2
  exit 1
fi

# Check unbuffer for Claude Code
if [ "$IS_CLAUDE" = true ] && ! command -v unbuffer &>/dev/null; then
  echo "❌ Error: 'unbuffer' not found (required for Claude Code streaming)" >&2
  echo "  Install: brew install expect (macOS) or apt install expect (Linux)" >&2
  exit 1
fi

# Bot token (optional, needed for --thread mode in text channels)
# Priority: CODECAST_BOT_TOKEN env var > macOS Keychain > .bot-token file
BOT_TOKEN="${CODECAST_BOT_TOKEN:-}"
if [ -z "$BOT_TOKEN" ] && command -v security &>/dev/null; then
  BOT_TOKEN=$(security find-generic-password -s discord-bot-token -a codecast -w 2>/dev/null || true)
fi
if [ -z "$BOT_TOKEN" ]; then
  BOT_TOKEN=$(cat "$SCRIPT_DIR/.bot-token" 2>/dev/null | tr -d '\n')
fi
if [ "$THREAD_MODE" = true ] && [ -z "$BOT_TOKEN" ]; then
  echo "⚠️  Warning: --thread requires a bot token for text channels" >&2
  echo "  Create: echo 'YOUR_BOT_TOKEN' > $SCRIPT_DIR/.bot-token" >&2
  echo "  Falling back to non-thread mode" >&2
  THREAD_MODE=false
fi

# Cleanup stale relay dirs (>7 days)
find /tmp -maxdepth 1 -name 'dev-relay.*' -type d -mtime +7 -exec rm -rf {} + 2>/dev/null || true

# Temp workspace
RELAY_DIR=$(mktemp -d /tmp/dev-relay.XXXXXX)
OUTPUT_FILE="$RELAY_DIR/output.log"
touch "$OUTPUT_FILE"

echo "📂 Relay: $RELAY_DIR"
echo "🚀 $AGENT_NAME | 📁 $WORKDIR | 🎯 $PLATFORM"

# --- Discord posting (used for start message from bash, before parser takes over) ---
post() {
  local msg="$1" name="${2:-$AGENT_NAME}"
  [ ${#msg} -gt 1950 ] && msg="${msg:0:1900}…*(truncated)*"
  local jmsg jname
  jmsg=$(python3 -c "import json,sys;print(json.dumps(sys.stdin.read()))" <<< "$msg")
  jname=$(python3 -c "import json;print(json.dumps('$name'))")
  curl -s -X POST "$WEBHOOK_URL" \
    -H "Content-Type: application/json" \
    -d "{\"content\":${jmsg},\"username\":${jname}}" -o /dev/null 2>/dev/null || true
}

PARSER="$SCRIPT_DIR/parse-stream.py"

# --- Start ---
post "🚀 **${AGENT_NAME} Session Started**
\`\`\`
${COMMAND}
\`\`\`
📁 \`${WORKDIR}\` | ⏱️ ${TIMEOUT}s timeout"

cd "$WORKDIR"

# Write command to temp script to preserve quoting
CMD_FILE="$RELAY_DIR/cmd.sh"
printf '#!/bin/bash\ncd "%s"\n' "$WORKDIR" > "$CMD_FILE"
printf '%q ' "${COMMAND_ARGS[@]}" >> "$CMD_FILE"
printf '\n' >> "$CMD_FILE"
chmod +x "$CMD_FILE"

# Save session info (per-PID for concurrent session support)
SESSION_DIR="/tmp/dev-relay-sessions"
mkdir -p "$SESSION_DIR"
SESSION_FILE="$SESSION_DIR/$$.json"
cat > "$SESSION_FILE" <<EOF
{"pid":$$,"command":"$COMMAND","workdir":"$WORKDIR","agent":"$AGENT_NAME","relayDir":"$RELAY_DIR","platform":"$PLATFORM","startTime":"$(date -u +%Y-%m-%dT%H:%M:%SZ)"}
EOF

if [ "$IS_CLAUDE" = true ] || [ "$IS_CODEX_JSON" = true ]; then
  # Structured output: pipe through parse-stream.py
  # Claude Code: stream-json via unbuffer PTY
  # Codex: --json JSONL events (no unbuffer needed)
  export WEBHOOK_URL AGENT_NAME PLATFORM THREAD_MODE SKIP_READS BOT_TOKEN
  export RELAY_DIR
  [ -n "$RATE_LIMIT" ] && export CODECAST_RATE_LIMIT="$RATE_LIMIT"
  cd "$WORKDIR"
  if [ "$IS_CLAUDE" = true ]; then
    unbuffer bash "$CMD_FILE" 2>/dev/null | python3 "$PARSER" &
  else
    bash "$CMD_FILE" 2>/dev/null | python3 "$PARSER" &
  fi
  RELAY_PID=$!

  # Wait with timeout
  START=$(date +%s)
  while kill -0 "$RELAY_PID" 2>/dev/null; do
    NOW=$(date +%s)
    if [ $((NOW - START)) -ge "$TIMEOUT" ]; then
      post "⏰ **Timed out** after ${TIMEOUT}s"
      kill "$RELAY_PID" 2>/dev/null
      break
    fi
    sleep 5
  done
  wait "$RELAY_PID" 2>/dev/null
else
  # Non-Claude agents: use raw output relay with ANSI stripping
  script -q "$OUTPUT_FILE" "$CMD_FILE" &
  AGENT_PID=$!
  echo "$AGENT_PID" > "$RELAY_DIR/agent.pid"

  cleanup() {
    if kill -0 "$AGENT_PID" 2>/dev/null; then
      kill "$AGENT_PID" 2>/dev/null; sleep 1; kill -9 "$AGENT_PID" 2>/dev/null
    fi
  }
  trap cleanup EXIT

  START=$(date +%s)
  LAST_OUT_TIME=$START
  LAST_OFFSET=0
  HANG_WARNED=false

  while true; do
    NOW=$(date +%s)
    ELAPSED=$((NOW - START))
    [ "$ELAPSED" -ge "$TIMEOUT" ] && { post "⏰ **Timed out** after ${TIMEOUT}s"; kill "$AGENT_PID" 2>/dev/null; break; }

    ALIVE=true
    kill -0 "$AGENT_PID" 2>/dev/null || ALIVE=false

    FSIZE=$(stat -f%z "$OUTPUT_FILE" 2>/dev/null || echo 0)
    if [ "$FSIZE" -gt "$LAST_OFFSET" ]; then
      LAST_OUT_TIME=$NOW; HANG_WARNED=false
      RAW=$(dd if="$OUTPUT_FILE" bs=1 skip="$LAST_OFFSET" count=$((FSIZE - LAST_OFFSET)) 2>/dev/null)
      LAST_OFFSET=$FSIZE
      CLEAN=$(echo "$RAW" | sed 's/\x1b\[[0-9;]*[a-zA-Z]//g; s/\x1b\][^\x07]*\x07//g; s/\r//g' | tr -d '\000' | head -c 1800)
      [ -n "$CLEAN" ] && post "\`\`\`\n${CLEAN}\n\`\`\`"
    fi

    if [ "$ALIVE" = false ]; then
      sleep 2
      FSIZE=$(stat -f%z "$OUTPUT_FILE" 2>/dev/null || echo 0)
      if [ "$FSIZE" -gt "$LAST_OFFSET" ]; then
        RAW=$(dd if="$OUTPUT_FILE" bs=1 skip="$LAST_OFFSET" 2>/dev/null)
        CLEAN=$(echo "$RAW" | sed 's/\x1b\[[0-9;]*[a-zA-Z]//g; s/\r//g' | tr -d '\000' | head -c 1800)
        [ -n "$CLEAN" ] && post "\`\`\`\n${CLEAN}\n\`\`\`"
      fi
      wait "$AGENT_PID" 2>/dev/null; EC=$?
      M=$((ELAPSED / 60)); S=$((ELAPSED % 60))
      [ "$EC" -eq 0 ] && post "✅ **Completed** (exit: ${EC}, ${M}m${S}s)" || post "❌ **Ended** (exit: ${EC}, ${M}m${S}s)"
      break
    fi

    SILENT=$((NOW - LAST_OUT_TIME))
    if [ "$SILENT" -ge "$HANG_THRESHOLD" ] && [ "$HANG_WARNED" = false ]; then
      post "⚠️ **No output for ${SILENT}s** — may be stuck"; HANG_WARNED=true
    fi
    sleep "$INTERVAL"
  done
fi

# Post completion to Discord via webhook (most reliable — no OpenClaw middleman)
if [ -f "$SCRIPT_DIR/.webhook-url" ]; then
  WEBHOOK_URL=$(cat "$SCRIPT_DIR/.webhook-url")
  DURATION=$(($(date +%s) - $(date -j -f "%Y-%m-%dT%H:%M:%S" "${START_ISO%Z}" +%s 2>/dev/null || echo $SECONDS)))
  curl -s -H "Content-Type: application/json" \
    -d "{\"content\":\"✅ **Codecast session completed** — ${AGENT_NAME} finished in \`${WORKDIR}\` (${DURATION}s)\"}" \
    "$WEBHOOK_URL" >/dev/null 2>&1 || true
fi
# Also notify OpenClaw main session (fires on next heartbeat)
openclaw system event --text "Codecast done: ${AGENT_NAME} session finished in ${WORKDIR}" 2>/dev/null || true
rm -f "$SESSION_FILE" 2>/dev/null
echo "Done."
```

### scripts/discord-bridge.py

```python
#!/usr/bin/env python3
"""Discord → stdin bridge for codecast sessions.

Connects to Discord gateway, watches a configured channel for messages from
allowed users, and forwards them to active codecast agent sessions via stdin.

Runs as a companion process alongside dev-relay.sh.

Usage:
    python3 discord-bridge.py [--channel CHANNEL_ID] [--users USER_ID,...] [--verbose]

Environment:
    CODECAST_BOT_TOKEN   Discord bot token (or macOS Keychain: discord-bot-token/codecast)
    BRIDGE_CHANNEL_ID    Discord channel ID to watch
    BRIDGE_ALLOWED_USERS Comma-separated Discord user IDs (empty = all users)

Commands (from Discord):
    !status   Show active codecast sessions
    !kill     Kill a session:  !kill <PID>
    !log      Show recent output:  !log [PID]
    !send     Forward text to agent stdin:  !send [PID] <message>
    (default) If only one session active, plain messages forwarded to it

Session data read from: /tmp/dev-relay-sessions/<PID>.json
"""

import json
import os
import signal
import subprocess
import sys
import threading
import time
import websocket  # pip install websocket-client

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SESSION_DIR = "/tmp/dev-relay-sessions"


def get_bot_token():
    """Get bot token from env, keychain, or file."""
    token = os.environ.get("CODECAST_BOT_TOKEN", "")
    if token:
        return token
    # Try macOS Keychain
    try:
        result = subprocess.run(
            ["security", "find-generic-password", "-s", "discord-bot-token", "-a", "codecast", "-w"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (subprocess.TimeoutExpired, OSError):
        pass
    # Try file
    script_dir = os.path.dirname(os.path.abspath(__file__))
    token_file = os.path.join(script_dir, ".bot-token")
    if os.path.exists(token_file):
        with open(token_file) as f:
            return f.read().strip()
    return ""


BOT_TOKEN = get_bot_token()
CHANNEL_ID = os.environ.get("BRIDGE_CHANNEL_ID", "")
ALLOWED_USERS = set(filter(None, os.environ.get("BRIDGE_ALLOWED_USERS", "").split(",")))
VERBOSE = "--verbose" in sys.argv or "-v" in sys.argv

# Parse CLI args
for i, arg in enumerate(sys.argv[1:], 1):
    if arg == "--channel" and i < len(sys.argv) - 1:
        CHANNEL_ID = sys.argv[i + 1]
    elif arg == "--users" and i < len(sys.argv) - 1:
        ALLOWED_USERS = set(filter(None, sys.argv[i + 1].split(",")))


def log(msg):
    if VERBOSE:
        print(f"[bridge] {msg}", flush=True)


# ---------------------------------------------------------------------------
# Session management
# ---------------------------------------------------------------------------

def get_active_sessions():
    """Read active codecast sessions from /tmp/dev-relay-sessions/."""
    sessions = {}
    if not os.path.isdir(SESSION_DIR):
        return sessions
    for fname in os.listdir(SESSION_DIR):
        if not fname.endswith(".json"):
            continue
        fpath = os.path.join(SESSION_DIR, fname)
        try:
            with open(fpath) as f:
                data = json.load(f)
            pid = data.get("pid")
            # Check if process is still alive
            if pid:
                try:
                    os.kill(pid, 0)
                    sessions[str(pid)] = data
                except OSError:
                    # Process dead, clean up stale file
                    os.remove(fpath)
        except (json.JSONDecodeError, OSError):
            continue
    return sessions


def send_to_stdin(pid, message):
    """Send a message to an agent's stdin via /proc or write pipe."""
    # Try writing to /proc/<pid>/fd/0 (Linux) or use process:submit pattern
    # Most reliable: write to the relay dir's input fifo if it exists
    sessions = get_active_sessions()
    session = sessions.get(str(pid))
    if not session:
        return False, "Session not found"

    relay_dir = session.get("relayDir", "")
    input_pipe = os.path.join(relay_dir, "input.pipe") if relay_dir else ""

    # Try named pipe first
    if input_pipe and os.path.exists(input_pipe):
        try:
            with open(input_pipe, "w") as f:
                f.write(message + "\n")
            return True, "Sent via pipe"
        except OSError as e:
            return False, f"Pipe error: {e}"

    # Fallback: try /proc fd (Linux only)
    stdin_path = f"/proc/{pid}/fd/0"
    if os.path.exists(stdin_path):
        try:
            with open(stdin_path, "w") as f:
                f.write(message + "\n")
            return True, "Sent via /proc"
        except OSError as e:
            return False, f"/proc error: {e}"

    return False, "No input method available (pipe or /proc)"


def kill_session(pid):
    """Kill a codecast session."""
    try:
        pid = int(pid)
        os.kill(pid, signal.SIGTERM)
        time.sleep(1)
        try:
            os.kill(pid, 0)
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass
        return True, f"Session {pid} terminated"
    except (ValueError, OSError) as e:
        return False, f"Failed to kill {pid}: {e}"


def get_recent_log(pid):
    """Get recent output from a session's relay dir."""
    sessions = get_active_sessions()
    session = sessions.get(str(pid))
    if not session:
        return None, "Session not found"
    relay_dir = session.get("relayDir", "")
    if not relay_dir:
        return None, "No relay dir"

    # Try stream.jsonl for structured output
    stream_path = os.path.join(relay_dir, "stream.jsonl")
    if os.path.exists(stream_path):
        try:
            with open(stream_path) as f:
                lines = f.readlines()
            # Get last 5 events
            recent = lines[-5:] if len(lines) > 5 else lines
            entries = []
            for line in recent:
                try:
                    evt = json.loads(line.strip())
                    etype = evt.get("type", "?")
                    entries.append(f"[{etype}]")
                except json.JSONDecodeError:
                    pass
            return "\n".join(entries), None
        except OSError:
            pass

    # Fallback to output.log
    output_path = os.path.join(relay_dir, "output.log")
    if os.path.exists(output_path):
        try:
            with open(output_path) as f:
                content = f.read()
            return content[-500:] if len(content) > 500 else content, None
        except OSError:
            pass

    return None, "No log files found"


# ---------------------------------------------------------------------------
# Discord API helper
# ---------------------------------------------------------------------------

def discord_api_post(endpoint, payload):
    """POST to Discord REST API."""
    try:
        result = subprocess.run(
            ["curl", "-s", "-X", "POST",
             f"https://discord.com/api/v10{endpoint}",
             "-H", f"Authorization: Bot {BOT_TOKEN}",
             "-H", "Content-Type: application/json",
             "-d", json.dumps(payload)],
            capture_output=True, text=True, timeout=10
        )
        if result.stdout:
            return json.loads(result.stdout)
    except (subprocess.TimeoutExpired, OSError, json.JSONDecodeError):
        pass
    return {}


def reply(channel_id, content):
    """Send a reply message to the Discord channel."""
    content = content[:1900]
    discord_api_post(f"/channels/{channel_id}/messages", {"content": content})


# ---------------------------------------------------------------------------
# Message handler
# ---------------------------------------------------------------------------

def handle_message(data):
    """Process an incoming Discord message."""
    # Ignore bot messages
    author = data.get("author", {})
    if author.get("bot"):
        return

    channel_id = data.get("channel_id", "")
    user_id = author.get("id", "")
    content = data.get("content", "").strip()

    # Check channel filter
    if CHANNEL_ID and channel_id != CHANNEL_ID:
        return

    # Check user filter
    if ALLOWED_USERS and user_id not in ALLOWED_USERS:
        return

    if not content:
        return

    log(f"Message from {author.get('username', '?')}: {content[:100]}")

    # --- Command: !status ---
    if content.lower() == "!status":
        sessions = get_active_sessions()
        if not sessions:
            reply(channel_id, "📭 No active codecast sessions")
            return
        lines = ["📡 **Active Sessions:**"]
        for pid, s in sessions.items():
            agent = s.get("agent", "?")
            workdir = s.get("workdir", "?")
            start = s.get("startTime", "?")
            lines.append(f"  `{pid}` — {agent} | `{workdir}` | {start}")
        reply(channel_id, "\n".join(lines))
        return

    # --- Command: !kill <PID> ---
    if content.lower().startswith("!kill"):
        parts = content.split()
        if len(parts) < 2:
            reply(channel_id, "Usage: `!kill <PID>`")
            return
        ok, msg = kill_session(parts[1])
        reply(channel_id, f"{'✅' if ok else '❌'} {msg}")
        return

    # --- Command: !log [PID] ---
    if content.lower().startswith("!log"):
        parts = content.split()
        sessions = get_active_sessions()
        if len(parts) >= 2:
            pid = parts[1]
        elif len(sessions) == 1:
            pid = list(sessions.keys())[0]
        else:
            reply(channel_id, "Usage: `!log <PID>` (multiple sessions active)")
            return
        log_content, err = get_recent_log(pid)
        if err:
            reply(channel_id, f"❌ {err}")
        else:
            reply(channel_id, f"📜 Recent log for `{pid}`:\n```\n{log_content}\n```")
        return

    # --- Command: !send [PID] <message> ---
    if content.lower().startswith("!send"):
        parts = content.split(None, 2)
        sessions = get_active_sessions()
        if len(parts) >= 3:
            pid, message = parts[1], parts[2]
        elif len(parts) == 2 and len(sessions) == 1:
            pid = list(sessions.keys())[0]
            message = parts[1]
        else:
            reply(channel_id, "Usage: `!send [PID] <message>`")
            return
        ok, msg = send_to_stdin(pid, message)
        reply(channel_id, f"{'✅' if ok else '❌'} {msg}")
        return

    # --- Default: forward plain message to sole active session ---
    sessions = get_active_sessions()
    if len(sessions) == 1:
        pid = list(sessions.keys())[0]
        ok, msg = send_to_stdin(pid, content)
        if ok:
            reply(channel_id, f"📨 Forwarded to session `{pid}`")
        else:
            reply(channel_id, f"⚠️ {msg}")


# ---------------------------------------------------------------------------
# Discord Gateway (WebSocket)
# ---------------------------------------------------------------------------

GATEWAY_URL = "wss://gateway.discord.gg/?v=10&encoding=json"
_heartbeat_interval = None
_sequence = None
_ws = None


def send_heartbeat():
    """Send gateway heartbeat."""
    global _ws, _sequence
    while True:
        if _heartbeat_interval and _ws:
            try:
                _ws.send(json.dumps({"op": 1, "d": _sequence}))
                log("Heartbeat sent")
            except Exception:
                break
        time.sleep(_heartbeat_interval / 1000 if _heartbeat_interval else 30)


def on_message(ws, raw):
    global _heartbeat_interval, _sequence
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return

    op = data.get("op")
    seq = data.get("s")
    if seq is not None:
        _sequence = seq

    # Hello — start heartbeat
    if op == 10:
        _heartbeat_interval = data["d"]["heartbeat_interval"]
        log(f"Gateway hello, heartbeat interval: {_heartbeat_interval}ms")
        # Send Identify
        ws.send(json.dumps({
            "op": 2,
            "d": {
                "token": BOT_TOKEN,
                "intents": 1 << 9 | 1 << 15,  # GUILD_MESSAGES + MESSAGE_CONTENT
                "properties": {
                    "os": "linux",
                    "browser": "codecast-bridge",
                    "device": "codecast-bridge",
                }
            }
        }))
        # Start heartbeat thread
        hb = threading.Thread(target=send_heartbeat, daemon=True)
        hb.start()

    # Heartbeat ACK
    elif op == 11:
        log("Heartbeat ACK")

    # Dispatch
    elif op == 0:
        event_type = data.get("t", "")
        if event_type == "READY":
            user = data["d"].get("user", {})
            log(f"Connected as {user.get('username', '?')}#{user.get('discriminator', '?')}")
            print(f"🔗 Discord bridge connected as {user.get('username', '?')}", flush=True)
        elif event_type == "MESSAGE_CREATE":
            handle_message(data.get("d", {}))


def on_error(ws, error):
    print(f"[bridge] WebSocket error: {error}", file=sys.stderr, flush=True)


def on_close(ws, close_code, close_msg):
    print(f"[bridge] WebSocket closed: {close_code} {close_msg}", flush=True)


def on_open(ws):
    log("WebSocket connected")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    global _ws

    if not BOT_TOKEN:
        print("❌ Error: No bot token found", file=sys.stderr)
        print("  Set CODECAST_BOT_TOKEN env var or add to macOS Keychain:", file=sys.stderr)
        print("  security add-generic-password -s discord-bot-token -a codecast -w YOUR_TOKEN", file=sys.stderr)
        sys.exit(1)

    if not CHANNEL_ID:
        print("⚠️  Warning: No BRIDGE_CHANNEL_ID set — listening on all channels", file=sys.stderr)

    print(f"🌉 Starting Discord bridge...", flush=True)
    print(f"   Channel: {CHANNEL_ID or 'all'}", flush=True)
    print(f"   Allowed users: {', '.join(ALLOWED_USERS) if ALLOWED_USERS else 'all'}", flush=True)
    print(f"   Session dir: {SESSION_DIR}", flush=True)

    while True:
        try:
            _ws = websocket.WebSocketApp(
                GATEWAY_URL,
                on_open=on_open,
                on_message=on_message,
                on_error=on_error,
                on_close=on_close,
            )
            _ws.run_forever()
        except KeyboardInterrupt:
            print("\n🛑 Bridge stopped", flush=True)
            sys.exit(0)
        except Exception as e:
            print(f"[bridge] Connection error: {e}, reconnecting in 5s...", file=sys.stderr, flush=True)
            time.sleep(5)


if __name__ == "__main__":
    main()
```

### scripts/parallel-tasks.sh

```shell
#!/bin/bash
# parallel-tasks.sh — Run multiple codecast sessions across git worktrees
#
# Usage: ./parallel-tasks.sh [options] <tasks-file>
#
# Tasks file format (one task per line):
#   <working-dir> | <prompt>
#   ~/projects/api | Build user authentication
#   ~/projects/web | Add dark mode toggle
#
# Lines starting with # are ignored. Empty lines are ignored.
#
# Options:
#   -t <sec>       Timeout per task (default: 1800)
#   -r <n>         Rate limit per task (default: 25)
#   -a <agent>     Agent: claude (default), codex
#   --thread       Each task gets its own Discord thread
#   --skip-reads   Hide Read events
#   --worktree     Use git worktrees instead of separate repos
#
# Each task runs in its own relay session. All post to the same Discord channel
# but in separate threads (when --thread is used). A summary message is posted
# when all tasks complete.

set -uo pipefail

TIMEOUT=1800
RATE_LIMIT=""
AGENT="claude"
THREAD_MODE=false
SKIP_READS=false
USE_WORKTREE=false

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Parse options
ARGS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --thread)     THREAD_MODE=true; shift ;;
    --skip-reads) SKIP_READS=true; shift ;;
    --worktree)   USE_WORKTREE=true; shift ;;
    -t) TIMEOUT="$2"; shift 2 ;;
    -r) RATE_LIMIT="$2"; shift 2 ;;
    -a) AGENT="$2"; shift 2 ;;
    -*) echo "Unknown option: $1" >&2; exit 1 ;;
    *)  ARGS+=("$1"); shift ;;
  esac
done

TASKS_FILE="${ARGS[0]:-}"
[ -z "$TASKS_FILE" ] && { echo "Usage: parallel-tasks.sh [options] <tasks-file>" >&2; exit 1; }
[ ! -f "$TASKS_FILE" ] && { echo "❌ Error: Tasks file not found: $TASKS_FILE" >&2; exit 1; }

# Read tasks
declare -a TASK_DIRS
declare -a TASK_PROMPTS
declare -a TASK_NAMES

TASK_COUNT=0
while IFS= read -r line || [ -n "$line" ]; do
  # Skip comments and empty lines
  line=$(echo "$line" | sed 's/#.*//' | xargs)
  [ -z "$line" ] && continue

  # Parse: dir | prompt
  TASK_DIR=$(echo "$line" | cut -d'|' -f1 | xargs)
  TASK_PROMPT=$(echo "$line" | cut -d'|' -f2- | xargs)

  [ -z "$TASK_DIR" ] || [ -z "$TASK_PROMPT" ] && {
    echo "⚠️  Skipping invalid line: $line" >&2
    continue
  }

  # Expand ~ in path
  TASK_DIR="${TASK_DIR/#\~/$HOME}"

  TASK_DIRS+=("$TASK_DIR")
  TASK_PROMPTS+=("$TASK_PROMPT")
  TASK_NAMES+=("$(basename "$TASK_DIR")")
  TASK_COUNT=$((TASK_COUNT + 1))
done < "$TASKS_FILE"

[ "$TASK_COUNT" -eq 0 ] && { echo "❌ Error: No valid tasks found in $TASKS_FILE" >&2; exit 1; }

echo "🚀 Starting $TASK_COUNT parallel codecast sessions"
echo "  Agent: $AGENT | Timeout: ${TIMEOUT}s | Thread: $THREAD_MODE"
echo ""

# Webhook for summary message
WEBHOOK_URL=$(cat "$SCRIPT_DIR/.webhook-url" 2>/dev/null | tr -d '\n')

post_summary() {
  local msg="$1"
  [ ${#msg} -gt 1950 ] && msg="${msg:0:1900}…*(truncated)*"
  local jmsg
  jmsg=$(python3 -c "import json,sys;print(json.dumps(sys.stdin.read()))" <<< "$msg")
  curl -s -X POST "$WEBHOOK_URL" \
    -H "Content-Type: application/json" \
    -d "{\"content\":${jmsg},\"username\":\"Codecast Parallel\"}" -o /dev/null 2>/dev/null || true
}

# Post start message
TASK_LIST=""
for i in $(seq 0 $((TASK_COUNT - 1))); do
  TASK_LIST="${TASK_LIST}\n  ${i+1}. \`${TASK_NAMES[$i]}\` — ${TASK_PROMPTS[$i]:0:60}"
done
post_summary "🔀 **Parallel Session Started** — $TASK_COUNT tasks$(echo -e "$TASK_LIST")"

# Launch all tasks
declare -a PIDS
declare -a RELAY_DIRS

for i in $(seq 0 $((TASK_COUNT - 1))); do
  TASK_DIR="${TASK_DIRS[$i]}"
  TASK_PROMPT="${TASK_PROMPTS[$i]}"
  TASK_NAME="${TASK_NAMES[$i]}"

  # Setup worktree if requested
  WORK_DIR="$TASK_DIR"
  if [ "$USE_WORKTREE" = true ] && [ -d "$TASK_DIR/.git" ]; then
    WT_DIR="/tmp/codecast-wt-${TASK_NAME}-$$"
    BRANCH="codecast-${TASK_NAME}-$$"
    (cd "$TASK_DIR" && git worktree add "$WT_DIR" -b "$BRANCH" HEAD 2>/dev/null)
    if [ $? -eq 0 ]; then
      WORK_DIR="$WT_DIR"
      echo "  📂 Worktree: $WT_DIR (branch: $BRANCH)"
    else
      echo "  ⚠️  Worktree failed for $TASK_NAME, using original dir" >&2
    fi
  fi

  # Build agent command
  COMPLETION_MSG="When completely finished, run: openclaw system event --text 'Done: ${TASK_NAME} - task complete' --mode now"
  case "$AGENT" in
    claude*)
      AGENT_CMD="claude -p --dangerously-skip-permissions --output-format stream-json --verbose '${TASK_PROMPT}. ${COMPLETION_MSG}'"
      ;;
    codex*)
      AGENT_CMD="codex exec --json --full-auto '${TASK_PROMPT}. ${COMPLETION_MSG}'"
      ;;
    *)
      AGENT_CMD="${AGENT} '${TASK_PROMPT}'"
      ;;
  esac

  # Build relay flags
  RELAY_FLAGS="-w $WORK_DIR -t $TIMEOUT -n '${AGENT} [$TASK_NAME]'"
  # Always use threads for parallel so tasks don't interleave
  RELAY_FLAGS="$RELAY_FLAGS --thread"
  [ "$SKIP_READS" = true ] && RELAY_FLAGS="$RELAY_FLAGS --skip-reads"
  [ -n "$RATE_LIMIT" ] && RELAY_FLAGS="$RELAY_FLAGS -r $RATE_LIMIT"

  echo "  🚀 Task $((i + 1))/$TASK_COUNT: $TASK_NAME"

  # Launch in background
  eval "bash '$SCRIPT_DIR/dev-relay.sh' $RELAY_FLAGS -- $AGENT_CMD" &
  PIDS+=($!)

  # Small stagger to avoid webhook collision on thread creation
  sleep 2
done

echo ""
echo "⏳ Waiting for $TASK_COUNT tasks to complete..."

# Wait for all and collect exit codes
declare -a EXIT_CODES
FAILED=0
SUCCEEDED=0

for i in $(seq 0 $((TASK_COUNT - 1))); do
  wait "${PIDS[$i]}" 2>/dev/null
  EC=$?
  EXIT_CODES+=($EC)
  if [ "$EC" -eq 0 ]; then
    SUCCEEDED=$((SUCCEEDED + 1))
    echo "  ✅ Task $((i + 1)) (${TASK_NAMES[$i]}): completed"
  else
    FAILED=$((FAILED + 1))
    echo "  ❌ Task $((i + 1)) (${TASK_NAMES[$i]}): failed (exit $EC)"
  fi
done

# Cleanup worktrees
if [ "$USE_WORKTREE" = true ]; then
  for i in $(seq 0 $((TASK_COUNT - 1))); do
    TASK_DIR="${TASK_DIRS[$i]}"
    TASK_NAME="${TASK_NAMES[$i]}"
    WT_DIR="/tmp/codecast-wt-${TASK_NAME}-$$"
    BRANCH="codecast-${TASK_NAME}-$$"
    if [ -d "$WT_DIR" ]; then
      (cd "$TASK_DIR" && git worktree remove "$WT_DIR" --force 2>/dev/null)
      (cd "$TASK_DIR" && git branch -D "$BRANCH" 2>/dev/null)
    fi
  done
fi

# Post summary
SUMMARY="🏁 **Parallel Session Complete**\n"
SUMMARY="${SUMMARY}  ✅ ${SUCCEEDED} succeeded | ❌ ${FAILED} failed | Total: ${TASK_COUNT}\n"
for i in $(seq 0 $((TASK_COUNT - 1))); do
  ICON="✅"
  [ "${EXIT_CODES[$i]}" -ne 0 ] && ICON="❌"
  SUMMARY="${SUMMARY}\n  ${ICON} \`${TASK_NAMES[$i]}\` — ${TASK_PROMPTS[$i]:0:60}"
done

post_summary "$(echo -e "$SUMMARY")"

echo ""
echo "Done. $SUCCEEDED/$TASK_COUNT tasks succeeded."
[ "$FAILED" -gt 0 ] && exit 1
exit 0
```

### scripts/parse-stream.py

```python
#!/usr/bin/env python3
import sys, io
# Prevent UnicodeEncodeError on surrogate characters in agent output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, errors='replace')
"""Parse coding agent stream output and post to a chat platform.

Reads JSON lines from stdin — supports Claude Code's --output-format stream-json
and Codex CLI's --json (JSONL events) — formats them into human-readable messages,
and posts via a platform adapter.

Features:
  - Multi-agent parsing (Claude Code stream-json, Codex --json)
  - Platform abstraction (discord by default, extensible)
  - Smart file content preview (first/last lines for large files)
  - Bash command stdout capture
  - Rate limiting (25 posts/60s with batching)
  - Cumulative cost tracking
  - Noise filtering (--skip-reads via SKIP_READS env)
  - End-of-session summary
  - Raw stream logging for session resume
"""

import json
import sys
import os
import time

# ---------------------------------------------------------------------------
# Platform setup — load the appropriate adapter (discord, slack, etc.)
# ---------------------------------------------------------------------------
# Add scripts/ dir to path so platforms package is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from platforms import get_platform

platform = get_platform()  # reads PLATFORM env var, defaults to "discord"

# ---------------------------------------------------------------------------
# Configuration from environment
# ---------------------------------------------------------------------------
skip_reads = os.environ.get("SKIP_READS", "false").lower() == "true"
relay_dir = os.environ.get("RELAY_DIR", "")

# ---------------------------------------------------------------------------
# Rate limiter — configurable via CODECAST_RATE_LIMIT env (default: 25 posts/60s)
# ---------------------------------------------------------------------------
RATE_LIMIT = int(os.environ.get("CODECAST_RATE_LIMIT", "25"))
RATE_WINDOW = 60  # seconds

_post_times = []      # timestamps of recent posts
_batch_queue = []     # messages queued while rate-limited


def _flush_batch():
    """Post all queued messages as a single combined message."""
    global _batch_queue
    if not _batch_queue:
        return
    count = len(_batch_queue)
    combined = f"**[batched {count} events]**\n" + "\n---\n".join(_batch_queue)
    _batch_queue = []
    platform.post(combined)
    _post_times.append(time.time())


def _prune_window():
    """Remove timestamps older than the rate window."""
    global _post_times
    cutoff = time.time() - RATE_WINDOW
    _post_times = [t for t in _post_times if t > cutoff]


def post(msg, name=None):
    """Rate-limited post. Batches messages when the limit is hit."""
    # In replay mode, skip rate limiting but add small delay to avoid Discord 429s
    if is_replay:
        time.sleep(0.5)
        platform.post(msg, name)
        return

    _prune_window()

    if len(_post_times) >= RATE_LIMIT:
        _batch_queue.append(msg)
        return

    # If there were batched messages waiting, flush them first
    if _batch_queue:
        _flush_batch()

    platform.post(msg, name)
    _post_times.append(time.time())


# ---------------------------------------------------------------------------
# Cost tracking — accumulate across all tool calls
# ---------------------------------------------------------------------------
cumulative_cost = 0.0

# ---------------------------------------------------------------------------
# Session stats — for end summary
# ---------------------------------------------------------------------------
files_created = []
files_edited = []
bash_commands = []
tools_used = {}  # tool_name -> count

# ---------------------------------------------------------------------------
# Stream logging for session resume
# ---------------------------------------------------------------------------
stream_log = None
is_replay = os.environ.get("REPLAY_MODE", "false").lower() == "true"
if relay_dir and not is_replay:
    stream_path = os.path.join(relay_dir, "stream.jsonl")
    try:
        stream_log = open(stream_path, "a")
    except OSError:
        pass

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def format_file_preview(content):
    """Format file content with smart truncation.

    - <=30 lines: show first 15 lines + "... (N more lines)" if needed
    - >30 lines: show first 10 + "..." + last 5 lines
    Returns (preview_str, total_lines).
    """
    lines = content.split("\n")
    total = len(lines)

    if total <= 15:
        preview = content
    elif total <= 30:
        preview = "\n".join(lines[:15]) + f"\n... ({total - 15} more lines)"
    else:
        head = "\n".join(lines[:10])
        tail = "\n".join(lines[-5:])
        preview = f"{head}\n... ({total - 15} more lines) ...\n{tail}"

    return preview, total


def truncate(s, limit):
    """Truncate string to limit chars with ellipsis indicator."""
    if len(s) <= limit:
        return s
    return s[:limit] + "…(truncated)"


# ---------------------------------------------------------------------------
# Codex event handlers (--json JSONL format)
# ---------------------------------------------------------------------------
# Codex events: thread.started, turn.started, turn.completed, turn.failed,
#               item.started, item.completed, error

def handle_codex_event(evt):
    """Process a single Codex --json event and post formatted messages."""
    etype = evt.get("type", "")

    if etype == "thread.started":
        thread_id = evt.get("thread_id", "?")
        post(f"⚙️ Codex session `{thread_id[:12]}…`")

    elif etype == "item.started":
        item = evt.get("item", {})
        _handle_codex_item(item, started=True)

    elif etype == "item.completed":
        item = evt.get("item", {})
        _handle_codex_item(item, started=False)

    elif etype == "turn.completed":
        usage = evt.get("usage", {})
        if usage:
            inp = usage.get("input_tokens", 0)
            cached = usage.get("cached_input_tokens", 0)
            out = usage.get("output_tokens", 0)
            # Codex pricing: o3/o4-mini varies; approximate with $2/M in, $8/M out
            cost = inp * 0.000002 + out * 0.000008
            global cumulative_cost
            cumulative_cost += cost
            post(f"📊 Turn done — {inp:,} in ({cached:,} cached) / {out:,} out tokens")

    elif etype == "turn.failed":
        error = evt.get("error", {})
        msg = error.get("message", "Unknown error") if isinstance(error, dict) else str(error)
        post(f"❌ **Turn failed:** {truncate(msg, 500)}")

    elif etype == "error":
        msg = evt.get("message", evt.get("error", "Unknown error"))
        post(f"❌ **Error:** {truncate(str(msg), 500)}")


def _handle_codex_item(item, started=False):
    """Format a Codex item event (command, message, file change, etc.)."""
    itype = item.get("type", "")
    status = item.get("status", "")

    if itype == "command_execution":
        cmd = item.get("command", "?")
        if started:
            post(f"🖥️ **Exec** `{truncate(cmd, 300)}`")
            bash_commands.append(cmd)
            tools_used["command_execution"] = tools_used.get("command_execution", 0) + 1
        else:
            # Completed — show output if present
            output = item.get("output", "")
            exit_code = item.get("exit_code")
            if output:
                output = truncate(output.strip(), 800)
                post(f"📤 **Output** ```\n{output}\n```")
            if exit_code is not None and exit_code != 0:
                post(f"⚠️ Exit code: {exit_code}")

    elif itype == "agent_message":
        text = item.get("text", "").strip()
        if text and not started:
            post(f"💬 {text}")

    elif itype == "file_change":
        fp = item.get("file_path", item.get("path", "?"))
        change = item.get("change_type", item.get("status", "modified"))
        if not started:
            if change in ("created", "create"):
                files_created.append(fp)
                post(f"📝 **Created** `{fp}`")
            else:
                files_edited.append(fp)
                post(f"✏️ **Modified** `{fp}`")
            tools_used["file_change"] = tools_used.get("file_change", 0) + 1

    elif itype == "reasoning":
        # Reasoning traces — post a condensed version
        text = item.get("text", "").strip()
        if text and not started:
            post(f"🧠 *{truncate(text, 400)}*")

    elif itype == "mcp_tool_call":
        name = item.get("name", item.get("tool", "?"))
        if started:
            post(f"🔧 **MCP** `{name}`")
            tools_used[f"mcp:{name}"] = tools_used.get(f"mcp:{name}", 0) + 1

    elif itype == "web_search":
        query = item.get("query", "?")
        if started:
            post(f"🔍 **Search** `{query}`")
            tools_used["web_search"] = tools_used.get("web_search", 0) + 1

    elif itype == "plan_update":
        if not started:
            text = item.get("text", "").strip()
            if text:
                post(f"📋 **Plan** {truncate(text, 500)}")


# ---------------------------------------------------------------------------
# Stream format auto-detection
# ---------------------------------------------------------------------------
# Detect whether we're reading Claude Code stream-json or Codex --json
# based on the first JSON event's type field.
_stream_format = None  # "claude" or "codex", auto-detected on first event

CODEX_EVENT_TYPES = {
    "thread.started", "turn.started", "turn.completed", "turn.failed",
    "item.started", "item.completed", "error",
}


def detect_format(evt):
    """Detect stream format from first event."""
    global _stream_format
    etype = evt.get("type", "")
    if etype in CODEX_EVENT_TYPES:
        _stream_format = "codex"
    else:
        _stream_format = "claude"
    return _stream_format


# ---------------------------------------------------------------------------
# Main event loop
# ---------------------------------------------------------------------------
# Track the last tool_use name so we can correlate tool_results with their tool
_last_tool_name = None
# Track Codex session start for final summary
_codex_start_time = None

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    # Skip non-JSON lines (ANSI artifacts from unbuffer)
    if not line.startswith("{"):
        continue

    # Log raw line for session resume
    if stream_log:
        stream_log.write(line + "\n")
        stream_log.flush()

    try:
        evt = json.loads(line)
    except json.JSONDecodeError:
        continue

    etype = evt.get("type", "")

    # --- Auto-detect stream format on first event ---
    if _stream_format is None:
        detect_format(evt)
        if _stream_format == "codex":
            _codex_start_time = time.time()

    # --- Codex events ---
    if _stream_format == "codex":
        handle_codex_event(evt)

        # Periodically flush batched messages
        _prune_window()
        if _batch_queue and len(_post_times) < RATE_LIMIT:
            _flush_batch()
        continue

    # --- Claude Code: System init ---
    if etype == "system" and evt.get("subtype") == "init":
        model = evt.get("model", "unknown")
        mode = evt.get("permissionMode", "default")
        post(f"⚙️ Model: `{model}` | Mode: `{mode}`")

    # --- Assistant messages (tool calls + text) ---
    elif etype == "assistant":
        msg = evt.get("message", {})

        # Track cost from usage metadata if present
        usage = msg.get("usage", {})
        if usage:
            input_cost = usage.get("input_tokens", 0) * 0.000003   # $3/M input
            output_cost = usage.get("output_tokens", 0) * 0.000015  # $15/M output
            cumulative_cost += input_cost + output_cost

        for block in msg.get("content", []):
            if not isinstance(block, dict):
                continue
            if block.get("type") == "text":
                text = block["text"].strip()
                if text:
                    post(f"💬 {text}")

            elif block.get("type") == "tool_use":
                tool = block.get("name", "?")
                inp = block.get("input", {})

                # Track tool usage counts
                tools_used[tool] = tools_used.get(tool, 0) + 1
                _last_tool_name = tool

                if tool == "Write":
                    fp = inp.get("file_path", "?")
                    content = inp.get("content", "")
                    preview, total = format_file_preview(content)
                    # Truncate preview for Discord message limits
                    preview = truncate(preview, 800)
                    post(f"📝 **Write** `{fp}` ({total} lines)\n```\n{preview}\n```")

                elif tool in ("Edit", "MultiEdit"):
                    fp = inp.get("file_path", "?")
                    post(f"✏️ **{tool}** `{fp}`")

                elif tool == "Bash":
                    cmd = truncate(inp.get("command", "?"), 300)
                    post(f"🖥️ **Bash** `{cmd}`")
                    bash_commands.append(cmd)

                elif tool == "Read":
                    fp = inp.get("file_path", "?")
                    if not skip_reads:
                        post(f"👁️ **Read** `{fp}`")

                elif tool == "WebSearch":
                    query = inp.get("query", "?")
                    post(f"🔍 **Search** `{query}`")

                elif tool == "WebFetch":
                    url = inp.get("url", "?")
                    post(f"🌐 **Fetch** `{url}`")

                else:
                    post(f"🔧 **{tool}**")

    # --- User events (tool results, bash output) ---
    elif etype == "user":
        # Handle tool_use_result (file create/update confirmations)
        result = evt.get("tool_use_result", {})
        if result and isinstance(result, dict):
            rtype = result.get("type", "")
            fp = result.get("filePath", "")
            if rtype == "create" and fp:
                files_created.append(fp)
                post(f"✅ Created `{fp}`")
            elif rtype == "update" and fp:
                files_edited.append(fp)
                post(f"✅ Updated `{fp}`")

        # Handle bash command output from tool_result content blocks
        msg = evt.get("message", {})
        for block in msg.get("content", []):
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_result":
                for sub in block.get("content", []):
                    if not isinstance(sub, dict):
                        continue
                    if sub.get("type") == "text" and _last_tool_name == "Bash":
                        stdout = sub.get("text", "").strip()
                        if stdout:
                            stdout = truncate(stdout, 800)
                            post(f"📤 **Output** ```\n{stdout}\n```")

    # --- Result (session complete) ---
    elif etype == "result":
        success = not evt.get("is_error", False)
        duration = evt.get("duration_ms", 0) / 1000
        cost = evt.get("total_cost_usd", 0)
        # Use the authoritative cost from the result if available, else our estimate
        final_cost = cost if cost else cumulative_cost
        result_text = truncate(evt.get("result", ""), 300)
        turns = evt.get("num_turns", 0)

        icon = "✅" if success else "❌"
        status = "Completed" if success else "Failed"

        # --- End summary block ---
        summary_parts = [f"{icon} **{status}** | {turns} turns | {duration:.1f}s | ${final_cost:.4f}"]

        if result_text:
            summary_parts.append(f"> {result_text}")

        summary_parts.append("")  # blank line before summary
        summary_parts.append("📊 **Session Summary**")

        if files_created:
            unique_created = sorted(set(files_created))
            summary_parts.append(f"  📝 Created: {len(unique_created)} file(s)")
            for f in unique_created[:10]:
                summary_parts.append(f"    • `{f}`")
            if len(unique_created) > 10:
                summary_parts.append(f"    • ... and {len(unique_created) - 10} more")

        if files_edited:
            unique_edited = sorted(set(files_edited))
            summary_parts.append(f"  ✏️ Edited: {len(unique_edited)} file(s)")
            for f in unique_edited[:10]:
                summary_parts.append(f"    • `{f}`")
            if len(unique_edited) > 10:
                summary_parts.append(f"    • ... and {len(unique_edited) - 10} more")

        if bash_commands:
            summary_parts.append(f"  🖥️ Bash commands: {len(bash_commands)}")

        if tools_used:
            tool_summary = ", ".join(f"{k}: {v}" for k, v in sorted(tools_used.items()))
            summary_parts.append(f"  🔧 Tools: {tool_summary}")

        summary_parts.append(f"  💰 Total cost: ${final_cost:.4f}")

        post("\n".join(summary_parts))

    # Periodically flush batched messages (after each event, check if window opened)
    _prune_window()
    if _batch_queue and len(_post_times) < RATE_LIMIT:
        _flush_batch()

# --- Codex end-of-session summary ---
if _stream_format == "codex" and _codex_start_time:
    duration = time.time() - _codex_start_time
    summary_parts = [f"✅ **Codex Session Complete** | {duration:.1f}s | ${cumulative_cost:.4f}"]
    summary_parts.append("")
    summary_parts.append("📊 **Session Summary**")
    if files_created:
        unique_created = sorted(set(files_created))
        summary_parts.append(f"  📝 Created: {len(unique_created)} file(s)")
        for f in unique_created[:10]:
            summary_parts.append(f"    • `{f}`")
    if files_edited:
        unique_edited = sorted(set(files_edited))
        summary_parts.append(f"  ✏️ Edited: {len(unique_edited)} file(s)")
        for f in unique_edited[:10]:
            summary_parts.append(f"    • `{f}`")
    if bash_commands:
        summary_parts.append(f"  🖥️ Commands: {len(bash_commands)}")
    if tools_used:
        tool_summary = ", ".join(f"{k}: {v}" for k, v in sorted(tools_used.items()))
        summary_parts.append(f"  🔧 Tools: {tool_summary}")
    summary_parts.append(f"  💰 Total cost: ${cumulative_cost:.4f}")
    post("\n".join(summary_parts))

# Flush any remaining batched messages
if _batch_queue:
    _flush_batch()

# Close stream log
if stream_log:
    stream_log.close()

print("RELAY_DONE", flush=True)
```

### scripts/platforms/__init__.py

```python
"""Platform adapters for posting messages to chat services."""

import os

def get_platform(name=None):
    """Return a platform adapter by name. Defaults to PLATFORM env var or 'discord'."""
    name = name or os.environ.get("PLATFORM", "discord")
    if name == "discord":
        from . import discord
        return discord
    # Add slack.py, teams.py etc here
    raise RuntimeError(f"Platform '{name}' not yet supported")
```

### scripts/platforms/discord.py

```python
"""Discord webhook adapter for posting relay messages."""

import json
import os
import subprocess
import time

webhook_url = os.environ.get("WEBHOOK_URL", "")
agent_name = os.environ.get("AGENT_NAME", "Claude Code")
thread_mode = os.environ.get("THREAD_MODE", "false").lower() == "true"

# Thread state: first post creates the thread, subsequent posts go into it
_thread_id = None


def _curl_post(url, payload, headers=None):
    """Post JSON via curl and return parsed response."""
    cmd = ["curl", "-s", "-X", "POST", url, "-H", "Content-Type: application/json", "-d", json.dumps(payload)]
    if headers:
        for k, v in headers.items():
            cmd.extend(["-H", f"{k}: {v}"])
    try:
        result = subprocess.run(cmd, capture_output=True, timeout=10, text=True)
        if result.stdout:
            return json.loads(result.stdout)
    except (subprocess.TimeoutExpired, OSError, json.JSONDecodeError):
        pass
    return {}


def _create_thread_via_webhook(first_msg, name):
    """Create a thread by posting the first message, then starting a thread on it."""
    global _thread_id

    # Step 1: Post the first message normally (with ?wait=true to get message ID)
    payload = {"content": first_msg, "username": name or agent_name}
    resp = _curl_post(f"{webhook_url}?wait=true", payload)
    msg_id = resp.get("id")
    channel_id = resp.get("channel_id")

    if not msg_id or not channel_id:
        return  # Fall back to no-thread mode

    # Step 2: Create a thread from that message using the bot token
    bot_token = os.environ.get("BOT_TOKEN", "")
    if not bot_token:
        # No bot token — can't create threads. Thread mode silently degrades.
        return

    thread_name = f"{agent_name} — {time.strftime('%H:%M')}"
    thread_resp = _curl_post(
        f"https://discord.com/api/v10/channels/{channel_id}/messages/{msg_id}/threads",
        {"name": thread_name, "auto_archive_duration": 1440},
        headers={"Authorization": f"Bot {bot_token}"}
    )
    _thread_id = thread_resp.get("id")


def post(msg, name=None):
    """Post a message to Discord via webhook.

    In thread mode, the first message creates a thread (via bot API),
    and all subsequent messages are posted into that thread.
    """
    global _thread_id

    if not webhook_url:
        return

    if len(msg) > 1900:
        msg = msg[:1900] + "\u2026*(truncated)*"

    # Thread mode: create thread on first post
    if thread_mode and _thread_id is None:
        _create_thread_via_webhook(msg, name)
        if _thread_id:
            return  # First message already posted as part of thread creation
        # If thread creation failed, fall through to normal post

    # Post into thread or main channel
    url = f"{webhook_url}?thread_id={_thread_id}" if _thread_id else webhook_url
    payload = {"content": msg, "username": name or agent_name}

    try:
        subprocess.run(
            ["curl", "-s", "-X", "POST", url,
             "-H", "Content-Type: application/json",
             "-d", json.dumps(payload)],
            capture_output=True, timeout=10, text=True
        )
    except (subprocess.TimeoutExpired, OSError):
        pass
```

### scripts/review-pr.sh

```shell
#!/bin/bash
# review-pr.sh — Checkout a PR and run a coding agent review, streamed via codecast
#
# Usage: ./review-pr.sh [options] <PR_URL>
#
# Options:
#   -a <agent>   Agent command: claude (default), codex
#   -p <prompt>  Custom review prompt (default: standard code review)
#   -c           Post review as gh pr comment after completion
#   -w <dir>     Working directory (default: temp clone)
#   -t <sec>     Timeout for agent (default: 1800)
#   --thread     Post into Discord thread
#   --skip-reads Hide Read tool events
#
# Requires: gh CLI (authenticated), git

set -uo pipefail

AGENT="claude"
CUSTOM_PROMPT=""
POST_COMMENT=false
WORKDIR=""
TIMEOUT=1800
THREAD_MODE=false
SKIP_READS=false
RATE_LIMIT=""

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Parse options
ARGS=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --thread)     THREAD_MODE=true; shift ;;
    --skip-reads) SKIP_READS=true; shift ;;
    -a) AGENT="$2"; shift 2 ;;
    -p) CUSTOM_PROMPT="$2"; shift 2 ;;
    -c) POST_COMMENT=true; shift ;;
    -w) WORKDIR="$2"; shift 2 ;;
    -t) TIMEOUT="$2"; shift 2 ;;
    -r) RATE_LIMIT="$2"; shift 2 ;;
    -*) echo "Unknown option: $1" >&2; exit 1 ;;
    *)  ARGS+=("$1"); shift ;;
  esac
done

PR_URL="${ARGS[0]:-}"
[ -z "$PR_URL" ] && { echo "Usage: review-pr.sh [options] <PR_URL>" >&2; exit 1; }

# Validate gh CLI
command -v gh &>/dev/null || { echo "❌ Error: 'gh' CLI not found" >&2; exit 1; }
command -v git &>/dev/null || { echo "❌ Error: 'git' not found" >&2; exit 1; }

# Parse PR URL → owner/repo and PR number
# Supports: https://github.com/owner/repo/pull/123 or owner/repo#123
if [[ "$PR_URL" =~ github\.com/([^/]+/[^/]+)/pull/([0-9]+) ]]; then
  REPO="${BASH_REMATCH[1]}"
  PR_NUM="${BASH_REMATCH[2]}"
elif [[ "$PR_URL" =~ ^([^/]+/[^#]+)#([0-9]+)$ ]]; then
  REPO="${BASH_REMATCH[1]}"
  PR_NUM="${BASH_REMATCH[2]}"
else
  echo "❌ Error: Cannot parse PR URL: $PR_URL" >&2
  echo "  Expected: https://github.com/owner/repo/pull/123 or owner/repo#123" >&2
  exit 1
fi

echo "📋 Reviewing PR #${PR_NUM} on ${REPO}"

# Fetch PR metadata
PR_JSON=$(gh pr view "$PR_NUM" --repo "$REPO" --json title,body,headRefName,baseRefName,files,additions,deletions 2>/dev/null)
if [ $? -ne 0 ] || [ -z "$PR_JSON" ]; then
  echo "❌ Error: Failed to fetch PR metadata — check gh auth and repo access" >&2
  exit 1
fi

PR_TITLE=$(echo "$PR_JSON" | python3 -c "import json,sys;print(json.load(sys.stdin).get('title',''))")
PR_BRANCH=$(echo "$PR_JSON" | python3 -c "import json,sys;print(json.load(sys.stdin).get('headRefName',''))")
PR_BASE=$(echo "$PR_JSON" | python3 -c "import json,sys;print(json.load(sys.stdin).get('baseRefName','main'))")
PR_BODY=$(echo "$PR_JSON" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('body','')[:500])")
PR_ADDITIONS=$(echo "$PR_JSON" | python3 -c "import json,sys;print(json.load(sys.stdin).get('additions',0))")
PR_DELETIONS=$(echo "$PR_JSON" | python3 -c "import json,sys;print(json.load(sys.stdin).get('deletions',0))")

echo "  Title: $PR_TITLE"
echo "  Branch: $PR_BRANCH → $PR_BASE"
echo "  Changes: +${PR_ADDITIONS} -${PR_DELETIONS}"

# Clone or use worktree
CLEANUP_CLONE=false
if [ -z "$WORKDIR" ]; then
  WORKDIR=$(mktemp -d /tmp/pr-review.XXXXXX)
  CLEANUP_CLONE=true
  echo "📂 Cloning to $WORKDIR..."
  gh repo clone "$REPO" "$WORKDIR" -- --depth=50 -b "$PR_BRANCH" 2>/dev/null
  if [ $? -ne 0 ]; then
    echo "❌ Error: Failed to clone repo" >&2
    rm -rf "$WORKDIR"
    exit 1
  fi
else
  echo "📂 Using working directory: $WORKDIR"
  cd "$WORKDIR"
  git fetch origin "$PR_BRANCH" 2>/dev/null
  git checkout "$PR_BRANCH" 2>/dev/null || { echo "❌ Error: Cannot checkout $PR_BRANCH" >&2; exit 1; }
fi

# Get the diff for context
PR_DIFF=$(cd "$WORKDIR" && git diff "$PR_BASE"..."$PR_BRANCH" -- 2>/dev/null | head -c 10000)

# Build review prompt
if [ -n "$CUSTOM_PROMPT" ]; then
  REVIEW_PROMPT="$CUSTOM_PROMPT"
else
  REVIEW_PROMPT="Review this pull request thoroughly.

PR #${PR_NUM}: ${PR_TITLE}
Branch: ${PR_BRANCH} → ${PR_BASE}
Changes: +${PR_ADDITIONS} -${PR_DELETIONS}

${PR_BODY:+Description: ${PR_BODY}}

Review guidelines:
1. Check for bugs, logic errors, and edge cases
2. Review code style and consistency
3. Look for security vulnerabilities
4. Check test coverage
5. Evaluate naming and documentation
6. Note any performance concerns

Read the changed files, understand the context, and provide a structured review with:
- Summary of changes
- Issues found (critical, major, minor)
- Suggestions for improvement
- Overall assessment (approve, request changes, or comment)

Write your final review to /tmp/pr-review-${PR_NUM}.md

When completely finished, run: openclaw system event --text 'Done: PR #${PR_NUM} review complete' --mode now"
fi

# Build agent command
REVIEW_OUTPUT="/tmp/pr-review-${PR_NUM}.md"
case "$AGENT" in
  claude*)
    AGENT_CMD="claude -p --dangerously-skip-permissions --output-format stream-json --verbose '${REVIEW_PROMPT}'"
    ;;
  codex*)
    AGENT_CMD="codex exec --json --full-auto '${REVIEW_PROMPT}'"
    ;;
  *)
    AGENT_CMD="${AGENT} '${REVIEW_PROMPT}'"
    ;;
esac

echo "🚀 Starting review with ${AGENT}..."

# Build relay flags
RELAY_FLAGS="-w $WORKDIR -t $TIMEOUT -n '${AGENT} Review'"
[ "$THREAD_MODE" = true ] && RELAY_FLAGS="$RELAY_FLAGS --thread"
[ "$SKIP_READS" = true ] && RELAY_FLAGS="$RELAY_FLAGS --skip-reads"
[ -n "$RATE_LIMIT" ] && RELAY_FLAGS="$RELAY_FLAGS -r $RATE_LIMIT"

# Run through dev-relay.sh
eval "bash '$SCRIPT_DIR/dev-relay.sh' $RELAY_FLAGS -- $AGENT_CMD"

# Post review as gh pr comment if requested
if [ "$POST_COMMENT" = true ] && [ -f "$REVIEW_OUTPUT" ]; then
  echo "💬 Posting review comment to PR #${PR_NUM}..."
  REVIEW_CONTENT=$(cat "$REVIEW_OUTPUT")
  if [ -n "$REVIEW_CONTENT" ]; then
    gh pr comment "$PR_NUM" --repo "$REPO" --body "## Automated Code Review

${REVIEW_CONTENT}

---
*Generated by [codecast](https://github.com/codecast) review mode*" 2>/dev/null
    if [ $? -eq 0 ]; then
      echo "✅ Review posted to PR #${PR_NUM}"
    else
      echo "⚠️  Failed to post review comment (check gh auth)" >&2
    fi
  else
    echo "⚠️  Review file is empty — skipping comment" >&2
  fi
elif [ "$POST_COMMENT" = true ]; then
  echo "⚠️  Review file not found at $REVIEW_OUTPUT — agent may not have written it" >&2
fi

# Cleanup temp clone
if [ "$CLEANUP_CLONE" = true ]; then
  rm -rf "$WORKDIR"
fi

echo "Done."
```

### scripts/strip-ansi.sh

```shell
#!/bin/bash
# Strip ANSI escape codes from stdin
# Usage: echo "colored text" | ./strip-ansi.sh
sed 's/\x1b\[[0-9;]*[a-zA-Z]//g; s/\x1b\][^\x07]*\x07//g; s/\x1b(B//g; s/\r//g'
```

### scripts/test-smoke.sh

```shell
#!/bin/bash
# test-smoke.sh — Validate codecast prerequisites and configuration
#
# Usage: ./test-smoke.sh
# Checks: webhook URL, required binaries, script permissions

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "  ✅ $1"; PASS=$((PASS + 1)); }
fail() { echo "  ❌ $1"; FAIL=$((FAIL + 1)); }

echo "🔍 Codecast Smoke Test"
echo "======================"

# --- Required binaries ---
echo ""
echo "Dependencies:"
for bin in unbuffer python3 curl; do
  if command -v "$bin" &>/dev/null; then
    pass "$bin found ($(command -v "$bin"))"
  else
    fail "$bin not found"
  fi
done

# --- Script permissions ---
echo ""
echo "Permissions:"
for script in "$SCRIPT_DIR/dev-relay.sh" "$SCRIPT_DIR/parse-stream.py"; do
  if [ -x "$script" ]; then
    pass "$(basename "$script") is executable"
  else
    fail "$(basename "$script") is not executable — run: chmod +x $script"
  fi
done

# --- Webhook URL ---
echo ""
echo "Webhook:"
WEBHOOK_FILE="$SCRIPT_DIR/.webhook-url"
if [ -f "$WEBHOOK_FILE" ]; then
  WEBHOOK_URL=$(cat "$WEBHOOK_FILE" | tr -d '\n')
  if [ -n "$WEBHOOK_URL" ]; then
    pass ".webhook-url file exists"
    # Validate webhook URL (GET returns 200 for valid Discord webhooks)
    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" "$WEBHOOK_URL" 2>/dev/null)
    if [ "$HTTP_CODE" = "200" ]; then
      pass "Webhook URL is reachable (HTTP $HTTP_CODE)"
    else
      fail "Webhook URL returned HTTP $HTTP_CODE (expected 200)"
    fi
  else
    fail ".webhook-url file is empty"
  fi
else
  fail ".webhook-url file not found at $WEBHOOK_FILE"
fi

# --- Bot token (optional) ---
echo ""
echo "Bot token (optional):"
BOT_TOKEN="${CODECAST_BOT_TOKEN:-$(cat "$SCRIPT_DIR/.bot-token" 2>/dev/null | tr -d '\n')}"
if [ -n "$BOT_TOKEN" ]; then
  pass "Bot token found (needed for --thread mode)"
else
  echo "  ⚠️  No bot token — --thread mode will be unavailable"
  echo "     Set CODECAST_BOT_TOKEN env var or create $SCRIPT_DIR/.bot-token"
fi

# --- Python platform adapter ---
echo ""
echo "Platform adapter:"
if python3 -c "import sys; sys.path.insert(0,'$SCRIPT_DIR'); from platforms import get_platform; get_platform()" 2>/dev/null; then
  pass "Discord platform adapter loads"
else
  fail "Discord platform adapter failed to load"
fi

# --- Summary ---
echo ""
echo "======================"
TOTAL=$((PASS + FAIL))
echo "Results: $PASS/$TOTAL passed"
if [ "$FAIL" -gt 0 ]; then
  echo "⚠️  $FAIL check(s) failed — fix before running codecast"
  exit 1
else
  echo "✅ All checks passed — ready to stream!"
  exit 0
fi
```

