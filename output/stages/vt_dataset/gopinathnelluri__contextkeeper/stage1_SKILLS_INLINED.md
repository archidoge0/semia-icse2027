---
name: contextkeeper
description: ContextKeeper — Safe project state tracking for AI agents. Manual checkpoint creation with validated inputs. No background processes, no PID manipulation, no command execution.
metadata:
  openclaw:
    requires:
      bins: []
    install: []
---

# ContextKeeper 🔮

> Safe project state tracking for AI agents

Keeps track of what you're working on across sessions. Create checkpoints manually, view status in dashboard.

---

## Security

| Risk | Mitigation |
|------|------------|
| Remote Code Execution | No command substitution with user data |
| PID manipulation | No PID files, no process management |
| Background processes | No watchers, no daemons |
| Injection attacks | Input validated and escaped |

---

## Scripts

Two simple foreground scripts:

| Script | Purpose |
|--------|---------|
| `ckpt.sh` | Create checkpoint with message |
| `dashboard.sh` | View project status |

---

## Usage

```bash
# Create checkpoint
./ckpt.sh "Fixed auth issue"

# View status
./dashboard.sh
```

---

## Requirements

- bash
- git (for project detection)

---

**Part of:** [TheOrionAI](https://github.com/TheOrionAI)

## [Additional Markdown]

### references/implementation.md

# ContextKeeper Implementation Guide

## Architecture

ContextKeeper is **conceptual** — it works through:

1. **Memory files** (already exists via SPIRIT/OpenClaw)
2. **Structured summaries** (written by agent)
3. **Trigger phrases** (detected in user input)

## No Binary Required

Unlike SPIRIT, ContextKeeper is **skill-only** — it uses existing infrastructure:

- `memory/YYYY-MM-DD.md` — daily logs
- `PROJECTS.md` — project registry
- Session history — via OpenClaw

## Phase 1: Manual (Current)

Agent writes checkpoint manually:

```markdown
## ContextKeeper Checkpoint: P002
**Time:** 2026-02-18 19:30 UTC
**Summary:** Working on BotCall PWA deployment
**Active:** `pwa/app.js`, `cmd/bot-cli/main.go`
**Decisions:** Use localtunnel for testing
**Blockers:** Discovery server not externally accessible
**Next:** Fix localtunnel discovery exposure
```

## Phase 2: Semi-Auto

Cron or trigger writes:

```bash
# On session end
echo "## ContextKeeper Checkpoint" >> memory/$(date +%Y-%m-%d).md
```

## Phase 3: Full Auto (Future)

Hook into OpenClaw:

- Session start → load checkpoint
- Message N → auto-summarize
- Session end → save checkpoint

## Integration Points

### With SPIRIT

```yaml
# SPIRIT syncs ContextKeeper state
tracked_files:
  - .memory/contextkeeper/
  - PROJECTS.md
```

### With HEARTBEAT.md

```yaml
# Add ContextKeeper check
- Read last checkpoint
- If stale >1h, create new summary
- Show dashboard if user asks
```

## Query Patterns

| Query | How ContextKeeper Responds |
|-------|------------------------------|
| "What were we doing?" | Read `current-state.json` |
| "Continue P002" | Load P002 timeline + last checkpoint |
| "Why?" | Search decisions for current project |
| "When did X?" | Search checkpoint summaries |
| "Finish it" | Check projects with status=in_progress |

## File Organization

```
.memory/
├── YYYY-MM-DD.md           # Daily log (existing)
├── contextkeeper/
│   ├── projects/
│   │   ├── P002-botcall/
│   │   │   ├── checkpoints/
│   │   │   ├── decisions.md
│   │   │   └── timeline.md
│   │   └── P003-spirit/
│   └── intents.json        # "it" → P002 mappings
└── PROJECTS.md             # Registry (existing)
```

## Decision Log Format

```markdown
## P002 Decisions

| Date | Decision | Rationale | Reversible |
|------|----------|-----------|------------|
| 2026-02-18 | Use localtunnel over VPS direct | Faster testing, no firewall | Yes |
| 2026-02-18 | GitHub Pages for PWA | Free, auto-deploy | Yes |
```

## Blocker Tracking

```markdown
## P002 Blockers

| Date | Blocker | Status | Resolution |
|------|---------|--------|------------|
| 2026-02-18 | Discovery not externally reachable | Active | Need localtunnel |
```

## Trigger Detection

```javascript
const TRIGGERS = {
  'continue_from_yesterday': /continue.*yesterday|resume.*yesterday|pick up/i,
  'what_were_doing': /what.*we.*doing|where.*left.*off|remind me/i,
  'ambiguous_thing': /(finish|check|look at|done with)\s+(it|that|this)/i,
  'checkpoint': /checkpoint|save state|mark this/i,
  'status': /status|dashboard|whats.*going on|update/i
};
```

## Sample Dashboard

```
🔮 ContextKeeper
═══════════════

Active: P002 (BotCall) — 2h ago
├─ Last: Localtunnel fix in progress
├─ Files: pwa/app.js, cmd/bot-cli/main.go  
├─ Blocker: Discovery external access
└─ Next: Test end-to-end

On Deck: P003 (SPIRIT) — completed
├─ Status: v0.1.6 published
└─ Action: Update PR #391

💡 Suggest: Continue P002 or switch to open PR?
```

## Implementation Priority

1. **Manual checkpoints** — Agent writes to PROJECTS.md ✓
2. **Git-aware helper script** — Auto-detect repo, branch, recent files (NEW)
3. **Trigger detection** — Parse user intent
4. **Auto-summaries** — Brief summaries every N messages
5. **Dashboard** — Status command
6. **Full auto** — Session hooks

## New: Git-Aware Checkpoint Script

**Location:** `scripts/ck-checkpoint.sh`

**Features:**
- Auto-detects git repo, branch, modified file count
- Finds recently changed files (last 24h)
- Links to previous checkpoint
- Creates JSON checkpoint + updates `current-state.json`

**Usage:**
```bash
# Create checkpoint with context
./scripts/ck-checkpoint.sh create "Fixed localtunnel routing"

# Quick status (git + files + last checkpoint)
./scripts/ck-checkpoint.sh status

# View last checkpoint
./scripts/ck-checkpoint.sh last
```

**Output format:**
```json
{
    "timestamp": "2026-02-18T20:08:00Z",
    "checkpoint_id": "abc123de",
    "type": "auto",
    "git": {
        "repo": "botcall",
        "branch": "dev/pwa",
        "modified_count": "3"
    },
    "files_changed": ["pwa/app.js", "cmd/bot-cli/main.go"],
    "context": {
        "previous": "...",
        "message": "Fixed localtunnel routing"
    }
}
```

**Next step:** Hook this into session end for Phase 2.5 auto-checkpointing.

## No Code Required

This skill is **procedural** — it guides the agent (me) to:
- Write structured summaries
- Check PROJECTS.md before responding
- Ask clarifying questions on ambiguous references

The "implementation" is behavioral, not a binary.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gopinathnelluri",
  "slug": "contextkeeper",
  "displayName": "ContextKeeper",
  "latest": {
    "version": "0.2.3",
    "publishedAt": 1771473560784,
    "commit": "https://github.com/openclaw/skills/commit/cf5c31ec04124a6cc362e9a3d640cf812d9c2c43"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1771457282625,
      "commit": "https://github.com/openclaw/skills/commit/ba0392e0c0cda64a3b8ab3f94b7ed6756973132a"
    }
  ]
}
```

### scripts/ckpt.sh

```shell
#!/bin/bash
# ContextKeeper Checkpoint Script v0.1.1
# Auto-detects project from git, creates structured checkpoint

