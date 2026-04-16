---
name: living-room-smoke-detector
description: Simple smoke/fire detector for living room. Queries Dirigera air sensor every 5 minutes, detects dangerous PM2.5 over 250 or CO2 over 2000 levels, and broadcasts emergency alert on Mac speaker continuously until air quality normalizes. Acts as backup to regular smoke alarms.
---

# Living Room Smoke Detector

A simple, focused smoke and fire detection system that monitors the living room ALPSTUGA air sensor via the Dirigera hub.

## What It Does

- **Queries Dirigera directly** every 5 minutes (not from database)
- **Simple state only** - keeps just the latest reading, no history
- **Detects danger:** PM2.5 > 250 µg/m³ OR CO2 > 2000 ppm
- **Continuous alert** - plays "Attention! Abnormal smoke level detected" on Mac speaker
- **Loops until cleared** - keeps playing every 5 seconds until air quality normalizes
- **Backup smoke alarm** - works alongside your regular smoke detector

## Setup

### 1. Copy Alert Sound (optional)

If you already have the alert sound from the air monitor skill:

```bash
cp ~/.openclaw/workspace/skills/living-room-air-monitor/data/smoke_alert_message.mp3 \
   ~/.openclaw/workspace/skills/living-room-smoke-detector/data/alert.mp3
```

Otherwise it will auto-generate on first run.

### 2. Cron Setup

Add to crontab to check every 5 minutes:

```bash
*/5 * * * * /opt/homebrew/bin/python3 /Users/macmini/.openclaw/workspace/skills/living-room-smoke-detector/scripts/smoke_detector.py >> /tmp/smoke_detector.log 2>&1
```

## Usage

### Manual Check

```bash
python3 ~/.openclaw/workspace/skills/living-room-smoke-detector/scripts/smoke_detector.py
```

### View Status

```bash
# Latest reading
cat ~/.openclaw/workspace/skills/living-room-smoke-detector/data/detector_state.json

# Log
tail -f /tmp/smoke_detector.log
```

## How It Works

1. **Cron triggers** every 5 minutes
2. **Fetches data** directly from Dirigera hub
3. **Checks thresholds:**
   - PM2.5 > 250 µg/m³ (smoke particles)
   - CO2 > 2000 ppm (combustion byproduct)
4. **If danger detected:**
   - Saves state (alert_active = true)
   - Enters alert loop
   - Plays alert sound every 5 seconds
   - Re-checks sensor between plays
   - **Exits loop** when air clears
5. **If normal:** Updates state and exits

## State File

`data/detector_state.json`:

```json
{
  "latest_reading": {
    "pm25": 3,
    "co2": 525,
    "time": "2026-02-25T20:30:00"
  },
  "alert_active": false,
  "last_check": "2026-02-25T20:30:00"
}
```

## Alert Behavior

When danger is detected:
- Mac speaker plays: *"Attention! Abnormal smoke level detected"*
- Waits 5 seconds
- Checks sensor again
- Repeats until PM2.5 ≤ 250 AND CO2 ≤ 2000
- **Press Ctrl+C** to stop manually if needed

## Files

| File | Purpose |
|------|---------|
| `scripts/smoke_detector.py` | Main detection script |
| `data/alert.mp3` | Alert sound file |
| `data/detector_state.json` | Latest reading and status |

## Dependencies

- Python 3.x
- Dirigera hub access (192.168.1.100)
- Auth token at `~/.openclaw/workspace/.dirigera_token`
- macOS `afplay` (built-in)
- `say` and `ffmpeg` (for alert generation)

## Differences from Air Monitor Skill

| Feature | Air Monitor | Smoke Detector |
|---------|-------------|----------------|
| Data storage | Full SQLite database | Latest reading only |
| Query source | Database | Dirigera directly |
| Frequency | Every 2 min | Every 5 min |
| Purpose | History + charts | Immediate alerting |
| Alert | Single play | Continuous loop |
| Complexity | Multi-feature | Single-purpose |

Use **both** for complete coverage: air monitor for data logging, smoke detector for focused alerting.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "maverick-2",
  "slug": "living-room-smoke-detector",
  "displayName": "Living Room Smoke Detector",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772012236387,
    "commit": "https://github.com/openclaw/skills/commit/d51fdb9c836b08b31e9f3e4911ded92876ef8805"
  },
  "history": []
}
```

### data/detector_state.json

```json
{"latest_reading": {"pm25": 4, "co2": 521, "time": "2026-02-25T20:35:00.647415"}, "alert_active": false, "last_check": "2026-02-25T20:35:00.647631"}
```

### scripts/smoke_detector.py

```python
#!/usr/bin/env python3
"""
Living Room Smoke Detector
Simple smoke/fire detection using Dirigera air sensor.
Queries sensor every 5 minutes, broadcasts alert on Mac speaker if danger detected.
"""

import os
import sys
import json
import time
import subprocess
import urllib.request
import ssl
from datetime import datetime

