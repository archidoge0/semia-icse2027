# Waste Reminder Skill

A flexible, token-efficient skill for automated waste container collection reminders.

## Overview

This skill helps automate waste collection reminders based on user-defined schedules. It uses simple JSON configuration for maximum flexibility and minimal token usage.

**How it works:**
The skill reads your config and schedule, determines which reminders need to be sent, and outputs them in a format that your AI assistant can process. The AI then sends the actual messages to the specified channels.

Output format:
```
SEND_TO:recipient_id
CHANNEL:whatsapp
Your message here
---
```

This approach keeps your configuration simple and token-efficient - the skill doesn't need API keys or direct network access.

## Features

- Multiple container types
- Custom reminder schedules (up to 4 times per pickup)
- Flexible targeting (group, personal, escalation)
- Multi-channel support (WhatsApp, Telegram, Discord, Email) - messages sent by your AI
- Confirmation system (stops further reminders)
- Single schedule file
- Token-efficient - generates reminders without using AI tokens

## Installation

```bash
clawhub install waste-reminder
```

## Setup for Users

When you install this skill, the AI assistant will send you a config template. Reply in any language - the AI will understand and convert it to the correct format!

### Example Template (Complete example with all options)

```
I want to set up waste reminders!

My containers:
- blue: Paper (🔵)
- gray: Residual (⚫)
- orange: Plastic (🟠)
- green: Garden (🟢)

Reminder times:
- 18:00: to group_whatsapp (day before, group notification)
- 22:00: to group_whatsapp (evening reminder to group)
- 06:30: to partner_whatsapp (morning, specific person)
- 09:30: to me_telegram (escalation, different channel)

My contacts:
- group_whatsapp: 123456789@g.us
- partner_whatsapp: +31600000001
- me_telegram: 222222222

Upcoming pickups:
- 2026-02-24: orange
- 2026-02-25: gray
- 2026-03-02: blue
```

The AI will convert this to the correct JSON format and set everything up.

## Configuration

The skill stores configuration in:
`/data/.openclaw/workspace/data/waste-reminder/`

### Files

```
waste-reminder/
├── config.json      # Your containers, reminder times, targets
└── schedule.json   # Your pickup dates and status
```

### Complete config.json Example (all options shown)

```json
{
  "config_version": "1.0",
  "containers": {
    "blue": {"name": "Paper", "color": "blue", "emoji": "🔵"},
    "gray": {"name": "Residual", "color": "gray", "emoji": "⚫"},
    "orange": {"name": "Plastic", "color": "orange", "emoji": "🟠"},
    "green": {"name": "Garden", "color": "green", "emoji": "🟢"}
  },
  "reminder_times": {
    "18:00": {
      "type": "group",
      "template": "Tomorrow: {container_emoji} {container_name} will be collected!",
      "target": "group_whatsapp"
    },
    "22:00": {
      "type": "group",
      "template": "Not confirmed yet - {container_emoji} needs to go out by 7am!",
      "target": "group_whatsapp"
    },
    "06:30": {
      "type": "personal",
      "template": "⚠️ {container_emoji} put out NOW!",
      "target": "partner_whatsapp"
    },
    "09:30": {
      "type": "escalation",
      "template": "Container still not outside!",
      "target": "me_telegram"
    }
  },
  "targets": {
    "group_whatsapp": {"id": "123456789@g.us", "channel": "whatsapp"},
    "partner_whatsapp": {"id": "+31600000001", "channel": "whatsapp"},
    "partner_telegram": {"id": "111111111", "channel": "telegram"},
    "me_whatsapp": {"id": "+31600000002", "channel": "whatsapp"},
    "me_telegram": {"id": "222222222", "channel": "telegram"},
    "me_discord": {"id": "https://discord.com/api/webhooks/...", "channel": "discord"}
  }
}
```

### Complete schedule.json Example

```json
{
  "2026-02-24": {
    "orange": {
      "confirmed": false,
      "reminded_18:00": false,
      "reminded_22:00": false,
      "reminded_06:30": false,
      "reminded_09:30": false
    }
  },
  "2026-02-25": {
    "gray": {
      "confirmed": false,
      "reminded_18:00": false,
      "reminded_22:00": false,
      "reminded_06:30": false,
      "reminded_09:30": false
    }
  }
}
```

