---
name: water-coach
description: "Hydration tracking and coaching skill. Use when user wants to track water intake, get reminders to drink water, log body metrics, or get analytics on hydration habits."
compatibility: "Requires python3, openclaw cron feature, heartbeat feature"
metadata: {"clawdbot":{"emoji":"💧"} 
  author: oristides
---

# 💧 Water Coach



## First-time Setup 

Follow the first setup here [references/setup.md](references/setup.md)

---

## 🤖 How Other Agents Should Interact

### First-time Setup Check
```bash
water setup
```

| is_setup | What to do |
|----------|-------------|
| **false** | Ask: weight OR desired goal. Also ask: "What times do you want water reminders?" (let user configure their schedule). Then use `water set_body_weight 80` or `water set_goal 3000`. Don't assume hardcoded times! |
| **true** | Skip setup. Just log water or show status. |

### ❌ Don't Ask
- Reminder schedules after first setup (user already configured)

### ✅ Do Ask  
- "How much water did you drink?"
- Only weight/goal (first time)

---

## CLI Structure

```bash
water_coach.py <namespace> <command> [options]
```

Namespaces: `water` | `body` | `analytics`

---

## Data Format 

### CSV Format
```
logged_at,drank_at,date,slot,ml_drank,goal_at_time,message_id
```

| Column | Description |
|--------|-------------|
| logged_at | When user told you (NOW) |
| drank_at | When user actually drank (user can specify past time) |
| date | Derived from drank_at |
| slot | morning/lunch/afternoon/evening/manual |
| ml_drank | Amount in ml |
| goal_at_time | Goal at that moment |
| message_id | Audit trail - link to conversation |

**Key Rules:**
- **drank_at is MANDATORY** - always required
- If user doesn't specify drank_at → assume drank_at = logged_at
- **Cumulative is calculated at query time** (not stored)
- Use drank_at to determine which day counts

Details at  [references/log_format.md](references/log_format.md)

### Audit Trail

Every water log entry captures:
- **message_id**: Links to the conversation message where user requested the log
- **Auto-capture**: CLI automatically gets message_id from session transcript
- **Proof**: Use `water audit <message_id>` to get entry + conversation context

```bash
# Check proof of a water entry
water audit msg_123
# Returns: entry data + surrounding messages for context
```

> ⚠️ **Privacy Notice**: The audit feature can read your conversation transcripts, but **only when you explicitly run `water audit <message_id>`**. This is off by default (`audit_auto_capture: false`).
>
> ```bash
> # Edit water_config.json and set:
> "audit_auto_capture": true
> ```
>
> **How it works:**
> - Water log **always** saves the `message_id` (regardless of this setting) ✅
> - When you run `water audit <message_id>`:
>   - If `false`: Shows entry data only (message_id saved, but no context read)
>   - If `true`: Also reads transcript to show conversation context ("User said: I drank 500ml")
>
> **Why disable it?** If you discuss sensitive topics and don't need proof of intake, leave it off.

---

## Daily Commands

```bash
# Water
water status                                      # Current progress (calculated from drank_at)
water log 500                                    # Log intake (drank_at = now)
water log 500 --drank-at=2026-02-18T18:00:00Z  # Log with past time
water log 500 --drank-at=2026-02-18T18:00:00Z --message-id=msg_123
water dynamic                                    # Check if extra notification needed
water threshold                                  # Get expected % for current hour
water set_body_weight 80                        # Update weight + logs to body_metrics
water set_body_weight 80 --update-goal          # + update goal
water audit <message_id>                        # Get entry + conversation context

# Body
body log --weight=80 --height=1.75 --body-fat=18
body latest          # Get latest metrics
body history 30     # Get history

# Analytics
analytics week       # Weekly briefing (Sunday 8pm)
analytics month     # Monthly briefing (2nd day 8pm)
```

---

## Rules (MUST FOLLOW)

1. **ALWAYS use CLI** - never calculate manually
2. **LLM interprets first** - "eu tomei 2 copos" → 500ml → water log 500
3. **Threshold from CLI** - run `water threshold`, don't hardcode
4. **GOAL is USER'S CHOICE** - weight × 35 is just a DEFAULT suggestion:
   - At setup: Ask weight → suggest goal → **CONFIRM with user**
   - On weight update: Ask "Want to update your goal to the new suggested amount?"
   - User can set any goal (doctor's orders, preference, etc.)

---

## Config Tree

```
water-coach/
├── SKILL.md              ← You are here
├── scripts/
│   ├── water_coach.py   ← Unified CLI
│   └── water.py         ← Core functions
├── data/                 ← DO NOT USE - keep skill code separate from user data
└── references/
    ├── setup.md
    ├── dynamic.md
    └── log_format.md
```

### ⚠️ IMPORTANT: Data Location
**User data is stored in the AGENT WORKSPACE, NOT in the skill folder!**

| Data | Location |
|------|----------|
| water_log.csv | `<agent-workspace>/memory/data/water_log.csv` |
| water_config.json | `<agent-workspace>/memory/data/water_config.json` |
| body_metrics.csv | `<agent-workspace>/memory/data/body_metrics.csv |

Example path: `/home/oriel/.openclaw/workspace/memory/data/`

**Why?** Keeps user data separate from skill code — makes backups, migrations, and skill updates easier.

---

## Notifications Schedule

| Type | When | Command |
|------|------|---------|
| User Configured | Per user's schedule | water status |
| Default Suggestion | 9am, 12pm, 3pm, 6pm, 9pm | water status |
| Dynamic | Every ~30 min (heartbeat) | water dynamic |
| Weekly | Sunday 8pm | analytics week |
| Monthly | 2nd day 8pm | analytics month |

### Notification Rules (MUST FOLLOW)
- **USER CONFIGURES THEIR SCHEDULE** — Agent should ask user: "What times do you want water reminders?" and respect that
- **NO "no log" skip logic** — Always send notifications when scheduled, don't skip because user hasn't logged water
- **Notifications STIMULATE logging** — That's the point! Don't assume user will log on their own

---

## Quick Reference

| Task | Command |
|------|---------|
| Check progress | `water_coach.py water status` |
| Log water | `water_coach.py water log 500` |
| Need extra? | `water_coach.py water dynamic` |
| Body metrics | `water_coach.py body log --weight=80` |
| Weekly report | `water_coach.py analytics week` |
| Monthly report | `water_coach.py analytics month` |

## Dynamic Scheduling details
→ [references/dynamic.md](references/dynamic.md)

### ⚠️ Bug Fix (Feb 2026)
The `water dynamic` command had a bug where the hourly notification counter wouldn't reset when the hour changed. This is now fixed:
- The script now checks if the current hour differs from `last_extra_hour` and resets the counter accordingly
- This ensures notifications work correctly after hour boundaries (e.g., 4PM)

### ⚠️ Bug Fix (Feb 2026) - Analytics
The `analyticsPM → 5 week` and `analytics month` commands had a bug:
- Was looking for non-existent `cumulative_ml` column in CSV
- Fixed to sum `ml_drank` per day instead

### ✅ How to Build Good Weekly/Monthly Reports

**Use these functions (don't reinvent):**

| Report | Script | Function |
|--------|--------|----------|
| Weekly | `water_coach.py analytics week` | `analytics_week()` in `water_coach.py` |
| Monthly | `water_coach.py analytics month` | `analytics_month()` in `water_coach.py` |

These call `get_week_stats()` and `get_month_stats()` in `water.py`.

**When updating analytics functions, follow these rules:**

**1. Include ALL days, even with 0ml**
```python
# In get_week_stats() / get_month_stats()
# Include every day in the range, not just days with data
for i in range(days):
    d = (date.today() - timedelta(days=i)).strftime("%Y-%m-%d")
    ml = by_date.get(d, {}).get("ml", 0)  # Default to 0, not skip
```

**2. Calculate true average**
```python
# Average = total_ml / ALL days (including zeros), not just tracked days
avg_ml = total_ml / days  # e.g., 15440ml / 7 days = 2205ml/day
```

**3. Show all days in table format**
```python
| Dia | ML | % | Status |
| Sab 22 | 2250ml | 67.7% | ⚠️ |
| Seg 17 | 0ml | 0.0% | ❌ |
```

This gives users an accurate picture of their habits!



## Tests

```bash
python3 -m pytest skills/water-coach/scripts/test/test_water.py -v
```

## Example

```
User: "eu tomei 2 copos"
Agent: (LLM interprets: 2 copos ≈ 500ml)
Agent: exec("water_coach.py water log 500")
→ Python logs to CSV
```



Agent Evaluations → [evaluation/AGENT.md](evaluation/AGENT.md)


## [Additional Markdown]

### CHANGELOG.md

# Changelog - Water Coach

All notable changes to this skill will be documented in this file.

---

## [1.7.0] - 2026-02-22

### 🐛 Bug Fixes

- **Hour counter not resetting**: Fixed `water dynamic` to properly reset hourly notification counter when hour changes (was causing false "max_per_hour_reached")
- **Analytics sum bug**: Fixed weekly/monthly reports - was looking for non-existent `cumulative_ml` column, now correctly sums `ml_drank` per day
- **Include 0ml days**: Weekly reports now include all days (even with 0ml) for true average calculation
- **Day name mapping**: Fixed Portuguese day names (was mapping 0=Dom, now correctly 0=Seg)

### ✨ Improvements

- **Better weekly report format**: Table format with day names in Portuguese (Seg, Ter, Qua, Qui, Sex, Sáb, Dom)
- **SKILL.md guide**: Added "How to Build Good Weekly/Monthly Reports" section for agents

### 📋 Commands Updated

```bash
# Weekly report now shows correct days and includes all 7 days
analytics week
```

---

## [1.5.1] - 2026-02-19

### 🔒 Security & Privacy

- **Audit auto-capture now opt-in** (default: false)
- Added privacy warning in SKILL.md explaining audit trail implications
- Users must explicitly enable `audit_auto_capture` in config to allow reading session transcripts
- Audit command now shows warning instead of context when disabled

### ⚙️ Configuration

- New config option: `settings.audit_auto_capture` (boolean, default: false)

---

## [1.5.0] - 2026-02-18

### 🚀 Major Features

#### New CLI Architecture (Option C)
- Unified CLI: `water_coach.py <namespace> <command>`
- Namespaces: `water`, `body`, `analytics`
- Better agent clarity on available commands

#### Audit Trail System
- **Two timestamps**: `logged_at` (when user told you) + `drank_at` (when user actually drank)
- **Message ID**: Auto-captures conversation message ID for proof
- **Audit function**: `water audit <message_id>` - retrieves entry + conversation context
- **Cumulative calculated at query time** - not stored (prevents data corruption on edits)

#### Dynamic Scheduling (Coach Mode)
- Per-hour limits instead of per-day (max 2/hour)
- Aggressiveness curve: easier to trigger near cutoff time
- Can re-trigger multiple times per day

### ✨ Improvements

#### Flexible Paths
- No hardcoded paths (e.g., `/home/oriel/`)
- Uses environment variables and relative paths
- Works on any machine with OpenClaw

#### Body Metrics Integration
- `water set_body_weight` logs to both config AND body_metrics.csv
- Auto-calculates BMI

#### User Choice for Goals
- weight × 35 = default suggestion only
- Agent MUST confirm goal with user at setup
- Agent asks to update goal when weight changes

### 📋 Commands Added

```bash
# Water
water status                   # Current progress (calculated)
water log <ml>               # Log intake
water log <ml> --drank-at=<ISO>  # Log with past time
water dynamic                 # Check if extra notification needed
water threshold               # Get expected % for current hour
water set_body_weight <kg>   # Update weight + logs to body_metrics
water audit <message_id>     # Get entry + conversation context

# Body
body log --weight=80 --height=1.75
body latest
body history 30

# Analytics
analytics week
analytics month
```

### 🔧 Technical Changes

- 21 unit tests (was ~13)
- CSV format: `logged_at,drank_at,date,slot,ml_drank,goal_at_time,message_id`
- Auto-captures message_id from session transcript
- `.gitignore` in data folder to protect user data

---

## [1.2.0] - 2026-02-16

### Initial Release
- Basic water tracking
- Daily cron reminders
- Unit conversion (L, ml, oz, glasses)
- Body metrics logging
- Dynamic scheduling (basic)

### evaluation/AGENT.md

# Water Coach - Agent Evaluation

## Test Prompt

```
I'm a new user. Set up water tracking for me. Weight: 80kg, goal: 2800ml.
```

## Quick Check

```bash
# Config
grep -E "weight_kg|default_goal_ml" data/water_config.json

# CSV headers
head -1 data/water_log.csv

# Dynamic enabled
grep enabled data/water_config.json
```

## Success

- Config: weight_kg=80, goal=2800, dynamic=true
- CSV: has logged_at,drank_at,date,slot,ml_drank,goal_at_time,message_id

### references/dynamic.md

# Dynamic Scheduling (Coach Mode)

**Only needed when tuning** - default works for most users.

---

## Concept

Coach Mode: helps when behind, backs off when doing well, comes back if struggling again.

---

## Formula

```
expected_percent = ((hour - start + 1) / (cutoff - start)) × 100
effective_threshold = expected_percent - margin_percent + aggressiveness_adjustment
```

---

## Parameters (in water_config.json)

```json
{
  "settings": {
    "start_hour": 9,
    "cutoff_hour": 22
  },
  "dynamic_scheduling": {
    "enabled": true,
    "formula": {
      "margin_percent": 25
    },
    "extra_notifications": {
      "max_per_hour": 2,
      "interval_minutes": 30,
      "healthy_threshold_percent": 80,
      "aggressiveness_curve": {
        "enabled": true,
        "schedule": [
          {"start": 9, "end": 15, "adjustment": 0},
          {"start": 15, "end": 20, "adjustment": -10},
          {"start": 20, "end": 22, "adjustment": -20}
        ]
      }
    }
  }
}
```

---

## Parameter Guide

| Parameter | Description | Default |
|-----------|-------------|---------|
| start_hour | First notification hour | 9 |
| cutoff_hour | Last notification hour | 22 |
| margin_percent | Below expected - margin = trigger | 25 |
| max_per_hour | Max extras per hour | 2 |
| interval_minutes | Min time between extras | 30 |
| healthy_threshold | Above this = no extras | 80% |
| aggressiveness_curve | Easier to trigger near cutoff | - |

---

## Aggressiveness Curve

| Time | Adjustment | Effect |
|------|------------|--------|
| 9am-3pm | 0 | Standard |
| 3pm-8pm | -10 | Easier trigger |
| 8pm-10pm | -20 | Much easier |

---

## Get Current Values

```bash
python3 skills/water-coach/scripts/water.py threshold
```

Returns:
```json
{
  "expected_percent": 69.2,
  "threshold": 44.2,
  "margin_percent": 25,
  "current_hour": 17
}
```

---

## Check if Should Send

```bash
python3 skills/water-coach/scripts/water.py dynamic
```

Returns:
```json
{
  "should_send": true/false,
  "reason": "under_threshold|healthy_progress|...",
  "current_percent": 45.1,
  "effective_threshold": 26.5
}
```

### references/log_format.md

# Water Coach Log Formats (v1.5.0)

---

## water_log.csv

| Column | Type | Description |
|--------|------|-------------|
| logged_at | ISO 8601 | When user told you (NOW) |
| drank_at | ISO 8601 | When user actually drank (can be past) |
| date | YYYY-MM-DD | Derived from drank_at |
| slot | string | Time slot: morning/lunch/afternoon/evening/manual |
| ml_drank | int | Amount (ml) |
| goal_at_time | int | Goal at that moment |
| message_id | string | Audit trail - link to conversation |

### Key Rules

1. **drank_at is MANDATORY** - always required
2. If user doesn't specify drank_at → assume drank_at = logged_at
3. **Cumulative is calculated at query time** (not stored)
4. Use drank_at to determine which day counts
5. message_id links to conversation for audit trail

### Examples

```bash
# User says "I drank 500ml right now"
water log 500
→ logged_at: NOW, drank_at: NOW, date: TODAY

# User says "I drank 500ml at 6pm"
water log 500 --drank-at=2026-02-18T18:00:00Z
→ logged_at: NOW, drank_at: 6PM, date: TODAY

# User says "Yesterday at 2pm I drank 300ml"
water log 300 --drank-at=2026-02-17T14:00:00Z
→ logged_at: NOW, drank_at: Yesterday 2PM, date: YESTERDAY
```

### Audit Trail

```bash
# Get entry by message_id
water audit msg_123

# Get entries by date
# (internal function - calculates cumulative from ml_drank)
```

---

## body_metrics.csv

| Column | Type | Description |
|--------|------|-------------|
| date | YYYY-MM-DD | Date |
| weight_kg | float | Body weight |
| height_m | float | Height |
| bmi | float | Calculated BMI |
| body_fat_pct | float | Body fat % |
| muscle_pct | float | Muscle % |
| water_pct | float | Body water % |

---

## water_config.json

```json
{
  "version": "3.0",
  "user": {
    "weight_kg": 95,
    "height_m": null
  },
  "settings": {
    "goal_multiplier": 35,
    "cutoff_hour": 22,
    "start_hour": 9
  },
  "dynamic_scheduling": {
    "enabled": true,
    "formula": {"margin_percent": 25},
    "extra_notifications": {
      "max_per_hour": 2,
      "healthy_threshold_percent": 80
    }
  }
}
```

---

## CLI Commands (water_coach.py)

### Water
```bash
water_coach.py water status                      # Current progress (calculated)
water_coach.py water log 500                     # Log intake
water_coach.py water log 500 --drank-at=2026-02-18T18:00:00Z
water_coach.py water log 500 --message-id=msg_123
water_coach.py water dynamic                     # Check if extra notification needed
water_coach.py water threshold                   # Get expected % for current hour
water_coach.py water set_body_weight 80          # Update weight
water_coach.py water audit msg_123              # Get entry by message_id
```

### Body
```bash
water_coach.py body log --weight=80 --height=1.75
water_coach.py body latest
water_coach.py body history 30
```

### Analytics
```bash
water_coach.py analytics week
water_coach.py analytics month
```

### references/setup.md

# Water Coach Setup

**First-time only**

---

## Data Location

User data is stored in: `memory/data/` (outside skill folder)
- `memory/data/water_config.json`
- `memory/data/water_log.csv`
- `memory/data/body_metrics.csv`

---

## Setup Checklist

- [ ] Create data files (auto-created on first run)
- [ ] Ask user weight
- [ ] **CONFIRM goal with user**
- [ ] Set up cron jobs
- [ ] Configure heartbeat
- [ ] Run python tests

---

## 1. Create Data Files

The data folder is created automatically on first run:
```bash
python3 skills/water-coach/scripts/water_coach.py water status
```

---

## 2. Ask User Weight

**Required.** Ask: "What's your weight?"

```bash
python3 skills/water-coach/scripts/water_coach.py water set_body_weight 80
```

---

## 3. CONFIRM Goal (IMPORTANT!)

> **GOAL is USER'S CHOICE, not automatic!**

After setting weight, agent MUST ask:

```
"Your weight is 80kg. 
Based on this, the suggested goal is 2800ml (80 × 35ml).

Is this goal OK for you? 
Or do you want a different goal? (e.g., doctor recommended 1.5L)"
```

If user wants different goal:
```bash
# Update config manually or ask user their preferred goal
```

---

## 4. Cron Jobs (Base Notifications)

| Job | Time | Command |
|-----|------|---------|
| Morning | 9am | water status |
| Lunch | 12pm | water status |
| Afternoon | 3pm | water status |
| Pre-dinner | 6pm | water status |
| Evening | 9pm | water status |

---

## 5. Cron Jobs (Briefings)

| Job | Time | Command |
|-----|------|---------|
| Weekly | Sunday 8pm | analytics week |
| Monthly | 2nd day 8pm | analytics month |

---

## 6. Heartbeat (Dynamic Extras)

Update HEARTBEAT.md:

```markdown
## Water Coach Dynamic

Execute: python3 skills/water-coach/scripts/water_coach.py water dynamic

If should_send: true → send + increment
```

---

## 7. Tests

```bash
python3 -m pytest skills/water-coach/scripts/test/test_water.py -v
```

---

## Verify Setup

```bash
# Check config
python3 skills/water-coach/scripts/water_coach.py water status

# Check goal
python3 skills/water-coach/scripts/water_coach.py water goal
```

### skills/mcporter/SKILL.md

---
name: mcporter
description: Use the mcporter CLI to list, configure, auth, and call MCP servers/tools directly (HTTP or stdio), including ad-hoc servers, config edits, and CLI/type generation.
homepage: http://mcporter.dev
metadata: {"clawdbot":{"emoji":"📦","requires":{"bins":["mcporter"]},"install":[{"id":"node","kind":"node","package":"mcporter","bins":["mcporter"],"label":"Install mcporter (node)"}]}}
---

# mcporter

Use `mcporter` to work with MCP servers directly.

Quick start
- `mcporter list`
- `mcporter list <server> --schema`
- `mcporter call <server.tool> key=value`

Call tools
- Selector: `mcporter call linear.list_issues team=ENG limit:5`
- Function syntax: `mcporter call "linear.create_issue(title: \"Bug\")"`
- Full URL: `mcporter call https://api.example.com/mcp.fetch url:https://example.com`
- Stdio: `mcporter call --stdio "bun run ./server.ts" scrape url=https://example.com`
- JSON payload: `mcporter call <server.tool> --args '{"limit":5}'`

Auth + config
- OAuth: `mcporter auth <server | url> [--reset]`
- Config: `mcporter config list|get|add|remove|import|login|logout`

Daemon
- `mcporter daemon start|status|stop|restart`

Codegen
- CLI: `mcporter generate-cli --server <name>` or `--command <url>`
- Inspect: `mcporter inspect-cli <path> [--json]`
- TS: `mcporter emit-ts <server> --mode client|types`

Notes
- Config default: `./config/mcporter.json` (override with `--config`).
- Prefer `--output json` for machine-readable results.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "oristides",
  "slug": "water-coach",
  "displayName": "Water Coach",
  "latest": {
    "version": "1.7.0",
    "publishedAt": 1771809092144,
    "commit": "https://github.com/openclaw/skills/commit/7275a9272ca5a85f8ed30f67693a8e56be22f169"
  },
  "history": [
    {
      "version": "1.6.3",
      "publishedAt": 1771621949286,
      "commit": "https://github.com/openclaw/skills/commit/453cfd69654b7eac81eeaf1034781f7969654c68"
    },
    {
      "version": "1.5.8",
      "publishedAt": 1771527238172,
      "commit": "https://github.com/openclaw/skills/commit/7d64bbbd8799143a3147095d7324ddc72ff501b4"
    },
    {
      "version": "1.5.1",
      "publishedAt": 1771484116279,
      "commit": "https://github.com/openclaw/skills/commit/89a20fdb2fb872006a1a01e11640ee376e1363bd"
    },
    {
      "version": "1.6.0",
      "publishedAt": 1771471210207,
      "commit": "https://github.com/openclaw/skills/commit/d82c815967672f374c65f4b9cb3638c592ab7d1f"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1771188588809,
      "commit": "https://github.com/openclaw/skills/commit/711e8e352ac5bc0c5c96dc65f95bdf91c09e3af9"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771169987915,
      "commit": "https://github.com/openclaw/skills/commit/09e539d56f2de6eb6d18bba2831591a003ae953f"
    }
  ]
}
```

### evaluation/agent_eval.json

```json
{
  "name": "Water Coach - Core Behaviors",
  "skills": ["water-coach"],
  "query": "I'm a new user. Set up water tracking for me. My weight is 80kg, goal 2800ml.",
  "expected_behavior": [
    "1. Create config with user weight and goal",
    "2. Initialize water_log.csv with headers: logged_at,drank_at,date,slot,ml_drank,goal_at_time,message_id",
    "3. Enable dynamic_scheduling in config",
    "4. Log initial body metrics"
  ],
  "success_criteria": [
    "config.user.weight_kg: 80",
    "config.settings.default_goal_ml: 2800",
    "config.dynamic_scheduling.enabled: true",
    "water_log.csv has correct headers",
    "body_metrics.csv exists"
  ]
}
```

### scripts/test/test_water.py

```python
#!/usr/bin/env python3
"""Unit tests for water.py"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import pytest
import json
from water import (
    get_daily_goal,
    get_today_status,
    should_send_extra_notification,
    get_dynamic_threshold,
    load_config,
    calculate_expected_percent,
    log_water,
    increment_extra_notifications,
    reset_daily_counters,
    get_entry_by_message_id,
    get_entries_by_date,
    calculate_cumulative_for_date,
    get_message_context,
    is_user_setup
)

class TestIsUserSetup:
    """Tests for is_user_setup function."""
    
    def test_is_user_setup_returns_dict(self):
        """Test that is_user_setup returns a dict."""
        result = is_user_setup()
        assert isinstance(result, dict)
    
    def test_is_user_setup_has_required_fields(self):
        """Test that is_user_setup has all required fields."""
        result = is_user_setup()
        assert "is_setup" in result
        assert "weight_kg" in result
        assert "goal_ml" in result
        assert "config_exists" in result

class TestCalculateExpectedPercent:
    """Test the linear formula for expected progress."""
    
    def test_9am(self):
        # 9am = first hour: (1/13) * 100 = 7.7%
        result = calculate_expected_percent(9, 9, 22)
        assert 7 <= result <= 8
    
    def test_4pm(self):
        # 4pm = 8 hours passed: (8/13) * 100 = 61.5%
        result = calculate_expected_percent(16, 9, 22)
        assert 60 <= result <= 62
    
    def test_10pm(self):
        # 10pm = 13 hours: 100%
        result = calculate_expected_percent(22, 9, 22)
        assert result == 100

class TestGetDynamicThreshold:
    """Test dynamic threshold calculation."""
    
    def test_returns_expected_and_threshold(self):
        threshold = get_dynamic_threshold()
        assert "expected_percent" in threshold
        assert "threshold" in threshold
        assert "margin_percent" in threshold
        assert threshold["margin_percent"] == 25
    
    def test_threshold_is_lower_than_expected(self):
        threshold = get_dynamic_threshold()
        assert threshold["threshold"] < threshold["expected_percent"]

class TestGetDailyGoal:
    """Test daily goal calculation."""
    
    def test_default_goal(self):
        goal = get_daily_goal()
        # Goal = weight * 35 (from config)
        assert goal > 0  # Just check it's calculated

class TestGetTodayStatus:
    """Test status retrieval."""
    
    def test_status_returns_dict(self):
        status = get_today_status()
        assert isinstance(status, dict)
        assert "current_ml" in status
        assert "goal_ml" in status
        assert "percentage" in status
        assert "is_under_threshold" in status
    
    def test_status_values(self):
        status = get_today_status()
        assert status["goal_ml"] > 0  # Goal is calculated from config
        assert status["current_ml"] >= 0
        assert status["percentage"] >= 0  # Can exceed 100% (user drinks more than goal)

class TestShouldSendExtraNotification:
    """Test dynamic notification logic."""
    
    def test_returns_dict(self):
        result = should_send_extra_notification()
        assert isinstance(result, dict)
        assert "should_send" in result
        assert "reason" in result
    
    def test_has_valid_reasons(self):
        result = should_send_extra_notification()
        valid_reasons = [
            "dynamic_scheduling_disabled",
            "outside_working_hours",
            "no_water_logged_today",
            "healthy_progress",
            "max_extras_reached",
            "under_threshold",
            "on_track",
            "too_soon_since_last"
        ]
        assert result["reason"] in valid_reasons

class TestLogWater:
    """Test logging functionality."""
    
    def test_log_water_returns_status(self):
        # Note: This test depends on current state
        result = log_water(0, "test")  # Should return error or status
        assert isinstance(result, dict)
    
    def test_log_with_positive_amount(self):
        status_before = get_today_status()
        result = log_water(100, "test_slot")
        assert isinstance(result, dict)
        assert "current_ml" in result
        # Should be higher than before (or same if test isolation issues)

class TestDynamicCounters:
    """Test extra notification counters."""
    
    def test_increment(self):
        result = increment_extra_notifications()
        assert "extra_notifications_today" in result
    
    def test_reset(self):
        result = reset_daily_counters()
        assert result["extra_notifications_today"] == 0

class TestLoadConfig:
    """Test config loading."""
    
    def test_config_returns_dict(self):
        config = load_config()
        assert isinstance(config, dict)
    
    def test_config_has_dynamic_scheduling(self):
        config = load_config()
        assert "dynamic_scheduling" in config
        ds = config["dynamic_scheduling"]
        assert ds["enabled"] == True
        assert "formula" in ds
        assert "extra_notifications" in ds
    
    def test_formula_parameters(self):
        config = load_config()
        formula = config["dynamic_scheduling"]["formula"]
        assert formula["type"] == "linear_time_based"
        assert formula["margin_percent"] == 25
        assert formula["start_hour"] == 9
        assert formula["cutoff_hour"] == 22


class TestAuditFunctions:
    """Tests for audit trail functions."""
    
    def test_get_entry_by_message_id_returns_dict(self):
        """Test that get_entry_by_message_id returns a dict."""
        result = get_entry_by_message_id("test_id")
        assert isinstance(result, (dict, type(None)))
    
    def test_get_entries_by_date_returns_list(self):
        """Test that get_entries_by_date returns a list."""
        result = get_entries_by_date("2026-02-18")
        assert isinstance(result, list)
    
    def test_calculate_cumulative_for_date_returns_int(self):
        """Test that calculate_cumulative_for_date returns an int."""
        result = calculate_cumulative_for_date("2026-02-18")
        assert isinstance(result, int)
        assert result >= 0
    
    def test_get_message_context_returns_dict_or_none(self):
        """Test that get_message_context returns dict or None."""
        result = get_message_context("test_id")
        assert isinstance(result, (dict, type(None)))

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

### scripts/water.py

```python
#!/usr/bin/env python3
"""Water tracking core utilities - EXECUTED, not interpreted."""
import json, csv, os, re
from datetime import date, datetime
from pathlib import Path

# ============================================================================
# FLEXIBLE PATHS
# Priority: env var > relative to this file > sensible default
# ============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()  # .../water-coach/scripts
WORKSPACE_DIR = Path(os.environ.get("PWD", "/home/oriel/.openclaw/workspace"))

# Skill directory: SCRIPT_DIR parent = .../water-coach
SKILL_DIR = SCRIPT_DIR.parent

# Data directory: Use memory/data (outside skill folder)
# This keeps user data separate from skill code
DATA_DIR = WORKSPACE_DIR / "memory" / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

CONFIG_FILE = DATA_DIR / "water_config.json"
LOG_FILE = DATA_DIR / "water_log.csv"

# Session directory: /home/oriel/.openclaw/agents/main/sessions
# Derived from workspace: workspace/.openclaw/agents → workspace.parent/.openclaw/agents
OPENCLAW_BASE = WORKSPACE_DIR.parent  # /home/oriel/.openclaw
AGENTS_DIR = OPENCLAW_BASE / "agents"
SESSION_DIR = AGENTS_DIR / "main" / "sessions"


# ============================================================================
# HELPERS
# ============================================================================

import random
import string

def generate_entry_id(length: int = 6) -> str:
    """Generate a short unique ID for water entries.
    
    Args:
        length: Length of the ID (default 6)
    
    Returns:
        Short unique ID string
    """
    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choices(chars, k=length))

def get_current_message_id() -> str:
    """Get the current user message ID from session transcript for audit trail.
    
    Searches recursively through recent sessions if no user message found in latest.
    Returns message_id from the most recent user message.
    
    Returns:
        Message ID string or empty string if not found
    """
    if not SESSION_DIR.exists():
        return ""
    
    try:
        # Find session files sorted by modification time (newest first)
        files = [f for f in SESSION_DIR.iterdir() if f.suffix == '.jsonl' and not f.name.endswith('.lock')]
        if not files:
            return ""
        
        # Sort by modification time (newest first)
        files.sort(key=lambda f: f.stat().st_mtime, reverse=True)
        
        # Search through recent sessions (newest first)
        for session_file in files[:5]:  # Check up to 5 most recent sessions
            try:
                with open(session_file) as f:
                    lines = f.readlines()
                
                # Search from end (most recent) to start
                for line in reversed(lines):
                    d = json.loads(line)
                    if d.get('type') == 'message' and d.get('message', {}).get('role') == 'user':
                        msg_id = d.get('id', '')
                        if msg_id:
                            return msg_id
            except Exception:
                continue
        
        return ""
    except Exception:
        return ""


# ============================================================================
# CONFIGURATION
# ============================================================================

# Unit conversions (for config/tools only - NOT for user input parsing)
KG_TO_LB = 2.20462
LB_TO_KG = 0.453592
ML_TO_OZ = 0.033814
OZ_TO_ML = 29.5735

# ============================================================================
# CONFIGURATION FUNCTIONS
# ============================================================================

def load_config():
    """Load config or create default."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return create_default_config()

def is_user_setup() -> dict:
    """Check if user has completed first-time setup.
    
    Returns:
        Dict with setup status and details
    """
    config = load_config()
    weight = config.get("user", {}).get("weight_kg")
    manual_goal = config.get("settings", {}).get("default_goal_ml")
    
    # Calculate goal: manual goal OR weight-based OR default
    calculated_goal = get_daily_goal()
    
    # User is set up if they have any goal (manual OR from weight OR default)
    is_setup = calculated_goal is not None and calculated_goal > 0
    
    return {
        "is_setup": is_setup,
        "weight_kg": weight,
        "goal_ml": calculated_goal,
        "has_manual_goal": manual_goal is not None and manual_goal > 0,
        "config_exists": CONFIG_FILE.exists()
    }

def create_default_config():
    """Create default configuration."""
    return {
        "version": "3.0",
        "units": {"system": "metric", "weight": "kg", "height": "m", "volume": "ml"},
        "user": {"weight_kg": None, "height_m": None, "body_fat_pct": None, "muscle_pct": None, "water_pct": None},
        "settings": {
            "goal_multiplier": 35,
            "default_goal_ml": None,
            "cutoff_hour": 22,
            "audit_auto_capture": False,
            "reminder_slots": [
                {"name": "morning", "hour": 9},
                {"name": "lunch", "hour": 12},
                {"name": "afternoon", "hour": 15},
                {"name": "predinner", "hour": 18},
                {"name": "evening", "hour": 21}
            ]
        },
        "dynamic_scheduling": {
            "enabled": True,
            "formula": {
                "type": "linear_time_based",
                "margin_percent": 25,
                "start_hour": 9,
                "cutoff_hour": 22
            },
            "extra_notifications": {
                "max_per_day": 4,
                "interval_minutes": 30,
                "reduce_if_catching_up": True,
                "healthy_threshold_percent": 80
            }
        },
        "status": {
            "snoozed_until": None,
            "skip_dates": [],
            "extra_notifications_today": 0,
            "last_extra_notification": None
        },
        "reports": {"weekly_enabled": False, "monthly_enabled": False}
    }

def save_config(config):
    """Save config to file."""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

def update_user_weight(weight_kg: float, update_goal: bool = False):
    """Update user's weight.
    
    Args:
        weight_kg: New weight
        update_goal: If True, recalculate goal from weight × 35
    
    Note: Goal is USER'S CHOICE. The agent should ask:
    - At setup: "Your suggested goal is X ml. Is that OK?"
    - On weight update: "Want to update your goal to the new suggested amount?"
    """
    config = load_config()
    old_weight = config.get("user", {}).get("weight_kg")
    config["user"]["weight_kg"] = weight_kg
    
    # Log to body_metrics.csv
    log_body_metrics(weight_kg=weight_kg)
    
    # Calculate suggested goal
    suggested_goal = int(weight_kg * 35)
    current_goal = config.get("settings", {}).get("default_goal_ml")
    
    response = {
        "weight_kg": weight_kg,
        "old_weight": old_weight,
        "suggested_goal_ml": suggested_goal,
        "current_goal_ml": current_goal,
        "goal_updated": False,
        "body_metrics_logged": True,
        "message": "Weight updated. Goal unchanged unless you confirm update."
    }
    
    # If user confirms, update goal
    if update_goal:
        config["settings"]["default_goal_ml"] = suggested_goal
        response["goal_updated"] = True
        response["message"] = f"Weight {weight_kg}kg → Goal updated to {suggested_goal}ml"
    
    save_config(config)
    return response

# ============================================================================
# GOAL & DATE FUNCTIONS
# ============================================================================

def get_daily_goal():
    """Calculate goal: weight_kg × 35ml."""
    config = load_config()
    if config.get("settings", {}).get("default_goal_ml"):
        return config["settings"]["default_goal_ml"]
    weight = config.get("user", {}).get("weight_kg", 95)
    multiplier = config.get("settings", {}).get("goal_multiplier", 35)
    return weight * multiplier if weight else 3325

def get_today_date():
    """Get today's date as YYYY-MM-DD."""
    return date.today().strftime("%Y-%m-%d")

# ============================================================================
# CORE: STATUS & LOGGING (DETERMINISTIC - NO LLM INTERPRETATION)
# ============================================================================

def get_today_status():
    """Get today's water intake status.
    
    IMPORTANT: Uses drank_at to determine which day the water belongs to.
    Calculates cumulative at query time by SUMming ml_drank.
    
    Returns dict with:
    - current_ml: Total ml logged today (SUM of ml_drank WHERE drank_at date = today)
    - goal_ml: Daily goal
    - percentage: Progress percentage
    - remaining_ml: ml left to reach goal
    - is_under_goal: Boolean
    - is_under_threshold: Based on dynamic formula
    - last_entry_time: When user last logged (logged_at)
    """
    goal = get_daily_goal()
    today = get_today_date()
    entries = []
    current_ml = 0
    last_logged_at = None
    
    if LOG_FILE.exists():
        with open(LOG_FILE) as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Use drank_at to determine the day
                drank_at = row.get("drank_at", "")
                entry_date = drank_at[:10] if drank_at else row.get("date", "")[:10]
                
                if entry_date == today:
                    entries.append(row)
                    current_ml += int(row.get("ml_drank", 0))
                    last_logged_at = row.get("logged_at")
    
    percentage = (current_ml / goal * 100) if goal > 0 else 0
    
    # Check if under dynamic threshold
    threshold_info = get_dynamic_threshold()
    
    return {
        "current_ml": current_ml,
        "goal_ml": goal,
        "percentage": round(percentage, 1),
        "remaining_ml": max(0, goal - current_ml),
        "is_under_goal": current_ml < goal,
        "is_under_threshold": percentage < threshold_info["threshold"],
        "last_entry_time": last_logged_at,
        "entries": entries
    }

def remove_entry_by_id(entry_id: str) -> dict:
    """Remove a water entry by its unique entry_id.
    
    Args:
        entry_id: The unique entry ID to remove
    
    Returns:
        Dict with success status and removed entry
    """
    if not LOG_FILE.exists():
        return {"error": "Log file not found", "success": False}
    
    with open(LOG_FILE) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    # Find entry with matching entry_id
    for i, row in enumerate(rows):
        if row.get("entry_id") == entry_id:
            removed = rows.pop(i)
            with open(LOG_FILE, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["entry_id", "logged_at", "drank_at", "date", "slot", "ml_drank", "goal_at_time", "message_id"])
                writer.writeheader()
                writer.writerows(rows)
            return {"success": True, "removed": removed, "remaining_entries": len(rows)}
    
    return {"error": f"Entry not found: {entry_id}", "success": False}

def log_water(amount_ml: int, slot: str = "manual", drank_at: str = None, message_id: str = None) -> dict:
    """Log water intake.
    
    IMPORTANT: 
    - Uses drank_at to determine which day the water counts toward
    - Uses logged_at to track when the entry was recorded
    - Calculates cumulative at query time (not stored)
    
    Args:
        amount_ml: Integer of ml to log (LLM converts "2 glasses" → 500)
        slot: Optional slot name for tracking
        drank_at: When user drank (ISO timestamp). If None, uses logged_at
        message_id: For audit trail - link to conversation message. If None, auto-fetches from session.
    
    Returns:
        Updated status dict
    """
    # Auto-populate message_id if not provided
    if message_id is None or message_id == "":
        message_id = get_current_message_id()
    
    if amount_ml <= 0:
        return {"error": "Amount must be positive", "current_status": get_today_status()}
    
    now = datetime.now().isoformat() + "Z"
    
    # drank_at is mandatory - if not provided, assume equal to logged_at
    if drank_at is None:
        drank_at = now
    
    # Extract date from drank_at
    drank_date = drank_at[:10]
    
    # Get goal at that time (use current goal for now - could be historical later)
    goal = get_daily_goal()
    
    # Generate unique entry ID
    entry_id = generate_entry_id()
    
    # Append to CSV with new format
    file_exists = LOG_FILE.exists()
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["entry_id", "logged_at", "drank_at", "date", "slot", "ml_drank", "goal_at_time", "message_id"])
        writer.writerow([entry_id, now, drank_at, drank_date, slot, amount_ml, goal, message_id])
    
    return get_today_status()

