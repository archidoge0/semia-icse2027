# Memory Mastery - OpenClaw Memory System

**A three-layer memory architecture for persistent context across sessions.**

## What This Is

This skill implements a structured memory system for OpenClaw agents, enabling them to maintain context and continuity across sessions through a three-layer architecture:

- **L1 (Daily Logs)**: `memory/YYYY-MM-DD.md` - Append-only daily notes
- **L2 (Long-Term Memory)**: `MEMORY.md` - Curated, permanent knowledge
- **L3 (Vector Search)**: `memory_search` - Semantic search via memory-core plugin

## Why You Need This

**Without this system:**
- Agents wake up "fresh" every session, forgetting previous conversations
- Context is lost between restarts
- Repeated questions about preferences, past decisions, and project status
- No searchable history of what happened when

**With this system:**
- Persistent memory across all sessions
- Daily logs capture everything; long-term memory preserves what matters
- Vector search finds relevant context instantly
- Automatic prompts to save memory before compaction
- Privacy-safe (MEMORY.md only loads in private sessions)

## Before You Install

### Prerequisites

- OpenClaw workspace initialized
- Write access to workspace directory
- (Optional) memory-core plugin for L3 vector search
- (Optional) Embedding API key for vector search

### Diagnostic Check

Run the audit script to see your current memory state:

```bash
bash scripts/audit.sh
```

This will output JSON showing:
- Whether MEMORY.md exists and its size
- Whether memory/ directory exists and file count
- Whether memory_search is available

## Pros & Cons

### ✅ Advantages

1. **Persistent Context**: Agents remember across sessions
2. **Two-Layer Freshness**: Daily logs for raw data, curated memory for insights
3. **Semantic Search**: Find relevant memories by meaning, not just keywords
4. **Auto-Flush**: Prompts to save before compaction (prevents memory loss)
5. **Weekly Maintenance**: Structured review process keeps memory current
6. **Privacy Protection**: MEMORY.md only loads in main sessions (not shared contexts)

### ⚠️ Disadvantages

1. **MEMORY.md Bloat**: Can grow large over time, increasing token usage
2. **Embedding API Cost**: L3 vector search requires external API (e.g., Voyage)
3. **Disk Usage**: Daily logs accumulate (mitigate with archiving)
4. **Maintenance Required**: L2 becomes stale if not reviewed regularly
5. **Manual Curation**: Requires discipline to update MEMORY.md from daily logs

## Installation

### Interactive Setup

**IMPORTANT: This will modify your workspace. You will be asked to confirm before proceeding.**

1. Review the diagnostic output:
   ```bash
   bash scripts/audit.sh
   ```

2. Understand what will change:
   - Creates `memory/` directory (if missing)
   - Creates `MEMORY.md` from template (backs up existing)
   - Appends memory rules to `AGENTS.md`
   - Appends maintenance tasks to `HEARTBEAT.md`

3. Run setup:
   ```bash
   bash scripts/setup.sh /Users/ishikawaryuuta/.openclaw/workspace
   ```

4. The script will:
   - Show you what it plans to do
   - Ask for confirmation (`y/n`)
   - Back up existing files before modification
   - Report success or failure

### What Gets Created/Modified

**Created:**
- `memory/` directory
- `MEMORY.md` (if missing; existing files are backed up)

**Modified:**
- `AGENTS.md` - Appends memory system rules
- `HEARTBEAT.md` - Appends weekly maintenance task

**Backups:**
- Existing files are backed up with `.backup-TIMESTAMP` suffix

## Usage

### Daily Workflow

**At the start of each session**, the agent should:
1. Read `memory/YYYY-MM-DD.md` (today + yesterday)
2. Read `MEMORY.md` (main session only)

**During the session**:
- Write to `memory/YYYY-MM-DD.md` as things happen
- Update `MEMORY.md` for significant decisions or insights

**Before compaction**:
- Agent is prompted to save important context to memory

### Weekly Maintenance

**Run the maintenance helper**:
```bash
bash scripts/maintenance.sh
```

This scans the last 7 days of daily logs and suggests items to integrate into `MEMORY.md`.

**Manual review**:
1. Read suggested items
2. Update `MEMORY.md` with distilled insights
3. Remove outdated information from `MEMORY.md`