## Cron Job

Add ONE cron job that runs every 15 minutes:
- Name: "Waste Reminder Check"
- Schedule: every 15 minutes
- Script: `/data/.openclaw/workspace/skills/waste-reminder/waste_cron.py`

The cron script checks if any reminders need to be sent and outputs them. Your AI assistant (triggered by the cron job) reads this output and sends the actual messages to the appropriate channels.

## User Commands

- Confirm: "container is out"
- View: "waste schedule" or "waste status"
- Add: "waste add [date] [container]"
- Remove: "waste remove [date] [container]"

## Files

```
waste-reminder/
├── SKILL.md           # This file
├── waste_reminder.py # CLI tool (manual commands)
└── waste_cron.py      # Cron script (every 15 min)
```

## Template Placeholders

- `{container_emoji}` - The emoji
- `{container_name}` - The name
- `{date}` - The date

## Channel Support

Supported channels:
- `whatsapp` - Use phone number or group ID as ID
- `telegram` - Use chat ID
- `discord` - Use webhook URL
- `email` - Use email address

Each target must specify both `id` and `channel`.

## Target Naming Convention

Targets should be named with channel suffix:
- `group_whatsapp`, `group_telegram`, `group_discord`
- `me_whatsapp`, `me_telegram`, `me_discord`
- `partner_whatsapp`, `partner_telegram`, `partner_discord`

The channel is extracted from the target name automatically.

## License

MIT License

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "apenklit",
  "slug": "waste-reminder",
  "displayName": "WastePickupReminder",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771289265035,
    "commit": "https://github.com/openclaw/skills/commit/4669a07e71e0056f74b28ecb6cc69537fad64efc"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771288855154,
      "commit": "https://github.com/openclaw/skills/commit/d4119501a62661c1f811655f5d55be73f24b527b"
    }
  ]
}
```

### waste_cron.py

```python
#!/usr/bin/env python3
"""
Waste Reminder - Cron Runner
Checks every 15 minutes if any reminders need to be sent.
Uses single schedule.json file with multi-channel support.
"""

import json
import os
from datetime import datetime, timedelta

SKILL_DIR = "/data/.openclaw/workspace/data/waste-reminder"
CONFIG_FILE = os.path.join(SKILL_DIR, "config.json")
SCHEDULE_FILE = os.path.join(SKILL_DIR, "schedule.json")

def load_config():
    """Load configuration from JSON file."""
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)

def load_schedule():
    """Load schedule from single JSON file."""
    if not os.path.exists(SCHEDULE_FILE):
        return {}
    with open(SCHEDULE_FILE, 'r') as f:
        return json.load(f)

def save_schedule(schedule):
    """Save schedule to single JSON file."""
    with open(SCHEDULE_FILE, 'w') as f:
        json.dump(schedule, f, indent=2)

def get_target_info(targets, key):
    """Get target info, handling both old string format and new object format."""
    target = targets.get(key, {})
    
    # Old format: "key": "value" (string)
    if isinstance(target, str):
        return {"id": target, "channel": "whatsapp"}
    
    # New format: "key": {"id": "...", "channel": "..."}
    return target

