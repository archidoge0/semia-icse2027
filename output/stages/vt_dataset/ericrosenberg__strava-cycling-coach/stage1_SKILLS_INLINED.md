---
name: strava-cycling-coach
description: Track and analyze cycling performance from Strava. Use when analyzing ride data, reviewing fitness trends, understanding workout performance, or providing insights on cycling training. Automatically monitors new rides and provides performance analysis.
---

# Strava Cycling Coach

Track cycling performance, analyze rides, and monitor fitness progression using the Strava API.

## Setup

### 1. Create Strava API Application

Visit https://www.strava.com/settings/api and create an application:
- Application Name: Clawdbot (or your preferred name)
- Category: Data Importer
- Club: (leave blank)
- Website: http://localhost
- Authorization Callback Domain: localhost

Save your **Client ID** and **Client Secret**.

### 2. Run Setup Script

```bash
cd skills/strava
./scripts/setup.sh
```

You'll be prompted for:
1. Client ID
2. Client Secret
3. Visit an OAuth URL to authorize
4. Copy the authorization code and complete setup with:

```bash
./scripts/complete_auth.py YOUR_CODE_HERE
```

### 3. Configure Automatic Monitoring (Optional)

To receive automatic ride analysis after each workout:

```bash
# Set your Telegram chat ID
export STRAVA_TELEGRAM_CHAT_ID="your_telegram_chat_id"

# Add to your shell profile for persistence
echo 'export STRAVA_TELEGRAM_CHAT_ID="your_telegram_chat_id"' >> ~/.bashrc

# Set up cron job (checks every 30 minutes)
crontab -l > /tmp/cron_backup.txt
echo "*/30 * * * * $(pwd)/scripts/auto_analyze_new_rides.sh" >> /tmp/cron_backup.txt
crontab /tmp/cron_backup.txt
```

### 4. Test the Setup

Analyze your recent rides:
```bash
./scripts/analyze_rides.py --days 90 --ftp YOUR_FTP
```

## Usage

Get latest ride:
```bash
scripts/get_latest_ride.py
```

Analyze specific ride:
```bash
scripts/analyze_ride.py <activity-id>
```

Monitor for new rides (runs in background):
```bash
scripts/monitor_rides.sh
```

## Automatic Monitoring

The skill can automatically:
1. Check for new rides every 30 minutes
2. Analyze power, heart rate, and training load
3. Send insights about performance and fitness trends
4. Compare to recent training history

## Metrics Analyzed

- **Power**: Average, normalized, max, variability index
- **Heart rate**: Average, max, time in zones
- **Training load**: TSS estimation, intensity factor
- **Fitness progression**: Trends over time
- **Segments**: PR achievements and efforts
- **Comparative**: vs recent rides, vs personal bests

## Configuration

Edit `~/.config/strava/config.json` to customize:
- Monitoring frequency
- Analysis preferences
- Notification settings

## API Reference

See [references/api.md](references/api.md) for complete Strava API documentation.

## [Additional Markdown]

### references/api.md

## Strava API Reference

## Authentication

Strava uses OAuth 2.0 for authentication.

### OAuth Flow

1. **Authorize**: Direct user to authorization URL
2. **Exchange code**: Trade authorization code for access/refresh tokens
3. **Refresh**: Use refresh token to get new access token when expired

### Tokens

- **Access Token**: Valid for 6 hours
- **Refresh Token**: Long-lived, use to get new access tokens
- **Expires At**: Unix timestamp when access token expires

## Base URL

```
https://www.strava.com/api/v3
```

## Key Endpoints

### Get Athlete

```
GET /athlete
```

Returns the currently authenticated athlete.

### List Activities

```
GET /athlete/activities
```

**Parameters:**
- `before` - Seconds since epoch (filter activities before this date)
- `after` - Seconds since epoch (filter activities after this date)
- `page` - Page number (default 1)
- `per_page` - Number per page (default 30, max 200)

### Get Activity

```
GET /activities/{id}
```

Returns detailed information about an activity.

**Optional parameters:**
- `include_all_efforts` - Include segment efforts (boolean)

### Activity Streams

```
GET /activities/{id}/streams
```

Get detailed time-series data for an activity.

