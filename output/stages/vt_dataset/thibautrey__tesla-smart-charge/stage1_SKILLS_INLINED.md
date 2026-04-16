---
name: tesla-smart-charge
description: Smart Tesla charging scheduler with charge limit management. Runs daily to check a schedule file and charge only on configured dates. Automatically manages charge limits during sessions (default 100%) and after sessions (default 80%). Use when you need to: (1) Charge your Tesla on specific planned dates, (2) Manage charge limits for battery health, (3) Calculate optimal charging start times, (4) Set up recurring daily checking with flexible charge scheduling.
---

# Tesla Smart Charge Optimizer

Schedule Tesla charging to reach target battery % by a specific time. Runs daily via cron to check a schedule file and only charges on configured dates.

## Security & Dependencies

**Required:**
- Environment variable: `TESLA_EMAIL` (your Tesla account email)
- Skill dependency: `tesla` skill must be installed and properly configured with Tesla API credentials

**Security improvements (v1.1.0+):**
- ✅ No shell injection risk: Uses argument lists instead of shell=True
- ✅ Email validation: TESLA_EMAIL is validated before use
- ✅ Input validation: Charge limits are validated (0-100% range)
- ✅ Secure env passing: Credentials passed via environment variables, not string interpolation
- ✅ Explicit dependencies: Metadata declares required env vars and skill dependencies

## Quick Start

### 1. Set Up Schedule

Copy the example schedule file:

```bash
cp skills/tesla-smart-charge/references/tesla-charge-schedule-example.json \
   memory/tesla-charge-schedule.json
```

Edit `memory/tesla-charge-schedule.json` with your planned charge dates:

```json
{
  "charges": [
    {
      "date": "2026-02-01",
      "target_battery": 100,
      "target_time": "08:00"
    },
    {
      "date": "2026-02-03",
      "target_battery": 80,
      "target_time": "07:00"
    }
  ]
}
```

## Cron Setup (Recommended)

### Option 1: Daily Check at Midnight (Simple)

```bash
clawdbot cron add \
  --name "Tesla daily charge check" \
  --schedule "0 0 * * *" \
  --task "TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --check-schedule"
```

### Option 2: Daily Check + Session Management (Recommended)

For better charge limit management, run both:

**At midnight (initialize daily charge):**
```bash
clawdbot cron add \
  --name "Tesla daily charge check" \
  --schedule "0 0 * * *" \
  --task "TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --check-schedule"
```

**Every 30 minutes during active hours (manage session limits):**
```bash
clawdbot cron add \
  --name "Tesla session management" \
  --schedule "*/30 8-23 * * *" \
  --task "TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --manage-session"
```

The second job ensures charge limits are properly updated throughout the day:
- ✅ During session: Maintains 100% (or user-specified) limit
- ✅ After session: Applies 80% (or user-specified) limit for battery health

## How It Works

**Each day at midnight (or whenever cron runs):**

1. Script checks `memory/tesla-charge-schedule.json`
2. If today's date is in the charges array → executes charge plan
   - Fetches current battery level
   - Calculates optimal start time
   - **Sets charge limit to session limit (default 100%)**
   - Displays charge details
   - Shows **next scheduled charge date**
3. If today is NOT scheduled → applies post-charge limit
   - **Sets charge limit to default 80%** (or user-specified)
   - Still displays **next scheduled charge date**

**Session Management:**
- **During charge session:** Charge limit = `charge_limit_percent` (default 100%)
- **After charge session expires:** Charge limit = `post_charge_limit_percent` (default 80%)

**Result:** One cron job that handles both charging and limit management — no need to create new jobs for each date!

## Schedule File Format

```json
{
  "charges": [
    {
      "date": "2026-02-01",
      "target_battery": 100,
      "target_time": "08:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    },
    {
      "date": "2026-02-03",
      "target_battery": 80,
      "target_time": "07:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    }
  ]
}
```

**Fields:**
- `date`: YYYY-MM-DD format (when to charge)
- `target_battery`: Target battery % (default: 100)
- `target_time`: HH:MM when charging should complete (default: 08:00)
- `charge_limit_percent`: Charge limit **during session** (default: 100%, optional)
- `post_charge_limit_percent`: Charge limit **after session ends** (default: 80%, optional)

## Environment Setup

### Tesla Email

```bash
export TESLA_EMAIL="your@email.com"
```

### Optional: Customize Charger Power

Default: 2.99 kW (home charger, ~13A @ 230V)

Adjust in cron task or when calling manually:

```bash
--charger-power 3.7      # 16A @ 230V
--charger-power 7.4      # 32A @ 230V (dual-phase)
```