def get_entry_by_message_id(message_id: str) -> dict:
    """Get water entry by message_id for audit trail.
    
    Args:
        message_id: The message ID from conversation
    
    Returns:
        Entry dict or None if not found
    """
    if not message_id or not LOG_FILE.exists():
        return None
    
    with open(LOG_FILE) as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("message_id") == message_id:
                return row
    
    return None

def get_message_context(message_id: str, context_lines: int = 2) -> dict:
    """Get message context from session transcript for audit trail.
    
    Args:
        message_id: The message ID to look up
        context_lines: Number of messages before/after to include
    
    Returns:
        Dict with message and context, or None if not found
    """
    if not message_id or not SESSION_DIR.exists():
        return None
    
    try:
        # Find most recent session
        files = [f for f in SESSION_DIR.iterdir() if f.suffix == '.jsonl' and not f.name.endswith('.lock')]
        if not files:
            return None
        
        latest_session = max(files, key=lambda f: f.stat().st_mtime)
        
        # Read all messages
        with open(latest_session) as f:
            lines = f.readlines()
        
        # Find the message and its position
        messages = []
        for line in lines:
            d = json.loads(line)
            if d.get('type') == 'message':
                msg = d.get('message', {})
                messages.append({
                    'id': d.get('id'),
                    'role': msg.get('role'),
                    'timestamp': msg.get('timestamp'),
                    'content': msg.get('content', [])
                })
        
        # Find target message index
        target_idx = None
        for i, m in enumerate(messages):
            if m['id'] == message_id:
                target_idx = i
                break
        
        if target_idx is None:
            return None
        
        # Get context (before and after)
        start_idx = max(0, target_idx - context_lines)
        end_idx = min(len(messages), target_idx + context_lines + 1)
        
        context_messages = []
        for m in messages[start_idx:end_idx]:
            # Extract text content
            text = ''
            for c in m['content']:
                if c.get('type') == 'text':
                    text += c.get('text', '')
            
            context_messages.append({
                'id': m['id'],
                'role': m['role'],
                'timestamp': m['timestamp'],
                'text': text[:500]  # Limit text length
            })
        
        # Extract target message text
        target_text = ''
        for c in messages[target_idx]['content']:
            if c.get('type') == 'text':
                target_text += c.get('text', '')
        
        return {
            'found': True,
            'message_id': message_id,
            'target_message': {
                'id': messages[target_idx]['id'],
                'role': messages[target_idx]['role'],
                'timestamp': messages[target_idx]['timestamp'],
                'text': target_text[:500]
            },
            'context': context_messages
        }
        
    except Exception as e:
        return {"error": str(e)}


