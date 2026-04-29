---
name: garmin
description: Integrate with Garmin Connect to fetch and analyze deep fitness metrics including sleep, body battery, resting heart rate, stress, and training status. Use this skill for enhanced training insights, recovery-aware nudges, and daily health summaries.
---
# Garmin Connect Integration Skill

Deep fitness metrics from Garmin Connect for enhanced training insights and recovery-aware nudges.

## Features

- **Training Status:** Recovery time, training load, VO2 max
- **Sleep Analysis:** Duration, quality, sleep stages
- **Body Battery:** Energy levels throughout day
- **Daily Readiness:** Is Brian recovered enough to train hard?
- **Heart Rate:** Resting HR trends, stress levels
- **Activity Details:** More detailed metrics than Strava

## Why Garmin + Strava?

**Strava:** Social, activities, segments, ride tracking  
**Garmin:** Physiological metrics, recovery, sleep, training load

Combined = Smart nudges that respect recovery status!

## Setup

### 1. Install Dependencies

```bash
pip3 install garminconnect --break-system-packages
# Or using a virtual environment (recommended):
# python3 -m venv ./venv
# source ./venv/bin/activate
# pip install garminconnect
```

### 2. Store Credentials in 1Password

Create a new "Login" item in your 1Password vault (e.g., "Personal") with the following details:

*   **Title:** `Garmin Connect` (or a custom name you prefer)
*   **Username:** Your Garmin Connect email address
*   **Password:** Your Garmin Connect password

If you use a custom title or a different vault, set the `GARMIN_1P_ITEM_NAME` and `GARMIN_1P_VAULT` environment variables before running the scripts.
Example:
```bash
export GARMIN_1P_ITEM_NAME="My Garmin Login"
export GARMIN_1P_VAULT="MyFamilyVault"
```

Ensure your `OP_SERVICE_ACCOUNT_TOKEN` is set up for 1Password CLI authentication:
```bash
export OP_SERVICE_ACCOUNT_TOKEN=$(cat ~/.config/op/service-account-token)
```

### 3. Test Connection

```bash
./scripts/garmin-login.sh
```

## Usage

### Get Today's Stats

```bash
./scripts/get-stats.sh
```

Returns:
- Body battery (current/forecast)
- Sleep last night
- Training status
- Recovery time remaining
- Resting heart rate

### Get Sleep Data

```bash
./scripts/get-sleep.sh [days_back]
```

Returns sleep duration, quality, stages for last N days.

### Check Recovery Status

```bash
./scripts/check-recovery.sh
```

Returns whether Brian is recovered enough for hard training.

## Integration with Strava Nudges

**Enhanced decision logic:**

Before nudging for a hard workout:
1. Check Garmin recovery time
2. Check body battery level
3. Check sleep quality last night
4. Adjust intensity recommendation

**Example:**
- Strava says: "Thursday tempo ride"
- Garmin says: "Recovery time: 24h, body battery: 45%"
- Nudge becomes: "Thursday ride scheduled, but recovery still needed. Easy Zone 2 instead of tempo today?"

## Data Structure

### Stats Object
```json
{
  "body_battery": {
    "current": 75,
    "charged": true,
    "forecast": 85
  },
  "sleep": {
    "duration_hours": 7.2,
    "quality": "good",
    "deep_sleep_hours": 1.8,
    "rem_hours": 1.5
  },
  "training_status": {
    "status": "productive",
    "vo2_max": 52,
    "recovery_time_hours": 12
  },
  "heart_rate": {
    "resting": 48,
    "current": 62,
    "stress_level": 25
  }
}
```

## Smart Nudge Enhancement Examples

### Scenario 1: Poor Sleep + Hard Workout Day
**Without Garmin:** "Thursday tempo ride time!"  
**With Garmin:** "You only got 5 hours sleep last night. Maybe take today easy? Light Zone 2 or rest."

### Scenario 2: Recovered + Good Conditions
**Without Garmin:** "Tuesday ride day"  
**With Garmin:** "Fully recovered (body battery 85%, 8h sleep) + perfect weather. Great day for that tempo ride! 🚴"

### Scenario 3: High Stress Day
**Without Garmin:** "Evening gym time!"  
**With Garmin:** "Stress level high today (68). Maybe skip gym and prioritize recovery?"

## Morning Briefing Enhancement