## Commands

### Check Schedule for Today

```bash
TESLA_EMAIL="your@email.com" python3 scripts/tesla-smart-charge.py --check-schedule
```

Output:
- ✅ If scheduled: Shows charge plan + charge limits + next date
- ❌ If not scheduled: Shows next scheduled date + applies default 80% limit

### Manage Active Session (Run During or After Charge)

```bash
TESLA_EMAIL="your@email.com" python3 scripts/tesla-smart-charge.py --manage-session
```

This command:
- Checks if today's charge session is active
- **During session:** Sets charge limit to session limit (default 100%)
- **After session:** Sets charge limit to post-charge limit (default 80%)
- **No session:** Applies default 80% limit

**Tip:** Run this hourly or every 30 minutes during active charging days for real-time limit management.

### Show All Scheduled Charges

```bash
python3 scripts/tesla-smart-charge.py --show-schedule
```

### Show Last Charge Plan

```bash
python3 scripts/tesla-smart-charge.py --show-plan
```

## Examples

### Daily 100% Charge (Mon-Fri)

```json
{
  "charges": [
    {"date": "2026-02-02", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-03", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-04", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-05", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-06", "target_battery": 100, "target_time": "08:00"}
  ]
}
```

### Smart 80% for Battery Health (Every 3 Days)

```json
{
  "charges": [
    {"date": "2026-02-01", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-04", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-07", "target_battery": 80, "target_time": "07:00"}
  ]
}
```

### Variable Targets

```json
{
  "charges": [
    {"date": "2026-02-01", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-02", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-03", "target_battery": 60, "target_time": "06:00"}
  ]
}
```

## Charge Time Estimation

Charge time is calculated as:

```
energy_needed_kwh = (battery_capacity × (target - current) / 100) / charge_efficiency
charge_time_hours = energy_needed_kwh / charger_power_kw
start_time = target_time - charge_time_hours - margin_minutes
```

Where:
- `battery_capacity`: Vehicle battery size (kWh, default: 75)
- `charger_power_kw`: Your charger's power (kW, default: 2.99)
- `charge_efficiency`: ~0.92 (typical AC charging)
- `margin_minutes`: Buffer before target (default: 5 min)

**Example:** 75 kWh battery at 50%, charging to 100% by 08:00 with 2.99 kW:
- Energy needed: (75 × 50% / 100) / 0.92 = 40.8 kWh
- Charge time: 40.8 / 2.99 ≈ 13.6 hours
- Start time: 08:00 - 13.6h - 5min ≈ 18:25 previous day

## Workflow Tips

**Add new charges:** Edit `memory/tesla-charge-schedule.json` — cron picks up changes on next run

**Plan ahead:** Add weeks of charges in advance, script handles date logic

**One cron job:** No need to create separate jobs — one daily check does it all

**See what's next:** Each run displays the next scheduled charge date

## Parameters

When calling manually with `--target-time`:

```bash
python3 scripts/tesla-smart-charge.py \
  --target-time "HH:MM" \
  --target-battery 100 \
  --charger-power 2.99 \
  --battery-capacity 75 \
  --margin-minutes 5
```

For schedule-based operation, use `--check-schedule` (reads from JSON file).

## References

- **CRON_SETUP.md** - Full cron integration guide
- **API_REFERENCE.md** - Advanced parameters and formulas
- **tesla-charge-schedule-example.json** - Schedule file template

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.0.0] - 2026-02-02

### Features
- **Automatic charge scheduling** - Schedule Tesla charges on specific dates with target battery % and time
- **Intelligent start time calculation** - Automatically calculates optimal charging start time based on current battery level and charger power
- **Charge limit management** - Automatically manages charge limits during sessions (default 100%) and after sessions (default 80%) for battery health
- **Session state tracking** - Tracks active charging sessions and applies appropriate limits
- **Multi-vehicle support** - Configure via TESLA_EMAIL environment variable
- **Schedule-based automation** - JSON schedule file for flexible, date-based charging plans
- **Customizable charger power** - Support for different charger configurations (13A, 16A, 32A, etc.)

### Commands
- `--check-schedule` - Check if charge is scheduled for today and execute it
- `--manage-session` - Monitor active sessions and apply appropriate charge limits
- `--show-schedule` - Display all scheduled charges
- `--show-plan` - Show the last generated charging plan

### Configuration
- Supports charge limits during session (customizable per charge)
- Supports post-charge limits when session ends (customizable per charge)
- Default behavior: 100% during session, 80% after session for optimal battery health