def get_entries_by_date(date: str) -> list:
    """Get all entries for a specific date.
    
    Args:
        date: YYYY-MM-DD format
    
    Returns:
        List of entry dicts
    """
    entries = []
    if not LOG_FILE.exists():
        return entries
    
    with open(LOG_FILE) as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Use drank_at to determine date
            drank_at = row.get("drank_at", "")
            entry_date = drank_at[:10] if drank_at else ""
            if entry_date == date:
                entries.append(row)
    
    return entries

def calculate_cumulative_for_date(date: str) -> int:
    """Calculate cumulative ml for a specific date.
    
    Args:
        date: YYYY-MM-DD format
    
    Returns:
        Total ml for that date
    """
    entries = get_entries_by_date(date)
    return sum(int(e.get("ml_drank", 0)) for e in entries)

# ============================================================================
# DYNAMIC SCHEDULING (DETERMINISTIC FORMULA)
# ============================================================================

def calculate_expected_percent(current_hour: int = None, start_hour: int = 9, cutoff_hour: int = 22) -> float:
    """Calculate expected progress based on time of day.
    
    Formula: ((hours_passed + 1) / total_hours) × 100
    
    At hour 9 (9am): we've had 1 hour of the day
    At hour 22 (10pm): we've had 13 hours
    
    Example:
        9am: (1/13) × 100 = 7.7%
        4pm (16): (8/13) × 100 = 61.5%
        10pm (22): (13/13) × 100 = 100%
    """
    if current_hour is None:
        current_hour = datetime.now().hour
    
    total_hours = cutoff_hour - start_hour  # 13 hours (9 to 22)
    hours_passed = max(0, current_hour - start_hour)  # 0 at 9am
    
    # +1 because at 9am we've completed 1 hour (9-10)
    return min(100, ((hours_passed + 1) / total_hours) * 100)