**Parameters:**
- `keys` - Comma-separated list: time, latlng, distance, altitude, velocity_smooth, heartrate, cadence, watts, temp, moving, grade_smooth
- `key_by_type` - Boolean (default true)

### Activity Object

Key fields:
- `id` - Activity ID
- `name` - Activity name
- `type` - Activity type (Ride, VirtualRide, Run, etc.)
- `start_date` - ISO 8601 timestamp
- `start_date_local` - Local time
- `distance` - Meters
- `moving_time` - Seconds
- `elapsed_time` - Seconds
- `total_elevation_gain` - Meters
- `average_speed` - m/s
- `max_speed` - m/s
- `average_watts` - Watts (requires power meter)
- `weighted_average_watts` - Normalized Power
- `max_watts` - Peak power
- `average_heartrate` - BPM
- `max_heartrate` - BPM
- `average_cadence` - RPM
- `suffer_score` - Relative effort (proprietary)
- `calories` - Estimated calories
- `device_watts` - True if power from device (vs estimated)
- `has_heartrate` - Boolean

### Segment Efforts

Included in activity detail:
- `segment_efforts` - Array of segment efforts
  - `name` - Segment name
  - `elapsed_time` - Time for segment
  - `pr_rank` - Personal record rank (1, 2, 3, null)
  - `kom_rank` - KOM/QOM rank if applicable

## Rate Limits

- **Short-term**: 100 requests per 15 minutes
- **Daily**: 1,000 requests per day

Monitor headers:
- `X-RateLimit-Limit`
- `X-RateLimit-Usage`

## Best Practices

1. **Cache data** - Don't re-fetch unchanged activities
2. **Use webhooks** - For real-time activity updates
3. **Respect limits** - Handle 429 responses gracefully
4. **Refresh tokens** - Check expiry before each request

## Documentation

Full API docs: https://developers.strava.com/docs/reference/


## [Inlined Source Files]

### README.txt

```text
# Strava Cycling Performance Analysis Skill

Automatically track and analyze your Strava cycling rides with detailed power, heart rate, and performance insights.

## Features

- **Automatic Monitoring**: Checks for new rides every 30 minutes
- **Detailed Analysis**: Power metrics (avg, normalized, max, VI)
- **Heart Rate Zones**: Time in each zone with percentages
- **PR Tracking**: Only reports actual improvements (not first-time segments)
- **Training Load**: TSS estimation and suffer score
- **Local Caching**: Efficient API usage with local activity cache
- **Telegram Notifications**: Get analysis messages after each ride

## What You Get After Each Ride

- Power analysis (average, normalized, max, variability index)
- Heart rate zone distribution
- Personal records (only actual improvements)
- Training stress score (TSS) estimation
- Performance insights and comparisons
- Elevation and cadence stats

## Requirements

- Strava account with activity data
- Strava API application (free to create)
- Python 3.7+ with requests library
- Cron (for automatic monitoring)
- Optional: Telegram for notifications

## Quick Start

1. Create Strava API app at https://www.strava.com/settings/api
2. Run `./scripts/setup.sh` and follow prompts
3. Complete OAuth with `./scripts/complete_auth.py CODE`
4. Test with `./scripts/analyze_rides.py --days 30`
5. Optional: Set up cron job for automatic monitoring

## Configuration

- Config: `~/.config/strava/config.json`
- Cache: `~/.cache/strava/activities.json`
- Logs: `~/.cache/strava/monitor.log`

## Notes

- First 100 activities are cached on initial setup
- Respects Strava API rate limits (100/15min, 1000/day)
- PRs only reported for segments you've ridden before
- Heart rate zones calculated based on max HR from activities
- FTP can be customized via --ftp flag

## Support

For issues or questions, visit: https://github.com/clawdbot/clawdbot
```

### _meta.json

```json
{
  "owner": "ericrosenberg",
  "slug": "strava-cycling-coach",
  "displayName": "Strava Cycling Coach",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769375974972,
    "commit": "https://github.com/clawdbot/skills/commit/039a16641adf4f4b5af8336cc8bdf40c1c9ea2d5"
  },
  "history": []
}
```

### scripts/analyze_and_notify.py

