---
name: memory-maintenance
version: 1.0.0
description: "Intelligent memory management for OpenClaw agents. Reviews daily notes, suggests MEMORY.md updates, maintains directory health, and auto-cleans old files. Recommended for agents with growing memory footprints."
homepage: https://github.com/MaxLaurieHutchinson/memory-maintenance
author: 
  name: "Max Hutchinson"
  email: "max.hutchinson258@gmail.com"
  url: "https://github.com/MaxLaurieHutchinson"
tags: ["memory", "maintenance", "automation", "agent-improvement", "workflow"]
metadata:
  openclaw:
    emoji: 🧹
    requires: 
      bins: ["gemini", "jq"]
      env: ["GEMINI_API_KEY"]
    install:
      - id: setup
        kind: script
        script: ./scripts/install.sh
        label: "Install memory maintenance"
---

# Memory Maintenance Skill

Intelligent memory management for OpenClaw agents. Reviews daily notes, suggests MEMORY.md updates, maintains directory health, and auto-cleans old files.

## Why This Exists

Agents wake up fresh every session. Without maintenance:
- Daily notes pile up and become unsearchable
- Important decisions get buried in old sessions
- Context windows fill with irrelevant history
- You repeat the same context-setting every day

This skill automates the tedious work of keeping your agent's memory organized and actionable.

## Features

- **Content Review**: Analyzes daily notes and suggests MEMORY.md updates
- **Directory Health**: Monitors memory/ directory for naming issues, fragmentation, bloat
- **Auto-Cleanup**: Archives old reviews (7+ days) and enforces retention policy (30 days)
- **Safe by Default**: Content changes require approval; only safe maintenance auto-applies

## Recommended Model

This skill works well with lightweight models. We recommend:
- **Primary**: `gemini-2.5-flash` (fast, cost-effective)
- **Fallback**: `gemini-2.5-flash-lite` (if rate limits hit)

Both handle the structured output and analysis tasks efficiently.

## Quick Start

```bash
# Install the skill
clawhub install memory-maintenance

# Configure (optional)
# Edit config/settings.json to customize schedule, retention, etc.

# Run manually
openclaw skill memory-maintenance run

# Or let it run automatically via cron (configured during install)
```

## Architecture

```
Daily Session Notes (memory/YYYY-MM-DD.md)
    ↓
Review Agent (scheduled daily)
    ↓
Structured Suggestions (JSON)
    ↓
Human Review (markdown report)
    ↓
Approved Updates → MEMORY.md
    ↓
Auto-Cleanup (archive old files)
```

## Workflow

1. **Daily Review** (23:00 by default)
   - Scans configurable lookback period (default: 7 days)
   - Checks memory/ directory health
   - Generates suggestions via LLM
   - Outputs structured JSON + human-readable markdown

2. **Human Review**
   - Read `agents/memory/review-v2-YYYY-MM-DD.md`
   - Approve/reject suggestions

3. **Apply Changes**
   ```bash
   # Dry run (preview)
   openclaw skill memory-maintenance apply --dry-run 2026-02-05
   
   # Apply safe changes (archiving, cleanup)
   openclaw skill memory-maintenance apply --safe 2026-02-05
   
   # Apply all (requires confirmation)
   openclaw skill memory-maintenance apply --all 2026-02-05
   ```

4. **Auto-Cleanup** (runs after successful review)
   - Archives reviews older than configured threshold
   - Deletes archive files older than retention period
   - Cleans up error logs

## Configuration

Edit `config/settings.json`:

```json
{
  "schedule": {
    "enabled": true,
    "time": "23:00",
    "timezone": "Europe/London"
  },
  "review": {
    "lookback_days": 7,
    "model": "gemini-2.5-flash",
    "max_suggestions": 10
  },
  "maintenance": {
    "archive_after_days": 7,
    "retention_days": 30,
    "consolidate_fragments": true,
    "auto_archive_safe": true
  },
  "safety": {
    "require_approval_for_content": true,
    "require_approval_for_delete": true,
    "trash_instead_of_delete": true
  }
}
```

## Safety

- **Content suggestions**: Never auto-applied (human review mandatory)
- **Safe maintenance** (archiving): Auto-applied with `--safe`
- **Risky operations** (delete, rename): Require `--all` + confirmation
- **Trash recovery**: Deleted files go to `agents/memory/.trash/` (recoverable for retention period)

## Commands

```bash
# Run review manually
openclaw skill memory-maintenance review

# Apply changes
openclaw skill memory-maintenance apply [--dry-run|--safe|--all] DATE

# Run cleanup
openclaw skill memory-maintenance cleanup

# Check status
openclaw skill memory-maintenance status

# View stats
openclaw skill memory-maintenance stats
```

## Integration with MEMORY.md

The skill suggests updates to standard MEMORY.md sections:
- Agent Identity and Core Preferences
- Infrastructure/Setup
- Memory Management
- Backup & Migration
- Contacts
- Scheduled Operations
- Content Creation & Projects
- Active Projects

## Files

### Output
- `agents/memory/review-v2-YYYY-MM-DD.json` — Structured suggestions
- `agents/memory/review-v2-YYYY-MM-DD.md` — Human-readable report
- `agents/memory/stats.json` — Aggregate statistics

### Archive
- `agents/memory/archive/YYYY-MM/` — Monthly buckets
- `agents/memory/.trash/` — Recoverable deletions

## Requirements

- OpenClaw >= 2026.2.0
- Gemini CLI (`brew install gemini-cli`)
- jq (`brew install jq`)
- Gemini API key (from Google AI Studio)

## Troubleshooting

**"Gemini failed"**
→ Check `GEMINI_API_KEY` is set in `.env` or environment