**Current:**
```
🚴 Fitness Update:
Last ride: 2 days ago
This week: 3 rides, 87km
```

**With Garmin:**
```
🚴 Fitness Update:
**Sleep:** 7.5h (good quality, 2h deep)
**Recovery:** ✅ Fully recovered
**Body Battery:** 82% (charged overnight)
**Resting HR:** 48 bpm (normal)

Last ride: 2 days ago
This week: 3 rides, 87km
**Training Status:** Productive (VO2 max: 52)
```

## Configuration

Edit `config.json` (create if it doesn't exist):
```json
{
  "recovery_thresholds": {
    "body_battery_low": 40,
    "body_battery_good": 70,
    "min_sleep_hours": 6.5,
    "max_recovery_time_hours": 12
  },
  "nudge_modifications": {
    "respect_recovery": true,
    "downgrade_intensity_if_tired": true,
    "skip_gym_if_high_stress": true
  }
}
```
*Note: This `config.json` should be created in the skill's root directory (`/root/clawd/skills/garmin/`).*

## API Reference

Using `garminconnect` Python library:
- `get_stats()` - Daily stats summary
- `get_sleep_data()` - Sleep metrics
- `get_body_battery()` - Energy levels
- `get_training_status()` - Training load, recovery
- `get_heart_rates()` - HR data

Rate limits: No official limit, but be reasonable (cache data, don't spam).

## Dependencies

- Python 3.7+
- `garminconnect` library
- 1Password CLI (`op`)
- `jq` for JSON parsing (if needed by other scripts)

## Privacy

- ✅ Credentials stored in 1Password
- ✅ Session tokens cached temporarily in `/tmp/garmin-session/`
- ✅ Data queried on-demand, not stored long-term by the skill (though the system might cache in `/root/clawd/data/fitness/garmin/` as per TOOLS.md)
- ✅ No external sharing
- ✅ Read-only access to Garmin

## Future Enhancements

- Correlate sleep quality → work productivity
- Predict when Brian will be recovered
- Compare son's Garmin data (if he has one)
- Long-term trends (fitness improving?)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vegasbrianc",
  "slug": "garmin-connect-thebyteio",
  "displayName": "Garmin",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771539503385,
    "commit": "https://github.com/openclaw/skills/commit/b854107dd981c21a43a0faa99b27d5d44880b040"
  },
  "history": []
}
```

### scripts/cache-daily.sh

```shell
#!/bin/bash
# Cache today's Garmin metrics to local JSON file
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TODAY=$(date +%Y-%m-%d)
CACHE_DIR="${GARMIN_CACHE_DIR:-/root/clawd/data/fitness/garmin}"
CACHE_FILE="$CACHE_DIR/$TODAY.json"

mkdir -p "$CACHE_DIR"

STATS=$("$SCRIPT_DIR/get-stats.sh" 2>/dev/null)

if [ -z "$STATS" ] || echo "$STATS" | grep -q '"error"'; then
  echo "⚠️ Could not fetch Garmin data"
  exit 1
fi

CACHED=$(echo "$STATS" | jq ". + {cached_at: \"$(date -Iseconds)\", date: \"$TODAY\"}")
echo "$CACHED" > "$CACHE_FILE"

echo "✅ Cached Garmin data for $TODAY"
echo "$CACHED" | jq .
```

### scripts/garmin-login.sh

```shell
#!/bin/bash
# Garmin Connect authentication test
#
# Env vars (optional overrides):
#   GARMIN_1P_ITEM_NAME  - 1Password item title  (default: "Garmin Connect")
#   GARMIN_1P_VAULT      - 1Password vault        (default: "Personal")

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../venv/bin/activate"

GARMIN_1P_ITEM_NAME="${GARMIN_1P_ITEM_NAME:-Garmin Connect}"
GARMIN_1P_VAULT="${GARMIN_1P_VAULT:-Personal}"

export OP_SERVICE_ACCOUNT_TOKEN="${OP_SERVICE_ACCOUNT_TOKEN:-$(cat ~/.config/op/service-account-token 2>/dev/null)}"

EMAIL=$(op item get "$GARMIN_1P_ITEM_NAME" --vault "$GARMIN_1P_VAULT" --fields username 2>/dev/null)
PASSWORD=$(op item get "$GARMIN_1P_ITEM_NAME" --vault "$GARMIN_1P_VAULT" --fields password --reveal 2>/dev/null)

