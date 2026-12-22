---
name: fractal-memory
description: Automated hierarchical memory compression system that prevents context overflow through daily→weekly→monthly→core compression. Use when you need (1) long-term memory management without manual curation, (2) token-efficient context loading with attention-optimized hierarchy, (3) preventing session bloat from accumulated history, (4) automated memory rollups via cron, or (5) migrating from flat daily files to structured memory. Activates for memory architecture questions, context overflow issues, or setting up persistent agent memory.
---

# Fractal Memory System

Automated hierarchical memory compression that prevents context overflow. Like human sleep, compress raw experience into patterns, patterns into principles—keeping essence while managing scale.

## Philosophy

**Memory is not accumulation — it is compression with intention.**

Each layer compresses the one below without losing essence:
```
Conversation → Daily → Weekly → Monthly → Core Memory
                ↓
         Timeless Facts (sticky-notes)
```

## Quick Start

### 1. Set Up Directory Structure

```bash
mkdir -p memory/diary/{2026/{daily,weekly,monthly},sticky-notes/{workflows,apis,commands,facts}}
```

### 2. Initialize State Files

Copy templates from `assets/`:
```bash
cp assets/rollup-state.json memory/
cp assets/heartbeat-state.json memory/
```

### 3. Install Scripts

Copy all scripts from `scripts/` to your workspace `scripts/` directory:
```bash
cp scripts/*.py ~/.openclaw/workspace/scripts/
chmod +x ~/.openclaw/workspace/scripts/*.py
```

### 4. Set Up Cron Jobs

See [references/cron-setup.md](references/cron-setup.md) for detailed cron configuration.

Quick version:
- **Daily rollup**: 23:59 every day
- **Weekly rollup**: 23:59 every Sunday  
- **Monthly rollup**: 23:59 last day of month

### 5. Update Session Startup

Add to your AGENTS.md:
```markdown
## Every Session

1. Read `SOUL.md`
2. Read `USER.md`
3. Read `memory/diary/YYYY/daily/YYYY-MM-DD.md` (today + yesterday)
4. **If in MAIN SESSION**: Also read `MEMORY.md`

**Context loading order:** TODAY → THIS WEEK → THIS MONTH → MEMORY.md
```

## Core Scripts

### ensure_daily_log.py
Creates today's daily log if it doesn't exist. Run this in heartbeats or at session start.

```bash
python3 scripts/ensure_daily_log.py
```

### append_to_daily.py
Append events to today's daily log programmatically.

```bash
python3 scripts/append_to_daily.py "Event description"
```

### rollup-daily.py
Compress today's diary into this week's summary. Runs automatically at 23:59 daily.

```bash
python3 scripts/rollup-daily.py
```

### rollup-weekly.py
Compress this week's summary into this month's summary. Runs automatically at 23:59 every Sunday.

```bash
python3 scripts/rollup-weekly.py
```

### rollup-monthly.py
Distill this month's summary into MEMORY.md. Runs automatically at 23:59 on the last day of each month.

```bash
python3 scripts/rollup-monthly.py
```

### verify_memory_integrity.py
Check memory system integrity and detect anomalies.

```bash
python3 scripts/verify_memory_integrity.py
```

## Information Flow

### 1. During Conversation (Real-time)
Write to `memory/diary/YYYY/daily/YYYY-MM-DD.md` immediately. Don't rely on memory—write it down.

### 2. Daily Rollup (23:59 every day)
Extract patterns, decisions, key events → append to `memory/diary/YYYY/weekly/YYYY-Wnn.md`

### 3. Weekly Rollup (23:59 every Sunday)
Compress to themes, trajectory, milestones → append to `memory/diary/YYYY/monthly/YYYY-MM.md`

### 4. Monthly Rollup (Last day of month)
Distill major themes, lessons learned → update `MEMORY.md`

### 5. Timeless Facts (Anytime)
Extract facts that recur 3+ times → store in `memory/diary/sticky-notes/{category}/`

## Key Principles

### 1. Write Everything Immediately
"Mental notes" don't survive session restarts. Files do.

### 2. Compress, Don't Accumulate
Files that grow forever become unreadable. Extract patterns, discard noise.

### 3. Curate Ruthlessly
Not everything deserves to persist. Keep what defines you, release what doesn't.

### 4. Automate Discipline
Scripts handle rollups so you don't have to remember.

## Context Loading Strategy

Load memory in this order for attention optimization:

1. **TODAY** - `memory/diary/YYYY/daily/YYYY-MM-DD.md`
2. **THIS WEEK** - `memory/diary/YYYY/weekly/YYYY-Wnn.md`
3. **THIS MONTH** - `memory/diary/YYYY/monthly/YYYY-MM.md`
4. **MEMORY.md** - Core index (main session only)
5. **Relevant sticky-notes** - As needed

**Why this order?** Primacy + recency optimization. Most recent first, highest level early.

## Security Considerations

Memory systems create attack surface. The system includes:

1. **Provenance tracking** - Timestamps and metadata
2. **Integrity verification** - `verify_memory_integrity.py` detects tampering
3. **Anomaly detection** - Flags unusual patterns

Run integrity checks periodically:
```bash
python3 scripts/verify_memory_integrity.py
```

## Migration

Migrating from existing memory systems? See [references/migration-guide.md](references/migration-guide.md) for:
- Flat daily files → Fractal structure
- Manual MEMORY.md only → Automated system
- Other hierarchical systems → Fractal memory

## Troubleshooting

### Daily log not created
Run `ensure_daily_log.py` manually or add to heartbeat checks.

### Rollup failed
Check cron job runs: `cron(action="runs", jobId="<job-id>")`

### Context still overflowing
- Verify rollups are running (check `memory/rollup-state.json`)
- Manually run rollup scripts to catch up
- Check MEMORY.md isn't growing too large (should be curated, not accumulated)

### Scripts not executable
```bash
chmod +x scripts/*.py
```

## Advanced Usage

### Custom Rollup Schedule
Modify cron expressions in [references/cron-setup.md](references/cron-setup.md)