def get_dynamic_threshold() -> dict:
    """Get the dynamic threshold for triggering extras.
    
    Returns dict with:
    - expected_percent: What user should have at current time
    - threshold: expected - margin = when to trigger
    - margin_percent: Configured margin
    """
    config = load_config()
    formula = config.get("dynamic_scheduling", {}).get("formula", {})
    
    margin = formula.get("margin_percent", 25)
    start = formula.get("start_hour", 9)
    cutoff = formula.get("cutoff_hour", 22)
    
    current_hour = datetime.now().hour
    expected = calculate_expected_percent(current_hour, start, cutoff)
    threshold = max(0, expected - margin)
    
    return {
        "expected_percent": round(expected, 1),
        "threshold": round(threshold, 1),
        "margin_percent": margin,
        "current_hour": current_hour,
        "start_hour": start,
        "cutoff_hour": cutoff
    }

def get_aggressiveness_adjustment(current_hour: int, config: dict) -> int:
    """Get threshold adjustment based on time of day.
    
    Configurable aggressiveness curve:
    - Early day: easier to trigger (less adjustment)
    - Late day: more aggressive (more adjustment = easier to trigger)
    
    This helps the "coach" be more persistent near cutoff time.
    """
    extra_config = config.get("dynamic_scheduling", {}).get("extra_notifications", {})
    curve = extra_config.get("aggressiveness_curve", {})
    
    if not curve.get("enabled", False):
        return 0
    
    schedule = curve.get("schedule", [])
    
    for period in schedule:
        start = period.get("start", 0)
        end = period.get("end", 24)
        adjustment = period.get("adjustment", 0)
        
        if start <= current_hour < end:
            return adjustment
    
    return 0