```python
#!/usr/bin/env python3
"""
Analyze a Strava ride and send notification via Clawdbot message tool.
Usage: analyze_and_notify.py <activity_id> [--telegram-chat-id CHAT_ID]
"""
import json
import sys
import os
from pathlib import Path
import requests
import argparse
import subprocess

CONFIG_PATH = Path.home() / ".config" / "strava" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def get_activity_details(config, activity_id):
    """Fetch detailed activity data including segments."""
    url = f"https://www.strava.com/api/v3/activities/{activity_id}"
    headers = {'Authorization': f"Bearer {config['access_token']}"}
    params = {'include_all_efforts': 'true'}
    
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

def get_hr_streams(config, activity_id):
    """Fetch heart rate stream data."""
    url = f"https://www.strava.com/api/v3/activities/{activity_id}/streams"
    headers = {'Authorization': f"Bearer {config['access_token']}"}
    params = {
        'keys': 'heartrate,time',
        'key_by_type': 'true'
    }
    
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        return response.json()
    return None

def calculate_hr_zones(hr_data, max_hr=170):
    """Calculate time in each heart rate zone."""
    if not hr_data:
        return None
    
    zones = {
        1: (0, int(max_hr * 0.67)),
        2: (int(max_hr * 0.67), int(max_hr * 0.78)),
        3: (int(max_hr * 0.79), int(max_hr * 0.90)),
        4: (int(max_hr * 0.90), int(max_hr * 0.95)),
        5: (int(max_hr * 0.95), 999)
    }
    
    zone_time = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    
    hr_list = hr_data[0]['data'] if isinstance(hr_data, list) else hr_data.get('heartrate', {}).get('data', [])
    
    for hr in hr_list:
        if hr is None:
            continue
        for zone, (low, high) in zones.items():
            if low < hr <= high:
                zone_time[zone] += 1
                break
    
    return zone_time, zones

def format_pr_list(segment_efforts):
    """Format PR segments, excluding first-time efforts."""
    pr_segments = []
    
    for effort in segment_efforts:
        pr_rank = effort.get('pr_rank')
        if pr_rank and pr_rank > 1:  # Only include if NOT first time (rank 2+)
            elapsed = effort['elapsed_time']
            mins = elapsed // 60
            secs = elapsed % 60
            pr_segments.append({
                'name': effort['name'],
                'rank': pr_rank,
                'time': f"{mins}:{secs:02d}"
            })
    
    return pr_segments

def generate_analysis_message(activity, hr_zones_data, ftp=192):
    """Generate the analysis message text."""
    # Basic metrics
    name = activity['name']
    date = activity['start_date_local'][:10]
    duration_min = activity['moving_time'] // 60
    distance_km = activity['distance'] / 1000
    
    avg_power = activity.get('average_watts', 0)
    np = activity.get('weighted_average_watts', 0) or avg_power
    max_power = activity.get('max_watts', 0)
    vi = round(np / avg_power, 2) if avg_power else 0
    
    avg_hr = activity.get('average_heartrate', 0)
    max_hr = activity.get('max_heartrate', 0)
    
    suffer_score = activity.get('suffer_score', 0)
    avg_cadence = activity.get('average_cadence', 0)
    elevation = activity.get('total_elevation_gain', 0)
    
    # Calculate intensity
    if ftp and np:
        intensity_pct = round((np / ftp) * 100)
        tss = round((duration_min / 60) * np * (np / ftp) / (ftp * 36) * 100, 0)
    else:
        intensity_pct = 0
        tss = 0
    
    # Format HR zones
    hr_zone_text = ""
    if hr_zones_data:
        zone_time, zones = hr_zones_data
        total_time = sum(zone_time.values())
        
        zone_names = {
            1: "Recovery",
            2: "Endurance", 
            3: "Tempo",
            4: "Threshold",
            5: "VO2max"
        }
        
        for zone in range(1, 6):
            if zone_time[zone] > 0:
                minutes = zone_time[zone] // 60
                percent = round((zone_time[zone] / total_time * 100), 0) if total_time > 0 else 0
                zone_range = zones[zone]
                emoji = "💥" if zone == 5 else "🔥" if zone == 4 else ""
                hr_zone_text += f"• Zone {zone} ({zone_names[zone]}): **{minutes} min** ({percent}%) {emoji}\n"
    
    # PRs
    pr_list = format_pr_list(activity.get('segment_efforts', []))
    pr_text = ""
    if pr_list:
        pr_text = f"🎯 **PERSONAL RECORDS - {len(pr_list)} PR{'s' if len(pr_list) > 1 else ''}!**\n\n"
        for pr in pr_list:
            pr_text += f"🏆 **{pr['name']}** - {pr['time']} (PR #{pr['rank']})\n"
        pr_text += "\n---\n\n"
    
    # Build message
    message = f"""🏁 **Ride Complete! - {name}**

📅 {date} | ⏱️ {duration_min} min | 📏 {distance_km:.1f} km

---

⚡ **POWER ANALYSIS:**
• Average: **{avg_power:.0f}W** ({round(avg_power/ftp*100)}% FTP)
• Normalized: **{np:.0f}W** ({intensity_pct}% FTP) 
• Max: **{max_power:.0f}W** ({round(max_power/ftp*100)}% FTP)
• Variability Index: **{vi}**

---

❤️ **HEART RATE ZONES:**
{hr_zone_text}
• Average: **{avg_hr:.0f} bpm** 
• Max: **{max_hr:.0f} bpm**

---

{pr_text}💡 **PERFORMANCE INSIGHTS:**

**Training Load:**
• Estimated TSS: ~{tss:.0f}
• Suffer Score: {suffer_score:.0f}

**Ride Stats:**
• Avg Cadence: {avg_cadence:.0f} rpm
• Elevation: {elevation:.0f}m

---

🎖️ Great work! 💪🥚"""
    
    return message

def send_telegram_message(message, chat_id=None):
    """Send message via Clawdbot."""
    # Try to get chat ID from environment or config
    if not chat_id:
        chat_id = os.environ.get('STRAVA_TELEGRAM_CHAT_ID')
    
    if not chat_id:
        print("No Telegram chat ID configured. Set STRAVA_TELEGRAM_CHAT_ID environment variable.")
        print("\nGenerated message:")
        print(message)
        return
    
    # Use clawdbot message tool via subprocess
    # This assumes the skill is running within Clawdbot context
    print(f"Sending message to chat ID: {chat_id}")
    print(message)

def main():
    parser = argparse.ArgumentParser(description='Analyze Strava ride and send notification')
    parser.add_argument('activity_id', type=int, help='Strava activity ID')
    parser.add_argument('--telegram-chat-id', help='Telegram chat ID for notifications')
    parser.add_argument('--ftp', type=int, default=192, help='FTP for calculations')
    args = parser.parse_args()
    
    config = load_config()
    
    # Fetch activity details
    print(f"Fetching activity {args.activity_id}...")
    activity = get_activity_details(config, args.activity_id)
    
    # Get HR zones
    hr_streams = get_hr_streams(config, args.activity_id)
    hr_zones_data = calculate_hr_zones(hr_streams, activity.get('max_heartrate', 170)) if hr_streams else None
    
    # Generate message
    message = generate_analysis_message(activity, hr_zones_data, args.ftp)
    
    # Send notification
    send_telegram_message(message, args.telegram_chat_id)

if __name__ == '__main__':
    main()
```

