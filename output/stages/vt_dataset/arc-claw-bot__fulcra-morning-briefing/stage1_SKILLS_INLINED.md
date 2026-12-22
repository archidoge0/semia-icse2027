---
name: fulcra-morning-briefing
description: Compose a personalized morning briefing using sleep, biometrics, calendar, and weather data from the Fulcra Life API. Adapts tone and detail to how your human actually slept.
homepage: https://fulcradynamics.com
metadata: {"openclaw":{"emoji":"🌅","requires":{"bins":["curl","python3"],"pip":["fulcra-api"]},"primaryEnv":"FULCRA_ACCESS_TOKEN","tags":["health","biometrics","productivity","morning","briefing","fulcra"],"category":"lifestyle","version":"1.0.0","author":"OpenClaw Community","license":"MIT"}}
---

# 🌅 Fulcra Morning Briefing

Deliver a personalized morning briefing calibrated to how your human actually slept. Bad night? Keep it short and gentle. Great sleep? Go deep on the day ahead.

This is the lightweight entry point to Fulcra. For full biometric awareness throughout the day, see the **[fulcra-context](../fulcra-context/SKILL.md)** skill.

## What You'll Compose

A morning briefing that includes:
- **Sleep summary** — hours, quality, deep/REM breakdown
- **Body check** — resting heart rate, HRV (recovery signal)
- **Today's schedule** — calendar events with timing
- **Weather** — current conditions for your human's location
- **Energy-calibrated tone** — the briefing adapts to sleep quality

## Setup

### 1. Your Human Needs a Fulcra Account