**"No suggestions generated"**
→ Check daily notes exist in `memory/YYYY-MM-DD.md`
→ Review error logs in `agents/memory/error-*.txt`

**"Too many maintenance tasks"**
→ Run `openclaw skill memory-maintenance apply --safe` to archive old files
→ Adjust `archive_after_days` in config

## Author

Built by **Max Hutchinson** as part of an AI agent infrastructure exploration.

- GitHub: [@MaxLaurieHutchinson](https://github.com/MaxLaurieHutchinson)
- Agent: Ash (OpenClaw)

## License

MIT — Free to use, modify, distribute.

---

*Part of the Hybrid Agent Architecture. Built for agents that improve over time.*

## [Additional Markdown]

### README.md

# Memory Maintenance Skill

Intelligent memory management for OpenClaw agents.

## What It Does

1. **Reviews daily notes** → Suggests MEMORY.md updates
2. **Checks directory health** → Finds fragmentation, naming issues
3. **Auto-cleans** → Archives old reviews, enforces retention

## Quick Start

```bash
# Install
bash scripts/install.sh

# Run review
bash scripts/review.sh

# Check status
bash scripts/status.sh

# Apply changes (after review)
bash scripts/apply.sh --safe YYYY-MM-DD
```

## Recommended Model

- **Primary**: `gemini-2.5-flash` (fast, efficient)
- **Fallback**: `gemini-2.5-flash-lite` (if needed)

## Architecture

Uses LLM for review, runs on cron schedule, human approval for content changes, auto-cleanup for maintenance tasks.

## Safety

- Content suggestions → Never auto-applied
- Safe maintenance (archiving) → Auto with `--safe`
- Risky operations → Require `--all` + confirmation
- Trash recovery → Deleted files recoverable

## Files

```
scripts/
  review.sh       # Main daily review
  apply.sh        # Apply approved changes
  cleanup.sh      # Archive & retention
  status.sh       # Check system health
  install.sh      # One-time setup

config/
  settings.json   # User configuration

SKILL.md          # Full documentation
```

## Author

**Max Hutchinson** — Building AI agent infrastructure.

- GitHub: [@MaxLaurieHutchinson](https://github.com/MaxLaurieHutchinson)
- Agent: Ash

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maxlauriehutchinson",
  "slug": "memory-maintenance",
  "displayName": "Memory Maintenance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770380193965,
    "commit": "https://github.com/openclaw/skills/commit/275ca5b1b7eaa318513db7d043b25fcf0f2918c2"
  },
  "history": []
}
```

### config/settings.json

```json
{
  "version": "2.0.0",
  "schedule": {
    "enabled": true,
    "time": "23:00",
    "timezone": "Europe/London"
  },
  "review": {
    "lookback_days": 7,
    "gemini_model": "gemini-2.5-flash",
    "max_suggestions": 10
  },
  "maintenance": {
    "archive_after_days": 7,
    "retention_days": 30,
    "consolidate_fragments": true,
    "auto_archive_safe": true
  },
  "safety": {
    "require_approval_for_content": true,
    "require_approval_for_delete": true,
    "trash_instead_of_delete": true
  }
}
```

### scripts/apply.sh

```shell
#!/bin/bash
# Memory Maintenance Agent v2 - Apply Script
# Applies suggestions from memory-maintenance-v2.sh review
# Usage: memory-maintenance-apply.sh [--dry-run|--safe|--all] YYYY-MM-DD

set -e

WORKSPACE="/Users/maxhutchinson/.openclaw/workspace"
OUTPUT_DIR="$WORKSPACE/agents/memory"

# Parse arguments
MODE="dry-run"  # default
DATE=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --dry-run)
            MODE="dry-run"
            shift
            ;;
        --safe)
            MODE="safe"
            shift
            ;;
            MODE="all"
            shift
            ;;
        -*|--*)
            echo "Unknown option: $1"
            echo "Usage: $0 [--dry-run|--safe|--all] YYYY-MM-DD"
            exit 1
            ;;
        *)
            DATE="$1"
            shift
            ;;
    esac
done

if [ -z "$DATE" ]; then
    echo "Error: Date required (YYYY-MM-DD format)"
    echo "Usage: $0 [--dry-run|--safe|--all] YYYY-MM-DD"
    exit 1
fi

REVIEW_FILE="$OUTPUT_DIR/review-v2-${DATE}.json"

if [ ! -f "$REVIEW_FILE" ]; then
    echo "Error: Review file not found: $REVIEW_FILE"
    echo "Run memory-maintenance-v2.sh first to generate review."
    exit 1
fi

echo "=========================================="
echo "Memory Maintenance Apply: ${DATE}"
echo "Mode: ${MODE}"
echo "=========================================="
echo ""

# Stats
CONTENT_COUNT=$(jq '.content_suggestions | length' "$REVIEW_FILE")
MAINT_COUNT=$(jq '.maintenance_suggestions | length' "$REVIEW_FILE")
SAFE_COUNT=$(jq '[.maintenance_suggestions[] | select(.safe_to_auto == true)] | length' "$REVIEW_FILE")

echo "Review contains:"
echo "  - Content suggestions: $CONTENT_COUNT"
echo "  - Maintenance tasks: $MAINT_COUNT"
echo "  - Safe to auto-apply: $SAFE_COUNT"
echo ""

# ============================================
# DRY RUN MODE
# ============================================