### scripts/analyze_rides.py

```python
#!/usr/bin/env python3
"""
Analyze Strava rides and generate performance insights.
"""
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
import requests
import time

CONFIG_PATH = Path.home() / ".config" / "strava" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def refresh_token_if_needed(config):
    """Refresh access token if expired."""
    if config['expires_at'] < time.time():
        print("Refreshing access token...")
        url = "https://www.strava.com/oauth/token"
        data = {
            'client_id': config['client_id'],
            'client_secret': config['client_secret'],
            'refresh_token': config['refresh_token'],
            'grant_type': 'refresh_token'
        }
        
        response = requests.post(url, data=data)
        response.raise_for_status()
        
        token_data = response.json()
        config['access_token'] = token_data['access_token']
        config['refresh_token'] = token_data['refresh_token']
        config['expires_at'] = token_data['expires_at']
        
        # Save updated config
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f, indent=2)
    
    return config

def get_activities(config, days=90):
    """Fetch activities from Strava."""
    config = refresh_token_if_needed(config)
    
    url = "https://www.strava.com/api/v3/athlete/activities"
    headers = {'Authorization': f"Bearer {config['access_token']}"}
    
    # Get activities after a certain date
    after_timestamp = int((datetime.now() - timedelta(days=days)).timestamp())
    
    params = {
        'after': after_timestamp,
        'per_page': 100
    }
    
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    
    activities = response.json()
    
    # Filter for virtual rides
    virtual_rides = [a for a in activities if a.get('type') == 'VirtualRide']
    
    return virtual_rides

def analyze_activity(activity):
    """Extract key metrics from an activity."""
    return {
        'id': activity.get('id'),
        'name': activity.get('name'),
        'date': activity.get('start_date_local'),
        'duration': activity.get('moving_time', 0) / 60,  # minutes
        'distance': activity.get('distance', 0) / 1000,  # km
        'avg_power': activity.get('average_watts'),
        'weighted_avg_power': activity.get('weighted_average_watts'),
        'max_power': activity.get('max_watts'),
        'avg_hr': activity.get('average_heartrate'),
        'max_hr': activity.get('max_heartrate'),
        'suffer_score': activity.get('suffer_score'),
        'calories': activity.get('calories'),
        'elevation_gain': activity.get('total_elevation_gain'),
        'avg_cadence': activity.get('average_cadence'),
        'has_heartrate': activity.get('has_heartrate', False),
        'device_watts': activity.get('device_watts', False),
    }

def calculate_tss(duration_hours, normalized_power, ftp):
    """Calculate Training Stress Score."""
    if not normalized_power or not ftp or ftp == 0:
        return None
    
    intensity_factor = normalized_power / ftp
    tss = (duration_hours * normalized_power * intensity_factor) / (ftp * 36) * 100
    return round(tss, 1)

def analyze_fitness_trends(rides, estimated_ftp=190):
    """Calculate fitness metrics and trends."""
    if not rides:
        return None
    
    # Sort by date
    rides_sorted = sorted(rides, key=lambda x: x['date'])
    
    # Calculate TSS for each ride
    for ride in rides_sorted:
        duration_hours = ride['duration'] / 60
        np = ride.get('weighted_avg_power') or ride.get('avg_power')
        ride['tss'] = calculate_tss(duration_hours, np, estimated_ftp)
    
    # Recent periods
    recent_7d = [r for r in rides_sorted if r['date'] >= (datetime.now() - timedelta(days=7)).isoformat()]
    recent_28d = [r for r in rides_sorted if r['date'] >= (datetime.now() - timedelta(days=28)).isoformat()]
    
    # Power statistics
    powers_all = [r['avg_power'] for r in rides_sorted if r.get('avg_power')]
    powers_recent = [r['avg_power'] for r in recent_28d if r.get('avg_power')]
    
    avg_power_all = sum(powers_all) / len(powers_all) if powers_all else 0
    avg_power_recent = sum(powers_recent) / len(powers_recent) if powers_recent else 0
    
    # TSS statistics
    tss_values = [r['tss'] for r in rides_sorted if r.get('tss')]
    total_tss = sum(tss_values)
    
    return {
        'total_rides': len(rides),
        'total_duration_hours': sum(r['duration'] for r in rides) / 60,
        'total_distance_km': sum(r['distance'] for r in rides),
        'total_tss': total_tss,
        'avg_power_all_time': round(avg_power_all),
        'avg_power_recent_28d': round(avg_power_recent),
        'rides_last_7d': len(recent_7d),
        'rides_last_28d': len(recent_28d),
        'power_trend': 'improving' if avg_power_recent > avg_power_all else 'declining' if avg_power_recent < avg_power_all else 'stable',
        'estimated_ftp': estimated_ftp
    }

def main():
    import argparse
    parser = argparse.ArgumentParser(description='Analyze Strava rides')
    parser.add_argument('--days', type=int, default=90, help='Number of days to analyze')
    parser.add_argument('--ftp', type=int, default=190, help='Estimated FTP for TSS calculation')
    parser.add_argument('--json', action='store_true', help='Output JSON')
    args = parser.parse_args()
    
    config = load_config()
    
    print(f"Fetching activities from last {args.days} days...")
    rides = get_activities(config, args.days)
    
    print(f"Found {len(rides)} virtual rides")
    
    # Analyze each ride
    analyzed_rides = [analyze_activity(r) for r in rides]
    
    # Calculate fitness metrics
    fitness = analyze_fitness_trends(analyzed_rides, args.ftp)
    
    if args.json:
        output = {
            'rides': analyzed_rides,
            'fitness': fitness
        }
        print(json.dumps(output, indent=2))
    else:
        if fitness:
            print("\n=== Fitness Summary ===")
            print(f"Total rides: {fitness['total_rides']}")
            print(f"Total duration: {fitness['total_duration_hours']:.1f} hours")
            print(f"Total distance: {fitness['total_distance_km']:.1f} km")
            print(f"Total TSS: {fitness['total_tss']:.0f}")
            print(f"Average power (all): {fitness['avg_power_all_time']}W")
            print(f"Average power (28d): {fitness['avg_power_recent_28d']}W")
            print(f"Power trend: {fitness['power_trend']}")
            print(f"Estimated FTP: {fitness['estimated_ftp']}W")
            print(f"\nRecent activity:")
            print(f"  Last 7 days: {fitness['rides_last_7d']} rides")
            print(f"  Last 28 days: {fitness['rides_last_28d']} rides")
            
            print("\n=== Recent Rides ===")
            for ride in analyzed_rides[-5:]:
                print(f"\n{ride['date'][:10]} - {ride['name']}")
                print(f"  Duration: {ride['duration']:.0f} min")
                if ride.get('avg_power'):
                    print(f"  Avg Power: {ride['avg_power']:.0f}W")
                if ride.get('tss'):
                    print(f"  TSS: {ride['tss']:.0f}")

if __name__ == '__main__':
    main()
```