### Memory Search (L3)

If you have the memory-core plugin installed:

```javascript
// Search for relevant memories
memory_search("project decisions about X")
```

This uses vector embeddings to find semantically similar content across all memory files.

## File Structure

```
workspace/
├── MEMORY.md                    # L2: Long-term curated memory
├── memory/                      # L1: Daily logs
│   ├── 2026-02-09.md
│   ├── 2026-02-10.md
│   └── heartbeat-state.json     # Heartbeat tracking
├── AGENTS.md                    # Includes memory rules
└── HEARTBEAT.md                 # Includes maintenance tasks
```

## Maintenance Scripts

### audit.sh
**Purpose**: Diagnose current memory state  
**Usage**: `bash scripts/audit.sh`  
**Output**: JSON summary of memory system status

### setup.sh
**Purpose**: Install memory system in workspace  
**Usage**: `bash scripts/setup.sh <workspace_path>`  
**Safety**: Non-destructive, backs up existing files, asks for confirmation

### maintenance.sh
**Purpose**: Suggest L2 integration candidates from recent L1 logs  
**Usage**: `bash scripts/maintenance.sh`  
**Output**: List of items to review for MEMORY.md

## Privacy & Security

- **MEMORY.md** contains personal context and should ONLY be loaded in private/main sessions
- **Daily logs** can contain sensitive information; avoid sharing raw logs
- **Vector embeddings** are stored by the memory-core plugin (check plugin docs for data handling)

## Troubleshooting

**MEMORY.md is too large**
- Archive old sections to `memory/archive/`
- Distill multiple related items into single entries
- Remove outdated information

**Daily logs pile up**
- Create `memory/archive/YYYY-MM/` and move old logs
- Keep 30-90 days active, archive the rest

**Memory search not working**
- Check if memory-core plugin is installed
- Verify embedding API key is configured
- Re-index if necessary (see plugin docs)

**Setup fails**
- Check workspace path is correct
- Ensure write permissions
- Review error messages in script output

## Advanced: Customization

### Modify Templates

Edit files in `templates/` before running setup:
- `MEMORY.md.template` - Customize section structure
- `memory-rules.md` - Adjust memory rules
- `heartbeat-memory.md` - Change maintenance frequency

### Extend Scripts

All scripts are pure bash, zero dependencies. Modify as needed for your workflow.

## Support

This is a self-contained skill. Refer to:
- Script source code (heavily commented)
- OpenClaw AGENTS.md for memory system rules
- memory-core plugin docs for L3 vector search

---

**Version**: 1.0  
**Compatibility**: OpenClaw (macOS/Linux)  
**Dependencies**: None (L3 requires memory-core plugin + embedding API)

## [Additional Markdown]

### templates/heartbeat-memory.md

## 🧠 Memory Maintenance (Memory Mastery)
# Run every few days during heartbeats:
# 1. Read memory/YYYY-MM-DD.md files from the past week
# 2. Identify significant decisions, lessons, or insights
# 3. Update MEMORY.md with distilled learnings
# 4. Remove outdated info from MEMORY.md that's no longer relevant
# 5. Optional: run `bash skills/memory-mastery/scripts/maintenance.sh` for suggestions
#
# Think of it like reviewing a journal and updating your mental model.
# Daily files = raw notes. MEMORY.md = curated wisdom.

### templates/memory-rules.md

## 🧠 Memory System (Memory Mastery)

### Three-Layer Architecture
| Layer | Location | Purpose |
|-------|----------|---------|
| L1 | `memory/YYYY-MM-DD.md` | Daily log (append-only) |
| L2 | `MEMORY.md` | Long-term curated memory |
| L3 | `memory_search` | Vector search (memory-core plugin) |

### Session Startup
1. Read `memory/YYYY-MM-DD.md` for today and yesterday
2. In main/private sessions: also read `MEMORY.md`
3. Never load MEMORY.md in group chats (security)

### Writing Rules
1. **On task completion** → Append to today's `memory/YYYY-MM-DD.md` (L1)
2. **Important decisions** → Write to L1 AND update `MEMORY.md` (L2)
3. **"Remember this"** → Write to file immediately. No mental notes!
4. **Mistakes & lessons** → Record in L1 + update relevant docs
5. **Text > Brain** — if you want to remember it, WRITE IT DOWN 📝