if [ -z "$EMAIL" ] || [ -z "$PASSWORD" ]; then
  echo "❌ Credentials not found: '$GARMIN_1P_ITEM_NAME' in vault '$GARMIN_1P_VAULT'"
  echo "   Set GARMIN_1P_ITEM_NAME / GARMIN_1P_VAULT if yours differ."
  exit 1
fi

mkdir -p /tmp/garmin-session

python - <<PYEOF
import sys, os
os.environ['GARMIN_EMAIL'] = "$EMAIL"
os.environ['GARMIN_PASSWORD'] = "$PASSWORD"

try:
    from garminconnect import Garmin
    client = Garmin(os.environ['GARMIN_EMAIL'], os.environ['GARMIN_PASSWORD'])
    client.login()
    client.garth.dump(dir_path='/tmp/garmin-session/')
    print(f"✅ Logged in as: {client.get_full_name()}")
except ImportError:
    print("❌ garminconnect not installed — pip install garminconnect")
    sys.exit(1)
except Exception as e:
    print(f"❌ Login failed: {e}")
    sys.exit(1)
PYEOF
```

### scripts/get-stats.py

```python
#!/usr/bin/env python3
"""Fetch current Garmin Connect daily stats."""

import json
import os
import subprocess
import sys
from datetime import datetime

VENV_PACKAGES = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    '..', 'venv', 'lib', 'python3.12', 'site-packages'
)
sys.path.insert(0, VENV_PACKAGES)

try:
    from garminconnect import Garmin, GarminConnectAuthenticationError
except ImportError:
    print(json.dumps({"error": "garminconnect not installed. Run: pip install garminconnect"}), file=sys.stderr)
    sys.exit(1)


def get_garmin_client():
    """Authenticate with Garmin Connect via 1Password credentials."""
    item_name = os.getenv("GARMIN_1P_ITEM_NAME", "Garmin Connect")
    vault = os.getenv("GARMIN_1P_VAULT", "Personal")
    op_token = os.getenv("OP_SERVICE_ACCOUNT_TOKEN")

    if not op_token:
        _die("OP_SERVICE_ACCOUNT_TOKEN not set")

    result = subprocess.run(
        ['op', 'item', 'get', item_name, '--vault', vault, '--format', 'json'],
        capture_output=True, text=True,
        env={**os.environ, 'OP_SERVICE_ACCOUNT_TOKEN': op_token}
    )
    if result.returncode != 0:
        _die(f"1Password lookup failed for '{item_name}': {result.stderr.strip()}")

    creds = json.loads(result.stdout)
    email = password = None
    for field in creds.get('fields', []):
        if field.get('id') == 'username':
            email = field.get('value')
        elif field.get('id') == 'password':
            password = field.get('value')

    if not email or not password:
        _die("Credentials incomplete in 1Password item")

    auth_dir = '/tmp/garmin-session/'
    os.makedirs(auth_dir, exist_ok=True)

    try:
        client = Garmin(email, password)
        client.login()
        client.garth.dump(dir_path=auth_dir)
        return client
    except GarminConnectAuthenticationError as e:
        _die(f"Auth failed: {e}")
    except Exception as e:
        _die(f"Login failed: {e}")


def _die(msg):
    print(json.dumps({"error": msg}), file=sys.stderr)
    sys.exit(1)


def _safe(fn, default=None):
    """Run fn, return default on any exception."""
    try:
        return fn()
    except Exception:
        return default