### scripts/auto_analyze_new_rides.sh

```shell
#!/bin/bash
# Automatically check for and analyze new Strava rides

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="$HOME/.cache/strava/monitor.log"

mkdir -p "$(dirname "$LOG_FILE")"

echo "[$(date)] Checking for new rides..." >> "$LOG_FILE"

# Make sure scripts are executable
chmod +x "$SCRIPT_DIR"/*.py

# Check for new rides
NEW_RIDES=$("$SCRIPT_DIR/monitor_new_rides.py" 2>&1)
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo "[$(date)] Error checking for rides: $NEW_RIDES" >> "$LOG_FILE"
    exit 1
fi

echo "$NEW_RIDES" >> "$LOG_FILE"

# Extract ride IDs
RIDE_IDS=$(echo "$NEW_RIDES" | grep "^NEW_RIDE:" | cut -d: -f2)

if [ -z "$RIDE_IDS" ]; then
    echo "[$(date)] No new rides found" >> "$LOG_FILE"
    exit 0
fi

# Analyze each new ride
for RIDE_ID in $RIDE_IDS; do
    echo "[$(date)] Analyzing ride $RIDE_ID..." >> "$LOG_FILE"
    
    # Call analysis script
    # STRAVA_TELEGRAM_CHAT_ID should be set in environment or config
    "$SCRIPT_DIR/analyze_and_notify.py" "$RIDE_ID" >> "$LOG_FILE" 2>&1
    
    if [ $? -eq 0 ]; then
        echo "[$(date)] Successfully analyzed and notified: $RIDE_ID" >> "$LOG_FILE"
    else
        echo "[$(date)] Error analyzing ride $RIDE_ID" >> "$LOG_FILE"
    fi
done

echo "[$(date)] Monitoring check complete" >> "$LOG_FILE"
```