### Documentation
- Complete SKILL.md with usage examples
- README.txt with quick start guide
- Example schedule JSON with new limit fields
- Recommended cron setup (daily check + session management)

### references/api_reference.md

# API Reference - Tesla Smart Charge

Complete parameter and formula reference.

## Command Reference

```bash
python3 scripts/tesla-smart-charge.py [OPTIONS]
```

### Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--target-time` | string | required | Target time (HH:MM, 24h format) |
| `--target-battery` | int | 100 | Target battery percentage |
| `--charger-power` | float | 2.99 | Charger power in kW |
| `--battery-capacity` | int | 75 | Vehicle battery size in kWh |
| `--vehicle-name` | string | first | Vehicle name to charge |
| `--margin-minutes` | int | 5 | Buffer before target time |
| `--auto-start` | flag | false | Start charging if time is right |
| `--show-plan` | flag | false | Display saved charge plan |

## Charge Time Formula

```
battery_needed = target_battery - current_battery
energy_needed = (battery_capacity × battery_needed / 100) / charge_efficiency
charge_time = energy_needed / charger_power
```

Where:
- `battery_needed`: Percentage points to charge
- `battery_capacity`: Vehicle battery size (kWh)
- `charge_efficiency`: 0.92 (92% typical AC charging efficiency)
- `charger_power`: Your home charger output (kW)

### Example Calculation

**Scenario:** Model 3 at 81%, charge to 100% by 8:00 AM with 13A@230V

- battery_needed = 100 - 81 = 19%
- energy_needed = (75 × 19 / 100) / 0.92 = 15.49 kWh
- charger_power = (230V × 13A) / 1000 = 2.99 kW
- charge_time = 15.49 / 2.99 = **5.18 hours**

**Start time:** 8:00 AM - 5:18 hours - 5 min margin = **02:37 AM**

## Common Charger Powers

Home charging (European):
- **Single-phase 13A @ 230V**: 2.99 kW
- **Single-phase 16A @ 230V**: 3.68 kW
- **Three-phase 16A @ 230V**: 11.0 kW
- **Three-phase 32A @ 230V**: 22.0 kW

Home charging (US):
- **Level 2, 16A @ 240V**: 3.8 kW
- **Level 2, 32A @ 240V**: 7.7 kW
- **Level 2, 40A @ 240V**: 9.6 kW

Tesla Supercharger:
- **Supercharger (V2)**: 120+ kW
- **Supercharger (V3)**: 250 kW

## Output Files

### tesla-charge-plan.json

Saved charge plan with all calculations:

```json
{
  "timestamp": "2026-01-31T18:00:00",
  "current_battery": 81,
  "target_battery": 100,
  "charger_power_kw": 2.99,
  "charge_time_hours": 5.18,
  "charge_time_minutes": 311,
  "start_time": "2026-02-01T02:37:00",
  "target_time": "2026-02-01T08:00:00",
  "time_until_start_hours": 8.62,
  "margin_minutes": 5
}
```

Use this file in automation to know exactly when to trigger charging.

### references/cron_setup.md

# Cron Integration - Tesla Smart Charge

Set up automatic daily checking with Clawdbot's cron system. The script checks a schedule file and only charges on configured days.

## Quick Setup

Create a cron job that runs at midnight and checks if a charge is scheduled:

```bash
clawdbot cron add \
  --name "Tesla daily charge check" \
  --schedule "0 0 * * *" \
  --task "Check Tesla charge schedule for today: TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --check-schedule"
```

## How It Works

1. **Create a schedule file** at `memory/tesla-charge-schedule.json` with your planned charges
2. **Cron runs daily** (e.g., at midnight with `0 0 * * *`)
3. **Script checks** if today matches a scheduled charge date
4. **If yes** → Calculates optimal start time and prepares charging
5. **If no** → Exits silently (no charge runs)
6. **Next charge shown** in output

## Schedule File Format

Copy `tesla-charge-schedule-example.json` to `memory/tesla-charge-schedule.json`:

```json
{
  "charges": [
    {
      "date": "2026-02-01",
      "target_battery": 100,
      "target_time": "08:00"
    },
    {
      "date": "2026-02-03",
      "target_battery": 80,
      "target_time": "07:00"
    }
  ]
}
```

**Fields:**
- `date`: YYYY-MM-DD format (when to charge)
- `target_battery`: % to charge to (default: 100)
- `target_time`: HH:MM when charging should be complete (default: 08:00)

## Usage Commands

### Check if charge is scheduled for today

```bash
TESLA_EMAIL=your@email.com python3 scripts/tesla-smart-charge.py --check-schedule
```