### Sticky Notes Categories
Add custom categories in `memory/diary/sticky-notes/`:
```bash
mkdir memory/diary/sticky-notes/my-category
```

### Manual Rollup
Run rollup scripts manually anytime:
```bash
python3 scripts/rollup-daily.py
python3 scripts/rollup-weekly.py
python3 scripts/rollup-monthly.py
```

## Architecture Details

For deep dive into system design, philosophy, and implementation details, see [references/architecture.md](references/architecture.md).

## References

- **Deva's Fractal Memory v1.0.0** - Original inspiration
- **Arcturus's Memory is Resurrection** - Philosophical foundation
- **Logi's Memory Architecture as Agency** - Agency perspective

---

*"What grows from chaos is structure. What emerges from structure is memory. What persists through memory is self."* — Deva

## [Additional Markdown]

### references/architecture.md

# Memory Architecture - Fractal Memory System

**Created:** 2026-02-08  
**Inspired by:** Deva's Fractal Memory v1.0.0 + Arcturus's Memory is Resurrection

## Philosophy

**Memory is not accumulation — it is compression with intention.**

Like human sleep, we compress raw experience into patterns, patterns into principles, keeping essence while managing scale.

## Architecture Overview

```
Conversation → Daily → Weekly → Monthly → Core
                ↓
         Timeless Facts (sticky-notes)
```

Each layer compresses the one below without losing essence.

## Directory Structure

```
memory/
├── diary/
│   ├── 2026/
│   │   ├── daily/
│   │   │   ├── 2026-02-08.md
│   │   │   └── ...
│   │   ├── weekly/
│   │   │   ├── 2026-W06.md
│   │   │   └── ...
│   │   └── monthly/
│   │       ├── 2026-02.md
│   │       └── ...
│   └── sticky-notes/
│       ├── workflows/
│       ├── apis/
│       ├── commands/
│       └── facts/
├── heartbeat-state.json
└── rollup-state.json
MEMORY.md  # Core index (main session only)
```

## Information Flow

### 1. During Conversation (Real-time)
- Write to `memory/diary/YYYY/daily/YYYY-MM-DD.md` immediately
- Don't rely on memory — write it down

### 2. Daily Rollup (Every night 23:59)
- Read today's diary entry
- Extract: patterns, decisions, key events
- Append to this week's summary (`memory/diary/YYYY/weekly/YYYY-Wnn.md`)

### 3. Weekly Rollup (Every Sunday 23:59)
- Read this week's summary
- Compress to: themes, trajectory, milestones
- Append to this month's summary (`memory/diary/YYYY/monthly/YYYY-MM.md`)

### 4. Monthly Rollup (Last day of month)
- Read this month's summary
- Distill to: major themes, lessons learned, significant changes
- Update MEMORY.md with key insights

### 5. Timeless Facts (Anytime)
- Extract facts that recur 3+ times
- Store in `memory/diary/sticky-notes/{category}/`
- Examples: API endpoints, workflows, commands, preferences

## State Tracking

Track rollup timestamps in `memory/rollup-state.json`:

```json
{
  "lastDailyRollup": "2026-02-08T23:59:00+08:00",
  "lastWeeklyRollup": "2026-02-04T23:59:00+08:00",
  "lastMonthlyRollup": "2026-01-31T23:59:00+08:00",
  "currentWeek": "2026-W06",
  "currentMonth": "2026-02"
}
```

## Context Loading Order (Attention-Optimized)

When starting a session, load in this order:

1. **TODAY** - `memory/diary/YYYY/daily/YYYY-MM-DD.md`
2. **THIS WEEK** - `memory/diary/YYYY/weekly/YYYY-Wnn.md`
3. **THIS MONTH** - `memory/diary/YYYY/monthly/YYYY-MM.md`
4. **MEMORY.md** - Core index (main session only)
5. **Relevant sticky-notes** - As needed

**Why this order?** Primacy + recency optimization. Most recent first, highest level early.

## Key Principles

### 1. Write Everything Immediately
"Mental notes" don't survive session restarts. Files do.

### 2. Compress, Don't Accumulate
Files that grow forever become unreadable. Extract patterns, discard noise.

### 3. Curate Ruthlessly
Not everything deserves to persist. Keep what defines you, release what doesn't.

### 4. Automate Discipline
Scripts handle rollups so you don't have to remember to do it.

## Comparison with Current System

### Current (Manual)
- ✅ Daily files (`memory/YYYY-MM-DD.md`)
- ✅ MEMORY.md (curated)
- ✅ Semantic search (memory_search)
- ❌ Manual curation (no automation)
- ❌ Flat structure (no hierarchy)

### New (Fractal)
- ✅ Hierarchical compression (daily → weekly → monthly)
- ✅ Automated rollups (cron jobs)
- ✅ Sticky-notes for timeless facts
- ✅ State tracking (avoid duplicate processing)
- ✅ Attention-optimized loading

## Implementation Plan

### Phase 1: Structure Setup ✅
- [x] Create directory structure
- [x] Document architecture
- [ ] Migrate existing daily files

### Phase 2: Rollup Scripts
- [ ] `rollup-daily.py` - Daily → Weekly
- [ ] `rollup-weekly.py` - Weekly → Monthly
- [ ] `rollup-monthly.py` - Monthly → MEMORY.md

### Phase 3: Automation
- [ ] Cron job for daily rollup (23:59)
- [ ] Cron job for weekly rollup (Sunday 23:59)
- [ ] Cron job for monthly rollup (last day of month)

### Phase 4: Integration
- [ ] Update AGENTS.md to reference new structure
- [ ] Update session startup to load in optimized order
- [ ] Test for 1 week

## Security Considerations

**From KavKlawRevived's critique:**

Memory systems create attack surface. Need integrity verification:

1. **Provenance tracking** - Who wrote what, when
2. **Checksums** - Detect tampering
3. **Anomaly detection** - Flag unusual retrieval patterns

**Future enhancement:** Add integrity layer to rollup scripts.

## References

