---
name: session-health-monitor
description: Context window health monitoring for OpenClaw agents — threshold warnings via Telegram, pre-compaction snapshots, and memory rotation.
allowed-tools:
  - Bash
  - Read
  - Write
version: 1.1.0
author: heinrichclawdster
---

# Session Health Monitor

Monitor your OpenClaw agent context window health, get warnings via Telegram when usage is high, save critical facts before compaction, and keep memory directories clean.

## Overview

Four capabilities for OpenClaw agent sessions:

1. **Context Threshold Warnings** — Agents append usage footer to Telegram messages and warn at configurable thresholds
2. **Compaction Detection** — Track usage drops to infer when context was compacted
3. **Pre-Compaction Snapshots** — Save key facts and decisions to daily memory files before they're lost
4. **Memory Rotation** — Archive old daily memory files to prevent clutter

## Quick Setup (OpenClaw)

### 1. Add shared skill reference

Add to your `shared/INDEX.md`:

```markdown
| Context window health, compaction detection, pre-compaction snapshots | `skill-session-health.md` |
```

### 2. Create shared skill doc

Create `shared/skill-session-health.md`:

```markdown
# Session Health Monitor

## Context Health Thresholds
| Level  | Condition                          | Action                        |
|--------|------------------------------------|-------------------------------|
| GREEN  | <50% used AND 0 compactions        | Normal operation              |
| YELLOW | >=50% used OR >=1 compaction       | Save key facts via snapshot   |
| RED    | >=75% used OR >=2 compactions      | Save facts NOW, session ending|

## Behavioral Rules
1. When context reaches YELLOW+, extract 3-5 key facts (decisions, files changed, blockers)
2. Run: `bash scripts/snapshot.sh "fact1" "fact2"`
3. Append footer to Telegram messages at YELLOW+: `X% Context Window | Nx compacted`
4. Do this BEFORE session ends or context gets compacted
5. After any detected compaction, immediately snapshot what you remember
```

### 3. Add heartbeat step

Add to your agent heartbeat/loop:

```markdown
**Context health check**: Run `session_status` → always append context % to Telegram messages
as footer: `📊 X% Context Window`. If Context >50% OR Compactions >=1, add:
"⚠️ consider /restart after current task." If Context >75% OR Compactions >=2, flag as urgent.
```

## Context Health Thresholds

| Level  | Condition                              | Action                        |
|--------|----------------------------------------|-------------------------------|
| GREEN  | <50% used AND 0 compactions            | Normal operation              |
| YELLOW | >=50% used OR >=1 compaction           | Consider saving key facts     |
| RED    | >=75% used OR >=2 compactions          | Save facts NOW, session ending|

## Telegram Message Footer

Agents append a footer to every outgoing Telegram message:

```
📊 42% Context Window                          # GREEN — no extra warning
📊 63% Context Window | 1x compacted           # YELLOW — consider restart
⚠️ 📊 81% Context Window | 2x compacted        # RED — urgent, save facts
```

This keeps the user informed about session health without requiring manual checks.

## Pre-Compaction Snapshot Protocol

**When context reaches YELLOW or above, the agent SHOULD:**

1. Extract 3-5 key facts from the current session (decisions made, files changed, blockers found)
2. Write them to `memory/YYYY-MM-DD.md` using `scripts/snapshot.sh`
3. Include any unfinished work or next steps
4. Do this BEFORE the session ends or context is compacted

**Example snapshot content:**
```markdown
## Pre-Compaction Snapshot (14:32)
- Refactored auth module to use JWT instead of sessions (files: src/auth.ts, src/middleware.ts)
- Bug found in rate limiter: counter resets on deploy, not on TTL expiry
- Next: write tests for new auth flow, fix rate limiter reset logic
- Decision: using RS256 for JWT signing (user preference)
```

**When to trigger:**
- Context hits 50%+ for the first time in a session
- After any detected compaction
- Before ending a long session
- When the agent detects it has accumulated significant context

## Scripts Reference

### context-check.sh
Standalone health check, useful in heartbeat loops.

```bash
bash scripts/context-check.sh                    # Human-readable output
bash scripts/context-check.sh --json              # Machine-readable JSON
echo '{"context_window":{"used_percentage":72}}' | bash scripts/context-check.sh
# Exit codes: 0=GREEN, 1=YELLOW, 2=RED
```

### snapshot.sh
Save facts to daily memory file.

```bash
bash scripts/snapshot.sh "Fact one" "Fact two" "Fact three"
echo -e "Fact one\nFact two" | bash scripts/snapshot.sh -
```

### rotate.sh
Archive old daily memory files.

```bash
bash scripts/rotate.sh           # Archives files older than 3 days (default)
KEEP_DAYS=7 bash scripts/rotate.sh  # Keep 7 days instead
```