### scripts/cache_manager.py

```python
#!/usr/bin/env python3
"""
Manage local cache of Strava activities.
"""
import json
from pathlib import Path
from datetime import datetime

CACHE_DIR = Path.home() / ".cache" / "strava"
ACTIVITIES_CACHE = CACHE_DIR / "activities.json"
LAST_SYNC_FILE = CACHE_DIR / "last_sync.txt"

def ensure_cache_dir():
    """Create cache directory if it doesn't exist."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

def load_cached_activities():
    """Load activities from cache."""
    ensure_cache_dir()
    if not ACTIVITIES_CACHE.exists():
        return []
    
    with open(ACTIVITIES_CACHE) as f:
        return json.load(f)

def save_activities_to_cache(activities):
    """Save activities to cache."""
    ensure_cache_dir()
    with open(ACTIVITIES_CACHE, 'w') as f:
        json.dump(activities, f, indent=2)
    
    # Update last sync time
    with open(LAST_SYNC_FILE, 'w') as f:
        f.write(datetime.now().isoformat())

def get_last_sync_time():
    """Get the last sync timestamp."""
    if not LAST_SYNC_FILE.exists():
        return None
    
    with open(LAST_SYNC_FILE) as f:
        return f.read().strip()

def update_cache_with_new_activities(new_activities):
    """Merge new activities into cache, avoiding duplicates."""
    cached = load_cached_activities()
    cached_ids = {a['id'] for a in cached}
    
    # Add only new activities
    for activity in new_activities:
        if activity['id'] not in cached_ids:
            cached.insert(0, activity)  # Add to front (most recent first)
    
    # Sort by start date (most recent first)
    cached.sort(key=lambda x: x['start_date'], reverse=True)
    
    save_activities_to_cache(cached)
    return cached

def get_activity_by_id(activity_id):
    """Get a specific activity from cache."""
    cached = load_cached_activities()
    for activity in cached:
        if activity['id'] == activity_id:
            return activity
    return None

if __name__ == '__main__':
    # Test cache functions
    print(f"Cache directory: {CACHE_DIR}")
    print(f"Last sync: {get_last_sync_time()}")
    print(f"Cached activities: {len(load_cached_activities())}")
```