set -e

CKPT_DIR="$HOME/.memory/contextkeeper"
CHECKPOINTS_DIR="$CKPT_DIR/checkpoints"
PROJECTS_DIR="$CKPT_DIR/projects"

# Ensure directories exist
mkdir -p "$CHECKPOINTS_DIR" "$PROJECTS_DIR"

# JSON escape function - handles all JSON special characters
json_escape() {
    local str="$1"
    # Escape backslashes first (order matters)
    str="${str//\\/\\\\}"           # \
    str="${str//\"/\\\"}"           # \"
    str="${str//$'\t'/\\t}"          # tab
    str="${str//$'\b'/\\b}"          # backspace
    str="${str//$'\f'/\\f}"          # formfeed
    # Replace newlines/carriage returns with spaces (JSON doesn't allow raw newlines in strings)
    str="${str//$'\n'/ }"
    str="${str//$'\r'/ }"
    printf '%s' "$str"
}

# Auto-detect project from git
auto_detect_project() {
    local git_dir=""
    local project_id="P000"
    local project_name="unknown"
    
    # Find git root
    if git rev-parse --git-dir > /dev/null 2>&1; then
        git_dir=$(git rev-parse --show-toplevel 2>/dev/null)
        project_name=$(basename "$git_dir")
        
        # Map common repos to project IDs
        case "$project_name" in
            spirit) project_id="P003";project_name="SPIRIT" ;;
            botcall) project_id="P002";project_name="BotCall" ;;
            clawhub) project_id="P004";project_name="ClawHub" ;;
            *) project_id="P001";project_name="Workspace" ;;
        esac
        
        echo "$project_id|$project_name|$git_dir"
    else
        echo "P000|unknown|none"
    fi
}