def main():
    client = get_garmin_client()
    today = datetime.now().strftime('%Y-%m-%d')
    stats = {}

    # Profile
    stats['name'] = _safe(lambda: client.get_full_name())

    # Sleep
    sleep_raw = _safe(lambda: client.get_sleep_data(today), {})
    dto = sleep_raw.get('dailySleepDTO', {}) if sleep_raw else {}
    if dto:
        stats['sleep'] = {
            'duration_hours': round(dto.get('sleepTimeSeconds', 0) / 3600, 1),
            'deep_sleep_seconds': dto.get('deepSleepSeconds', 0),
            'light_sleep_seconds': dto.get('lightSleepSeconds', 0),
            'rem_sleep_seconds': dto.get('remSleepSeconds', 0),
            'awake_seconds': dto.get('awakeSleepSeconds', 0),
            'sleep_score': dto.get('sleepScores', {}).get('overall', {}).get('value'),
        }

    # Body Battery
    bb = _safe(lambda: client.get_body_battery(today), [])
    if bb:
        latest = bb[-1]
        stats['body_battery'] = {
            'current': latest.get('charged', 0),
        }

    # Resting Heart Rate
    hr = _safe(lambda: client.get_rhr_day(today))
    if hr:
        rhr = (hr.get('allMetrics', {})
                 .get('metricsMap', {})
                 .get('WELLNESS_RESTING_HEART_RATE', [{}])[0]
                 .get('value'))
        stats['heart_rate'] = {'resting': rhr}

    # Training Status
    ts = _safe(lambda: client.get_training_status(cdate=today))
    if ts:
        # Find primary device
        recent = ts.get('mostRecentTrainingStatus', {})
        devices = recent.get('recordedDevices', [])
        device_id = str(devices[0]['deviceId']) if devices else None

        status = None
        if device_id:
            status = (recent.get('latestTrainingStatusData', {})
                           .get(device_id, {})
                           .get('trainingStatusFeedbackPhrase'))

        # VO2 Max (check generic → running → cycling)
        vo2 = ts.get('mostRecentVO2Max', {})
        vo2_val = None
        for key in ('generic', 'running', 'cycling'):
            entry = vo2.get(key)
            if entry and entry.get('vo2MaxValue') is not None:
                vo2_val = entry['vo2MaxValue']
                break

        stats['training_status'] = {
            'status': status,
        }

    # Stress
    stress = _safe(lambda: client.get_stress_data(today))
    if stress and stress.get('avgStressLevel'):
        stats['stress'] = {
            'average': stress['avgStressLevel'],
            'max': stress.get('maxStressLevel'),
        }

    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/get-stats.sh

```shell
#!/bin/bash
# Wrapper: activate venv and run get-stats.py
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/.."
source venv/bin/activate
python scripts/get-stats.py "$@"
```

### scripts/morning-summary.sh

```shell
#!/bin/bash
# Morning training brief: Garmin recovery + optional Strava activity
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

GARMIN_STATS=$("$SCRIPT_DIR/get-stats.sh" 2>/dev/null)
GARMIN_OK=false
if [ -n "$GARMIN_STATS" ] && ! echo "$GARMIN_STATS" | grep -q '"error"'; then
  GARMIN_OK=true
fi

STRAVA=$(/root/clawd/skills/strava/scripts/training-summary.sh 2>/dev/null || true)

echo "🏋️🚴 **Morning Training Brief**"
echo ""

if [ "$GARMIN_OK" = "true" ]; then
  val() { echo "$GARMIN_STATS" | jq -r "$1 // empty"; }

  SLEEP=$(val '.sleep.duration_hours')
  SCORE=$(val '.sleep.sleep_score')
  BB=$(val '.body_battery.current')
  RHR=$(val '.heart_rate.resting')
  STRESS=$(val '.stress.average')
  STATUS=$(val '.training_status.status')

  # Sleep
  [ -n "$SLEEP" ] && {
    line="💤 **Sleep:** ${SLEEP}h"
    [ -n "$SCORE" ] && line="$line (score: $SCORE)"
    echo "$line"
  }

  # Body Battery
  [ -n "$BB" ] && {
    label="moderate"
    (( $(echo "$BB > 70" | bc -l) )) && label="good energy!"
    (( $(echo "$BB <= 40" | bc -l) )) && label="low — prioritize recovery"
    echo "⚡ **Body Battery:** ${BB}% ($label)"
  }

  # Resting HR
  [ -n "$RHR" ] && echo "❤️ **Resting HR:** ${RHR} bpm"

  # Stress
  [ -n "$STRESS" ] && {
    tag="Low"
    (( $(echo "$STRESS >= 30" | bc -l) )) && tag="Moderate"
    (( $(echo "$STRESS >= 60" | bc -l) )) && tag="High — consider recovery day"
    echo "😌 **Stress:** $tag ($STRESS)"
  }

  # Training Status
  [ -n "$STATUS" ] && {
    pretty=$(echo "$STATUS" | sed 's/_/ /g; s/.*/\L&/; s/\b./\U&/g')
    echo "🏋️ **Training:** $pretty"
  }

  echo ""
fi

[ -n "$STRAVA" ] && echo "$STRAVA"
```