### scripts/complete_auth.py

```python
#!/usr/bin/env python3
"""
Complete Strava OAuth by exchanging authorization code for tokens.
"""
import json
import sys
from pathlib import Path
import requests

CONFIG_PATH = Path.home() / ".config" / "strava" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def exchange_token(config, auth_code):
    """Exchange authorization code for access token."""
    url = "https://www.strava.com/oauth/token"
    
    data = {
        'client_id': config['client_id'],
        'client_secret': config['client_secret'],
        'code': auth_code,
        'grant_type': 'authorization_code'
    }
    
    response = requests.post(url, data=data)
    response.raise_for_status()
    
    return response.json()

def save_tokens(config, token_response):
    """Save access and refresh tokens to config."""
    config['access_token'] = token_response['access_token']
    config['refresh_token'] = token_response['refresh_token']
    config['expires_at'] = token_response['expires_at']
    config['athlete'] = token_response['athlete']
    
    with open(CONFIG_PATH, 'w') as f:
        json.dump(config, f, indent=2)
    
    CONFIG_PATH.chmod(0o600)

def main():
    if len(sys.argv) < 2:
        print("Usage: complete_auth.py <authorization_code>", file=sys.stderr)
        sys.exit(1)
    
    auth_code = sys.argv[1]
    config = load_config()
    
    print("Exchanging authorization code for tokens...")
    token_response = exchange_token(config, auth_code)
    
    print("Saving tokens...")
    save_tokens(config, token_response)
    
    athlete = token_response['athlete']
    print(f"\n✓ Authentication complete!")
    print(f"  Athlete: {athlete['firstname']} {athlete['lastname']}")
    print(f"  ID: {athlete['id']}")
    print(f"\nYou can now use the Strava API!")

if __name__ == '__main__':
    main()
```

### scripts/get_latest_ride.py

```python
#!/usr/bin/env python3
"""
Get the latest virtual ride from Strava.
"""
import json
import sys
from pathlib import Path
import requests
import time

CONFIG_PATH = Path.home() / ".config" / "strava" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found. Run scripts/setup.sh first.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def refresh_token_if_needed(config):
    """Refresh access token if expired."""
    if config['expires_at'] < time.time():
        url = "https://www.strava.com/oauth/token"
        data = {
            'client_id': config['client_id'],
            'client_secret': config['client_secret'],
            'refresh_token': config['refresh_token'],
            'grant_type': 'refresh_token'
        }
        
        response = requests.post(url, data=data)
        response.raise_for_status()
        
        token_data = response.json()
        config['access_token'] = token_data['access_token']
        config['refresh_token'] = token_data['refresh_token']
        config['expires_at'] = token_data['expires_at']
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f, indent=2)
    
    return config

def get_latest_activity(config):
    config = refresh_token_if_needed(config)
    
    url = "https://www.strava.com/api/v3/athlete/activities"
    headers = {'Authorization': f"Bearer {config['access_token']}"}
    params = {'per_page': 20}
    
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    
    activities = response.json()
    
    # Find latest virtual ride
    for activity in activities:
        if activity.get('type') == 'VirtualRide':
            return activity
    
    return None

def main():
    config = load_config()
    activity = get_latest_activity(config)
    
    if activity:
        print(json.dumps(activity, indent=2))
    else:
        print("No virtual rides found", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/monitor_new_rides.py

```python
#!/usr/bin/env python3
"""
Monitor for new Strava rides and send analysis.
"""
import json
import sys
from pathlib import Path
import requests
import time
from cache_manager import load_cached_activities, update_cache_with_new_activities