# Get recent git activity
git_activity() {
    local project_dir="$1"
    cd "$project_dir" 2>/dev/null || return
    
    local recent_files=$(git diff --name-only HEAD 2>/dev/null | head -10 | tr '\n' ', ' | sed 's/,$//')
    local recent_commits=$(git log --oneline -3 2>/dev/null | head -1)
    local branch=$(git branch --show-current 2>/dev/null)
    
    echo "files:$recent_files|commits:$recent_commits|branch:$branch"
}

# Parse arguments
MESSAGE="${1:-Auto checkpoint}"
PROJECT_OVERRIDE="${2:-}"

# Auto-detect or use override
if [ -n "$PROJECT_OVERRIDE" ]; then
    PROJECT_ID="$PROJECT_OVERRIDE"
    PROJECT_NAME="Manual"
    GIT_DIR="$PWD"
else
    DETECTED=$(auto_detect_project)
    PROJECT_ID=$(echo "$DETECTED" | cut -d'|' -f1)
    PROJECT_NAME=$(echo "$DETECTED" | cut -d'|' -f2)
    GIT_DIR=$(echo "$DETECTED" | cut -d'|' -f3)
fi

# Skip if not in a project
if [ "$PROJECT_ID" = "P000" ]; then
    echo "⚠️  No git project detected. Run from within a git repository."
    echo "   Or specify project: ckpt.sh 'message' P002"
    exit 1
fi

TIMESTAMP=$(date '+%Y-%m-%d-%H%M%S')
ISO_TIMESTAMP=$(date -u '+%Y-%m-%dT%H:%M:%SZ')

# Get git activity if available
if [ "$GIT_DIR" != "none" ]; then
    ACTIVITY=$(git_activity "$GIT_DIR")
    RECENT_FILES=$(echo "$ACTIVITY" | grep -o 'files:[^|]*' | sed 's/files://')
    RECENT_COMMITS=$(echo "$ACTIVITY" | grep -o 'commits:[^|]*' | sed 's/commits://')
    BRANCH=$(echo "$ACTIVITY" | grep -o 'branch:[^|]*' | sed 's/branch://')
else
    RECENT_FILES=""
    RECENT_COMMITS=""
    BRANCH=""
fi

# Build checkpoint JSON
# Handle empty files_touched array properly
if [ -z "$RECENT_FILES" ]; then
  FILES_JSON=""
else
  FILES_JSON=$(echo "$RECENT_FILES" | awk '{gsub(/, */, "\",\""); print "\"" $0 "\""}')
fi

# Escape values for JSON
SAFE_MESSAGE=$(json_escape "$MESSAGE")
SAFE_PROJECT_NAME=$(json_escape "$PROJECT_NAME")
SAFE_BRANCH=$(json_escape "$BRANCH")
SAFE_RECENT_COMMITS=$(json_escape "$RECENT_COMMITS")