if [ "$MODE" = "dry-run" ]; then
    echo "=== DRY RUN - No changes will be made ==="
    echo ""
    
    echo "Content suggestions that would be applied:"
    jq -r '.content_suggestions[] | "  [\(.priority)] \(.type) to \(.section): \(.proposed_text | .[0:60])..."' "$REVIEW_FILE" 2>/dev/null || echo "  (none)"
    echo ""
    
    echo "Maintenance tasks that would be applied:"
    if [ "$MODE" = "safe" ]; then
        jq -r '.maintenance_suggestions[] | select(.safe_to_auto == true) | "  [\(.type)] \(.target) -> \(.action)"' "$REVIEW_FILE" 2>/dev/null || echo "  (none)"
    else
        jq -r '.maintenance_suggestions[] | "  [\(.type)] \(.target) -> \(.action) (safe: \(.safe_to_auto))"' "$REVIEW_FILE" 2>/dev/null || echo "  (none)"
    fi
    echo ""
    
    echo "To apply changes, run:"
    echo "  $0 --safe $DATE    # Apply only safe changes"
    echo "  $0 --all $DATE     # Apply all changes (requires confirmation)"
    exit 0
fi

# ============================================
# SAFE MODE - Apply only safe maintenance tasks
# ============================================

if [ "$MODE" = "safe" ]; then
    echo "=== SAFE MODE - Applying only safe-to-auto changes ==="
    echo ""
    
    # Content suggestions are NEVER auto-applied (always require human review)
    echo "Content suggestions ($CONTENT_COUNT): SKIPPED (requires manual review)"
    echo ""
    
    # Apply safe maintenance tasks
    echo "Applying safe maintenance tasks..."
    SAFE_TASKS=$(jq -c '.maintenance_suggestions[] | select(.safe_to_auto == true)' "$REVIEW_FILE" 2>/dev/null || echo "")
    
    if [ -z "$SAFE_TASKS" ]; then
        echo "  No safe tasks to apply."
    else
        echo "$SAFE_TASKS" | while IFS= read -r task; do
            TYPE=$(echo "$task" | jq -r '.type')
            TARGET=$(echo "$task" | jq -r '.target')
            ACTION=$(echo "$task" | jq -r '.action')
            
            echo "  Processing: $TYPE $TARGET"
            
            case "$TYPE" in
                archive)
                    # Move to archive directory
                    if [ -f "$WORKSPACE/$TARGET" ]; then
                        BASENAME=$(basename "$TARGET")
                        mkdir -p "$WORKSPACE/memory/archive"
                        mv "$WORKSPACE/$TARGET" "$WORKSPACE/memory/archive/$BASENAME"
                        echo "    ✓ Archived to memory/archive/$BASENAME"
                    else
                        echo "    ✗ File not found: $TARGET"
                    fi
                    ;;
                *)
                    echo "    ⚠ Skipped (only 'archive' is auto-safe)"
                    ;;
            esac
        done
    fi
    
    echo ""
    echo "Safe mode complete."
    echo ""
    echo "Manual review still needed for:"
    echo "  - $CONTENT_COUNT content suggestions (update MEMORY.md)"
    UNSAFE_COUNT=$(jq '[.maintenance_suggestions[] | select(.safe_to_auto != true)] | length' "$REVIEW_FILE")
    echo "  - $UNSAFE_COUNT maintenance tasks (requires --all mode)"
    exit 0
fi

# ============================================
# ALL MODE - Apply everything (with confirmation)
# ============================================

if [ "$MODE" = "all" ]; then
    echo "=== ALL MODE - This will apply ALL suggestions ==="
    echo ""
    
    # Show what's about to happen
    echo "CONTENT SUGGESTIONS TO APPLY:"
    jq -r '.content_suggestions[] | "  [\(.priority)] \(.type) to \(.section)"' "$REVIEW_FILE" 2>/dev/null || echo "  (none)"
    echo ""
    
    echo "MAINTENANCE TASKS TO APPLY:"
    jq -r '.maintenance_suggestions[] | "  [\(.type)] \(.target) -> \(.action)"' "$REVIEW_FILE" 2>/dev/null || echo "  (none)"
    echo ""
    
    echo "⚠️  WARNING: This will modify MEMORY.md and move/delete files!"
    read -p "Type 'APPLY' to confirm: " CONFIRM
    
    if [ "$CONFIRM" != "APPLY" ]; then
        echo "Cancelled."
        exit 0
    fi
    
    echo ""
    echo "Applying all changes..."
    echo ""
    
    # Apply content suggestions to MEMORY.md
    if [ "$CONTENT_COUNT" -gt 0 ]; then
        echo "Applying content suggestions to MEMORY.md..."
        echo "  (This requires Gemini to generate the updated MEMORY.md)"
        echo "  Feature coming in v2.1 - for now, apply manually or tell me:"
        echo "  'Apply memory suggestions from $DATE'"
    fi
    
    # Apply all maintenance tasks
    if [ "$MAINT_COUNT" -gt 0 ]; then
        echo ""
        echo "Applying maintenance tasks..."
        
        jq -c '.maintenance_suggestions[]' "$REVIEW_FILE" | while IFS= read -r task; do
            TYPE=$(echo "$task" | jq -r '.type')
            TARGET=$(echo "$task" | jq -r '.target')
            ACTION=$(echo "$task" | jq -r '.action')
            
            echo "  Processing: $TYPE $TARGET"
            
            case "$TYPE" in
                archive)
                    if [ -f "$WORKSPACE/$TARGET" ]; then
                        BASENAME=$(basename "$TARGET")
                        mkdir -p "$WORKSPACE/memory/archive"
                        mv "$WORKSPACE/$TARGET" "$WORKSPACE/memory/archive/$BASENAME"
                        echo "    ✓ Archived"
                    else
                        echo "    ✗ Not found"
                    fi
                    ;;
                rename)
                    # Parse "old -> new" from action
                    OLD=$(echo "$ACTION" | sed 's/.*-> *//')
                    if [ -f "$WORKSPACE/$TARGET" ]; then
                        mv "$WORKSPACE/$TARGET" "$WORKSPACE/$OLD"
                        echo "    ✓ Renamed to $OLD"
                    fi
                    ;;
                delete)
                    if [ -f "$WORKSPACE/$TARGET" ]; then
                        # Move to trash instead of permanent delete
                        mkdir -p "$WORKSPACE/memory/.trash"
                        BASENAME=$(basename "$TARGET")
                        mv "$WORKSPACE/$TARGET" "$WORKSPACE/memory/.trash/${BASENAME}.$(date +%s)"
                        echo "    ✓ Moved to trash (recoverable)"
                    fi
                    ;;
                consolidate)
                    echo "    ⚠ Consolidation requires manual review"
                    ;;
                *)
                    echo "    ⚠ Unknown type: $TYPE"
                    ;;
            esac
        done
    fi
    
    echo ""
    echo "All mode complete."
    echo ""
    echo "Note: Content suggestions for MEMORY.md were not auto-applied."
    echo "Tell me: 'Apply memory suggestions from $DATE' to apply content updates."
    exit 0
