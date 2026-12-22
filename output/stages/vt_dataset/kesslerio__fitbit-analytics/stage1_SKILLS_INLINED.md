---
name: fitbit-analytics
description: Fitbit health and fitness data integration. Fetch steps, heart rate, sleep, activity, calories, and trends from Fitbit Web API. Generate automated health reports and alerts. Requires FITBIT_CLIENT_ID, FITBIT_CLIENT_SECRET, FITBIT_ACCESS_TOKEN, FITBIT_REFRESH_TOKEN.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["FITBIT_CLIENT_ID","FITBIT_CLIENT_SECRET","FITBIT_ACCESS_TOKEN","FITBIT_REFRESH_TOKEN"]},"homepage":"https://github.com/kesslerio/fitbit-analytics-openclaw-skill"}}
---

# Fitbit Analytics

## Quick Start

```bash
# Set Fitbit API credentials
export FITBIT_CLIENT_ID="your_client_id"
export FITBIT_CLIENT_SECRET="your_client_secret"
export FITBIT_ACCESS_TOKEN="your_access_token"
export FITBIT_REFRESH_TOKEN="your_refresh_token"

# Generate morning briefing with Active Zone Minutes
python scripts/fitbit_briefing.py

# Fetch daily steps
python scripts/fitbit_api.py steps --days 7

# Get heart rate data
python scripts/fitbit_api.py heartrate --days 7

# Sleep summary
python scripts/fitbit_api.py sleep --days 7

# Generate weekly health report
python scripts/fitbit_api.py report --type weekly

# Get activity summary
python scripts/fitbit_api.py summary --days 7
```

## When to Use

Use this skill when:
- Fetching Fitbit metrics (steps, calories, heart rate, sleep)
- Analyzing activity trends over time
- Setting up alerts for inactivity or abnormal heart rate
- Generating daily/weekly health reports

## Core Workflows

### 1. Daily Briefing
```bash
# Generate morning health briefing (includes Active Zone Minutes)
python scripts/fitbit_briefing.py                    # Today's briefing
python scripts/fitbit_briefing.py --date 2026-01-20  # Specific date
python scripts/fitbit_briefing.py --format brief     # 3-line summary
python scripts/fitbit_briefing.py --format json      # JSON output

# Example output includes:
# - Yesterday's activities (logged exercises)
# - Yesterday's Active Zone Minutes (total, Fat Burn, Cardio, Peak)
# - Today's activity summary (steps, calories, floors, distance)
# - Heart rate (resting, average, zones)
# - Sleep (duration, efficiency, awake episodes)
# - Trends vs 7-day average
```

**Example JSON output:**
```json
{
  "date": "2026-01-21",
  "steps_today": 8543,
  "calories_today": 2340,
  "distance_today": 6.8,
  "floors_today": 12,
  "active_minutes": 47,
  "resting_hr": 58,
  "avg_hr": 72,
  "sleep_hours": 7.2,
  "sleep_efficiency": 89,
  "awake_minutes": 12,
  "yesterday_activities": [
    {"name": "Run", "duration": 35, "calories": 320}
  ],
  "yesterday_azm": {
    "activeZoneMinutes": 61,
    "fatBurnActiveZoneMinutes": 39,
    "cardioActiveZoneMinutes": 22
  }
}
```

**Note:** Cardio Load is NOT available via Fitbit API - it's a Fitbit Premium feature only visible in the mobile app.

### 2. Data Fetching (CLI)
```bash
# Available commands:
python scripts/fitbit_api.py steps --days 7
python scripts/fitbit_api.py calories --days 7
python scripts/fitbit_api.py heartrate --days 7
python scripts/fitbit_api.py sleep --days 7
python scripts/fitbit_api.py summary --days 7
python scripts/fitbit_api.py report --type weekly
```

### 3. Data Fetching (Python API)
```bash
export PYTHONPATH="{baseDir}/scripts"
python - <<'PY'
from fitbit_api import FitbitClient

client = FitbitClient()  # Uses env vars for credentials

# Fetch data (requires start_date and end_date)
steps_data = client.get_steps(start_date="2026-01-01", end_date="2026-01-16")
hr_data = client.get_heartrate(start_date="2026-01-01", end_date="2026-01-16")
sleep_data = client.get_sleep(start_date="2026-01-01", end_date="2026-01-16")
activity_summary = client.get_activity_summary(start_date="2026-01-01", end_date="2026-01-16")
PY
```

### 4. Analysis
```bash
export PYTHONPATH="{baseDir}/scripts"
python - <<'PY'
from fitbit_api import FitbitAnalyzer

analyzer = FitbitAnalyzer(steps_data, hr_data)
summary = analyzer.summary()
print(summary)  # Returns: avg_steps, avg_resting_hr, step_trend
PY
```

### 5. Alerts
```bash
python {baseDir}/scripts/alerts.py --days 7 --steps 8000 --sleep 7
```

## Scripts

- `scripts/fitbit_api.py` - Fitbit Web API wrapper, CLI, and analysis
- `scripts/fitbit_briefing.py` - Morning briefing CLI (text/brief/json output)
- `scripts/alerts.py` - Threshold-based notifications

## Available API Methods

| Method | Description |
|--------|-------------|
| `get_steps(start, end)` | Daily step counts |
| `get_calories(start, end)` | Daily calories burned |
| `get_distance(start, end)` | Daily distance |
| `get_activity_summary(start, end)` | Activity summary |
| `get_heartrate(start, end)` | Heart rate data |
| `get_sleep(start, end)` | Sleep data |
| `get_sleep_stages(start, end)` | Detailed sleep stages |
| `get_spo2(start, end)` | Blood oxygen levels |
| `get_weight(start, end)` | Weight measurements |
| `get_active_zone_minutes(start, end)` | Active Zone Minutes (AZM) breakdown |

## References

- `references/api.md` - Fitbit Web API documentation
- `references/metrics.md` - Metric definitions and interpretations

## Authentication

Fitbit API requires OAuth 2.0 authentication:
1. Create app at: https://dev.fitbit.com/apps
2. Get client_id and client_secret
3. Complete OAuth flow to get access_token and refresh_token
4. Set environment variables or pass to scripts

## Environment

Required:
- `FITBIT_CLIENT_ID`
- `FITBIT_CLIENT_SECRET`
- `FITBIT_ACCESS_TOKEN`
- `FITBIT_REFRESH_TOKEN`

## Automation (Cron Jobs)

Cron jobs are configured in OpenClaw's gateway, not in this repo. Add these to your OpenClaw setup:

### Daily Morning Briefing (8:00 AM)
```bash
openclaw cron add \
  --name "Morning Fitbit Health Report" \
  --cron "0 8 * * *" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --wake next-heartbeat \
  --deliver \
  --channel telegram \
  --target "<YOUR_TELEGRAM_CHAT_ID>" \
  --message "python3 /path/to/your/scripts/fitbit_briefing.py --format text"
```

**Note:** Replace `/path/to/your/` with your actual path and `<YOUR_TELEGRAM_CHAT_ID>` with your Telegram channel/group ID.

## [Additional Markdown]

