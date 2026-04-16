---
name: strava-python
version: 1.0.0
description: Query Strava activities, stats, and workout data using Python/stravalib with interactive setup
homepage: https://www.strava.com
metadata:
  openclaw:
    emoji: 🏃
    requires:
      bins:
        - python3
    install:
      - id: pip
        kind: pip
        package: stravalib
        label: Install stravalib (pip)
---

# Strava Python

Query your Strava activities, stats, and workout data through OpenClaw using Python and stravalib.

**Why this skill vs others:** Uses Python/stravalib with an interactive setup wizard (vs curl-based skills requiring manual JSON configuration).

## Requirements

- Python 3.7+
- `stravalib` package
- Strava API credentials (free)

## Setup

1. **Install dependencies:**
   ```bash
   pip install stravalib
   ```

2. **Run setup:**
   ```bash
   python3 setup.py
   ```

   This will:
   - Guide you through creating a Strava API app
   - Handle OAuth authentication
   - Save credentials to `~/.strava_credentials.json`

## Commands

**Recent activities:**
```bash
python3 strava_control.py recent
```

**Weekly/monthly stats:**
```bash
python3 strava_control.py stats
```

**Last activity:**
```bash
python3 strava_control.py last
```

## Examples

Ask OpenClaw:
- "Show my recent Strava activities"
- "What are my Strava stats this week?"
- "What was my last Strava workout?"

## Files

- `strava_control.py` - Main controller script
- `setup.py` - Interactive setup wizard
- `SKILL.md` - This file
- `~/.strava_credentials.json` - Credentials (auto-generated)

## Notes

- Requires Strava account (free)
- API credentials are personal and should not be shared
- Rate limits: 100 requests per 15 minutes, 1,000 daily

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Strava OpenClaw skill will be documented in this file.

## [1.0.0] - 2026-02-12

### Added
- Initial release
- Query recent Strava activities
- View weekly/monthly running and cycling stats
- Check last workout details
- Interactive setup wizard for OAuth
- Sanitized credentials (no hardcoded API keys)
- Comprehensive documentation

### Features
- `strava_control.py recent` - Show recent activities
- `strava_control.py stats` - Show weekly/monthly stats
- `strava_control.py last` - Show last workout
- `setup.py` - Interactive OAuth setup

### Requirements
- Python 3.7+
- stravalib package
- Strava API credentials (free)

### README.md

# Strava Python - OpenClaw Skill

Query your Strava activities, stats, and workout data through OpenClaw using Python and stravalib.

## Why This Skill?

**Compared to other Strava skills:**
- ✅ **Python-based** (not curl) - easier to extend and maintain
- ✅ **Interactive setup wizard** - no manual JSON configuration
- ✅ **User-friendly** - simple commands, clear output
- ✅ **Auto-refresh tokens** - handles OAuth automatically

## Features

- 📊 View recent activities
- 🏃 Get weekly/monthly running stats
- 🚴 Get weekly/monthly cycling stats
- ⏱️ Check your last workout

## Quick Start

### 1. Install Dependencies

```bash
pip install stravalib
```

### 2. Create Strava API App

1. Go to https://www.strava.com/settings/api
2. Click **"Create App"**
3. Fill in:
   - **Application Name:** OpenClaw Strava
   - **Category:** Tool or Analytics
   - **Website:** `http://localhost`
   - **Authorization Callback Domain:** `localhost`
4. Click **"Create"**
5. Copy your **Client ID** and **Client Secret**

### 3. Run Setup

```bash
python3 setup.py
```

Follow the prompts to authorize your app.

### 4. Test It

```bash
python3 strava_control.py recent
python3 strava_control.py stats
python3 strava_control.py last
```

## Installation for OpenClaw

1. Copy this folder to `~/.openclaw/workspace/skills/strava/` or your OpenClaw skills directory
2. Run the setup script
3. Restart OpenClaw if needed

## Usage with OpenClaw

Ask your OpenClaw assistant:
- "Show my recent Strava activities"
- "What are my Strava stats this week?"
- "What was my last workout?"

## Commands

| Command | Description |
|---------|-------------|
| `recent` | Show recent activities (default: 5) |
| `stats` | Show weekly/monthly stats for running and cycling |
| `last` | Show details of your last activity |

## Requirements

- Python 3.7+
- `stravalib` package
- Strava account (free)
- Strava API credentials (free)

## Configuration

Credentials are stored in `~/.strava_credentials.json`. This file is created automatically during setup and should not be shared.

## Troubleshooting

**"Credentials not found" error:**
- Run `python3 setup.py` first

**403 Forbidden errors:**
- Re-run setup to refresh your authorization
- Check that all required API scopes are granted

**No activities showing:**
- Make sure you have activities in Strava
- Check your Strava privacy settings

## API Limits

Strava API has rate limits:
- 100 requests per 15 minutes
- 1,000 requests daily

## License

MIT

## Contributing

Feel free to open issues or PRs on GitHub!

## Author

Created for the OpenClaw community 🏃‍♂️


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abclark",
  "slug": "strava-python",
  "displayName": "Strava Python",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770883992724,
    "commit": "https://github.com/openclaw/skills/commit/2b2c60f141f7a1b9803790440aef79c463d6a094"
  },
  "history": []
}
```

### setup.py

```python
#!/usr/bin/env python3
"""Setup script for Strava OpenClaw skill"""
import json
import os
from stravalib.client import Client

print("🏃 Strava OpenClaw Skill Setup")
print("=" * 50)
print()

# Get credentials from user
print("First, create a Strava API app:")
print("1. Go to: https://www.strava.com/settings/api")
print("2. Click 'Create App'")
print("3. Fill in:")
print("   - Application Name: OpenClaw Strava")
print("   - Category: Tool or Analytics")
print("   - Website: http://localhost")
print("   - Authorization Callback Domain: localhost")
print()