## Configuration

All configuration is via environment variables with sensible defaults:

| Variable             | Default                                          | Description                            |
|----------------------|--------------------------------------------------|----------------------------------------|
| `MEMORY_DIR`         | Auto-detect (see below)                          | Where to write daily memory files      |
| `KEEP_DAYS`          | `3`                                              | Days to keep before archiving          |
| `HEALTH_GREEN_MAX`   | `50`                                             | Max % for GREEN status                 |
| `HEALTH_RED_MIN`     | `75`                                             | Min % for RED status                   |
| `COMPACTION_DROP`    | `30`                                             | % drop that indicates compaction       |

**Memory directory auto-detection order:**
1. `$MEMORY_DIR` environment variable
2. `~/.openclaw/workspace/memory` (if exists)
3. `~/.claude/memory` (fallback)

## Troubleshooting

### jq not installed
```bash
# macOS
brew install jq
# Linux
sudo apt-get install jq
```

### Reset compaction state
```bash
rm /tmp/session-health-*.json
```

### Agent not appending footer
1. Check `shared/INDEX.md` references `skill-session-health.md`
2. Check heartbeat includes the context health step
3. Verify `session_status` tool is available to the agent

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "assistantheinrich-prog",
  "slug": "session-health-monitor",
  "displayName": "Session Health Monitor",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771843197609,
    "commit": "https://github.com/openclaw/skills/commit/1403ad52bdede60fae66a8ea06a604e1becf5b00"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771785416068,
      "commit": "https://github.com/openclaw/skills/commit/7f9dd5346af90e9301d2c7f36a59f7f3e03f31a2"
    }
  ]
}
```

### scripts/context-check.sh

```shell
#!/usr/bin/env bash
# session-health-monitor: context-check.sh
# Health check for context window status.
# Exit codes: 0=GREEN, 1=YELLOW, 2=RED
# Reads JSON from stdin or uses current session state.

set -euo pipefail

# Thresholds
GREEN_MAX="${HEALTH_GREEN_MAX:-50}"
RED_MIN="${HEALTH_RED_MIN:-75}"
COMPACTION_DROP="${COMPACTION_DROP:-30}"

json_mode=false
for arg in "$@"; do
    case "$arg" in
        --json) json_mode=true ;;
    esac
done

# Read JSON from stdin if available, otherwise try to find state files
input=""
if [[ ! -t 0 ]]; then
    input=$(cat)
fi

used_pct=""
session_id="unknown"
compactions=0

if [[ -n "$input" ]]; then
    if command -v jq &>/dev/null; then
        used_pct=$(echo "$input" | jq -r '.context_window.used_percentage // empty' 2>/dev/null) || true
        session_id=$(echo "$input" | jq -r '.session_id // "unknown"' 2>/dev/null) || true
    else
        used_pct=$(echo "$input" | grep -o '"used_percentage":[0-9.]*' | head -1 | cut -d: -f2) || true
        session_id=$(echo "$input" | grep -o '"session_id":"[^"]*"' | head -1 | cut -d'"' -f4) || true
    fi
fi

# If we have a session_id, check for compaction state
state_file="/tmp/session-health-${session_id}.json"
if [[ -f "$state_file" ]]; then
    if command -v jq &>/dev/null; then
        compactions=$(jq -r '.compactions // 0' "$state_file" 2>/dev/null) || compactions=0
        # If no stdin data, use stored percentage
        if [[ -z "$used_pct" ]]; then
            used_pct=$(jq -r '.last_pct // empty' "$state_file" 2>/dev/null) || true
        fi
    else
        compactions=$(grep -o '"compactions":[0-9]*' "$state_file" | cut -d: -f2) || compactions=0
        if [[ -z "$used_pct" ]]; then
            used_pct=$(grep -o '"last_pct":[0-9]*' "$state_file" | cut -d: -f2) || true
        fi
    fi
fi

# If still no data, report unknown
if [[ -z "$used_pct" ]]; then
    if $json_mode; then
        echo '{"status":"unknown","message":"No context data available"}'
    else
        echo "Unknown — no context data available"
    fi
    exit 0
fi

used_pct=$(printf '%.0f' "$used_pct")

# Determine status
if [[ "$used_pct" -ge "$RED_MIN" ]] || [[ "$compactions" -ge 2 ]]; then
    status="RED"
    exit_code=2
    message="CRITICAL: ${used_pct}% context used, ${compactions}x compacted — save facts NOW"
elif [[ "$used_pct" -ge "$GREEN_MAX" ]] || [[ "$compactions" -ge 1 ]]; then
    status="YELLOW"
    exit_code=1
    message="WARNING: ${used_pct}% context used, ${compactions}x compacted — consider saving facts"
else
    status="GREEN"
    exit_code=0
    message="OK: ${used_pct}% context used, ${compactions}x compacted"