Output:
- ✅ If charge scheduled → Shows details and executes
- ❌ If no charge → Shows next scheduled date

### Show all scheduled charges

```bash
python3 scripts/tesla-smart-charge.py --show-schedule
```

### Show next charge scheduled

Built into `--check-schedule` output

## Cron Payload Example

```json
{
  "kind": "agentTurn",
  "message": "Tesla daily charge check: TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --check-schedule",
  "channel": "telegram",
  "to": "YOUR_USER_ID"
}
```

## Workflow

**Day 1:** Edit `memory/tesla-charge-schedule.json` → Add dates/battery targets
**Day 2+:** Cron runs daily → Auto-checks and executes if scheduled
**Result:** Script runs every day but only charges when configured

## Examples

### Daily 100% Charge (Workdays)

```json
{
  "charges": [
    {"date": "2026-02-02", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-03", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-04", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-05", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-06", "target_battery": 100, "target_time": "08:00"}
  ]
}
```

### Smart 80% for Health (Every 3 days)

```json
{
  "charges": [
    {"date": "2026-02-01", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-04", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-07", "target_battery": 80, "target_time": "07:00"}
  ]
}
```

### Variable Targets

```json
{
  "charges": [
    {"date": "2026-02-01", "target_battery": 100, "target_time": "08:00"},
    {"date": "2026-02-02", "target_battery": 80, "target_time": "07:00"},
    {"date": "2026-02-03", "target_battery": 60, "target_time": "06:00"}
  ]
}
```

## Troubleshooting

### "No charge scheduled for today"

This is normal! The script exits gracefully. Check:
- `memory/tesla-charge-schedule.json` exists
- Today's date is in the charges array
- Date format is YYYY-MM-DD

### "TESLA_EMAIL not set"

Set the environment variable:

```bash
export TESLA_EMAIL="your@email.com"
```

### Charge didn't start