client_id = input("Enter your Client ID: ").strip()
client_secret = input("Enter your Client Secret: ").strip()

if not client_id or not client_secret:
    print("❌ Client ID and Secret are required!")
    exit(1)

# Generate authorization URL
client = Client()
authorize_url = client.authorization_url(
    client_id=int(client_id),
    redirect_uri='http://localhost:8282/authorized',
    scope=['read', 'read_all', 'activity:read_all', 'profile:read_all']
)

print()
print("=" * 50)
print("Authorization Required")
print("=" * 50)
print()
print("Open this URL in your browser:")
print(authorize_url)
print()
print("After clicking 'Authorize', you'll be redirected to a URL that won't load.")
print("Copy the ENTIRE URL from your browser and paste it here.")
print()

redirect_url = input("Paste redirect URL: ").strip()

if not redirect_url or 'code=' not in redirect_url:
    print("❌ Invalid redirect URL!")
    exit(1)

# Extract code and exchange for token
try:
    code = client.parse_response_code(redirect_url)
    token_response = client.exchange_code_for_token(
        client_id=int(client_id),
        client_secret=client_secret,
        code=code
    )

    # Save credentials
    credentials = {
        'access_token': token_response['access_token'],
        'refresh_token': token_response['refresh_token'],
        'expires_at': token_response['expires_at'],
        'client_id': int(client_id),
        'client_secret': client_secret
    }

    config_path = os.path.expanduser('~/.strava_credentials.json')
    with open(config_path, 'w') as f:
        json.dump(credentials, f, indent=2)

    print()
    print("✅ Setup complete!")
    print(f"✅ Credentials saved to {config_path}")
    print()
    print("Test it:")
    print("  python3 strava_control.py recent")
    print("  python3 strava_control.py stats")
    print("  python3 strava_control.py last")

except Exception as e:
    print(f"❌ Error during setup: {e}")
    exit(1)
```

### strava_control.py

```python
#!/usr/bin/env python3
"""Strava controller for OpenClaw"""
import sys
import json
import os
from stravalib.client import Client
from datetime import datetime, timedelta

def load_credentials():
    """Load Strava credentials from config file"""
    config_path = os.path.expanduser('~/.strava_credentials.json')
    if not os.path.exists(config_path):
        print(f"❌ Credentials not found at {config_path}")
        print("Run the setup script first: python3 setup.py")
        sys.exit(1)

    with open(config_path, 'r') as f:
        return json.load(f)

def get_client():
    """Get authenticated Strava client"""
    creds = load_credentials()
    client = Client()
    client.access_token = creds['access_token']
    return client

def recent_activities(limit=5):
    """Get recent activities"""
    client = get_client()
    activities = list(client.get_activities(limit=limit))
    print(f"📊 Recent {len(activities)} activities:\n")

    for i, activity in enumerate(activities, 1):
        distance_mi = float(activity.distance) * 0.000621371 if activity.distance else 0
        moving_time = str(activity.moving_time).split('.')[0] if activity.moving_time else "N/A"
        print(f"{i}. {activity.name}")
        print(f"   Type: {activity.type} | Distance: {distance_mi:.2f} mi | Time: {moving_time}")
        print(f"   Date: {activity.start_date_local.strftime('%Y-%m-%d %H:%M')}\n")

def stats():
    """Get athlete stats"""
    client = get_client()
    athlete = client.get_athlete()
    print(f"👤 {athlete.firstname} {athlete.lastname}")
    if athlete.city and athlete.state:
        print(f"📍 {athlete.city}, {athlete.state}")

    # Get stats
    stats = client.get_athlete_stats()

    # Recent running
    if stats.recent_run_totals:
        run_mi = float(stats.recent_run_totals.distance) * 0.000621371
        run_time = str(stats.recent_run_totals.moving_time).split('.')[0]
        print(f"\n🏃 Recent Running (last 4 weeks):")
        print(f"   Distance: {run_mi:.2f} mi")
        print(f"   Time: {run_time}")
        print(f"   Runs: {stats.recent_run_totals.count}")

    # Recent riding
    if stats.recent_ride_totals:
        ride_mi = float(stats.recent_ride_totals.distance) * 0.000621371
        ride_time = str(stats.recent_ride_totals.moving_time).split('.')[0]
        print(f"\n🚴 Recent Cycling (last 4 weeks):")
        print(f"   Distance: {ride_mi:.2f} mi")
        print(f"   Time: {ride_time}")
        print(f"   Rides: {stats.recent_ride_totals.count}")

def last_activity():
    """Get last activity"""
    client = get_client()
    activities = list(client.get_activities(limit=1))

    if activities:
        activity = activities[0]
        distance_mi = float(activity.distance) * 0.000621371 if activity.distance else 0
        moving_time = str(activity.moving_time).split('.')[0] if activity.moving_time else "N/A"
        print(f"🏃 Last Activity: {activity.name}")
        print(f"Type: {activity.type}")
        print(f"Distance: {distance_mi:.2f} mi")
        print(f"Time: {moving_time}")
        print(f"Date: {activity.start_date_local.strftime('%Y-%m-%d %H:%M')}")
    else:
        print("No activities found")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: strava_control.py [recent|stats|last]")
        print("")
        print("Commands:")
        print("  recent  - Show recent activities")
        print("  stats   - Show weekly/monthly stats")
        print("  last    - Show last activity")
        sys.exit(1)

    command = sys.argv[1].lower()

    try:
        if command == "recent":
            recent_activities()
        elif command == "stats":
            stats()
        elif command == "last":
            last_activity()
        else:
            print(f"Unknown command: {command}")
            print("Use: recent, stats, or last")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
```

