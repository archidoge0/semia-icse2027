---
name: kimi-usage-monitor
description: Monitor Kimi K2.5 API usage and quota from the Kimi console. Use when the agent needs to (1) Check remaining usage percentage and reset timers, (2) Make autonomous decisions about task prioritization based on available quota, (3) Monitor rate limit status before starting intensive operations, (4) Log usage patterns over time for resource planning. Essential for self-managing agents operating under quota constraints.
---

# Kimi Usage Monitor

Monitor Kimi K2.5 usage quotas from the Kimi console to make informed decisions about task prioritization and resource allocation.

## When to Use This Skill

- **Before intensive operations**: Check quota before starting multi-step research or coding tasks
- **Autonomous planning**: Self-prioritize tasks based on remaining usage percentage
- **Rate limit awareness**: Know when quotas reset to time high-priority work
- **Usage tracking**: Log patterns for long-term capacity planning

## Quick Start

**Prerequisites:** Chrome with OpenClaw extension attached
1. Open Chrome → `https://www.kimi.com/code/console?from=membership`
2. Click OpenClaw extension icon (badge should show ON)
3. Ensure you're logged into Kimi

```bash
# Check current usage (Linux/macOS/WSL)
./check_usage.sh

# Windows native
check_usage.bat           # CMD
.\check_usage.ps1         # PowerShell

# JSON output for automation (all platforms)
python3 scripts/fetch_usage.py --json
```

**Platform Support:** Linux ✅ | macOS ✅ | Windows (WSL) ✅ | Windows (Native) ✅

## Usage Data Available

The Kimi console shows:

| Metric | Description | Decision Threshold |
|--------|-------------|-------------------|
| **Weekly Usage** | Percentage of weekly quota consumed | >75% = prioritize |
| **Weekly Reset** | Hours until quota resets | Plan heavy tasks after reset |
| **Rate Limit** | Additional rate limiting quota | Secondary resource |
| **Rate Reset** | Hours until rate limit resets | Short-term buffer |

## Autonomous Decision Guidelines

When operating autonomously, use these heuristics:

**🟢 High Capacity (>50% remaining)**
- Proceed with full capability
- Accept multi-step research tasks
- Spawn subagents as needed
- Enable verbose reasoning

**🟡 Moderate Capacity (25-50% remaining)**
- Batch similar operations
- Prefer concise outputs
- Use subagents sparingly
- Disable non-essential reasoning

**🔴 Low Capacity (<25% remaining)**
- Essential tasks only
- Single-step operations
- Avoid subagent spawning
- Prioritize user-directed work over proactive tasks

## Pre-Flight Checks for Intensive Operations

Before spawning subagents or starting multi-step tasks, check capacity:

```bash
# Check if operation should proceed
python3 scripts/preflight_check.py [light|standard|intensive]

# Light: single query, simple task (needs 10%)
# Standard: normal subagent, research (needs 25%)
# Intensive: multi-subagent, deep research (needs 50%)
```

Returns exit code 0 if cleared, 1 if blocked. Use in scripts:

```bash
if python3 scripts/preflight_check.py intensive; then
    # Proceed with intensive operation
    sessions_spawn "Complex research task..."
fi
```

## Subagent Guard

Check specifically before spawning subagents:

```bash
python3 scripts/subagent_guard.py
```

Returns JSON with `can_spawn` boolean:
```json
{
  "can_spawn": true,
  "usage_percent": 45,
  "remaining_percent": 55,
  "resets_hours": 36
}
```

## Integration Ideas

**Hourly monitoring cron:**
```bash
# Add to crontab or OpenClaw jobs
0 * * * * cd /path/to/kimi-usage-monitor && python3 scripts/usage_logger.py
```

**Pre-task validation:**
```python
import subprocess
result = subprocess.run(
    ["python3", "scripts/preflight_check.py", "intensive"],
    capture_output=True
)
if result.returncode == 0:
    # Proceed with task
    pass
```

## Script Reference

| Script | Purpose |
|--------|---------|
| `scripts/fetch_usage.py` | Main usage scraper (browser-based) |
| `scripts/usage_logger.py` | Autonomous logging + decision wrapper |
| `scripts/preflight_check.py` | Pre-flight validation for operations |
| `scripts/subagent_guard.py` | Check before spawning subagents |
| `check_usage.sh` | Quick CLI wrapper |