### README.md

# Fitbit Analytics Skill for OpenClaw 🦞

[![OpenClaw Community Skill](https://img.shields.io/badge/openclaw-community%20skill-blue)](https://github.com/openclaw/openclaw)
[![ClawdHub Listed](https://img.shields.io/badge/clawdhub-listed-green)](https://clawdhub.com/skills/fitbit-analytics)

Fitbit health and fitness data integration for OpenClaw. Fetch steps, heart rate, sleep, activity, calories, and trends from Fitbit Web API. Generate automated health reports, correlations, and alerts.

## Features

- **Activity Tracking**: Fetch daily steps, distance, calories, and active minutes.
- **Heart Rate**: Access continuous heart rate data and resting heart rate trends.
- **Sleep Analytics**: Analyze sleep stages (Deep, Light, REM, Wake) and efficiency.
- **Reports**: Generate daily/weekly health reports with trend analysis.
- **Automation**: Scripts ready for cron jobs (e.g., daily summaries).

## Setup

### 1. Create a Fitbit Developer App
1.  Go to [dev.fitbit.com/apps](https://dev.fitbit.com/apps) and log in.
2.  Click **"Register an App"**.
3.  Fill in the details:
    *   **Application Name:** `Personal Assistant` (or your choice)
    *   **Description:** `Personal AI analytics.`
    *   **OAuth 2.0 Application Type:** `Personal`
    *   **Redirect URL:** `http://localhost:8080/`
    *   **Default Access Type:** `Read & Write`
4.  **Save** and note your **Client ID** and **Client Secret**.

### 2. Configure Credentials
Add keys to your `secrets.conf` or environment variables:
```bash
export FITBIT_CLIENT_ID="YOUR_CLIENT_ID"
export FITBIT_CLIENT_SECRET="YOUR_CLIENT_SECRET"
```

### 3. Authorization Flow
1.  Construct the URL:
    ```
    https://www.fitbit.com/oauth2/authorize?response_type=code&client_id=YOUR_CLIENT_ID&redirect_uri=http%3A%2F%2Flocalhost%3A8080%2F&scope=activity%20heartrate%20location%20nutrition%20profile%20settings%20sleep%20social%20weight&expires_in=604800
    ```
2.  Authorize in browser.
3.  Copy the `code` from the redirect URL (`http://localhost:8080/?code=...`).
4.  Exchange code for tokens:
    ```bash
    curl -X POST https://api.fitbit.com/oauth2/token \
      -u "CLIENT_ID:CLIENT_SECRET" \
      -H "Content-Type: application/x-www-form-urlencoded" \
      -d "grant_type=authorization_code" \
      -d "code=YOUR_CODE" \
      -d "redirect_uri=http://localhost:8080/"
    ```
5.  Save `access_token` and `refresh_token` to `FITBIT_ACCESS_TOKEN` and `FITBIT_REFRESH_TOKEN`.

## Usage

> Note: For Python imports, set `PYTHONPATH` to the `scripts/` folder:
>
> ```bash
> export PYTHONPATH="$(pwd)/scripts"
> ```

### Fetch Daily Stats
```bash
# Get steps for today
python scripts/fitbit_api.py steps --days 1

# Get sleep data
python scripts/fitbit_api.py sleep --days 1
```

### Generate Weekly Report
```bash
python scripts/fitbit_api.py report --type weekly
```

### Daily Morning Briefing
```bash
# Text format (for Telegram)
python scripts/fitbit_briefing.py --format text

# Brief format (3-line summary)
python scripts/fitbit_briefing.py --format brief

# JSON format (for programmatic use)
python scripts/fitbit_briefing.py --format json
```

**Example brief output:**
```
📊 8,543 steps • 2,340 cal
❤️ Resting HR: 58 • 💤 7.2h sleep
🏃 Moderate • ↑ 12% vs avg
```

**Example JSON output:**
```json
{
  "date": "2026-01-21",
  "steps_today": 8543,
  "calories_today": 2340,
  "distance_today": 6.8,
  "floors_today": 12,
  "active_minutes": 47,
  "resting_hr": 58,
  "avg_hr": 72,
  "sleep_hours": 7.2,
  "sleep_efficiency": 89,
  "awake_minutes": 12,
  "activity_level": "Moderate",
  "steps_trend": 12,
  "yesterday_azm": {
    "activeZoneMinutes": 61,
    "fatBurnActiveZoneMinutes": 39,
    "cardioActiveZoneMinutes": 22
  }
}
```

## Structure
- `scripts/fitbit_api.py`: Main API wrapper and CLI tool.
- `scripts/fitbit_briefing.py`: Morning briefing CLI (text/brief/json output).
- `scripts/alerts.py`: Threshold-based notifications.
- `references/`: API and metrics documentation.
- `docs/`: Privacy Policy and Terms of Service.

## License
Apache 2.0

### SETUP.md

# Fitbit Analytics Skill Setup Guide

## 1. Create a Fitbit Developer App
1.  Go to [dev.fitbit.com/apps](https://dev.fitbit.com/apps) and log in.
2.  Click **"Register an App"**.
3.  Fill in the details:
    *   **Application Name:** `Personal Assistant`
    *   **Description:** `Personal AI assistant integration for health data analytics.`
    *   **Application Website:** `https://github.com/kesslerio` (or your Gist URL)
    *   **Organization:** `Personal`
    *   **Organization Website:** `https://kessler.io`
    *   **Terms of Service URL:** `https://gist.github.com/kesslerio/99a2490a11549a6b848a5f7cc672fb8f`
    *   **Privacy Policy URL:** `https://gist.github.com/kesslerio/cd1692d15e9286682e3c4ea2d0d979cf`
    *   **OAuth 2.0 Application Type:** `Personal`
    *   **Redirect URL:** `http://localhost:8080/`
    *   **Default Access Type:** `Read & Write`
4.  **Save** the app.

## 2. Get Credentials
1.  Note the **OAuth 2.0 Client ID** and **Client Secret**.
2.  Add them to your `~/.config/systemd/user/secrets.conf`:
    ```bash
    FITBIT_CLIENT_ID="YOUR_CLIENT_ID"
    FITBIT_CLIENT_SECRET="YOUR_CLIENT_SECRET"
    ```

## 3. Authorize & Get Tokens
1.  Construct the authorization URL (replace `CLIENT_ID`):
    ```
    https://www.fitbit.com/oauth2/authorize?response_type=code&client_id=CLIENT_ID&redirect_uri=http%3A%2F%2Flocalhost%3A8080%2F&scope=activity%20heartrate%20location%20nutrition%20profile%20settings%20sleep%20social%20weight&expires_in=604800
    ```
2.  Open the URL in a browser, log in, and authorize.
3.  You will be redirected to `http://localhost:8080/?code=YOUR_CODE_HERE...`.
4.  Copy the **code** from the URL.

## 4. Exchange Code for Tokens
Run this command (replace values):

```bash
curl -X POST https://api.fitbit.com/oauth2/token \
  -u "CLIENT_ID:CLIENT_SECRET" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=authorization_code" \
  -d "code=YOUR_CODE" \
  -d "redirect_uri=http://localhost:8080/"
```

## 5. Save Tokens
Copy the `access_token` and `refresh_token` from the JSON response to `secrets.conf`:

```bash
FITBIT_ACCESS_TOKEN="eyJ..."
FITBIT_REFRESH_TOKEN="x8z..."
```

## 6. Run
The skill is now ready. The script will automatically refresh the token when it expires.
```bash
python scripts/fitbit_api.py report --type weekly
```

### docs/PRIVACY.md

# Privacy Policy for Personal Assistant

**Effective Date:** January 20, 2026

## 1. Introduction
This Privacy Policy describes how this Personal Assistant ("we", "us", or "our") collects, uses, and discloses your information in connection with the Fitbit API integration.

## 2. Information We Collect
We collect the following data from your Fitbit account:
*   **Activity Data:** Steps, distance, calories burned, active minutes.
*   **Heart Rate Data:** Continuous heart rate, resting heart rate.
*   **Sleep Data:** Sleep duration, stages, and efficiency.

## 3. How We Use Your Information
We use the collected data solely for:
*   **Personal Health Analytics:** Generating daily and weekly health reports.
*   **Automation:** Triggering smart home actions based on health metrics (e.g., sleep mode).
*   **Personal Insight:** Providing context-aware suggestions via the AI assistant context.

## 4. Data Sharing and Disclosure
*   **No Third-Party Sharing:** Your data is not sold, rented, or shared with third parties.
*   **Internal Processing:** Data is processed locally on your personal server and via the AI assistant context.

## 5. Data Retention
Data is retained only as long as necessary for the personal analysis purposes described above. You may request deletion of your data at any time by clearing the local cache.

## 6. Contact Us
If you have questions about this Privacy Policy, please contact your system administrator.

### docs/TERMS.md

# Terms of Service for Personal Assistant

**Effective Date:** January 20, 2026

## 1. Acceptance of Terms
By connecting your Fitbit account to this Personal Assistant, you agree to these Terms of Service.

## 2. Description of Service
This Personal Assistant is a personal AI agent that retrieves and analyzes your Fitbit data to provide health insights and home automation triggers.

## 3. User Responsibilities
*   You agree to use this integration only for your own personal data.
*   You are responsible for maintaining the security of your credentials.

## 4. No Medical Advice
The insights and reports provided by this Personal Assistant are for informational purposes only and **do not constitute medical advice**. Always consult a professional healthcare provider for medical decisions.

## 5. Disclaimer of Warranties
The service is provided "AS IS" without warranties of any kind, either express or implied. We do not guarantee that the data retrieval will be uninterrupted or error-free.

## 6. Limitation of Liability
In no event shall the Personal Assistant be liable for any indirect, incidental, special, or consequential damages arising out of your use of the service.

## 7. Contact
For questions regarding these terms, contact your system administrator.

### references/api.md

# Fitbit Web API Reference

## Authentication

1. Register app: https://dev.fitbit.com/apps
2. OAuth 2.0 flow required
3. Tokens expire, need refresh

```python
import requests

headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}
```

## Endpoints

### Activity (Steps, Calories, Distance)
`GET /1/user/[user-id]/activities/steps/date/[start-date]/[end-date].json`
`GET /1/user/[user-id]/activities/calories/date/[start-date]/[end-date].json`
`GET /1/user/[user-id]/activities/distance/date/[start-date]/[end-date].json`

Returns daily activity summary:
- `steps` - Daily step count
- `calories` - Calories burned
- `caloriesOut` - Active calories
- `distance` - Distance in miles/km
- `floors` - Floors climbed
- `minutesSedentary` - Sedentary minutes
- `minutesLightlyActive` - Light activity minutes
- `minutesFairlyActive` - Moderate activity minutes
- `minutesVeryActive` - Vigorous activity minutes

### Heart Rate
`GET /1/user/[user-id]/activities/heart/date/[start-date]/[end-date].json`

Returns heart rate data:
- `restingHeartRate` - Resting heart rate (RHR)
- `heartRateZones` - Time in each zone:
  - `outOfRange`
  - `fatBurn`
  - `cardio`
  - `peak`
- `intraday` (if enabled) - Minute-by-minute data

### Sleep
`GET /1.2/user/[user-id]/sleep/date/[start-date]/[end-date].json`

Returns sleep data:
- `sleep` - Sleep periods (main + naps)
- `summary` - Sleep stage summary:
  - `totalMinutesAsleep`
  - `totalTimeInBed`
  - `minutesToFallAsleep`
  - `minutesAwake`
  - `startTime`, `endTime`
  - `efficiency` - Sleep efficiency %

### Sleep Stages (Detailed)
`GET /1.3/user/[user-id]/sleep/date/[start-date]/[end-date].json`

Returns sleep stages:
- `levels` - Sleep stage breakdown:
  - `deep` - Deep sleep minutes
  - `light` - Light sleep minutes
  - `rem` - REM minutes
  - `wake` - Wake minutes

### SpO2 (Blood Oxygen)
`GET /1/user/[user-id]/spo2/date/[start-date]/[end-date].json`

Returns:
- `average` - Average SpO2 %
- `min`, `max` - Range

### Respiratory Rate
`GET /1/user/[user-id]/br/date/[start-date]/[end-date].json`

Returns breathing rate during sleep.

### Weight
`GET /1/user/[user-id]/body/weight/date/[start-date]/[end-date].json`

Returns weight data.

### Devices
`GET /1/user/[user-id]/devices.json`

Returns connected device info.

## Rate Limits

- 150 requests/hour
- Requests per endpoint vary

## Example Response

```json
{
  "activities-steps": [{
    "dateTime": "2026-01-16",
    "value": "8543"
  }],
  "summary": {
    "steps": 8543,
    "caloriesOut": 1923,
    "activityCalories": 520,
    "marginalCalories": 380,
    "distance": 4.2,
    "floors": 8,
    "minutesSedentary": 720,
    "minutesLightlyActive": 180,
    "minutesFairlyActive": 45,
    "minutesVeryActive": 30,
    "activeScore": 42
  }
}
```

### references/metrics.md

# Fitbit Metrics Reference

## Activity Metrics

| Metric | Healthy Range | Notes |
|--------|---------------|-------|
| Steps | 8,000-12,000 | 10K often recommended |
| Calories Burned | 1,800-2,500 | Varies by body/activity |
| Distance | 5-10 km | Depends on step count |
| Floors | 10-20 | Proxy for vertical movement |
| Active Minutes | 30-60 | Moderate + vigorous |

## Heart Rate Zones

| Zone | % Max HR | Purpose |
|------|----------|---------|
| Out of Range | 50-60% | Rest, light activity |
| Fat Burn | 60-70% | Light exercise, weight loss |
| Cardio | 70-80% | Cardiovascular fitness |
| Peak | 80-100% | High-intensity intervals |

## Heart Rate Metrics

| Metric | Healthy Range | Warning |
|--------|---------------|---------|
| Resting HR (RHR) | 60-100 bpm | <50 or >100 |
| HRV | 20-80 ms | Low HRV = stress |
| Time in Cardio | 20-40 min | Higher = better fitness |
| Time in Peak | 10-20 min | High-intensity capacity |

## Sleep Stages (Typical)

| Stage | % of Night | Duration | Purpose |
|-------|------------|----------|---------|
| Deep | 13-23% | 1-2 hrs | Physical recovery |
| REM | 20-25% | 1.5-2 hrs | Memory, cognition |
| Light | 45-55% | 3-4 hrs | Transition |
| Wake | <5% | <30 min | Minimal is ideal |

## Sleep Quality Indicators

| Metric | Healthy | Poor |
|--------|---------|------|
| Sleep Duration | 7-9 hours | <6 or >9 |
| Sleep Efficiency | >90% | <85% |
| Time to Fall Asleep | <20 min | >30 min |
| Wake Episodes | <2 | >4 |
| Resting HR During Sleep | Lower than waking | Elevated |

## Health Score Calculation

```python
# Activity Score (0-100)
activity_score = min(100, (steps / 10000) * 50 + (active_minutes / 60) * 50)

# Sleep Score (0-100)
sleep_score = (sleep_duration / 8) * 40 + (sleep_efficiency / 100) * 40 + (deep_sleep / 2) * 20

# Overall Health Score
health_score = (activity_score + sleep_score) / 2
```

## Goals & Targets

| Goal | Target | Benefit |
|------|--------|---------|
| Steps | 10,000/day | Cardiovascular health |
| Active Zone Minutes | 30/day | Longevity |
| Sleep | 7-9 hours | Recovery, cognition |
| Sleep Efficiency | >90% | Quality rest |
| RHR | 60-80 bpm | Cardiovascular fitness |

## Alerts & Thresholds

| Condition | Alert | Action |
|-----------|-------|--------|
| Steps < 5,000 | Low activity | Move more |
| Sedentary > 10 hrs | Sedentary warning | Take breaks |
| RHR elevated | HR anomaly | Check stress/sleep |
| Sleep < 6 hrs | Sleep debt | Prioritize rest |
| SpO2 < 95% | Low oxygen | Consult doctor |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "fitbit-analytics",
  "displayName": "Fitbit Analytics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838160598,
    "commit": "https://github.com/clawdbot/skills/commit/d52d2c0a94c46d2e247760fc23572fd31f07bada"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769126542191,
      "commit": "https://github.com/clawdbot/skills/commit/820d40d5a6ef09eaea115b1c8f54629a3a42847e"
    }
  ]
}
```

### scripts/alerts.py

```python
#!/usr/bin/env python3
"""
Fitbit Alerts - Threshold-based notifications

Usage:
    python alerts.py --days 7 --steps 8000 --sleep 7
"""

import os
import json
from datetime import datetime, timedelta

try:
    from fitbit_api import FitbitClient
except ImportError:
    from scripts.fitbit_api import FitbitClient


class FitbitAlerts:
    """Alert on threshold breaches"""
    
    DEFAULT_THRESHOLDS = {
        "steps": 8000,
        "calories": 1800,
        "sleep_hours": 7,
        "resting_hr_high": 80,
        "resting_hr_low": 45,
        "active_minutes": 30,
        "sedentary_hours": 10
    }
    
    def __init__(self, thresholds=None):
        self.thresholds = {**self.DEFAULT_THRESHOLDS, **(thresholds or {})}
    
    def _safe_float(self, value, default=0):
        """Safely convert Fitbit string values to float"""
        try:
            return float(value) if value is not None else default
        except (ValueError, TypeError):
            return default
    
    def _safe_int(self, value, default=0):
        """Safely convert Fitbit string values to int"""
        try:
            return int(float(value)) if value is not None else default
        except (ValueError, TypeError):
            return default
    
    def check_steps(self, steps_value):
        """Check daily steps"""
        steps = self._safe_int(steps_value)
        if steps < self.thresholds["steps"]:
            return f"Low steps: {steps:,} (< {self.thresholds['steps']:,})"
        return None
    
    def check_sleep(self, sleep_minutes):
        """Check sleep duration"""
        minutes = self._safe_float(sleep_minutes)
        sleep_hours = minutes / 60
        if sleep_hours < self.thresholds["sleep_hours"]:
            return f"Low sleep: {sleep_hours:.1f}h (< {self.thresholds['sleep_hours']}h)"
        return None
    
    def check_resting_hr(self, rhr):
        """Check resting heart rate"""
        hr = self._safe_int(rhr)
        if hr > self.thresholds["resting_hr_high"]:
            return f"Elevated RHR: {hr} bpm (> {self.thresholds['resting_hr_high']})"
        if hr < self.thresholds["resting_hr_low"] and hr > 0:
            return f"Low RHR: {hr} bpm (< {self.thresholds['resting_hr_low']})"
        return None
    
    def find_low_days(self, steps_data, sleep_data=None, hr_data=None):
        """
        Find all days below thresholds.
        
        Checks multiple signals:
        - Steps below threshold
        - Sleep duration below threshold
        - Resting HR above/below thresholds
        
        Returns list of alert dicts with date, type, and alert message.
        """
        alerts = []
        
        # Build lookup dicts for sleep and HR by date
        sleep_by_date = {}
        hr_by_date = {}
        
        if sleep_data:
            for entry in sleep_data.get("sleep", []):
                date = entry.get("dateOfSleep")
                if date:
                    sleep_by_date[date] = entry.get("minutesAsleep", 0)
        
        if hr_data:
            for entry in hr_data.get("activities-heart", []):
                date = entry.get("dateTime")
                rhr = entry.get("value", {}).get("restingHeartRate")
                if date and rhr:
                    hr_by_date[date] = rhr
        
        # Process steps and cross-reference with other signals
        for day in steps_data.get("activities-steps", []):
            date = day.get("dateTime")
            steps_value = day.get("value", 0)
            
            day_alerts = []
            
            # Check steps
            step_alert = self.check_steps(steps_value)
            if step_alert:
                day_alerts.append({"type": "steps", "alert": step_alert})
            
            # Check sleep for this date
            if date in sleep_by_date:
                sleep_alert = self.check_sleep(sleep_by_date[date])
                if sleep_alert:
                    day_alerts.append({"type": "sleep", "alert": sleep_alert})
            
            # Check HR for this date
            if date in hr_by_date:
                hr_alert = self.check_resting_hr(hr_by_date[date])
                if hr_alert:
                    day_alerts.append({"type": "resting_hr", "alert": hr_alert})
            
            # Add alerts for this day
            for alert in day_alerts:
                alerts.append({"date": date, **alert})
        
        # Multi-signal detection: flag days with multiple issues
        dates_with_issues = {}
        for alert in alerts:
            date = alert["date"]
            dates_with_issues[date] = dates_with_issues.get(date, 0) + 1
        
        # Mark critical days (2+ signals)
        for alert in alerts:
            if dates_with_issues[alert["date"]] >= 2:
                alert["severity"] = "warning"
            else:
                alert["severity"] = "info"
        
        return alerts
    
    def get_recovery_status(self, steps_data, sleep_data, hr_data):
        """
        Get overall recovery status based on multiple signals.
        
        Returns: 'green', 'yellow', or 'red'
        """
        alerts = self.find_low_days(steps_data, sleep_data, hr_data)
        
        if not alerts:
            return "green"
        
        # Check most recent day
        recent_alerts = [a for a in alerts if a.get("severity") == "warning"]
        if recent_alerts:
            return "red"
        
        return "yellow"


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Fitbit Alerts")
    parser.add_argument("--days", type=int, default=7)
    parser.add_argument("--steps", type=int, default=8000)
    parser.add_argument("--sleep", type=float, default=7)
    parser.add_argument("--resting-hr", type=int, default=80)
    parser.add_argument("--client-id", help="Fitbit client ID")
    parser.add_argument("--client-secret", help="Fitbit client secret")
    parser.add_argument("--access-token", help="Fitbit access token")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    args = parser.parse_args()
    
    client = FitbitClient(
        client_id=args.client_id,
        client_secret=args.client_secret,
        access_token=args.access_token
    )
    
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
    
    steps = client.get_steps(start_date, end_date)
    sleep = client.get_sleep(start_date, end_date)
    hr = client.get_heartrate(start_date, end_date)
    
    alerts_checker = FitbitAlerts({
        "steps": args.steps,
        "sleep_hours": args.sleep,
        "resting_hr_high": args.resting_hr
    })
    
    low_days = alerts_checker.find_low_days(steps, sleep, hr)
    
    if args.json:
        print(json.dumps({"alerts": low_days}, indent=2))
    elif low_days:
        print("⚠️  Fitbit Alerts:")
        for day in low_days:
            severity_icon = "🔴" if day.get("severity") == "warning" else "⚠️"
            print(f"  {severity_icon} {day['date']}: {day['alert']}")
    else:
        print("✅ All metrics above thresholds")
    
    return low_days


if __name__ == "__main__":
    main()
```

### scripts/fitbit_api.py

```python
#!/usr/bin/env python3
"""
Fitbit Web API Wrapper with Auto-Refresh and Token Persistence

Usage:
    python fitbit_api.py activity --days 7
    python fitbit_api.py heartrate --days 7
    python fitbit_api.py sleep --days 7
    python fitbit_api.py report --type weekly
"""

import os
import sys
import json
import argparse
import base64
import stat
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
SECRETS_PATH = Path.home() / ".config" / "systemd" / "user" / "secrets.conf"
TOKEN_CACHE_PATH = Path.home() / ".fitbit-analytics" / "tokens.json"


class FitbitClient:
    """Fitbit Web API client with auto-refresh and token persistence"""

    BASE_URL = "https://api.fitbit.com"
    TOKEN_REFRESH_THRESHOLD_HOURS = 1  # Refresh if expires within 1 hour

    def __init__(self, client_id=None, client_secret=None, access_token=None, refresh_token=None):
        self.client_id = client_id or self._load_env_from_secrets("FITBIT_CLIENT_ID")
        self.client_secret = client_secret or self._load_env_from_secrets("FITBIT_CLIENT_SECRET")
        self._access_token = access_token or self._load_env_from_secrets("FITBIT_ACCESS_TOKEN")
        self._refresh_token = refresh_token or self._load_env_from_secrets("FITBIT_REFRESH_TOKEN")
        self._token_expires_at = None
        self._load_token_expiry()

        if not self._access_token:
            raise ValueError("FITBIT_ACCESS_TOKEN not set. Get tokens via OAuth flow.")

        self.headers = {
            "Authorization": f"Bearer {self._access_token}",
            "Content-Type": "application/json"
        }

    def _load_env_from_secrets(self, key):
        """Load env var from secrets.conf if not already set"""
        if os.environ.get(key):
            return os.environ[key]
        if SECRETS_PATH.exists():
            for line in SECRETS_PATH.read_text().split('\n'):
                if '=' in line and key in line:
                    return line.split('=', 1)[1].strip().strip('"')
        return None

    def _load_token_expiry(self):
        """Load token expiry from cache file or JWT decode"""
        if TOKEN_CACHE_PATH.exists():
            try:
                data = json.loads(TOKEN_CACHE_PATH.read_text())
                expires_at = data.get("expires_at")
                if expires_at:
                    self._token_expires_at = datetime.fromisoformat(expires_at)
                    return
            except (json.JSONDecodeError, KeyError):
                pass

        # Fallback: decode from JWT
        if self._access_token:
            self._decode_jwt_expiry()

    def _decode_jwt_expiry(self):
        """Decode access token JWT to get expiry timestamp"""
        try:
            payload = self._access_token.split('.')[1]
            padding = 4 - len(payload) % 4
            if padding != 4:
                payload += '=' * padding
            data = json.loads(base64.b64decode(payload))
            exp = data.get("exp")
            if exp:
                self._token_expires_at = datetime.fromtimestamp(exp)
        except (IndexError, json.JSONDecodeError, TypeError):
            self._token_expires_at = None

    def _should_refresh(self):
        """Check if token should be refreshed"""
        if not self._token_expires_at:
            return True
        threshold = datetime.now() + timedelta(hours=self.TOKEN_REFRESH_THRESHOLD_HOURS)
        return self._token_expires_at < threshold

    def _save_tokens(self, access_token, refresh_token, expires_in):
        """Save tokens to secrets.conf and cache file"""
        self._access_token = access_token
        self._refresh_token = refresh_token
        self._token_expires_at = datetime.now() + timedelta(seconds=expires_in)

        # Update secrets.conf
        if SECRETS_PATH.exists():
            content = SECRETS_PATH.read_text()
            updates = {
                "FITBIT_ACCESS_TOKEN": access_token,
                "FITBIT_REFRESH_TOKEN": refresh_token
            }
            for key, value in updates.items():
                if f'{key}="' in content:
                    import re
                    pattern = rf'({key}=")([^"]*)(")'
                    content = re.sub(pattern, rf'\1{value}\3', content)
                else:
                    content += f'\n{key}="{value}"'
            SECRETS_PATH.write_text(content)
            os.chmod(str(SECRETS_PATH), stat.S_IRUSR | stat.S_IWUSR)

        # Save to cache file
        TOKEN_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_CACHE_PATH.write_text(json.dumps({
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_at": self._token_expires_at.isoformat()
        }, indent=2))
        os.chmod(str(TOKEN_CACHE_PATH), stat.S_IRUSR | stat.S_IWUSR)

    def _request(self, endpoint, date_type="date"):
        """Make API request with auto-refresh"""
        url = f"{self.BASE_URL}/{endpoint}"
        req = urllib.request.Request(url, headers=self.headers)

        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 401 and self._should_refresh():
                if self._refresh_access_token():
                    return self._request(endpoint, date_type)
            raise

    def _refresh_access_token(self):
        """Refresh access token and persist"""
        if not self.client_id or not self.client_secret or not self._refresh_token:
            return False

        auth_b64 = base64.b64encode(f"{self.client_id}:{self.client_secret}".encode()).decode()
        data = urllib.parse.urlencode({
            "grant_type": "refresh_token",
            "refresh_token": self._refresh_token
        }).encode()

        req = urllib.request.Request(
            "https://api.fitbit.com/oauth2/token",
            data=data,
            headers={
                "Authorization": f"Basic {auth_b64}",
                "Content-Type": "application/x-www-form-urlencoded"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                tokens = json.loads(resp.read().decode("utf-8"))
                access_token = tokens.get("access_token")
                refresh_token = tokens.get("refresh_token")
                expires_in = tokens.get("expires_in", 28800)

                self._save_tokens(access_token, refresh_token, expires_in)
                self.headers["Authorization"] = f"Bearer {self._access_token}"
                return True
        except urllib.error.HTTPError as e:
            print(f"Token refresh failed: {e.code} {e.reason}", file=sys.stderr)
            return False

    def get_steps(self, start_date, end_date):
        """Fetch step data"""
        endpoint = f"1/user/-/activities/steps/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_calories(self, start_date, end_date):
        """Fetch calorie data"""
        endpoint = f"1/user/-/activities/calories/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_distance(self, start_date, end_date):
        """Fetch distance data"""
        endpoint = f"1/user/-/activities/distance/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_activity_summary(self, start_date, end_date):
        """Fetch activity summary"""
        endpoint = f"1/user/-/activities/date/{start_date}.json"
        return self._request(endpoint)

    def get_heartrate(self, start_date, end_date):
        """Fetch heart rate data"""
        endpoint = f"1/user/-/activities/heart/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_sleep(self, start_date, end_date):
        """Fetch sleep data (summary)"""
        endpoint = f"1.2/user/-/sleep/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_sleep_stages(self, start_date, end_date):
        """Fetch detailed sleep stages"""
        endpoint = f"1.3/user/-/sleep/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_spo2(self, start_date, end_date):
        """Fetch blood oxygen data"""
        endpoint = f"1/user/-/spo2/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_weight(self, start_date, end_date):
        """Fetch weight data"""
        endpoint = f"1/user/-/body/weight/date/{start_date}/{end_date}.json"
        return self._request(endpoint)

    def get_active_zone_minutes(self, start_date, end_date):
        """Fetch Active Zone Minutes (AZM) data
        
        Returns AZM breakdown:
        - activeZoneMinutes (total)
        - fatBurnActiveZoneMinutes (1× credit)
        - cardioActiveZoneMinutes (2× credit)
        - peakActiveZoneMinutes (2× credit)
        """
        # Calculate number of days between start and end
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        days = (end - start).days + 1
        
        # Use period format: 1d, 7d, 30d, etc.
        period = f"{days}d" if days <= 30 else "30d"
        
        endpoint = f"1/user/-/activities/active-zone-minutes/date/{start_date}/{period}.json"
        return self._request(endpoint)


class FitbitAnalyzer:
    """Analyze Fitbit data"""

    def __init__(self, steps_data=None, hr_data=None, sleep_data=None, activity_data=None):
        self.steps = steps_data or []
        self.hr = hr_data or []
        self.sleep = sleep_data or []
        self.activity = activity_data or []

    def average_metric(self, data, key):
        """Calculate average of a metric"""
        if not data:
            return None
        # Convert to float to handle string values from API
        values = []
        for d in data:
            val = d.get(key)
            if val is not None:
                try:
                    values.append(float(val))
                except (ValueError, TypeError):
                    continue
        return sum(values) / len(values) if values else None

    def trend(self, data, key, days=7):
        """Calculate trend over N days"""
        if len(data) < 2:
            return 0
        recent = data[-days:]
        if len(recent) < 2:
            return 0
        try:
            first = float(recent[0].get(key, 0))
            last = float(recent[-1].get(key, 0))
            return last - first
        except (ValueError, TypeError):
            return 0

    def summary(self):
        """Generate summary"""
        steps_data = self.steps.get("activities-steps", []) if self.steps else []
        hr_data = self.hr.get("activities-heart", []) if self.hr else []

        avg_steps = self.average_metric(steps_data, "value")

        # Extract resting HR
        resting_hrs = []
        for day in hr_data:
            value = day.get("value", {})
            if isinstance(value, dict):
                resting_hrs.append(value.get("restingHeartRate"))
            else:
                resting_hrs.append(value)

        avg_rhr = sum([r for r in resting_hrs if r]) / len([r for r in resting_hrs if r]) if resting_hrs else None

        return {
            "avg_steps": avg_steps,
            "avg_resting_hr": avg_rhr,
            "steps_trend": self.trend(steps_data, "value"),
            "days_tracked": len(steps_data)
        }


class FitbitReporter:
    """Generate Fitbit reports"""

    def __init__(self, client):
        self.client = client

    def generate_report(self, report_type="weekly", days=None):
        """Generate report"""
        if not days:
            days = 7 if report_type == "weekly" else 30

        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

        steps = self.client.get_steps(start_date, end_date)
        hr = self.client.get_heartrate(start_date, end_date)
        sleep = self.client.get_sleep(start_date, end_date)

        analyzer = FitbitAnalyzer(steps, hr, sleep)
        summary = analyzer.summary()

        return {
            "report_type": report_type,
            "period": f"{start_date} to {end_date}",
            "summary": summary,
            "data": {
                "steps": steps,
                "heartrate": hr,
                "sleep": sleep
            }
        }


def main():
    parser = argparse.ArgumentParser(description="Fitbit Analytics CLI")
    parser.add_argument("command", choices=["activity", "steps", "calories", "heartrate", "sleep", "report", "summary"],
                       help="Data type to fetch or report type")
    parser.add_argument("--days", type=int, default=7, help="Number of days")
    parser.add_argument("--type", default="weekly", help="Report type")
    parser.add_argument("--client-id", help="Fitbit client ID")
    parser.add_argument("--client-secret", help="Fitbit client secret")
    parser.add_argument("--access-token", help="Fitbit access token")

    args = parser.parse_args()

    try:
        client = FitbitClient(
            client_id=args.client_id,
            client_secret=args.client_secret,
            access_token=args.access_token
        )

        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")

        if args.command in ["activity", "steps"]:
            data = client.get_steps(start_date, end_date)
            print(json.dumps(data, indent=2))

        elif args.command == "calories":
            data = client.get_calories(start_date, end_date)
            print(json.dumps(data, indent=2))

        elif args.command == "heartrate":
            data = client.get_heartrate(start_date, end_date)
            print(json.dumps(data, indent=2))

        elif args.command == "sleep":
            data = client.get_sleep(start_date, end_date)
            print(json.dumps(data, indent=2))

        elif args.command == "summary":
            steps = client.get_steps(start_date, end_date)
            hr = client.get_heartrate(start_date, end_date)
            analyzer = FitbitAnalyzer(steps, hr)
            summary = analyzer.summary()
            print(json.dumps(summary, indent=2))

        elif args.command == "report":
            reporter = FitbitReporter(client)
            report = reporter.generate_report(args.type, args.days)
            print(json.dumps(report, indent=2))

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        print("Set FITBIT_ACCESS_TOKEN or use --access-token", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"API Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/fitbit_briefing.py

```python
#!/usr/bin/env python3
"""
Fitbit Morning Briefing CLI

Generate concise morning health briefings from Fitbit data.

Usage:
    python fitbit_briefing.py                    # Today's briefing
    python fitbit_briefing.py --date 2026-01-20  # Specific date
    python fitbit_briefing.py --format json      # JSON output
    python fitbit_briefing.py --format brief     # 3-line brief
"""

import argparse
import sys
import json
import logging
from datetime import datetime, timedelta
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.WARNING, format='%(levelname)s: %(message)s')

# Add scripts dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from fitbit_api import FitbitClient


def _calculate_activity_level(steps, calories, active_minutes):
    """Determine activity level from day's metrics."""
    if steps >= 10000 and active_minutes >= 30:
        return "Active"
    elif steps >= 7500 and active_minutes >= 20:
        return "Moderate"
    elif steps >= 5000:
        return "Light"
    else:
        return "Sedentary"


def _format_brief_briefing(data, baseline=None):
    """Format a 3-line brief summary."""
    lines = []
    
    # Line 1: Steps and activity
    steps = data.get("steps_today", 0)
    calories = data.get("calories_today", 0)
    lines.append(f"📊 {steps:,} steps • {calories:,} cal")
    
    # Line 2: Heart rate and sleep
    resting_hr = data.get("resting_hr", "N/A")
    sleep_hours = data.get("sleep_hours", "N/A")
    if sleep_hours and sleep_hours != "N/A":
        lines.append(f"❤️ Resting HR: {resting_hr} • 💤 {sleep_hours}h sleep")
    else:
        lines.append(f"❤️ Resting HR: {resting_hr} • 💤 Sleep: N/A")
    
    # Line 3: Activity level and trends
    activity_level = data.get("activity_level", "Unknown")
    steps_trend = data.get("steps_trend", 0)
    if steps_trend > 0:
        trend = f"↑ +{steps_trend:.0f}% vs avg"
    elif steps_trend < 0:
        trend = f"↓ {steps_trend:.0f}% vs avg"
    else:
        trend = "→ flat"
    
    lines.append(f"🏃 {activity_level} • {trend}")
    
    return "\n".join(lines)


def _format_text_briefing(data, yesterday_activities=None, yesterday_azm=None, baseline=None):
    """Format detailed text briefing."""
    lines = []
    date = data.get("date", "Today")
    lines.append(f"📅 *Fitbit Morning Briefing — {date}*")
    lines.append("")
    
    # Yesterday's activities (if any)
    if yesterday_activities:
        lines.append("*Yesterday's Activity*")
        for act in yesterday_activities:
            name = act.get("name", "Unknown")
            duration_ms = act.get("duration", 0)
            duration_min = round(duration_ms / 60000, 1)
            calories = act.get("calories", 0)
            lines.append(f"  • {name}: {duration_min} min • {calories} cal")
        lines.append("")
    
    # Yesterday's Active Zone Minutes
    if yesterday_azm and yesterday_azm.get("activeZoneMinutes"):
        lines.append("*Yesterday's Active Zone Minutes*")
        total_azm = yesterday_azm.get("activeZoneMinutes", 0)
        fat_burn = yesterday_azm.get("fatBurnActiveZoneMinutes", 0)
        cardio = yesterday_azm.get("cardioActiveZoneMinutes", 0)
        peak = yesterday_azm.get("peakActiveZoneMinutes", 0)
        
        # Weekly goal tracking
        weekly_goal = 150
        daily_avg_needed = round(weekly_goal / 7, 1)
        
        lines.append(f"  • Total AZM: {total_azm} min (Daily avg needed: {daily_avg_needed}/day for 150/week)")
        if fat_burn:
            lines.append(f"  • Fat Burn zone: {fat_burn} min (1× credit)")
        if cardio:
            lines.append(f"  • Cardio zone: {cardio} min (2× credit)")
        if peak:
            lines.append(f"  • Peak zone: {peak} min (2× credit)")
        lines.append("")
        
        # Note: Cardio Load is not available via API
        # It's a Fitbit Premium feature visible only in the mobile app
    
    # Activity summary
    lines.append("*Activity*")
    steps = data.get("steps_today", 0)
    calories = data.get("calories_today", 0)
    floors = data.get("floors_today", 0)
    distance = data.get("distance_today", 0)
    active_minutes = data.get("active_minutes", 0)
    activity_level = data.get("activity_level", "Unknown")
    
    lines.append(f"  • Steps: {steps:,} / 10,000 goal")
    lines.append(f"  • Calories: {calories:,} burned")
    lines.append(f"  • Distance: {distance:.2f} km")
    lines.append(f"  • Floors: {floors}")
    lines.append(f"  • Active minutes: {active_minutes}")
    lines.append(f"  • Activity level: {activity_level}")
    lines.append("")
    
    # Heart Rate
    lines.append("*Heart Rate*")
    resting_hr = data.get("resting_hr", "N/A")
    avg_hr = data.get("avg_hr", "N/A")
    lines.append(f"  • Average HR: {avg_hr} bpm")
    lines.append(f"  • Resting HR: {resting_hr} bpm")
    
    hr_zones = data.get("hr_zones", {})
    if hr_zones:
        cardio = hr_zones.get("cardio", 0)
        peak = hr_zones.get("peak", 0)
        lines.append(f"  • Fat Burn: {hr_zones.get('fat_burn', 0)} min")
        lines.append(f"  • Cardio: {cardio} min")
        lines.append(f"  • Peak: {peak} min")
        lines.append(f"  • Active Zone: {cardio + peak} min")
    lines.append("")
    
    # Sleep
    lines.append("*Sleep*")
    sleep_hours = data.get("sleep_hours", "N/A")
    sleep_efficiency = data.get("sleep_efficiency", "N/A")
    awake_count = data.get("awake_count", "N/A")
    
    if sleep_hours and sleep_hours != "N/A":
        lines.append(f"  • Duration: {sleep_hours} hours")
    else:
        lines.append(f"  • Duration: No data")
    if sleep_efficiency and sleep_efficiency != "N/A":
        lines.append(f"  • Efficiency: {sleep_efficiency}%")
    lines.append(f"  • Awake episodes: {awake_count}")
    lines.append("")
    
    # Trends
    lines.append("*Trends (vs 7-day avg)*")
    steps_trend = data.get("steps_trend", 0)
    calories_trend = data.get("calories_trend", 0)
    
    if steps_trend > 0:
        lines.append(f"  • Steps: ↑ +{steps_trend:.0f}%")
    elif steps_trend < 0:
        lines.append(f"  • Steps: ↓ {steps_trend:.0f}%")
    else:
        lines.append(f"  • Steps: → flat")
    
    if calories_trend > 0:
        lines.append(f"  • Calories: ↑ +{calories_trend:.0f}%")
    elif calories_trend < 0:
        lines.append(f"  • Calories: ↓ {calories_trend:.0f}%")
    else:
        lines.append(f"  • Calories: → flat")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Fitbit Morning Briefing")
    parser.add_argument("--date", help="Date for briefing (YYYY-MM-DD, default: today)")
    parser.add_argument("--format", choices=["text", "brief", "json"], default="text",
                       help="Output format (text=full briefing, brief=3 lines, json=structured)")
    
    args = parser.parse_args()
    
    try:
        # Initialize client
        client = FitbitClient()
        
        # Determine date
        if args.date:
            target_date = args.date
        else:
            target_date = datetime.now().strftime("%Y-%m-%d")
        
        # Get data for target date
        steps_data = client.get_steps(target_date, target_date)
        calories_data = client.get_calories(target_date, target_date)
        activity_data = client.get_activity_summary(target_date, target_date)
        hr_data = client.get_heartrate(target_date, target_date)
        sleep_data = client.get_sleep(target_date, target_date)
        
        # Extract today's values
        today_steps = 0
        today_calories = 0
        today_distance = 0
        today_floors = 0
        today_active_minutes = 0
        resting_hr = None
        hr_zones = {}
        sleep_hours = None
        sleep_efficiency = None
        awake_count = None
        
        steps_list = steps_data.get("activities-steps", []) if steps_data else []
        calories_list = calories_data.get("activities-calories", []) if calories_data else []
        activity_list = [activity_data.get("summary", {})] if activity_data else []
        hr_list = hr_data.get("activities-heart", []) if hr_data else []
        
        if steps_list and len(steps_list) > 0:
            today_steps = int(steps_list[0].get("value", 0))
        if calories_list and len(calories_list) > 0:
            today_calories = int(calories_list[0].get("value", 0))
        if activity_list and len(activity_list) > 0:
            summary = activity_list[0]
            today_distance = summary.get("distance", 0)
            today_floors = summary.get("floors", 0)
            today_active_minutes = summary.get("veryActiveMinutes", 0) + summary.get("fairlyActiveMinutes", 0)
        if hr_list and len(hr_list) > 0:
            hr_value = hr_list[0].get("value", {})
            resting_hr = hr_value.get("restingHeartRate") if isinstance(hr_value, dict) else hr_value
            
            # Extract HR zones and calculate weighted average HR
            heart_rate_zones = hr_value.get("heartRateZones", []) if isinstance(hr_value, dict) else []
            hr_zones = {}
            total_minutes = 0
            weighted_hr_sum = 0
            
            for zone in heart_rate_zones:
                name = zone.get("name", "")
                minutes = zone.get("minutes", 0)
                max_hr = zone.get("max", 0)
                min_hr = zone.get("min", 0)
                
                if "Fat Burn" in name:
                    hr_zones["fat_burn"] = minutes
                    # Estimate avg HR in Fat Burn zone
                    weighted_hr_sum += ((min_hr + max_hr) / 2) * minutes
                    total_minutes += minutes
                elif "Cardio" in name:
                    hr_zones["cardio"] = minutes
                    weighted_hr_sum += ((min_hr + max_hr) / 2) * minutes
                    total_minutes += minutes
                elif "Peak" in name:
                    hr_zones["peak"] = minutes
                    weighted_hr_sum += ((min_hr + max_hr) / 2) * minutes
                    total_minutes += minutes
                elif "Out of Range" in name:
                    # Exclude from average (mostly resting/sedentary)
                    pass
            
            # Calculate average HR (weighted by time in each zone)
            if total_minutes > 0:
                avg_hr = round(weighted_hr_sum / total_minutes)
            else:
                avg_hr = resting_hr  # Fallback to resting HR
        else:
            resting_hr = None
            avg_hr = None
            hr_zones = {}
        sleep_list = sleep_data.get("sleep", []) if sleep_data else []
        if sleep_list and len(sleep_list) > 0:
            sleep_summary = sleep_list[0]
            sleep_duration = sleep_summary.get("duration", 0)
            sleep_hours = round(sleep_duration / 3600000, 1) if sleep_duration else None
            sleep_efficiency = sleep_summary.get("efficiency")
            awake_count = sleep_summary.get("minutesAwake")
        
        # Calculate trends vs 7-day average
        week_start = (datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=7)).strftime("%Y-%m-%d")
        week_steps = client.get_steps(week_start, target_date)
        week_calories = client.get_calories(week_start, target_date)
        
        week_steps_list = week_steps.get("activities-steps", []) if week_steps else []
        week_calories_list = week_calories.get("activities-calories", []) if week_calories else []
        
        avg_steps = 0
        avg_calories = 0
        valid_days = 0
        
        for entry in week_steps_list:
            val = entry.get("value", 0)
            # Skip today if it's partial
            if entry.get("dateTime") == target_date:
                continue
            avg_steps += int(val)
            valid_days += 1
        
        for entry in week_calories_list:
            if entry.get("dateTime") == target_date:
                continue
            avg_calories += int(entry.get("value", 0))
        
        if valid_days > 0:
            avg_steps = avg_steps // valid_days
            avg_calories = avg_calories // valid_days
            steps_trend = ((today_steps - avg_steps) / avg_steps * 100) if avg_steps > 0 else 0
            calories_trend = ((today_calories - avg_calories) / avg_calories * 100) if avg_calories > 0 else 0
        else:
            steps_trend = 0
            calories_trend = 0
        
        activity_level = _calculate_activity_level(today_steps, today_calories, today_active_minutes)
        
        # Get yesterday's activities
        yesterday = (datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
        yesterday_activities_raw = client._request(f"1/user/-/activities/date/{yesterday}.json")
        yesterday_activities = yesterday_activities_raw.get("activities", []) if yesterday_activities_raw else []
        
        # Get yesterday's Active Zone Minutes
        try:
            yesterday_azm_raw = client._request(f"1/user/-/activities/active-zone-minutes/date/{yesterday}/1d.json")
            azm_list = yesterday_azm_raw.get("activities-active-zone-minutes", []) if yesterday_azm_raw else []
            if azm_list and len(azm_list) > 0:
                yesterday_azm = azm_list[0].get("value", {})
            else:
                yesterday_azm = {}
        except Exception as e:
            logging.warning(f"Failed to fetch Active Zone Minutes for {yesterday}: {e}")
            yesterday_azm = {}
        
        # Build data dict
        data = {
            "date": target_date,
            "steps_today": today_steps,
            "calories_today": today_calories,
            "distance_today": today_distance,
            "floors_today": today_floors,
            "active_minutes": today_active_minutes,
            "activity_level": activity_level,
            "resting_hr": resting_hr,
            "avg_hr": avg_hr,
            "hr_zones": hr_zones,
            "sleep_hours": sleep_hours,
            "sleep_efficiency": sleep_efficiency,
            "awake_count": awake_count,
            "steps_trend": round(steps_trend, 1),
            "calories_trend": round(calories_trend, 1),
            "avg_steps_7d": avg_steps,
            "avg_calories_7d": avg_calories
        }
        
        # Format output
        if args.format == "json":
            print(json.dumps(data, indent=2))
        elif args.format == "brief":
            print(_format_brief_briefing(data))
        else:  # text
            print(_format_text_briefing(data, yesterday_activities=yesterday_activities, yesterday_azm=yesterday_azm))
    
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