cat > "$CHECKPOINTS_DIR/$TIMESTAMP.json" << JSON
{
  "id": "$TIMESTAMP",
  "timestamp": "$ISO_TIMESTAMP",
  "project_id": "$PROJECT_ID",
  "project_name": "$SAFE_PROJECT_NAME",
  "session_type": "active_development",
  "summary": "$SAFE_MESSAGE",
  "git_branch": "$SAFE_BRANCH",
  "recent_commits": "$SAFE_RECENT_COMMITS",
  "files_touched": [$FILES_JSON],
  "urls": [],
  "commands": [],
  "next_steps": [],
  "auto_detected": true
}
JSON

# Create/update project state
mkdir -p "$PROJECTS_DIR/$PROJECT_ID"
cat > "$PROJECTS_DIR/$PROJECT_ID/latest.json" << JSON
{
  "project_id": "$PROJECT_ID",
  "project_name": "$PROJECT_NAME",
  "last_checkpoint": "$TIMESTAMP",
  "git_dir": "$GIT_DIR",
  "status": "active"
}
JSON

# Update current-state symlink
ln -sf "$CHECKPOINTS_DIR/$TIMESTAMP.json" "$CKPT_DIR/current-state.json" 2>/dev/null || true

echo "🔮 ContextKeeper Checkpoint"
echo "=========================="
echo "✅ Created: $TIMESTAMP"
echo "📁 Project: $PROJECT_NAME ($PROJECT_ID)"
echo "💬 Summary: $MESSAGE"
echo "📂 Files: ${RECENT_FILES:-none}"
echo "🌿 Branch: ${BRANCH:-none}"
echo "📍 Location: $CHECKPOINTS_DIR/$TIMESTAMP.json"
```

### scripts/dashboard.sh

```shell
#!/bin/bash
# ContextKeeper Dashboard v0.1.3
# Shows active projects, recent checkpoints, and status

set -e

CKPT_DIR="$HOME/.memory/contextkeeper"
CHECKPOINTS_DIR="$CKPT_DIR/checkpoints"
PROJECTS_DIR="$CKPT_DIR/projects"

# Initialize variables to ensure they're always defined
PROJECT_ID=""

# Colors (if terminal supports them)
if [ -t 1 ]; then
    BOLD='\033[1m'
    DIM='\033[2m'
    RESET='\033[0m'
    CYAN='\033[36m'
    GREEN='\033[32m'
    YELLOW='\033[33m'
    RED='\033[31m'
else
    BOLD='' DIM='' RESET='' CYAN='' GREEN='' YELLOW='' RED=''
fi

# Header
echo ""
echo "${BOLD}${CYAN}🔮 ContextKeeper Dashboard${RESET}"
echo "${DIM}$(date '+%Y-%m-%d %H:%M UTC')${RESET}"
echo ""

# Check if initialized
if [ ! -d "$CKPT_DIR" ]; then
    echo "${YELLOW}⚠️ ContextKeeper not initialized.${RESET}"
    echo " Run: ckpt.sh to create first checkpoint"
    echo ""
    exit 1
fi