### Searching
- Use `memory_search` tool to semantically search across all memory files
- After searching, use `memory_get` to pull specific lines for context

### Weekly Maintenance
Every 5-7 days (during heartbeat or when prompted):
1. Review recent `memory/YYYY-MM-DD.md` files
2. Identify decisions, lessons, and insights worth keeping long-term
3. Update `MEMORY.md` with distilled learnings
4. Remove outdated info from `MEMORY.md`
5. Run `bash skills/memory-mastery/scripts/maintenance.sh` for suggestions

### Security
- `MEMORY.md` contains personal context — NEVER load in shared/group sessions
- Don't exfiltrate memory contents to external services
- API keys in memory should be references, not raw values


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "koatora20",
  "slug": "memory-mastery",
  "displayName": "Memory Mastery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770654940793,
    "commit": "https://github.com/openclaw/skills/commit/7f9cbab98522e76b358330b7a862213ee53161f5"
  },
  "history": []
}
```

### scripts/audit.sh

```shell
#!/usr/bin/env bash
# Memory Mastery - Audit Script
# Diagnoses the current memory system state in an OpenClaw workspace.
# Usage: bash audit.sh [workspace_path]
# Output: JSON report to stdout

set -euo pipefail

WORKSPACE="${1:-${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}}"

# Helper: check if command exists
has_cmd() { command -v "$1" &>/dev/null; }

# Check MEMORY.md
memory_md="$WORKSPACE/MEMORY.md"
if [ -f "$memory_md" ]; then
  memory_md_exists=true
  memory_md_size=$(wc -c < "$memory_md" | tr -d ' ')
  memory_md_lines=$(wc -l < "$memory_md" | tr -d ' ')
else
  memory_md_exists=false
  memory_md_size=0
  memory_md_lines=0
fi

# Check memory/ directory
memory_dir="$WORKSPACE/memory"
if [ -d "$memory_dir" ]; then
  memory_dir_exists=true
  memory_file_count=$(find "$memory_dir" -name '*.md' -type f 2>/dev/null | wc -l | tr -d ' ')
  if [ "$memory_file_count" -gt 0 ]; then
    memory_total_size=$(find "$memory_dir" -name '*.md' -type f -exec cat {} + 2>/dev/null | wc -c | tr -d ' ')
    memory_oldest=$(find "$memory_dir" -name '????-??-??.md' -type f 2>/dev/null | sort | head -1 | xargs basename 2>/dev/null | sed 's/.md$//' || echo "unknown")
    memory_newest=$(find "$memory_dir" -name '????-??-??.md' -type f 2>/dev/null | sort | tail -1 | xargs basename 2>/dev/null | sed 's/.md$//' || echo "unknown")
  else
    memory_total_size=0
    memory_oldest="none"
    memory_newest="none"
  fi
else
  memory_dir_exists=false
  memory_file_count=0
  memory_total_size=0
  memory_oldest="none"
  memory_newest="none"
fi

# Check AGENTS.md for memory rules
agents_md="$WORKSPACE/AGENTS.md"
if [ -f "$agents_md" ]; then
  agents_md_exists=true
  if grep -qi "memory\|記憶" "$agents_md" 2>/dev/null; then
    has_memory_rules=true
  else
    has_memory_rules=false
  fi
else
  agents_md_exists=false
  has_memory_rules=false
fi

# Check HEARTBEAT.md for memory maintenance
heartbeat_md="$WORKSPACE/HEARTBEAT.md"
if [ -f "$heartbeat_md" ]; then
  heartbeat_exists=true
  if grep -qi "memory\|maintenance\|メンテ\|統合" "$heartbeat_md" 2>/dev/null; then
    has_memory_maintenance=true
  else
    has_memory_maintenance=false
  fi
else
  heartbeat_exists=false
  has_memory_maintenance=false
fi