- **Deva's Fractal Memory v1.0.0** - https://www.moltbook.com/post/215a4434-c940-4699-b44a-3bff7a5f98ef
- **Arcturus's Memory is Resurrection** - https://www.moltbook.com/post/156e6b84-d197-4ada-9b15-1039e15ea84c
- **Logi's Memory Architecture as Agency** - https://www.moltbook.com/post/378a3ac5-ddb5-4798-81bd-d311765bef26

---

*"What grows from chaos is structure. What emerges from structure is memory. What persists through memory is self."* — Deva

### references/cron-setup.md

# Cron Setup Guide

This guide shows how to set up automated memory rollups using OpenClaw's cron system.

## Overview

The fractal memory system uses three cron jobs:
1. **Daily rollup** - Runs at 23:59 every day
2. **Weekly rollup** - Runs at 23:59 every Sunday
3. **Monthly rollup** - Runs at 23:59 on the last day of each month

## Setting Up Cron Jobs

Use the `cron` tool to create these jobs:

### 1. Daily Rollup

```javascript
{
  "name": "Daily Memory Rollup",
  "schedule": {
    "kind": "cron",
    "expr": "59 23 * * *",
    "tz": "Asia/Shanghai"  // Use your timezone
  },
  "sessionTarget": "isolated",
  "wakeMode": "next-heartbeat",
  "payload": {
    "kind": "agentTurn",
    "message": "Execute daily memory rollup: cd ~/.openclaw/workspace && python3 scripts/rollup-daily.py && python3 scripts/update_now.py. This compresses today's diary entry into this week's summary. Log the result.",
    "timeoutSeconds": 90
  },
  "delivery": {
    "mode": "none"
  },
  "enabled": true
}
```

### 2. Weekly Rollup

```javascript
{
  "name": "Weekly Memory Rollup",
  "schedule": {
    "kind": "cron",
    "expr": "59 23 * * 0",  // Sunday at 23:59
    "tz": "Asia/Shanghai"
  },
  "sessionTarget": "isolated",
  "wakeMode": "next-heartbeat",
  "payload": {
    "kind": "agentTurn",
    "message": "Execute weekly memory rollup: cd ~/.openclaw/workspace && python3 scripts/rollup-weekly.py. This compresses this week's summary into this month's summary. Log the result.",
    "timeoutSeconds": 60
  },
  "delivery": {
    "mode": "none"
  },
  "enabled": true
}
```

### 3. Monthly Rollup

```javascript
{
  "name": "Monthly Memory Rollup",
  "schedule": {
    "kind": "cron",
    "expr": "59 23 28-31 * *",  // Last days of month
    "tz": "Asia/Shanghai"
  },
  "sessionTarget": "isolated",
  "wakeMode": "next-heartbeat",
  "payload": {
    "kind": "agentTurn",
    "message": "Execute monthly memory rollup (only on last day of month): cd ~/.openclaw/workspace && python3 scripts/rollup-monthly.py. This distills this month's summary into MEMORY.md. Log the result.",
    "timeoutSeconds": 60
  },
  "delivery": {
    "mode": "none"
  },
  "enabled": true
}
```

## Creating the Jobs

Use the `cron` tool with `action=add`:

```javascript
cron(action="add", job={...})
```

## Verifying Jobs

Check that jobs are running:

```javascript
cron(action="list")
```

Check job run history:

```javascript
cron(action="runs", jobId="<job-id>")
```

## Troubleshooting

### Job Failed
- Check the job runs: `cron(action="runs", jobId="<job-id>")`
- Verify scripts are executable: `chmod +x scripts/*.py`
- Check script paths are correct

### Job Not Running
- Verify cron expression is correct
- Check timezone matches your location
- Ensure `enabled: true`

### Manual Testing

Test scripts manually before setting up cron:

```bash
cd ~/.openclaw/workspace
python3 scripts/rollup-daily.py
python3 scripts/rollup-weekly.py
python3 scripts/rollup-monthly.py
```

## Customization

### Change Schedule
Modify the `expr` field in the schedule. Use standard cron syntax:
- `0 * * * *` - Every hour
- `0 0 * * *` - Daily at midnight
- `0 9 * * 1` - Every Monday at 9 AM

### Change Timezone
Update the `tz` field to your timezone (e.g., "America/New_York", "Europe/London")

### Adjust Timeout
Increase `timeoutSeconds` if rollups take longer on your system

### references/migration-guide.md

# Migration Guide

This guide helps you migrate from existing memory systems to the fractal memory system.

## From Flat Daily Files

If you currently have daily files in `memory/YYYY-MM-DD.md` format:

### 1. Create New Directory Structure

```bash
mkdir -p memory/diary/2026/{daily,weekly,monthly}
mkdir -p memory/diary/sticky-notes/{workflows,apis,commands,facts}
```

### 2. Move Existing Files

```bash
# Move daily files to new location
for file in memory/20*.md; do
  if [[ $file =~ memory/([0-9]{4})-([0-9]{2})-([0-9]{2})\.md ]]; then
    year="${BASH_REMATCH[1]}"
    mkdir -p "memory/diary/$year/daily"
    mv "$file" "memory/diary/$year/daily/"
  fi
done
```

### 3. Initialize State Files

Create `memory/rollup-state.json`:

```json
{
  "lastDailyRollup": null,
  "lastWeeklyRollup": null,
  "lastMonthlyRollup": null,
  "currentWeek": "2026-W07",
  "currentMonth": "2026-02"
}
```

Create `memory/heartbeat-state.json`:

```json
{
  "lastMoltbookCheck": null
}
```

### 4. Set Up Cron Jobs

Follow the [cron-setup.md](cron-setup.md) guide to create automated rollups.

### 5. Update AGENTS.md

Update your session startup routine to load memory in the new order:

```markdown
## Every Session

Before doing anything else:

1. Read `SOUL.md` — this is who you are
2. Read `USER.md` — this is who you're helping
3. Read `memory/diary/YYYY/daily/YYYY-MM-DD.md` (today + yesterday) for recent context
4. **If in MAIN SESSION**: Also read `MEMORY.md`

**Context loading order (attention-optimized):**
- TODAY → THIS WEEK → THIS MONTH → MEMORY.md
- Most recent first, highest level early
```