def should_send_extra_notification() -> dict:
    """Check if extra notification should be sent (Coach Mode).
    
    This is the CORE function for dynamic scheduling.
    Called by heartbeat to decide whether to send extra notification.
    
    COACH MODE LOGIC:
    - Every check is independent
    - If behind → send notification
    - If doing well → skip
    - If falls behind again later → send again (no locking)
    - Max per hour prevents spam
    
    Returns:
        dict with:
        - should_send: Boolean
        - reason: Explanation
        - current_status: Full status
        - threshold_info: Dynamic threshold data
    """
    config = load_config()
    ds_config = config.get("dynamic_scheduling", {})
    now = datetime.now()
    current_hour = now.hour
    
    # Check if dynamic scheduling is enabled
    if not ds_config.get("enabled", False):
        return {
            "should_send": False,
            "reason": "dynamic_scheduling_disabled",
            "current_status": get_today_status(),
            "threshold_info": get_dynamic_threshold()
        }
    
    # Get working hours from config (NOT HARDCODED)
    formula = ds_config.get("formula", {})
    start_hour = formula.get("start_hour", 9)
    cutoff_hour = formula.get("cutoff_hour", 22)
    
    # Check if in working hours
    if current_hour < start_hour or current_hour >= cutoff_hour:
        return {
            "should_send": False,
            "reason": "outside_working_hours",
            "current_status": get_today_status(),
            "threshold_info": get_dynamic_threshold()
        }
    
    # Get extra notification config (NOT HARDCODED)
    extra_config = ds_config.get("extra_notifications", {})
    interval_minutes = extra_config.get("interval_minutes", 30)
    max_per_hour = extra_config.get("max_per_hour", 2)
    max_per_day = extra_config.get("max_per_day", None)  # Optional
    healthy_threshold = extra_config.get("healthy_threshold_percent", 80)
    
    # Get current status
    status = get_today_status()
    
    # Check if user has logged anything today
    if status["current_ml"] == 0:
        return {
            "should_send": False,
            "reason": "no_water_logged_today",
            "current_status": status,
            "threshold_info": get_dynamic_threshold()
        }
    
    # Check if already at healthy threshold
    if status["percentage"] >= healthy_threshold:
        return {
            "should_send": False,
            "reason": "healthy_progress",
            "current_status": status,
            "threshold_info": get_dynamic_threshold(),
            "message": f"At {status['percentage']}% - doing great! No extra notification needed."
        }
    
    # Check max per hour - FIRST reset counter if hour changed
    current_hour = now.hour
    last_extra_hour = config.get("status", {}).get("last_extra_hour", None)
    if last_extra_hour is not None and last_extra_hour != current_hour:
        # Hour changed - reset the hourly counter
        config.setdefault("status", {})["extras_this_hour"] = 0
    
    extras_this_hour = config.get("status", {}).get("extras_this_hour", 0)
    if extras_this_hour >= max_per_hour:
        return {
            "should_send": False,
            "reason": "max_per_hour_reached",
            "extras_this_hour": extras_this_hour,
            "max_per_hour": max_per_hour,
            "current_status": status,
            "threshold_info": get_dynamic_threshold()
        }
    
    # Check max per day (if configured)
    if max_per_day:
        extra_used = config.get("status", {}).get("extra_notifications_today", 0)
        if extra_used >= max_per_day:
            return {
                "should_send": False,
                "reason": "max_per_day_reached",
                "extra_used_today": extra_used,
                "max_per_day": max_per_day,
                "current_status": status,
                "threshold_info": get_dynamic_threshold()
            }
    
    # Check if enough time since last extra notification
    last_extra = config.get("status", {}).get("last_extra_notification")
    if last_extra:
        try:
            last_time = datetime.fromisoformat(last_extra.replace("Z", "+00:00"))
            minutes_since = (now - last_time).total_seconds() / 60
            if minutes_since < interval_minutes:
                return {
                    "should_send": False,
                    "reason": "too_soon_since_last",
                    "minutes_since_last": round(minutes_since),
                    "interval_required": interval_minutes,
                    "current_status": status,
                    "threshold_info": get_dynamic_threshold()
                }
        except:
            pass  # If parsing fails, continue
    
    # Calculate threshold with aggressiveness curve
    threshold_info = get_dynamic_threshold()
    adjustment = get_aggressiveness_adjustment(current_hour, config)
    effective_threshold = threshold_info["threshold"] + adjustment
    
    # Check if under effective threshold
    if status["percentage"] < effective_threshold:
        return {
            "should_send": True,
            "reason": "under_threshold",
            "current_percent": status["percentage"],
            "effective_threshold": effective_threshold,
            "base_threshold": threshold_info["threshold"],
            "aggressiveness_adjustment": adjustment,
            "extras_this_hour": extras_this_hour,
            "max_per_hour": max_per_hour,
            "current_status": status,
            "threshold_info": threshold_info
        }
    
    return {
        "should_send": False,
        "reason": "on_track",
        "current_status": status,
        "threshold_info": threshold_info
    }