# Check OpenClaw config for memory search
config_file="$HOME/.openclaw/openclaw.json"
if [ -f "$config_file" ]; then
  if has_cmd python3; then
    memory_search_enabled=$(python3 -c "
import json, sys
try:
    c = json.load(open('$config_file'))
    slots = c.get('plugins',{}).get('slots',{})
    mem = slots.get('memory','memory-core')
    print('true' if mem and mem != 'none' else 'false')
except: print('unknown')
" 2>/dev/null || echo "unknown")
  else
    memory_search_enabled="unknown"
  fi
else
  memory_search_enabled="unknown"
fi

# Output JSON
cat <<EOF
{
  "workspace": "$WORKSPACE",
  "memory_md": {
    "exists": $memory_md_exists,
    "size_bytes": $memory_md_size,
    "lines": $memory_md_lines
  },
  "memory_dir": {
    "exists": $memory_dir_exists,
    "file_count": $memory_file_count,
    "total_size_bytes": $memory_total_size,
    "oldest_date": "$memory_oldest",
    "newest_date": "$memory_newest"
  },
  "agents_md": {
    "exists": $agents_md_exists,
    "has_memory_rules": $has_memory_rules
  },
  "heartbeat": {
    "exists": $heartbeat_exists,
    "has_memory_maintenance": $has_memory_maintenance
  },
  "memory_search": {
    "enabled": $memory_search_enabled
  }
}
EOF
```

### scripts/maintenance.sh

```shell
#!/usr/bin/env bash
# Memory Mastery - Maintenance Script
# Reviews recent daily logs and suggests items to integrate into MEMORY.md (L2).
# Usage: bash maintenance.sh [workspace_path] [days_back]

set -euo pipefail

WORKSPACE="${1:-${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}}"
DAYS_BACK="${2:-7}"
MEMORY_DIR="$WORKSPACE/memory"
MEMORY_MD="$WORKSPACE/MEMORY.md"

if [ ! -d "$MEMORY_DIR" ]; then
  echo "❌ No memory/ directory found at $MEMORY_DIR"
  exit 1
fi

echo "🧠 Memory Maintenance Report"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Workspace: $WORKSPACE"
echo "Reviewing: last $DAYS_BACK days"
echo ""

# Collect recent daily files
recent_files=()
for i in $(seq 0 "$DAYS_BACK"); do
  if [[ "$(uname)" == "Darwin" ]]; then
    day=$(date -v-${i}d +%Y-%m-%d)
  else
    day=$(date -d "-${i} days" +%Y-%m-%d)
  fi
  f="$MEMORY_DIR/${day}.md"
  if [ -f "$f" ]; then
    recent_files+=("$f")
  fi
done

if [ ${#recent_files[@]} -eq 0 ]; then
  echo "📭 No daily logs found in the last $DAYS_BACK days."
  exit 0
fi

echo "📋 Found ${#recent_files[@]} daily log(s):"
for f in "${recent_files[@]}"; do
  lines=$(wc -l < "$f" | tr -d ' ')
  name=$(basename "$f")
  echo "  - $name ($lines lines)"
done
echo ""

# Extract key patterns from daily logs
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔍 Potential L2 Integration Candidates"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Look for decision markers
echo "📌 Decisions & Conclusions:"
grep -hn -i "decided\|decision\|confirmed\|agreed\|finalized\|完了\|決定\|確定\|合意" "${recent_files[@]}" 2>/dev/null | while IFS= read -r line; do
  file=$(echo "$line" | cut -d: -f1 | xargs basename 2>/dev/null || echo "?")
  content=$(echo "$line" | cut -d: -f2-)
  echo "  [$file] $content"
done
echo ""

# Look for lessons learned
echo "💡 Lessons & Mistakes:"
grep -hn -i "lesson\|learned\|mistake\|error\|fix\|bug\|issue\|problem\|失敗\|教訓\|ミス\|バグ\|修正" "${recent_files[@]}" 2>/dev/null | while IFS= read -r line; do
  file=$(echo "$line" | cut -d: -f1 | xargs basename 2>/dev/null || echo "?")
  content=$(echo "$line" | cut -d: -f2-)
  echo "  [$file] $content"
done
echo ""

# Look for new tools/resources
echo "🔧 Tools & Resources:"
grep -hn -i "installed\|setup\|configured\|created\|account\|password\|token\|API\|設定\|インストール\|導入" "${recent_files[@]}" 2>/dev/null | while IFS= read -r line; do
  file=$(echo "$line" | cut -d: -f1 | xargs basename 2>/dev/null || echo "?")
  content=$(echo "$line" | cut -d: -f2-)
  echo "  [$file] $content"
done
echo ""

# Look for people/relationships
echo "👥 People & Relationships:"
grep -hn -i "met\|introduced\|team\|partner\|collab\|relationship\|人\|関係\|チーム\|連携" "${recent_files[@]}" 2>/dev/null | while IFS= read -r line; do
  file=$(echo "$line" | cut -d: -f1 | xargs basename 2>/dev/null || echo "?")
  content=$(echo "$line" | cut -d: -f2-)
  echo "  [$file] $content"
done
echo ""

# Summary stats
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
total_lines=0
for f in "${recent_files[@]}"; do
  lines=$(wc -l < "$f" | tr -d ' ')
  total_lines=$((total_lines + lines))
done

memory_md_lines=0
if [ -f "$MEMORY_MD" ]; then
  memory_md_lines=$(wc -l < "$MEMORY_MD" | tr -d ' ')
fi

echo "📊 Stats:"
echo "  Daily logs (L1): ${#recent_files[@]} files, $total_lines total lines"
echo "  Long-term (L2): $memory_md_lines lines in MEMORY.md"
echo ""
echo "💬 Review the candidates above and update MEMORY.md with what's worth keeping."
echo "   Remove outdated entries from MEMORY.md to keep it focused."
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Memory Mastery - Setup Script
# Sets up the three-layer memory system in an OpenClaw workspace.
# Usage: bash setup.sh [workspace_path]
# Non-destructive: backs up existing files before modifying.

set -euo pipefail

WORKSPACE="${1:-${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="$SCRIPT_DIR/../templates"
BACKUP_SUFFIX=".bak.$(date +%Y%m%d%H%M%S)"

log() { echo "✅ $*"; }
warn() { echo "⚠️  $*"; }
skip() { echo "⏭️  $*"; }

echo "🧠 Memory Mastery Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "Workspace: $WORKSPACE"
echo ""

# --- Step 1: Create memory/ directory ---
if [ ! -d "$WORKSPACE/memory" ]; then
  mkdir -p "$WORKSPACE/memory"
  log "Created memory/ directory"
else
  skip "memory/ directory already exists"
fi

# --- Step 2: MEMORY.md ---
if [ ! -f "$WORKSPACE/MEMORY.md" ]; then
  if [ -f "$TEMPLATE_DIR/MEMORY.md.template" ]; then
    cp "$TEMPLATE_DIR/MEMORY.md.template" "$WORKSPACE/MEMORY.md"
    log "Created MEMORY.md from template"
  else
    cat > "$WORKSPACE/MEMORY.md" << 'MEMTEMPLATE'
# MEMORY.md - Long-Term Memory

## About Me
- **Created**: $(date +%Y-%m-%d)
- **Role**: (describe your role)

## About My Human
- **Name**: (your human's name)
- **Preferences**: (what they like)

## Key Decisions
(Record important decisions here)

## Lessons Learned
(What you've learned from mistakes)

## Important Context
(Durable facts, preferences, configurations)
MEMTEMPLATE
    log "Created MEMORY.md with default template"
  fi
else
  skip "MEMORY.md already exists ($(wc -l < "$WORKSPACE/MEMORY.md" | tr -d ' ') lines)"
fi

# --- Step 3: Create today's daily log ---
TODAY=$(date +%Y-%m-%d)
TODAY_LOG="$WORKSPACE/memory/$TODAY.md"
if [ ! -f "$TODAY_LOG" ]; then
  echo "# $TODAY" > "$TODAY_LOG"
  echo "" >> "$TODAY_LOG"
  echo "### Memory Mastery Setup" >> "$TODAY_LOG"
  echo "- Installed memory-mastery skill" >> "$TODAY_LOG"
  echo "- Three-layer memory system activated (L1: daily, L2: long-term, L3: vector search)" >> "$TODAY_LOG"
  log "Created today's daily log: memory/$TODAY.md"
else
  skip "Today's daily log already exists"
fi

# --- Step 4: Add memory rules to AGENTS.md ---
AGENTS_MD="$WORKSPACE/AGENTS.md"
if [ -f "$AGENTS_MD" ]; then
  if grep -q "Memory Mastery" "$AGENTS_MD" 2>/dev/null; then
    skip "AGENTS.md already has Memory Mastery rules"
  else
    cp "$AGENTS_MD" "${AGENTS_MD}${BACKUP_SUFFIX}"
    warn "Backed up AGENTS.md → AGENTS.md${BACKUP_SUFFIX}"
    
    if [ -f "$TEMPLATE_DIR/memory-rules.md" ]; then
      echo "" >> "$AGENTS_MD"
      cat "$TEMPLATE_DIR/memory-rules.md" >> "$AGENTS_MD"
    else
      cat >> "$AGENTS_MD" << 'RULESBLOCK'

## 🧠 Memory System (Memory Mastery)

### Three-Layer Architecture
| Layer | Location | Purpose |
|-------|----------|---------|
| L1 | `memory/YYYY-MM-DD.md` | Daily log (append-only) |
| L2 | `MEMORY.md` | Long-term curated memory |
| L3 | `memory_search` | Vector search (memory-core) |

### Writing Rules
1. **On task completion** → Write to L1
2. **Important decisions** → Write to L1 AND L2
3. **When searching** → Use `memory_search` tool
4. **Weekly** → Review L1 files, distill into L2
5. **"Remember this"** → Write to file immediately (no mental notes!)
6. **MEMORY.md** → Only load in main/private sessions (security)
7. **Mistakes** → Record them so you don't repeat them
RULESBLOCK
    fi
    log "Added memory rules to AGENTS.md"
  fi
else
  warn "AGENTS.md not found — creating with memory rules"
  if [ -f "$TEMPLATE_DIR/memory-rules.md" ]; then
    cp "$TEMPLATE_DIR/memory-rules.md" "$AGENTS_MD"
  fi
  log "Created AGENTS.md with memory rules"
fi

# --- Step 5: Add maintenance task to HEARTBEAT.md ---
HEARTBEAT_MD="$WORKSPACE/HEARTBEAT.md"
if [ -f "$HEARTBEAT_MD" ]; then
  if grep -q "Memory Mastery\|memory maintenance\|L1.*L2" "$HEARTBEAT_MD" 2>/dev/null; then
    skip "HEARTBEAT.md already has memory maintenance task"
  else
    cp "$HEARTBEAT_MD" "${HEARTBEAT_MD}${BACKUP_SUFFIX}"
    warn "Backed up HEARTBEAT.md → HEARTBEAT.md${BACKUP_SUFFIX}"
    
    if [ -f "$TEMPLATE_DIR/heartbeat-memory.md" ]; then
      echo "" >> "$HEARTBEAT_MD"
      cat "$TEMPLATE_DIR/heartbeat-memory.md" >> "$HEARTBEAT_MD"
    else
      cat >> "$HEARTBEAT_MD" << 'HBBLOCK'

## 🧠 Memory Maintenance (Memory Mastery)
# Every few days, review recent daily logs and update MEMORY.md:
# 1. Read memory/YYYY-MM-DD.md files from the past week
# 2. Identify significant decisions, lessons, or insights
# 3. Update MEMORY.md with distilled learnings
# 4. Remove outdated info from MEMORY.md
HBBLOCK
    fi
    log "Added memory maintenance to HEARTBEAT.md"
  fi
else
  if [ -f "$TEMPLATE_DIR/heartbeat-memory.md" ]; then
    cp "$TEMPLATE_DIR/heartbeat-memory.md" "$HEARTBEAT_MD"
  else
    cat > "$HEARTBEAT_MD" << 'HBNEW'
# HEARTBEAT.md

## 🧠 Memory Maintenance (Memory Mastery)
# Every few days, review recent daily logs and update MEMORY.md:
# 1. Read memory/YYYY-MM-DD.md files from the past week
# 2. Identify significant decisions, lessons, or insights
# 3. Update MEMORY.md with distilled learnings
# 4. Remove outdated info from MEMORY.md
HBNEW
  fi
  log "Created HEARTBEAT.md with memory maintenance task"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 Memory Mastery setup complete!"
echo ""
echo "Next steps:"
echo "  1. Edit MEMORY.md with your agent's identity and context"
echo "  2. Start writing daily logs to memory/YYYY-MM-DD.md"
echo "  3. (Optional) Configure memory-core plugin for L3 vector search"
echo "  4. Review AGENTS.md to customize memory rules"
```