def check_reminders():
    """
    Check if any reminders need to be sent now.
    Returns list of dicts with recipient, message, channel, container, date.
    """
    config = load_config()
    if not config:
        return []
    
    schedule = load_schedule()
    
    # Get current time
    now = datetime.now()
    current_time = now.strftime("%H:%M")
    current_date = now.strftime("%Y-%m-%d")
    
    # Get reminder times from config
    reminder_times = config.get("reminder_times", {})
    targets = config.get("targets", {})
    
    reminders_to_send = []
    
    # Check each date in schedule
    for date, containers in schedule.items():
        # Skip past dates
        if date < current_date:
            continue
        
        for container, status in containers.items():
            # Skip if already confirmed
            if status.get("confirmed", False):
                continue
            
            # Get container info
            container_info = config.get("containers", {}).get(container, {})
            
            # Check each reminder time
            for time_slot, reminder_config in reminder_times.items():
                # Check if it's time for this reminder
                if time_slot != current_time:
                    continue
                
                # Check if already reminded at this time
                reminder_key = f"reminded_{time_slot}"
                if status.get(reminder_key, False):
                    continue
                
                # Build message
                template = reminder_config.get("template", "Reminder: {container_name}")
                container_emoji = container_info.get("emoji", "🗑️")
                container_name = container_info.get("name", container)
                
                message = template.replace("{container_emoji}", container_emoji)
                message = message.replace("{container_name}", container_name)
                message = message.replace("{date}", date)
                
                # Get recipient info
                target_key = reminder_config.get("target", "group_whatsapp")
                
                # Target name now includes channel (e.g., group_whatsapp, me_telegram)
                # Extract channel from target name if not specified in reminder_config
                target_info = get_target_info(targets, target_key)
                recipient_id = target_info.get("id")
                
                # Use channel from target info, or try to extract from target name
                channel = target_info.get("channel")
                if not channel:
                    # Extract channel from target key (e.g., group_whatsapp -> whatsapp)
                    if "_" in target_key:
                        channel = target_key.split("_")[-1]
                    else:
                        channel = "whatsapp"
                
                if recipient_id:
                    reminders_to_send.append({
                        "recipient": recipient_id,
                        "channel": channel,
                        "message": message,
                        "container": container,
                        "date": date,
                        "time_slot": time_slot
                    })
    
    return reminders_to_send

def mark_reminded(container, date, time_slot):
    """Mark that a reminder was sent."""
    schedule = load_schedule()
    
    if date in schedule and container in schedule[date]:
        reminder_key = f"reminded_{time_slot}"
        schedule[date][container][reminder_key] = True
        save_schedule(schedule)

if __name__ == "__main__":
    reminders = check_reminders()
    
    if reminders:
        print(f"FOUND: {len(reminders)} reminder(s)")
        
        for r in reminders:
            # Mark as reminded first
            mark_reminded(r["container"], r["date"], r["time_slot"])
            
            # Output for automation
            print(f"SEND_TO:{r['recipient']}")
            print(f"CHANNEL:{r['channel']}")
            print(r["message"])
            print("---")
    else:
        print("NO_REMINDERS")
```

### waste_reminder.py

```python
#!/usr/bin/env python3
"""
Waste Reminder - Main Script
Token-efficient reminder system for waste container collection.
Uses single schedule.json file with multi-channel support.
"""

import json
import os
import sys
from datetime import datetime, timedelta

SKILL_DIR = "/data/.openclaw/workspace/data/waste-reminder"
CONFIG_FILE = os.path.join(SKILL_DIR, "config.json")
SCHEDULE_FILE = os.path.join(SKILL_DIR, "schedule.json")

def load_config():
    if not os.path.exists(CONFIG_FILE):
        return None
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)

def save_config(config):
    os.makedirs(SKILL_DIR, exist_ok=True)
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

def load_schedule():
    if not os.path.exists(SCHEDULE_FILE):
        return {}
    with open(SCHEDULE_FILE, 'r') as f:
        return json.load(f)

def save_schedule(schedule):
    os.makedirs(SKILL_DIR, exist_ok=True)
    with open(SCHEDULE_FILE, 'w') as f:
        json.dump(schedule, f, indent=2)

def confirm_container(container, date, confirmed_by=None):
    """Confirm a container has been put outside."""
    schedule = load_schedule()
    
    if date not in schedule or container not in schedule[date]:
        return f"No pickup scheduled for {container} on {date}"
    
    schedule[date][container]["confirmed"] = True
    schedule[date][container]["confirmedBy"] = confirmed_by or "user"
    schedule[date][container]["confirmedAt"] = datetime.now().isoformat()
    
    save_schedule(schedule)
    
    config = load_config()
    container_info = config.get("containers", {}).get(container, {})
    container_name = container_info.get("name", container)
    
    return f"✅ Confirmed: {container_name} on {date}"

def add_pickup(container, date):
    """Add a new pickup date."""
    schedule = load_schedule()
    
    if date not in schedule:
        schedule[date] = {}
    
    if container in schedule[date]:
        return f"Pickup already scheduled for {container} on {date}"
    
    schedule[date][container] = {
        "confirmed": False,
        "addedAt": datetime.now().isoformat()
    }
    
    save_schedule(schedule)
    
    config = load_config()
    container_info = config.get("containers", {}).get(container, {})
    container_name = container_info.get("name", container)
    
    return f"✅ Added: {container_name} pickup on {date}"