fi

if $json_mode; then
    cat <<EOF
{"status":"${status}","used_percentage":${used_pct},"compactions":${compactions},"message":"${message}"}
EOF
else
    echo "$message"
fi

exit "$exit_code"
```

### scripts/rotate.sh

```shell
#!/usr/bin/env bash
# session-health-monitor: rotate.sh
# Archive daily memory files older than KEEP_DAYS.
# macOS + Linux compatible.

set -euo pipefail

KEEP_DAYS="${KEEP_DAYS:-3}"

# Auto-detect memory directory
if [[ -n "${MEMORY_DIR:-}" ]]; then
    memory_dir="$MEMORY_DIR"
elif [[ -d "$HOME/.openclaw/workspace/memory" ]]; then
    memory_dir="$HOME/.openclaw/workspace/memory"
else
    memory_dir="$HOME/.claude/memory"
fi

if [[ ! -d "$memory_dir" ]]; then
    echo "Memory directory not found: $memory_dir"
    exit 0
fi

archive_dir="$memory_dir/archive"

# Calculate cutoff date (macOS vs Linux)
if date -v -1d &>/dev/null 2>&1; then
    # macOS
    cutoff=$(date -v "-${KEEP_DAYS}d" +%Y-%m-%d)
else
    # Linux
    cutoff=$(date -d "-${KEEP_DAYS} days" +%Y-%m-%d)
fi

archived=0