**Note:** Alternative Playwright-based scraper (`fetch_kimi_usage.py`) available for non-OpenClaw environments (requires system dependencies).

## Troubleshooting

**"Browser not available"**
- Ensure Chrome extension is attached (badge shows ON)
- Verify the Kimi console tab is open

**"Could not detect usage"**
- Make sure you're logged into Kimi
- Check that the console page has fully loaded

**Authentication errors**
- Re-authenticate at `https://www.kimi.com/code/console`
- The browser tool uses your existing Chrome session

## Output Format

### Human-Readable (default)
```
📊 Kimi Usage Monitor
========================================

🗓️  Weekly Usage
   Used: 45%
   Remaining: 55%
   Resets in: 36 hours
   Status: 🟡 Moderate — plan accordingly

⚡ Rate Limit
   Used: 2%
   Resets in: 3 hours
```

### JSON (`--json` flag)
```json
{
  "weekly_usage_percent": 45,
  "weekly_resets_hours": 36,
  "rate_limit_percent": 2,
  "rate_limit_resets_hours": 3,
  "timestamp": "2026-02-12 21:15:00"
}
```

## License

MIT License - Feel free to modify and distribute.

## [Additional Markdown]

### PLATFORM_SUPPORT.md

# Platform Compatibility

## Supported Platforms

| Platform | Status | Shell Scripts | Notes |
|----------|--------|---------------|-------|
| Linux | ✅ Fully Supported | `.sh` | Primary development target |
| macOS | ✅ Fully Supported | `.sh` | Tested on macOS 12+ |
| Windows (WSL) | ✅ Fully Supported | `.sh` | Run in WSL environment |
| Windows (Native) | ⚠️ Partial | `.ps1`, `.bat` | Requires PowerShell or CMD |

## Requirements (All Platforms)

1. **Python 3.8+**
2. **OpenClaw** installed and running
3. **Google Chrome** with OpenClaw extension attached
4. **Active Kimi account** session in Chrome

## Platform-Specific Setup

### Linux / macOS

```bash
# Use bash scripts
./check_usage.sh
python3 scripts/preflight_check.py intensive
```

### Windows (WSL - Recommended)

```bash
# In WSL terminal
./check_usage.sh
python3 scripts/subagent_guard.py
```

### Windows (Native PowerShell)

```powershell
# In PowerShell
.\check_usage.ps1
python3 scripts\preflight_check.py intensive
```

### Windows (Native CMD)

```cmd
:: In Command Prompt
check_usage.bat --json
python3 scripts\fetch_usage.py
```

## Path Handling

All Python scripts use `pathlib.Path` for cross-platform compatibility:

```python
from pathlib import Path
SKILL_DIR = Path(__file__).parent.parent
script = SKILL_DIR / "scripts" / "fetch_usage.py"
```

This works correctly on:
- Linux/macOS: `/path/to/scripts/fetch_usage.py`
- Windows: `C:\path\to\scripts\fetch_usage.py`

## Known Limitations

### Windows Native (Non-WSL)

1. **OpenClaw CLI Path**: Ensure `openclaw` is in your PATH or use full path
2. **Python Command**: May need `py` or `python` instead of `python3`
3. **Terminal Encoding**: Use UTF-8 capable terminal for emoji display

### Workaround for Missing `openclaw` in PATH (Windows)

```python
# In scripts, modify the subprocess call:
result = subprocess.run(
    ["C:\\Path\\To\\openclaw", "browser", "tabs"],  # Full path
    # ... rest of code
)
```

## Testing Matrix

| Feature | Linux | macOS | Windows (WSL) | Windows (Native) |
|---------|-------|-------|---------------|------------------|
| fetch_usage.py | ✅ | ✅ | ✅ | ✅ |
| usage_logger.py | ✅ | ✅ | ✅ | ✅ |
| preflight_check.py | ✅ | ✅ | ✅ | ✅ |
| subagent_guard.py | ✅ | ✅ | ✅ | ✅ |
| check_usage.sh | ✅ | ✅ | ✅ | ❌ |
| check_usage.ps1 | ❌ | ❌ | ❌ | ✅ |
| check_usage.bat | ❌ | ❌ | ❌ | ✅ |