def remove_pickup(container, date):
    """Remove a pickup date."""
    schedule = load_schedule()
    
    if date not in schedule or container not in schedule[date]:
        return f"No pickup scheduled for {container} on {date}"
    
    del schedule[date][container]
    if not schedule[date]:
        del schedule[date]
    
    save_schedule(schedule)
    
    return f"✅ Removed pickup for {container} on {date}"

def list_schedule(upcoming_days=30):
    """List upcoming pickups."""
    config = load_config()
    if not config:
        return "No config found."
    
    schedule = load_schedule()
    today = datetime.now().strftime("%Y-%m-%d")
    upcoming = []
    
    sorted_dates = sorted(schedule.keys())
    
    for date in sorted_dates:
        if date < today:
            continue
        
        days_until = (datetime.strptime(date, "%Y-%m-%d") - datetime.now()).days
        if days_until > upcoming_days:
            break
        
        for container, status in schedule[date].items():
            if not status.get("confirmed", False):
                container_info = config.get("containers", {}).get(container, {})
                container_name = container_info.get("name", container)
                container_emoji = container_info.get("emoji", "🗑️")
                
                day_name = datetime.strptime(date, "%Y-%m-%d").strftime("%a")
                upcoming.append(f"{day_name} {date}: {container_emoji} {container_name}")
    
    if not upcoming:
        return "No upcoming pickups scheduled."
    
    return "📅 Upcoming pickups:\n" + "\n".join(upcoming)

def show_status():
    """Show current status of all pending reminders."""
    config = load_config()
    if not config:
        return "No config found."
    
    schedule = load_schedule()
    today = datetime.now().strftime("%Y-%m-%d")
    status_lines = ["📋 Pending reminders:"]
    
    sorted_dates = sorted(schedule.keys())
    
    for date in sorted_dates:
        if date < today:
            continue
        
        for container, stat in schedule[date].items():
            if not stat.get("confirmed", False):
                container_info = config.get("containers", {}).get(container, {})
                container_name = container_info.get("name", container)
                container_emoji = container_info.get("emoji", "🗑️")
                
                reminders = []
                for key, value in stat.items():
                    if key.startswith("reminded_") and value:
                        time = key.replace("reminded_", "")
                        reminders.append(time)
                
                reminder_text = ", ".join(reminders) if reminders else "no reminders yet"
                status_lines.append(f"  {date}: {container_emoji} {container_name} [{reminder_text}]")
    
    return "\n".join(status_lines) if len(status_lines) > 1 else "No pending reminders"

# CLI Interface
if __name__ == "__main__":
    argv = [a for a in sys.argv if not a.startswith('-')]
    
    if len(argv) < 2:
        print("Waste Reminder CLI")
        print("")
        print("Commands:")
        print("  confirm <container> <date> [name]   - Confirm container is out")
        print("  add <container> <date>            - Add pickup date")
        print("  remove <container> <date>          - Remove pickup date")
        print("  schedule                         - Show upcoming pickups")
        print("  status                           - Show pending reminders")
        sys.exit(1)
    
    cmd = argv[1]
    
    try:
        if cmd == "confirm":
            if len(argv) < 4:
                print("Usage: waste_reminder.py confirm <container> <date> [name]")
                sys.exit(1)
            container, date, name = argv[2], argv[3], argv[4] if len(argv) == 5 else None
            print(confirm_container(container, date, name))
        
        elif cmd == "add":
            if len(argv) != 4:
                print("Usage: waste_reminder.py add <container> <date>")
                sys.exit(1)
            container, date = argv[2], argv[3]
            print(add_pickup(container, date))
        
        elif cmd == "remove":
            if len(argv) != 4:
                print("Usage: waste_reminder.py remove <container> <date>")
                sys.exit(1)
            container, date = argv[2], argv[3]
            print(remove_pickup(container, date))
        
        elif cmd == "schedule":
            print(list_schedule())
        
        elif cmd == "status":
            print(show_status())
        
        else:
            print(f"Unknown command: {cmd}")
            sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
```