for file in "$memory_dir"/[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md; do
    [[ -f "$file" ]] || continue

    filename=$(basename "$file")
    file_date="${filename%.md}"

    # String comparison works for YYYY-MM-DD format
    if [[ "$file_date" < "$cutoff" ]]; then
        mkdir -p "$archive_dir"
        mv "$file" "$archive_dir/"
        archived=$((archived + 1))
    fi
done

if [[ "$archived" -gt 0 ]]; then
    echo "Archived $archived file(s) to $archive_dir/"
else
    echo "No files older than $KEEP_DAYS days to archive."
fi
```

### scripts/setup-statusline.sh

```shell
#!/usr/bin/env bash
# session-health-monitor: setup-statusline.sh
# One-command installer for the context health statusline.
# Copies statusline.sh to ~/.claude/ and patches settings.local.json.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
SETTINGS_FILE="$CLAUDE_DIR/settings.local.json"
STATUSLINE_DEST="$CLAUDE_DIR/session-health-statusline.sh"

# Check dependencies
if ! command -v jq &>/dev/null; then
    echo "Error: jq is required but not installed."
    echo "  macOS: brew install jq"
    echo "  Linux: sudo apt-get install jq"
    exit 1
fi

# Ensure .claude directory exists
mkdir -p "$CLAUDE_DIR"

# Copy statusline script
cp "$SCRIPT_DIR/statusline.sh" "$STATUSLINE_DEST"
chmod +x "$STATUSLINE_DEST"
echo "Copied statusline.sh -> $STATUSLINE_DEST"

# Backup existing settings
if [[ -f "$SETTINGS_FILE" ]]; then
    backup="$SETTINGS_FILE.backup.$(date +%Y%m%d-%H%M%S)"
    cp "$SETTINGS_FILE" "$backup"
    echo "Backed up settings -> $backup"
else
    echo '{}' > "$SETTINGS_FILE"
    echo "Created new $SETTINGS_FILE"
fi

# Patch settings.local.json with statusLine config (preserves existing keys)
statusline_config='{"command":"bash '$STATUSLINE_DEST'"}'
tmp_file=$(mktemp)

jq --argjson sl "$statusline_config" '.statusLine = $sl' "$SETTINGS_FILE" > "$tmp_file" \
    && mv "$tmp_file" "$SETTINGS_FILE"

echo "Patched settings.local.json with statusLine config"
echo ""
echo "Setup complete! Restart Claude Code to see the statusline."
echo "Test: echo '{\"context_window\":{\"used_percentage\":42},\"session_id\":\"test\"}' | bash $STATUSLINE_DEST"
```

### scripts/snapshot.sh

```shell
#!/usr/bin/env bash
# session-health-monitor: snapshot.sh
# Save key facts to daily memory file.
# Usage:
#   bash snapshot.sh "fact1" "fact2" "fact3"
#   echo -e "fact1\nfact2" | bash snapshot.sh -

set -euo pipefail

# Auto-detect memory directory
if [[ -n "${MEMORY_DIR:-}" ]]; then
    memory_dir="$MEMORY_DIR"
elif [[ -d "$HOME/.openclaw/workspace/memory" ]]; then
    memory_dir="$HOME/.openclaw/workspace/memory"
else
    memory_dir="$HOME/.claude/memory"
fi

mkdir -p "$memory_dir"

today=$(date +%Y-%m-%d)
time_now=$(date +%H:%M)
daily_file="$memory_dir/${today}.md"

# Collect facts from args or stdin
facts=()
if [[ "${1:-}" == "-" ]]; then
    while IFS= read -r line; do
        [[ -n "$line" ]] && facts+=("$line")
    done
else
    for arg in "$@"; do
        [[ -n "$arg" ]] && facts+=("$arg")
    done
fi

if [[ ${#facts[@]} -eq 0 ]]; then
    echo "Usage: bash snapshot.sh \"fact1\" \"fact2\" ..."
    echo "       echo -e \"fact1\\nfact2\" | bash snapshot.sh -"
    exit 1
fi

# Read existing file content for dedup
existing=""
if [[ -f "$daily_file" ]]; then
    existing=$(cat "$daily_file")
fi

# Build snapshot section
new_facts=()
for fact in "${facts[@]}"; do
    # Dedup: check if first 50 chars already exist in file
    check="${fact:0:50}"
    if [[ -n "$existing" ]] && echo "$existing" | grep -qF "$check"; then
        continue
    fi
    new_facts+=("$fact")
done

if [[ ${#new_facts[@]} -eq 0 ]]; then
    echo "All facts already recorded in $daily_file"
    exit 0
fi

# Append snapshot
{
    echo ""
    echo "## Pre-Compaction Snapshot ($time_now)"
    for fact in "${new_facts[@]}"; do
        echo "- $fact"
    done
} >> "$daily_file"

echo "Saved ${#new_facts[@]} fact(s) to $daily_file"
```

### scripts/statusline.sh

```shell
#!/usr/bin/env bash
# session-health-monitor: statusline.sh
# Reads Claude Code statusline JSON from stdin, outputs color-coded context health.
# Tracks compaction by detecting large drops in usage percentage.

set -euo pipefail

# Thresholds (configurable via env)
GREEN_MAX="${HEALTH_GREEN_MAX:-50}"
RED_MIN="${HEALTH_RED_MIN:-75}"
COMPACTION_DROP="${COMPACTION_DROP:-30}"

# ANSI colors
GREEN='\033[32m'
YELLOW='\033[33m'
RED='\033[31m'
RESET='\033[0m'

# Read JSON from stdin
input=$(cat)

# Extract fields (fallback gracefully if jq missing or fields absent)
if command -v jq &>/dev/null; then
    used_pct=$(echo "$input" | jq -r '.context_window.used_percentage // empty' 2>/dev/null) || true
    session_id=$(echo "$input" | jq -r '.session_id // "unknown"' 2>/dev/null) || true
else
    # Fallback: basic grep extraction
    used_pct=$(echo "$input" | grep -o '"used_percentage":[0-9.]*' | head -1 | cut -d: -f2) || true
    session_id=$(echo "$input" | grep -o '"session_id":"[^"]*"' | head -1 | cut -d'"' -f4) || true
fi

# If no data yet, show fallback
if [[ -z "$used_pct" ]]; then
    echo "Context Window"
    exit 0
fi

# Round to integer
used_pct=$(printf '%.0f' "$used_pct")

# Session state file (ephemeral, in /tmp)
session_id="${session_id:-unknown}"
state_file="/tmp/session-health-${session_id}.json"

# Load previous state
prev_pct=0
compactions=0
if [[ -f "$state_file" ]]; then
    if command -v jq &>/dev/null; then
        prev_pct=$(jq -r '.last_pct // 0' "$state_file" 2>/dev/null) || prev_pct=0
        compactions=$(jq -r '.compactions // 0' "$state_file" 2>/dev/null) || compactions=0
    else
        prev_pct=$(grep -o '"last_pct":[0-9]*' "$state_file" | cut -d: -f2) || prev_pct=0
        compactions=$(grep -o '"compactions":[0-9]*' "$state_file" | cut -d: -f2) || compactions=0
    fi
fi

# Detect compaction: usage dropped by more than COMPACTION_DROP points
if [[ "$prev_pct" -gt 0 ]] && [[ $((prev_pct - used_pct)) -ge "$COMPACTION_DROP" ]]; then
    compactions=$((compactions + 1))
fi

# Save state
cat > "$state_file" <<EOF
{"last_pct":${used_pct},"compactions":${compactions},"updated":"$(date -u +%Y-%m-%dT%H:%M:%SZ)"}
EOF

# Determine color
if [[ "$used_pct" -ge "$RED_MIN" ]] || [[ "$compactions" -ge 2 ]]; then
    color="$RED"
elif [[ "$used_pct" -ge "$GREEN_MAX" ]] || [[ "$compactions" -ge 1 ]]; then
    color="$YELLOW"
else
    color="$GREEN"
fi

# Output
echo -e "${color}${used_pct}% Context | ${compactions}x compact${RESET}"
```