# Current state
CURRENT="$CKPT_DIR/current-state.json"
if [ -L "$CURRENT" ] && [ -f "$CURRENT" ]; then
    echo "${BOLD}Current Session${RESET}"
    echo "─────────────────────────────────────────"
    # Parse current checkpoint (using basic shell tools)
    if [ -f "$CURRENT" ]; then
        PROJECT_ID=$(grep '"project_id"' "$CURRENT" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        PROJECT_NAME=$(grep '"project_name"' "$CURRENT" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        SUMMARY=$(grep '"summary"' "$CURRENT" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/' | cut -c1-60)
        TIMESTAMP=$(grep '"timestamp"' "$CURRENT" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        
        # Convert timestamp to relative time (with improved error handling)
        REL_TIME=""
        if [ -n "$TIMESTAMP" ] && command -v python3 > /dev/null 2>&1; then
            REL_TIME=$(python3 -c "
from datetime import datetime
try:
    ts = '${TIMESTAMP}'.replace('Z', '+00:00')
    td = datetime.utcnow() - datetime.fromisoformat(ts)
    mins = int(td.total_seconds() // 60)
    if mins < 1:
        print('just now')
    elif mins < 60:
        print(f'{mins}m ago')
    elif mins < 1440:
        print(f'{mins//60}h {mins%60}m ago')
    else:
        print(f'{mins//1440}d ago')
except Exception:
    pass
" 2>/dev/null)
        fi
        [ -z "$REL_TIME" ] && REL_TIME="${TIMESTAMP:-unknown}"
        
        echo " ${BOLD}Project:${RESET} $PROJECT_NAME ($PROJECT_ID)"
        echo " ${BOLD}Last checkpoint:${RESET} $REL_TIME"
        echo " ${BOLD}Summary:${RESET} $SUMMARY"
        echo ""
    fi
elif [ -L "$CURRENT" ] && [ ! -f "$CURRENT" ]; then
    # Broken symlink - clean it up
    rm -f "$CURRENT"
    echo "${YELLOW}⚠️ Current checkpoint was deleted. Run ckpt.sh to create a new one.${RESET}"
    echo ""
fi

# Active Projects
echo "${BOLD}Active Projects${RESET}"
echo "─────────────────────────────────────────"
if [ -d "$PROJECTS_DIR" ]; then
    PROJECT_COUNT=0
    for proj in "$PROJECTS_DIR"/*/latest.json; do
        [ -f "$proj" ] || continue
        PROJECT_COUNT=$((PROJECT_COUNT + 1))
        PROJ_ID=$(basename "$(dirname "$proj")")
        PROJ_NAME=$(grep '"project_name"' "$proj" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        LAST_CHECKPOINT=$(grep '"last_checkpoint"' "$proj" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        STATUS=$(grep '"status"' "$proj" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        case "$STATUS" in
            active) ICON="${GREEN}●${RESET}" ;;
            blocked) ICON="${RED}●${RESET}" ;;
            paused) ICON="${YELLOW}○${RESET}" ;;
            *) ICON="${DIM}○${RESET}" ;;
        esac
        if [ "$PROJ_ID" = "$PROJECT_ID" ]; then
            echo " ${ICON} ${BOLD}${PROJ_NAME}${RESET} ${DIM}($PROJ_ID) — active${RESET}"
        else
            echo " ${ICON} ${PROJ_NAME} ${DIM}($PROJ_ID) — $STATUS${RESET}"
        fi
    done
    if [ "$PROJECT_COUNT" -eq 0 ]; then
        echo " ${DIM}No projects tracked yet.${RESET}"
        echo " Run: ckpt.sh from within a git repository"
    fi
else
    echo " ${DIM}No projects found.${RESET}"
fi
echo ""

# Recent Checkpoints
echo "${BOLD}Recent Checkpoints${RESET}"
echo "─────────────────────────────────────────"
if [ -d "$CHECKPOINTS_DIR" ]; then
    # Get latest 5 checkpoints
    ls -t "$CHECKPOINTS_DIR"/*.json 2>/dev/null | head -5 | while read -r ckpt; do
        [ -f "$ckpt" ] || continue
        CKPT_NAME=$(basename "$ckpt" .json)
        CKPT_PROJ=$(grep '"project_name"' "$ckpt" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        CKPT_TIME=$(grep '"timestamp"' "$ckpt" 2>/dev/null | head -1 | sed 's/.*: *"\([^"]*\)".*/\1/')
        echo " ${DIM}${CKPT_TIME:11:5}${RESET} ${CYAN}$CKPT_PROJ${RESET}"
    done || echo " ${DIM}No checkpoints yet${RESET}"
else
    echo " ${DIM}No checkpoints directory${RESET}"
fi
echo ""

# Quick Actions
echo "${BOLD}Quick Actions${RESET}"
echo "─────────────────────────────────────────"
echo " ckpt.sh                 # Create checkpoint"
echo " ckpt.sh \"message\"      # Checkpoint with summary"
echo " dashboard.sh            # View project state"
echo " ls ~/.memory/contextkeeper/  # Browse checkpoints"
echo ""
```