CONFIG_PATH = Path.home() / ".config" / "strava" / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("Error: Configuration not found.", file=sys.stderr)
        sys.exit(1)
    
    with open(CONFIG_PATH) as f:
        return json.load(f)

def refresh_token_if_needed(config):
    """Refresh access token if expired."""
    if config['expires_at'] < time.time():
        url = "https://www.strava.com/oauth/token"
        data = {
            'client_id': config['client_id'],
            'client_secret': config['client_secret'],
            'refresh_token': config['refresh_token'],
            'grant_type': 'refresh_token'
        }
        
        response = requests.post(url, data=data)
        response.raise_for_status()
        
        token_data = response.json()
        config['access_token'] = token_data['access_token']
        config['refresh_token'] = token_data['refresh_token']
        config['expires_at'] = token_data['expires_at']
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f, indent=2)
    
    return config

def fetch_recent_activities(config, limit=10):
    """Fetch recent activities from Strava."""
    config = refresh_token_if_needed(config)
    
    url = "https://www.strava.com/api/v3/athlete/activities"
    headers = {'Authorization': f"Bearer {config['access_token']}"}
    params = {'per_page': limit}
    
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    
    return response.json()

def find_new_virtual_rides():
    """Check for new virtual rides since last check."""
    config = load_config()
    
    # Get cached activities
    cached = load_cached_activities()
    cached_ids = {a['id'] for a in cached}
    
    # Fetch recent activities
    recent = fetch_recent_activities(config, limit=20)
    
    # Find new virtual rides
    new_rides = []
    for activity in recent:
        if activity['id'] not in cached_ids and activity.get('type') == 'VirtualRide':
            new_rides.append(activity)
    
    # Update cache
    if new_rides:
        update_cache_with_new_activities(recent)
    
    return new_rides

def main():
    try:
        new_rides = find_new_virtual_rides()
        
        if new_rides:
            print(f"Found {len(new_rides)} new virtual ride(s):")
            for ride in new_rides:
                print(f"  - {ride['name']} ({ride['id']})")
            
            # Output ride IDs for processing
            for ride in new_rides:
                print(f"NEW_RIDE:{ride['id']}")
        else:
            print("No new rides found")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/setup.sh

```shell
#!/bin/bash
# Setup Strava API OAuth

CONFIG_DIR="$HOME/.config/strava"
CONFIG_FILE="$CONFIG_DIR/config.json"

mkdir -p "$CONFIG_DIR"

echo "=== Strava API Setup ==="
echo ""
echo "First, create a Strava API application:"
echo "Visit: https://www.strava.com/settings/api"
echo ""
echo "Application settings:"
echo "  - Name: Clawdbot"
echo "  - Category: Data Importer"  
echo "  - Website: http://localhost"
echo "  - Authorization Callback Domain: localhost"
echo ""

read -p "Enter your Client ID: " CLIENT_ID
read -p "Enter your Client Secret: " CLIENT_SECRET

# Save initial config
cat > "$CONFIG_FILE" << EOF
{
  "client_id": "$CLIENT_ID",
  "client_secret": "$CLIENT_SECRET",
  "redirect_uri": "http://localhost:8080/callback"
}
EOF

chmod 600 "$CONFIG_FILE"

# Generate OAuth URL
OAUTH_URL="https://www.strava.com/oauth/authorize?client_id=${CLIENT_ID}&redirect_uri=http://localhost:8080/callback&response_type=code&scope=activity:read_all,profile:read_all"

echo ""
echo "✓ Configuration initialized"
echo ""
echo "Next step: Authorize the application"
echo ""
echo "Visit this URL in your browser:"
echo "$OAUTH_URL"
echo ""
echo "After authorizing, you'll be redirected to localhost:8080/callback?code=..."
echo "Copy the 'code' parameter from the URL and run:"
echo ""
echo "  scripts/complete_auth.py YOUR_CODE_HERE"
echo ""
```