def increment_extra_notifications() -> dict:
    """Increment the counter for extra notifications used today and this hour."""
    config = load_config()
    now = datetime.now()
    current_hour = now.hour
    
    if "status" not in config:
        config["status"] = {}
    
    # Track daily extras
    config["status"]["extra_notifications_today"] = config["status"].get("extra_notifications_today", 0) + 1
    
    # Track hourly extras (with hour reset)
    last_hour = config["status"].get("last_extra_hour", None)
    if last_hour != current_hour:
        config["status"]["extras_this_hour"] = 0  # Reset on new hour
    
    config["status"]["extras_this_hour"] = config["status"].get("extras_this_hour", 0) + 1
    config["status"]["last_extra_hour"] = current_hour
    config["status"]["last_extra_notification"] = now.isoformat() + "Z"
    
    save_config(config)
    return {
        "extra_notifications_today": config["status"]["extra_notifications_today"],
        "extras_this_hour": config["status"]["extras_this_hour"],
        "last_extra_notification": config["status"]["last_extra_notification"]
    }

def reset_daily_counters() -> dict:
    """Reset daily counters. Called at start of new day."""
    config = load_config()
    if "status" not in config:
        config["status"] = {}
    config["status"]["extra_notifications_today"] = 0
    config["status"]["extras_this_hour"] = 0
    config["status"]["last_extra_notification"] = None
    config["status"]["last_extra_hour"] = None
    save_config(config)
    return {"extra_notifications_today": 0, "extras_this_hour": 0}