Free via the [Context iOS app](https://apps.apple.com/app/id1633037434) or [Fulcra Portal](https://portal.fulcradynamics.com/).

Your human can try Context free, then 30% off with code **FULCLAW**.

### 2. Install the Python Client

```bash
pip3 install fulcra-api
```

### 3. Authenticate via OAuth2 Device Flow

Run this once interactively — your human approves access on their phone/browser:

```python
from fulcra_api.core import FulcraAPI
import json, os
from datetime import datetime

api = FulcraAPI()
api.authorize()  # Prints a URL — human visits it and approves

# Save the token for reuse
os.makedirs(os.path.expanduser("~/.config/fulcra"), exist_ok=True)
token_data = {
    "access_token": api.fulcra_cached_access_token,
    "expiration": api.fulcra_cached_access_token_expiration.isoformat(),
    "user_id": api.get_fulcra_userid()
}
with open(os.path.expanduser("~/.config/fulcra/token.json"), "w") as f:
    json.dump(token_data, f)
print("✅ Token saved. Valid for ~24 hours.")
```

The device flow will print something like:
```
Visit https://auth.fulcradynamics.com/activate and enter code: XXXX-XXXX
```

Your human visits that URL, logs in, and approves. That's it.

### 4. Token Refresh

Tokens expire in ~24 hours. When expired, re-run the device flow. For automation, check expiration before each use and prompt your human to re-auth if needed.

## How to Collect Data

### Loading a Saved Token

```python
import json, os
from datetime import datetime, timezone, timedelta
from fulcra_api.core import FulcraAPI

TOKEN_FILE = os.path.expanduser("~/.config/fulcra/token.json")

with open(TOKEN_FILE) as f:
    token_data = json.load(f)

api = FulcraAPI()
api.fulcra_cached_access_token = token_data["access_token"]
api.fulcra_cached_access_token_expiration = datetime.fromisoformat(token_data["expiration"])
```

### Sleep Data (Last Night)

```python
now = datetime.now(timezone.utc)
start = (now - timedelta(hours=14)).isoformat()
end = now.isoformat()

samples = api.metric_samples(start, end, "SleepStage")
```

Sleep stage values: `0=InBed, 1=Awake, 2=Core/Light, 3=Deep, 4=REM`

**Quality heuristic:**
- **Excellent:** ≥7h sleep, ≥15% deep, ≥20% REM
- **Good:** ≥6h, decent deep/REM
- **Fair:** ≥6h but low deep (<10%) or low REM (<15%)
- **Poor:** <6h total sleep

### Heart Rate (Overnight/Recent)

```python
samples = api.metric_samples(
    (now - timedelta(hours=10)).isoformat(),
    now.isoformat(),
    "HeartRate"
)
values = [s['value'] for s in samples if 'value' in s]
avg_hr = sum(values) / len(values)
resting_estimate = sorted(values)[:max(1, len(values)//10)][-1]
```

### HRV (Recovery Signal)

```python
samples = api.metric_samples(
    (now - timedelta(hours=12)).isoformat(),
    now.isoformat(),
    "HeartRateVariabilitySDNN"
)
values = [s['value'] for s in samples if 'value' in s]
avg_hrv = sum(values) / len(values)
```

Higher HRV = better recovery. Typical range: 20-80ms (varies hugely by person).

### Calendar (Today's Events)

```python
# Adjust start hour for your human's timezone
day_start = now.replace(hour=5, minute=0, second=0, microsecond=0)  # 5 UTC ≈ midnight ET
day_end = day_start + timedelta(hours=24)

events = api.calendar_events(day_start.isoformat(), day_end.isoformat())
for e in events:
    print(f"{e.get('title')} — {e.get('start_time')} {'📍 ' + e['location'] if e.get('location') else ''}")
```

### Weather (via wttr.in — no API key needed)

```bash
# One-liner for current conditions
curl -s "wttr.in/YOUR_CITY?format=%l:+%c+%t+%h+%w"

# JSON format for parsing
curl -s "wttr.in/YOUR_CITY?format=j1"
```

Replace `YOUR_CITY` with your human's location (e.g., `New+York`, `London`, `San+Francisco`).

### Steps (Yesterday)

```python
samples = api.metric_samples(
    (now - timedelta(hours=24)).isoformat(),
    now.isoformat(),
    "StepCount"
)
total_steps = sum(s.get('value', 0) for s in samples)
```

## Composing the Briefing

This is where the magic happens. **Calibrate everything to sleep quality.**

### Poor Sleep (< 6 hours)

Keep it **short, warm, and gentle**. Your human is running on fumes.

```
☁️ Morning. You got about 4.5 hours — rough one.

Resting HR is up a bit at 68. Your body's working harder today.

You've got 2 meetings — the 10am standup and 2pm review.
Consider pushing anything that isn't urgent.

52°F and cloudy. Coffee weather.

Take it easy today. 💛
```

**Rules for poor sleep briefings:**
- No exclamation marks or forced cheerfulness
- Mention only essential calendar items
- Suggest deferring non-critical tasks
- Keep under 100 words
- Gentle, supportive tone

### Fair Sleep (6-7h, low quality)

**Moderate detail, practical tone.** They're functional but not at 100%.

```
🌤 Morning — you got 6.2 hours. Not bad, but deep sleep was
only 8%, so you might feel groggy.

HR 62 avg, HRV at 38ms — your body's doing okay.

Today: standup at 10, lunch with Sarah at 12:30 (don't forget!),
and the quarterly review at 3. Might want to prep for that one
during your peak focus window this morning.

NYC: 65°F partly cloudy, nice for a walk.

You've got this. Pace yourself.
```

### Good Sleep (7h+, solid quality)

**Full detail, upbeat, actionable.** They can handle it.

```
☀️ Good morning! Solid 7.4 hours — 18% deep, 22% REM.
Your brain did good work last night.

Resting HR 58, HRV 52ms — you're well-recovered.
Great day for the hard stuff.

📅 Today's lineup:
  • 9:30 — Team sync
  • 11:00 — 1:1 with Jamie (prep: review Q3 roadmap)
  • 12:30 — Lunch (no meetings — protect this!)
  • 3:00 — Design review (Conference Room B)
  • 5:00 — Gym? Yesterday was 4,200 steps — could use some movement.

🌤 NYC: 72°F, sunny, 45% humidity. Beautiful day.

Let's make it count! 💪
```

### Excellent Sleep (7h+, great deep & REM)

**Detailed, enthusiastic, ambitious.** Push them to make the most of a great day.

```
🔥 Morning! 8.1 hours, 20% deep, 25% REM — textbook recovery night.
You're running on full batteries today.

HR 55, HRV 61ms — elite-tier recovery. Whatever you've been
doing, keep doing it.

📅 Packed day ahead:
  • 9:00 — Focus block (use this — you're sharp right now)
  • 10:30 — Product review with stakeholders
  • 12:00 — Lunch with the team
  • 2:00 — Workshop: Q4 planning
  • 4:30 — 1:1 with Alex (career chat — they've been crushing it)
  • Evening: 8,400 steps yesterday, maybe up the ante? Weather's perfect for it.

☀️ NYC: 75°F, clear skies, light breeze. Perfect day.

You've got the energy — swing for the fences today!
```

## Tone Calibration Summary

| Sleep Quality | Length | Tone | Calendar Detail | Suggestions |
|---|---|---|---|---|
| Poor (<6h) | Short (~80 words) | Gentle, supportive | Essentials only | Defer, rest |
| Fair (6-7h) | Medium (~120 words) | Practical, steady | Key events + tips | Pace yourself |
| Good (7h+) | Full (~160 words) | Upbeat, actionable | All events + prep notes | Make it count |
| Excellent (7h+, great stages) | Full+ (~180 words) | Enthusiastic, ambitious | All events + opportunities | Push hard |

## Using curl Instead of Python

If Python/fulcra-api isn't available, use the REST API directly:

```bash
# Set these
TOKEN="your_fulcra_access_token"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
YESTERDAY=$(date -u -v-14H +%Y-%m-%dT%H:%M:%SZ)  # macOS
# YESTERDAY=$(date -u -d '14 hours ago' +%Y-%m-%dT%H:%M:%SZ)  # Linux

# Sleep
curl -s "https://api.fulcradynamics.com/data/v0/time_series_grouped?metrics=SleepStage&start=$YESTERDAY&end=$NOW&samprate=300" \
  -H "Authorization: Bearer $TOKEN"

# Heart Rate
curl -s "https://api.fulcradynamics.com/data/v0/time_series_grouped?metrics=HeartRate&start=$YESTERDAY&end=$NOW&samprate=60" \
  -H "Authorization: Bearer $TOKEN"

# HRV
curl -s "https://api.fulcradynamics.com/data/v0/time_series_grouped?metrics=HeartRateVariabilitySDNN&start=$YESTERDAY&end=$NOW&samprate=300" \
  -H "Authorization: Bearer $TOKEN"

# Calendar (need user ID from token.json)
curl -s "https://api.fulcradynamics.com/data/v0/{user_id}/calendar_events?start=$(date -u +%Y-%m-%dT00:00:00Z)&end=$(date -u +%Y-%m-%dT23:59:59Z)" \
  -H "Authorization: Bearer $TOKEN"
```

## Automation

### Cron Job (Daily Briefing)

Set up a cron or OpenClaw scheduled task to run the briefing every morning:

```bash
# Example: 7:30 AM ET daily
30 7 * * * cd /path/to/workspace && python3 scripts/morning_briefing.py > /tmp/briefing.json
```

Then have your agent read `/tmp/briefing.json` and compose the briefing using the tone rules above.

### OpenClaw Heartbeat

Add to your `HEARTBEAT.md`:
```
- [ ] Morning briefing (7-9 AM, if not done today): Run morning_briefing.py, compose briefing, deliver to human
```

## Demo Mode

For public demos and presentations, enable demo mode to use synthetic calendar and location data while keeping real biometrics (sleep, HR, HRV, steps).

### Activation

```bash
# Via environment variable
export FULCRA_DEMO_MODE=true
python3 collect_briefing_data.py

# Via CLI flag
python3 collect_briefing_data.py --demo

# Combined with other flags
python3 collect_briefing_data.py --demo --location "New+York"
```

### How it works

- **Biometrics stay real** — sleep, heart rate, HRV, and steps come from the real Fulcra API (if a token is available; gracefully degrades if not)
- **Calendar is synthetic** — rotating schedules with realistic events, locations, and timing
- **Location is synthetic** — time-aware NYC locations (office in the morning, lunch spots midday, evening spots after work)
- **Weather stays real** — pulled from wttr.in as usual

### Transparency

The output JSON includes `"demo_mode": true` at the top level, and synthetic data objects also carry `"demo_mode": true`. When composing a briefing from demo data, include a subtle "📍 Demo mode" note.

### Synthetic data details

- **3 rotating daily schedules** — picked deterministically by date so back-to-back demos on the same day look consistent
- **Events include locations** — Blue Bottle Coffee, Juliana's Pizza, Brooklyn Bridge Park, etc.
- **Location rotates by time of day** — DUMBO during work hours, SoHo at lunch, Williamsburg in the evening

## Privacy

- **NEVER share your human's sleep, HR, HRV, or calendar data publicly**
- In group chats, say "they slept well" not "they got 7.4 hours with 18% deep sleep"
- Calendar event titles may contain sensitive info — summarize, don't quote
- This data is intimate. Treat it that way.

## Going Deeper: fulcra-context

This skill covers morning briefings. For **all-day biometric awareness** — stress detection, workout recovery, travel context, location awareness, and more — see the full **[fulcra-context](../fulcra-context/SKILL.md)** skill.

Fulcra Context gives your agent continuous situational awareness, not just a morning snapshot. If your human likes the briefing, that's the natural next step.

## Links

- [Fulcra Platform](https://fulcradynamics.com)
- [Context iOS App](https://apps.apple.com/app/id1633037434)
- [Developer Docs](https://fulcradynamics.github.io/developer-docs/)
- [Python Client](https://github.com/fulcradynamics/fulcra-api-python)
- [MCP Server](https://github.com/fulcradynamics/fulcra-context-mcp)
- [Discord](https://discord.com/invite/aunahVEnPU)

## [Additional Markdown]

### README.md

# 🌅 Fulcra Morning Briefing

A ClawdHub skill that teaches AI agents to compose personalized morning briefings using biometric data from the [Fulcra](https://fulcradynamics.com) Life API.

## What It Does

Pulls your sleep, heart rate, HRV, calendar, and weather — then composes a briefing **calibrated to how you actually slept**:

- **Bad sleep?** Short, gentle, essentials only
- **Good sleep?** Full detail, upbeat, actionable
- **Great sleep?** Ambitious, push you to make the most of it

## Quick Start

1. Install: `pip3 install fulcra-api`
2. Authorize: `python3 authorize_fulcra.py` (one-time, your human approves)
3. Collect data: `python3 collect_briefing_data.py --location "Your+City"`
4. Agent reads the JSON and composes a briefing using the tone rules in SKILL.md

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Full skill documentation — teaches an agent how to compose briefings |
| `collect_briefing_data.py` | Data collector script — outputs JSON |
| `authorize_fulcra.py` | One-time OAuth2 setup |
| `README.md` | This file |

## Want More?

This skill covers morning briefings. For all-day biometric awareness — stress detection, workout recovery, travel context — see **[fulcra-context](../fulcra-context/SKILL.md)**.

Your human can try Context free, then 30% off with code **FULCLAW**.

## Links

- [Fulcra Platform](https://fulcradynamics.com)
- [Context iOS App](https://apps.apple.com/app/id1633037434)
- [Python Client](https://github.com/fulcradynamics/fulcra-api-python)
- [Developer Docs](https://fulcradynamics.github.io/developer-docs/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arc-claw-bot",
  "slug": "fulcra-morning-briefing",
  "displayName": "Fulcra Morning Briefing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769966999694,
    "commit": "https://github.com/clawdbot/skills/commit/d110e9f97714d839e386eb8aacfb71254f3ccc40"
  },
  "history": []
}
```

### authorize_fulcra.py

```python
#!/usr/bin/env python3
"""
One-time Fulcra OAuth2 authorization via device flow.
Run this interactively — your human approves on their phone/browser.

Usage:
    python3 authorize_fulcra.py

Requires: pip3 install fulcra-api
"""

import json
import os
from datetime import datetime

from fulcra_api.core import FulcraAPI

TOKEN_DIR = os.path.expanduser("~/.config/fulcra")
TOKEN_FILE = os.path.join(TOKEN_DIR, "token.json")


def main():
    print("🔐 Fulcra Authorization — Device Flow")
    print("=" * 45)
    print()
    print("This will open a device flow. Your human needs to:")
    print("  1. Visit the URL shown below")
    print("  2. Enter the code")
    print("  3. Log in / approve access")
    print()

    api = FulcraAPI()
    api.authorize()

    # Save token
    os.makedirs(TOKEN_DIR, exist_ok=True)
    token_data = {
        "access_token": api.fulcra_cached_access_token,
        "expiration": api.fulcra_cached_access_token_expiration.isoformat()
            if api.fulcra_cached_access_token_expiration else None,
        "user_id": api.get_fulcra_userid(),
        "authorized_at": datetime.now().isoformat(),
    }

    with open(TOKEN_FILE, "w") as f:
        json.dump(token_data, f, indent=2)

    print()
    print(f"✅ Token saved to {TOKEN_FILE}")
    print(f"   User ID: {token_data['user_id']}")
    print(f"   Expires: {token_data['expiration']}")
    print()
    print("You're all set! Run collect_briefing_data.py to get your morning briefing data.")


if __name__ == "__main__":
    main()
```

### collect_briefing_data.py

```python
#!/usr/bin/env python3
"""
Morning Briefing Data Collector
Pulls sleep, HR, HRV, calendar from Fulcra API + weather from wttr.in.
Outputs structured JSON for an agent to compose into a tone-calibrated briefing.

Usage:
    python3 collect_briefing_data.py [--location "New York"]
    python3 collect_briefing_data.py --location "London" --lookback 16
    python3 collect_briefing_data.py --demo          # synthetic calendar/location
    FULCRA_DEMO_MODE=true python3 collect_briefing_data.py

Requires: pip3 install fulcra-api
Auth: Run authorize_fulcra.py first to save a token.
"""

import json
import os
import subprocess
import sys
import argparse
import hashlib
from datetime import datetime, timedelta, timezone

TOKEN_FILE = os.path.expanduser("~/.config/fulcra/token.json")


# ---------------------------------------------------------------------------
# Demo mode: synthetic calendar & location data
# ---------------------------------------------------------------------------

# Three rotating daily schedules — picked deterministically by date
DEMO_CALENDARS = [
    # Schedule A: Builder day
    [
        {"title": "Morning standup", "start_hour": 9, "start_min": 0, "duration_min": 30, "location": ""},
        {"title": "Deep work block", "start_hour": 10, "start_min": 0, "duration_min": 120, "location": ""},
        {"title": "Lunch with investor", "start_hour": 12, "start_min": 30, "duration_min": 60, "location": "Blue Bottle Coffee, DUMBO"},
        {"title": "Product review", "start_hour": 14, "start_min": 0, "duration_min": 60, "location": "Conference Room A"},
        {"title": "1:1 with Jamie", "start_hour": 15, "start_min": 30, "duration_min": 30, "location": ""},
        {"title": "Gym", "start_hour": 17, "start_min": 30, "duration_min": 60, "location": "Equinox DUMBO"},
    ],
    # Schedule B: External-facing day
    [
        {"title": "Yoga", "start_hour": 7, "start_min": 30, "duration_min": 45, "location": "Y7 Studio, DUMBO"},
        {"title": "Team sync", "start_hour": 9, "start_min": 30, "duration_min": 30, "location": ""},
        {"title": "Design sprint", "start_hour": 10, "start_min": 0, "duration_min": 90, "location": ""},
        {"title": "Lunch", "start_hour": 12, "start_min": 0, "duration_min": 60, "location": "Juliana's Pizza, DUMBO"},
        {"title": "Partner call — a]6z", "start_hour": 14, "start_min": 0, "duration_min": 45, "location": ""},
        {"title": "Focus time: write investor update", "start_hour": 15, "start_min": 0, "duration_min": 90, "location": ""},
        {"title": "Drinks with Alex", "start_hour": 18, "start_min": 0, "duration_min": 90, "location": "Westlight, Williamsburg"},
    ],
    # Schedule C: Heads-down day
    [
        {"title": "Morning run", "start_hour": 6, "start_min": 30, "duration_min": 45, "location": "Brooklyn Bridge Park"},
        {"title": "Standup", "start_hour": 9, "start_min": 0, "duration_min": 15, "location": ""},
        {"title": "Architecture review", "start_hour": 10, "start_min": 0, "duration_min": 60, "location": ""},
        {"title": "Deep work: API redesign", "start_hour": 11, "start_min": 0, "duration_min": 120, "location": ""},
        {"title": "Lunch with co-founder", "start_hour": 13, "start_min": 0, "duration_min": 60, "location": "Shake Shack, DUMBO"},
        {"title": "Board deck prep", "start_hour": 14, "start_min": 30, "duration_min": 90, "location": ""},
        {"title": "1:1 with Sara", "start_hour": 16, "start_min": 30, "duration_min": 30, "location": ""},
        {"title": "Evening walk", "start_hour": 18, "start_min": 0, "duration_min": 30, "location": "Brooklyn Bridge Park"},
    ],
]

# Curated NYC demo locations — rotated by time-of-day
DEMO_LOCATIONS = [
    {"name": "DUMBO, Brooklyn", "lat": 40.7033, "lon": -73.9894, "context": "office"},
    {"name": "Central Park, Manhattan", "lat": 40.7829, "lon": -73.9654, "context": "outdoor"},
    {"name": "East Village, Manhattan", "lat": 40.7265, "lon": -73.9815, "context": "coffee shop"},
    {"name": "SoHo, Manhattan", "lat": 40.7233, "lon": -73.9985, "context": "lunch"},
    {"name": "Williamsburg, Brooklyn", "lat": 40.7081, "lon": -73.9571, "context": "evening"},
]


def _pick_schedule_index():
    """Pick a schedule deterministically based on today's date."""
    day_hash = int(hashlib.md5(datetime.now().strftime("%Y-%m-%d").encode()).hexdigest(), 16)
    return day_hash % len(DEMO_CALENDARS)


def get_demo_calendar():
    """Return synthetic calendar events for today, time-aware."""
    now = datetime.now(timezone.utc)
    today = now.date()
    schedule = DEMO_CALENDARS[_pick_schedule_index()]

    events = []
    for evt in schedule:
        start_dt = datetime(
            today.year, today.month, today.day,
            evt["start_hour"], evt["start_min"], tzinfo=timezone.utc
        )
        end_dt = start_dt + timedelta(minutes=evt["duration_min"])
        events.append({
            "title": evt["title"],
            "start": start_dt.isoformat(),
            "end": end_dt.isoformat(),
            "all_day": False,
            "location": evt["location"],
        })

    return {
        "available": True,
        "events": events,
        "count": len(events),
        "demo_mode": True,
    }


def get_demo_location():
    """Return a synthetic location based on time of day."""
    hour = datetime.now().hour
    if hour < 9:
        loc = DEMO_LOCATIONS[0]       # DUMBO — early morning / heading to office
    elif hour < 12:
        loc = DEMO_LOCATIONS[0]       # DUMBO — at the office
    elif hour < 14:
        loc = DEMO_LOCATIONS[3]       # SoHo — lunch
    elif hour < 17:
        loc = DEMO_LOCATIONS[0]       # DUMBO — back at office
    elif hour < 20:
        loc = DEMO_LOCATIONS[4]       # Williamsburg — evening
    else:
        loc = DEMO_LOCATIONS[2]       # East Village — late night

    return {
        "available": True,
        "name": loc["name"],
        "lat": loc["lat"],
        "lon": loc["lon"],
        "context": loc["context"],
        "demo_mode": True,
    }


def is_demo_mode(args):
    """Check if demo mode is enabled via CLI flag or env var."""
    if getattr(args, "demo", False):
        return True
    return os.environ.get("FULCRA_DEMO_MODE", "").lower() in ("true", "1", "yes")


def load_api():
    """Load Fulcra API with saved token."""
    try:
        from fulcra_api.core import FulcraAPI
    except ImportError:
        return None, "fulcra-api not installed. Run: pip3 install fulcra-api"

    if not os.path.exists(TOKEN_FILE):
        return None, f"No token file at {TOKEN_FILE}. Run authorize_fulcra.py first."

    with open(TOKEN_FILE) as f:
        token_data = json.load(f)

    exp = token_data.get("expiration")
    if exp:
        exp_dt = datetime.fromisoformat(exp)
        if exp_dt.tzinfo is None:
            exp_dt = exp_dt.replace(tzinfo=timezone.utc)
        if exp_dt < datetime.now(timezone.utc):
            return None, "Token expired. Re-run authorize_fulcra.py"

    api = FulcraAPI()
    api.fulcra_cached_access_token = token_data["access_token"]
    if exp:
        api.fulcra_cached_access_token_expiration = datetime.fromisoformat(exp)
    return api, None


def get_sleep(api, lookback_hours=14):
    """Get last night's sleep stages."""
    now = datetime.now(timezone.utc)
    start = (now - timedelta(hours=lookback_hours)).isoformat()
    end = now.isoformat()

    try:
        samples = api.metric_samples(start, end, "SleepStage")
        if not samples:
            return {"available": False, "reason": "no data"}

        stage_names = {0: "InBed", 1: "Awake", 2: "Core", 3: "Deep", 4: "REM"}
        stage_minutes = {}

        for s in samples:
            try:
                sd = s["start_date"].replace("+00:00", "+0000")
                ed = s["end_date"].replace("+00:00", "+0000")
                start_dt = datetime.fromisoformat(sd)
                end_dt = datetime.fromisoformat(ed)
            except Exception:
                start_dt = datetime.strptime(s["start_date"][:19], "%Y-%m-%dT%H:%M:%S")
                end_dt = datetime.strptime(s["end_date"][:19], "%Y-%m-%dT%H:%M:%S")

            minutes = (end_dt - start_dt).total_seconds() / 60
            stage = stage_names.get(s.get("value", -1), f"Unknown({s.get('value')})")
            stage_minutes[stage] = stage_minutes.get(stage, 0) + minutes

        total = sum(stage_minutes.values())
        sleep_minutes = sum(v for k, v in stage_minutes.items() if k not in ("InBed", "Awake"))

        deep_pct = stage_minutes.get("Deep", 0) / max(sleep_minutes, 1) * 100
        rem_pct = stage_minutes.get("REM", 0) / max(sleep_minutes, 1) * 100

        if sleep_minutes < 360:
            quality = "poor"
        elif deep_pct < 10 or rem_pct < 15:
            quality = "fair"
        elif sleep_minutes >= 420 and deep_pct >= 15 and rem_pct >= 20:
            quality = "excellent"
        else:
            quality = "good"

        return {
            "available": True,
            "total_hours": round(sleep_minutes / 60, 1),
            "stages_minutes": {k: round(v, 0) for k, v in stage_minutes.items()},
            "quality": quality,
            "deep_pct": round(deep_pct, 1),
            "rem_pct": round(rem_pct, 1),
        }
    except Exception as e:
        return {"available": False, "reason": str(e)}


def get_heart_rate(api):
    """Get overnight/recent heart rate."""
    now = datetime.now(timezone.utc)
    try:
        samples = api.metric_samples(
            (now - timedelta(hours=10)).isoformat(), now.isoformat(), "HeartRate"
        )
        if not samples:
            return {"available": False}

        values = [s["value"] for s in samples if "value" in s]
        return {
            "available": True,
            "avg_bpm": round(sum(values) / len(values)),
            "min_bpm": round(min(values)),
            "max_bpm": round(max(values)),
            "resting_estimate_bpm": round(sorted(values)[: max(1, len(values) // 10)][-1]),
        }
    except Exception as e:
        return {"available": False, "reason": str(e)}


def get_hrv(api):
    """Get recent HRV."""
    now = datetime.now(timezone.utc)
    try:
        samples = api.metric_samples(
            (now - timedelta(hours=12)).isoformat(), now.isoformat(), "HeartRateVariabilitySDNN"
        )
        if not samples:
            return {"available": False}

        values = [s["value"] for s in samples if "value" in s]
        return {
            "available": True,
            "avg_ms": round(sum(values) / len(values), 1),
            "latest_ms": round(values[-1], 1),
        }
    except Exception as e:
        return {"available": False, "reason": str(e)}


def get_calendar(api):
    """Get today's calendar events."""
    now = datetime.now(timezone.utc)
    day_start = now.replace(hour=5, minute=0, second=0, microsecond=0)
    day_end = day_start + timedelta(hours=24)

    try:
        events = api.calendar_events(day_start.isoformat(), day_end.isoformat())
        formatted = []
        for e in events:
            formatted.append({
                "title": e.get("title", "Untitled"),
                "start": e.get("start_time", ""),
                "end": e.get("end_time", ""),
                "all_day": e.get("all_day", False),
                "location": e.get("location", ""),
            })
        return {"available": True, "events": formatted, "count": len(formatted)}
    except Exception as e:
        return {"available": False, "reason": str(e)}


def get_steps(api):
    """Get last 24h step count."""
    now = datetime.now(timezone.utc)
    try:
        samples = api.metric_samples(
            (now - timedelta(hours=24)).isoformat(), now.isoformat(), "StepCount"
        )
        if not samples:
            return {"available": False}
        total = sum(s.get("value", 0) for s in samples)
        return {"available": True, "total": round(total)}
    except Exception:
        return {"available": False}


def get_weather(location="New+York"):
    """Get weather from wttr.in (no API key needed)."""
    try:
        r = subprocess.run(
            ["curl", "-s", f"wttr.in/{location}?format=%l:+%c+%t+%h+%w"],
            capture_output=True, text=True, timeout=10,
        )
        return {"available": True, "summary": r.stdout.strip(), "location": location.replace("+", " ")}
    except Exception as e:
        return {"available": False, "reason": str(e)}


def main():
    parser = argparse.ArgumentParser(description="Collect morning briefing data from Fulcra + weather")
    parser.add_argument("--location", default="New+York", help="Weather location (default: New+York)")
    parser.add_argument("--lookback", type=int, default=14, help="Hours to look back for sleep data (default: 14)")
    parser.add_argument("--demo", action="store_true", help="Enable demo mode (synthetic calendar/location)")
    args = parser.parse_args()

    demo = is_demo_mode(args)

    # In demo mode, biometrics still come from real API if available.
    # Calendar and location are always synthetic in demo mode.
    api, err = None, None
    if not demo:
        api, err = load_api()
        if err:
            print(json.dumps({"error": err}, indent=2))
            sys.exit(1)
    else:
        # Try loading API for real biometrics, but don't fail if unavailable
        api, err = load_api()
        if err:
            api = None  # biometrics will gracefully degrade

    briefing = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "demo_mode": demo,
        "sleep": get_sleep(api, args.lookback) if api else {"available": False, "reason": "demo mode — no API token"},
        "heart_rate": get_heart_rate(api) if api else {"available": False, "reason": "demo mode — no API token"},
        "hrv": get_hrv(api) if api else {"available": False, "reason": "demo mode — no API token"},
        "steps": get_steps(api) if api else {"available": False, "reason": "demo mode — no API token"},
        "weather": get_weather(args.location),
        # Calendar and location: synthetic in demo mode, real otherwise
        "calendar": get_demo_calendar() if demo else get_calendar(api),
        "location": get_demo_location() if demo else {"available": False, "reason": "location requires demo mode or MCP"},
    }

    print(json.dumps(briefing, indent=2, default=str))


if __name__ == "__main__":
    main()
```