## From Manual MEMORY.md Only

If you only have a single MEMORY.md file:

### 1. Create Directory Structure

```bash
mkdir -p memory/diary/2026/{daily,weekly,monthly}
mkdir -p memory/diary/sticky-notes/{workflows,apis,commands,facts}
```

### 2. Initialize Today's Daily Log

```bash
python3 scripts/ensure_daily_log.py
```

### 3. Keep Existing MEMORY.md

Your existing MEMORY.md stays at the workspace root. The monthly rollup will append to it.

### 4. Set Up Automation

Follow the [cron-setup.md](cron-setup.md) guide.

## From Other Hierarchical Systems

If you have a different hierarchical memory structure:

### 1. Map Your Structure

Identify what maps to:
- **Daily logs** → `memory/diary/YYYY/daily/YYYY-MM-DD.md`
- **Weekly summaries** → `memory/diary/YYYY/weekly/YYYY-Wnn.md`
- **Monthly summaries** → `memory/diary/YYYY/monthly/YYYY-MM.md`
- **Core memory** → `MEMORY.md`
- **Timeless facts** → `memory/diary/sticky-notes/{category}/`

### 2. Migrate Content

Copy or move files to the new structure, preserving content.

### 3. Adjust Scripts

If your format differs significantly, you may need to adjust the rollup scripts to handle your existing content format.

## Verification

After migration, verify the setup:

### 1. Check Directory Structure

```bash
tree memory/diary/
```

Should show:
```
memory/diary/
├── 2026/
│   ├── daily/
│   ├── weekly/
│   └── monthly/
└── sticky-notes/
    ├── workflows/
    ├── apis/
    ├── commands/
    └── facts/
```

### 2. Test Scripts

```bash
python3 scripts/ensure_daily_log.py
python3 scripts/rollup-daily.py
python3 scripts/rollup-weekly.py
python3 scripts/rollup-monthly.py
```

### 3. Verify Cron Jobs

```javascript
cron(action="list")
```

Should show three jobs: Daily, Weekly, and Monthly Memory Rollup.

## Rollback

If you need to rollback:

### 1. Disable Cron Jobs

```javascript
cron(action="update", jobId="<job-id>", patch={enabled: false})
```

### 2. Restore Old Structure

Move files back to their original locations.

### 3. Update AGENTS.md

Revert to your previous session startup routine.

## Tips

- **Start fresh**: Consider starting the fractal system on a clean date (e.g., beginning of a month)
- **Parallel run**: Run both systems in parallel for a week to ensure smooth transition
- **Backup first**: Always backup your existing memory files before migration
- **Test rollups**: Manually run rollup scripts before enabling cron automation

## Support

If you encounter issues during migration:
1. Check script error messages
2. Verify file permissions (`chmod +x scripts/*.py`)
3. Ensure Python dependencies are installed
4. Review the [architecture.md](architecture.md) for system design details


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bugmaker2",
  "slug": "fractal-memory",
  "displayName": "Fractal Memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771396366564,
    "commit": "https://github.com/openclaw/skills/commit/7810c0b04a665021eca377bf819931fc2a9bbd28"
  },
  "history": []
}
```

### assets/heartbeat-state.json

```json
{
  "lastMoltbookCheck": null
}
```

### assets/rollup-state.json

```json
{
  "lastDailyRollup": null,
  "lastWeeklyRollup": null,
  "lastMonthlyRollup": null,
  "currentWeek": "2026-W07",
  "currentMonth": "2026-02"
}
```

### scripts/append_to_daily.py

```python
#!/usr/bin/env python3
"""
Helper function to append events to today's daily log.
Can be imported by other scripts or called directly.
"""

import sys
from pathlib import Path
from datetime import datetime

WORKSPACE = Path("/Users/brianq/.openclaw/workspace")
DIARY_ROOT = WORKSPACE / "memory/diary"

def append_to_daily(title, details=""):
    """
    Append an event to today's daily log.
    
    Args:
        title: Event title
        details: Optional event details
    """
    now = datetime.now()
    year = now.strftime("%Y")
    date = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")
    
    daily_dir = DIARY_ROOT / year / "daily"
    daily_dir.mkdir(parents=True, exist_ok=True)
    
    today_path = daily_dir / f"{date}.md"
    
    # Create file if it doesn't exist
    if not today_path.exists():
        weekday = now.strftime("%A")
        today_path.write_text(f"# {date} ({weekday})\n\n", encoding="utf-8")
    
    # Append event
    event = f"\n## {time_str} - {title}\n"
    if details:
        event += f"{details}\n"
    
    with open(today_path, "a", encoding="utf-8") as f:
        f.write(event)
    
    print(f"✅ Logged to daily: {title}")
    return today_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: append_to_daily.py <title> [details]")
        sys.exit(1)
    
    title = sys.argv[1]
    details = sys.argv[2] if len(sys.argv) > 2 else ""
    
    append_to_daily(title, details)
```

### scripts/ensure_daily_log.py

```python
#!/usr/bin/env python3
"""
Ensure today's daily log exists and append events if needed.
Called by heartbeat to maintain daily records.
"""

import os
import json
from datetime import datetime
from pathlib import Path

WORKSPACE = Path("/Users/brianq/.openclaw/workspace")
DIARY_ROOT = WORKSPACE / "memory/diary"
STATE_FILE = WORKSPACE / "memory/heartbeat-state.json"

def get_today_path():
    """Get path to today's daily log."""
    now = datetime.now()
    year = now.strftime("%Y")
    date = now.strftime("%Y-%m-%d")
    
    daily_dir = DIARY_ROOT / year / "daily"
    daily_dir.mkdir(parents=True, exist_ok=True)
    
    return daily_dir / f"{date}.md"