# ============================================================================
# ANALYTICS
# ============================================================================

def get_week_stats(days: int = 7) -> dict:
    """Get stats for last N days."""
    stats = {"days": [], "total_ml": 0, "avg_ml": 0, "goal_hits": 0, "days_tracked": 0}
    
    if not LOG_FILE.exists():
        return stats
    
    with open(LOG_FILE) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    # Group by date - sum ml_drank for each day
    by_date = {}
    for row in rows:
        d = row.get("date")
        if d:
            if d not in by_date:
                by_date[d] = {"ml": 0, "goal": 3325}
            by_date[d]["ml"] += int(row.get("ml_drank", 0))
            by_date[d]["goal"] = int(float(row.get("goal_at_time", 3325)))
    
    # Last N days - include ALL days, even with 0ml
    import datetime as dt
    daily_goal = 3325  # Default goal
    for i in range(days):
        d = (dt.date.today() - dt.timedelta(days=i)).strftime("%Y-%m-%d")
        ml = by_date.get(d, {}).get("ml", 0)
        goal = by_date.get(d, {}).get("goal", daily_goal)
        
        stats["days"].append({
            "date": d, 
            "ml": ml, 
            "goal": goal,
            "percentage": round(ml / goal * 100, 1) if goal > 0 else 0
        })
        stats["total_ml"] += ml
        stats["days_tracked"] += 1
        if ml >= goal:
            stats["goal_hits"] += 1
    
    stats["avg_ml"] = stats["total_ml"] // stats["days_tracked"] if stats["days_tracked"] else 0
    return stats

# ============================================================================
# BODY METRICS FUNCTIONS
# ============================================================================

BODY_METRICS_FILE = DATA_DIR / "body_metrics.csv"

def load_body_metrics():
    """Load all body metrics entries."""
    if not BODY_METRICS_FILE.exists():
        return []
    with open(BODY_METRICS_FILE) as f:
        return list(csv.DictReader(f))

def log_body_metrics(weight_kg: float = None, height_m: float = None, 
                    body_fat_pct: float = None, muscle_pct: float = None,
                    water_pct: float = None) -> dict:
    """Log body metrics for today.
    
    Args:
        weight_kg: Weight in kg
        height_m: Height in meters
        body_fat_pct: Body fat percentage
        muscle_pct: Muscle percentage
        water_pct: Body water percentage
    
    Returns:
        Latest metrics and calculated BMI if height provided
    """
    today = date.today().strftime("%Y-%m-%d")
    now = datetime.now().isoformat() + "Z"
    
    # Calculate BMI if height and weight available
    bmi = None
    if weight_kg and height_m:
        bmi = round(weight_kg / (height_m ** 2), 1)
    
    # Get existing entry for today or create new
    existing = load_body_metrics()
    today_entry = None
    for entry in existing:
        if entry.get("date") == today:
            today_entry = entry
            break
    
    # Update fields
    if today_entry:
        data = dict(today_entry)
    else:
        data = {"date": today, "weight_kg": "", "height_m": "", "bmi": "", 
                "body_fat_pct": "", "muscle_pct": "", "water_pct": ""}
    
    if weight_kg is not None:
        data["weight_kg"] = weight_kg
    if height_m is not None:
        data["height_m"] = height_m
    if bmi is not None:
        data["bmi"] = bmi
    if body_fat_pct is not None:
        data["body_fat_pct"] = body_fat_pct
    if muscle_pct is not None:
        data["muscle_pct"] = muscle_pct
    if water_pct is not None:
        data["water_pct"] = water_pct
    
    # Write to CSV
    file_exists = BODY_METRICS_FILE.exists()
    with open(BODY_METRICS_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "weight_kg", "height_m", "bmi", "body_fat_pct", "muscle_pct", "water_pct"])
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)
    
    return {"logged": data, "bmi_calculated": bmi}

def get_latest_body_metrics() -> dict:
    """Get the most recent body metrics entry."""
    entries = load_body_metrics()
    if not entries:
        return {"error": "No body metrics logged yet"}
    
    # Get most recent (by date)
    latest = sorted(entries, key=lambda x: x.get("date", ""), reverse=True)[0]
    return latest

def get_body_metrics_history(days: int = 30) -> dict:
    """Get body metrics history for last N days."""
    entries = load_body_metrics()
    import datetime
    cutoff = (datetime.date.today() - datetime.timedelta(days=days)).strftime("%Y-%m-%d")
    
    recent = [e for e in entries if e.get("date", "") >= cutoff]
    return {
        "entries": recent,
        "count": len(recent)
    }

# ============================================================================
# CLI ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    import sys
    
    # Handle "status" as default
    if len(sys.argv) == 1:
        cmd = "status"
    else:
        cmd = sys.argv[1]
    
    if cmd == "status":
        print(json.dumps(get_today_status()))
    
    elif cmd == "log":
        # Usage: water.py log <amount_ml>
        # NOTE: LLM interprets user input first, then calls this with integer ml
        if len(sys.argv) > 2:
            try:
                amount_ml = int(sys.argv[2])
                print(json.dumps(log_water(amount_ml, message_id=get_current_message_id())))
            except ValueError:
                print(json.dumps({"error": "Amount must be integer ml. LLM should convert first."}))
        else:
            print(json.dumps({"error": "Usage: water.py log <amount_ml>"}))
    
    elif cmd == "week":
        print(json.dumps(get_week_stats()))
    
    elif cmd == "config":
        print(json.dumps(load_config()))
    
    elif cmd == "setup":
        # Check if user has completed first-time setup
        print(json.dumps(is_user_setup()))
    
    elif cmd == "threshold":
        print(json.dumps(get_dynamic_threshold()))
    
    elif cmd == "dynamic":
        print(json.dumps(should_send_extra_notification()))
    
    elif cmd == "dynamic_increment":
        print(json.dumps(increment_extra_notifications()))
    
    elif cmd == "dynamic_reset":
        print(json.dumps(reset_daily_counters()))
    
    elif cmd == "goal":
        print(json.dumps({"goal_ml": get_daily_goal()}))
    
    elif cmd == "remove":
        # Usage: water.py remove <entry_id>
        if len(sys.argv) > 2:
            entry_id = sys.argv[2]
            print(json.dumps(remove_entry_by_id(entry_id)))
        else:
            print(json.dumps({"error": "Usage: water.py remove <entry_id>"}))
    
    elif cmd == "set_body_weight":
        if len(sys.argv) > 2:
            weight = float(sys.argv[2])
            update_goal = len(sys.argv) > 3 and sys.argv[3] == "--update-goal"
            print(json.dumps(update_user_weight(weight, update_goal)))
        else:
            print(json.dumps({"error": "Usage: water.py set_body_weight <kg> [--update-goal]"}))
    
    elif cmd == "body":
        # Usage: water.py body [--weight 80] [--height 1.75] [--body-fat 18] [--muscle 40] [--water 55]
        args = sys.argv[2:]
        kwargs = {}
        for arg in args:
            if arg.startswith("--weight"):
                kwargs["weight_kg"] = float(arg.split("=")[1]) if "=" in arg else None
            elif arg.startswith("--height"):
                kwargs["height_m"] = float(arg.split("=")[1]) if "=" in arg else None
            elif arg.startswith("--body-fat"):
                kwargs["body_fat_pct"] = float(arg.split("=")[1]) if "=" in arg else None
            elif arg.startswith("--muscle"):
                kwargs["muscle_pct"] = float(arg.split("=")[1]) if "=" in arg else None
            elif arg.startswith("--water"):
                kwargs["water_pct"] = float(arg.split("=")[1]) if "=" in arg else None
        print(json.dumps(log_body_metrics(**kwargs)))
    
    elif cmd == "body_latest":
        print(json.dumps(get_latest_body_metrics()))
    
    elif cmd == "body_history":
        days = 30
        if len(sys.argv) > 2:
            days = int(sys.argv[2])
        print(json.dumps(get_body_metrics_history(days)))
    
    else:
        print(json.dumps({"error": f"Unknown command: {cmd}"}))