fi
```

### scripts/cleanup.sh

```shell
#!/bin/bash
# Memory Maintenance Agent v2 - Auto-cleanup
# Archives old reviews and enforces retention policy
# Run daily after memory-maintenance-v2.sh

set -e

WORKSPACE="/Users/maxhutchinson/.openclaw/workspace"
MEMORY_DIR="$WORKSPACE/agents/memory"
DATE=$(date +%Y-%m-%d)
TIMESTAMP=$(date +%Y-%m-%d-%H%M)

echo "[$TIMESTAMP] Starting memory cleanup..."

# Create archive structure
mkdir -p "$MEMORY_DIR/archive/$(date +%Y-%m)"
mkdir -p "$MEMORY_DIR/.trash"

# ============================================
# STEP 1: Clean up error logs if successful review exists
# ============================================
LATEST_REVIEW=$(ls -1 "$MEMORY_DIR"/review-v2-*.json 2>/dev/null | tail -1)
if [ -n "$LATEST_REVIEW" ]; then
    # If we have a successful review, delete error logs from today
    TODAY_ERRORS=$(find "$MEMORY_DIR" -name "error-*${DATE}*.txt" -type f 2>/dev/null)
    if [ -n "$TODAY_ERRORS" ]; then
        echo "[$TIMESTAMP] Cleaning up $(echo "$TODAY_ERRORS" | wc -l | tr -d ' ') error logs..."
        echo "$TODAY_ERRORS" | while read -r f; do
            mv "$f" "$MEMORY_DIR/.trash/"
        done
    fi
fi

# ============================================
# STEP 2: Archive reviews older than 7 days
# ============================================
echo "[$TIMESTAMP] Archiving reviews older than 7 days..."
ARCHIVED_COUNT=0