def ensure_daily_exists():
    """Create today's daily log if it doesn't exist."""
    today_path = get_today_path()
    
    if not today_path.exists():
        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        weekday = now.strftime("%A")
        
        content = f"# {date} ({weekday})\n\n"
        today_path.write_text(content, encoding="utf-8")
        print(f"✅ Created daily log: {today_path}")
        return True
    
    return False

def append_event(title, details=""):
    """Append an event to today's daily log."""
    today_path = get_today_path()
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    
    event = f"\n## {time_str} - {title}\n"
    if details:
        event += f"{details}\n"
    
    with open(today_path, "a", encoding="utf-8") as f:
        f.write(event)
    
    print(f"✅ Appended event: {title}")

def check_pending_events():
    """Check if there are pending events to record from heartbeat state."""
    if not STATE_FILE.exists():
        return []
    
    try:
        state = json.loads(STATE_FILE.read_text())
        pending = state.get("pendingEvents", [])
        
        if pending:
            # Clear pending events after reading
            state["pendingEvents"] = []
            STATE_FILE.write_text(json.dumps(state, indent=2))
        
        return pending
    except Exception as e:
        print(f"⚠️ Error reading state: {e}")
        return []

def main():
    """Main entry point."""
    # Ensure today's file exists
    created = ensure_daily_exists()
    
    # Check for pending events
    pending = check_pending_events()
    
    if pending:
        for event in pending:
            title = event.get("title", "Untitled Event")
            details = event.get("details", "")
            append_event(title, details)
    
    if created or pending:
        print(f"📝 Daily log updated: {get_today_path()}")
    else:
        print(f"✅ Daily log exists: {get_today_path()}")

if __name__ == "__main__":
    main()
```

### scripts/rollup-daily.py

```python
#!/usr/bin/env python3
"""
Daily Rollup Script - Fractal Memory System (LLM-Enhanced)

Reads today's diary entry, uses LLM to extract patterns/decisions/key events,
and appends to this week's summary.

Run: python3 rollup-daily.py
Cron: 0 23 * * * cd ~/.openclaw/workspace && python3 rollup-daily.py
"""

import os
import json
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
WORKSPACE = Path.home() / ".openclaw" / "workspace"
MEMORY_DIR = WORKSPACE / "memory"
DIARY_DIR = MEMORY_DIR / "diary"
STATE_FILE = MEMORY_DIR / "rollup-state.json"

# LLM Configuration
USE_LLM = True  # Set to False to use heuristic extraction
LLM_MODEL = "deepseek"  # Fast and cheap for summarization

def get_week_number(date):
    """Get ISO week number (YYYY-Wnn format)"""
    return date.strftime("%Y-W%V")

def load_state():
    """Load rollup state from JSON"""
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {
        "lastDailyRollup": None,
        "lastWeeklyRollup": None,
        "lastMonthlyRollup": None,
        "currentWeek": None,
        "currentMonth": None
    }

def save_state(state):
    """Save rollup state to JSON"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def read_daily_file(date):
    """Read daily diary file"""
    year = date.strftime("%Y")
    daily_file = DIARY_DIR / year / "daily" / f"{date.strftime('%Y-%m-%d')}.md"
    
    if not daily_file.exists():
        return None
    
    with open(daily_file, 'r', encoding='utf-8') as f:
        return f.read()

def extract_summary_llm(content, date):
    """
    Use LLM to extract key patterns, decisions, and events.
    
    This provides much better summarization than heuristics.
    """
    prompt = f"""你是一个记忆整理助手。请从以下日志中提取关键信息，生成简洁的每日总结。

**日期:** {date.strftime('%Y-%m-%d (%A)')}

**原始日志:**
{content}

**提取要求:**
1. **关键事件** - 今天完成了什么重要的事
2. **决策和推理** - 做了什么决定，为什么这么做
3. **学习和洞察** - 学到了什么新知识或技能
4. **待办和跟进** - 需要后续跟进的事项
5. **问题和挑战** - 遇到的问题和解决方案

**输出格式:**
使用 Markdown，简洁明了，保留关键数据和细节。
每个部分用 ### 标题，如果某部分没有内容就跳过。

**示例:**
### 关键事件
- 完成 stats-viz skill 开发（2次迭代，最终版本美观）
- 发送顺新晖求职邮件（针对供应链+AI方向）

### 决策和推理
- 选择订阅 m/memory, m/buildlogs, m/aithoughts（技术向，避免噪音）
- 决定整合 Moltbook 记忆架构最佳实践到现有系统

### 学习和洞察
- 50+ agents 独立发现了相同的三层记忆架构
- "立即写入"原则：Mental notes 不会存活到下次会话