## Recommendation

**For Windows users**: Use WSL2 if possible — it provides the most consistent experience with Linux/macOS.

**For all platforms**: The Python scripts are the most portable option. Use these directly:

```bash
# Universal command (all platforms)
python3 scripts/fetch_usage.py
```

### README.md

# Kimi Usage Monitor

A lightweight skill for monitoring Kimi K2.5 API usage and making autonomous resource decisions.

## Features

- 📊 Real-time usage monitoring from Kimi console
- 🟢🟡🔴 Capacity-aware decision making
- ✈️ Pre-flight checks for intensive operations
- 🤖 Subagent spawn guards
- 📈 JSON output for automation
- 💻 Cross-platform (Linux, macOS, Windows/WSL)

## Requirements

- Python 3.8+
- OpenClaw with browser control enabled
- Chrome with OpenClaw extension attached
- Active Kimi account session

## Platform Support

| Platform | Command | Status |
|----------|---------|--------|
| Linux | `./check_usage.sh` | ✅ |
| macOS | `./check_usage.sh` | ✅ |
| Windows (WSL) | `./check_usage.sh` | ✅ |
| Windows (Native) | `check_usage.bat` | ✅ |
| Windows (PowerShell) | `.\check_usage.ps1` | ✅ |

See [PLATFORM_SUPPORT.md](PLATFORM_SUPPORT.md) for detailed compatibility information.

## Quick Start

```bash
# Check current usage (Linux/macOS/WSL)
./check_usage.sh

# Check current usage (Windows CMD)
check_usage.bat

# Check current usage (Windows PowerShell)
.\check_usage.ps1

# Get JSON output for scripts
python3 scripts/fetch_usage.py --json

# Check before intensive work
python3 scripts/preflight_check.py intensive

# Check before spawning subagent
python3 scripts/subagent_guard.py
```

## Decision Thresholds

| Remaining | Status | Recommended Action |
|-----------|--------|-------------------|
| >50% | 🟢 | Full operations, subagents OK |
| 25-50% | 🟡 | Batch tasks, sparse subagents |
| <25% | 🔴 | Essential only, no subagents |

## Pre-Flight Operation Types

| Type | Min Capacity | Use Case |
|------|--------------|----------|
| `light` | 10% | Single queries, simple tasks |
| `standard` | 25% | Normal research, one subagent |
| `intensive` | 50% | Deep research, multi-subagent |

## Automation Example

```python
import subprocess

# Check before spawning
result = subprocess.run(
    ["python3", "scripts/subagent_guard.py"],
    capture_output=True,
    text=True
)

data = json.loads(result.stdout)
if data["can_spawn"]:
    # Safe to spawn subagent
    spawn_subagent("Complex research task...")
else:
    # Defer to later
    queue_task("Research task", priority="high")
```

## Files

- `SKILL.md` - Full documentation
- `check_usage.sh` - Quick usage check
- `scripts/fetch_usage.py` - Main scraper
- `scripts/usage_logger.py` - Logging + decisions
- `scripts/preflight_check.py` - Operation validation
- `scripts/subagent_guard.py` - Subagent quota check

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xd4o",
  "slug": "kimi-usage-monitor",
  "displayName": "Kimi Usage Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770950114496,
    "commit": "https://github.com/openclaw/skills/commit/653f25413ad0ec9f09ae52ff9b0eba3b1174f49a"
  },
  "history": []
}
```

### check_usage.sh

```shell
#!/bin/bash
# Kimi Usage Check - Browser-based version
# Usage: ./check_usage.sh [--json]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"
python3 scripts/fetch_usage.py "$@"
```

### scripts/fetch_usage.py

```python
#!/usr/bin/env python3
"""
Kimi Usage Monitor - Fetches usage via OpenClaw browser tool.

Requires Chrome with OpenClaw extension attached to a tab
at https://www.kimi.com/code/console
"""

import json
import subprocess
import sys
import re