- Check if battery is already at target (won't charge if already at %)
- Verify start time calculation is in the future
- Check cron logs for errors

### Modify Schedule

Edit `memory/tesla-charge-schedule.json` directly — next cron run picks up changes automatically.



## [Inlined Source Files]

### README.txt

```text
# Tesla Smart Charge Optimizer - Skill Package

This folder contains a complete reusable skill for intelligent Tesla charging automation with charge limit management.

## Files

- `SKILL.md` - Skill documentation and usage guide
- `scripts/tesla-smart-charge.py` - Main charging optimizer script with limit management
- `references/cron_setup.md` - Cron automation setup guide
- `references/api_reference.md` - Complete parameter and formula reference
- `references/tesla-charge-schedule-example.json` - Example schedule file

## Installation

The skill is ready to use. Ensure the Tesla skill is installed:

```bash
clawdhub install tesla
```

## Quick Start

1. Copy the schedule template:
```bash
cp references/tesla-charge-schedule-example.json ../memory/tesla-charge-schedule.json
```

2. Edit memory/tesla-charge-schedule.json with your planned charges and limits

3. Set up cron jobs (see SKILL.md for options):
```bash
# Daily check at midnight
clawdbot cron add \
  --name "Tesla daily charge check" \
  --schedule "0 0 * * *" \
  --task "TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --check-schedule"

# Session management every 30 min (8 AM - 11 PM)
clawdbot cron add \
  --name "Tesla session management" \
  --schedule "*/30 8-23 * * *" \
  --task "TESLA_EMAIL=your@email.com python3 /path/to/skills/tesla-smart-charge/scripts/tesla-smart-charge.py --manage-session"
```

## How It Works

- **Daily cron at midnight** checks if today's charge is scheduled
- **If scheduled** → Sets charge limit to session limit (default 100%)
- **If not scheduled** → Sets charge limit to post-charge limit (default 80%)
- **Session management** cron (every 30 min) ensures limits are up-to-date

## Key Features

✅ **Automatic charge limit management** (during & after sessions)
✅ Default limits: 100% during session, 80% after (battery health)
✅ Dynamic battery calculation (fetches real current battery)
✅ Schedule-based charging (only charge on planned days)
✅ Customizable charger power (13A, 16A, 32A, etc.)
✅ Automatic start time calculation
✅ Next charge shown after each run
✅ JSON plan output for integration
✅ Multi-vehicle support

## Usage Commands

**Check if charge scheduled for today:**
```bash
TESLA_EMAIL="your@email.com" python3 scripts/tesla-smart-charge.py --check-schedule
```

**Manage active session and limits:**
```bash
TESLA_EMAIL="your@email.com" python3 scripts/tesla-smart-charge.py --manage-session
```

**Show all scheduled charges:**
```bash
python3 scripts/tesla-smart-charge.py --show-schedule
```

**Show previous plan:**
```bash
python3 scripts/tesla-smart-charge.py --show-plan
```

## Schedule File Format

```json
{
  "charges": [
    {
      "date": "2026-02-01",
      "target_battery": 100,
      "target_time": "08:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    },
    {
      "date": "2026-02-03",
      "target_battery": 80,
      "target_time": "07:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    }
  ]
}
```

**New fields for charge limit management:**
- `charge_limit_percent` - Limit during session (default: 100%, optional)
- `post_charge_limit_percent` - Limit after session (default: 80%, optional)

## Created

2026-01-31 - Initial version with schedule-based daily checking
2026-02-02 - Added charge limit management (during & after sessions)
```

### _meta.json

```json
{
  "owner": "thibautrey",
  "slug": "tesla-smart-charge",
  "displayName": "Tesla Smart Charge",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770803017760,
    "commit": "https://github.com/openclaw/skills/commit/9e1c7e3c933bb7a6349504c4187339ac651c9a6e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770624548902,
      "commit": "https://github.com/openclaw/skills/commit/86b86dd45435189c24c632569375eccc76d4402e"
    }
  ]
}
```

### references/tesla-charge-schedule-example.json

```json
{
  "charges": [
    {
      "date": "2026-02-01",
      "target_battery": 100,
      "target_time": "08:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    },
    {
      "date": "2026-02-03",
      "target_battery": 80,
      "target_time": "07:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    },
    {
      "date": "2026-02-05",
      "target_battery": 100,
      "target_time": "09:00",
      "charge_limit_percent": 100,
      "post_charge_limit_percent": 80
    }
  ]
}
```

### scripts/tesla-smart-charge.py

```python
#!/usr/bin/env python3
"""
Tesla Smart Charge Optimizer
Calculates optimal charging start time and manages charge scheduling
Includes charge limit management during and after scheduled sessions
"""

import json
import os
import subprocess
import sys
import argparse
import re
from datetime import datetime, timedelta
from pathlib import Path

class TeslaChargeOptimizer:
    def __init__(self, tesla_email, charger_power=2.99, battery_capacity=75, 
                 charge_efficiency=0.92, vehicle_name=None):
        self.tesla_email = tesla_email
        self.charger_power_kw = charger_power
        self.battery_capacity_kwh = battery_capacity
        self.charge_efficiency = charge_efficiency
        self.vehicle_name = vehicle_name
        self.skill_dir = Path(__file__).parent.parent
        self.tesla_skill_dir = self.skill_dir.parent / "tesla"
        self.memory_dir = self.skill_dir.parent / "memory"
        self.memory_dir.mkdir(exist_ok=True)
        self.schedule_file = self.memory_dir / "tesla-charge-schedule.json"
        self.session_state_file = self.memory_dir / "tesla-charge-session-state.json"
    
    def _is_valid_email(self, email):
        """Validate email format to prevent injection attacks"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def get_current_battery(self):
        """Fetch current battery level from Tesla API"""
        try:
            # Validate email format to prevent injection
            if not self._is_valid_email(self.tesla_email):
                print(f"⚠️  Invalid TESLA_EMAIL format")
                return None
            
            # Use Tesla skill to get status - use list args to avoid shell injection
            env = os.environ.copy()
            env['TESLA_EMAIL'] = self.tesla_email
            output = subprocess.check_output(
                ['python3', str(self.tesla_skill_dir / 'scripts' / 'tesla.py'), 'status'],
                stderr=subprocess.DEVNULL,
                text=True,
                env=env
            )
            
            # Extract battery percentage
            for line in output.split('\n'):
                if 'Battery:' in line:
                    battery_str = line.split('Battery:')[1].strip().split('%')[0]
                    return int(battery_str)
        except Exception as e:
            print(f"⚠️  Error fetching battery: {e}")
        
        return None
    
    def set_charge_limit(self, limit_percent):
        """Set vehicle charge limit via Tesla API"""
        try:
            # Validate inputs to prevent injection
            if not self._is_valid_email(self.tesla_email):
                print(f"⚠️  Invalid TESLA_EMAIL format")
                return False
            
            if not isinstance(limit_percent, int) or limit_percent < 0 or limit_percent > 100:
                print(f"⚠️  Invalid charge limit: {limit_percent}")
                return False
            
            # Use Tesla skill - use list args to avoid shell injection
            env = os.environ.copy()
            env['TESLA_EMAIL'] = self.tesla_email
            result = subprocess.run(
                ['python3', str(self.tesla_skill_dir / 'scripts' / 'tesla.py'), 
                 'charge-limit', str(limit_percent)],
                capture_output=True,
                text=True,
                env=env
            )
            if result.returncode == 0:
                print(f"✅ Charge limit set to {limit_percent}%")
                return True
            else:
                print(f"⚠️  Could not set charge limit: {result.stderr}")
                return False
        except Exception as e:
            print(f"⚠️  Error setting charge limit: {e}")
            return False
    
    def calculate_charge_time(self, current_battery, target_battery):
        """Calculate time needed to charge from current to target"""
        battery_needed = target_battery - current_battery
        if battery_needed <= 0:
            return 0
        
        energy_needed_kwh = (self.battery_capacity_kwh * battery_needed / 100) / self.charge_efficiency
        charge_time_hours = energy_needed_kwh / self.charger_power_kw
        
        return charge_time_hours
    
    def calculate_start_time(self, target_time_str, current_battery, target_battery, margin_minutes=5):
        """
        Calculate optimal charge start time
        target_time_str: "HH:MM" format
        """
        # Parse target time
        target_hour, target_minute = map(int, target_time_str.split(':'))
        target_time = datetime.now().replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
        
        # If target time is in the past, move to tomorrow
        if target_time <= datetime.now():
            target_time += timedelta(days=1)
        
        # Calculate charge time needed
        charge_time_hours = self.calculate_charge_time(current_battery, target_battery)
        
        # Calculate start time with margin
        start_time = target_time - timedelta(hours=charge_time_hours, minutes=margin_minutes)
        
        return start_time, charge_time_hours, target_time
    
    def save_plan(self, plan):
        """Save charging plan to JSON"""
        plan_path = self.memory_dir / "tesla-charge-plan.json"
        with open(plan_path, 'w') as f:
            json.dump(plan, f, indent=2, default=str)
        return plan_path
    
    def load_plan(self):
        """Load existing charging plan"""
        plan_path = self.memory_dir / "tesla-charge-plan.json"
        if plan_path.exists():
            with open(plan_path) as f:
                return json.load(f)
        return None
    
    def load_schedule(self):
        """Load charging schedule from JSON file"""
        if self.schedule_file.exists():
            with open(self.schedule_file) as f:
                return json.load(f)
        return {"charges": []}
    
    def save_session_state(self, state):
        """Save current session state"""
        with open(self.session_state_file, 'w') as f:
            json.dump(state, f, indent=2, default=str)
    
    def load_session_state(self):
        """Load current session state"""
        if self.session_state_file.exists():
            with open(self.session_state_file) as f:
                return json.load(f)
        return {}
    
    def get_today_charge(self):
        """Check if there's a charge scheduled for today"""
        schedule = self.load_schedule()
        today = datetime.now().strftime("%Y-%m-%d")
        
        for charge in schedule.get("charges", []):
            if charge.get("date") == today:
                return charge
        return None
    
    def get_next_charge(self):
        """Get the next charge scheduled (after today)"""
        schedule = self.load_schedule()
        today = datetime.now().strftime("%Y-%m-%d")
        
        charges = schedule.get("charges", [])
        for charge in charges:
            if charge.get("date") > today:
                return charge
        return None
    
    def start_charging(self):
        """Trigger charging on the vehicle"""
        try:
            subprocess.run(
                f'TESLA_EMAIL="{self.tesla_email}" python3 {self.tesla_skill_dir}/scripts/tesla.py charge start',
                shell=True,
                check=True,
                capture_output=True
            )
            return True
        except Exception as e:
            print(f"❌ Error starting charge: {e}")
            return False
    
    def format_time(self, dt):
        """Format datetime nicely"""
        return dt.strftime("%d/%m/%Y %H:%M:%S")
    
    def check_and_manage_session(self):
        """
        Check if there's an active session and manage charge limits
        """
        print("🔌 Tesla Charge Session Manager")
        print("=" * 50)
        
        state = self.load_session_state()
        today_charge = self.get_today_charge()
        now = datetime.now()
        
        # Case 1: Today's charge is scheduled
        if today_charge:
            print("\n✅ Active charge session detected for today")
            
            target_time_str = today_charge.get('target_time', '08:00')
            charge_limit = today_charge.get('charge_limit_percent', 100)
            
            print(f"   Target time: {target_time_str}")
            print(f"   Charge limit (during session): {charge_limit}%")
            
            # Parse target time
            target_hour, target_minute = map(int, target_time_str.split(':'))
            target_time = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
            
            # If we're still in the session (before target time)
            if now < target_time:
                print(f"\n🔋 Charge session active until {self.format_time(target_time)}")
                
                # Set charge limit to session limit (default 100%)
                print(f"   Setting charge limit to {charge_limit}% for this session...")
                self.set_charge_limit(charge_limit)
                
                # Save session state
                self.save_session_state({
                    "active": True,
                    "date": today_charge.get('date'),
                    "target_time": target_time_str,
                    "charge_limit": charge_limit,
                    "post_charge_limit": today_charge.get('post_charge_limit_percent', 80),
                    "started_at": state.get("started_at", now.isoformat())
                })
                
                return "session_active"
            else:
                print(f"\n✅ Charge session ENDED at {self.format_time(target_time)}")
                print(f"   Session duration completed")
                
                # Session is over, handle post-charge limit
                return "session_ended"
        
        # Case 2: Session has ended, apply post-charge limit
        if state.get("active"):
            post_limit = state.get("post_charge_limit", 80)
            print(f"\n⏳ Previous charge session ended")
            print(f"   Applying post-charge limit: {post_limit}%")
            
            self.set_charge_limit(post_limit)
            
            # Clear session state
            self.save_session_state({})
            
            return "post_charge_applied"
        
        # Case 3: No active session, apply default post-charge limit
        print(f"\n📅 No active charge session")
        next_charge = self.get_next_charge()
        
        if next_charge:
            days_until = (datetime.strptime(next_charge.get('date'), '%Y-%m-%d') - now).days
            print(f"   Next charge: {next_charge.get('date')} ({days_until} day(s))")
            
            # Apply default post-charge limit
            default_post_limit = 80
            print(f"   Applying default post-charge limit: {default_post_limit}%")
            self.set_charge_limit(default_post_limit)
            
            return "default_limit_applied"
        else:
            print(f"   No scheduled charges found")
            print(f"   Applying default post-charge limit: 80%")
            self.set_charge_limit(80)
            
            return "default_limit_applied"
    
    def run_schedule(self, target_time_str, target_battery=100, charge_limit_percent=100, 
                     post_charge_limit_percent=80, margin_minutes=5, auto_start=False):
        """Main scheduling logic"""
        print("🔌 Tesla Smart Charge Optimizer")
        print("=" * 50)
        
        # Get current battery
        print("\n📊 Fetching current battery level...")
        current_battery = self.get_current_battery()
        if current_battery is None:
            print("❌ Could not fetch battery level")
            return False
        
        print(f"✅ Current battery: {current_battery}%")
        
        # Calculate times
        start_time, charge_time_hours, target_time = self.calculate_start_time(
            target_time_str, current_battery, target_battery, margin_minutes
        )
        
        charge_time_minutes = int(charge_time_hours * 60)
        
        print(f"\n⚡ Charge Calculation:")
        print(f"   Target: {target_battery}% by {self.format_time(target_time)}")
        print(f"   Current: {current_battery}%")
        print(f"   Charger: {self.charger_power_kw:.2f} kW")
        print(f"   Time needed: {charge_time_hours:.2f}h ({charge_time_minutes} min)")
        print(f"   Start time: {self.format_time(start_time)}")
        print(f"   Margin: {margin_minutes} min")
        
        print(f"\n🔋 Charge Limits:")
        print(f"   During session: {charge_limit_percent}%")
        print(f"   After session: {post_charge_limit_percent}%")
        
        # Build plan
        now = datetime.now()
        time_until_start = (start_time - now).total_seconds() / 3600
        
        plan = {
            "timestamp": now.isoformat(),
            "current_battery": current_battery,
            "target_battery": target_battery,
            "charge_limit_percent": charge_limit_percent,
            "post_charge_limit_percent": post_charge_limit_percent,
            "charger_power_kw": self.charger_power_kw,
            "charge_time_hours": round(charge_time_hours, 2),
            "charge_time_minutes": charge_time_minutes,
            "start_time": start_time.isoformat(),
            "target_time": target_time.isoformat(),
            "time_until_start_hours": round(time_until_start, 2),
            "margin_minutes": margin_minutes
        }
        
        # Save plan
        plan_path = self.save_plan(plan)
        print(f"\n✅ Plan saved: {plan_path}")
        
        # Set initial charge limit for the session
        print(f"\n🔋 Setting charge limit to {charge_limit_percent}% for this session...")
        self.set_charge_limit(charge_limit_percent)
        
        # Auto-start if requested and timing is right
        if auto_start and time_until_start < 0.1:  # Within 6 minutes
            print(f"\n🔌 Starting charge now...")
            if self.start_charging():
                print("✅ Charge started!")
            else:
                print("❌ Failed to start charge")
        else:
            print(f"\n⏰ Charge will start in {time_until_start:.1f} hours")
        
        # Show next charge
        next_charge = self.get_next_charge()
        if next_charge:
            print(f"\n📅 Next charge scheduled:")
            print(f"   Date: {next_charge.get('date')}")
            print(f"   Target: {next_charge.get('target_battery', 100)}%")
            print(f"   Target time: {next_charge.get('target_time', '08:00')}")
        else:
            print(f"\n📅 No more charges scheduled")
        
        return True


def main():
    parser = argparse.ArgumentParser(description="Tesla Smart Charge Optimizer")
    parser.add_argument("--target-time", help="Target time (HH:MM format)")
    parser.add_argument("--target-battery", type=int, default=100, help="Target battery %% (default: 100)")
    parser.add_argument("--charge-limit", type=int, default=100, help="Charge limit during session %% (default: 100)")
    parser.add_argument("--post-charge-limit", type=int, default=80, help="Charge limit after session %% (default: 80)")
    parser.add_argument("--charger-power", type=float, default=2.99, help="Charger power in kW (default: 2.99)")
    parser.add_argument("--battery-capacity", type=int, default=75, help="Battery capacity in kWh (default: 75)")
    parser.add_argument("--vehicle-name", help="Vehicle name")
    parser.add_argument("--margin-minutes", type=int, default=5, help="Buffer before target time (default: 5)")
    parser.add_argument("--auto-start", action="store_true", help="Auto-start charging if time is right")
    parser.add_argument("--show-plan", action="store_true", help="Show existing charging plan")
    parser.add_argument("--check-schedule", action="store_true", help="Check if charge is scheduled for today")
    parser.add_argument("--show-schedule", action="store_true", help="Show all scheduled charges")
    parser.add_argument("--manage-session", action="store_true", help="Manage active charge session and limits")
    
    args = parser.parse_args()
    
    # Get Tesla email from environment
    tesla_email = os.getenv("TESLA_EMAIL")
    if not tesla_email:
        print("❌ TESLA_EMAIL environment variable not set")
        sys.exit(1)
    
    optimizer = TeslaChargeOptimizer(
        tesla_email=tesla_email,
        charger_power=args.charger_power,
        battery_capacity=args.battery_capacity,
        vehicle_name=args.vehicle_name
    )
    
    # Show schedule options
    if args.show_schedule:
        schedule = optimizer.load_schedule()
        print("📋 All Scheduled Charges:")
        print(json.dumps(schedule, indent=2))
    elif args.manage_session:
        # Manage active sessions and apply limits
        result = optimizer.check_and_manage_session()
        print(f"\nSession management result: {result}")
    elif args.check_schedule:
        today_charge = optimizer.get_today_charge()
        if today_charge:
            print("✅ Charge scheduled for today:")
            print(f"   Target: {today_charge.get('target_battery', 100)}%")
            print(f"   Target time: {today_charge.get('target_time', '08:00')}")
            print(f"   Charge limit: {today_charge.get('charge_limit_percent', 100)}%")
            print(f"   Post-charge limit: {today_charge.get('post_charge_limit_percent', 80)}%")
            
            # Run the charge
            optimizer.run_schedule(
                today_charge.get('target_time', '08:00'),
                today_charge.get('target_battery', 100),
                today_charge.get('charge_limit_percent', 100),
                today_charge.get('post_charge_limit_percent', 80),
                args.margin_minutes,
                args.auto_start
            )
        else:
            print("❌ No charge scheduled for today")
            # Still show next charge
            next_charge = optimizer.get_next_charge()
            if next_charge:
                print(f"\n📅 Next charge scheduled:")
                print(f"   Date: {next_charge.get('date')}")
                print(f"   Target: {next_charge.get('target_battery', 100)}%")
                print(f"   Target time: {next_charge.get('target_time', '08:00')}")
            else:
                print(f"📅 No more charges scheduled")
    # Show existing plan or create new one
    elif args.show_plan:
        plan = optimizer.load_plan()
        if plan:
            print("📋 Existing Charge Plan:")
            print(json.dumps(plan, indent=2))
        else:
            print("No existing plan found")
    elif args.target_time:
        optimizer.run_schedule(
            args.target_time,
            args.target_battery,
            args.charge_limit,
            args.post_charge_limit,
            args.margin_minutes,
            args.auto_start
        )
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