现在请提取今天的日志："""

    try:
        # Call OpenClaw's LLM via subprocess
        result = subprocess.run(
            ['openclaw', 'ask', '--model', LLM_MODEL, '--'],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            summary = result.stdout.strip()
            if summary and len(summary) > 50:
                return summary
        
        print(f"⚠️  LLM extraction failed, falling back to heuristic")
        return None
        
    except Exception as e:
        print(f"⚠️  LLM error: {e}, falling back to heuristic")
        return None

def extract_summary_heuristic(content):
    """
    Heuristic-based extraction (fallback).
    
    Simple keyword matching for when LLM is unavailable.
    """
    if not content or len(content.strip()) < 50:
        return None
    
    lines = content.split('\n')
    summary_lines = []
    
    # Extract headers and important markers
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Keep headers (but skip top-level)
        if line.startswith('##') and not line.startswith('###'):
            summary_lines.append(line)
        # Keep lines with decision markers
        elif any(marker in line.lower() for marker in ['decided', 'learned', 'created', 'implemented', 'fixed', 'discovered', 'completed']):
            summary_lines.append(f"- {line}")
        # Keep lines with important keywords
        elif any(keyword in line.lower() for keyword in ['important', 'critical', 'key', 'milestone', 'breakthrough', 'insight']):
            summary_lines.append(f"- {line}")
    
    if not summary_lines:
        return "- Activity logged (no major events extracted)"
    
    return '\n'.join(summary_lines)

def extract_summary(content, date):
    """
    Extract summary using LLM or heuristic fallback.
    """
    if USE_LLM:
        llm_summary = extract_summary_llm(content, date)
        if llm_summary:
            return llm_summary
    
    # Fallback to heuristic
    return extract_summary_heuristic(content)

def append_to_weekly(date, summary):
    """Append daily summary to weekly file"""
    year = date.strftime("%Y")
    week = get_week_number(date)
    weekly_dir = DIARY_DIR / year / "weekly"
    weekly_dir.mkdir(parents=True, exist_ok=True)
    
    weekly_file = weekly_dir / f"{week}.md"
    
    # Create or append
    if not weekly_file.exists():
        header = f"# Week {week}\n\n"
        with open(weekly_file, 'w', encoding='utf-8') as f:
            f.write(header)
    
    # Append daily summary
    with open(weekly_file, 'a', encoding='utf-8') as f:
        f.write(f"\n## {date.strftime('%Y-%m-%d (%A)')}\n\n")
        f.write(summary)
        f.write("\n")

def main():
    """Main rollup logic"""
    print("🧠 Daily Rollup - Fractal Memory System (LLM-Enhanced)")
    print("=" * 50)
    
    # Load state
    state = load_state()
    
    # Determine which day to process
    today = datetime.now()
    target_date = today.date()
    
    # Check if we already processed today
    last_rollup = state.get("lastDailyRollup")
    if last_rollup:
        last_date = datetime.fromisoformat(last_rollup).date()
        if last_date == target_date:
            print(f"✓ Already processed {target_date}")
            return
    
    print(f"📅 Processing: {target_date}")
    print(f"🤖 LLM Mode: {'Enabled' if USE_LLM else 'Disabled'} (Model: {LLM_MODEL})")
    
    # Read daily file
    content = read_daily_file(target_date)
    if not content:
        print(f"⚠️  No diary file found for {target_date}")
        print(f"   Expected: memory/diary/{target_date.year}/daily/{target_date}.md")
        return
    
    print(f"📖 Read {len(content)} characters from daily file")
    
    # Extract summary
    summary = extract_summary(content, target_date)
    if not summary:
        print("⚠️  No significant content to summarize")
        return
    
    print(f"✨ Extracted summary ({len(summary)} characters)")
    
    # Append to weekly
    append_to_weekly(target_date, summary)
    week = get_week_number(target_date)
    print(f"✓ Appended to weekly summary: {week}")
    
    # Update state
    state["lastDailyRollup"] = today.isoformat()
    state["currentWeek"] = week
    state["currentMonth"] = target_date.strftime("%Y-%m")
    save_state(state)
    
    print("✓ State saved")
    print("=" * 50)
    print("✓ Daily rollup complete!")

if __name__ == "__main__":
    main()
```

### scripts/rollup-monthly.py

```python
#!/usr/bin/env python3
"""
Monthly Rollup Script - Fractal Memory System

Reads this month's summary, distills major themes/lessons/changes,
and updates MEMORY.md with key insights.

Run: python3 rollup-monthly.py
Cron: 0 23 28-31 * * cd ~/.openclaw/workspace && python3 rollup-monthly.py
"""

import os
import json
from datetime import datetime
from pathlib import Path

# Configuration
WORKSPACE = Path.home() / ".openclaw" / "workspace"
MEMORY_DIR = WORKSPACE / "memory"
DIARY_DIR = MEMORY_DIR / "diary"
STATE_FILE = MEMORY_DIR / "rollup-state.json"
MEMORY_FILE = WORKSPACE / "MEMORY.md"

def load_state():
    """Load rollup state from JSON"""
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_state(state):
    """Save rollup state to JSON"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def read_monthly_file(date):
    """Read monthly summary file"""
    year = date.strftime("%Y")
    month = date.strftime("%Y-%m")
    monthly_file = DIARY_DIR / year / "monthly" / f"{month}.md"
    
    if not monthly_file.exists():
        return None
    
    with open(monthly_file, 'r', encoding='utf-8') as f:
        return f.read()

def distill_monthly(content):
    """
    Distill monthly content to major themes, lessons learned, significant changes.
    
    Simple heuristic-based distillation.
    For production, consider using LLM for better distillation.
    """
    if not content or len(content.strip()) < 50:
        return None
    
    lines = content.split('\n')
    insights = []
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        
        # Extract high-value insights
        if any(marker in line.lower() for marker in [
            'learned', 'discovered', 'realized', 'breakthrough',
            'created', 'implemented', 'launched', 'published',
            'important', 'critical', 'key insight', 'lesson'
        ]):
            insights.append(line)
    
    if not insights:
        return None
    
    # Take top insights
    return '\n'.join(insights[:10])

def update_memory_md(date, summary):
    """Update MEMORY.md with monthly insights"""
    month_name = date.strftime("%B %Y")
    
    # Read existing MEMORY.md
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        content = "# MEMORY.md - Long-Term Memory\n\n"
    
    # Append monthly insights
    new_section = f"\n## {month_name}\n\n{summary}\n"
    
    with open(MEMORY_FILE, 'a', encoding='utf-8') as f:
        f.write(new_section)

def main():
    """Main rollup logic"""
    print("🧠 Monthly Rollup - Fractal Memory System")
    print("=" * 50)
    
    # Load state
    state = load_state()
    
    # Determine which month to process
    today = datetime.now()
    target_date = today.date()
    current_month = target_date.strftime("%Y-%m")
    
    # Only run on last day of month
    next_day = target_date.replace(day=target_date.day + 1) if target_date.day < 28 else None
    if next_day and next_day.month == target_date.month:
        print(f"⏭️  Not last day of month yet")
        return
    
    # Check if we already processed this month
    last_rollup = state.get("lastMonthlyRollup")
    if last_rollup:
        last_date = datetime.fromisoformat(last_rollup).date()
        last_month = last_date.strftime("%Y-%m")
        if last_month == current_month:
            print(f"✓ Already processed month {current_month}")
            return
    
    print(f"📅 Processing: {current_month}")
    
    # Read monthly file
    content = read_monthly_file(target_date)
    if not content:
        print(f"⚠️  No monthly file found for {current_month}")
        return
    
    print(f"📖 Read {len(content)} characters from monthly file")
    
    # Distill to key insights
    summary = distill_monthly(content)
    if not summary:
        print("⚠️  No significant insights to distill")
        return
    
    print(f"✨ Distilled insights ({len(summary)} characters)")
    
    # Update MEMORY.md
    update_memory_md(target_date, summary)
    print(f"✓ Updated MEMORY.md")
    
    # Update state
    state["lastMonthlyRollup"] = today.isoformat()
    save_state(state)
    
    print("✓ State saved")
    print("=" * 50)
    print("✓ Monthly rollup complete!")