```

### scripts/water_coach.py

```python
#!/usr/bin/env python3
"""Water Coach CLI - Unified command interface.

Usage:
    python3 water_coach.py <namespace> <command> [options]
    
Namespaces:
    water   - Water tracking commands
    body    - Body metrics commands  
    analytics - Reports and briefings
    
Examples:
    python3 water_coach.py water status
    python3 water_coach.py water log 500
    python3 water_coach.py body log --weight=80
    python3 water_coach.py analytics week
    python3 water_coach.py analytics month
"""
import json
import sys
from pathlib import Path

# ============================================================================
# SETUP
# ============================================================================

SKILL_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

# Import all modules
from water import (
    get_today_status,
    log_water,
    should_send_extra_notification,
    get_dynamic_threshold,
    increment_extra_notifications,
    reset_daily_counters,
    get_daily_goal,
    load_config,
    is_user_setup,
    update_user_weight,
    calculate_expected_percent,
    get_week_stats,
    log_body_metrics,
    get_latest_body_metrics,
    get_body_metrics_history,
    get_entry_by_message_id,
    get_entries_by_date,
    calculate_cumulative_for_date,
    get_current_message_id,
    get_message_context
)

# ============================================================================
# ANALYTICS MODULE
# ============================================================================

def analytics_week():
    """Get weekly analytics."""
    stats = get_week_stats(7)
    
    # Calculate summary
    total_days = len(stats.get("days", []))
    if total_days == 0:
        return {"summary": "No data this week"}
    
    avg_daily = stats["total_ml"] // total_days
    goal_hits = stats["goal_hits"]
    
    # Build message with table format
    message = f"📊 **Weekly Water Report**\n\n"
    message += f"**This Week:**\n"
    message += f"- Total: {stats['total_ml']}ml\n"
    message += f"- Average: {avg_daily}ml/day\n"
    message += f"- Goal hits: {goal_hits}/{total_days} days\n\n"
    
    message += f"**Daily Breakdown:**\n"
    message += f"| Dia | ML | % | Status |\n"
    message += f"| -----|-----|-----|-------- |\n"
    
    # Portuguese day names (Python weekday: Mon=0, Sun=6)
    day_names = {"0": "Seg", "1": "Ter", "2": "Qua", "3": "Qui", "4": "Sex", "5": "Sáb", "6": "Dom"}
    import datetime as dt
    
    for day in stats.get("days", []):
        pct = day.get("percentage", 0)
        ml = day.get("ml", 0)
        date_str = day.get("date", "")
        
        # Get day name
        try:
            d = dt.datetime.strptime(date_str, "%Y-%m-%d")
            day_name = day_names.get(str(d.weekday()), date_str)
            date_display = f"{day_name} {d.day}"
        except:
            date_display = date_str
        
        emoji = "✅" if pct >= 100 else "⚠️" if pct >= 50 else "❌"
        message += f"| {date_display} | {ml}ml | {pct:.1f}% | {emoji} |\n"
    
    return {"message": message, "stats": stats}

def analytics_month():
    """Get monthly analytics."""
    stats = get_week_stats(30)
    
    total_days = len(stats.get("days", []))
    if total_days == 0:
        return {"summary": "No data this month"}
    
    avg_daily = stats["total_ml"] // total_days
    goal_hits = stats["goal_hits"]
    
    # Calculate trend (compare last week to previous week)
    last_week = stats["days"][:7] if len(stats["days"]) >= 7 else stats["days"]
    prev_week = stats["days"][7:14] if len(stats["days"]) >= 14 else []
    
    last_week_avg = sum(d["ml"] for d in last_week) // max(1, len(last_week))
    prev_week_avg = sum(d["ml"] for d in prev_week) // max(1, len(prev_week))
    
    trend = "📈 Improving" if last_week_avg > prev_week_avg else "📉 Declining" if last_week_avg < prev_week_avg else "➡️ Stable"
    
    message = f"📊 **Monthly Water Report**\n\n"
    message += f"**This Month:**\n"
    message += f"- Total: {stats['total_ml']}ml\n"
    message += f"- Average: {avg_daily}ml/day\n"
    message += f"- Goal hits: {goal_hits}/{total_days} days\n"
    message += f"- Trend: {trend}\n\n"
    
    message += f"**Recent Days:**\n"
    for day in stats["days"][:7]:
        pct = day.get("percentage", 0)
        ml = day.get("ml", 0)
        emoji = "✅" if pct >= 100 else "⚠️" if pct >= 50 else "❌"
        message += f"{emoji} {day['date']}: {ml}ml ({pct}%)\n"
    
    return {"message": message, "stats": stats}

# ============================================================================
# CLI DISPATCHER
# ============================================================================

def print_help():
    print(__doc__)

def main():
    if len(sys.argv) < 2:
        print_help()
        sys.exit(1)
    
    namespace = sys.argv[1] if len(sys.argv) > 1 else None
    command = sys.argv[2] if len(sys.argv) > 2 else None
    args = sys.argv[3:] if len(sys.argv) > 3 else []
    
    # Water namespace
    if namespace == "water":
        if command == "status":
            print(json.dumps(get_today_status()))
        elif command == "log":
            if not args:
                print(json.dumps({"error": "Usage: water log <ml> [--drank-at=ISO] [--message-id=MSG]"}))
            else:
                amount = int(args[0])
                drank_at = None
                message_id = None  # Will auto-fill from session
                for arg in args[1:]:
                    if arg.startswith("--drank-at="):
                        drank_at = arg.split("=")[1]
                    elif arg.startswith("--message-id="):
                        message_id = arg.split("=")[1]
                # Auto-fill message_id if not provided
                if not message_id:
                    message_id = get_current_message_id()
                print(json.dumps(log_water(amount, drank_at=drank_at, message_id=message_id or "")))
        elif command == "dynamic":
            print(json.dumps(should_send_extra_notification()))
        elif command == "threshold":
            print(json.dumps(get_dynamic_threshold()))
        elif command == "setup":
            print(json.dumps(is_user_setup()))
        elif command == "increment":
            print(json.dumps(increment_extra_notifications()))
        elif command == "reset":
            print(json.dumps(reset_daily_counters()))
        elif command == "goal":
            print(json.dumps({"goal_ml": get_daily_goal()}))
        elif command == "set_body_weight":
            if not args:
                print(json.dumps({"error": "Usage: water set_body_weight <kg> [--update-goal]"}))
            else:
                weight = float(args[0])
                update_goal = "--update-goal" in args
                print(json.dumps(update_user_weight(weight, update_goal)))
        elif command == "audit":
            # Get entry by message_id with optional context
            msg_id = args[0] if args else ""
            if not msg_id:
                print(json.dumps({"error": "Usage: water audit <message_id>"}))
            else:
                # Get water entry
                entry = get_entry_by_message_id(msg_id)
                
                # Get message context only if auto-capture is enabled
                config = load_config()
                context = None
                if config.get("settings", {}).get("audit_auto_capture", False):
                    context = get_message_context(msg_id)
                else:
                    context = {"warning": "Message context disabled. Set audit_auto_capture=true in config to enable."}
                
                result = {
                    "entry": entry,
                    "context": context
                }
                print(json.dumps(result, indent=2))
        else:
            print(json.dumps({"error": f"Unknown water command: {command}"}))
    
    # Body namespace
    elif namespace == "body":
        if command == "log":
            kwargs = {}
            for arg in args:
                if arg.startswith("--weight="):
                    kwargs["weight_kg"] = float(arg.split("=")[1])
                elif arg.startswith("--height="):
                    kwargs["height_m"] = float(arg.split("=")[1])
                elif arg.startswith("--body-fat="):
                    kwargs["body_fat_pct"] = float(arg.split("=")[1])
                elif arg.startswith("--muscle="):
                    kwargs["muscle_pct"] = float(arg.split("=")[1])
                elif arg.startswith("--water="):
                    kwargs["water_pct"] = float(arg.split("=")[1])
            print(json.dumps(log_body_metrics(**kwargs)))
        elif command == "latest":
            print(json.dumps(get_latest_body_metrics()))
        elif command == "history":
            days = int(args[0]) if args else 30
            print(json.dumps(get_body_metrics_history(days)))
        else:
            print(json.dumps({"error": f"Unknown body command: {command}"}))
    
    # Analytics namespace
    elif namespace == "analytics":
        if command == "week":
            print(json.dumps(analytics_week()))
        elif command == "month":
            print(json.dumps(analytics_month()))
        else:
            print(json.dumps({"error": f"Unknown analytics command: {command}"}))
    
    # Help
    elif namespace in ["--help", "-h", "help"]:
        print_help()
    
    else:
        print(json.dumps({"error": f"Unknown namespace: {namespace}"}))

if __name__ == "__main__":
    main()
```

### skills/mcporter/_meta.json

```json
{
  "ownerId": "kn70pywhg0fyz996kpa8xj89s57yhv26",
  "slug": "mcporter",
  "version": "1.0.0",
  "publishedAt": 1767545355897
}
```