find "$MEMORY_DIR" -maxdepth 1 -name "review-v2-*.json" -type f -mtime +7 2>/dev/null | while read -r file; do
    BASENAME=$(basename "$file")
    FILE_DATE=$(echo "$BASENAME" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
    if [ -n "$FILE_DATE" ]; then
        MONTH=$(echo "$FILE_DATE" | cut -d'-' -f1-2)
        mkdir -p "$MEMORY_DIR/archive/$MONTH"
        mv "$file" "$MEMORY_DIR/archive/$MONTH/"
        # Also move corresponding .md if exists
        MD_FILE="${file%.json}.md"
        if [ -f "$MD_FILE" ]; then
            mv "$MD_FILE" "$MEMORY_DIR/archive/$MONTH/"
        fi
        ARCHIVED_COUNT=$((ARCHIVED_COUNT + 1))
        echo "  Archived: $BASENAME → archive/$MONTH/"
    fi
done

# ============================================
# STEP 3: Enforce retention policy (delete archive >30 days)
# ============================================
echo "[$TIMESTAMP] Enforcing 30-day retention policy..."
DELETED_COUNT=0

find "$MEMORY_DIR/archive" -type f -mtime +30 2>/dev/null | while read -r file; do
    mv "$file" "$MEMORY_DIR/.trash/"
    DELETED_COUNT=$((DELETED_COUNT + 1))
    echo "  Moved to trash: $(basename "$file")"
done

# ============================================
# STEP 4: Clean up .consolidated directory if >7 days old
# ============================================
if [ -d "$WORKSPACE/memory/.consolidated" ]; then
    CONSOLIDATED_AGE=$(find "$WORKSPACE/memory/.consolidated" -type f -mtime +7 2>/dev/null | wc -l | tr -d ' ')
    if [ "$CONSOLIDATED_AGE" -gt 0 ]; then
        echo "[$TIMESTAMP] Cleaning up old consolidated fragments..."
        find "$WORKSPACE/memory/.consolidated" -type f -mtime +7 -exec rm {} \;
        rmdir "$WORKSPACE/memory/.consolidated" 2>/dev/null || true
    fi
fi

# ============================================
# STEP 5: Update stats
# ============================================
STATS_FILE="$MEMORY_DIR/stats.json"
CURRENT_STATS=$(cat "$STATS_FILE" 2>/dev/null || echo '{}')

echo "$CURRENT_STATS" | jq --arg date "$DATE" --arg archived "$ARCHIVED_COUNT" --arg deleted "$DELETED_COUNT" '{
    lastCleanup: $date,
    totalArchived: (.totalArchived // 0) + ($archived | tonumber),
    totalDeleted: (.totalDeleted // 0) + ($deleted | tonumber),
    cleanupHistory: ((.cleanupHistory // []) + [{date: $date, archived: ($archived | tonumber), deleted: ($deleted | tonumber)}] | last(10))
}' > "$STATS_FILE.tmp"

mv "$STATS_FILE.tmp" "$STATS_FILE"

echo "[$TIMESTAMP] Cleanup complete:"
echo "  - Archived: $ARCHIVED_COUNT"
echo "  - Deleted: $DELETED_COUNT"
echo "  - Stats: $STATS_FILE"
```

### scripts/install.sh

```shell
#!/bin/bash
# Memory Maintenance Skill - Install Script

set -e

WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🔧 Installing Memory Maintenance Skill..."

# Check dependencies
echo "Checking dependencies..."
if ! command -v gemini &> /dev/null; then
    echo "⚠️  Gemini CLI not found. Install with: brew install gemini-cli"
    exit 1
fi

if ! command -v jq &> /dev/null; then
    echo "⚠️  jq not found. Install with: brew install jq"
    exit 1
fi

# Check Gemini auth
if [ -z "$GEMINI_API_KEY" ]; then
    if [ -f "$WORKSPACE/.env" ]; then
        set -a
        source "$WORKSPACE/.env"
        set +a
    fi
fi

if [ -z "$GEMINI_API_KEY" ]; then
    echo "⚠️  GEMINI_API_KEY not set. Add to $WORKSPACE/.env"
    exit 1
fi

echo "✅ Dependencies OK"

# Create directories
mkdir -p "$WORKSPACE/agents/memory/archive"
mkdir -p "$WORKSPACE/agents/memory/.trash"
mkdir -p "$WORKSPACE/agents/cron"
mkdir -p "$WORKSPACE/memory/archive"

# Copy scripts
echo "Installing scripts..."
cp "$SCRIPT_DIR/review.sh" "$WORKSPACE/agents/cron/memory-maintenance-review.sh"
cp "$SCRIPT_DIR/apply.sh" "$WORKSPACE/agents/cron/memory-maintenance-apply.sh"
cp "$SCRIPT_DIR/cleanup.sh" "$WORKSPACE/agents/cron/memory-maintenance-cleanup.sh"

chmod +x "$WORKSPACE/agents/cron"/memory-maintenance-*.sh

# Install config if not exists
if [ ! -f "$WORKSPACE/skills/memory-maintenance/config/settings.json" ]; then
    echo "Creating default config..."
    mkdir -p "$WORKSPACE/skills/memory-maintenance/config"
    cat > "$WORKSPACE/skills/memory-maintenance/config/settings.json" << 'EOF'
{
  "version": "2.0.0",
  "schedule": {
    "enabled": true,
    "time": "23:00",
    "timezone": "Europe/London"
  },
  "review": {
    "lookback_days": 7,
    "gemini_model": "gemini-2.5-flash",
    "max_suggestions": 10
  },
  "maintenance": {
    "archive_after_days": 7,
    "retention_days": 30,
    "consolidate_fragments": true,
    "auto_archive_safe": true
  },
  "safety": {
    "require_approval_for_content": true,
    "require_approval_for_delete": true,
    "trash_instead_of_delete": true
  }
}
EOF
fi

# Add cron job if not exists
echo "Checking cron job..."
if ! openclaw cron list 2>/dev/null | grep -q "memory-maintenance"; then
    echo "Adding daily cron job..."
    openclaw cron add --name "memory-maintenance" \
        --schedule "0 23 * * *" \
        --command "Run memory maintenance review" \
        --model gemini
fi

echo ""
echo "✅ Memory Maintenance Skill installed!"
echo ""
echo "Next steps:"
echo "  1. Review config: $WORKSPACE/skills/memory-maintenance/config/settings.json"
echo "  2. Test manually: bash $WORKSPACE/agents/cron/memory-maintenance-review.sh"
echo "  3. Check output: $WORKSPACE/agents/memory/"
echo ""
echo "Commands:"
echo "  openclaw skill memory-maintenance review    # Run review"
echo "  openclaw skill memory-maintenance apply     # Apply changes"
echo "  openclaw skill memory-maintenance cleanup   # Run cleanup"
```

### scripts/review.sh

```shell
#!/bin/bash
# Memory Maintenance Agent v2 - Enhanced Review
# Reviews: daily notes + memory directory health + file organization
# Triggered daily at 23:00 via OpenClaw cron
# Outputs suggestions for human review; NEVER auto-applies

set -e

# Load environment
if [ -f "/Users/maxhutchinson/.openclaw/workspace/.env" ]; then
    set -a
    source /Users/maxhutchinson/.openclaw/workspace/.env
    set +a
fi

WORKSPACE="/Users/maxhutchinson/.openclaw/workspace"
OUTPUT_DIR="$WORKSPACE/agents/memory"
DATE=$(date +%Y-%m-%d)
TIMESTAMP=$(date +%Y-%m-%d-%H%M)

echo "[$TIMESTAMP] Starting memory maintenance v2 scan..."

# ============================================
# COLLECT DATA FOR REVIEW
# ============================================

# 1. Daily notes from last 7 days (existing)
DAILY_NOTES=""
for i in {0..6}; do
    DAY=$(date -v-${i}d +%Y-%m-%d 2>/dev/null || date -d "${i} days ago" +%Y-%m-%d 2>/dev/null)
    NOTE_FILE="$WORKSPACE/memory/${DAY}.md"
    if [ -f "$NOTE_FILE" ]; then
        DAILY_NOTES="${DAILY_NOTES}

=== ${DAY}.md ===

$(cat "$NOTE_FILE")"
    fi
done

# 2. Memory directory inventory
MEMORY_DIR_LIST=$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" -o -name "*.txt" -o -name "*.json" 2>/dev/null | sort)
MEMORY_DIR_COUNT=$(echo "$MEMORY_DIR_LIST" | grep -c "." || echo "0")

# 3. Archive directory status
ARCHIVE_COUNT=$(find "$WORKSPACE/memory/archive" -type f 2>/dev/null | wc -l)

# 4. Files older than 30 days (candidates for archiving)
OLD_FILES=$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" -mtime +30 2>/dev/null | head -20)
OLD_FILES_COUNT=$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" -mtime +30 2>/dev/null | wc -l | tr -d ' ')

# 5. Non-standard files in memory/ (not YYYY-MM-DD.md format)
NON_STANDARD=$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" ! -name "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md" 2>/dev/null | head -20)
NON_STANDARD_COUNT=$(find "$WORKSPACE/memory" -maxdepth 1 -name "*.md" ! -name "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].md" 2>/dev/null | wc -l | tr -d ' ')

# 6. Current memory files for context
MEMORY_MD=$(cat "$WORKSPACE/MEMORY.md" 2>/dev/null || echo "")
USER_MD=$(cat "$WORKSPACE/USER.md" 2>/dev/null || echo "")

echo "[$TIMESTAMP] Found:"
echo "  - Daily notes: $(echo "$DAILY_NOTES" | grep -c "=== " || echo 0)"
echo "  - Memory dir files: $MEMORY_DIR_COUNT"
echo "  - Archive files: $ARCHIVE_COUNT"
echo "  - Files >30 days old: $OLD_FILES_COUNT"
echo "  - Non-standard names: $NON_STANDARD_COUNT"

# ============================================
# BUILD COMPREHENSIVE PROMPT
# ============================================

PROMPT=$(cat << 'PROMPTEOF'
TASK: Comprehensive Memory Maintenance Review

You are a memory maintenance agent. Review the workspace memory system and suggest improvements.

REVIEW_SCOPE:
1. Content review (daily notes → MEMORY.md updates)
2. Directory health (file organization, naming, archiving)
3. Data hygiene (duplicates, orphans, bloat)

INPUT DATA:

## Daily Notes (Last 7 Days):
PROMPTEOF
)

echo "$DAILY_NOTES" >> "$OUTPUT_DIR/.prompt.tmp"

cat >> "$OUTPUT_DIR/.prompt.tmp" << 'PROMPTEOF'

## Current MEMORY.md:
PROMPTEOF

echo "$MEMORY_MD" >> "$OUTPUT_DIR/.prompt.tmp"

cat >> "$OUTPUT_DIR/.prompt.tmp" << 'PROMPTEOF'

## Current USER.md:
PROMPTEOF

echo "$USER_MD" >> "$OUTPUT_DIR/.prompt.tmp"

cat >> "$OUTPUT_DIR/.prompt.tmp" << PROMPTEOF

## Memory Directory Status:
- Total files in memory/: $MEMORY_DIR_COUNT
- Files in archive/: $ARCHIVE_COUNT
- Files >30 days old (candidates for archive): $OLD_FILES_COUNT
- Non-standard filenames: $NON_STANDARD_COUNT

## Files Requiring Attention:

### Old Files (>30 days):
$OLD_FILES

### Non-Standard Filenames:
$NON_STANDARD

INSTRUCTIONS:

Generate TWO types of suggestions:

### Type A: Content Updates (to MEMORY.md)
Review daily notes and suggest additions/updates to MEMORY.md sections:
- Significant decisions and reasoning
- New preferences or constraints about Max
- Relationship updates (people, companies)
- Project status changes
- Infrastructure/tool changes
- Lessons learned

### Type B: Directory Maintenance
Review memory/ directory health:
1. **Archive candidates**: Files >30 days old that should move to memory/archive/
2. **Naming violations**: Files not matching YYYY-MM-DD.md pattern (suggest rename or removal)
3. **Orphaned content**: Files not referenced in MEMORY.md that should be integrated or deleted
4. **Consolidation opportunities**: Multiple small files that could merge
5. **Size issues**: Files >100KB that might need splitting

RULES:
- Be conservative - only suggest high-confidence changes
- Prioritize Type A (content) over Type B (cleanup)
- Never suggest deleting content without backup/archive plan
- Cite specific sources for every suggestion
- Flag any contradictions between notes and MEMORY.md

EXIT CRITERIA:
Return valid JSON only with this structure:

{
  "review_date": "YYYY-MM-DD",
  "summary": {
    "daily_notes_reviewed": number,
    "memory_dir_files": number,
    "archive_files": number,
    "issues_found": number,
    "human_readable_summary": "2-3 paragraphs"
  },
  "content_suggestions": [
    {
      "type": "add|update|delete",
      "section": "which MEMORY.md section",
      "current_text": "existing or null",
      "proposed_text": "new text",
      "rationale": "why this matters",
      "sources": ["memory/2026-02-01.md"],
      "confidence": "high|medium|low",
      "priority": "high|medium|low"
    }
  ],
  "maintenance_suggestions": [
    {
      "type": "archive|rename|delete|consolidate",
      "target": "filepath",
      "action": "specific action to take",
      "reason": "why this needs attention",
      "safe_to_auto": boolean,
      "backup_required": boolean
    }
  ],
  "contradictions": [
    {
      "topic": "what contradicts",
      "memory_says": "from MEMORY.md",
      "notes_say": "from daily notes",
      "resolution": "recommended fix"
    }
  ],
  "stats": {
    "content_suggestions_count": number,
    "maintenance_suggestions_count": number,
    "high_priority_count": number,
    "safe_to_auto_count": number
  }
}

Provide JSON only, no markdown code blocks.
PROMPTEOF

PROMPT=$(cat "$OUTPUT_DIR/.prompt.tmp")
rm -f "$OUTPUT_DIR/.prompt.tmp"

# ============================================
# RUN GEMINI ANALYSIS
# ============================================

echo "[$TIMESTAMP] Running Gemini analysis..."
RESULT_FILE=$(mktemp)

if ! gemini --model gemini-2.5-flash "$PROMPT" > "$RESULT_FILE" 2>&1; then
    echo "[$TIMESTAMP] ERROR: Gemini failed"
    cat "$RESULT_FILE"
    rm -f "$RESULT_FILE"
    exit 1
fi

# Extract JSON (handle wrapper text) - macOS compatible
JSON_FILE=$(mktemp)

# Try to extract JSON from markdown code blocks first
if grep -q "^\s*\`\`\`json" "$RESULT_FILE" 2>/dev/null; then
    # Extract content between ```json and ```
    awk '/^\s*```json/{start=1; next} /^\s*```/{if(start){start=0}} start{print}' "$RESULT_FILE" > "$JSON_FILE"
else
    # Extract content between first { and last }
    awk '/\{/{if(!start){start=1; brace=1}} start{buf=buf $0; for(i=1;i<=length($0);i++){c=substr($0,i,1); if(c=="{")brace++; if(c=="}")brace--; if(brace==0){print buf; buf=""; start=0; break}}}' "$RESULT_FILE" | head -1 > "$JSON_FILE" 2>/dev/null
fi

# If that didn't work, use the whole file
if [ ! -s "$JSON_FILE" ]; then
    cat "$RESULT_FILE" > "$JSON_FILE"
fi

if ! jq empty "$JSON_FILE" 2>/dev/null; then
    echo "[$TIMESTAMP] ERROR: Invalid JSON from Gemini"
    cp "$RESULT_FILE" "$OUTPUT_DIR/error-v2-${TIMESTAMP}.txt"
    rm -f "$RESULT_FILE" "$JSON_FILE"
    exit 1
fi

mv "$JSON_FILE" "$OUTPUT_DIR/review-v2-${DATE}.json"

# ============================================
# GENERATE HUMAN-READABLE REPORT
# ============================================

SUMMARY=$(jq -r '.summary.human_readable_summary // "No summary provided"' "$OUTPUT_DIR/review-v2-${DATE}.json")
CONTENT_COUNT=$(jq '.content_suggestions | length' "$OUTPUT_DIR/review-v2-${DATE}.json")
MAINT_COUNT=$(jq '.maintenance_suggestions | length' "$OUTPUT_DIR/review-v2-${DATE}.json")
HIGH_PRIORITY=$(jq '[.content_suggestions[]? + .maintenance_suggestions[]? | select(.priority == "high" or (.priority == null and .safe_to_auto == false))] | length' "$OUTPUT_DIR/review-v2-${DATE}.json")
SAFE_AUTO=$(jq '[.maintenance_suggestions[] | select(.safe_to_auto == true)] | length' "$OUTPUT_DIR/review-v2-${DATE}.json")

echo "[$TIMESTAMP] Analysis complete:"
echo "  - Content suggestions: $CONTENT_COUNT"
echo "  - Maintenance tasks: $MAINT_COUNT"
echo "  - High priority: $HIGH_PRIORITY"
echo "  - Safe to auto-apply: $SAFE_AUTO"

# Create markdown report
{
echo "# Memory Maintenance Review v2: ${DATE}"
echo ""
echo "## Summary"
echo "$SUMMARY"
echo ""
echo "## Quick Stats"
echo "- **Content suggestions:** $CONTENT_COUNT"
echo "- **Maintenance tasks:** $MAINT_COUNT"
echo "- **High priority:** $HIGH_PRIORITY"
echo "- **Safe to auto-apply:** $SAFE_AUTO"
echo ""
echo "---"
echo ""
echo "## Content Suggestions for MEMORY.md"
echo ""
} > "$OUTPUT_DIR/review-v2-${DATE}.md"

# Add content suggestions
jq -r '.content_suggestions[]? | "
### " + (.priority | ascii_upcase) + ": " + (.type | ascii_upcase) + " - " + .section + "

**Confidence:** " + .confidence + "

**Rationale:** " + .rationale + "

**Current:**
" + (.current_text // "(new addition)") + "

**Proposed:**
" + .proposed_text + "

**Sources:** " + (.sources | join(", ")) + "

---
"' "$OUTPUT_DIR/review-v2-${DATE}.json" >> "$OUTPUT_DIR/review-v2-${DATE}.md"

# Add maintenance section
{
echo ""
echo "## Directory Maintenance Tasks"
echo ""
echo "| Action | Target | Reason | Safe to Auto |"
echo "|--------|--------|--------|--------------|"
} >> "$OUTPUT_DIR/review-v2-${DATE}.md"

jq -r '.maintenance_suggestions[]? | "| " + .type + " | `" + .target + "` | " + .reason + " | " + (if .safe_to_auto then "✅ Yes" else "❌ No" end) + " |"' "$OUTPUT_DIR/review-v2-${DATE}.json" >> "$OUTPUT_DIR/review-v2-${DATE}.md"

# Add contradictions if any
CONTRADICTIONS=$(jq '.contradictions | length' "$OUTPUT_DIR/review-v2-${DATE}.json")
if [ "$CONTRADICTIONS" -gt 0 ]; then
    {
        echo ""
        echo "## ⚠️ Contradictions Found"
        echo ""
    } >> "$OUTPUT_DIR/review-v2-${DATE}.md"
    jq -r '.contradictions[] | "
### " + .topic + "

**MEMORY.md says:** " + .memory_says + "

**Daily notes say:** " + .notes_say + "

**Recommended resolution:** " + .resolution + "

---
"' "$OUTPUT_DIR/review-v2-${DATE}.json" >> "$OUTPUT_DIR/review-v2-${DATE}.md"
fi

# Add actions section
{
echo ""
echo "---"
echo ""
echo "## Next Steps"
echo ""
echo "### To apply content suggestions:"
echo '```bash'
echo "# Review and apply manually, OR:"
echo "Apply memory suggestions from ${DATE}"
echo '```'
echo ""
echo "### To apply maintenance tasks:"
echo '```bash'
echo "# Dry run (see what would happen):"
echo "bash agents/cron/memory-maintenance-apply.sh --dry-run ${DATE}"
echo ""
echo "# Apply safe changes only:"
echo "bash agents/cron/memory-maintenance-apply.sh --safe ${DATE}"
echo ""
echo "# Apply all (including manual review items):"
echo "bash agents/cron/memory-maintenance-apply.sh --all ${DATE}"
echo '```'
echo ""
echo "### To dismiss:"
echo "Tell me: \"Dismiss memory review ${DATE}\""
echo ""
echo "---"
echo ""
echo "*Generated: ${TIMESTAMP}*"
echo "*Review file: agents/memory/review-v2-${DATE}.json*"
} >> "$OUTPUT_DIR/review-v2-${DATE}.md"

# Create alert if high priority items exist
if [ "$HIGH_PRIORITY" -gt 0 ]; then
    {
        echo "# 🔔 Memory Maintenance Alert v2"
        echo ""
        echo "**Date:** ${DATE}"
        echo "**High Priority Items:** ${HIGH_PRIORITY}"
        echo "**Content Suggestions:** ${CONTENT_COUNT}"
        echo "**Maintenance Tasks:** ${MAINT_COUNT}"
        echo ""
        echo "**Quick Actions:**"
        echo "- Read full review: agents/memory/review-v2-${DATE}.md"
        echo "- Apply safe changes: bash agents/cron/memory-maintenance-apply.sh --safe ${DATE}"
        echo "- Review all: Apply memory suggestions from ${DATE}"
    } > "$OUTPUT_DIR/ALERT-review-v2-${DATE}.md"
    echo "[$TIMESTAMP] ALERT created: $OUTPUT_DIR/ALERT-review-v2-${DATE}.md"
fi

# Cleanup
rm -f "$RESULT_FILE"

echo "[$TIMESTAMP] Memory maintenance v2 complete."
echo "[$TIMESTAMP] Review: $OUTPUT_DIR/review-v2-${DATE}.md"
```

### scripts/status.sh

```shell
#!/bin/bash
# Memory Maintenance Skill - Status Check

WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
MEMORY_DIR="$WORKSPACE/agents/memory"

echo "🧹 Memory Maintenance Status"
echo "============================="
echo ""

# Count files
echo "📊 Current State:"
echo "  Memory dir files:      $(find "$WORKSPACE/memory" -maxdepth 1 -name '*.md' 2>/dev/null | wc -l | tr -d ' ')"
echo "  Archive files:         $(find "$WORKSPACE/memory/archive" -type f 2>/dev/null | wc -l | tr -d ' ')"
echo "  Review files:          $(find "$MEMORY_DIR" -maxdepth 1 -name 'review-v2-*.json' 2>/dev/null | wc -l | tr -d ' ')"
echo "  Archived reviews:      $(find "$MEMORY_DIR/archive" -type f 2>/dev/null | wc -l | tr -d ' ')"
echo "  Trash:                 $(find "$MEMORY_DIR/.trash" -type f 2>/dev/null | wc -l | tr -d ' ')"
echo ""

# Last review
LATEST_REVIEW=$(ls -1 "$MEMORY_DIR"/review-v2-*.json 2>/dev/null | tail -1)
if [ -n "$LATEST_REVIEW" ]; then
    REVIEW_DATE=$(basename "$LATEST_REVIEW" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
    echo "📅 Last Review: $REVIEW_DATE"
    
    if [ -f "$LATEST_REVIEW" ]; then
        CONTENT=$(jq '.content_suggestions | length' "$LATEST_REVIEW" 2>/dev/null || echo "0")
        MAINT=$(jq '.maintenance_suggestions | length' "$LATEST_REVIEW" 2>/dev/null || echo "0")
        SAFE=$(jq '[.maintenance_suggestions[] | select(.safe_to_auto == true)] | length' "$LATEST_REVIEW" 2>/dev/null || echo "0")
        
        echo "  Content suggestions:   $CONTENT"
        echo "  Maintenance tasks:     $MAINT"
        echo "  Safe to auto-apply:    $SAFE"
    fi
else
    echo "📅 Last Review: Never"
fi
echo ""

# Stats
if [ -f "$MEMORY_DIR/stats.json" ]; then
    echo "📈 Lifetime Stats:"
    jq -r '. | "  Total archived: \(.totalArchived // 0)\n  Total deleted: \(.totalDeleted // 0)"' "$MEMORY_DIR/stats.json" 2>/dev/null || echo "  (no stats yet)"
    echo ""
fi

# Cron status
echo "⏰ Schedule:"
if openclaw cron list 2>/dev/null | grep -q "memory-maintenance"; then
    echo "  ✅ Cron job active (runs daily at 23:00)"
else
    echo "  ⚠️  Cron job not found"
    echo "     Run: openclaw skill memory-maintenance install"
fi
echo ""

# Next actions
LATEST_REVIEW=$(ls -1 "$MEMORY_DIR"/review-v2-*.md 2>/dev/null | tail -1)
if [ -n "$LATEST_REVIEW" ]; then
    REVIEW_DATE=$(basename "$LATEST_REVIEW" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
    echo "🎯 Next Actions:"
    echo "  1. Review: $LATEST_REVIEW"
    echo "  2. Apply:  openclaw skill memory-maintenance apply --safe $REVIEW_DATE"
    echo "  3. Or:     Tell me 'Apply memory suggestions from $REVIEW_DATE'"
fi
```