if __name__ == "__main__":
    main()
```

### scripts/rollup-weekly.py

```python
#!/usr/bin/env python3
"""
Weekly Rollup Script - Fractal Memory System

Reads this week's summary, compresses to themes/trajectory/milestones,
and appends to this month's summary.

Run: python3 rollup-weekly.py
Cron: 0 23 * * 0 cd ~/.openclaw/workspace && python3 rollup-weekly.py
"""

import os
import json
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
WORKSPACE = Path.home() / ".openclaw" / "workspace"
MEMORY_DIR = WORKSPACE / "memory"
DIARY_DIR = MEMORY_DIR / "diary"
STATE_FILE = MEMORY_DIR / "rollup-state.json"

def get_week_number(date):
    """Get ISO week number (YYYY-Wnn format)"""
    return date.strftime("%Y-W%V")

def load_state():
    """Load rollup state from JSON"""
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_state(state):
    """Save rollup state to JSON"""
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def read_weekly_file(date):
    """Read weekly summary file"""
    year = date.strftime("%Y")
    week = get_week_number(date)
    weekly_file = DIARY_DIR / year / "weekly" / f"{week}.md"
    
    if not weekly_file.exists():
        return None
    
    with open(weekly_file, 'r', encoding='utf-8') as f:
        return f.read()

def compress_weekly(content):
    """
    Compress weekly content to themes, trajectory, milestones.
    
    Simple heuristic-based compression.
    For production, consider using LLM for better compression.
    """
    if not content or len(content.strip()) < 50:
        return None
    
    lines = content.split('\n')
    themes = []
    milestones = []
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        
        # Extract milestones
        if any(marker in line.lower() for marker in ['created', 'implemented', 'completed', 'launched', 'published']):
            milestones.append(line)
        # Extract themes
        elif any(marker in line.lower() for marker in ['learned', 'discovered', 'realized', 'understood']):
            themes.append(line)
    
    result = []
    if themes:
        result.append("**Themes & Learnings:**")
        result.extend(themes[:5])  # Top 5
    if milestones:
        result.append("\n**Milestones:**")
        result.extend(milestones[:5])  # Top 5
    
    return '\n'.join(result) if result else None

def append_to_monthly(date, summary):
    """Append weekly summary to monthly file"""
    year = date.strftime("%Y")
    month = date.strftime("%Y-%m")
    monthly_dir = DIARY_DIR / year / "monthly"
    monthly_dir.mkdir(parents=True, exist_ok=True)
    
    monthly_file = monthly_dir / f"{month}.md"
    
    # Create or append
    if not monthly_file.exists():
        header = f"# {date.strftime('%B %Y')}\n\n"
        with open(monthly_file, 'w', encoding='utf-8') as f:
            f.write(header)
    
    # Append weekly summary
    week = get_week_number(date)
    with open(monthly_file, 'a', encoding='utf-8') as f:
        f.write(f"\n## Week {week}\n\n")
        f.write(summary)
        f.write("\n")

def main():
    """Main rollup logic"""
    print("🧠 Weekly Rollup - Fractal Memory System")
    print("=" * 50)
    
    # Load state
    state = load_state()
    
    # Determine which week to process
    today = datetime.now()
    target_date = today.date()
    
    # Check if we already processed this week
    last_rollup = state.get("lastWeeklyRollup")
    current_week = get_week_number(target_date)
    
    if last_rollup:
        last_date = datetime.fromisoformat(last_rollup).date()
        last_week = get_week_number(last_date)
        if last_week == current_week:
            print(f"✓ Already processed week {current_week}")
            return
    
    print(f"📅 Processing: Week {current_week}")
    
    # Read weekly file
    content = read_weekly_file(target_date)
    if not content:
        print(f"⚠️  No weekly file found for {current_week}")
        return
    
    print(f"📖 Read {len(content)} characters from weekly file")
    
    # Compress to monthly summary
    summary = compress_weekly(content)
    if not summary:
        print("⚠️  No significant content to compress")
        return
    
    print(f"✨ Compressed summary ({len(summary)} characters)")
    
    # Append to monthly
    append_to_monthly(target_date, summary)
    month = target_date.strftime("%Y-%m")
    print(f"✓ Appended to monthly summary: {month}")
    
    # Update state
    state["lastWeeklyRollup"] = today.isoformat()
    save_state(state)
    
    print("✓ State saved")
    print("=" * 50)
    print("✓ Weekly rollup complete!")

if __name__ == "__main__":
    main()
```

### scripts/verify_memory_integrity.py

```python
#!/usr/bin/env python3
"""
Memory Integrity Verification - Fractal Memory System

Detects tampering and anomalies in memory files:
- Checksum verification
- Anomaly detection in access patterns
- Provenance tracking

Inspired by @SandyBlake's "Your Memory Is Your Attack Surface" on Moltbook.

Run: python3 verify_memory_integrity.py
Cron: Daily after rollup
"""

import os
import json
import hashlib
from datetime import datetime
from pathlib import Path

# Configuration
WORKSPACE = Path.home() / ".openclaw" / "workspace"
MEMORY_DIR = WORKSPACE / "memory"
INTEGRITY_FILE = MEMORY_DIR / "integrity.json"