# Paths
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(SKILL_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

STATE_FILE = os.path.join(DATA_DIR, "detector_state.json")
ALERT_SOUND_PATH = os.path.join(DATA_DIR, "alert.mp3")
TOKEN_FILE = os.path.expanduser("~/.openclaw/workspace/.dirigera_token")

# Settings
HUB_IP = "192.168.1.100"
PM25_THRESHOLD = 250
CO2_THRESHOLD = 2000
ALERT_INTERVAL = 5  # seconds between alert plays

# Load or create state
def load_state():
    try:
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
    except:
        pass
    return {
        'latest_reading': None,
        'alert_active': False,
        'last_check': None
    }

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

# Fetch current air data from Dirigera
def fetch_air_data():
    try:
        with open(TOKEN_FILE, 'r') as f:
            token = f.read().strip()
    except:
        print("❌ No token file")
        return None
    
    url = f"https://{HUB_IP}:8443/v1/devices"
    headers = {"Authorization": f"Bearer {token}"}
    
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, context=ssl_context, timeout=10) as response:
            devices = json.loads(response.read().decode('utf-8'))
            
            for device in devices:
                if device.get('deviceType') == 'environmentSensor':
                    attrs = device.get('attributes', {})
                    room = device.get('room', {}).get('name', '')
                    
                    if room.lower() == 'living room':
                        return {
                            'pm25': attrs.get('currentPM25'),
                            'co2': attrs.get('currentCO2'),
                            'time': datetime.now().isoformat()
                        }
    except Exception as e:
        print(f"❌ Fetch error: {e}")
    
    return None

# Check if alert needed
def check_danger(reading):
    if not reading:
        return False
    pm25 = reading.get('pm25')
    co2 = reading.get('co2')
    
    if pm25 is None or co2 is None:
        return False
    
    return pm25 > PM25_THRESHOLD or co2 > CO2_THRESHOLD

# Play alert sound
def play_alert():
    try:
        subprocess.run(['afplay', ALERT_SOUND_PATH], timeout=15, check=True)
        return True
    except:
        return False

# Generate alert sound if missing
def ensure_alert_sound():
    if os.path.exists(ALERT_SOUND_PATH):
        return True
    
    print("Generating alert sound...")
    try:
        aiff = "/tmp/alert.aiff"
        subprocess.run(['say', '-v', 'Samantha', '-o', aiff, 
                       "Attention! Abnormal smoke level detected."], 
                      check=True, capture_output=True)
        subprocess.run(['ffmpeg', '-y', '-i', aiff, '-ar', '44100', 
                       '-ac', '2', '-b:a', '192k', ALERT_SOUND_PATH],
                      check=True, capture_output=True)
        os.remove(aiff)
        return True
    except:
        return False

# Main alert loop - plays continuously until air clears
def alert_loop(state):
    print("🚨 DANGER! Entering alert loop...")
    print("   Press Ctrl+C to stop manually")
    
    play_count = 0
    
    try:
        while True:
            play_count += 1
            print(f"   Alert #{play_count}", end=" ")
            
            if play_alert():
                print("✅")
            else:
                print("❌")
            
            time.sleep(ALERT_INTERVAL)
            
            # Check if air cleared
            reading = fetch_air_data()
            if reading:
                state['latest_reading'] = reading
                save_state(state)
                
                pm25 = reading.get('pm25', 0)
                co2 = reading.get('co2', 0)
                print(f"   Check: PM2.5={pm25}, CO2={co2}")
                
                if not check_danger(reading):
                    print("✅ Air cleared! Exiting alert loop.")
                    break
                    
    except KeyboardInterrupt:
        print("\n⚠️ Alert loop interrupted")
    
    return play_count

# Main function
def main():
    print("=" * 50)
    print("🔥 LIVING ROOM SMOKE DETECTOR")
    print("=" * 50)
    print(f"Thresholds: PM2.5 >{PM25_THRESHOLD}, CO2 >{CO2_THRESHOLD}")
    print()
    
    # Ensure alert sound exists
    if not ensure_alert_sound():
        print("❌ Failed to create alert sound")
        sys.exit(1)
    
    # Load state
    state = load_state()
    
    # Fetch current reading
    print("Checking sensor...")
    reading = fetch_air_data()
    
    if not reading:
        print("❌ Failed to read sensor")
        sys.exit(1)
    
    # Save latest reading
    state['latest_reading'] = reading
    pm25 = reading.get('pm25', 0)
    co2 = reading.get('co2', 0)
    
    print(f"Reading: PM2.5={pm25} µg/m³, CO2={co2} ppm")
    
    # Check for danger
    if check_danger(reading):
        state['alert_active'] = True
        save_state(state)
        
        # Run alert loop
        plays = alert_loop(state)
        print(f"Total alerts played: {plays}")
        
        # Clear alert
        state['alert_active'] = False
        print("📢 Alert cleared")
    else:
        print("✅ Air quality normal")
        state['alert_active'] = False
    
    # Save final state
    state['last_check'] = datetime.now().isoformat()
    save_state(state)
    print(f"Last check: {state['last_check']}")

if __name__ == "__main__":
    main()
```