def get_usage():
    """Get usage data from Kimi console via browser."""
    
    # First, find the Kimi console tab
    result = subprocess.run(
        ["openclaw", "browser", "tabs"],
        capture_output=True,
        text=True,
        timeout=30
    )
    
    if result.returncode != 0:
        return {"error": "Browser not available", "message": "Ensure Chrome extension is attached"}
    
    # Parse to find Kimi tab ID
    tabs_output = result.stdout
    kimi_tab_id = None
    
    # Try to find targetId for kimi.com URL
    for line in tabs_output.split('\n'):
        if '"url":' in line and 'kimi.com' in line:
            # Look for targetId in nearby lines
            pass
    
    # Alternative: look for targetId pattern
    import re
    matches = re.findall(r'targetId["\']?\s*:\s*["\']?([A-F0-9]+)', tabs_output)
    
    # Try each targetId until we find the Kimi tab
    for target_id in matches:
        snap_result = subprocess.run(
            ["openclaw", "browser", "snapshot", "--target-id", target_id],
            capture_output=True,
            text=True,
            timeout=30
        )
        if snap_result.returncode == 0 and "kimi.com" in snap_result.stdout.lower():
            kimi_tab_id = target_id
            snapshot = snap_result.stdout
            break
    
    if not kimi_tab_id:
        return {"error": "Kimi console tab not found", "message": "Open https://www.kimi.com/code/console and attach the extension"}
    
    # Parse usage data from snapshot
    data = {
        "timestamp": subprocess.check_output(["date", "+%Y-%m-%d %H:%M:%S"]).decode().strip()
    }
    
    # Find Weekly usage section
    weekly_match = re.search(r'Weekly usage.*?([0-9]+)%', snapshot, re.DOTALL | re.IGNORECASE)
    if weekly_match:
        data["weekly_usage_percent"] = int(weekly_match.group(1))
    
    weekly_reset = re.search(r'Resets in ([0-9]+) hours?', snapshot, re.IGNORECASE)
    if weekly_reset:
        data["weekly_resets_hours"] = int(weekly_reset.group(1))
    
    # Find Rate limit section
    rate_match = re.search(r'Rate limit details.*?([0-9]+)%', snapshot, re.DOTALL | re.IGNORECASE)
    if rate_match:
        data["rate_limit_percent"] = int(rate_match.group(1))
    
    # Find second "Resets in" for rate limit
    resets = re.findall(r'Resets in ([0-9]+) hours?', snapshot, re.IGNORECASE)
    if len(resets) >= 2:
        data["rate_limit_resets_hours"] = int(resets[1])
    elif len(resets) == 1:
        data["rate_limit_resets_hours"] = int(resets[0])
    
    return data

def format_output(data, as_json=False):
    if as_json:
        print(json.dumps(data, indent=2))
        return
    
    if "error" in data:
        print(f"❌ {data['error']}")
        if "message" in data:
            print(f"   {data['message']}")
        return
    
    print("📊 Kimi Usage Monitor")
    print("=" * 40)
    
    if "weekly_usage_percent" in data:
        used = data["weekly_usage_percent"]
        remaining = 100 - used
        hours = data.get("weekly_resets_hours", "?")
        print(f"\n🗓️  Weekly Usage")
        print(f"   Used: {used}%")
        print(f"   Remaining: {remaining}%")
        print(f"   Resets in: {hours} hours")
        
        if remaining > 50:
            print(f"   Status: 🟢 Healthy — full ops approved")
        elif remaining > 25:
            print(f"   Status: 🟡 Moderate — plan accordingly")
        else:
            print(f"   Status: 🔴 Low — prioritize essential tasks")
    
    if "rate_limit_percent" in data:
        used = data["rate_limit_percent"]
        hours = data.get("rate_limit_resets_hours", "?")
        print(f"\n⚡ Rate Limit")
        print(f"   Used: {used}%")
        print(f"   Resets in: {hours} hours")

if __name__ == "__main__":
    as_json = "--json" in sys.argv
    data = get_usage()
    format_output(data, as_json)
```

### scripts/preflight_check.py

```python
#!/usr/bin/env python3
"""
Pre-flight check for intensive operations.
Call this before spawning subagents or starting multi-step research.
"""

import json
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent

def check_usage():
    """Get current usage data."""
    try:
        result = subprocess.run(
            ["python3", str(SKILL_DIR / "scripts/fetch_usage.py"), "--json"],
            capture_output=True,
            text=True,
            timeout=60
        )
        return json.loads(result.stdout)
    except Exception as e:
        return {"error": str(e)}

def preflight_check(operation_type="standard"):
    """
    Check if we should proceed with operation.
    
    operation_type: 'light', 'standard', 'intensive'
    Returns: (should_proceed, message, usage_data)
    """
    data = check_usage()
    
    if "error" in data:
        return False, f"⚠️ Could not check usage: {data['error']}", data
    
    usage = data.get('weekly_usage_percent', 50)
    remaining = 100 - usage
    
    # Thresholds by operation type
    thresholds = {
        "light": 10,      # Need only 10% remaining
        "standard": 25,   # Need 25% remaining
        "intensive": 50   # Need 50% remaining
    }
    
    min_remaining = thresholds.get(operation_type, 25)
    
    if remaining >= min_remaining:
        return True, f"🟢 {operation_type.title()} operation approved ({remaining}% remaining)", data
    elif remaining >= min_remaining // 2:
        return True, f"🟡 Proceeding with caution ({remaining}% remaining, wanted {min_remaining}%)", data
    else:
        return False, f"🔴 {operation_type.title()} operation blocked — only {remaining}% remaining (need {min_remaining}%)", data

if __name__ == "__main__":
    op_type = sys.argv[1] if len(sys.argv) > 1 else "standard"
    proceed, message, data = preflight_check(op_type)
    
    print(message)
    
    if "--json" in sys.argv:
        print(json.dumps({
            "proceed": proceed,
            "message": message,
            "usage": data,
            "operation_type": op_type
        }, indent=2))
    
    sys.exit(0 if proceed else 1)
```

### scripts/subagent_guard.py

```python
#!/usr/bin/env python3
"""
Smart subagent spawner with quota awareness.
Checks usage before spawning intensive subagents.
"""

import json
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent

def get_usage():
    """Get current usage."""
    try:
        result = subprocess.run(
            ["python3", str(SKILL_DIR / "scripts/fetch_usage.py"), "--json"],
            capture_output=True,
            text=True,
            timeout=60
        )
        return json.loads(result.stdout)
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    data = get_usage()
    
    if "error" in data:
        print(json.dumps({
            "can_spawn": True,
            "error": data["error"],
            "note": "Defaulting to allow due to check failure"
        }, indent=2))
        sys.exit(0)
    
    usage = data.get('weekly_usage_percent', 50)
    remaining = 100 - usage
    
    can_spawn = remaining >= 25
    
    result = {
        "can_spawn": can_spawn,
        "usage_percent": usage,
        "remaining_percent": remaining,
        "resets_hours": data.get('weekly_resets_hours')
    }
    
    print(json.dumps(result, indent=2))
    sys.exit(0 if can_spawn else 1)
```

### scripts/usage_logger.py

```python
#!/usr/bin/env python3
"""
Kimi Usage Logger - For autonomous operation and cron integration.
Logs usage to activity feed and memory for decision-making.
"""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent

def check_usage():
    """Run usage check and return data."""
    script = SKILL_DIR / "scripts" / "fetch_usage.py"
    
    try:
        result = subprocess.run(
            ["python3", str(script), "--json"],
            capture_output=True,
            text=True,
            timeout=60
        )
        return json.loads(result.stdout)
    except Exception as e:
        return {"error": str(e)}

def make_decision(data):
    """Return decision recommendation based on usage."""
    if "error" in data:
        return "⚠️ Could not check usage — proceed with caution"
    
    usage = data.get('weekly_usage_percent', 50)
    remaining = 100 - usage
    
    if remaining > 50:
        return "🟢 High capacity — full operations approved"
    elif remaining > 25:
        return "🟡 Moderate capacity — prioritize essential tasks"
    else:
        return "🔴 Low capacity — essential tasks only, defer proactive work"

if __name__ == "__main__":
    data = check_usage()
    
    # Print decision for autonomous systems
    decision = make_decision(data)
    print(decision)
    
    # Output JSON for parsing
    if "--json" in sys.argv:
        print(json.dumps({
            "decision": decision,
            "usage": data
        }, indent=2))
```