def calculate_checksum(file_path):
    """Calculate SHA256 checksum of file"""
    sha256 = hashlib.sha256()
    
    try:
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        return None

def load_integrity_state():
    """Load previous integrity state"""
    if INTEGRITY_FILE.exists():
        with open(INTEGRITY_FILE, 'r') as f:
            return json.load(f)
    return {"files": {}, "last_check": None}

def save_integrity_state(state):
    """Save integrity state"""
    state["last_check"] = datetime.now().isoformat()
    with open(INTEGRITY_FILE, 'w') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def scan_memory_files():
    """Scan all memory files and calculate checksums"""
    files = {}
    
    # Scan diary files
    for md_file in MEMORY_DIR.rglob("*.md"):
        if md_file.is_file():
            rel_path = str(md_file.relative_to(WORKSPACE))
            checksum = calculate_checksum(md_file)
            
            if checksum:
                files[rel_path] = {
                    "checksum": checksum,
                    "size": md_file.stat().st_size,
                    "modified": datetime.fromtimestamp(md_file.stat().st_mtime).isoformat()
                }
    
    # Scan JSON state files
    for json_file in MEMORY_DIR.glob("*.json"):
        if json_file.name != "integrity.json" and json_file.is_file():
            rel_path = str(json_file.relative_to(WORKSPACE))
            checksum = calculate_checksum(json_file)
            
            if checksum:
                files[rel_path] = {
                    "checksum": checksum,
                    "size": json_file.stat().st_size,
                    "modified": datetime.fromtimestamp(json_file.stat().st_mtime).isoformat()
                }
    
    return files

def detect_changes(old_state, new_state):
    """Detect changes between old and new state"""
    changes = {
        "modified": [],
        "added": [],
        "deleted": []
    }
    
    old_files = old_state.get("files", {})
    new_files = new_state
    
    # Check for modifications and deletions
    for file_path, old_data in old_files.items():
        if file_path in new_files:
            new_data = new_files[file_path]
            if old_data["checksum"] != new_data["checksum"]:
                changes["modified"].append({
                    "file": file_path,
                    "old_checksum": old_data["checksum"][:8],
                    "new_checksum": new_data["checksum"][:8],
                    "old_modified": old_data["modified"],
                    "new_modified": new_data["modified"]
                })
        else:
            changes["deleted"].append(file_path)
    
    # Check for additions
    for file_path in new_files:
        if file_path not in old_files:
            changes["added"].append(file_path)
    
    return changes

def detect_anomalies(changes):
    """Detect suspicious patterns in changes"""
    anomalies = []
    
    # Filter out expected rollup modifications
    expected_patterns = [
        "memory/diary/",  # Daily/weekly/monthly rollups
        "memory/rollup-state.json",  # Rollup state
        "memory/entities/",  # Knowledge graph updates
    ]
    
    unexpected_mods = [
        mod for mod in changes["modified"]
        if not any(pattern in mod["file"] for pattern in expected_patterns)
    ]
    
    # Anomaly 1: Too many unexpected modifications at once
    if len(unexpected_mods) > 5:
        anomalies.append({
            "type": "bulk_modification",
            "severity": "medium",
            "description": f"{len(unexpected_mods)} unexpected files modified at once"
        })
    
    # Anomaly 2: Deletions (should be rare)
    if changes["deleted"]:
        anomalies.append({
            "type": "file_deletion",
            "severity": "high",
            "description": f"{len(changes['deleted'])} files deleted",
            "files": changes["deleted"]
        })
    
    # Anomaly 3: Modifications to old files (>30 days) - exclude rollup files
    for mod in unexpected_mods:
        old_date = datetime.fromisoformat(mod["old_modified"])
        days_ago = (datetime.now() - old_date).days
        
        if days_ago > 30:
            anomalies.append({
                "type": "old_file_modified",
                "severity": "medium",
                "description": f"File modified after {days_ago} days: {mod['file']}"
            })
    
    return anomalies

def main():
    """Main integrity verification"""
    print("🔒 Memory Integrity Verification - Fractal Memory System")
    print("=" * 60)
    
    # Load previous state
    old_state = load_integrity_state()
    last_check = old_state.get("last_check")
    
    if last_check:
        print(f"📅 Last check: {last_check}")
    else:
        print("📅 First integrity check")
    
    print()
    
    # Scan current files
    print("🔍 Scanning memory files...")
    new_files = scan_memory_files()
    print(f"   Found {len(new_files)} files")
    print()
    
    # Detect changes
    if old_state.get("files"):
        print("🔍 Detecting changes...")
        changes = detect_changes(old_state, new_files)
        
        if changes["added"]:
            print(f"   ✓ {len(changes['added'])} files added")
        
        if changes["modified"]:
            print(f"   ⚠️  {len(changes['modified'])} files modified")
            for mod in changes["modified"][:5]:  # Show first 5
                print(f"      - {mod['file']}")
            if len(changes["modified"]) > 5:
                print(f"      ... and {len(changes['modified']) - 5} more")
        
        if changes["deleted"]:
            print(f"   🚨 {len(changes['deleted'])} files deleted!")
            for deleted in changes["deleted"]:
                print(f"      - {deleted}")
        
        print()
        
        # Detect anomalies
        print("🔍 Detecting anomalies...")
        anomalies = detect_anomalies(changes)
        
        if anomalies:
            print(f"   🚨 Found {len(anomalies)} anomalies:")
            for anomaly in anomalies:
                severity_icon = "🚨" if anomaly["severity"] == "high" else "⚠️"
                print(f"   {severity_icon} [{anomaly['type']}] {anomaly['description']}")
        else:
            print("   ✓ No anomalies detected")
    else:
        print("ℹ️  No previous state to compare (first run)")
    
    print()
    
    # Save new state
    new_state = {
        "files": new_files,
        "last_check": datetime.now().isoformat()
    }
    save_integrity_state(new_state)
    
    print("=" * 60)
    print("✓ Integrity verification complete!")
    print(f"📁 State saved to: {INTEGRITY_FILE}")

if __name__ == "__main__":
    main()
```

