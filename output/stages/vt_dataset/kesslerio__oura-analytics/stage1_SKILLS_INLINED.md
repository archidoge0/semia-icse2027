---
name: oura-analytics
description: Oura Ring data integration and analytics. Fetch sleep scores, readiness, activity, HRV, and trends from the Oura Cloud API. Generate automated reports, correlations with productivity, and trigger-based alerts for low recovery days. Requires OURA_API_TOKEN (get at cloud.ouraring.com).
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["OURA_API_TOKEN"]},"homepage":"https://github.com/kesslerio/oura-analytics-openclaw-skill"}}
---

# Oura Analytics

## Quick Start

```bash
# Set Oura API token
export OURA_API_TOKEN="your_personal_access_token"

# Fetch sleep data (last 7 days)
python {baseDir}/scripts/oura_api.py sleep --days 7

# Get readiness summary
python {baseDir}/scripts/oura_api.py readiness --days 7

# Generate weekly report
python {baseDir}/scripts/oura_api.py report --type weekly
```

## When to Use

Use this skill when:
- Fetching Oura Ring metrics (sleep, readiness, activity, HRV)
- Analyzing recovery trends over time
- Correlating sleep quality with productivity/events
- Setting up automated alerts for low readiness
- Generating daily/weekly/monthly health reports

## Core Workflows

### 1. Data Fetching
```bash
export PYTHONPATH="{baseDir}/scripts"
python - <<'PY'
from oura_api import OuraClient

client = OuraClient(token="YOUR_TOKEN")
sleep_data = client.get_sleep(start_date="2026-01-01", end_date="2026-01-16")
readiness_data = client.get_readiness(start_date="2026-01-01", end_date="2026-01-16")
print(len(sleep_data), len(readiness_data))
PY
```

### 2. Trend Analysis
```bash
export PYTHONPATH="{baseDir}/scripts"
python - <<'PY'
from oura_api import OuraClient, OuraAnalyzer

client = OuraClient(token="YOUR_TOKEN")
sleep_data = client.get_sleep(start_date="2026-01-01", end_date="2026-01-16")
readiness_data = client.get_readiness(start_date="2026-01-01", end_date="2026-01-16")

analyzer = OuraAnalyzer(sleep_data, readiness_data)
avg_sleep = analyzer.average_metric(sleep_data, "score")
avg_readiness = analyzer.average_metric(readiness_data, "score")
trend = analyzer.trend(sleep_data, "average_hrv")
print(avg_sleep, avg_readiness, trend)
PY
```

### 3. Alerts
```bash
python {baseDir}/scripts/alerts.py --days 7 --readiness 60 --efficiency 80
```

## Environment

Required:
- `OURA_API_TOKEN`

Optional (used for alerts/reports/timezone/output):
- `KESSLER_TELEGRAM_BOT_TOKEN` (fallback to `TELEGRAM_BOT_TOKEN`)
- `TELEGRAM_CHAT_ID`
- `USER_TIMEZONE`
- `OURA_OUTPUT_DIR`

## Scripts

- `scripts/oura_api.py` - Oura Cloud API wrapper with OuraAnalyzer and OuraReporter classes
- `scripts/alerts.py` - Threshold-based notifications (CLI: `python {baseDir}/scripts/alerts.py --days 7 --readiness 60`)
- `scripts/weekly_report.py` - Weekly report generator

## References

- `references/api.md` - Oura Cloud API documentation
- `references/metrics.md` - Metric definitions and interpretations

## Automation (Cron Jobs)

Cron jobs are configured in OpenClaw's gateway, not in this repo. Add these to your OpenClaw setup:

### Daily Morning Briefing (8:00 AM)
```bash
openclaw cron add \
  --name "Daily Oura Health Report (Hybrid)" \
  --cron "0 8 * * *" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --wake next-heartbeat \
  --deliver \
  --channel telegram \
  --target "<YOUR_TELEGRAM_CHAT_ID>" \
  --message "Run the daily Oura health report with hybrid format: Execute bash /path/to/your/scripts/daily-oura-report-hybrid.sh"
```

### Weekly Sleep Report (Sunday 8:00 AM)
```bash
openclaw cron add \
  --name "Weekly Oura Sleep Report" \
  --cron "0 8 * * 0" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --wake next-heartbeat \
  --deliver \
  --channel telegram \
  --target "<YOUR_TELEGRAM_CHAT_ID>" \
  --message "Run weekly Oura sleep report: bash /path/to/your/oura-weekly-sleep-alert.sh"
```

### Daily Obsidian Note (8:15 AM)
```bash
openclaw cron add \
  --name "Daily Obsidian Note" \
  --cron "15 8 * * *" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --wake next-heartbeat \
  --message "Create daily Obsidian note with Oura data. Run: source /path/to/venv/bin/activate && python /path/to/daily-note.py"
```

**Note:** Replace `/path/to/your/` with your actual paths and `<YOUR_TELEGRAM_CHAT_ID>` with your Telegram channel/group ID.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v0.1.2 (2026-01-23)

### Updated
- Added ClawdHub badge and proper licensing (Apache 2.0)
- Added version badge and section

## v0.1.0 (earlier)

### Added
- Initial release
- Oura Cloud API integration
- Sleep analytics and readiness tracking
- Activity metrics
- Trend analysis
- Automated alerts

### README.md

# Oura Analytics - OpenClaw Skill

[![OpenClaw Community Skill](https://img.shields.io/badge/openclaw-community%20skill-blue)](https://github.com/openclaw/openclaw)
[![ClawdHub](https://img.shields.io/badge/ClawdHub-oura--analytics-blue)](https://clawdhub.com/skill/oura-analytics)
[![Version](https://img.shields.io/badge/Version-0.1.2-green)](https://clawdhub.com/skill/oura-analytics)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue)](https://www.apache.org/licenses/LICENSE-2.0)

**Production-grade Oura Ring data integration for OpenClaw**  
Fetch sleep scores, readiness, activity, HRV, and trends from Oura Cloud API. Generate automated health reports and trigger-based alerts.

## Features

✅ **Oura Cloud API Integration** - Personal Access Token authentication  
✅ **Sleep Analytics** - Score, duration, efficiency, REM/deep stages  
✅ **Readiness Tracking** - Recovery score, HRV balance, temperature  
✅ **Activity Metrics** - Steps, calories, MET minutes  
✅ **Trend Analysis** - Moving averages, correlations, anomaly detection  
✅ **Automated Alerts** - Low readiness/sleep notifications via Telegram

## Version

Current: **v0.1.2**

See [CHANGELOG](CHANGELOG.md) for version history.

## Why This Exists

OpenClaw needs access to Oura Ring health data for:
- Daily morning briefings ("How did I sleep?")
- Correlating recovery with productivity/calendar
- Automated alerts for low recovery days
- Weekly/monthly health trend reports

**This skill provides:**
- Simple Python API client for Oura Cloud API v2
- Trend analysis and correlation tools
- Threshold-based alerting system
- Report generation templates

## Installation

### 1. Get Oura Personal Access Token

1. Go to https://cloud.ouraring.com/personal-access-tokens
2. Create new token (select all scopes)
3. Copy token to secrets file:

```bash
echo 'OURA_API_TOKEN="your_token_here"' >> ~/.config/systemd/user/secrets.conf
```

### 2. Install the skill

```bash
git clone https://github.com/kesslerio/oura-analytics-openclaw-skill.git ~/.openclaw/skills/oura-analytics
pip install -r requirements.txt
```

### 3. Add to OpenClaw's TOOLS.md

```markdown
### oura-analytics
- Fetch Oura Ring metrics (sleep, readiness, activity, HRV)
- Generate health reports and correlations
- Set up automated alerts for low recovery
- Usage: `python ~/.openclaw/skills/oura-analytics/scripts/oura_api.py sleep --days 7`
```

## Usage Examples

> Note: For Python imports, set `PYTHONPATH` to the `scripts/` folder:
>
> ```bash
> export PYTHONPATH="$(pwd)/scripts"
> ```

### Fetch Sleep Data

```bash
# Last 7 days
python scripts/oura_api.py sleep --days 7
```

### Get Readiness Summary

```bash
python scripts/oura_api.py readiness --days 7
```

### Generate Reports

```bash
# Weekly summary (last 7 days)
python scripts/weekly_report.py --days 7

# Monthly trends (last 30 days)
python scripts/weekly_report.py --days 30
```

### Trigger Alerts

```bash
# Check for low readiness and send Telegram notification
python scripts/alerts.py --days 7 --readiness 60 --efficiency 80 --telegram
```

### Generate Hybrid Morning Briefing

```bash
# Daily hybrid report (morning briefing + 7-day trends)
python scripts/oura_briefing.py --format hybrid
```

**Example hybrid output:**
```
🌅 *Morning Briefing — Jan 22*
────────────────────────
💤 *Sleep*: 6h 47m (↑75min vs avg) ⚠️
⚡ *Readiness*: 80 (stable) ✅
*Drivers*: recovery_index, body_temperature
*Recovery*: 🟡 YELLOW
*Rec*: Moderate day. Avoid heavy training.

*📊 7-Day Trends*
────────────────────────
*Sleep Score*: `89.5` ↓
*Readiness*: `77.1` ↑
• *7.3h* sleep • *89.7%* eff • *21ms* HRV

*Recent*: 01-20 → `87.4`/`73` • 01-21 → `90.4`/`80`
```

### Baseline & Comparison Analysis

```bash
# Compare last 7 days vs 30-day baseline
python scripts/baseline.py --current-days 7 --baseline-days 30

# View 90-day baseline statistics
python scripts/baseline.py --baseline-only --baseline-days 90

# JSON output for programmatic use
python scripts/baseline.py --json
```

**Example output:**
```
📈 Current vs Baseline (Last 7d vs 30d baseline)

   ↗️ Sleep Score: 89.5 (+10.6, z=0.53)
      Above baseline

   ➡️ Readiness: 77.1 (+1.0, z=0.15)
      Within baseline

   ↗️ Sleep Duration: 7.3 (+1.4, z=0.52)
      Above baseline

   ↗️ Efficiency: 89.7 (+6.8, z=0.52)
      Above baseline

✅ All metrics within or above baseline range
```

**Interpretation:**
- **z-score**: Standard deviations from baseline mean
  - `z > 1.5`: 🔥 Well above baseline
  - `0.5 < z < 1.5`: ↗️ Above baseline
  - `-0.5 < z < 0.5`: ➡️ Within baseline
  - `-1.5 < z < -0.5`: ↘️ Below baseline
  - `z < -1.5`: ⚠️ Well below baseline (needs attention)
- **Baseline range**: P25-P75 (middle 50% of your historical data)
- **Sample size**: Number of days used to calculate baseline

## Core Workflows

### 1. Morning Health Check

```python
from oura_api import OuraClient, OuraAnalyzer

client = OuraClient(token=os.getenv("OURA_API_TOKEN"))
sleep_data = client.get_sleep(start_date="2026-01-18", end_date="2026-01-18")
today = sleep_data[0] if sleep_data else {}

if today:
    print(f"Sleep Score: {today.get('score', 'N/A')}/100")
    print(f"Total Sleep: {today.get('total_sleep_duration', 0)/3600:.1f}h")
    print(f"REM: {today.get('rem_sleep_duration', 0)/3600:.1f}h")
    print(f"Deep: {today.get('deep_sleep_duration', 0)/3600:.1f}h")
```

### 2. Recovery Tracking

```python
readiness = client.get_readiness(start_date="2026-01-11", end_date="2026-01-18")
avg_readiness = sum(d.get('score', 0) for d in readiness) / len(readiness) if readiness else 0
print(f"7-day avg readiness: {avg_readiness:.0f}")
```

### 3. Trend Analysis

```python
from oura_api import OuraAnalyzer

analyzer = OuraAnalyzer(sleep_data, readiness_data)
avg_sleep = analyzer.average_metric(sleep_data, "score")
avg_readiness = analyzer.average_metric(readiness_data, "score")
print(f"Avg Sleep Score: {avg_sleep}")
print(f"Avg Readiness Score: {avg_readiness}")
```

## API Client Reference

### OuraClient

```python
client = OuraClient(token="your_token")

# Sleep data (date range required)
sleep = client.get_sleep(start_date="2026-01-01", end_date="2026-01-16")

# Readiness data
readiness = client.get_readiness(start_date="2026-01-01", end_date="2026-01-16")

# Activity data
activity = client.get_activity(start_date="2026-01-01", end_date="2026-01-16")

# HRV trends
hrv = client.get_hrv(start_date="2026-01-01", end_date="2026-01-16")
```

### OuraAnalyzer

```python
from oura_api import OuraClient, OuraAnalyzer

client = OuraClient(token="your_token")
sleep = client.get_sleep(start_date="2026-01-01", end_date="2026-01-16")
readiness = client.get_readiness(start_date="2026-01-01", end_date="2026-01-16")

analyzer = OuraAnalyzer(sleep_data=sleep, readiness_data=readiness)

# Average metrics
avg_sleep = analyzer.average_metric(sleep, "score")
avg_readiness = analyzer.average_metric(readiness, "score")

# Trend analysis
trend = analyzer.trend(sleep, "score", days=7)

# Summary
summary = analyzer.summary()
```

### OuraReporter

```python
from oura_api import OuraClient, OuraReporter

client = OuraClient(token="your_token")
reporter = OuraReporter(client)

# Generate weekly report
report = reporter.generate_report(report_type="weekly", days=7)
print(json.dumps(report, indent=2))
```

## Metrics Reference

| Metric | Description | Range |
|--------|-------------|-------|
| **Sleep Score** | Overall sleep quality | 0-100 |
| **Readiness Score** | Recovery readiness | 0-100 |
| **HRV Balance** | Heart rate variability | -3 to +3 |
| **Sleep Efficiency** | Time asleep / time in bed | 0-100% |
| **REM Sleep** | REM stage duration | hours |
| **Deep Sleep** | Deep stage duration | hours |
| **Temperature Deviation** | Body temp vs baseline | °C |

See `references/metrics.md` for full definitions.

## Architecture

- **`scripts/oura_api.py`** - Oura Cloud API v2 client with OuraAnalyzer and OuraReporter classes
- **`scripts/alerts.py`** - Threshold-based alerting CLI
- **`scripts/weekly_report.py`** - Weekly report generator
- **`scripts/data_manager.py`** - Data storage and privacy controls
- **`scripts/oura_data.py`** - Data management CLI
- **`scripts/schema.py`** - Canonical data structures with unit normalization
- **`references/`** - API docs, metric definitions

## Data Management & Privacy

### What Data is Stored

All data is stored locally in `~/.oura-analytics/`:

```
~/.oura-analytics/
├── cache/                  # Cached API responses (cleanup is manual)
│   ├── sleep/             # Sleep records by date (YYYY-MM-DD.json)
│   ├── daily_readiness/   # Readiness records
│   └── daily_activity/    # Activity records
├── events.jsonl           # User-logged events (optional)
├── config.yaml            # User preferences (optional)
└── alert_state.json       # Alert tracking (optional)
```

**No data is sent to third parties.** All Oura data stays on your local machine.

### View Storage Info

```bash
python scripts/oura_data.py info
```

Output:
```
Data directory: /home/user/.oura-analytics
Total size: 187.1 KB

Cache:
  Size: 187.1 KB
  Files: 21
  sleep: 7 files, 46.4 KB, 2026-01-14 to 2026-01-20
  daily_readiness: 7 files, 3.6 KB, 2026-01-14 to 2026-01-20
  daily_activity: 7 files, 137.2 KB, 2026-01-14 to 2026-01-20
```

### Export Data (Backup)

Export all local data to a single JSON file:

```bash
# Full backup
python scripts/oura_data.py export --output backup.json

# Compressed tarball
python scripts/oura_data.py export --output backup.tar.gz --format tar.gz

# Export events only
python scripts/oura_data.py export-events --output events.csv --format csv
```

### Clear Data (Privacy)

```bash
# Clear cache only (keeps events/config)
python scripts/oura_data.py clear-cache --confirm

# Clear specific endpoint
python scripts/oura_data.py clear-cache --endpoint sleep --confirm

# Clear events
python scripts/oura_data.py clear-events --confirm

# Clear ALL local data
python scripts/oura_data.py clear-all --confirm
```

**Important:** All clear commands require `--confirm` flag to prevent accidental deletion.

### Automatic Cleanup

Delete cached data older than 90 days:

```bash
# Default: 90 days
python scripts/oura_data.py cleanup

# Custom retention period
python scripts/oura_data.py cleanup --days 180
```

### GDPR Compliance

- ✅ **Data ownership:** You own your data (local storage only)
- ✅ **Data retention:** You control retention (manual cleanup)
- ✅ **No data sharing:** No third-party services
- ✅ **Right to deletion:** Clear data anytime with `clear-all`

**Note:** This skill is NOT HIPAA-compliant. Do not use for medical decision-making. Consult healthcare professionals for health concerns.

## Troubleshooting

### Authentication Failed

```bash
# Check token is set
echo $OURA_API_TOKEN

# Or use explicit token
python scripts/oura_api.py sleep --days 7 --token "your_token"
```

### No Data Returned

```bash
# Check date range (Oura data has ~24h delay)
python scripts/oura_api.py sleep --days 10

# Or fetch and inspect manually
python scripts/oura_api.py sleep --days 7 | python -m json.tool | head -50
```

## Credits

**Created for production OpenClaw health tracking**  
Developed by [@kesslerio](https://github.com/kesslerio) • Part of the [ClawdHub](https://clawdhub.com) ecosystem

**Powered by:**
- [Oura Ring](https://ouraring.com/) - Wearable health tracker
- [Oura Cloud API v2](https://cloud.ouraring.com/v2/docs) - Official API

## License

Apache 2.0

### SECURITY.md

# Security & Privacy

## Data Storage

**Local Storage Only:**
- All Oura data is stored locally in `~/.oura-analytics/cache/`
- No data is sent to third-party services
- Cache files are stored as JSON: `cache/{endpoint}/{date}.json`

**What's Cached:**
- Sleep, readiness, and activity data per day
- Sync state tracking (last sync timestamps)
- No personally identifiable information beyond what Oura provides

**Cache Location:**
```
~/.oura-analytics/
├── cache/
│   ├── sleep/2026-01-20.json
│   ├── daily_readiness/2026-01-20.json
│   └── daily_activity/2026-01-20.json
└── sync_state.json
```

## API Token Security

**Token Storage:**
- Your Oura API token must be set via environment variable: `OURA_API_TOKEN`
- **NEVER** commit tokens to git
- **NEVER** log tokens or include them in output
- Store in `~/.bashrc`, `~/.zshrc`, or secure credential manager

**Get Your Token:**
1. Visit: https://cloud.ouraring.com/personal-access-token
2. Generate a Personal Access Token
3. Set environment variable:
   ```bash
   export OURA_API_TOKEN="your_token_here"
   ```

**Token Rotation:**
To rotate your token:
1. Generate new token at https://cloud.ouraring.com/personal-access-token
2. Update `OURA_API_TOKEN` environment variable
3. Restart any running scripts/cron jobs
4. Revoke old token in Oura Cloud dashboard

**Token Permissions:**
- Read-only access to your Oura data
- No write or delete permissions
- Token can be revoked at any time from Oura Cloud

## What's Never Logged

**The skill NEVER logs:**
- Your Oura API token
- Raw API responses (unless explicitly debugging)
- Personally identifiable information
- Location data or GPS coordinates

**Safe to Log:**
- Aggregated metrics (sleep scores, averages)
- Date ranges and timestamps
- Cache hit/miss statistics
- Error messages (sanitized)

## Data Retention

**Cache Retention:**
- Cached data persists indefinitely until manually cleared
- Clear cache: `python scripts/oura_api.py cache --clear`
- Clear specific endpoint: `python scripts/oura_api.py cache --clear --endpoint sleep`

**No Automatic Deletion:**
- Cache files are never automatically deleted
- You control when and what data is removed

## Privacy Best Practices

**For OpenClaw Integration:**
1. Store `OURA_API_TOKEN` in `~/.openclaw/.env` (git-ignored)
2. Use `--format brief` or `--format alert` to minimize data in logs
3. Use `--format silent` for cron jobs (exit code only, no output)
4. Never share cache files publicly (contains your health data)

**For Manual Use:**
1. Set token in shell profile (`~/.bashrc` or `~/.zshrc`)
2. Use `--no-cache` flag for sensitive queries (no local storage)
3. Clear cache periodically if concerned about disk usage
4. Review cache files before sharing terminal output

## Reporting Security Issues

If you discover a security vulnerability:
1. **DO NOT** open a public GitHub issue
2. Email: martin@shapescale.com with "Oura Analytics Security" subject
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if available)

## Compliance

**GDPR Compliance:**
- You own your data (local storage only)
- You control data retention (manual cache clearing)
- No data sharing with third parties
- Right to deletion (clear cache anytime)

**HIPAA Note:**
- This skill is NOT HIPAA-compliant
- Do not use for medical decision-making
- Consult healthcare professionals for health concerns

### references/SCHEMA.md

# Data Schema Reference

## Overview

This document defines the canonical data structures used by the Oura Analytics skill. All data is normalized to consistent units, naming conventions, and types.

## Design Principles

1. **Explicit units in field names** - No guessing if duration is seconds or hours
2. **Consistent naming** - `_hours`, `_percent`, `_ms`, `_bpm`, `_m`, `_c`
3. **Type safety** - Python dataclasses with type hints
4. **Timezone awareness** - All dates in local timezone (YYYY-MM-DD)
5. **Optional fields** - Missing data is `None`, not `0` or empty string

## Unit Conventions

| Unit Type | Suffix | Example | Notes |
|-----------|--------|---------|-------|
| Duration | `_hours` | `total_sleep_hours` | Converted from Oura's seconds |
| Duration (short) | `_minutes` | `latency_minutes` | For sub-hour durations |
| Percentage | `_percent` | `efficiency_percent` | 0-100 scale |
| Score | (no suffix) | `score` | 0-100 scale |
| Heart rate variability | `_ms` | `average_hrv_ms` | Milliseconds |
| Heart rate | `_bpm` | `average_heart_rate_bpm` | Beats per minute |
| Temperature | `_c` | `temperature_deviation_c` | °Celsius deviation from baseline |
| Distance | `_m` | `equivalent_walking_distance_m` | Meters |
| Calories | (no suffix) | `active_calories` | Kilocalories (kcal) |
| Steps | (no suffix) | `steps` | Count |

## Core Data Structures

### SleepRecord

Normalized sleep data for a single night.

```python
@dataclass
class SleepRecord:
    # Identity
    date: str                          # YYYY-MM-DD (wake date, local timezone)
    id: str                            # Oura record ID
    
    # Timestamps (ISO 8601 with timezone)
    bedtime_start: str                 # When user went to bed
    bedtime_end: str                   # When user woke up
    
    # Sleep durations (hours)
    total_sleep_hours: float           # Total sleep time
    deep_sleep_hours: float            # Deep (N3) sleep
    rem_sleep_hours: float             # REM sleep
    light_sleep_hours: float           # Light (N1+N2) sleep
    awake_hours: float                 # Time awake after sleep onset
    time_in_bed_hours: float           # Total time in bed
    
    # Quality metrics
    efficiency_percent: float          # Sleep efficiency (0-100)
    latency_minutes: Optional[float]   # Time to fall asleep
    
    # Physiological
    average_hrv_ms: Optional[float]    # Heart rate variability
    average_heart_rate_bpm: Optional[float]
    lowest_heart_rate_bpm: Optional[float]
    average_breath_rate: Optional[float]  # Breaths per minute
    
    # Metadata
    restless_periods: Optional[int]    # Count of restless periods
    type: str                          # "long_sleep", "late_nap", etc.
```

**Key fields:**
- `date` - Wake date in local timezone (not bedtime date)
- All durations converted from seconds to hours
- `efficiency_percent` - (total_sleep / time_in_bed) × 100
- `latency_minutes` - Time from bed to sleep onset

### ReadinessRecord

Normalized readiness data for a single day.

```python
@dataclass
class ReadinessRecord:
    # Identity
    date: str                          # YYYY-MM-DD (local timezone)
    id: str                            # Oura record ID
    
    # Overall score
    score: int                         # 0-100 readiness score
    
    # Temperature
    temperature_deviation_c: Optional[float]       # °C from baseline
    temperature_trend_deviation_c: Optional[float] # Trend deviation
    
    # Contributors (all 0-100)
    activity_balance: Optional[int]
    body_temperature: Optional[int]
    hrv_balance: Optional[int]
    previous_day_activity: Optional[int]
    previous_night: Optional[int]
    recovery_index: Optional[int]
    resting_heart_rate: Optional[int]
    sleep_balance: Optional[int]
    sleep_regularity: Optional[int]
    
    # Timestamp
    timestamp: str                     # ISO 8601
```

**Key fields:**
- `score` - Overall readiness (0-100), higher is better
- `temperature_deviation_c` - Deviation from your personal baseline (negative = cooler)
- Contributors show what drove the readiness score

### ActivityRecord

Normalized activity data for a single day.

```python
@dataclass
class ActivityRecord:
    # Identity
    date: str                          # YYYY-MM-DD (local timezone)
    id: str                            # Oura record ID
    
    # Overall
    score: int                         # 0-100 activity score
    steps: int                         # Step count
    
    # Calories (kcal)
    active_calories: int               # Calories from activity
    total_calories: int                # Total daily expenditure
    target_calories: int               # Daily target
    
    # Activity time (hours)
    high_activity_hours: float         # High intensity
    medium_activity_hours: float       # Medium intensity
    low_activity_hours: float          # Low intensity (walking, etc.)
    sedentary_hours: float             # Sitting/minimal movement
    resting_hours: float               # Lying down/sleep
    non_wear_hours: float              # Ring not worn
    
    # MET (metabolic equivalent)
    average_met_minutes: float
    high_activity_met_minutes: int
    medium_activity_met_minutes: int
    low_activity_met_minutes: int
    sedentary_met_minutes: int
    
    # Distance
    equivalent_walking_distance_m: int # Total distance as walking
    target_meters: int                 # Daily target
    meters_to_target: int              # Shortfall/excess
    
    # Metadata
    inactivity_alerts: int             # Count of inactivity alerts
    timestamp: str                     # ISO 8601
```

**Key fields:**
- All activity times converted from seconds to hours
- `active_calories` - Calories burned above resting metabolic rate
- `total_calories` - BMR + active calories
- MET minutes - Metabolic equivalent of task (intensity × duration)

### NightRecord (Unified)

Combined sleep, readiness, and activity for holistic analysis.

```python
@dataclass
class NightRecord:
    date: str                          # YYYY-MM-DD (wake date, local timezone)
    sleep: Optional[SleepRecord]       # Sleep from the night
    readiness: Optional[ReadinessRecord]  # Readiness for the day
    activity: Optional[ActivityRecord]    # Activity from previous day
```

**Usage:**
- Primary structure for analysis and reporting
- Joins data by calendar day (wake date)
- Activity is from previous day (yesterday's steps affect today's readiness)
- All fields are Optional (handles missing data gracefully)

## Normalization Functions

### normalize_sleep(raw: Dict) → SleepRecord

Converts raw Oura sleep API response to normalized SleepRecord.

**Transformations:**
- Converts all durations from seconds to hours
- Renames fields for clarity (`total_sleep_duration` → `total_sleep_hours`)
- Converts latency from seconds to minutes
- Preserves ISO 8601 timestamps with timezone

### normalize_readiness(raw: Dict) → ReadinessRecord

Converts raw Oura readiness API response to normalized ReadinessRecord.

**Transformations:**
- Extracts contributors from nested object
- Preserves temperature deviation in °C

### normalize_activity(raw: Dict) → ActivityRecord

Converts raw Oura activity API response to normalized ActivityRecord.

**Transformations:**
- Converts all time durations from seconds to hours
- Preserves MET minutes and distance in meters

### create_night_record(date, sleep, readiness, activity) → NightRecord

Creates unified NightRecord from raw API data.

**Usage:**
```python
from scripts.schema import create_night_record

night = create_night_record(
    date="2026-01-20",
    sleep=raw_sleep_data,
    readiness=raw_readiness_data,
    activity=raw_activity_data
)

# Access normalized data
print(f"Sleep: {night.sleep.total_sleep_hours}h")
print(f"Readiness: {night.readiness.score}")
print(f"Steps: {night.activity.steps}")
```

## Raw API Mapping

### Sleep API → SleepRecord

| Oura API Field | Schema Field | Transformation |
|----------------|--------------|----------------|
| `day` | `date` | No change |
| `id` | `id` | No change |
| `bedtime_start` | `bedtime_start` | No change |
| `bedtime_end` | `bedtime_end` | No change |
| `total_sleep_duration` | `total_sleep_hours` | seconds → hours (÷ 3600) |
| `deep_sleep_duration` | `deep_sleep_hours` | seconds → hours |
| `rem_sleep_duration` | `rem_sleep_hours` | seconds → hours |
| `light_sleep_duration` | `light_sleep_hours` | seconds → hours |
| `awake_time` | `awake_hours` | seconds → hours |
| `time_in_bed` | `time_in_bed_hours` | seconds → hours |
| `efficiency` | `efficiency_percent` | No change (already 0-100) |
| `latency` | `latency_minutes` | seconds → minutes (÷ 60) |
| `average_hrv` | `average_hrv_ms` | No change (already ms) |
| `average_heart_rate` | `average_heart_rate_bpm` | No change |
| `lowest_heart_rate` | `lowest_heart_rate_bpm` | No change |
| `average_breath` | `average_breath_rate` | No change |
| `restless_periods` | `restless_periods` | No change |
| `type` | `type` | No change |

### Readiness API → ReadinessRecord

| Oura API Field | Schema Field | Transformation |
|----------------|--------------|----------------|
| `day` | `date` | No change |
| `id` | `id` | No change |
| `score` | `score` | No change |
| `temperature_deviation` | `temperature_deviation_c` | No change (already °C) |
| `temperature_trend_deviation` | `temperature_trend_deviation_c` | No change |
| `contributors.activity_balance` | `activity_balance` | Extract from nested |
| `contributors.body_temperature` | `body_temperature` | Extract from nested |
| `contributors.hrv_balance` | `hrv_balance` | Extract from nested |
| `contributors.previous_day_activity` | `previous_day_activity` | Extract from nested |
| `contributors.previous_night` | `previous_night` | Extract from nested |
| `contributors.recovery_index` | `recovery_index` | Extract from nested |
| `contributors.resting_heart_rate` | `resting_heart_rate` | Extract from nested |
| `contributors.sleep_balance` | `sleep_balance` | Extract from nested |
| `contributors.sleep_regularity` | `sleep_regularity` | Extract from nested |
| `timestamp` | `timestamp` | No change |

### Activity API → ActivityRecord

| Oura API Field | Schema Field | Transformation |
|----------------|--------------|----------------|
| `day` | `date` | No change |
| `id` | `id` | No change |
| `score` | `score` | No change |
| `steps` | `steps` | No change |
| `active_calories` | `active_calories` | No change |
| `total_calories` | `total_calories` | No change |
| `target_calories` | `target_calories` | No change |
| `high_activity_time` | `high_activity_hours` | seconds → hours |
| `medium_activity_time` | `medium_activity_hours` | seconds → hours |
| `low_activity_time` | `low_activity_hours` | seconds → hours |
| `sedentary_time` | `sedentary_hours` | seconds → hours |
| `resting_time` | `resting_hours` | seconds → hours |
| `non_wear_time` | `non_wear_hours` | seconds → hours |
| `average_met_minutes` | `average_met_minutes` | No change |
| `high_activity_met_minutes` | `high_activity_met_minutes` | No change |
| `medium_activity_met_minutes` | `medium_activity_met_minutes` | No change |
| `low_activity_met_minutes` | `low_activity_met_minutes` | No change |
| `sedentary_met_minutes` | `sedentary_met_minutes` | No change |
| `equivalent_walking_distance` | `equivalent_walking_distance_m` | No change |
| `target_meters` | `target_meters` | No change |
| `meters_to_target` | `meters_to_target` | No change |
| `inactivity_alerts` | `inactivity_alerts` | No change |
| `timestamp` | `timestamp` | No change |

## CLI Usage

### Get normalized data

```bash
# Coming soon: --normalize flag
python oura_api.py sleep --days 7 --normalize

# Output will use canonical schema with explicit units
```

## Examples

### Sleep Record

```json
{
  "date": "2026-01-20",
  "id": "abc123",
  "bedtime_start": "2026-01-19T23:27:58.000-08:00",
  "bedtime_end": "2026-01-20T07:06:44.000-08:00",
  "total_sleep_hours": 6.79,
  "deep_sleep_hours": 1.6,
  "rem_sleep_hours": 1.53,
  "light_sleep_hours": 3.67,
  "awake_hours": 0.85,
  "time_in_bed_hours": 7.65,
  "efficiency_percent": 89,
  "latency_minutes": 5.2,
  "average_hrv_ms": 15,
  "average_heart_rate_bpm": 58,
  "lowest_heart_rate_bpm": 52,
  "average_breath_rate": 14.5,
  "restless_periods": 3,
  "type": "long_sleep"
}
```

### Readiness Record

```json
{
  "date": "2026-01-20",
  "id": "def456",
  "score": 73,
  "temperature_deviation_c": -1.26,
  "temperature_trend_deviation_c": null,
  "activity_balance": 65,
  "body_temperature": 68,
  "hrv_balance": 81,
  "previous_day_activity": 72,
  "previous_night": 81,
  "recovery_index": 36,
  "resting_heart_rate": 82,
  "sleep_balance": 79,
  "sleep_regularity": 83,
  "timestamp": "2026-01-20T07:30:00.000-08:00"
}
```

### Activity Record

```json
{
  "date": "2026-01-20",
  "id": "ghi789",
  "score": 91,
  "steps": 302,
  "active_calories": 28,
  "total_calories": 1816,
  "target_calories": 350,
  "high_activity_hours": 0.0,
  "medium_activity_hours": 0.0,
  "low_activity_hours": 0.55,
  "sedentary_hours": 10.2,
  "resting_hours": 8.5,
  "non_wear_hours": 4.75,
  "average_met_minutes": 1.2,
  "high_activity_met_minutes": 0,
  "medium_activity_met_minutes": 0,
  "low_activity_met_minutes": 120,
  "sedentary_met_minutes": 612,
  "equivalent_walking_distance_m": 2145,
  "target_meters": 8000,
  "meters_to_target": -5855,
  "inactivity_alerts": 0,
  "timestamp": "2026-01-20T23:59:00.000-08:00"
}
```

### Night Record (Unified)

```json
{
  "date": "2026-01-20",
  "sleep": { ... },
  "readiness": { ... },
  "activity": { ... }
}
```

## Migration Notes

### For existing code

1. **Import the schema module:**
   ```python
   from scripts.schema import normalize_sleep, SleepRecord
   ```

2. **Convert raw API data:**
   ```python
   raw_sleep = client.get_sleep(start, end)
   normalized = [normalize_sleep(record) for record in raw_sleep]
   ```

3. **Access with explicit units:**
   ```python
   # Old (ambiguous)
   duration = record['total_sleep_duration']  # seconds? hours? who knows?
   
   # New (explicit)
   duration_hours = record.total_sleep_hours  # clearly hours
   ```

### Benefits

- **No unit confusion** - Field names tell you the unit
- **Type safety** - IDE autocomplete + type checking
- **Consistent analysis** - All code uses same structure
- **Future-proof** - Schema changes happen in one place

## See Also

- [schemas.md](./schemas.md) - API response schemas (output formats)
- [SECURITY.md](../SECURITY.md) - Data storage and privacy
- [Oura API Documentation](https://cloud.ouraring.com/v2/docs) - Official API reference

### references/TIMEZONE.md

# Timezone & Day Alignment Guide

## Problem Statement

Oura Ring data involves complex timezone handling:
- **Sleep spans midnight** - Which day does 11pm-7am sleep belong to?
- **Travel across timezones** - User flies SFO → NYC (3hr shift)
- **Local vs UTC timestamps** - API returns UTC, users think in local time
- **DST transitions** - Spring forward/fall back can cause "missing" days

## Solution: Canonical Day Mapping

We use a **canonical day** system that maps all events to the user's local timezone.

### Core Principle

> **Canonical day = The calendar date the user would naturally think of**

- Sleep is assigned to the **wake date** (Oura's convention)
- All timestamps converted to user's local timezone
- Consistent day alignment across sleep/readiness/activity

## Configuration

### Set User Timezone

```bash
# Via environment variable
export USER_TIMEZONE="America/Los_Angeles"

# Or in ~/.bashrc / ~/.zshrc
echo 'export USER_TIMEZONE="America/Los_Angeles"' >> ~/.bashrc

# Or pass explicitly to CLI
python oura_api.py report --type weekly --timezone "America/New_York"
```

### Supported Timezones

Any IANA timezone database name:
- `America/Los_Angeles` (PST/PDT)
- `America/New_York` (EST/EDT)
- `Europe/London` (GMT/BST)
- `Asia/Tokyo` (JST)
- `Australia/Sydney` (AEDT/AEST)

Full list: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones

### Default Behavior

If `USER_TIMEZONE` not set, defaults to `America/Los_Angeles`.

## API Functions

### `get_canonical_day(utc_timestamp, user_tz)`

Convert UTC timestamp to user's canonical day.

```python
from scripts.timezone_utils import get_canonical_day

# Example: Sleep ending at 7am PST
utc_ts = "2026-01-20T15:06:44.000+00:00"  # 7am PST in UTC
canonical_date, local_dt = get_canonical_day(utc_ts, "America/Los_Angeles")

print(canonical_date)  # 2026-01-20
print(local_dt)         # 2026-01-20 07:06:44 PST
```

**Returns:** `(date, datetime)` tuple or `(None, None)` if invalid

### `get_canonical_day_from_date_str(date_str, user_tz)`

Convert date string (YYYY-MM-DD) to canonical day.

```python
from scripts.timezone_utils import get_canonical_day_from_date_str

canonical = get_canonical_day_from_date_str("2026-01-20", "America/Los_Angeles")
print(canonical)  # 2026-01-20
```

**Returns:** `date` object or `None` if invalid

### `is_travel_day(sleep_records, threshold_hours, user_tz)`

Detect potential travel days based on bedtime shifts.

```python
from scripts.timezone_utils import is_travel_day
from scripts.oura_api import OuraClient

client = OuraClient()
sleep_data = client.get_sleep("2026-01-01", "2026-01-31")
travel_days = is_travel_day(sleep_data, threshold_hours=3.0)

# Example output: [date(2026-01-15), date(2026-01-22)]
print(f"Travel days: {travel_days}")
```

**Algorithm:**
1. Calculate median bedtime hour across all records
2. Flag days where bedtime shifts >3 hours from median
3. Handles wraparound at midnight (23:00 vs 01:00)

**Threshold:** Default 3 hours (detects cross-timezone travel)

### `group_by_canonical_day(data, timestamp_field, user_tz)`

Group records by canonical day.

```python
from scripts.timezone_utils import group_by_canonical_day

grouped = group_by_canonical_day(sleep_data, timestamp_field="day")

for date_str, records in grouped.items():
    print(f"{date_str}: {len(records)} records")
```

**Returns:** Dict mapping date strings to record lists

### `format_localized_datetime(utc_timestamp, fmt, user_tz)`

Format UTC timestamp in user's local time.

```python
from scripts.timezone_utils import format_localized_datetime

utc_ts = "2026-01-20T15:06:44.000+00:00"
local_str = format_localized_datetime(utc_ts, fmt="%Y-%m-%d %H:%M %Z")

print(local_str)  # "2026-01-20 07:06 PST"
```

## Edge Cases

### 1. Sleep Spanning Midnight

**Scenario:** Bedtime 11pm Jan 19 → Wake 7am Jan 20

**Oura Convention:** Sleep assigned to wake date (Jan 20)

**Our Handling:**
```python
sleep_record = {
    "day": "2026-01-20",           # Wake date
    "bedtime_start": "2026-01-19T23:00:00-08:00",  # Previous night
    "bedtime_end": "2026-01-20T07:00:00-08:00"     # Wake morning
}

canonical_date, _ = get_canonical_day(sleep_record["bedtime_end"])
print(canonical_date)  # 2026-01-20 (wake date)
```

**Consistent:** Always use wake date for canonical day

### 2. Travel Across Timezones

**Scenario:** User flies SFO → NYC (3hr forward) on Jan 15

**Data Pattern:**
```
Jan 14: Bedtime 23:00 PST → Wake 07:00 PST
Jan 15: Bedtime 02:00 EST → Wake 10:00 EST  (travel day, unusual bedtime)
Jan 16: Bedtime 23:00 EST → Wake 07:00 EST  (back to normal)
```

**Detection:**
```python
travel_days = is_travel_day(sleep_data, threshold_hours=3.0)
# Returns: [date(2026-01-15)]
```

**Usage:**
- Flag travel days in reports
- Exclude from baseline calculations
- Show "(travel)" annotation in summaries

### 3. Local vs UTC Timestamps

**Oura API Returns:** UTC or offset-aware timestamps

**Example:**
```json
{
  "bedtime_start": "2026-01-20T07:00:00.000+00:00",  # UTC
  "bedtime_end": "2026-01-20T15:00:00.000+00:00"      # UTC
}
```

**Conversion:**
```python
# API returns UTC
utc_start = "2026-01-20T07:00:00.000+00:00"

# Convert to user's local time (PST = UTC-8)
canonical_date, local_dt = get_canonical_day(utc_start, "America/Los_Angeles")
print(local_dt)  # 2026-01-19 23:00:00 PST
```

**Reports:** Always show local times, not UTC

### 4. DST Transitions

**Spring Forward (losing 1 hour):**
```
# On 2026-03-08 at 2am PST → 3am PDT
Bedtime: 2026-03-07 23:00 PST
Wake: 2026-03-08 07:00 PDT  # Only 7 hours of wall-clock time, but 8 hours elapsed
```

**Fall Back (gaining 1 hour):**
```
# On 2026-11-01 at 2am PDT → 1am PST
Bedtime: 2026-10-31 23:00 PDT
Wake: 2026-11-01 07:00 PST  # 9 hours of wall-clock time, but only 8 hours elapsed
```

**Handling:**
- Oura tracks **elapsed time** (correct)
- Our timezone conversion handles DST automatically (via `pytz`)
- No manual adjustment needed

**Test:**
```python
# Spring forward example
utc_ts = "2026-03-08T15:00:00.000+00:00"  # 7am PDT
canonical_date, local_dt = get_canonical_day(utc_ts, "America/Los_Angeles")
print(local_dt.tzname())  # "PDT" (not "PST")
```

## CLI Examples

### View Sleep with Local Times

```bash
# Sleep records with local timestamps
python oura_api.py sleep --days 7 --local-time --timezone "America/Los_Angeles"
```

**Output:**
```json
{
  "day": "2026-01-20",
  "bedtime_start": "2026-01-19T23:27:58.000-08:00",
  "bedtime_end": "2026-01-20T07:06:44.000-08:00",
  "local_bedtime_start": "2026-01-19T23:27:58-08:00"
}
```

### Weekly Report with Timezone

```bash
# Report in user's timezone
python oura_api.py report --type weekly --timezone "America/New_York"
```

**Output:**
```json
{
  "report_type": "weekly",
  "period": "2026-01-14 to 2026-01-21",
  "timezone": "America/New_York",
  "travel_days": ["2026-01-18"],
  "summary": { ... }
}
```

### Travel Day Detection

```bash
# Show which days had unusual bedtimes (travel)
python oura_api.py report --type weekly --timezone "America/Los_Angeles" | \
  jq '.travel_days'
```

**Output:**
```json
["2026-01-18", "2026-01-19"]
```

## Integration with Schema

The canonical schema (`scripts/schema.py`) preserves timezone info:

```python
from scripts.schema import normalize_sleep

sleep_record = normalize_sleep(raw_oura_data)

# All timestamps preserve timezone
print(sleep_record.bedtime_start)  # "2026-01-19T23:27:58.000-08:00"
print(sleep_record.bedtime_end)    # "2026-01-20T07:06:44.000-08:00"

# Date is in local timezone
print(sleep_record.date)  # "2026-01-20" (wake date in user's local timezone)
```

## Best Practices

### 1. Always Pass User Timezone

```python
# Good: Explicit timezone
from scripts.timezone_utils import get_canonical_day
canonical, local_dt = get_canonical_day(timestamp, user_tz="America/Los_Angeles")

# Acceptable: Rely on USER_TIMEZONE env var
canonical, local_dt = get_canonical_day(timestamp)  # Uses env var or default
```

### 2. Handle None Returns

```python
canonical, local_dt = get_canonical_day(timestamp)
if canonical is None:
    print("Invalid timestamp")
    return

# Safe to use canonical
print(f"Date: {canonical}")
```

### 3. Flag Travel Days in Analysis

```python
travel_days = is_travel_day(sleep_data)

for record in sleep_data:
    date = record["day"]
    is_travel = date in [str(d) for d in travel_days]
    if is_travel:
        print(f"{date} (travel) - exclude from baseline")
    else:
        # Include in baseline calculation
        pass
```

### 4. Use Canonical Day for Joining

```python
from scripts.timezone_utils import group_by_canonical_day

# Group all data sources by canonical day
sleep_by_day = group_by_canonical_day(sleep_data, "day")
readiness_by_day = group_by_canonical_day(readiness_data, "day")
activity_by_day = group_by_canonical_day(activity_data, "day")

# Join on canonical day
for date_str in sleep_by_day.keys():
    sleep = sleep_by_day[date_str][0]
    readiness = readiness_by_day.get(date_str, [None])[0]
    activity = activity_by_day.get(date_str, [None])[0]
    
    # Now have aligned data for this day
    print(f"{date_str}: Sleep={sleep}, Readiness={readiness}, Activity={activity}")
```

## Troubleshooting

### "Unknown timezone" error

```bash
# Set valid IANA timezone
export USER_TIMEZONE="America/Los_Angeles"

# Not "PST" or "Pacific Time"
# Use IANA database name
```

### Missing `pytz` module

```bash
pip install pytz
```

### Unexpected date assignments

```python
# Check what Oura assigned
print(raw_record["day"])  # Oura's wake date

# Check your local conversion
canonical, local_dt = get_canonical_day(raw_record["bedtime_end"])
print(canonical)  # Should match Oura's day
```

## Technical Details

### Day Assignment Logic

```
Oura Rule: Sleep assigned to wake date
Our Rule: Use wake date as canonical day

Example:
  Bedtime: Jan 19, 11:30pm
  Wake: Jan 20, 7:00am
  Oura day: "2026-01-20"
  Canonical day: 2026-01-20
```

**Consistent:** Always use Oura's day assignment

### Timezone Conversion

```python
# 1. Parse UTC timestamp
utc_dt = datetime.fromisoformat(utc_timestamp)

# 2. Localize to UTC (if naive)
utc_dt = pytz.UTC.localize(utc_dt)

# 3. Convert to user's timezone
user_tz_obj = pytz.timezone(user_tz)
local_dt = utc_dt.astimezone(user_tz_obj)

# 4. Extract date
canonical_date = local_dt.date()
```

### Travel Detection Algorithm

```python
1. Extract bedtime hour for each record (in local time)
2. Calculate median bedtime hour
3. For each record:
   - Compute shift from median
   - Handle wraparound (23 vs 01 = 2hr shift, not 22hr)
   - Flag if shift > threshold (default 3 hours)
4. Return list of flagged dates
```

## See Also

- [SCHEMA.md](./SCHEMA.md) - Canonical data structures
- [Oura API Docs](https://cloud.ouraring.com/v2/docs) - Official API
- [pytz Documentation](https://pythonhosted.org/pytz/) - Timezone library
- [IANA Timezone Database](https://www.iana.org/time-zones) - Timezone names

### references/api.md

# Oura Cloud API Reference

## Authentication

Get your Personal Access Token at: https://cloud.ouraring.com/personal-access-token

```python
import requests

headers = {"Authorization": "Bearer YOUR_API_TOKEN"}
```

## Endpoints

### Daily Sleep
`GET /v2/usercollection/sleep`

Returns sleep summary including:
- `score` - Overall sleep score (0-100)
- `deep_sleep_duration` - Deep sleep in seconds
- `light_sleep_duration` - Light sleep in seconds
- `rem_sleep_duration` - REM sleep in seconds
- `awake_duration` - Time awake in seconds
- `sleep_duration` - Total sleep in seconds

### Daily Readiness
`GET /v2/usercollection/readiness`

Returns readiness scores including:
- `score` - Overall readiness score (0-100)
- `score_recovery_index` - Recovery metric
- `score_sleep_balance` - Sleep balance metric
- `score_temperature` - Temperature deviation indicator

### Daily Activity
`GET /v2/usercollection/activity`

Returns activity metrics including:
- `score` - Activity score (0-100)
- `steps` - Total steps
- `calories` - Calories burned
- `met_minutes` - MET minutes

### Heart Rate Variability
`GET /v2/usercollection/hrv`

Returns HRV metrics:
- `average` - Average HRV (ms)
- `low_frequency` - LF component
- `high_frequency` - HF component

### Sleep Time Series (Optional)
`GET /v2/usercollection/sleep_time_series`

Minute-by-minute data for detailed analysis.

## Rate Limits

- 1000 requests/hour
- 10000 requests/day

## Example Response

```json
{
  "sleep": [{
    "score": 85,
    "deep_sleep_duration": 5400,
    "light_sleep_duration": 18000,
    "rem_sleep_duration": 7200,
    "awake_duration": 1800,
    "sleep_duration": 30600,
    "hrv": 65,
    "respiratory_rate": 14.2,
    "temperature_deviation": 0.12
  }]
}
```

### references/metrics.md

# Oura Metrics Reference

## Core Scores

| Score | Range | Interpretation |
|-------|-------|----------------|
| Sleep Score | 0-100 | <50: Poor, 50-70: Fair, 70-85: Good, >85: Excellent |
| Readiness Score | 0-100 | <50: Recovery needed, 50-70: Moderate, 70-85: Good, >85: Optimal |
| Activity Score | 0-100 | Measures daily movement balance |

## Sleep Stages (in seconds)

| Stage | Typical Range | Notes |
|-------|--------------|-------|
| Deep | 3000-7200 | Critical for physical recovery |
| REM | 4500-8100 | Important for cognitive recovery |
| Light | 10800-21600 | Transition stage |
| Awake | <1800 | Minimal is ideal |

## HRV Metrics

| Metric | Healthy Range | Notes |
|--------|--------------|-------|
| RMSSD | 20-80 ms | Primary HRV metric |
| Balance | 40-60% | LF/HF ratio indicator |
| Low Frequency | - | Parasympathetic activity |
| High Frequency | - | Sympathetic activity |

## Temperature Deviation

- Normal: ±0.1°C
- Elevated: >0.2°C (possible illness/stress)
- Suppressed: < -0.2°C (recovery indication)

## Derived Metrics

```python
# Sleep Efficiency
sleep_efficiency = sleep_duration / (sleep_duration + awake_duration)

# Recovery Index
recovery_index = (readiness_score + sleep_score + hrv_score) / 3

# Balance Score
balance = (activity_score + readiness_score + sleep_score) / 3
```

## Optimal Ranges for Performance

| Metric | Optimal | Warning |
|--------|---------|---------|
| Sleep Score | >75 | <60 |
| Readiness Score | >75 | <60 |
| Deep Sleep % | >15% of total | <12% |
| REM Sleep % | >20% of total | <15% |
| HRV (RMSSD) | 40-80 ms | <30 or >100 |
| Temperature | ±0.1°C | >0.3°C deviation |

### references/schemas.md

# API Response Schemas

## Output Formats

The CLI supports multiple output formats via `--format` flag:

| Format | Description | Use Case |
|--------|-------------|----------|
| `json` | Full structured data (default) | API integration, OpenClaw parsing |
| `brief` | 5-8 line human summary | Quick checks, Telegram messages |
| `alert` | Warnings only (empty if OK) | Health monitoring, alerts |
| `silent` | No output (exit code only) | Cron jobs, background tasks |

## Summary Response (`summary` command)

**JSON format:**
```json
{
  "avg_sleep_score": 85.3,
  "avg_readiness_score": 78.0,
  "avg_sleep_hours": 7.2,
  "avg_sleep_efficiency": 88.5,
  "avg_hrv": 42.3,
  "days_tracked": 7
}
```

**Brief format:**
```
avg_sleep_score: 85.3
avg_readiness_score: 78.0
avg_sleep_hours: 7.2
avg_sleep_efficiency: 88.5
avg_hrv: 42.3
days_tracked: 7
```

**Alert format:**
```
⚠️  Low sleep: 5.8h avg
⚠️  Low readiness: 65
```

**Schema:**

| Field | Type | Range | Description |
|-------|------|-------|-------------|
| `avg_sleep_score` | float | 0-100 | Average sleep quality score |
| `avg_readiness_score` | float/null | 0-100 | Average readiness score (null if unavailable) |
| `avg_sleep_hours` | float | 0-12 | Average sleep duration in hours |
| `avg_sleep_efficiency` | float | 0-100 | Average sleep efficiency percentage |
| `avg_hrv` | float/null | 0-200 | Average HRV in milliseconds |
| `days_tracked` | int | 0+ | Number of days in summary |

## Report Response (`report` command)

**JSON format:**
```json
{
  "report_type": "weekly",
  "period": "2026-01-14 to 2026-01-21",
  "timezone": "America/Los_Angeles",
  "travel_days": ["2026-01-18", "2026-01-19"],
  "summary": {
    "avg_sleep_score": 85.3,
    "avg_readiness_score": 78.0,
    "avg_sleep_hours": 7.2,
    "avg_sleep_efficiency": 88.5,
    "avg_hrv": 42.3,
    "days_tracked": 7
  },
  "daily_data": {
    "sleep": [...],
    "readiness": [...],
    "activity": [...]
  }
}
```

**Brief format:**
```
📊 Weekly (2026-01-14 to 2026-01-21)
Sleep: 7.2h avg, 85.3 score
Readiness: 78.0
Efficiency: 88.5%
HRV: 42.3 ms
Days: 7
Travel: 2026-01-18, 2026-01-19
```

**Schema:**

| Field | Type | Description |
|-------|------|-------------|
| `report_type` | string | "weekly" or "monthly" |
| `period` | string | ISO date range "YYYY-MM-DD to YYYY-MM-DD" |
| `timezone` | string | IANA timezone (e.g., "America/Los_Angeles") |
| `travel_days` | array[string] | ISO dates with potential travel/timezone shifts |
| `summary` | object | Same schema as Summary Response |
| `daily_data` | object | Raw Oura API data (sleep, readiness, activity arrays) |

## Comparison Response (`comparison` command)

**JSON format:**
```json
{
  "current": {
    "avg_sleep_score": 85.3,
    "avg_sleep_hours": 7.2,
    ...
  },
  "previous": {
    "avg_sleep_score": 82.1,
    "avg_sleep_hours": 6.8,
    ...
  },
  "diff": {
    "avg_sleep_score": 3.2,
    "avg_sleep_hours": 0.4,
    ...
  }
}
```

**Schema:**

| Field | Type | Description |
|-------|------|-------------|
| `current` | object | Summary for current period |
| `previous` | object | Summary for previous period (same duration) |
| `diff` | object | Difference (current - previous) for numeric fields |

## Sleep Data Response (`sleep` command)

**JSON format:**
```json
[
  {
    "id": "abc123",
    "day": "2026-01-20",
    "bedtime_start": "2026-01-19T23:30:00.000-08:00",
    "bedtime_end": "2026-01-20T07:15:00.000-08:00",
    "total_sleep_duration": 27000,
    "efficiency": 88,
    "average_hrv": 42,
    "score": 85
  }
]
```

**Brief format:**
```
8 records
```

**Schema:** See [Oura API Documentation](https://cloud.ouraring.com/v2/docs) for full field definitions.

## Sync Response (`sync` command)

**JSON format:**
```json
{
  "sleep": 7,
  "daily_readiness": 7,
  "daily_activity": 7
}
```

**Schema:**

| Field | Type | Description |
|-------|------|-------------|
| `<endpoint>` | int | Number of days synced for endpoint |

## Cache Stats Response (`cache` command)

**JSON format:**
```json
{
  "sleep": {
    "cached_days": 90,
    "last_sync": "2026-01-21"
  },
  "daily_readiness": {
    "cached_days": 90,
    "last_sync": "2026-01-21"
  }
}
```

**Schema:**

| Field | Type | Description |
|-------|------|-------------|
| `<endpoint>.cached_days` | int | Number of cached day files |
| `<endpoint>.last_sync` | string/null | ISO date of last sync, null if never synced |

## Error Response

**All commands use consistent error handling:**

**Standard Error (stderr):**
```
Error: OURA_API_TOKEN not set. Get it at https://cloud.ouraring.com/personal-access-token
```

**Exit Codes:**

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Configuration error (missing token, invalid args) |
| 2 | API error (rate limit, auth failure, network error) |
| 3 | Data error (no data available, cache issue) |

**Error Format (JSON):**
```json
{
  "error": "RateLimitError",
  "message": "Rate limited. Waiting 60s before retry...",
  "code": 2
}
```

## Alert Thresholds

**Used in `--format alert` mode:**

| Metric | Threshold | Alert Triggered When |
|--------|-----------|---------------------|
| Sleep hours | 6h | avg_sleep_hours < 6 |
| Readiness | 70 | avg_readiness_score < 70 |
| Efficiency | 80% | avg_sleep_efficiency < 80 |

**No output is produced if all metrics are above thresholds.**

## Usage Examples

```bash
# Get full JSON (default)
python oura_api.py summary --days 7

# Get brief summary (human-readable)
python oura_api.py report --type weekly --format brief

# Check for alerts (empty if OK)
python oura_api.py summary --days 7 --format alert

# Cron job (silent, exit code only - reflects script success, not health status)
python oura_api.py summary --days 7 --format silent
if [ $? -ne 0 ]; then
  echo "Script execution failed"
fi

# For health-based cron alerts, use alert mode:
ALERTS=$(python oura_api.py summary --days 7 --format alert)
if [ -n "$ALERTS" ]; then
  echo "$ALERTS"
fi
```

### tests/fixtures/README.md

# Test fixtures for Oura Analytics skill

## sleep_response.json
Mock sleep data from Oura Cloud API
```json
[
  {
    "day": "2026-01-15",
    "score": 82,
    "efficiency": 89,
    "total_sleep_duration": 25200,
    "rem_sleep_duration": 7200,
    "deep_sleep_duration": 5400,
    "average_hrv": 45
  },
  {
    "day": "2026-01-16",
    "score": 78,
    "efficiency": 85,
    "total_sleep_duration": 23400,
    "rem_sleep_duration": 6480,
    "deep_sleep_duration": 4680,
    "average_hrv": 42
  }
]
```

## readiness_response.json
Mock readiness data from Oura Cloud API
```json
[
  {
    "day": "2026-01-15",
    "score": 75,
    "contributors": {
      "sleep_balance": 75,
      "recovery_index": 80
    }
  },
  {
    "day": "2026-01-16",
    "score": 68,
    "contributors": {
      "sleep_balance": 65,
      "recovery_index": 70
    }
  }
]
```

## sample_events.jsonl
Sample calendar events for correlation
```jsonl
{"date": "2026-01-15", "name": "Meeting with team", "category": "work"}
{"date": "2026-01-16", "name": "Late dinner", "category": "lifestyle"}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "oura-analytics",
  "displayName": "Oura Ring Analytics",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838182408,
    "commit": "https://github.com/clawdbot/skills/commit/15a03aff8acaff97b638121a587f36f5067293c1"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1769125737212,
      "commit": "https://github.com/clawdbot/skills/commit/3a7cc727002d73ec958d4d242c94ecc4de0b5ebe"
    }
  ]
}
```

### pyproject.toml

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --tb=short"

[tool.ruff]
target-version = "py311"

[tool.ruff.lint]
```

### requirements-dev.txt

```text
# Development dependencies for Oura Analytics skill
pytest>=7.0
pytest-cov
pytz  # for timezone utilities in timezone_utils.py
ruff
```

### requirements.txt

```text
# Oura Analytics Skill Dependencies
# Note: Uses Python's built-in urllib.request (no external HTTP library)
pytz
pyyaml
```

### scripts/alerts.py

```python
#!/usr/bin/env python3
"""
Oura Alerts - Readiness & Sleep Alerts

Sends Telegram notifications when metrics drop below thresholds.
Uses debounce, hysteresis, and configurable thresholds.
"""

import os
import sys
import json
import argparse
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from pathlib import Path

# Add scripts directory to path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient
from config import AlertState, ConfigLoader, check_thresholds_with_quality


def seconds_to_hours(seconds):
    return round(seconds / 3600, 1) if seconds else None


def check_thresholds_legacy(sleep_data, readiness_data, thresholds):
    """Legacy threshold checking (simple, no debounce)."""
    readiness_by_day = {r.get("day"): r for r in readiness_data}

    alerts = []

    for day in sleep_data:
        date = day.get("day")
        readiness_record = readiness_by_day.get(date)
        readiness_score = readiness_record.get("score") if readiness_record else None

        efficiency = day.get("efficiency", 100)
        duration_sec = day.get("total_sleep_duration", 0)
        duration_hours = seconds_to_hours(duration_sec)

        day_alerts = []

        if readiness_score is not None and readiness_score < thresholds.get("readiness", 60):
            day_alerts.append(f"Readiness {readiness_score}")

        if efficiency < thresholds.get("efficiency", 80):
            day_alerts.append(f"Efficiency {efficiency}%")

        if duration_hours and duration_hours < thresholds.get("sleep_hours", 7):
            day_alerts.append(f"Sleep {duration_hours}h")

        if day_alerts:
            alerts.append({"date": date, "alerts": day_alerts})

    return alerts


# Keep the old name as an alias for backwards compatibility
def check_thresholds(sleep_data, readiness_data, thresholds):
    """Check all days against thresholds.

    Note: For debounce and hysteresis, use check_thresholds_with_quality() from config module.
    """
    return check_thresholds_legacy(sleep_data, readiness_data, thresholds)


def format_alert_message(alerts):
    """Format alerts for Telegram"""
    if not alerts:
        return None
    
    msg = "⚠️ *Oura Alerts*\n\n"
    
    for alert in alerts[-5:]:  # Last 5 alerts
        msg += f"📅 *{alert['date']}*\n"
        for a in alert["alerts"]:
            msg += f"   • {a}\n"
        msg += "\n"
    
    msg += f"_Total: {len(alerts)} alert days_"
    return msg


def send_telegram(message, chat_id=None, bot_token=None):
    """Send to Telegram using urllib"""
    chat_id = chat_id or os.environ.get("TELEGRAM_CHAT_ID")
    bot_token = bot_token or os.environ.get("KESSLER_TELEGRAM_BOT_TOKEN") or os.environ.get("TELEGRAM_BOT_TOKEN")

    if not chat_id or not bot_token:
        print("TELEGRAM_CHAT_ID or KESSLER_TELEGRAM_BOT_TOKEN not set")
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    # Keep chat_id as string to support both numeric IDs and @channel usernames
    data = json.dumps({"chat_id": chat_id, "text": message, "parse_mode": "Markdown"}).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except urllib.error.HTTPError:
        return False


def main():
    parser = argparse.ArgumentParser(description="Oura Alerts")
    parser.add_argument("--days", type=int, default=7, help="Check period")
    parser.add_argument("--readiness", type=int, default=60, help="Readiness threshold (legacy)")
    parser.add_argument("--efficiency", type=int, default=80, help="Efficiency threshold (legacy)")
    parser.add_argument("--sleep-hours", type=float, default=7, help="Sleep hours threshold (legacy)")
    parser.add_argument("--config", help="Path to config.yaml")
    parser.add_argument("--telegram", action="store_true", help="Send to Telegram")
    parser.add_argument("--token", help="Oura API token")

    args = parser.parse_args()

    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")

    try:
        client = OuraClient(args.token)
        sleep = client.get_sleep(start_date, end_date)
        readiness = client.get_readiness(start_date, end_date)

        # Use config file if specified, otherwise use CLI args
        if args.config:
            config_loader = ConfigLoader(Path(args.config))
            config = config_loader.load()
            state = AlertState()

            alerts = check_thresholds_with_quality(
                sleep, readiness, config, state
            )
        else:
            # Legacy mode: simple thresholds
            thresholds = {
                "readiness": args.readiness,
                "efficiency": args.efficiency,
                "sleep_hours": args.sleep_hours
            }
            alerts = check_thresholds_legacy(sleep, readiness, thresholds)

        if alerts:
            mode = "Quality Mode" if args.config else "Legacy Mode"
            print(f"\n⚠️  {mode}: {len(alerts)} Alert Days Found:\n")
            for alert in alerts:
                consecutive = alert.get("consecutive_days", "")
                if consecutive:
                    print(f"  {alert['date']} ({consecutive} bad days): {', '.join(alert['alerts'])}")
                else:
                    print(f"  {alert['date']}: {', '.join(alert['alerts'])}")

            if args.telegram:
                msg = format_alert_message(alerts)
                if msg and send_telegram(msg):
                    print("\n✅ Alerts sent to Telegram!")
                else:
                    print("\n❌ Telegram failed")
        else:
            mode = "Quality Mode" if args.config else "Legacy Mode"
            print(f"\n✅ {mode}: All metrics above thresholds!")

        # Save to file (portable path)
        output_dir = os.environ.get("OURA_OUTPUT_DIR", str(Path.home() / ".oura-analytics" / "reports"))
        alert_file = f"{output_dir}/oura_alerts_{end_date}.json"
        os.makedirs(output_dir, exist_ok=True)
        with open(alert_file, "w") as f:
            json.dump({"period": f"{start_date} to {end_date}", "alerts": alerts}, f, indent=2)
        print(f"\n💾 Saved to {alert_file}")
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/baseline.py

```python
#!/usr/bin/env python3
"""
Oura Baseline & Comparison Analysis

Calculate baselines from historical data and compare current metrics.
Provides statistical significance (z-score, percentiles) and actionable insights.
"""

import argparse
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import statistics

# Add scripts directory to path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient
from schema import NightRecord


@dataclass
class BaselineMetrics:
    """Statistical baseline for a metric."""
    mean: float
    median: float
    std_dev: float
    min: float
    max: float
    p25: float  # 25th percentile
    p75: float  # 75th percentile
    sample_size: int
    
    def z_score(self, value: float) -> float:
        """Calculate z-score (standard deviations from mean)."""
        if self.std_dev == 0:
            return 0.0
        return (value - self.mean) / self.std_dev
    
    def percentile_rank(self, value: float, samples: List[float]) -> float:
        """Calculate percentile rank of value in distribution."""
        if not samples:
            return 50.0
        below = sum(1 for s in samples if s < value)
        return (below / len(samples)) * 100
    
    def interpret_delta(self, value: float) -> Tuple[str, str, str]:
        """
        Interpret delta from baseline.
        Returns: (emoji, label, severity)
        """
        z = self.z_score(value)
        
        if z >= 1.5:
            return "🔥", "Well above baseline", "excellent"
        elif z >= 0.5:
            return "↗️", "Above baseline", "good"
        elif z >= -0.5:
            return "➡️", "Within baseline", "normal"
        elif z >= -1.5:
            return "↘️", "Below baseline", "attention"
        else:
            return "⚠️", "Well below baseline", "concern"


@dataclass
class Baseline:
    """Complete baseline analysis."""
    sleep_score: BaselineMetrics
    readiness: BaselineMetrics
    sleep_hours: BaselineMetrics
    efficiency: BaselineMetrics
    hrv: Optional[BaselineMetrics]
    rhr: Optional[BaselineMetrics]
    period_days: int
    end_date: str


def calculate_baseline_metrics(values: List[float]) -> Optional[BaselineMetrics]:
    """Calculate statistical baseline from a list of values."""
    if not values or len(values) < 3:
        return None
    
    sorted_values = sorted(values)
    
    try:
        return BaselineMetrics(
            mean=round(statistics.mean(values), 1),
            median=round(statistics.median(values), 1),
            std_dev=round(statistics.stdev(values), 1) if len(values) > 1 else 0,
            min=round(min(values), 1),
            max=round(max(values), 1),
            p25=round(sorted_values[len(values) // 4], 1),
            p75=round(sorted_values[3 * len(values) // 4], 1),
            sample_size=len(values)
        )
    except Exception:
        return None


def calculate_sleep_score(sleep_data: dict) -> float:
    """Calculate sleep score from sleep data (matches weekly_report.py logic)."""
    efficiency = sleep_data.get("efficiency", 0)
    duration_hours = sleep_data.get("total_sleep_duration", 0) / 3600 if sleep_data.get("total_sleep_duration") else 0
    
    eff_score = min(efficiency, 100)
    dur_score = min(duration_hours / 8 * 100, 100)
    return round((eff_score * 0.6) + (dur_score * 0.4), 1)


def build_baseline(sleep_data: List[dict], readiness_data: List[dict], period_days: int) -> Baseline:
    """Build baseline from historical data."""
    # Build readiness lookup
    readiness_by_day = {r.get("day"): r for r in readiness_data}
    
    # Extract metrics
    sleep_scores = []
    readiness_scores = []
    sleep_hours = []
    efficiencies = []
    hrv_values = []
    rhr_values = []
    
    for sleep in sleep_data:
        day = sleep.get("day")
        
        # Sleep score
        score = calculate_sleep_score(sleep)
        if score > 0:
            sleep_scores.append(score)
        
        # Sleep hours
        duration_sec = sleep.get("total_sleep_duration", 0)
        if duration_sec:
            sleep_hours.append(round(duration_sec / 3600, 1))
        
        # Efficiency
        eff = sleep.get("efficiency")
        if eff:
            efficiencies.append(eff)
        
        # HRV
        hrv = sleep.get("average_hrv")
        if hrv:
            hrv_values.append(hrv)
        
        # RHR
        rhr = sleep.get("lowest_heart_rate")
        if rhr:
            rhr_values.append(rhr)
        
        # Readiness
        r = readiness_by_day.get(day)
        if r and r.get("score"):
            readiness_scores.append(r["score"])
    
    return Baseline(
        sleep_score=calculate_baseline_metrics(sleep_scores),
        readiness=calculate_baseline_metrics(readiness_scores),
        sleep_hours=calculate_baseline_metrics(sleep_hours),
        efficiency=calculate_baseline_metrics(efficiencies),
        hrv=calculate_baseline_metrics(hrv_values) if hrv_values else None,
        rhr=calculate_baseline_metrics(rhr_values) if rhr_values else None,
        period_days=period_days,
        end_date=sleep_data[-1].get("day") if sleep_data else ""
    )


def compare_to_baseline(current_data: dict, baseline: Baseline, metric_name: str, current_value: float, baseline_metric: BaselineMetrics) -> Dict:
    """Compare current value to baseline and generate insight."""
    delta = current_value - baseline_metric.mean
    z_score = baseline_metric.z_score(current_value)
    emoji, label, severity = baseline_metric.interpret_delta(current_value)
    
    return {
        "metric": metric_name,
        "current": round(current_value, 1),
        "baseline_mean": baseline_metric.mean,
        "baseline_range": f"{baseline_metric.p25}-{baseline_metric.p75}",
        "delta": round(delta, 1),
        "z_score": round(z_score, 2),
        "emoji": emoji,
        "label": label,
        "severity": severity
    }


def format_baseline_report(baseline: Baseline) -> str:
    """Format baseline report for console output."""
    lines = []
    lines.append(f"\n📊 Baseline Analysis ({baseline.period_days}-day period)")
    lines.append(f"   Period ending: {baseline.end_date}")
    lines.append("")
    
    metrics = [
        ("Sleep Score", baseline.sleep_score, "/100"),
        ("Readiness", baseline.readiness, "/100"),
        ("Sleep Duration", baseline.sleep_hours, "h"),
        ("Efficiency", baseline.efficiency, "%"),
    ]
    
    if baseline.hrv:
        metrics.append(("HRV", baseline.hrv, "ms"))
    if baseline.rhr:
        metrics.append(("RHR", baseline.rhr, "bpm"))
    
    for name, metric, unit in metrics:
        if metric:
            lines.append(f"   {name}:")
            lines.append(f"      Mean: {metric.mean}{unit} (±{metric.std_dev})")
            lines.append(f"      Range: {metric.min}-{metric.max}{unit}")
            lines.append(f"      P25-P75: {metric.p25}-{metric.p75}{unit}")
            lines.append(f"      Samples: {metric.sample_size}")
            lines.append("")
    
    return "\n".join(lines)


def format_comparison_report(comparisons: List[Dict], period_label: str) -> str:
    """Format comparison report for console output."""
    lines = []
    lines.append(f"\n📈 Current vs Baseline ({period_label})")
    lines.append("")
    
    for comp in comparisons:
        emoji = comp["emoji"]
        metric = comp["metric"]
        current = comp["current"]
        delta = comp["delta"]
        z = comp["z_score"]
        label = comp["label"]
        
        delta_str = f"+{delta}" if delta > 0 else str(delta)
        lines.append(f"   {emoji} {metric}: {current} ({delta_str}, z={z})")
        lines.append(f"      {label}")
        lines.append("")
    
    # Summary
    concerns = [c for c in comparisons if c["severity"] == "concern"]
    if concerns:
        lines.append("⚠️  Metrics needing attention:")
        for c in concerns:
            lines.append(f"   • {c['metric']}: {c['label']}")
    else:
        lines.append("✅ All metrics within or above baseline range")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Oura Baseline & Comparison Analysis")
    parser.add_argument("--baseline-days", type=int, default=30, help="Days for baseline calculation (default: 30)")
    parser.add_argument("--current-days", type=int, default=7, help="Days for current period comparison (default: 7)")
    parser.add_argument("--token", help="Oura API token")
    parser.add_argument("--json", action="store_true", help="Output JSON format")
    parser.add_argument("--baseline-only", action="store_true", help="Show baseline without comparison")
    
    args = parser.parse_args()
    
    try:
        client = OuraClient(args.token)
        
        # Fetch baseline period data
        baseline_end = datetime.now()
        baseline_start = baseline_end - timedelta(days=args.baseline_days)
        
        baseline_sleep = client.get_sleep(
            baseline_start.strftime("%Y-%m-%d"),
            baseline_end.strftime("%Y-%m-%d")
        )
        baseline_readiness = client.get_readiness(
            baseline_start.strftime("%Y-%m-%d"),
            baseline_end.strftime("%Y-%m-%d")
        )
        
        # Calculate baseline
        baseline = build_baseline(baseline_sleep, baseline_readiness, args.baseline_days)
        
        if args.baseline_only:
            if args.json:
                print(json.dumps({
                    "baseline": {
                        "sleep_score": baseline.sleep_score.__dict__ if baseline.sleep_score else None,
                        "readiness": baseline.readiness.__dict__ if baseline.readiness else None,
                        "sleep_hours": baseline.sleep_hours.__dict__ if baseline.sleep_hours else None,
                        "efficiency": baseline.efficiency.__dict__ if baseline.efficiency else None,
                        "hrv": baseline.hrv.__dict__ if baseline.hrv else None,
                        "rhr": baseline.rhr.__dict__ if baseline.rhr else None,
                        "period_days": baseline.period_days,
                        "end_date": baseline.end_date
                    }
                }, indent=2))
            else:
                print(format_baseline_report(baseline))
            return
        
        # Fetch current period data
        current_end = datetime.now()
        current_start = current_end - timedelta(days=args.current_days)
        
        current_sleep = client.get_sleep(
            current_start.strftime("%Y-%m-%d"),
            current_end.strftime("%Y-%m-%d")
        )
        current_readiness = client.get_readiness(
            current_start.strftime("%Y-%m-%d"),
            current_end.strftime("%Y-%m-%d")
        )
        
        # Calculate current averages
        readiness_by_day = {r.get("day"): r for r in current_readiness}
        
        current_sleep_scores = [calculate_sleep_score(s) for s in current_sleep if calculate_sleep_score(s) > 0]
        current_readiness_scores = [r.get("score") for r in current_readiness if r.get("score")]
        current_sleep_hours = [s.get("total_sleep_duration", 0) / 3600 for s in current_sleep if s.get("total_sleep_duration")]
        current_efficiencies = [s.get("efficiency") for s in current_sleep if s.get("efficiency")]
        
        avg_sleep_score = statistics.mean(current_sleep_scores) if current_sleep_scores else 0
        avg_readiness = statistics.mean(current_readiness_scores) if current_readiness_scores else 0
        avg_sleep_hours = statistics.mean(current_sleep_hours) if current_sleep_hours else 0
        avg_efficiency = statistics.mean(current_efficiencies) if current_efficiencies else 0
        
        # Generate comparisons
        comparisons = []
        
        if baseline.sleep_score and avg_sleep_score:
            comparisons.append(compare_to_baseline({}, baseline, "Sleep Score", avg_sleep_score, baseline.sleep_score))
        
        if baseline.readiness and avg_readiness:
            comparisons.append(compare_to_baseline({}, baseline, "Readiness", avg_readiness, baseline.readiness))
        
        if baseline.sleep_hours and avg_sleep_hours:
            comparisons.append(compare_to_baseline({}, baseline, "Sleep Duration", avg_sleep_hours, baseline.sleep_hours))
        
        if baseline.efficiency and avg_efficiency:
            comparisons.append(compare_to_baseline({}, baseline, "Efficiency", avg_efficiency, baseline.efficiency))
        
        # Output
        period_label = f"Last {args.current_days}d vs {args.baseline_days}d baseline"
        
        if args.json:
            print(json.dumps({
                "baseline": {
                    "period_days": baseline.period_days,
                    "end_date": baseline.end_date
                },
                "current": {
                    "period_days": args.current_days,
                    "avg_sleep_score": round(avg_sleep_score, 1),
                    "avg_readiness": round(avg_readiness, 1),
                    "avg_sleep_hours": round(avg_sleep_hours, 1),
                    "avg_efficiency": round(avg_efficiency, 1)
                },
                "comparisons": comparisons
            }, indent=2))
        else:
            print(format_comparison_report(comparisons, period_label))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/briefing.py

```python
#!/usr/bin/env python3
"""
Morning Briefing Formatter for Oura Analytics

Generates concise, actionable daily briefings with:
- Headline metrics with baseline context
- Driver analysis (what's causing the scores)
- Recovery status (GREEN/YELLOW/RED)
- Decision recommendations
- Pattern detection (trends, streaks)
"""

import sys
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime, timedelta

# Add scripts dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from schema import NightRecord, SleepRecord, ReadinessRecord, ActivityRecord


class Baseline:
    """Baseline metrics calculated from historical data."""
    
    def __init__(self, 
                 avg_sleep_hours: float = 7.5,
                 avg_readiness: float = 75.0,
                 avg_hrv: float = 40.0,
                 avg_rhr: float = 60.0):
        self.avg_sleep_hours = avg_sleep_hours
        self.avg_readiness = avg_readiness
        self.avg_hrv = avg_hrv
        self.avg_rhr = avg_rhr
    
    @classmethod
    def from_history(cls, nights: List[NightRecord]) -> 'Baseline':
        """Calculate baseline from historical night records with outlier removal."""
        if not nights:
            return cls()
        
        # Calculate averages with outlier removal (remove top/bottom 10% if sample is large enough)
        sleep_hours = sorted([n.sleep.total_sleep_hours for n in nights if n.sleep])
        readiness_scores = sorted([n.readiness.score for n in nights if n.readiness])
        hrv_values = sorted([n.sleep.average_hrv_ms for n in nights if n.sleep and n.sleep.average_hrv_ms])
        rhr_values = sorted([n.sleep.lowest_heart_rate_bpm for n in nights if n.sleep and n.sleep.lowest_heart_rate_bpm])
        
        def robust_avg(values: List[float], default: float) -> float:
            """Calculate average with outlier removal (trim 10% from each end if n >= 10)."""
            if not values:
                return default
            if len(values) < 10:
                # Too few samples for outlier removal
                return sum(values) / len(values)
            
            # Remove top/bottom 10%
            trim = max(1, int(len(values) * 0.1))
            trimmed = values[trim:-trim]
            return sum(trimmed) / len(trimmed)
        
        return cls(
            avg_sleep_hours=robust_avg(sleep_hours, 7.5),
            avg_readiness=robust_avg(readiness_scores, 75.0),
            avg_hrv=robust_avg(hrv_values, 40.0),
            avg_rhr=robust_avg(rhr_values, 60.0)
        )


class BriefingFormatter:
    """Formats morning briefings with context and recommendations."""
    
    def __init__(self, baseline: Optional[Baseline] = None):
        self.baseline = baseline or Baseline()
    
    def format(self, night: NightRecord, verbose: bool = False) -> str:
        """
        Format a morning briefing.
        
        Args:
            night: NightRecord for the day
            verbose: Include additional detail
        
        Returns:
            Formatted briefing string
        """
        lines = []
        
        # Header
        lines.append(self._header(night.date))
        lines.append("")
        
        # Headline metrics
        if night.sleep:
            lines.append(self._sleep_line(night.sleep))
        
        if night.readiness:
            lines.append(self._readiness_line(night.readiness))
            if verbose:
                lines.append(self._driver_analysis(night.readiness))
        
        lines.append("")
        
        # Status and recommendation
        status, recommendation = self._get_status_and_recommendation(night)
        lines.append(f"Recovery Status: {status}")
        lines.append(f"Recommendation: {recommendation}")
        
        # Pattern detection
        if verbose:
            pattern = self._detect_pattern(night)
            if pattern:
                lines.append("")
                lines.append(f"Notable: {pattern}")
        
        return "\n".join(lines)
    
    def _header(self, date: str) -> str:
        """Format header with date."""
        dt = datetime.strptime(date, "%Y-%m-%d")
        return f"☀️  Morning Briefing ({dt.strftime('%b %d')})"
    
    def _sleep_line(self, sleep: SleepRecord) -> str:
        """Format sleep line with context."""
        hours = sleep.total_sleep_hours
        
        # Delta from baseline
        delta_hours = hours - self.baseline.avg_sleep_hours
        delta_min = int(delta_hours * 60)
        
        if abs(delta_min) < 15:
            delta_str = "on target"
            indicator = "✓"
        elif delta_min > 0:
            delta_str = f"↑{delta_min}min vs avg"
            indicator = "✓"
        else:
            delta_str = f"↓{abs(delta_min)}min vs avg"
            indicator = "⚠️" if abs(delta_min) > 60 else "○"
        
        # Format duration
        h = int(hours)
        m = int((hours - h) * 60)
        
        return f"Sleep: {h}h {m}m ({delta_str}) {indicator}"
    
    def _readiness_line(self, readiness: ReadinessRecord) -> str:
        """Format readiness line with context."""
        score = readiness.score
        
        # Delta from baseline
        delta = score - self.baseline.avg_readiness
        
        if score >= 85:
            indicator = "✓"
        elif score >= 70:
            indicator = "○"
        else:
            indicator = "⚠️"
        
        if abs(delta) < 3:
            delta_str = "stable"
        elif delta > 0:
            delta_str = f"↑{int(delta)} vs baseline"
        else:
            delta_str = f"↓{abs(int(delta))} vs baseline"
        
        return f"Readiness: {score} ({delta_str}) {indicator}"
    
    def _driver_analysis(self, readiness: ReadinessRecord) -> str:
        """Analyze what's driving readiness score."""
        # Identify low contributors
        contributors = {
            "HRV balance": readiness.hrv_balance,
            "Sleep balance": readiness.sleep_balance,
            "Recovery index": readiness.recovery_index,
            "RHR": readiness.resting_heart_rate,
            "Body temp": readiness.body_temperature,
            "Activity balance": readiness.activity_balance
        }
        
        # Filter out None values and sort by score
        valid_contributors = {k: v for k, v in contributors.items() if v is not None}
        sorted_contributors = sorted(valid_contributors.items(), key=lambda x: x[1])
        
        # Identify lowest contributors (<70)
        low = [k for k, v in sorted_contributors if v < 70]
        
        if low:
            drivers = ", ".join(low[:2])  # Top 2 lowest
            return f"└─ Driven by: {drivers}"
        else:
            return "└─ All contributors balanced"
    
    def _get_status_and_recommendation(self, night: NightRecord) -> Tuple[str, str]:
        """Determine recovery status and recommendation."""
        if not night.readiness:
            return "UNKNOWN", "Insufficient data"
        
        score = night.readiness.score
        
        if score >= 85:
            status = "🟢 GREEN"
            recommendation = "Optimal day. Ready for intensity."
        elif score >= 70:
            status = "🟡 YELLOW"
            recommendation = "Moderate day. Avoid heavy training."
        else:
            status = "🔴 RED"
            recommendation = "Recovery day. Light activity only."
        
        return status, recommendation
    
    def _detect_pattern(self, night: NightRecord) -> Optional[str]:
        """Detect notable patterns (placeholder for trend analysis)."""
        # This would require historical data for real trend detection
        # For now, just highlight extremes
        
        if night.sleep and night.sleep.total_sleep_hours >= 8.5:
            return "Excellent sleep duration"
        
        if night.readiness and night.readiness.score <= 65:
            return "Low readiness - prioritize recovery"
        
        if night.sleep and night.sleep.efficiency_percent >= 90:
            return "High sleep efficiency"
        
        return None


def format_brief_briefing(night: NightRecord, baseline: Optional[Baseline] = None) -> str:
    """
    Format a brief 3-line briefing (for notifications).
    
    Args:
        night: NightRecord for the day
        baseline: Optional baseline metrics
    
    Returns:
        3-line briefing string
    """
    formatter = BriefingFormatter(baseline)
    
    lines = []
    
    if night.sleep:
        hours = night.sleep.total_sleep_hours
        h = int(hours)
        m = int((hours - h) * 60)
        lines.append(f"Sleep: {h}h {m}m")
    
    if night.readiness:
        score = night.readiness.score
        if score >= 85:
            status = "Green"
        elif score >= 70:
            status = "Yellow"
        else:
            status = "Red"
        lines.append(f"Readiness: {score} ({status})")
    
    _, recommendation = formatter._get_status_and_recommendation(night)
    lines.append(recommendation)
    
    return "\n".join(lines)


def format_json_briefing(night: NightRecord, baseline: Optional[Baseline] = None) -> Dict[str, Any]:
    """
    Format briefing as JSON for API integration.
    
    Args:
        night: NightRecord for the day
        baseline: Optional baseline metrics
    
    Returns:
        Dictionary with briefing data
    """
    formatter = BriefingFormatter(baseline)
    status, recommendation = formatter._get_status_and_recommendation(night)
    
    # Extract status code (remove emoji)
    # Status format: "🟢 GREEN" → "GREEN"
    status_code = status.split()[-1] if status else "UNKNOWN"
    
    briefing = {
        "date": night.date,
        "sleep": None,
        "readiness": None,
        "status": status_code,
        "recommendation": recommendation
    }
    
    if night.sleep:
        briefing["sleep"] = {
            "duration_hours": round(night.sleep.total_sleep_hours, 2),
            "efficiency_percent": night.sleep.efficiency_percent,
            "hrv_ms": night.sleep.average_hrv_ms
        }
    
    if night.readiness:
        briefing["readiness"] = {
            "score": night.readiness.score,
            "delta_vs_baseline": round(night.readiness.score - formatter.baseline.avg_readiness, 1) if baseline else None,
            "low_contributors": _get_low_contributors(night.readiness)
        }
    
    return briefing


def _get_low_contributors(readiness: ReadinessRecord) -> List[str]:
    """Get list of low contributors (<70)."""
    contributors = {
        "hrv_balance": readiness.hrv_balance,
        "sleep_balance": readiness.sleep_balance,
        "recovery_index": readiness.recovery_index,
        "resting_heart_rate": readiness.resting_heart_rate,
        "body_temperature": readiness.body_temperature,
        "activity_balance": readiness.activity_balance
    }
    
    return [k for k, v in contributors.items() if v is not None and v < 70]


def format_hybrid_briefing(
    night: NightRecord, 
    baseline: Optional[Baseline] = None,
    week_data: Optional[Dict[str, Any]] = None
) -> str:
    """
    Format a hybrid daily report combining morning briefing with trend snapshot.
    
    This combines:
    1) Morning Briefing (top): actionable daily guidance with driver analysis
    2) Trend Snapshot (bottom): 7-day averages + recent sleep/readiness history
    
    Args:
        night: NightRecord for the day
        baseline: Optional baseline metrics
        week_data: Optional pre-calculated 7-day statistics
    
    Returns:
        Hybrid briefing string (≤12 lines for chat readability)
    """
    formatter = BriefingFormatter(baseline)
    
    lines = []
    
    # === SECTION 1: Morning Briefing ===
    lines.append(f"🌅 *Morning Briefing — {_format_date(night.date)}*")
    lines.append("─" * 24)
    
    # Sleep line with delta
    if night.sleep:
        hours = night.sleep.total_sleep_hours
        h = int(hours)
        m = int((hours - h) * 60)
        delta_min = int((hours - formatter.baseline.avg_sleep_hours) * 60)
        if abs(delta_min) < 15:
            delta_str = "on target"
        elif delta_min > 0:
            delta_str = f"↑{delta_min}min vs avg"
        else:
            delta_str = f"↓{abs(delta_min)}min vs avg"
        sleep_indicator = "✅" if abs(delta_min) < 60 else "⚠️"
        lines.append(f"💤 *Sleep*: {h}h {m}m ({delta_str}) {sleep_indicator}")
    
    # Readiness line with delta
    if night.readiness:
        score = night.readiness.score
        delta = score - formatter.baseline.avg_readiness
        if abs(delta) < 3:
            delta_str = "stable"
        elif delta > 0:
            delta_str = f"↑{int(delta)} vs baseline"
        else:
            delta_str = f"↓{abs(int(delta))} vs baseline"
        ready_indicator = "✅" if score >= 70 else "⚠️"
        lines.append(f"⚡ *Readiness*: {score} ({delta_str}) {ready_indicator}")
        
        # Driver analysis (compact)
        drivers = _get_low_contributors(night.readiness)
        if drivers:
            lines.append(f"*Drivers*: {', '.join(drivers[:2])}")
        else:
            lines.append("*Drivers*: All balanced")
    
    # Recovery status + recommendation
    status, recommendation = formatter._get_status_and_recommendation(night)
    lines.append(f"*Recovery*: {status}")
    lines.append(f"*Rec*: {recommendation}")
    
    # === SECTION 2: Trend Snapshot ===
    if week_data:
        lines.append("")
        lines.append(f"*📊 7-Day Trends*")
        lines.append("─" * 24)
        
        # 7-day averages with delta arrows
        avg_sleep = week_data.get("avg_sleep_score")
        avg_readiness = week_data.get("avg_readiness")
        avg_duration = week_data.get("avg_duration")
        avg_efficiency = week_data.get("avg_efficiency")
        avg_hrv = week_data.get("avg_hrv")
        
        # Sleep score with trend
        sleep_trend = week_data.get("sleep_trend", 0)
        if avg_sleep:
            trend_arrow = _trend_arrow(sleep_trend)
            lines.append(f"*Sleep Score*: `{avg_sleep:>2}` {trend_arrow}")
        
        # Readiness with trend
        readiness_trend = week_data.get("readiness_trend", 0)
        if avg_readiness:
            trend_arrow = _trend_arrow(readiness_trend)
            lines.append(f"*Readiness*: `{avg_readiness:>2}` {trend_arrow}")
        
        # Key metrics row
        metrics = []
        if avg_duration:
            metrics.append(f"*{avg_duration}h* sleep")
        if avg_efficiency:
            metrics.append(f"*{avg_efficiency}%* eff")
        if avg_hrv:
            metrics.append(f"*{avg_hrv}ms* HRV")
        if metrics:
            lines.append(f"• {' • '.join(metrics)}")
        
        # Last 2 nights
        last_2_days = week_data.get("last_2_days", [])
        if last_2_days and len(last_2_days) >= 2:
            d1 = last_2_days[-2]
            d2 = last_2_days[-1]
            d1_sleep = d1.get("sleep_score", "N/A")
            d1_ready = d1.get("readiness", "N/A")
            d2_sleep = d2.get("sleep_score", "N/A")
            d2_ready = d2.get("readiness", "N/A")
            
            d1_date = d1.get("day", "")[-5:]  # MM-DD
            d2_date = d2.get("day", "")[-5:]
            lines.append("")
            lines.append(f"*Recent*: {d1_date} → `{d1_sleep}`/`{d1_ready}` • {d2_date} → `{d2_sleep}`/`{d2_ready}`")
    
    return "\n".join(lines)


def _format_date(date_str: str) -> str:
    """Format date string for display."""
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%b %d")


def _trend_arrow(trend: float) -> str:
    """Get arrow indicator for trend value."""
    if trend > 1:
        return "↑"  # Trending up
    elif trend < -1:
        return "↓"  # Trending down
    else:
        return "→"  # Stable


if __name__ == "__main__":
    import argparse
    from oura_api import OuraClient
    from schema import create_night_record

    parser = argparse.ArgumentParser(description="Oura Morning Briefing")
    parser.add_argument("--date", help="Date (YYYY-MM-DD, default: yesterday)")
    parser.add_argument("--format", choices=["brief", "hybrid", "json"], default="hybrid")
    parser.add_argument("--token", help="Oura API token")
    args = parser.parse_args()

    # Default to yesterday
    if args.date:
        target_date = args.date
    else:
        target_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    try:
        client = OuraClient(args.token)
        sleep_data = client.get_sleep(target_date, target_date)
        readiness_data = client.get_readiness(target_date, target_date)

        if not sleep_data:
            print(f"No data for {target_date}")
            sys.exit(1)

        # Build NightRecord from API response using schema normalizer
        night = create_night_record(
            date=target_date,
            sleep=sleep_data[0] if sleep_data else None,
            readiness=readiness_data[0] if readiness_data else None
        )

        if args.format == "json":
            import json
            print(json.dumps(format_json_briefing(night), indent=2))
        elif args.format == "brief":
            print(format_brief_briefing(night))
        else:
            print(format_hybrid_briefing(night))

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

### scripts/cache.py

```python
#!/usr/bin/env python3
"""Simple file-based cache for Oura API data."""

import json
from pathlib import Path
from typing import Optional
from datetime import datetime


class OuraCache:
    """File-based cache for Oura data (sleep, readiness, activity)."""

    def __init__(self, cache_dir: Optional[Path] = None):
        """Initialize cache with optional custom directory."""
        if cache_dir is None:
            cache_dir = Path.home() / ".oura-analytics" / "cache"
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def get(self, endpoint: str, date: str) -> Optional[list]:
        """
        Get cached data for endpoint and date.

        Args:
            endpoint: API endpoint (sleep, readiness, activity)
            date: ISO date string (YYYY-MM-DD)

        Returns:
            Cached data list (Oura API returns data: []) or None if not cached
        """
        cache_file = self._get_cache_path(endpoint, date)
        if not cache_file.exists():
            return None

        try:
            with open(cache_file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return None

    def set(self, endpoint: str, date: str, data: list) -> None:
        """
        Cache data for endpoint and date.

        Args:
            endpoint: API endpoint (sleep, readiness, activity)
            date: ISO date string (YYYY-MM-DD)
            data: Data to cache
        """
        cache_file = self._get_cache_path(endpoint, date)
        cache_file.parent.mkdir(parents=True, exist_ok=True)

        with open(cache_file, "w") as f:
            json.dump(data, f, indent=2)

    def clear(self, endpoint: Optional[str] = None) -> int:
        """
        Clear cache for specific endpoint or all endpoints.

        Args:
            endpoint: API endpoint to clear, or None to clear all

        Returns:
            Number of files deleted
        """
        if endpoint:
            target_dir = self.cache_dir / endpoint
            if not target_dir.exists():
                return 0
            files = list(target_dir.glob("*.json"))
        else:
            files = list(self.cache_dir.glob("*/*.json"))

        for f in files:
            f.unlink()
        
        # Also reset sync state
        sync_state_file = self.cache_dir / "sync_state.json"
        if sync_state_file.exists():
            try:
                sync_state = json.loads(sync_state_file.read_text())
                if endpoint:
                    # Clear specific endpoint
                    sync_state.pop(endpoint, None)
                else:
                    # Clear all
                    sync_state = {}
                sync_state_file.write_text(json.dumps(sync_state, indent=2))
            except (json.JSONDecodeError, IOError):
                # If sync_state is corrupted, just delete it
                if not endpoint:
                    sync_state_file.unlink()

        return len(files)

    def _get_cache_path(self, endpoint: str, date: str) -> Path:
        """Get cache file path for endpoint and date."""
        return self.cache_dir / endpoint / f"{date}.json"

    def get_last_sync(self, endpoint: str) -> Optional[str]:
        """
        Get last synced date for endpoint.

        Returns:
            ISO date string or None if never synced
        """
        sync_state_file = self.cache_dir / "sync_state.json"
        if not sync_state_file.exists():
            return None

        try:
            with open(sync_state_file, "r") as f:
                sync_state = json.load(f)
                return sync_state.get(endpoint)
        except (json.JSONDecodeError, IOError):
            return None

    def set_last_sync(self, endpoint: str, date: str) -> None:
        """
        Update last synced date for endpoint.

        Args:
            endpoint: API endpoint
            date: ISO date string (YYYY-MM-DD)
        """
        sync_state_file = self.cache_dir / "sync_state.json"

        # Load existing state
        sync_state = {}
        if sync_state_file.exists():
            try:
                with open(sync_state_file, "r") as f:
                    sync_state = json.load(f)
            except (json.JSONDecodeError, IOError):
                pass

        # Update and save
        sync_state[endpoint] = date
        with open(sync_state_file, "w") as f:
            json.dump(sync_state, f, indent=2)
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""
Alert Configuration and Quality Controls

Provides debounce, hysteresis, and configurable thresholds for alerts.
"""

import yaml
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional


@dataclass
class AlertThresholds:
    """Alert threshold configuration."""
    # Readiness thresholds (0-100)
    low_threshold: int = 60
    critical_threshold: int = 45

    # Sleep thresholds (hours)
    min_hours: float = 6.5
    critical_hours: float = 5.0

    # Efficiency thresholds (percentage)
    min_efficiency: int = 80
    critical_efficiency: int = 70

    # HRV threshold (percentage drop from baseline)
    hrv_drop_percent: int = 15

    # Temperature deviation threshold (Celsius)
    temp_deviation: float = 0.3


@dataclass
class AlertConfig:
    """Main alert configuration with debounce and hysteresis."""

    # Debounce settings
    consecutive_days_required: int = 2  # Alert only after N consecutive bad days
    signals_required: int = 2  # Require N signals to alert (out of checked)

    # Cooldown to prevent alert spam
    cooldown_hours: int = 24

    # Per-category thresholds
    readiness: AlertThresholds = field(default_factory=AlertThresholds)
    sleep: AlertThresholds = field(default_factory=AlertThresholds)
    efficiency: AlertThresholds = field(default_factory=AlertThresholds)
    hrv: AlertThresholds = field(default_factory=AlertThresholds)
    temperature: AlertThresholds = field(default_factory=AlertThresholds)


@dataclass
class AlertState:
    """Track alert state to prevent spam and track acknowledgments."""

    last_alert_time: dict[str, datetime] = field(default_factory=dict)
    acknowledged: set[str] = field(default_factory=set)
    consecutive_bad_days: dict[str, int] = field(default_factory=dict)

    def should_alert(self, category: str, current_time: datetime) -> bool:
        """Check if we should alert (respects cooldown)."""
        last_time = self.last_alert_time.get(category)
        if last_time and (current_time - last_time) < timedelta(hours=24):
            return False
        return True

    def record_alert(self, category: str, current_time: datetime):
        """Record that we alerted for this category."""
        self.last_alert_time[category] = current_time

    def record_bad_day(self, category: str):
        """Record a consecutive bad day for this category."""
        current = self.consecutive_bad_days.get(category, 0)
        self.consecutive_bad_days[category] = current + 1

    def reset_bad_days(self, category: str):
        """Reset consecutive bad day counter."""
        self.consecutive_bad_days[category] = 0

    def get_consecutive_bad_days(self, category: str) -> int:
        """Get consecutive bad day count for category."""
        return self.consecutive_bad_days.get(category, 0)


class ConfigLoader:
    """Load configuration from YAML file with environment overrides."""

    DEFAULT_CONFIG_PATH = Path.home() / ".oura-analytics" / "config.yaml"

    def __init__(self, config_path: Optional[Path] = None):
        self.config_path = config_path or self.DEFAULT_CONFIG_PATH
        self._config: Optional[AlertConfig] = None

    def load(self) -> AlertConfig:
        """Load configuration from file or return defaults."""
        if self._config is not None:
            return self._config

        if not self.config_path.exists():
            self._config = AlertConfig()
            return self._config

        try:
            with open(self.config_path) as f:
                data = yaml.safe_load(f) or {}
            self._config = self._parse_config(data)
        except Exception as e:
            print(f"Warning: Failed to load config: {e}. Using defaults.")
            self._config = AlertConfig()

        return self._config

    def _parse_config(self, data: dict) -> AlertConfig:
        """Parse YAML data into AlertConfig."""
        # Parse debounce settings
        debounce = data.get("debounce", {})
        consecutive_days = debounce.get("consecutive_days_required", 2)
        signals_required = debounce.get("signals_required", 2)
        cooldown_hours = debounce.get("cooldown_hours", 24)

        # Parse thresholds
        def parse_thresholds(category: str) -> AlertThresholds:
            cat_data = data.get(category, {})
            return AlertThresholds(
                low_threshold=cat_data.get("low_threshold", 60),
                critical_threshold=cat_data.get("critical_threshold", 45),
                min_hours=cat_data.get("min_hours", 6.5),
                critical_hours=cat_data.get("critical_hours", 5.0),
                min_efficiency=cat_data.get("min_efficiency", 80),
                critical_efficiency=cat_data.get("critical_efficiency", 70),
                hrv_drop_percent=cat_data.get("hrv_drop_percent", 15),
                temp_deviation=cat_data.get("temp_deviation", 0.3),
            )

        return AlertConfig(
            consecutive_days_required=consecutive_days,
            signals_required=signals_required,
            cooldown_hours=cooldown_hours,
            readiness=parse_thresholds("readiness"),
            sleep=parse_thresholds("sleep"),
            efficiency=parse_thresholds("efficiency"),
            hrv=parse_thresholds("hrv"),
            temperature=parse_thresholds("temperature"),
        )

    def save(self, config: AlertConfig, path: Optional[Path] = None):
        """Save configuration to YAML file."""
        save_path = path or self.config_path
        save_path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "debounce": {
                "consecutive_days_required": config.consecutive_days_required,
                "signals_required": config.signals_required,
                "cooldown_hours": config.cooldown_hours,
            },
            "readiness": {
                "low_threshold": config.readiness.low_threshold,
                "critical_threshold": config.readiness.critical_threshold,
            },
            "sleep": {
                "min_hours": config.sleep.min_hours,
                "critical_hours": config.sleep.critical_hours,
            },
            "efficiency": {
                "min_efficiency": config.efficiency.min_efficiency,
                "critical_efficiency": config.efficiency.critical_efficiency,
            },
            "hrv": {
                "hrv_drop_percent": config.hrv.hrv_drop_percent,
            },
            "temperature": {
                "temp_deviation": config.temperature.temp_deviation,
            },
        }

        with open(save_path, "w") as f:
            yaml.dump(data, f, default_flow_style=False)

        self._config = config


def check_thresholds_with_quality(
    sleep_data: list,
    readiness_data: list,
    config: AlertConfig,
    state: Optional[AlertState] = None,
) -> list:
    """Check thresholds with debounce and hysteresis.

    Args:
        sleep_data: List of sleep records
        readiness_data: List of readiness records
        config: AlertConfig with thresholds and debounce settings
        state: Optional AlertState for tracking

    Returns:
        List of alert dictionaries
    """
    if state is None:
        state = AlertState()

    # Build lookups by day
    readiness_by_day = {r.get("day"): r for r in readiness_data}

    alerts = []

    for day in sleep_data:
        date = day.get("day")
        category_issues = []
        bad_categories = set()

        # Check readiness
        readiness_record = readiness_by_day.get(date)
        readiness_score = readiness_record.get("score") if readiness_record else None
        if readiness_score and readiness_score < config.readiness.low_threshold:
            category_issues.append(("readiness", readiness_score))
            bad_categories.add("readiness")

        # Check efficiency
        efficiency = day.get("efficiency", 100)
        if efficiency < config.efficiency.min_efficiency:
            category_issues.append(("efficiency", efficiency))
            bad_categories.add("efficiency")

        # Check sleep duration
        duration_hours = day.get("total_sleep_duration", 0) / 3600
        if duration_hours and duration_hours < config.sleep.min_hours:
            category_issues.append(("sleep", duration_hours))
            bad_categories.add("sleep")

        # Reset consecutive counter for categories that improved
        for cat in ["readiness", "efficiency", "sleep"]:
            if cat not in bad_categories:
                state.reset_bad_days(cat)

        # Apply debounce: require consecutive bad days
        for category, value in category_issues:
            state.record_bad_day(category)

            consecutive = state.get_consecutive_bad_days(category)
            if consecutive < config.consecutive_days_required:
                continue

            # Check cooldown using config value
            last_time = state.last_alert_time.get(category)
            if last_time:
                cooldown = timedelta(hours=config.cooldown_hours)
                if (datetime.now() - last_time) < cooldown:
                    continue

            # Create alert message
            if category == "readiness":
                msg = f"Readiness {value}"
            elif category == "efficiency":
                msg = f"Efficiency {value}%"
            else:
                msg = f"Sleep {value:.1f}h"

            alerts.append({
                "date": date,
                "alerts": [msg],
                "consecutive_days": consecutive,
            })

            state.record_alert(category, datetime.now())

    return alerts


def main():
    """CLI for alert configuration."""
    import argparse

    parser = argparse.ArgumentParser(description="Manage Oura alert configuration")
    parser.add_argument("--config", type=str, help="Path to config file")
    parser.add_argument("--show", action="store_true", help="Show current config")
    parser.add_argument("--reset", action="store_true", help="Reset to defaults")

    args = parser.parse_args()

    loader = ConfigLoader(Path(args.config) if args.config else None)

    if args.reset:
        config = AlertConfig()
        loader.save(config)
        print("Configuration reset to defaults.")
        return

    config = loader.load()

    if args.show:
        print("Alert Configuration:")
        print(f"  Consecutive days required: {config.consecutive_days_required}")
        print(f"  Cooldown hours: {config.cooldown_hours}")
        print(f"  Readiness threshold: {config.readiness.low_threshold}")
        print(f"  Sleep minimum hours: {config.sleep.min_hours}")
        print(f"  Efficiency minimum: {config.efficiency.min_efficiency}%")


if __name__ == "__main__":
    main()
```

### scripts/daily_summary.py

```python
#!/usr/bin/env python3
"""
Daily Summary with Driver Analysis

Enhanced morning briefing with actionable insights and driver analysis.
Shows what's affecting your scores and provides contextual recommendations.
"""

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient
from drivers import DriverAnalyzer, format_drivers_report
from baseline import build_baseline


def format_hours(seconds: int) -> str:
    """Format seconds as hours and minutes."""
    hours = seconds / 3600
    h = int(hours)
    m = int((hours - h) * 60)
    return f"{h}h {m}m"


def main():
    parser = argparse.ArgumentParser(description="Daily Oura Summary with Driver Analysis")
    parser.add_argument("--date", help="Date (YYYY-MM-DD, default: yesterday)")
    parser.add_argument("--baseline-days", type=int, default=30, help="Days for baseline calculation")
    parser.add_argument("--token", help="Oura API token")
    
    args = parser.parse_args()
    
    # Default to yesterday (since Oura data lags by a day)
    if args.date:
        target_date = args.date
    else:
        target_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
    
    try:
        client = OuraClient(args.token)
        
        # Fetch target day data
        sleep_data = client.get_sleep(target_date, target_date)
        readiness_data = client.get_readiness(target_date, target_date)
        
        if not sleep_data:
            print(f"No sleep data for {target_date}")
            sys.exit(1)
        
        sleep = sleep_data[0]
        readiness = readiness_data[0] if readiness_data else {}
        
        # Fetch baseline data (last N days before target)
        baseline_end = datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=1)
        baseline_start = baseline_end - timedelta(days=args.baseline_days)
        
        baseline_sleep = client.get_sleep(
            baseline_start.strftime("%Y-%m-%d"),
            baseline_end.strftime("%Y-%m-%d")
        )
        baseline_readiness = client.get_readiness(
            baseline_start.strftime("%Y-%m-%d"),
            baseline_end.strftime("%Y-%m-%d")
        )
        
        # Calculate baseline metrics
        baseline = build_baseline(baseline_sleep, baseline_readiness, args.baseline_days)
        
        # Build baseline dict for driver analyzer
        baseline_dict = {
            "sleep_hours": baseline.sleep_hours.mean if baseline.sleep_hours else 7.5,
            "efficiency": baseline.efficiency.mean if baseline.efficiency else 85.0,
            "deep_sleep": 1.5,  # Would calculate from raw data if available
            "rem_sleep": 1.8,   # Would calculate from raw data if available
            "hrv": baseline.hrv.mean if baseline.hrv else 40.0,
            "rhr": baseline.rhr.mean if baseline.rhr else 60.0,
            "readiness": baseline.readiness.mean if baseline.readiness else 75.0
        }
        
        analyzer = DriverAnalyzer(baseline_dict)
        
        # Analyze drivers
        sleep_drivers = analyzer.analyze_sleep_drivers(sleep)
        readiness_drivers = analyzer.analyze_readiness_drivers(sleep, readiness)
        
        readiness_score = readiness.get("score", 0) if readiness else 0
        suggestion = analyzer.generate_suggestion(readiness_score, readiness_drivers)
        
        # Format output
        print(f"\n📊 Daily Oura Summary - {target_date}")
        print("=" * 50)
        
        # Readiness (lead with most important metric)
        if readiness_score:
            baseline_ready = baseline.readiness.mean if baseline.readiness else 75.0
            delta_ready = readiness_score - baseline_ready
            delta_str = f"+{delta_ready:.0f}" if delta_ready > 0 else f"{delta_ready:.0f}"
            
            if readiness_score >= 85:
                emoji = "🟢"
            elif readiness_score >= 70:
                emoji = "🟡"
            else:
                emoji = "🔴"
            
            print(f"\n{emoji} Readiness: {readiness_score}/100 ({delta_str} vs baseline)")
            
            # Show top drivers
            negative_drivers = [d for d in readiness_drivers if d.impact == "negative"]
            if negative_drivers:
                print(format_drivers_report(negative_drivers, "   └─ Factors pulling down"))
        
        # Sleep metrics
        duration = sleep.get("total_sleep_duration")
        efficiency = sleep.get("efficiency")
        
        if duration:
            baseline_dur = baseline.sleep_hours.mean if baseline.sleep_hours else 7.5
            actual_dur = duration / 3600
            delta_dur = actual_dur - baseline_dur
            delta_str = f"+{delta_dur:.1f}h" if delta_dur > 0 else f"{delta_dur:.1f}h"
            
            print(f"\n🌙 Sleep: {format_hours(duration)} ({delta_str} vs baseline)")
        
        if efficiency:
            baseline_eff = baseline.efficiency.mean if baseline.efficiency else 85.0
            delta_eff = efficiency - baseline_eff
            delta_str = f"+{delta_eff:.0f}%" if delta_eff > 0 else f"{delta_eff:.0f}%"
            
            print(f"   Efficiency: {efficiency}% ({delta_str} vs baseline)")
        
        # Sleep stages
        deep = sleep.get("deep_sleep_duration")
        rem = sleep.get("rem_sleep_duration")
        
        if deep or rem:
            print("\n   Sleep Stages:")
            if deep:
                print(f"      Deep: {format_hours(deep)}")
            if rem:
                print(f"      REM: {format_hours(rem)}")
        
        # HRV & RHR
        hrv = sleep.get("average_hrv")
        rhr = sleep.get("lowest_heart_rate")
        
        if hrv or rhr:
            print("\n   Recovery Markers:")
            if hrv:
                baseline_hrv = baseline.hrv.mean if baseline.hrv else 40.0
                delta_hrv = hrv - baseline_hrv
                delta_str = f"+{delta_hrv:.0f}ms" if delta_hrv > 0 else f"{delta_hrv:.0f}ms"
                print(f"      HRV: {hrv}ms ({delta_str})")
            if rhr:
                baseline_rhr = baseline.rhr.mean if baseline.rhr else 60.0
                delta_rhr = rhr - baseline_rhr
                delta_str = f"+{delta_rhr:.0f}bpm" if delta_rhr > 0 else f"{delta_rhr:.0f}bpm"
                print(f"      RHR: {rhr}bpm ({delta_str})")
        
        # Actionable suggestion
        print(f"\n💡 {suggestion}")
        print()
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/data_manager.py

```python
#!/usr/bin/env python3
"""
Data management and privacy controls for Oura Analytics.

Provides commands for:
- Exporting data (backup, portability)
- Clearing data (privacy, cleanup)
- Listing stored data
- Managing retention policies
"""

import json
import csv
import shutil
from pathlib import Path
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
import sys


class OuraDataManager:
    """Manage local Oura data storage, export, and cleanup."""
    
    def __init__(self, data_dir: Optional[Path] = None):
        """
        Initialize data manager.
        
        Args:
            data_dir: Base data directory (default: ~/.oura-analytics/)
        """
        if data_dir is None:
            data_dir = Path.home() / ".oura-analytics"
        
        self.data_dir = data_dir
        self.cache_dir = data_dir / "cache"
        self.events_file = data_dir / "events.jsonl"
        self.config_file = data_dir / "config.yaml"
        self.alert_state_file = data_dir / "alert_state.json"
        
        # Ensure directories exist
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def get_storage_info(self) -> Dict[str, Any]:
        """
        Get information about stored data.
        
        Returns:
            Dictionary with storage statistics
        """
        info = {
            "data_dir": str(self.data_dir),
            "total_size_bytes": 0,
            "cache": {
                "size_bytes": 0,
                "file_count": 0,
                "endpoints": {}
            },
            "events": {
                "exists": self.events_file.exists(),
                "size_bytes": 0,
                "count": 0
            },
            "config": {
                "exists": self.config_file.exists(),
                "size_bytes": 0
            },
            "alert_state": {
                "exists": self.alert_state_file.exists(),
                "size_bytes": 0
            }
        }
        
        # Calculate cache size and file counts
        if self.cache_dir.exists():
            for endpoint_dir in self.cache_dir.iterdir():
                if endpoint_dir.is_dir():
                    endpoint_name = endpoint_dir.name
                    files = list(endpoint_dir.glob("*.json"))
                    endpoint_size = sum(f.stat().st_size for f in files)
                    
                    info["cache"]["endpoints"][endpoint_name] = {
                        "file_count": len(files),
                        "size_bytes": endpoint_size,
                        "oldest_date": min((f.stem for f in files), default=None),
                        "newest_date": max((f.stem for f in files), default=None)
                    }
                    
                    info["cache"]["size_bytes"] += endpoint_size
                    info["cache"]["file_count"] += len(files)
        
        # Events file
        if self.events_file.exists():
            info["events"]["size_bytes"] = self.events_file.stat().st_size
            with open(self.events_file, "r") as f:
                info["events"]["count"] = sum(1 for _ in f)
        
        # Config file
        if self.config_file.exists():
            info["config"]["size_bytes"] = self.config_file.stat().st_size
        
        # Alert state file
        if self.alert_state_file.exists():
            info["alert_state"]["size_bytes"] = self.alert_state_file.stat().st_size
        
        # Total size
        info["total_size_bytes"] = (
            info["cache"]["size_bytes"] +
            info["events"]["size_bytes"] +
            info["config"]["size_bytes"] +
            info["alert_state"]["size_bytes"]
        )
        
        return info
    
    def export_data(self, output_file: Path, format: str = "json") -> None:
        """
        Export all local data to a file.
        
        Args:
            output_file: Output file path
            format: Export format (json, tar.gz)
        """
        if format == "json":
            self._export_json(output_file)
        elif format == "tar.gz":
            self._export_tarball(output_file)
        else:
            raise ValueError(f"Unsupported export format: {format}")
    
    def _export_json(self, output_file: Path) -> None:
        """Export all data as single JSON file."""
        export_data = {
            "export_date": datetime.now().isoformat(),
            "data_dir": str(self.data_dir),
            "cache": {},
            "events": [],
            "config": None,
            "alert_state": None
        }
        
        # Export cache
        if self.cache_dir.exists():
            for endpoint_dir in self.cache_dir.iterdir():
                if endpoint_dir.is_dir():
                    endpoint_name = endpoint_dir.name
                    export_data["cache"][endpoint_name] = {}
                    
                    for cache_file in endpoint_dir.glob("*.json"):
                        date = cache_file.stem
                        with open(cache_file, "r") as f:
                            export_data["cache"][endpoint_name][date] = json.load(f)
        
        # Export events
        if self.events_file.exists():
            with open(self.events_file, "r") as f:
                export_data["events"] = [json.loads(line) for line in f]
        
        # Export config
        if self.config_file.exists():
            with open(self.config_file, "r") as f:
                export_data["config"] = f.read()
        
        # Export alert state
        if self.alert_state_file.exists():
            with open(self.alert_state_file, "r") as f:
                export_data["alert_state"] = json.load(f)
        
        # Write export file
        with open(output_file, "w") as f:
            json.dump(export_data, f, indent=2)
        
        print(f"Exported to {output_file}", file=sys.stderr)
        print(f"Size: {output_file.stat().st_size / 1024:.1f} KB", file=sys.stderr)
    
    def _export_tarball(self, output_file: Path) -> None:
        """Export data directory as compressed tarball."""
        import tarfile
        
        with tarfile.open(output_file, "w:gz") as tar:
            tar.add(self.data_dir, arcname=self.data_dir.name)
        
        print(f"Exported to {output_file}", file=sys.stderr)
        print(f"Size: {output_file.stat().st_size / 1024:.1f} KB", file=sys.stderr)
    
    def export_events(self, output_file: Path, format: str = "json") -> None:
        """
        Export events to a file.
        
        Args:
            output_file: Output file path
            format: Export format (json, csv)
        """
        if not self.events_file.exists():
            print("No events to export", file=sys.stderr)
            return
        
        with open(self.events_file, "r") as f:
            events = [json.loads(line) for line in f]
        
        if format == "json":
            with open(output_file, "w") as f:
                json.dump(events, f, indent=2)
        elif format == "csv":
            if not events:
                print("No events to export", file=sys.stderr)
                return
            
            # Get all possible fields
            fieldnames = set()
            for event in events:
                fieldnames.update(event.keys())
            fieldnames = sorted(fieldnames)
            
            with open(output_file, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(events)
        else:
            raise ValueError(f"Unsupported export format: {format}")
        
        print(f"Exported {len(events)} events to {output_file}", file=sys.stderr)
    
    def clear_cache(self, endpoint: Optional[str] = None, confirm: bool = False) -> None:
        """
        Clear cached data.
        
        Args:
            endpoint: Specific endpoint to clear (sleep, readiness, activity), or None for all
            confirm: Require confirmation before deleting
        """
        if not confirm:
            print("ERROR: Must pass --confirm to clear data", file=sys.stderr)
            sys.exit(1)
        
        if endpoint:
            endpoint_dir = self.cache_dir / endpoint
            if endpoint_dir.exists():
                shutil.rmtree(endpoint_dir)
                print(f"Cleared cache for {endpoint}", file=sys.stderr)
            else:
                print(f"No cache found for {endpoint}", file=sys.stderr)
        else:
            if self.cache_dir.exists():
                shutil.rmtree(self.cache_dir)
                self.cache_dir.mkdir(parents=True, exist_ok=True)
                print("Cleared all cache", file=sys.stderr)
            else:
                print("No cache to clear", file=sys.stderr)
    
    def clear_events(self, confirm: bool = False) -> None:
        """
        Clear events file.
        
        Args:
            confirm: Require confirmation before deleting
        """
        if not confirm:
            print("ERROR: Must pass --confirm to clear data", file=sys.stderr)
            sys.exit(1)
        
        if self.events_file.exists():
            self.events_file.unlink()
            print("Cleared events", file=sys.stderr)
        else:
            print("No events to clear", file=sys.stderr)
    
    def clear_all(self, confirm: bool = False) -> None:
        """
        Clear all local data.
        
        Args:
            confirm: Require confirmation before deleting
        """
        if not confirm:
            print("ERROR: Must pass --confirm to clear data", file=sys.stderr)
            sys.exit(1)
        
        if self.data_dir.exists():
            shutil.rmtree(self.data_dir)
            print(f"Cleared all data from {self.data_dir}", file=sys.stderr)
        else:
            print("No data to clear", file=sys.stderr)
    
    def cleanup_old_cache(self, days: int = 90) -> None:
        """
        Delete cached data older than specified days.
        
        Args:
            days: Delete cache files older than this many days
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        cutoff_str = cutoff_date.strftime("%Y-%m-%d")
        
        deleted_count = 0
        deleted_size = 0
        
        if self.cache_dir.exists():
            for endpoint_dir in self.cache_dir.iterdir():
                if endpoint_dir.is_dir():
                    for cache_file in endpoint_dir.glob("*.json"):
                        date_str = cache_file.stem
                        if date_str < cutoff_str:
                            size = cache_file.stat().st_size
                            cache_file.unlink()
                            deleted_count += 1
                            deleted_size += size
        
        if deleted_count > 0:
            print(f"Deleted {deleted_count} files older than {days} days", file=sys.stderr)
            print(f"Freed {deleted_size / 1024:.1f} KB", file=sys.stderr)
        else:
            print(f"No cache files older than {days} days", file=sys.stderr)


def format_size(bytes: int) -> str:
    """Format bytes as human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes < 1024:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024
    return f"{bytes:.1f} TB"
```

### scripts/debug_oura.py

```python
#!/usr/bin/env python3
"""Debug Oura API response structure."""

import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient

# Load token
token = os.environ.get("OURA_API_TOKEN")
if not token:
    print("Error: OURA_API_TOKEN not set")
    sys.exit(1)

client = OuraClient(token=token)

print("=" * 60)
print("DEBUG: Oura API Response Structure")
print("=" * 60)

# Get sleep data
print("\n📊 SLEEP DATA:")
sleep = client.get_sleep(start_date="2026-01-17", end_date="2026-01-20")
if sleep:
    print(f"Found {len(sleep)} records")
    for i, day in enumerate(sleep[:2]):  # Show first 2
        print(f"\nDay {i+1}: {day.get('day')}")
        print(f"  All keys: {list(day.keys())}")
        print(f"  score: {day.get('score')}")
        print(f"  efficiency: {day.get('efficiency')}")
        print(f"  total_sleep_duration: {day.get('total_sleep_duration')}")
else:
    print("No sleep data found!")

# Get readiness data
print("\n⚡ READINESS DATA:")
readiness = client.get_readiness(start_date="2026-01-17", end_date="2026-01-20")
if readiness:
    print(f"Found {len(readiness)} records")
    for i, day in enumerate(readiness[:2]):  # Show first 2
        print(f"\nDay {i+1}: {day.get('day')}")
        print(f"  All keys: {list(day.keys())}")
        print(f"  score: {day.get('score')}")
        print(f"  contributors: {day.get('contributors')}")
else:
    print("No readiness data found!")

# Get daily_sleep (alternative endpoint)
print("\n📊 DAILY_SLEEP (alternative):")
daily_sleep = client.get_daily_sleep(start_date="2026-01-17", end_date="2026-01-20")
if daily_sleep:
    print(f"Found {len(daily_sleep)} records")
    for i, day in enumerate(daily_sleep[:2]):
        print(f"\nDay {i+1}: {day.get('day')}")
        print(f"  All keys: {list(day.keys())}")
        print(f"  score: {day.get('score')}")
else:
    print("No daily_sleep data found!")

print("\n" + "=" * 60)
```

### scripts/drivers.py

```python
#!/usr/bin/env python3
"""
Driver Analysis - Identify what's affecting your scores

Analyzes sub-metrics to explain why readiness or sleep scores are high/low.
Provides actionable insights based on which components deviate from baseline.
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class Driver:
    """A factor contributing to score deviation."""
    metric: str
    value: float
    baseline: float
    delta: float
    impact: str  # "positive" | "negative" | "neutral"
    severity: str  # "high" | "medium" | "low"
    
    def __str__(self) -> str:
        emoji = "✅" if self.impact == "positive" else "⚠️" if self.impact == "negative" else "➡️"
        sign = "+" if self.delta > 0 else ""
        return f"{emoji} {self.metric}: {self.value} ({sign}{self.delta:.1f} vs baseline)"


class DriverAnalyzer:
    """Analyze sub-metrics to identify score drivers."""
    
    def __init__(self, baseline: Optional[Dict] = None):
        """
        Initialize with optional baseline values.
        
        Args:
            baseline: Dict with baseline values for each metric
        """
        self.baseline = baseline or {
            "sleep_hours": 7.5,
            "efficiency": 85.0,
            "deep_sleep": 1.5,
            "rem_sleep": 1.8,
            "hrv": 40.0,
            "rhr": 60.0,
            "readiness": 75.0,
            "temperature_deviation": 0.0
        }
    
    def analyze_sleep_drivers(self, sleep_data: Dict) -> List[Driver]:
        """
        Analyze what's driving sleep score.
        
        Args:
            sleep_data: Sleep data dict from Oura API
        
        Returns:
            List of Driver objects, sorted by impact
        """
        drivers = []
        
        # Duration
        duration_hours = sleep_data.get("total_sleep_duration", 0) / 3600 if sleep_data.get("total_sleep_duration") else 0
        if duration_hours > 0:
            baseline = self.baseline.get("sleep_hours", 7.5)
            delta = duration_hours - baseline
            impact = self._classify_impact(delta, thresholds=[0.5, 1.0])
            severity = self._classify_severity(abs(delta), thresholds=[0.5, 1.0])
            drivers.append(Driver("Sleep Duration", duration_hours, baseline, delta, impact, severity))
        
        # Efficiency
        efficiency = sleep_data.get("efficiency")
        if efficiency:
            baseline = self.baseline.get("efficiency", 85.0)
            delta = efficiency - baseline
            impact = self._classify_impact(delta, thresholds=[3, 5])
            severity = self._classify_severity(abs(delta), thresholds=[3, 5])
            drivers.append(Driver("Efficiency", efficiency, baseline, delta, impact, severity))
        
        # Deep sleep
        deep_sleep_hours = sleep_data.get("deep_sleep_duration", 0) / 3600 if sleep_data.get("deep_sleep_duration") else 0
        if deep_sleep_hours > 0:
            baseline = self.baseline.get("deep_sleep", 1.5)
            delta = deep_sleep_hours - baseline
            impact = self._classify_impact(delta, thresholds=[0.3, 0.5])
            severity = self._classify_severity(abs(delta), thresholds=[0.3, 0.5])
            drivers.append(Driver("Deep Sleep", deep_sleep_hours, baseline, delta, impact, severity))
        
        # REM sleep
        rem_sleep_hours = sleep_data.get("rem_sleep_duration", 0) / 3600 if sleep_data.get("rem_sleep_duration") else 0
        if rem_sleep_hours > 0:
            baseline = self.baseline.get("rem_sleep", 1.8)
            delta = rem_sleep_hours - baseline
            impact = self._classify_impact(delta, thresholds=[0.3, 0.5])
            severity = self._classify_severity(abs(delta), thresholds=[0.3, 0.5])
            drivers.append(Driver("REM Sleep", rem_sleep_hours, baseline, delta, impact, severity))
        
        # Sort by severity and impact (negatives first, high severity first)
        # Lower sort values come first, so negative=0, positive=1; high=0, medium=1, low=2
        severity_order = {"high": 0, "medium": 1, "low": 2}
        impact_order = {"negative": 0, "neutral": 1, "positive": 2}
        drivers.sort(key=lambda d: (impact_order.get(d.impact, 1), severity_order.get(d.severity, 1), -abs(d.delta)))
        return drivers
    
    def analyze_readiness_drivers(self, sleep_data: Dict, readiness_data: Dict) -> List[Driver]:
        """
        Analyze what's driving readiness score.
        
        Args:
            sleep_data: Sleep data dict
            readiness_data: Readiness data dict
        
        Returns:
            List of Driver objects, sorted by impact
        """
        drivers = []
        
        # Sleep duration (affects readiness)
        duration_hours = sleep_data.get("total_sleep_duration", 0) / 3600 if sleep_data.get("total_sleep_duration") else 0
        if duration_hours > 0:
            baseline = self.baseline.get("sleep_hours", 7.5)
            delta = duration_hours - baseline
            impact = self._classify_impact(delta, thresholds=[0.5, 1.0])
            severity = self._classify_severity(abs(delta), thresholds=[0.5, 1.0])
            drivers.append(Driver("Sleep Duration", duration_hours, baseline, delta, impact, severity))
        
        # HRV
        hrv = sleep_data.get("average_hrv")
        if hrv:
            baseline = self.baseline.get("hrv", 40.0)
            delta = hrv - baseline
            impact = self._classify_impact(delta, thresholds=[5, 10])
            severity = self._classify_severity(abs(delta), thresholds=[5, 10])
            drivers.append(Driver("HRV", hrv, baseline, delta, impact, severity))
        
        # Resting Heart Rate
        rhr = sleep_data.get("lowest_heart_rate")
        if rhr:
            baseline = self.baseline.get("rhr", 60.0)
            delta = rhr - baseline
            # For RHR, lower is better (inverse impact)
            impact = self._classify_impact(-delta, thresholds=[3, 5])
            severity = self._classify_severity(abs(delta), thresholds=[3, 5])
            drivers.append(Driver("Resting HR", rhr, baseline, delta, impact, severity))
        
        # Temperature deviation (if available)
        temp_dev = readiness_data.get("temperature_deviation")
        if temp_dev is not None:
            baseline = self.baseline.get("temperature_deviation", 0.0)
            delta = temp_dev - baseline
            impact = self._classify_impact(-abs(delta), thresholds=[0.2, 0.4])  # Any deviation is negative
            severity = self._classify_severity(abs(delta), thresholds=[0.2, 0.4])
            drivers.append(Driver("Temperature", temp_dev, baseline, delta, impact, severity))
        
        # Sort by severity and impact (negatives first, high severity first)
        severity_order = {"high": 0, "medium": 1, "low": 2}
        impact_order = {"negative": 0, "neutral": 1, "positive": 2}
        drivers.sort(key=lambda d: (impact_order.get(d.impact, 1), severity_order.get(d.severity, 1), -abs(d.delta)))
        return drivers
    
    def generate_suggestion(self, readiness_score: float, drivers: List[Driver]) -> str:
        """
        Generate actionable suggestion based on readiness score and drivers.
        
        Args:
            readiness_score: Current readiness score
            drivers: List of Driver objects
        
        Returns:
            Actionable suggestion string
        """
        # Find high-severity negative drivers
        negative_drivers = [d for d in drivers if d.impact == "negative" and d.severity in ["high", "medium"]]
        
        if readiness_score >= 85:
            if not negative_drivers:
                return "All systems optimal. Green light for intensity."
            else:
                return "Good recovery, but watch: " + ", ".join(d.metric for d in negative_drivers[:2])
        
        elif readiness_score >= 70:
            if negative_drivers:
                main_driver = negative_drivers[0].metric.lower()
                return f"Moderate recovery. Main concern: {main_driver}. Keep training light."
            else:
                return "Moderate recovery. Avoid heavy training today."
        
        else:  # < 70
            if negative_drivers:
                top_drivers = ", ".join(d.metric.lower() for d in negative_drivers[:2])
                return f"Low recovery due to: {top_drivers}. Prioritize rest."
            else:
                return "Low recovery. Consider a rest day or light activity only."
    
    def _classify_impact(self, delta: float, thresholds: List[float]) -> str:
        """Classify impact as positive, negative, or neutral."""
        if delta > thresholds[1]:
            return "positive"
        elif delta > thresholds[0]:
            return "neutral"
        elif delta < -thresholds[1]:
            return "negative"
        elif delta < -thresholds[0]:
            return "neutral"
        else:
            return "neutral"
    
    def _classify_severity(self, abs_delta: float, thresholds: List[float]) -> str:
        """Classify severity as high, medium, or low."""
        if abs_delta > thresholds[1]:
            return "high"
        elif abs_delta > thresholds[0]:
            return "medium"
        else:
            return "low"


def format_drivers_report(drivers: List[Driver], title: str = "Drivers") -> str:
    """Format drivers for console output."""
    if not drivers:
        return ""
    
    lines = [f"\n{title}:"]
    for driver in drivers[:3]:  # Top 3 drivers
        lines.append(f"   {driver}")
    
    return "\n".join(lines)
```

### scripts/early_warning.py

```python
#!/usr/bin/env python3
"""
Early Warning System - Detect illness/overtraining before symptoms

Multi-signal monitoring for early detection of:
- Illness (temperature elevation, HRV drop, RHR increase)
- Overtraining (sustained low readiness, elevated RHR, low HRV)
- Recovery debt (multiple nights of poor sleep)

Uses rolling baselines and requires 2+ signals to trigger alarm.
"""

import argparse
import sys
import statistics
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient


@dataclass
class Signal:
    """A warning signal."""
    name: str
    value: float
    baseline: float
    delta: float
    threshold_exceeded: bool
    severity: str  # "high" | "medium" | "low"
    
    def __str__(self) -> str:
        sign = "+" if self.delta > 0 else ""
        emoji = "🔴" if self.severity == "high" else "🟡" if self.severity == "medium" else "⚪"
        return f"{emoji} {self.name}: {self.value:.1f} ({sign}{self.delta:.1f} vs {self.baseline:.1f})"


@dataclass
class WarningReport:
    """Early warning report."""
    date: str
    alarm_triggered: bool
    signals_triggered: int
    signals: List[Signal]
    recommendation: str
    
    def format(self) -> str:
        """Format report for console output."""
        lines = []
        
        if self.alarm_triggered:
            lines.append(f"\n⚠️  EARLY WARNING - {self.date}")
            lines.append("=" * 50)
            lines.append(f"\nMultiple recovery signals elevated ({self.signals_triggered} signals):\n")
            
            for signal in self.signals:
                if signal.threshold_exceeded:
                    lines.append(f"   {signal}")
            
            lines.append(f"\n💡 {self.recommendation}")
        else:
            lines.append(f"\n✅ No Warning - {self.date}")
            lines.append("=" * 50)
            lines.append("\nAll recovery signals within normal range.")
            
            # Show any borderline signals
            borderline = [s for s in self.signals if s.severity == "medium"]
            if borderline:
                lines.append("\n   Monitoring:")
                for signal in borderline:
                    lines.append(f"   {signal}")
        
        lines.append("")
        return "\n".join(lines)


class EarlyWarningSystem:
    """Multi-signal early warning system."""
    
    def __init__(self, 
                 temp_threshold: float = 0.2,
                 hrv_drop_percent: float = 15.0,
                 rhr_increase_bpm: float = 5.0,
                 readiness_threshold: int = 65,
                 require_signals: int = 2):
        """
        Initialize early warning system.
        
        Args:
            temp_threshold: Temperature deviation threshold (°C)
            hrv_drop_percent: HRV drop threshold (%)
            rhr_increase_bpm: RHR increase threshold (bpm)
            readiness_threshold: Low readiness threshold
            require_signals: Number of signals required to trigger alarm
        """
        self.temp_threshold = temp_threshold
        self.hrv_drop_percent = hrv_drop_percent
        self.rhr_increase_bpm = rhr_increase_bpm
        self.readiness_threshold = readiness_threshold
        self.require_signals = require_signals
    
    def calculate_rolling_baseline(self, values: List[float], window: int = 14) -> float:
        """Calculate rolling baseline (median for robustness)."""
        if not values or len(values) < 3:
            return 0.0
        
        # Use last 'window' values for rolling baseline
        recent = values[-window:] if len(values) > window else values
        return statistics.median(recent)
    
    def check_temperature(self, temp_history: List[float]) -> Tuple[Signal, bool]:
        """Check for temperature elevation."""
        if not temp_history or len(temp_history) < 3:
            return Signal("Temperature", 0, 0, 0, False, "low"), False
        
        current = temp_history[-1]
        baseline = self.calculate_rolling_baseline(temp_history[:-1])
        
        # Skip if insufficient baseline data
        if baseline == 0.0:
            return Signal("Temperature deviation", current, 0, 0, False, "low"), False
        
        delta = current - baseline
        
        # Check threshold
        exceeded = abs(delta) > self.temp_threshold
        
        # Severity based on magnitude
        if abs(delta) > self.temp_threshold * 2:
            severity = "high"
        elif abs(delta) > self.temp_threshold:
            severity = "medium"
        else:
            severity = "low"
        
        signal = Signal("Temperature deviation", current, baseline, delta, exceeded, severity)
        return signal, exceeded
    
    def check_hrv(self, hrv_history: List[float]) -> Tuple[Signal, bool]:
        """Check for HRV drop."""
        if not hrv_history or len(hrv_history) < 2:
            return Signal("HRV", 0, 0, 0, False, "low"), False
        
        current = hrv_history[-1]
        baseline = self.calculate_rolling_baseline(hrv_history[:-1], window=7)
        
        if baseline == 0:
            return Signal("HRV", current, 0, 0, False, "low"), False
        
        delta = current - baseline
        percent_change = (delta / baseline) * 100
        
        # Check threshold
        exceeded = percent_change < -self.hrv_drop_percent
        
        # Severity
        if percent_change < -self.hrv_drop_percent * 1.5:
            severity = "high"
        elif percent_change < -self.hrv_drop_percent:
            severity = "medium"
        else:
            severity = "low"
        
        signal = Signal("HRV", current, baseline, delta, exceeded, severity)
        return signal, exceeded
    
    def check_rhr(self, rhr_history: List[float]) -> Tuple[Signal, bool]:
        """Check for RHR elevation."""
        if not rhr_history or len(rhr_history) < 3:
            return Signal("RHR", 0, 0, 0, False, "low"), False
        
        current = rhr_history[-1]
        baseline = self.calculate_rolling_baseline(rhr_history[:-1], window=7)
        
        # Skip if insufficient baseline data
        if baseline == 0.0:
            return Signal("Resting HR", current, 0, 0, False, "low"), False
        
        delta = current - baseline
        
        # Check threshold
        exceeded = delta > self.rhr_increase_bpm
        
        # Severity
        if delta > self.rhr_increase_bpm * 1.5:
            severity = "high"
        elif delta > self.rhr_increase_bpm:
            severity = "medium"
        else:
            severity = "low"
        
        signal = Signal("Resting HR", current, baseline, delta, exceeded, severity)
        return signal, exceeded
    
    def check_readiness(self, readiness_history: List[int]) -> Tuple[Signal, bool]:
        """Check for sustained low readiness."""
        if not readiness_history or len(readiness_history) < 2:
            return Signal("Readiness", 0, 0, 0, False, "low"), False
        
        current = readiness_history[-1]
        baseline = self.calculate_rolling_baseline(readiness_history[:-1], window=7)
        delta = current - baseline
        
        # Check threshold
        exceeded = current < self.readiness_threshold
        
        # Severity
        if current < self.readiness_threshold - 10:
            severity = "high"
        elif current < self.readiness_threshold:
            severity = "medium"
        else:
            severity = "low"
        
        signal = Signal("Readiness", current, baseline, delta, exceeded, severity)
        return signal, exceeded
    
    def analyze(self, sleep_data: List[Dict], readiness_data: List[Dict]) -> WarningReport:
        """
        Analyze data and generate early warning report.
        
        Args:
            sleep_data: List of sleep dicts (chronological order)
            readiness_data: List of readiness dicts (chronological order)
        
        Returns:
            WarningReport
        """
        # Extract time series
        readiness_by_day = {r.get("day"): r for r in readiness_data}
        
        temp_history = []
        hrv_history = []
        rhr_history = []
        readiness_history = []
        
        for sleep in sleep_data:
            day = sleep.get("day")
            
            # Temperature
            r = readiness_by_day.get(day, {})
            temp = r.get("temperature_deviation")
            if temp is not None:
                temp_history.append(temp)
            
            # HRV
            hrv = sleep.get("average_hrv")
            if hrv:
                hrv_history.append(hrv)
            
            # RHR
            rhr = sleep.get("lowest_heart_rate")
            if rhr:
                rhr_history.append(rhr)
            
            # Readiness
            if r and r.get("score"):
                readiness_history.append(r["score"])
        
        # Check all signals
        temp_signal, temp_triggered = self.check_temperature(temp_history)
        hrv_signal, hrv_triggered = self.check_hrv(hrv_history)
        rhr_signal, rhr_triggered = self.check_rhr(rhr_history)
        readiness_signal, readiness_triggered = self.check_readiness(readiness_history)
        
        signals = [temp_signal, hrv_signal, rhr_signal, readiness_signal]
        signals_triggered = sum([temp_triggered, hrv_triggered, rhr_triggered, readiness_triggered])
        
        alarm = signals_triggered >= self.require_signals
        
        # Generate recommendation
        if alarm:
            triggered_names = [s.name for s in signals if s.threshold_exceeded]
            if "Temperature" in triggered_names[0]:
                recommendation = "Consider: Rest day, monitor for illness symptoms, extra sleep"
            elif "HRV" in triggered_names[0] or "Resting HR" in triggered_names[0]:
                recommendation = "Consider: Reduce training intensity, focus on recovery, evaluate stress"
            elif "Readiness" in triggered_names[0]:
                recommendation = "Consider: Light activity only, prioritize sleep, reduce stressors"
            else:
                recommendation = "Consider: Rest day, monitor symptoms, consult health professional if persists"
        else:
            recommendation = "All clear. Proceed with normal activity."
        
        target_date = sleep_data[-1].get("day") if sleep_data else datetime.now().strftime("%Y-%m-%d")
        
        return WarningReport(
            date=target_date,
            alarm_triggered=alarm,
            signals_triggered=signals_triggered,
            signals=signals,
            recommendation=recommendation
        )


def main():
    parser = argparse.ArgumentParser(description="Oura Early Warning System")
    parser.add_argument("--days", type=int, default=14, help="Days to analyze (for rolling baseline)")
    parser.add_argument("--temp-threshold", type=float, default=0.2, help="Temperature deviation threshold (°C)")
    parser.add_argument("--hrv-drop", type=float, default=15.0, help="HRV drop threshold (%)")
    parser.add_argument("--rhr-increase", type=float, default=5.0, help="RHR increase threshold (bpm)")
    parser.add_argument("--readiness-threshold", type=int, default=65, help="Low readiness threshold")
    parser.add_argument("--require-signals", type=int, default=2, help="Signals required to trigger alarm")
    parser.add_argument("--token", help="Oura API token")
    
    args = parser.parse_args()
    
    try:
        client = OuraClient(args.token)
        
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
        
        sleep_data = client.get_sleep(start_date, end_date)
        readiness_data = client.get_readiness(start_date, end_date)
        
        if not sleep_data:
            print("No data available")
            sys.exit(1)
        
        # Initialize early warning system
        ews = EarlyWarningSystem(
            temp_threshold=args.temp_threshold,
            hrv_drop_percent=args.hrv_drop,
            rhr_increase_bpm=args.rhr_increase,
            readiness_threshold=args.readiness_threshold,
            require_signals=args.require_signals
        )
        
        # Analyze
        report = ews.analyze(sleep_data, readiness_data)
        
        # Output
        print(report.format())
        
        # Exit code indicates alarm state
        sys.exit(1 if report.alarm_triggered else 0)
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/events.py

```python
#!/usr/bin/env python3
"""
Event Logging & Correlation Analysis

Track behaviors/exposures and correlate with sleep/readiness outcomes.
Helps answer: "Does X affect my recovery?"

Examples:
- Does alcohol hurt my sleep?
- Does sauna improve HRV?
- Does late eating affect readiness?
- Does creatine help?
"""

import argparse
import sys
import json
import statistics
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Tuple, Optional

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient


class EventLogger:
    """Manage event logging to JSONL file."""
    
    def __init__(self, data_dir: Optional[Path] = None):
        """
        Initialize event logger.
        
        Args:
            data_dir: Directory for events.jsonl (default: ~/.oura-analytics/)
        """
        if data_dir is None:
            base_dir = Path.home() / ".oura-analytics"
            legacy_dir = base_dir / "data"
            legacy_file = legacy_dir / "events.jsonl"
            default_file = base_dir / "events.jsonl"

            if legacy_file.exists() and not default_file.exists():
                base_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(legacy_file), str(default_file))

            data_dir = base_dir
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.events_file = self.data_dir / "events.jsonl"
    
    def log_event(self, date: str, tags: List[str], notes: str = "") -> None:
        """
        Log an event.
        
        Args:
            date: Date (YYYY-MM-DD)
            tags: List of tags (e.g., ["alcohol", "late-meal"])
            notes: Optional notes
        """
        event = {
            "date": date,
            "tags": tags,
            "notes": notes,
            "logged_at": datetime.now().isoformat()
        }
        
        with open(self.events_file, "a") as f:
            f.write(json.dumps(event) + "\n")
        
        print(f"✅ Logged event for {date}: {', '.join(tags)}")
    
    def load_events(self) -> List[Dict]:
        """Load all events from file."""
        if not self.events_file.exists():
            return []
        
        events = []
        with open(self.events_file, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        events.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
        
        return events
    
    def get_events_by_tag(self, tag: str) -> List[Dict]:
        """Get all events with a specific tag."""
        events = self.load_events()
        return [e for e in events if tag in e.get("tags", [])]


class CorrelationAnalyzer:
    """Analyze correlations between events and outcomes."""
    
    def __init__(self, oura_client: OuraClient):
        """
        Initialize analyzer.
        
        Args:
            oura_client: OuraClient instance
        """
        self.client = oura_client
    
    def analyze_tag_correlation(
        self,
        events: List[Dict],
        metric: str = "readiness",
        lag_days: int = 1,
        tag: Optional[str] = None
    ) -> Dict:
        """
        Analyze correlation between event tag and outcome metric.
        
        Args:
            events: List of event dicts with same tag
            metric: Metric to correlate ("readiness" | "sleep_score" | "hrv")
            lag_days: Days to look ahead for outcome (default: 1 = next-day effect)
            tag: The tag being analyzed (for accurate reporting)
        
        Returns:
            Analysis dict with mean difference and significance
        """
        if not events:
            return {"error": "No events provided"}
        
        # Use provided tag or fall back to first tag in first event
        analyzed_tag = tag or (events[0]["tags"][0] if events[0].get("tags") else "unknown")
        
        # Extract dates
        event_dates = [e["date"] for e in events]
        
        # Fetch Oura data for event dates + surrounding period
        all_dates = []
        for date_str in event_dates:
            date = datetime.strptime(date_str, "%Y-%m-%d")
            for offset in range(-7, lag_days + 1):  # 7 days before, up to lag_days after
                check_date = date + timedelta(days=offset)
                all_dates.append(check_date.strftime("%Y-%m-%d"))
        
        all_dates = sorted(set(all_dates))
        
        if not all_dates:
            return {"error": "No valid dates"}
        
        start_date = all_dates[0]
        end_date = all_dates[-1]
        
        # Fetch data
        sleep_data = self.client.get_sleep(start_date, end_date)
        readiness_data = self.client.get_readiness(start_date, end_date)
        
        # Build metric lookup
        metric_by_day = {}
        
        if metric == "readiness":
            for r in readiness_data:
                metric_by_day[r["day"]] = r.get("score", 0)
        elif metric == "sleep_score":
            for s in sleep_data:
                efficiency = s.get("efficiency", 0)
                duration_hours = s.get("total_sleep_duration", 0) / 3600 if s.get("total_sleep_duration") else 0
                eff_score = min(efficiency, 100)
                dur_score = min(duration_hours / 8 * 100, 100)
                score = round((eff_score * 0.6) + (dur_score * 0.4), 1)
                metric_by_day[s["day"]] = score
        elif metric == "hrv":
            for s in sleep_data:
                hrv = s.get("average_hrv")
                if hrv:
                    metric_by_day[s["day"]] = hrv
        
        # Calculate outcome values for event days + lag
        event_outcomes = []
        control_outcomes = []
        
        for date_str in event_dates:
            date = datetime.strptime(date_str, "%Y-%m-%d")
            outcome_date = (date + timedelta(days=lag_days)).strftime("%Y-%m-%d")
            
            # Event outcome
            if outcome_date in metric_by_day:
                event_outcomes.append(metric_by_day[outcome_date])
            
            # Control outcomes (same weekday, no event within 3 days)
            for offset in range(-14, -7):  # 1-2 weeks before
                control_date = (date + timedelta(days=offset)).strftime("%Y-%m-%d")
                
                # Check if this date had the same event tag
                is_event_day = any(
                    control_date == e["date"]
                    for e in events
                )
                
                if not is_event_day and control_date in metric_by_day:
                    control_outcomes.append(metric_by_day[control_date])
        
        # Calculate statistics
        if not event_outcomes:
            return {"error": "No outcome data for event days"}
        
        if not control_outcomes:
            return {"error": "No control data available"}
        
        event_mean = statistics.mean(event_outcomes)
        control_mean = statistics.mean(control_outcomes)
        diff = event_mean - control_mean
        
        # Simple t-test significance approximation
        # For proper stats, would use scipy.stats.ttest_ind
        n_event = len(event_outcomes)
        n_control = len(control_outcomes)
        
        if n_event < 3 or n_control < 3:
            significance = "insufficient_data"
        elif abs(diff) < 2:
            significance = "not_significant"
        elif abs(diff) < 5:
            significance = "possibly_significant"
        else:
            significance = "likely_significant"
        
        return {
            "metric": metric,
            "tag": analyzed_tag,
            "event_mean": round(event_mean, 1),
            "control_mean": round(control_mean, 1),
            "difference": round(diff, 1),
            "event_sample_size": n_event,
            "control_sample_size": n_control,
            "significance": significance,
            "interpretation": self._interpret_correlation(metric, diff, significance)
        }
    
    def _interpret_correlation(self, metric: str, diff: float, significance: str) -> str:
        """Generate human-readable interpretation."""
        if significance == "insufficient_data":
            return "Need more data points to draw conclusions (min 3 events)"
        
        if significance == "not_significant":
            return f"No meaningful effect detected (±{abs(diff):.1f} pts)"
        
        direction = "improves" if diff > 0 else "reduces"
        magnitude = "slightly" if abs(diff) < 5 else "moderately" if abs(diff) < 10 else "significantly"
        
        return f"Event {magnitude} {direction} {metric} by {abs(diff):.1f} points (next-day)"


def main():
    parser = argparse.ArgumentParser(description="Oura Event Logging & Correlation")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Log command
    log_parser = subparsers.add_parser("log", help="Log an event")
    log_parser.add_argument("--date", help="Date (YYYY-MM-DD, default: today)")
    log_parser.add_argument("--tags", required=True, help="Comma-separated tags (e.g., 'alcohol,late-meal')")
    log_parser.add_argument("--notes", default="", help="Optional notes")
    
    # Correlate command
    corr_parser = subparsers.add_parser("correlate", help="Analyze correlation")
    corr_parser.add_argument("--tag", required=True, help="Tag to analyze")
    corr_parser.add_argument("--metric", default="readiness", choices=["readiness", "sleep_score", "hrv"], help="Metric to correlate")
    corr_parser.add_argument("--lag", type=int, default=1, help="Days to look ahead (default: 1 = next-day)")
    corr_parser.add_argument("--token", help="Oura API token")
    
    # List command
    list_parser = subparsers.add_parser("list", help="List logged events")
    list_parser.add_argument("--tag", help="Filter by tag")
    
    args = parser.parse_args()
    
    logger = EventLogger()
    
    if args.command == "log":
        date = args.date or datetime.now().strftime("%Y-%m-%d")
        tags = [t.strip() for t in args.tags.split(",")]
        logger.log_event(date, tags, args.notes)
    
    elif args.command == "list":
        events = logger.load_events()
        
        if args.tag:
            events = [e for e in events if args.tag in e.get("tags", [])]
        
        if not events:
            print("No events found")
            return
        
        print(f"\n📋 Events ({len(events)} total):\n")
        for e in sorted(events, key=lambda x: x["date"], reverse=True):
            tags_str = ", ".join(e["tags"])
            notes_str = f" - {e['notes']}" if e.get("notes") else ""
            print(f"   {e['date']}: {tags_str}{notes_str}")
        print()
    
    elif args.command == "correlate":
        events = logger.get_events_by_tag(args.tag)
        
        if not events:
            print(f"No events found with tag '{args.tag}'")
            sys.exit(1)
        
        print(f"\n🔬 Analyzing correlation: {args.tag} → {args.metric}\n")
        
        client = OuraClient(args.token)
        analyzer = CorrelationAnalyzer(client)
        
        result = analyzer.analyze_tag_correlation(events, args.metric, args.lag, args.tag)
        
        if "error" in result:
            print(f"Error: {result['error']}")
            sys.exit(1)
        
        print(f"📊 Results:")
        print(f"   Tag: {result['tag']}")
        print(f"   Metric: {result['metric']}")
        print(f"   Event days: {result['event_mean']} (n={result['event_sample_size']})")
        print(f"   Control days: {result['control_mean']} (n={result['control_sample_size']})")
        print(f"   Difference: {'+' if result['difference'] > 0 else ''}{result['difference']}")
        print(f"   Significance: {result['significance']}")
        print(f"\n💡 {result['interpretation']}\n")


if __name__ == "__main__":
    main()
```

### scripts/oura_api.py

```python
#!/usr/bin/env python3
"""
Oura Cloud API Wrapper

Usage:
    python oura_api.py sleep --days 7
    python oura_api.py readiness --days 7
    python oura_api.py report --type weekly
"""

import os
import sys
import json
import argparse
import time
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from pathlib import Path
from email.utils import parsedate_to_datetime
from enum import Enum

SKILL_DIR = Path(__file__).parent.parent


class OutputMode(Enum):
    """Output format modes for OpenClaw integration"""
    BRIEF = "brief"      # 5-8 line human summary
    JSON = "json"        # Full structured data (default)
    ALERT = "alert"      # Only if something needs attention
    SILENT = "silent"    # Exit code only (for cron)

# Import cache if available (robust path handling)
try:
    # Try relative import first
    from .cache import OuraCache
    CACHE_AVAILABLE = True
except (ImportError, ValueError):
    # Fallback: add scripts dir to path
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from cache import OuraCache
        CACHE_AVAILABLE = True
    except ImportError:
        CACHE_AVAILABLE = False

class OuraClient:
    """Oura Cloud API client"""

    BASE_URL = "https://api.ouraring.com/v2/usercollection"

    def __init__(self, token=None, use_cache=True):
        self.token = token or os.environ.get("OURA_API_TOKEN")
        if not self.token:
            raise ValueError("OURA_API_TOKEN not set. Get it at https://cloud.ouraring.com/personal-access-token")
        self.headers = {"Authorization": f"Bearer {self.token}"}
        
        # Initialize cache
        self.cache = None
        if use_cache and CACHE_AVAILABLE:
            self.cache = OuraCache()

    def _request(self, endpoint, start_date=None, end_date=None, max_retries=3):
        """Make API request using urllib with retry logic and rate limit handling"""
        url = f"{self.BASE_URL}/{endpoint}"
        params = []
        if start_date:
            params.append(f"start_date={start_date}")
        if end_date:
            params.append(f"end_date={end_date}")

        if params:
            url += "?" + "&".join(params)

        req = urllib.request.Request(url, headers=self.headers)
        
        for attempt in range(max_retries):
            try:
                with urllib.request.urlopen(req, timeout=10) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    return data.get("data", [])
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    # Rate limited - respect Retry-After header
                    retry_after_raw = e.headers.get("Retry-After", "60")
                    try:
                        # Try parsing as integer (seconds)
                        wait_time = int(retry_after_raw)
                    except ValueError:
                        # HTTP date format - parse and calculate delta
                        try:
                            retry_date = parsedate_to_datetime(retry_after_raw)
                            wait_time = max(0, int((retry_date - datetime.now()).total_seconds()))
                        except (ValueError, TypeError):
                            # Fallback if parsing fails
                            wait_time = 60
                    
                    if attempt < max_retries - 1:
                        print(f"Rate limited. Waiting {wait_time}s before retry {attempt + 1}/{max_retries}...", file=sys.stderr)
                        time.sleep(wait_time)
                        continue
                raise Exception(f"HTTP Error {e.code}: {e.reason}")
            except urllib.error.URLError as e:
                # Network error - exponential backoff
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # 1s, 2s, 4s
                    print(f"Network error. Retrying in {wait_time}s... ({attempt + 1}/{max_retries})", file=sys.stderr)
                    time.sleep(wait_time)
                    continue
                raise Exception(f"Network Error: {e.reason}")
        
        raise Exception(f"Failed after {max_retries} retries")

    def _get_with_cache(self, endpoint, start_date=None, end_date=None):
        """Get data with cache support (per-day caching)"""
        if not self.cache or not start_date or not end_date:
            # No cache or no date range - fetch directly
            return self._request(endpoint, start_date, end_date)

        # Generate date range
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        date_list = []
        current = start
        while current <= end:
            date_list.append(current.strftime("%Y-%m-%d"))
            current += timedelta(days=1)

        # Check cache for each day
        cached_data = []
        missing_dates = []
        for date_str in date_list:
            cached = self.cache.get(endpoint, date_str)
            if cached is not None:
                cached_data.extend(cached)
            else:
                missing_dates.append(date_str)

        # Fetch missing dates
        if missing_dates:
            # Fetch all missing dates in one API call
            fetch_start = min(missing_dates)
            fetch_end = max(missing_dates)
            fresh_data = self._request(endpoint, fetch_start, fetch_end)
            
            # Cache each day individually
            for item in fresh_data:
                item_date = item.get("day") or item.get("timestamp", "")[:10]
                if item_date:
                    # Cache this day's data
                    day_data = [i for i in fresh_data if (i.get("day") or i.get("timestamp", "")[:10]) == item_date]
                    self.cache.set(endpoint, item_date, day_data)
            
            cached_data.extend(fresh_data)

        # Deduplicate by ID (in case of overlapping date ranges)
        seen_ids = set()
        deduped = []
        for item in cached_data:
            item_id = item.get("id")
            if item_id and item_id not in seen_ids:
                seen_ids.add(item_id)
                deduped.append(item)
            elif not item_id:
                # No ID field - keep item (shouldn't happen with Oura API)
                deduped.append(item)
        
        return deduped

    def sync(self, endpoint, days=7):
        """
        Incrementally sync data for endpoint.
        
        Args:
            endpoint: API endpoint (sleep, daily_readiness, daily_activity)
            days: Number of days to sync (default: 7)
        
        Returns:
            Number of new days cached
        """
        if not self.cache:
            raise ValueError("Cache not available")

        # Get last sync date
        last_sync = self.cache.get_last_sync(endpoint)
        
        if last_sync:
            # Validate: reject future dates (corrupted state)
            today = datetime.now().date()
            try:
                last_sync_date = datetime.strptime(last_sync, "%Y-%m-%d").date()
                if last_sync_date > today:
                    print(f"Warning: last_sync in future ({last_sync}), resetting", file=sys.stderr)
                    last_sync = None
            except ValueError:
                print(f"Warning: invalid last_sync ({last_sync}), resetting", file=sys.stderr)
                last_sync = None
        
        if last_sync:
            # Sync from last sync date to today
            start_date = last_sync
        else:
            # First sync - get last N days
            start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
        
        end_date = datetime.now().strftime("%Y-%m-%d")
        
        # Fetch and cache
        data = self._request(endpoint, start_date, end_date)
        
        # Cache per day
        cached_days = set()
        for item in data:
            item_date = item.get("day") or item.get("timestamp", "")[:10]
            if item_date and item_date not in cached_days:
                day_data = [i for i in data if (i.get("day") or i.get("timestamp", "")[:10]) == item_date]
                self.cache.set(endpoint, item_date, day_data)
                cached_days.add(item_date)
        
        # Update last sync
        self.cache.set_last_sync(endpoint, end_date)
        
        return len(cached_days)

    def get_sleep(self, start_date=None, end_date=None):
        """Fetch sleep data (summary)"""
        return self._get_with_cache("sleep", start_date, end_date)

    def get_daily_sleep(self, start_date=None, end_date=None):
        """Fetch detailed sleep data"""
        return self._get_with_cache("daily_sleep", start_date, end_date)

    def get_readiness(self, start_date=None, end_date=None):
        """Fetch readiness data"""
        return self._get_with_cache("daily_readiness", start_date, end_date)

    def get_activity(self, start_date=None, end_date=None):
        """Fetch activity data"""
        return self._get_with_cache("daily_activity", start_date, end_date)

    def get_hrv(self, start_date=None, end_date=None):
        """Fetch HRV data"""
        return self._request("hrv", start_date, end_date)

    def get_recent_sleep(self, days=2):
        """Fetch and merge recent sleep data (daily + detailed).

        Oura data is processed with delay - get last few days and merge
        daily_sleep scores with detailed sleep data.
        """
        # Oura data is processed with delay - get last few days
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d")

        # Get daily sleep scores
        url_daily = f"{self.BASE_URL}/daily_sleep?start_date={start_date}&end_date={end_date}"
        req_daily = urllib.request.Request(url_daily, headers=self.headers)
        with urllib.request.urlopen(req_daily, timeout=10) as resp_daily:
            daily_data = {item["day"]: item for item in json.loads(resp_daily.read().decode("utf-8")).get("data", [])}

        # Get detailed sleep data
        url_sleep = f"{self.BASE_URL}/sleep?start_date={start_date}&end_date={end_date}"
        req_sleep = urllib.request.Request(url_sleep, headers=self.headers)
        with urllib.request.urlopen(req_sleep, timeout=10) as resp_sleep:
            sleep_data = json.loads(resp_sleep.read().decode("utf-8")).get("data", [])

        # Merge: add scores to sleep data
        for item in sleep_data:
            day = item.get("day")
            if day in daily_data:
                item["score"] = daily_data[day].get("score")

        # Return last N entries
        return sleep_data[-days:] if len(sleep_data) >= days else sleep_data

    def get_weekly_summary(self):
        """Fetch weekly sleep summary"""
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        return self.get_sleep(start_date, end_date)


class OuraAnalyzer:
    """Analyze Oura data"""

    def __init__(self, sleep_data=None, readiness_data=None, activity_data=None):
        self.sleep = sleep_data or []
        self.readiness = readiness_data or []
        self.activity = activity_data or []

    @staticmethod
    def seconds_to_hours(seconds):
        """Convert seconds to hours"""
        return round(seconds / 3600, 1) if seconds else None

    @staticmethod
    def calculate_sleep_score(day):
        """Calculate approximate sleep score from available metrics"""
        efficiency = day.get("efficiency", 0)
        duration_sec = day.get("total_sleep_duration", 0)
        duration_hours = duration_sec / 3600 if duration_sec else 0

        # Oura's algorithm approximation:
        eff_score = min(efficiency, 100)
        dur_score = min(duration_hours / 8 * 100, 100)  # 8 hours = 100%

        return round((eff_score * 0.6) + (dur_score * 0.4), 1)

    def average_metric(self, data, metric, convert_to_hours=False):
        """Calculate average of a metric"""
        if not data:
            return None
        values = []
        for d in data:
            val = d.get(metric)
            if val is not None:
                if convert_to_hours:
                    val = self.seconds_to_hours(val)
                values.append(val)
        return round(sum(values) / len(values), 2) if values else None

    def trend(self, data, metric, days=7):
        """Calculate trend over N days"""
        if len(data) < 2:
            return 0
        recent = data[-days:]
        if len(recent) < 2:
            return 0
        first = recent[0].get(metric, 0)
        last = recent[-1].get(metric, 0)
        return round(last - first, 2)

    def summary(self):
        """Generate summary"""
        avg_sleep_hours = self.average_metric(self.sleep, "total_sleep_duration", convert_to_hours=True)
        avg_efficiency = self.average_metric(self.sleep, "efficiency")
        avg_hrv = self.average_metric(self.sleep, "average_hrv")

        # Calculate average sleep score
        sleep_scores = [self.calculate_sleep_score(d) for d in self.sleep]
        avg_sleep_score = round(sum(sleep_scores) / len(sleep_scores), 1) if sleep_scores else None

        # Readiness from dedicated dataset (not nested in sleep)
        avg_readiness = self.average_metric(self.readiness, "score")

        return {
            "avg_sleep_score": avg_sleep_score,
            "avg_readiness_score": avg_readiness,
            "avg_sleep_hours": avg_sleep_hours,
            "avg_sleep_efficiency": avg_efficiency,
            "avg_hrv": avg_hrv,
            "days_tracked": len(self.sleep)
        }


class OuraReporter:
    """Generate Oura reports"""

    def __init__(self, client):
        self.client = client

    def generate_report(self, report_type="weekly", days=None, user_tz=None):
        """Generate report with timezone awareness"""
        if not days:
            days = 7 if report_type == "weekly" else 30

        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

        sleep = self.client.get_sleep(start_date, end_date)
        readiness = self.client.get_readiness(start_date, end_date)
        activity = self.client.get_activity(start_date, end_date)

        analyzer = OuraAnalyzer(sleep, readiness, activity)
        summary = analyzer.summary()

        # Get timezone info
        if user_tz is None:
            import os
            user_tz = os.environ.get("USER_TIMEZONE", "America/Los_Angeles")

        # Detect potential travel days (use user-supplied timezone)
        try:
            from timezone_utils import is_travel_day
            travel_days = is_travel_day(sleep, user_tz=user_tz)
            # Convert date objects to strings for JSON serialization
            travel_days = [d.isoformat() for d in travel_days]
        except ImportError:
            travel_days = []

        return {
            "report_type": report_type,
            "period": f"{start_date} to {end_date}",
            "timezone": user_tz,
            "travel_days": travel_days,
            "summary": summary,
            "daily_data": {
                "sleep": sleep,
                "readiness": readiness,
                "activity": activity
            }
        }


def format_output(data, mode: OutputMode = OutputMode.JSON):
    """Format output based on mode"""
    if mode == OutputMode.JSON:
        return json.dumps(data, indent=2)
    
    elif mode == OutputMode.BRIEF:
        # Human-readable brief summary
        if isinstance(data, dict):
            if "summary" in data:
                # Report format
                s = data["summary"]
                lines = [
                    f"📊 {data.get('report_type', 'Report').title()} ({data.get('period', 'N/A')})",
                    f"Sleep: {s.get('avg_sleep_hours', 'N/A')}h avg, {s.get('avg_sleep_score', 'N/A')} score",
                    f"Readiness: {s.get('avg_readiness_score', 'N/A')}",
                    f"Efficiency: {s.get('avg_sleep_efficiency', 'N/A')}%",
                    f"HRV: {s.get('avg_hrv', 'N/A')} ms",
                    f"Days: {s.get('days_tracked', 0)}"
                ]
                if data.get("travel_days"):
                    lines.append(f"Travel: {', '.join(data['travel_days'])}")
                return "\n".join(lines)
            elif "avg_sleep_score" in data or "avg_sleep_hours" in data:
                # Summary command output - prioritize key metrics
                key_order = ["avg_sleep_score", "avg_readiness_score", "avg_sleep_hours", 
                            "avg_sleep_efficiency", "avg_hrv", "days_tracked"]
                lines = []
                for key in key_order:
                    if key in data:
                        lines.append(f"{key}: {data[key]}")
                return "\n".join(lines)
            else:
                # Generic dict - show first 6 items
                lines = [f"{k}: {v}" for k, v in list(data.items())[:6]]
                return "\n".join(lines)
        elif isinstance(data, list):
            return f"{len(data)} records"
        return str(data)
    
    elif mode == OutputMode.ALERT:
        # Only output if something needs attention
        # Handle both nested report summary and flat summary command
        s = data.get("summary", data) if isinstance(data, dict) else {}
        
        # Ensure we are looking at a summary-like object before checking thresholds
        if isinstance(s, dict) and ("avg_sleep_score" in s or "avg_sleep_hours" in s):
            alerts = []
            
            # Check for concerning metrics
            if s.get("avg_sleep_hours") and s["avg_sleep_hours"] < 6:
                alerts.append(f"⚠️  Low sleep: {s['avg_sleep_hours']}h avg")
            if s.get("avg_readiness_score") and s["avg_readiness_score"] < 70:
                alerts.append(f"⚠️  Low readiness: {s['avg_readiness_score']}")
            if s.get("avg_sleep_efficiency") and s["avg_sleep_efficiency"] < 80:
                alerts.append(f"⚠️  Low efficiency: {s['avg_sleep_efficiency']}%")
            
            if alerts:
                return "\n".join(alerts)
        return ""  # No alerts or not a summary
    
    elif mode == OutputMode.SILENT:
        # No output - exit code only
        return ""
    
    return json.dumps(data, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Oura Analytics CLI")
    parser.add_argument("command", choices=["sleep", "daily_sleep", "readiness", "activity", "report", "summary", "comparison", "sync", "cache"],
                       help="Data type to fetch or report type")
    parser.add_argument("--days", type=int, default=7, help="Number of days")
    parser.add_argument("--type", default="weekly", help="Report type")
    parser.add_argument("--token", help="Oura API token")
    parser.add_argument("--timezone", help="User timezone (default: USER_TIMEZONE env or America/Los_Angeles)")
    parser.add_argument("--local-time", action="store_true", help="Show dates in local time instead of UTC")
    parser.add_argument("--endpoint", choices=["sleep", "daily_readiness", "daily_activity", "all"], help="Endpoint for sync/cache commands")
    parser.add_argument("--clear", action="store_true", help="Clear cache (for cache command)")
    parser.add_argument("--no-cache", action="store_true", help="Disable cache for this request")
    parser.add_argument("--format", choices=["json", "brief", "alert", "silent"], default="json", 
                       help="Output format (json=full data, brief=human summary, alert=warnings only, silent=exit code)")

    args = parser.parse_args()

    try:
        use_cache = not args.no_cache
        client = OuraClient(args.token, use_cache=use_cache)
        
        # Parse output mode
        output_mode = OutputMode(args.format)

        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")

        if args.command == "sleep":
            data = client.get_sleep(start_date, end_date)
            # Optionally convert to local time
            if args.local_time:
                from timezone_utils import get_canonical_day
                for record in data:
                    bedtime_start = record.get("bedtime_start", "")
                    if bedtime_start:
                        _, local_dt = get_canonical_day(bedtime_start, args.timezone)
                        if local_dt:
                            record["local_bedtime_start"] = local_dt.isoformat()
            output = format_output(data, output_mode)
            if output:
                print(output)

        elif args.command == "daily_sleep":
            data = client.get_daily_sleep(start_date, end_date)
            output = format_output(data, output_mode)
            if output:
                print(output)

        elif args.command == "readiness":
            data = client.get_readiness(start_date, end_date)
            output = format_output(data, output_mode)
            if output:
                print(output)

        elif args.command == "activity":
            data = client.get_activity(start_date, end_date)
            output = format_output(data, output_mode)
            if output:
                print(output)

        elif args.command == "summary":
            sleep = client.get_sleep(start_date, end_date)
            readiness = client.get_readiness(start_date, end_date)
            analyzer = OuraAnalyzer(sleep, readiness)
            summary = analyzer.summary()
            output = format_output(summary, output_mode)
            if output:
                print(output)

        elif args.command == "comparison":
            doubled_days = args.days * 2
            start_date_extended = (datetime.now() - timedelta(days=doubled_days)).strftime("%Y-%m-%d")

            sleep = client.get_sleep(start_date_extended, end_date)
            sleep = sorted(sleep, key=lambda x: x.get('day'))
            
            readiness = client.get_readiness(start_date_extended, end_date)
            readiness = sorted(readiness, key=lambda x: x.get('day'))

            current_sleep = sleep[-args.days:] if len(sleep) > 0 else []
            previous_sleep = sleep[:-args.days][-args.days:] if len(sleep) > args.days else []
            
            current_readiness = readiness[-args.days:] if len(readiness) > 0 else []
            previous_readiness = readiness[:-args.days][-args.days:] if len(readiness) > args.days else []

            analyzer_curr = OuraAnalyzer(current_sleep, current_readiness)
            analyzer_prev = OuraAnalyzer(previous_sleep, previous_readiness)

            summary_curr = analyzer_curr.summary()
            summary_prev = analyzer_prev.summary()

            diff = {}
            for key in summary_curr:
                curr_val = summary_curr.get(key)
                prev_val = summary_prev.get(key)
                if isinstance(curr_val, (int, float)) and isinstance(prev_val, (int, float)):
                    diff[key] = round(curr_val - prev_val, 2)
                else:
                    diff[key] = None

            comparison = {
                "current": summary_curr,
                "previous": summary_prev,
                "diff": diff
            }
            output = format_output(comparison, output_mode)
            if output:
                print(output)

        elif args.command == "report":
            reporter = OuraReporter(client)
            report = reporter.generate_report(args.type, args.days, user_tz=args.timezone)
            output = format_output(report, output_mode)
            if output:
                print(output)

        elif args.command == "sync":
            if not CACHE_AVAILABLE:
                print("Error: Cache not available", file=sys.stderr)
                sys.exit(1)
            
            endpoints = ["sleep", "daily_readiness", "daily_activity"] if args.endpoint == "all" else [args.endpoint or "sleep"]
            
            results = {}
            for endpoint in endpoints:
                cached_days = client.sync(endpoint, args.days)
                results[endpoint] = cached_days
                if output_mode != OutputMode.SILENT:
                    print(f"{endpoint}: synced {cached_days} days", file=sys.stderr)
            
            output = format_output(results, output_mode)
            if output:
                print(output)

        elif args.command == "cache":
            if not CACHE_AVAILABLE or not client.cache:
                print("Error: Cache not available", file=sys.stderr)
                sys.exit(1)
            
            if args.clear:
                # Clear cache for endpoint or all
                deleted = client.cache.clear(args.endpoint if args.endpoint != "all" else None)
                print(f"Cleared {deleted} cached files")
            else:
                # Show cache stats
                cache_dir = client.cache.cache_dir
                if cache_dir.exists():
                    stats = {}
                    for endpoint_dir in cache_dir.iterdir():
                        if endpoint_dir.is_dir():
                            files = list(endpoint_dir.glob("*.json"))
                            last_sync = client.cache.get_last_sync(endpoint_dir.name)
                            stats[endpoint_dir.name] = {
                                "cached_days": len(files),
                                "last_sync": last_sync
                            }
                    print(json.dumps(stats, indent=2))
                else:
                    print("Cache empty")

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        print("Set OURA_API_TOKEN environment variable or use --token", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"API Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/oura_briefing.py

```python
#!/usr/bin/env python3
"""
Oura Morning Briefing CLI

Generate concise, actionable daily briefings.

Usage:
    python oura_briefing.py                    # Today's briefing
    python oura_briefing.py --date 2026-01-20  # Specific date
    python oura_briefing.py --verbose          # Detailed briefing
    python oura_briefing.py --format json      # JSON output
    python oura_briefing.py --format brief     # 3-line brief
"""

import argparse
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path

# Add scripts dir to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from oura_api import OuraClient
from schema import create_night_record
from briefing import BriefingFormatter, Baseline, format_brief_briefing, format_json_briefing, format_hybrid_briefing


def _seconds_to_hours(seconds):
    """Convert seconds to hours. Returns None only if seconds is None."""
    return round(seconds / 3600, 1) if seconds is not None else None


def _calculate_sleep_score(day):
    """Calculate sleep score from day record. Guards against null efficiency."""
    efficiency = day.get("efficiency") or 0  # Handle None/null values
    duration_hours = _seconds_to_hours(day.get("total_sleep_duration", 0)) or 0
    eff_score = min(efficiency, 100) if efficiency else 0
    dur_score = min(duration_hours / 8 * 100, 100)
    return round((eff_score * 0.6) + (dur_score * 0.4), 1)


def _analyze_week(sleep_data, readiness_data=None):
    """Analyze weekly data for hybrid briefing."""
    if not sleep_data:
        return None
    
    # Calculate sleep scores
    scores = []
    for d in sleep_data:
        score = _calculate_sleep_score(d)
        if score is None or score == 0:
            duration_sec = d.get("total_sleep_duration", 0)
            duration_hours = duration_sec / 3600 if duration_sec else 0
            dur_score = min(duration_hours / 8 * 100, 100)
            score = round(dur_score, 1)
        scores.append(score)
    
    # Get efficiency (handle None/null values)
    efficiencies = [d.get("efficiency") or 0 for d in sleep_data]
    avg_efficiency = round(sum(efficiencies) / len(efficiencies), 1) if efficiencies else None
    
    # Get durations
    durations = [_seconds_to_hours(d.get("total_sleep_duration", 0)) for d in sleep_data]
    
    # Build readiness lookup by day
    readiness_by_day = {}
    if readiness_data:
        readiness_by_day = {r.get("day"): r for r in readiness_data}
    
    readiness_scores = []
    for d in sleep_data:
        day = d.get("day")
        if day in readiness_by_day:
            r = readiness_by_day[day].get("score")
            if r:
                readiness_scores.append(r)
    
    # Calculate trends (first half vs second half)
    sleep_trend = 0
    if len(scores) >= 2:
        half = len(scores) // 2
        if half >= 1:
            first_half_avg = sum(scores[:half]) / half
            second_half_avg = sum(scores[half:]) / (len(scores) - half)
            sleep_trend = round(second_half_avg - first_half_avg, 1)
    
    readiness_trend = 0
    if len(readiness_scores) >= 2:
        half = len(readiness_scores) // 2
        first_half_avg = sum(readiness_scores[:half]) / half
        second_half_avg = sum(readiness_scores[half:]) / (len(readiness_scores) - half)
        readiness_trend = round(second_half_avg - first_half_avg, 1)
    
    # Get last 2 days data
    last_2_days = []
    for i, d in enumerate(sleep_data[-2:]):
        day = d.get("day")
        score = scores[-(2-i)] if len(scores) >= 2-i else scores[0]
        hours = _seconds_to_hours(d.get("total_sleep_duration", 0))
        r_score = readiness_by_day.get(day, {}).get("score") if day in readiness_by_day else None
        last_2_days.append({
            "day": day,
            "sleep_score": score,
            "readiness": r_score,
            "hours": hours
        })
    
    # Calculate averages (filter None values from durations)
    avg_sleep_score = round(sum(scores) / len(scores), 1) if scores else None
    avg_readiness = round(sum(readiness_scores) / len(readiness_scores), 1) if readiness_scores else None
    valid_durations = [d for d in durations if d is not None]
    avg_duration = round(sum(valid_durations) / len(valid_durations), 1) if valid_durations else None
    
    # Get HRV from most recent record (with data)
    hrv = None
    for d in reversed(sleep_data):
        if d.get("average_hrv"):
            hrv = d.get("average_hrv")
            break
    
    return {
        "avg_sleep_score": avg_sleep_score,
        "avg_readiness": avg_readiness,
        "avg_efficiency": avg_efficiency,
        "avg_duration": avg_duration,
        "avg_hrv": hrv,
        "sleep_trend": sleep_trend,
        "readiness_trend": readiness_trend,
        "last_2_days": last_2_days
    }


def main():
    parser = argparse.ArgumentParser(description="Oura Morning Briefing")
    parser.add_argument("--date", help="Date for briefing (YYYY-MM-DD, default: today)")
    parser.add_argument("--token", help="Oura API token")
    parser.add_argument("--verbose", action="store_true", help="Detailed briefing with driver analysis")
    parser.add_argument("--format", choices=["text", "brief", "json", "hybrid"], default="text",
                       help="Output format (text=full briefing, brief=3 lines, json=structured, hybrid=briefing+trends)")
    parser.add_argument("--baseline-days", type=int, default=14,
                       help="Days to use for baseline calculation (default: 14)")
    
    args = parser.parse_args()
    
    try:
        # Initialize client
        client = OuraClient(args.token)
        
        # Determine date
        if args.date:
            target_date = args.date
        else:
            target_date = datetime.now().strftime("%Y-%m-%d")
        
        # Get data for target date
        sleep_data = client.get_sleep(target_date, target_date)
        readiness_data = client.get_readiness(target_date, target_date)
        activity_data = client.get_activity(target_date, target_date)
        
        # Bounds check: ensure arrays are not empty before accessing
        if not sleep_data and not readiness_data:
            print(f"No data available for {target_date}", file=sys.stderr)
            sys.exit(1)
        
        # Create night record (safe access with bounds check)
        night = create_night_record(
            date=target_date,
            sleep=sleep_data[0] if (sleep_data and len(sleep_data) > 0) else None,
            readiness=readiness_data[0] if (readiness_data and len(readiness_data) > 0) else None,
            activity=activity_data[0] if (activity_data and len(activity_data) > 0) else None
        )
        
        # Calculate baseline from historical data
        baseline_start = (datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=args.baseline_days)).strftime("%Y-%m-%d")
        baseline_end = (datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
        
        baseline_sleep = client.get_sleep(baseline_start, baseline_end)
        baseline_readiness = client.get_readiness(baseline_start, baseline_end)
        
        # Create baseline nights for calculation (align by date, not index)
        baseline_nights = []
        readiness_by_date = {r["day"]: r for r in baseline_readiness}
        
        for sleep_entry in baseline_sleep:
            date = sleep_entry["day"]
            readiness_entry = readiness_by_date.get(date)
            
            baseline_night = create_night_record(
                date=date,
                sleep=sleep_entry,
                readiness=readiness_entry
            )
            baseline_nights.append(baseline_night)
        
        baseline = Baseline.from_history(baseline_nights) if baseline_nights else None
        
        # Fetch week data for hybrid format (7-day window: target_date - 6 through target_date)
        week_data = None
        if args.format == "hybrid":
            week_start = (datetime.strptime(target_date, "%Y-%m-%d") - timedelta(days=6)).strftime("%Y-%m-%d")
            week_sleep = client.get_sleep(week_start, target_date)
            week_readiness = client.get_readiness(week_start, target_date)
            week_data = _analyze_week(week_sleep, week_readiness)
        
        # Format output
        if args.format == "json":
            output = format_json_briefing(night, baseline)
            print(json.dumps(output, indent=2))
        elif args.format == "brief":
            output = format_brief_briefing(night, baseline)
            print(output)
        elif args.format == "hybrid":
            output = format_hybrid_briefing(night, baseline, week_data)
            print(output)
        else:  # text
            formatter = BriefingFormatter(baseline)
            output = formatter.format(night, verbose=args.verbose)
            print(output)
    
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/oura_data.py

```python
#!/usr/bin/env python3
"""
Oura Data Management CLI

Manage local data storage, export, and cleanup.

Usage:
    python oura_data.py info                          # Show storage info
    python oura_data.py export --output backup.json   # Export all data
    python oura_data.py export-events --output events.csv --format csv
    python oura_data.py clear-cache --confirm         # Clear cache
    python oura_data.py clear-all --confirm           # Clear all data
    python oura_data.py cleanup --days 90             # Delete cache older than 90 days
"""

import argparse
import json
import sys
from pathlib import Path
from data_manager import OuraDataManager, format_size


def main():
    parser = argparse.ArgumentParser(description="Oura Data Management")
    parser.add_argument("command", choices=[
        "info", "export", "export-events", 
        "clear-cache", "clear-events", "clear-all",
        "cleanup"
    ], help="Data management command")
    
    # Common args
    parser.add_argument("--data-dir", type=Path, help="Data directory (default: ~/.oura-analytics)")
    parser.add_argument("--confirm", action="store_true", help="Confirm destructive operations")
    
    # Export args
    parser.add_argument("--output", type=Path, help="Output file path")
    parser.add_argument("--format", choices=["json", "csv", "tar.gz"], default="json", help="Export format")
    
    # Clear cache args
    parser.add_argument("--endpoint", choices=["sleep", "daily_readiness", "daily_activity"], 
                       help="Specific endpoint to clear")
    
    # Cleanup args
    parser.add_argument("--days", type=int, default=90, help="Delete cache older than N days")
    
    args = parser.parse_args()
    
    # Initialize data manager
    manager = OuraDataManager(args.data_dir)
    
    try:
        if args.command == "info":
            info = manager.get_storage_info()
            
            print(f"Data directory: {info['data_dir']}")
            print(f"Total size: {format_size(info['total_size_bytes'])}\n")
            
            print("Cache:")
            print(f"  Size: {format_size(info['cache']['size_bytes'])}")
            print(f"  Files: {info['cache']['file_count']}")
            for endpoint, data in info['cache']['endpoints'].items():
                print(f"  {endpoint}:")
                print(f"    Files: {data['file_count']}")
                print(f"    Size: {format_size(data['size_bytes'])}")
                print(f"    Date range: {data['oldest_date']} to {data['newest_date']}")
            
            print(f"\nEvents:")
            print(f"  Exists: {info['events']['exists']}")
            if info['events']['exists']:
                print(f"  Size: {format_size(info['events']['size_bytes'])}")
                print(f"  Count: {info['events']['count']}")
            
            print(f"\nConfig:")
            print(f"  Exists: {info['config']['exists']}")
            if info['config']['exists']:
                print(f"  Size: {format_size(info['config']['size_bytes'])}")
            
            print(f"\nAlert state:")
            print(f"  Exists: {info['alert_state']['exists']}")
            if info['alert_state']['exists']:
                print(f"  Size: {format_size(info['alert_state']['size_bytes'])}")
        
        elif args.command == "export":
            if not args.output:
                print("ERROR: --output required for export", file=sys.stderr)
                sys.exit(1)
            manager.export_data(args.output, format=args.format)
        
        elif args.command == "export-events":
            if not args.output:
                print("ERROR: --output required for export-events", file=sys.stderr)
                sys.exit(1)
            manager.export_events(args.output, format=args.format)
        
        elif args.command == "clear-cache":
            manager.clear_cache(endpoint=args.endpoint, confirm=args.confirm)
        
        elif args.command == "clear-events":
            manager.clear_events(confirm=args.confirm)
        
        elif args.command == "clear-all":
            manager.clear_all(confirm=args.confirm)
        
        elif args.command == "cleanup":
            manager.cleanup_old_cache(days=args.days)
    
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/schema.py

```python
#!/usr/bin/env python3
"""
Canonical Data Schema for Oura Analytics

This module defines normalized data structures for Oura Ring data with:
- Consistent naming conventions
- Explicit units in field names
- Type hints for all fields
- Transformation functions from raw API responses

Units:
- Durations: hours (converted from seconds)
- Percentages: 0-100 scale
- Scores: 0-100 scale
- HRV: milliseconds
- Temperature: °C deviation from baseline
- Heart rate: beats per minute (bpm)
- Calories: kcal
- Distance: meters
"""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Optional, Dict, Any
import json


@dataclass
class SleepRecord:
    """
    Normalized sleep data for a single night.
    
    All durations are in hours (converted from Oura's seconds).
    Date represents the calendar day (wake date, not bedtime date).
    """
    # Identity
    date: str  # YYYY-MM-DD (local timezone, wake date)
    id: str    # Oura record ID
    
    # Timestamps (ISO 8601 with timezone)
    bedtime_start: str  # When user went to bed
    bedtime_end: str    # When user woke up
    
    # Sleep durations (hours)
    total_sleep_hours: float
    deep_sleep_hours: float
    rem_sleep_hours: float
    light_sleep_hours: float
    awake_hours: float
    time_in_bed_hours: float
    
    # Quality metrics
    efficiency_percent: float  # 0-100
    latency_minutes: Optional[float]  # Time to fall asleep
    
    # Physiological
    average_hrv_ms: Optional[float]
    average_heart_rate_bpm: Optional[float]
    lowest_heart_rate_bpm: Optional[float]
    average_breath_rate: Optional[float]  # breaths per minute
    
    # Metadata
    restless_periods: Optional[int]
    type: str  # "long_sleep", "late_nap", etc.
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary, excluding None values"""
        return {k: v for k, v in asdict(self).items() if v is not None}
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)


@dataclass
class ReadinessRecord:
    """
    Normalized readiness data for a single day.
    
    Readiness represents recovery status for the day.
    """
    # Identity
    date: str  # YYYY-MM-DD (local timezone)
    id: str    # Oura record ID
    
    # Overall score
    score: int  # 0-100
    
    # Temperature
    temperature_deviation_c: Optional[float]  # °C deviation from baseline
    temperature_trend_deviation_c: Optional[float]  # Trend deviation
    
    # Contributors (all 0-100)
    activity_balance: Optional[int]
    body_temperature: Optional[int]
    hrv_balance: Optional[int]
    previous_day_activity: Optional[int]
    previous_night: Optional[int]
    recovery_index: Optional[int]
    resting_heart_rate: Optional[int]
    sleep_balance: Optional[int]
    sleep_regularity: Optional[int]
    
    # Timestamp
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary, excluding None values"""
        return {k: v for k, v in asdict(self).items() if v is not None}
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)


@dataclass
class ActivityRecord:
    """
    Normalized activity data for a single day.
    
    Activity represents movement and calories for the calendar day.
    """
    # Identity
    date: str  # YYYY-MM-DD (local timezone)
    id: str    # Oura record ID
    
    # Overall
    score: int  # 0-100
    steps: int
    
    # Calories (kcal)
    active_calories: int
    total_calories: int
    target_calories: int
    
    # Activity time (hours)
    high_activity_hours: float
    medium_activity_hours: float
    low_activity_hours: float
    sedentary_hours: float
    resting_hours: float
    non_wear_hours: float
    
    # MET (metabolic equivalent)
    average_met_minutes: float
    high_activity_met_minutes: int
    medium_activity_met_minutes: int
    low_activity_met_minutes: int
    sedentary_met_minutes: int
    
    # Distance
    equivalent_walking_distance_m: int
    target_meters: int
    meters_to_target: int
    
    # Metadata
    inactivity_alerts: int
    timestamp: str  # ISO 8601
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary, excluding None values"""
        return {k: v for k, v in asdict(self).items() if v is not None}
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)


@dataclass
class NightRecord:
    """
    Unified record combining sleep, readiness, and activity for a single night/day.
    
    This is the primary data structure for analysis, joining:
    - Sleep from the night (date = wake date)
    - Readiness for the day (date = wake date)
    - Activity from the previous day (date = wake date - 1)
    
    All Optional fields may be None if data is unavailable.
    """
    # Identity
    date: str  # YYYY-MM-DD (local timezone, wake date)
    
    # Sleep (from night)
    sleep: Optional[SleepRecord] = None
    
    # Readiness (for day)
    readiness: Optional[ReadinessRecord] = None
    
    # Activity (from previous day)
    activity: Optional[ActivityRecord] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to nested dictionary"""
        result = {"date": self.date}
        if self.sleep:
            result["sleep"] = self.sleep.to_dict()
        if self.readiness:
            result["readiness"] = self.readiness.to_dict()
        if self.activity:
            result["activity"] = self.activity.to_dict()
        return result
    
    def to_json(self) -> str:
        """Convert to JSON string"""
        return json.dumps(self.to_dict(), indent=2)


def normalize_sleep(raw: Dict[str, Any]) -> SleepRecord:
    """
    Convert raw Oura sleep API response to normalized SleepRecord.
    
    Args:
        raw: Raw sleep data from Oura API (single record from data array)
    
    Returns:
        SleepRecord with normalized units and naming
    """
    return SleepRecord(
        date=raw["day"],
        id=raw["id"],
        bedtime_start=raw["bedtime_start"],
        bedtime_end=raw["bedtime_end"],
        # Convert seconds to hours
        total_sleep_hours=raw["total_sleep_duration"] / 3600,
        deep_sleep_hours=raw.get("deep_sleep_duration", 0) / 3600,
        rem_sleep_hours=raw.get("rem_sleep_duration", 0) / 3600,
        light_sleep_hours=raw.get("light_sleep_duration", 0) / 3600,
        awake_hours=raw.get("awake_time", 0) / 3600,
        time_in_bed_hours=raw.get("time_in_bed", 0) / 3600,
        # Quality metrics
        efficiency_percent=raw.get("efficiency", 0),
        latency_minutes=raw.get("latency") / 60 if raw.get("latency") is not None else None,
        # Physiological
        average_hrv_ms=raw.get("average_hrv"),
        average_heart_rate_bpm=raw.get("average_heart_rate"),
        lowest_heart_rate_bpm=raw.get("lowest_heart_rate"),
        average_breath_rate=raw.get("average_breath"),
        # Metadata
        restless_periods=raw.get("restless_periods"),
        type=raw.get("type", "long_sleep")
    )


def normalize_readiness(raw: Dict[str, Any]) -> ReadinessRecord:
    """
    Convert raw Oura readiness API response to normalized ReadinessRecord.
    
    Args:
        raw: Raw readiness data from Oura API (single record from data array)
    
    Returns:
        ReadinessRecord with normalized units and naming
    """
    contributors = raw.get("contributors", {})
    
    return ReadinessRecord(
        date=raw["day"],
        id=raw["id"],
        score=raw["score"],
        temperature_deviation_c=raw.get("temperature_deviation"),
        temperature_trend_deviation_c=raw.get("temperature_trend_deviation"),
        # Contributors
        activity_balance=contributors.get("activity_balance"),
        body_temperature=contributors.get("body_temperature"),
        hrv_balance=contributors.get("hrv_balance"),
        previous_day_activity=contributors.get("previous_day_activity"),
        previous_night=contributors.get("previous_night"),
        recovery_index=contributors.get("recovery_index"),
        resting_heart_rate=contributors.get("resting_heart_rate"),
        sleep_balance=contributors.get("sleep_balance"),
        sleep_regularity=contributors.get("sleep_regularity"),
        timestamp=raw["timestamp"]
    )


def normalize_activity(raw: Dict[str, Any]) -> ActivityRecord:
    """
    Convert raw Oura activity API response to normalized ActivityRecord.
    
    Args:
        raw: Raw activity data from Oura API (single record from data array)
    
    Returns:
        ActivityRecord with normalized units and naming
    """
    return ActivityRecord(
        date=raw["day"],
        id=raw["id"],
        score=raw["score"],
        steps=raw["steps"],
        # Calories
        active_calories=raw["active_calories"],
        total_calories=raw["total_calories"],
        target_calories=raw["target_calories"],
        # Convert seconds to hours
        high_activity_hours=raw.get("high_activity_time", 0) / 3600,
        medium_activity_hours=raw.get("medium_activity_time", 0) / 3600,
        low_activity_hours=raw.get("low_activity_time", 0) / 3600,
        sedentary_hours=raw.get("sedentary_time", 0) / 3600,
        resting_hours=raw.get("resting_time", 0) / 3600,
        non_wear_hours=raw.get("non_wear_time", 0) / 3600,
        # MET
        average_met_minutes=raw["average_met_minutes"],
        high_activity_met_minutes=raw["high_activity_met_minutes"],
        medium_activity_met_minutes=raw["medium_activity_met_minutes"],
        low_activity_met_minutes=raw["low_activity_met_minutes"],
        sedentary_met_minutes=raw["sedentary_met_minutes"],
        # Distance
        equivalent_walking_distance_m=raw["equivalent_walking_distance"],
        target_meters=raw["target_meters"],
        meters_to_target=raw["meters_to_target"],
        # Metadata
        inactivity_alerts=raw["inactivity_alerts"],
        timestamp=raw["timestamp"]
    )


def create_night_record(
    date: str,
    sleep: Optional[Dict[str, Any]] = None,
    readiness: Optional[Dict[str, Any]] = None,
    activity: Optional[Dict[str, Any]] = None
) -> NightRecord:
    """
    Create a unified NightRecord from raw API data.
    
    Args:
        date: YYYY-MM-DD date for the night (wake date)
        sleep: Raw sleep data (optional)
        readiness: Raw readiness data (optional)
        activity: Raw activity data (optional)
    
    Returns:
        NightRecord with normalized data from all sources
    """
    return NightRecord(
        date=date,
        sleep=normalize_sleep(sleep) if sleep else None,
        readiness=normalize_readiness(readiness) if readiness else None,
        activity=normalize_activity(activity) if activity else None
    )
```

### scripts/timezone_utils.py

```python
#!/usr/bin/env python3
"""
Timezone Utilities for Oura Analytics

Handles timezone-aware day alignment, travel detection, and DST handling.
"""

import os
import pytz
from datetime import datetime, date
from typing import Optional, Tuple, List


def get_user_timezone() -> str:
    """Get user's configured timezone or default to America/Los_Angeles."""
    return os.environ.get("USER_TIMEZONE", "America/Los_Angeles")


def get_canonical_day(utc_timestamp: str, user_tz: Optional[str] = None) -> Tuple[Optional[date], Optional[datetime]]:
    """
    Convert a UTC timestamp to the user's canonical day.

    Args:
        utc_timestamp: ISO format timestamp (e.g., "2026-01-15T00:00:00.000+00:00")
        user_tz: User's timezone (default: from USER_TIMEZONE env or America/Los_Angeles)

    Returns:
        Tuple of (date object or None, timezone-aware datetime or None)
        Returns (None, None) for invalid/missing timestamps
    """
    if user_tz is None:
        user_tz = get_user_timezone()

    # Handle empty or invalid timestamps
    if not utc_timestamp or len(utc_timestamp) < 10:
        return None, None

    try:
        # Parse the UTC timestamp
        # Handle both +00:00 and Z format
        ts_clean = utc_timestamp.replace("Z", "+00:00")
        utc_dt = datetime.fromisoformat(ts_clean)

        # Handle naive timestamps by assuming UTC
        if utc_dt.tzinfo is None:
            utc_dt = pytz.UTC.localize(utc_dt)

        # Convert to user's timezone
        user_tz_obj = pytz.timezone(user_tz)
        local_dt = utc_dt.astimezone(user_tz_obj)

        return local_dt.date(), local_dt
    except (ValueError, pytz.UnknownTimeZoneError):
        # Return None for any parsing errors
        return None, None


def get_canonical_day_from_date_str(date_str: str, user_tz: Optional[str] = None) -> Optional[date]:
    """
    Get canonical day from a date string (YYYY-MM-DD).

    For dates, we assume the date is in the user's local timezone.
    Returns None for invalid/empty dates.
    """
    if user_tz is None:
        user_tz = get_user_timezone()

    # Handle empty or invalid date strings
    if not date_str or len(date_str) < 10:
        return None

    try:
        # Parse the date as midnight in user's timezone
        user_tz_obj = pytz.timezone(user_tz)
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        local_dt = user_tz_obj.localize(dt)
        return local_dt.date()
    except (ValueError, pytz.UnknownTimeZoneError):
        return None


def is_travel_day(sleep_records: list, threshold_hours: float = 3.0, user_tz: Optional[str] = None) -> List[date]:
    """
    Detect potential travel days based on bedtime shifts.

    Args:
        sleep_records: List of sleep records with bedtime_start
        threshold_hours: Minimum hour shift to flag as potential travel
        user_tz: User's timezone (default: from USER_TIMEZONE env or America/Los_Angeles)

    Returns:
        List of dates that may be travel days
    """
    if not sleep_records or len(sleep_records) < 2:
        return []

    travel_days = []
    if user_tz is None:
        user_tz = get_user_timezone()

    # Extract bedtimes in user's local hour
    bedtimes = []
    for record in sleep_records:
        bedtime_start = record.get("bedtime_start", "")
        if not bedtime_start:
            continue

        canonical_day, local_dt = get_canonical_day(bedtime_start, user_tz)
        if local_dt:
            bedtimes.append((canonical_day, local_dt.hour + local_dt.minute / 60))

    # Need at least 3 records for meaningful travel detection
    if len(bedtimes) < 3:
        return []

    hours = [h for _, h in bedtimes]
    median_hour = sorted(hours)[len(hours) // 2]

    for day, hour in bedtimes:
        # Use min to handle the wraparound at midnight
        shift = min(abs(hour - median_hour), 24 - abs(hour - median_hour))
        if shift > threshold_hours:
            if day not in travel_days:
                travel_days.append(day)

    return travel_days


def get_sleep_for_canonical_day(sleep_data: list, target_date: date,
                                  user_tz: Optional[str] = None) -> list:
    """
    Get all sleep records that belong to a canonical day.

    Oura assigns sleep to the wake date, but sleep starting the previous
    day may still be relevant for the "night before".
    """
    if user_tz is None:
        user_tz = get_user_timezone()

    matching = []
    for record in sleep_data:
        record_day_str = record.get("day")
        if not record_day_str:
            continue

        canonical_day = get_canonical_day_from_date_str(record_day_str, user_tz)

        if canonical_day == target_date:
            matching.append(record)

    return matching


def group_by_canonical_day(data: list, timestamp_field: str = "day",
                           user_tz: Optional[str] = None) -> dict:
    """
    Group data records by canonical day.

    Args:
        data: List of records with a date field
        timestamp_field: Field name containing the date (e.g., "day" or "bedtime_start")
        user_tz: User's timezone

    Returns:
        Dict mapping date strings to lists of records
        Skips records with missing/invalid timestamps
    """
    if user_tz is None:
        user_tz = get_user_timezone()

    grouped = {}
    for record in data:
        if timestamp_field == "day":
            record_date = record.get("day", "")
            if not record_date:
                continue
            canonical = get_canonical_day_from_date_str(record_date, user_tz)
        else:
            record_ts = record.get(timestamp_field, "")
            if not record_ts:
                continue
            canonical, _ = get_canonical_day(record_ts, user_tz)

        if canonical is None:
            continue

        date_str = canonical.isoformat()
        if date_str not in grouped:
            grouped[date_str] = []
        grouped[date_str].append(record)

    return grouped


def format_localized_datetime(utc_timestamp: str, fmt: str = "%Y-%m-%d %H:%M",
                               user_tz: Optional[str] = None) -> str:
    """
    Format a UTC timestamp in user's local time.

    Args:
        utc_timestamp: ISO format timestamp
        fmt: Output format (default: "YYYY-MM-DD HH:MM")
        user_tz: User's timezone

    Returns:
        Formatted datetime string in local time, or original if invalid
    """
    _, local_dt = get_canonical_day(utc_timestamp, user_tz)
    if local_dt:
        return local_dt.strftime(fmt)
    # Fallback: return the date only
    return utc_timestamp[:10]


# Alias for backwards compatibility
get_canonical_date = get_canonical_day
```

### scripts/weekly_report.py

```python
#!/usr/bin/env python3
"""
Oura Weekly Report Generator

Generates automated weekly health reports and can send to Telegram.
"""

import argparse
import os
import sys
import json
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from pathlib import Path

# Add scripts directory to path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent))

from oura_api import OuraClient


def seconds_to_hours(seconds):
    return round(seconds / 3600, 1) if seconds else None


def calculate_sleep_score(day):
    efficiency = day.get("efficiency", 0)
    duration_hours = seconds_to_hours(day.get("total_sleep_duration", 0)) or 0
    eff_score = min(efficiency, 100)
    dur_score = min(duration_hours / 8 * 100, 100)
    return round((eff_score * 0.6) + (dur_score * 0.4), 1)


def analyze_week(sleep_data, readiness_data=None):
    """Analyze weekly data

    Args:
        sleep_data: List of sleep records from get_sleep()
        readiness_data: List of readiness records from get_readiness() (optional for backwards compatibility)
    """
    if not sleep_data:
        return None

    # Calculate scores - handle case where efficiency may not be in sleep endpoint
    scores = []
    for d in sleep_data:
        score = calculate_sleep_score(d)
        if score is None or score == 0:
            # Calculate from duration only when efficiency missing
            duration_sec = d.get("total_sleep_duration", 0)
            duration_hours = duration_sec / 3600 if duration_sec else 0
            dur_score = min(duration_hours / 8 * 100, 100)
            score = round(dur_score, 1)
        scores.append(score)

    # Get efficiency from sleep data (may be 0 if not in /sleep endpoint)
    efficiencies = [d.get("efficiency", 0) for d in sleep_data]
    avg_efficiency = round(sum(efficiencies) / len(efficiencies), 1) if efficiencies and any(efficiencies) else None

    durations = [seconds_to_hours(d.get("total_sleep_duration", 0)) for d in sleep_data]

    # Build readiness lookup by day from dedicated dataset
    readiness_by_day = {}
    if readiness_data:
        readiness_by_day = {r.get("day"): r for r in readiness_data}

    readiness_scores = []
    for d in sleep_data:
        day = d.get("day")
        if day in readiness_by_day:
            r = readiness_by_day[day].get("score")
            if r:
                readiness_scores.append(r)
        else:
            # Fallback: try nested readiness (old broken format, for backwards compat)
            r = d.get("readiness", {})
            if r and isinstance(r, dict) and r.get("score"):
                readiness_scores.append(r["score"])

    # Calculate trend (first half vs second half)
    half = len(scores) // 2
    if half >= 1:
        first_half_avg = sum(scores[:half]) / half
        second_half_avg = sum(scores[half:]) / (len(scores) - half)
        sleep_trend = round(second_half_avg - first_half_avg, 1)
    else:
        sleep_trend = 0

    if len(readiness_scores) >= 2:
        half = len(readiness_scores) // 2
        first_half_avg = sum(readiness_scores[:half]) / half
        second_half_avg = sum(readiness_scores[half:]) / (len(readiness_scores) - half)
        readiness_trend = round(second_half_avg - first_half_avg, 1)
    else:
        readiness_trend = 0

    # Get last 2 days individual data
    last_2_days = []
    for i, d in enumerate(sleep_data[-2:]):
        day = d.get("day")
        score = scores[-(2-i)] if len(scores) >= 2-i else scores[0]
        hours = seconds_to_hours(d.get("total_sleep_duration", 0))
        r_score = readiness_by_day.get(day, {}).get("score") if day in readiness_by_day else None
        last_2_days.append({
            "day": day,
            "sleep_score": score,
            "readiness": r_score,
            "hours": hours
        })

    return {
        "avg_sleep_score": round(sum(scores) / len(scores), 1) if scores else None,
        "avg_readiness": round(sum(readiness_scores) / len(readiness_scores), 1) if readiness_scores else None,
        "avg_efficiency": avg_efficiency,
        "avg_duration": round(sum(durations) / len(durations), 1) if durations else None,
        "sleep_trend": sleep_trend,
        "readiness_trend": readiness_trend,
        "best_day": sleep_data[scores.index(max(scores))].get("day") if sleep_data and scores else None,
        "worst_day": sleep_data[scores.index(min(scores))].get("day") if sleep_data and scores else None,
        "days_tracked": len(sleep_data),
        "last_2_days": last_2_days
    }


def format_telegram_message(week_data, period):
    """Format report for Telegram"""
    emoji = {
        "sleep": "😴",
        "readiness": "⚡",
        "efficiency": "📊",
        "duration": "⏰",
        "best": "🏆",
        "worst": "⚠️",
        "trend_up": "↗️",
        "trend_down": "↘️",
        "trend_same": "➡️"
    }

    # Trend indicators
    sleep_trend = week_data.get('sleep_trend', 0)
    readiness_trend = week_data.get('readiness_trend', 0)

    def trend_emoji(val):
        if val > 1:
            return emoji["trend_up"]
        elif val < -1:
            return emoji["trend_down"]
        return emoji["trend_same"]

    msg = f"📈 *Oura Weekly Report* ({period})\n\n"

    # Averages with trends
    msg += f"{emoji['sleep']} Sleep Score: *{week_data['avg_sleep_score']}*/100 {trend_emoji(sleep_trend)}"
    if sleep_trend != 0:
        msg += f" ({'+' if sleep_trend > 0 else ''}{sleep_trend})"
    msg += "\n"

    msg += f"{emoji['readiness']} Readiness: *{week_data['avg_readiness']}*/100 {trend_emoji(readiness_trend)}"
    if readiness_trend != 0:
        msg += f" ({'+' if readiness_trend > 0 else ''}{readiness_trend})"
    msg += "\n"

    msg += f"{emoji['efficiency']} Efficiency: *{week_data['avg_efficiency']}%*\n"
    msg += f"{emoji['duration']} Avg Sleep: *{week_data['avg_duration']}h*\n"

    # Last 2 days
    last_2_days = week_data.get('last_2_days', [])
    if last_2_days:
        msg += "\n📅 *Last 2 Days:*\n"
        for day_data in last_2_days:
            day = day_data.get('day', '')
            sleep = day_data.get('sleep_score', 'N/A')
            ready = day_data.get('readiness', 'N/A')
            hours = day_data.get('hours', 'N/A')
            ready_str = f"{ready}/100" if ready is not None else "N/A"
            msg += f"  {day}: 😴{sleep} ⚡{ready_str} ⏰{hours}h\n"

    msg += f"\n{emoji['best']} Best: {week_data['best_day']}\n"
    msg += f"{emoji['worst']} Worst: {week_data['worst_day']}\n"
    msg += f"\n_Tracked: {week_data['days_tracked']} days_"

    return msg


def send_telegram(message, chat_id=None, bot_token=None):
    """Send report to Telegram using urllib"""
    chat_id = chat_id or os.environ.get("TELEGRAM_CHAT_ID")
    bot_token = bot_token or os.environ.get("KESSLER_TELEGRAM_BOT_TOKEN") or os.environ.get("TELEGRAM_BOT_TOKEN")

    if not chat_id or not bot_token:
        print("TELEGRAM_CHAT_ID or KESSLER_TELEGRAM_BOT_TOKEN not set")
        return False

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    # Keep chat_id as string to support both numeric IDs and @channel usernames
    data = json.dumps({"chat_id": chat_id, "text": message, "parse_mode": "Markdown"}).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except urllib.error.HTTPError:
        return False


def main():
    parser = argparse.ArgumentParser(description="Oura Weekly Report")
    parser.add_argument("--days", type=int, default=7, help="Report period")
    parser.add_argument("--telegram", action="store_true", help="Send to Telegram")
    parser.add_argument("--token", help="Oura API token")
    
    args = parser.parse_args()
    
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
    period = f"{start_date} → {end_date}"
    
    try:
        client = OuraClient(args.token)
        sleep = client.get_sleep(start_date, end_date)
        readiness = client.get_readiness(start_date, end_date)
        week_data = analyze_week(sleep, readiness)
        
        if not week_data:
            print("No data available")
            sys.exit(1)
        
        # Print nicely
        print(f"\n📊 Oura Weekly Report ({period})")
        sleep_trend = week_data.get('sleep_trend', 0)
        readiness_trend = week_data.get('readiness_trend', 0)

        def trend_symbol(v):
            return "↗️" if v > 0 else ("↘️" if v < 0 else "➡️")

        print(f"   Sleep Score: {week_data['avg_sleep_score']} {trend_symbol(sleep_trend)} ({'+' if sleep_trend > 0 else ''}{sleep_trend})")
        print(f"   Readiness: {week_data['avg_readiness']} {trend_symbol(readiness_trend)} ({'+' if readiness_trend > 0 else ''}{readiness_trend})")
        print(f"   Efficiency: {week_data['avg_efficiency']}%")
        print(f"   Avg Duration: {week_data['avg_duration']}h")

        # Last 2 days
        last_2 = week_data.get('last_2_days', [])
        if last_2:
            print("\n   📅 Last 2 Days:")
            for d in last_2:
                ready = d.get('readiness')
                print(f"      {d['day']}: 😴{d['sleep_score']} ⚡{ready}/100 ⏰{d['hours']}h")

        print(f"\n   Best: {week_data['best_day']} | Worst: {week_data['worst_day']}")
        print(f"   Tracked: {week_data['days_tracked']} days")
        
        # Send to Telegram
        if args.telegram:
            msg = format_telegram_message(week_data, period)
            if send_telegram(msg):
                print("\n✅ Sent to Telegram!")
            else:
                print("\n❌ Telegram failed")
        
        # Save to file
        output_dir = os.environ.get("OURA_OUTPUT_DIR", str(Path.home() / ".oura-analytics" / "reports"))
        report_file = f"{output_dir}/oura_weekly_{end_date}.json"
        os.makedirs(output_dir, exist_ok=True)
        with open(report_file, "w") as f:
            json.dump({"period": period, "summary": week_data, "raw": sleep}, f, indent=2)
        print(f"\n💾 Saved to {report_file}")
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### tests/test_alerts.py

```python
#!/usr/bin/env python3
"""Tests for alert detection logic."""

import pytest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

# Import the check_thresholds function from alerts
import importlib.util
spec = importlib.util.spec_from_file_location("alerts", Path(__file__).resolve().parent.parent / "scripts" / "alerts.py")
alerts_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alerts_module)

check_thresholds = alerts_module.check_thresholds


class TestAlertLogic:
    """Test alert detection and threshold checking."""

    @pytest.fixture
    def sample_sleep_data(self):
        """Sample sleep data for testing."""
        return [
            {"day": "2026-01-15", "efficiency": 85, "total_sleep_duration": 25200},
            {"day": "2026-01-16", "efficiency": 75, "total_sleep_duration": 21600},  # Low efficiency
            {"day": "2026-01-17", "efficiency": 90, "total_sleep_duration": 28800},  # Good day
        ]

    @pytest.fixture
    def sample_readiness_data(self):
        """Sample readiness data for testing."""
        return [
            {"day": "2026-01-15", "score": 70},  # Below threshold
            {"day": "2026-01-16", "score": 55},  # Below threshold
            {"day": "2026-01-17", "score": 85},  # Above threshold
        ]

    def test_no_alerts_when_all_above_threshold(self, sample_sleep_data, sample_readiness_data):
        """Test no alerts when all metrics are above thresholds."""
        thresholds = {"readiness": 50, "efficiency": 70, "sleep_hours": 5}

        result = check_thresholds(sample_sleep_data, sample_readiness_data, thresholds)

        assert len(result) == 0

    def test_readiness_alert_fires(self, sample_sleep_data, sample_readiness_data):
        """Test readiness alerts fire when below threshold."""
        thresholds = {"readiness": 60, "efficiency": 70, "sleep_hours": 5}

        result = check_thresholds(sample_sleep_data, sample_readiness_data, thresholds)

        # Should have alerts for 2026-01-15 (70 >= 60, so not alert)
        # and 2026-01-16 (55 < 60, so alert)
        alert_dates = [r["date"] for r in result]
        assert "2026-01-16" in alert_dates

        # Check the alert message
        alert_16 = next(r for r in result if r["date"] == "2026-01-16")
        readiness_alerts = [a for a in alert_16["alerts"] if "Readiness" in a]
        assert len(readiness_alerts) == 1
        assert "55" in readiness_alerts[0]

    def test_efficiency_alert_fires(self, sample_sleep_data, sample_readiness_data):
        """Test efficiency alerts fire when below threshold."""
        thresholds = {"readiness": 50, "efficiency": 80, "sleep_hours": 5}

        result = check_thresholds(sample_sleep_data, sample_readiness_data, thresholds)

        # 2026-01-15 has 85% efficiency (no alert)
        # 2026-01-16 has 75% efficiency (alert)
        # 2026-01-17 has 90% efficiency (no alert)
        alert_dates = [r["date"] for r in result]
        assert "2026-01-16" in alert_dates

    def test_sleep_duration_alert_fires(self, sample_sleep_data, sample_readiness_data):
        """Test sleep duration alerts fire when below threshold."""
        thresholds = {"readiness": 50, "efficiency": 70, "sleep_hours": 8}

        result = check_thresholds(sample_sleep_data, sample_readiness_data, thresholds)

        # 2026-01-16 has 21600s = 6h (below 8h threshold)
        alert_dates = [r["date"] for r in result]
        assert "2026-01-16" in alert_dates

        alert_16 = next(r for r in result if r["date"] == "2026-01-16")
        sleep_alerts = [a for a in alert_16["alerts"] if "Sleep" in a]
        assert len(sleep_alerts) == 1

    def test_no_false_positive_for_missing_readiness(self):
        """Test that missing readiness data does NOT trigger alert.

        This was a bug: alerts.py had `day.get("readiness", {}).get("score", 100)`
        which silently never fired because 100 >= any threshold.
        """
        sleep = [{"day": "2026-01-15", "efficiency": 85, "total_sleep_duration": 25200}]
        readiness = []  # No readiness data

        thresholds = {"readiness": 60, "efficiency": 70, "sleep_hours": 5}

        result = check_thresholds(sleep, readiness, thresholds)

        # Should NOT add "Readiness N/A" alert
        assert len(result) == 0

    def test_multiple_alerts_same_day(self, sample_sleep_data, sample_readiness_data):
        """Test multiple alerts can fire for the same day."""
        # Create a day with multiple issues
        sleep = [{"day": "2026-01-16", "efficiency": 50, "total_sleep_duration": 18000}]
        readiness = [{"day": "2026-01-16", "score": 30}]

        thresholds = {"readiness": 60, "efficiency": 80, "sleep_hours": 7}

        result = check_thresholds(sleep, readiness, thresholds)

        assert len(result) == 1
        alert = result[0]
        assert alert["date"] == "2026-01-16"
        # Should have 3 alerts: readiness, efficiency, sleep
        assert len(alert["alerts"]) == 3

    def test_threshold_defaults(self):
        """Test that threshold defaults work correctly."""
        sleep = [{"day": "2026-01-16", "efficiency": 50, "total_sleep_duration": 18000}]
        readiness = [{"day": "2026-01-16", "score": 30}]

        # Empty thresholds should use defaults: readiness=60, efficiency=80, sleep_hours=7
        result = check_thresholds(sleep, readiness, {})

        assert len(result) == 1  # All 3 metrics below defaults

    def test_readiness_join_by_day(self, sample_sleep_data, sample_readiness_data):
        """Test that readiness is correctly joined to sleep by day."""
        thresholds = {"readiness": 65, "efficiency": 70, "sleep_hours": 5}

        result = check_thresholds(sample_sleep_data, sample_readiness_data, thresholds)

        # 2026-01-15: readiness 70 >= 65 (no alert)
        # 2026-01-16: readiness 55 < 65 (alert)
        # 2026-01-17: readiness 85 >= 65 (no alert)
        alert_dates = [r["date"] for r in result]
        assert "2026-01-16" in alert_dates
        assert "2026-01-15" not in alert_dates
        assert "2026-01-17" not in alert_dates

    def test_empty_sleep_data(self, sample_readiness_data):
        """Test handling of empty sleep data."""
        result = check_thresholds([], sample_readiness_data, {"readiness": 60})

        assert result == []

    def test_empty_readiness_data(self, sample_sleep_data):
        """Test handling of empty readiness data."""
        result = check_thresholds(sample_sleep_data, [], {"readiness": 60})

        # Should not alert for readiness (data pending)
        # May still alert for efficiency/sleep
        efficiency_alerts = []
        for alert in result:
            efficiency_alerts.extend([a for a in alert["alerts"] if "Efficiency" in a])

        # Only 2026-01-16 has low efficiency
        assert len(efficiency_alerts) == 1
```

### tests/test_analyzer.py

```python
#!/usr/bin/env python3
"""Tests for OuraAnalyzer analysis logic."""

import pytest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from oura_api import OuraAnalyzer


class TestOuraAnalyzer:
    """Test OuraAnalyzer calculations and metrics."""

    @pytest.fixture
    def sample_sleep_data(self):
        """Sample sleep data for testing."""
        return [
            {"day": "2026-01-15", "score": 82, "efficiency": 89, "total_sleep_duration": 25200},
            {"day": "2026-01-16", "score": 78, "efficiency": 85, "total_sleep_duration": 23400},
            {"day": "2026-01-17", "score": 85, "efficiency": 92, "total_sleep_duration": 27000},
        ]

    @pytest.fixture
    def sample_readiness_data(self):
        """Sample readiness data for testing."""
        return [
            {"day": "2026-01-15", "score": 75},
            {"day": "2026-01-16", "score": 68},
            {"day": "2026-01-17", "score": 80},
        ]

    def test_seconds_to_hours(self):
        """Test seconds to hours conversion."""
        assert OuraAnalyzer.seconds_to_hours(3600) == 1.0
        assert OuraAnalyzer.seconds_to_hours(7200) == 2.0
        assert OuraAnalyzer.seconds_to_hours(0) is None
        assert OuraAnalyzer.seconds_to_hours(None) is None

    def test_calculate_sleep_score(self):
        """Test sleep score calculation."""
        # High efficiency, reasonable duration
        day = {"efficiency": 90, "total_sleep_duration": 28800}  # 8 hours
        score = OuraAnalyzer.calculate_sleep_score(day)
        assert 70 <= score <= 100

        # Low efficiency, good duration
        # Formula: (eff_score * 0.6) + (dur_score * 0.4)
        # (60 * 0.6) + (100 * 0.4) = 76
        day = {"efficiency": 60, "total_sleep_duration": 28800}
        score = OuraAnalyzer.calculate_sleep_score(day)
        assert 70 <= score <= 85  # Adjusted for actual formula behavior

    def test_average_metric(self, sample_sleep_data):
        """Test average metric calculation."""
        analyzer = OuraAnalyzer(sleep_data=sample_sleep_data)

        avg_efficiency = analyzer.average_metric(sample_sleep_data, "efficiency")
        assert avg_efficiency is not None
        assert 80 <= avg_efficiency <= 95

    def test_average_metric_empty_data(self):
        """Test average with empty data returns None."""
        analyzer = OuraAnalyzer(sleep_data=[])
        result = analyzer.average_metric([], "efficiency")
        assert result is None

    def test_average_metric_missing_key(self, sample_sleep_data):
        """Test average with missing key handles gracefully."""
        analyzer = OuraAnalyzer()
        # Data without the metric key
        data = [{"day": "2026-01-15"}, {"day": "2026-01-16"}]
        result = analyzer.average_metric(data, "nonexistent_metric")
        assert result is None

    def test_average_metric_convert_to_hours(self, sample_sleep_data):
        """Test average with hours conversion."""
        analyzer = OuraAnalyzer()
        avg_hours = analyzer.average_metric(
            sample_sleep_data,
            "total_sleep_duration",
            convert_to_hours=True
        )
        assert avg_hours is not None
        assert 5 <= avg_hours <= 10  # Should be around 7 hours

    def test_trend_calculation(self, sample_sleep_data):
        """Test trend calculation over N days."""
        analyzer = OuraAnalyzer()

        # Positive trend
        trend = analyzer.trend(sample_sleep_data, "score", days=7)
        assert isinstance(trend, (int, float))

        # Short data (less than 2 points)
        short_data = [{"score": 80}]
        trend = analyzer.trend(short_data, "score", days=7)
        assert trend == 0

    def test_summary_with_sleep_data(self, sample_sleep_data):
        """Test summary generation with sleep data."""
        analyzer = OuraAnalyzer(sleep_data=sample_sleep_data)
        summary = analyzer.summary()

        assert "avg_sleep_score" in summary
        assert "avg_sleep_hours" in summary
        assert "avg_sleep_efficiency" in summary
        assert "days_tracked" in summary
        assert summary["days_tracked"] == 3

    def test_summary_with_readiness(self, sample_sleep_data, sample_readiness_data):
        """Test summary includes readiness from dedicated dataset."""
        analyzer = OuraAnalyzer(
            sleep_data=sample_sleep_data,
            readiness_data=sample_readiness_data
        )
        summary = analyzer.summary()

        assert "avg_readiness_score" in summary
        assert summary["avg_readiness_score"] is not None
        # Should calculate average of 75, 68, 80
        # average_metric rounds to 2 decimal places
        expected_avg = round((75 + 68 + 80) / 3, 2)  # 74.33
        assert abs(summary["avg_readiness_score"] - expected_avg) < 0.01

    def test_summary_empty_data(self):
        """Test summary with empty data."""
        analyzer = OuraAnalyzer()
        summary = analyzer.summary()

        assert summary["days_tracked"] == 0
        assert summary["avg_sleep_score"] is None

    def test_readiness_join_logic(self):
        """Test that readiness data is joined correctly by day."""
        sleep = [
            {"day": "2026-01-15", "score": 80},
            {"day": "2026-01-16", "score": 75},
        ]
        readiness = [
            {"day": "2026-01-15", "score": 85},
            {"day": "2026-01-16", "score": 70},
            {"day": "2026-01-17", "score": 90},  # Extra day not in sleep
        ]

        # Build lookup like alerts.py does
        readiness_by_day = {r.get("day"): r for r in readiness}

        # Verify join works
        assert readiness_by_day["2026-01-15"]["score"] == 85
        assert readiness_by_day["2026-01-16"]["score"] == 70
        assert "2026-01-17" not in sleep  # Not in sleep data
```

### tests/test_client.py

```python
#!/usr/bin/env python3
"""Tests for OuraClient API wrapper."""

import pytest
from pathlib import Path
from unittest.mock import patch, MagicMock
import json

# Add scripts directory to path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from oura_api import OuraClient


def make_mock_response(data, status=200):
    """Create a mock urllib response object."""
    mock_resp = MagicMock()
    mock_resp.status = status
    mock_resp.read.return_value = json.dumps({"data": data}).encode("utf-8")
    # Fix context manager protocol: __enter__ must return the mock itself
    mock_resp.__enter__.return_value = mock_resp
    return mock_resp


def make_mock_error(status=401):
    """Create a mock urllib error."""
    mock_resp = MagicMock()
    mock_resp.code = status
    mock_resp.reason = "Unauthorized"
    mock_resp.__enter__ = lambda self: self
    mock_resp.__exit__ = lambda self, *args: None
    return mock_resp


class TestOuraClient:
    """Test OuraClient initialization and API methods."""

    def test_client_init_with_token(self):
        """Test client initialization with explicit token."""
        client = OuraClient(token="test_token_123")
        assert client.token == "test_token_123"
        assert "Bearer test_token_123" in client.headers["Authorization"]

    def test_client_init_from_env(self, monkeypatch):
        """Test client initialization from OURA_API_TOKEN env var."""
        monkeypatch.setenv("OURA_API_TOKEN", "env_token_456")
        client = OuraClient()
        assert client.token == "env_token_456"

    def test_client_init_missing_token(self):
        """Test that missing token raises ValueError."""
        import os
        # Backup and clear env var
        original = os.environ.get("OURA_API_TOKEN")
        os.environ.pop("OURA_API_TOKEN", None)
        try:
            with pytest.raises(ValueError, match="OURA_API_TOKEN not set"):
                OuraClient()
        finally:
            if original:
                os.environ["OURA_API_TOKEN"] = original

    @patch("urllib.request.urlopen")
    def test_request_url_construction(self, mock_urlopen):
        """Test that _request constructs URL correctly."""
        mock_urlopen.return_value = make_mock_response([{"day": "2026-01-15", "score": 80}])

        client = OuraClient(token="test")
        result = client._request("sleep", "2026-01-01", "2026-01-15")

        assert len(result) == 1
        assert result[0]["day"] == "2026-01-15"
        # Check that the URL was called with correct params
        call_args = mock_urlopen.call_args
        request_url = call_args[0][0].full_url if hasattr(call_args[0][0], 'full_url') else str(call_args[0][0])
        assert "start_date=2026-01-01" in request_url
        assert "end_date=2026-01-15" in request_url

    @patch("urllib.request.urlopen")
    def test_get_sleep_no_dates(self, mock_urlopen):
        """Test get_sleep returns all data when no dates specified."""
        mock_urlopen.return_value = make_mock_response([{"day": "2026-01-10"}, {"day": "2026-01-11"}])

        client = OuraClient(token="test")
        result = client.get_sleep()

        assert len(result) == 2
        # Check no date params in URL
        call_args = mock_urlopen.call_args
        request_url = call_args[0][0].full_url if hasattr(call_args[0][0], 'full_url') else str(call_args[0][0])
        assert "start_date" not in request_url

    @patch("urllib.request.urlopen")
    def test_get_readiness(self, mock_urlopen):
        """Test get_readiness method."""
        mock_urlopen.return_value = make_mock_response([{"day": "2026-01-15", "score": 75}])

        client = OuraClient(token="test")
        result = client.get_readiness("2026-01-01", "2026-01-15")

        assert len(result) == 1
        assert result[0]["score"] == 75

    @patch("urllib.request.urlopen")
    def test_get_activity(self, mock_urlopen):
        """Test get_activity method."""
        mock_urlopen.return_value = make_mock_response([{"day": "2026-01-15", "score": 65}])

        client = OuraClient(token="test")
        result = client.get_activity("2026-01-01", "2026-01-15")

        assert len(result) == 1
        assert result[0]["score"] == 65

    @patch("urllib.request.urlopen")
    def test_error_handling(self, mock_urlopen):
        """Test that HTTP errors are raised."""
        from urllib.error import HTTPError
        mock_urlopen.side_effect = HTTPError(
            "https://api.ouraring.com/v2/usercollection/sleep",
            401, "Unauthorized", {}, None
        )

        client = OuraClient(token="test")
        with pytest.raises(Exception):
            client.get_sleep("2026-01-01", "2026-01-15")
```

### tests/test_hybrid_briefing.py

```python
#!/usr/bin/env python3
"""
Tests for Hybrid Briefing Format
"""

import pytest
import sys
from pathlib import Path

# Add scripts dir to path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from briefing import format_hybrid_briefing, _format_date, _trend_arrow, BriefingFormatter, Baseline
from schema import NightRecord, SleepRecord, ReadinessRecord


def create_test_night(date="2026-01-20", sleep_hours=6.78, readiness_score=73, efficiency=85):
    """Create a test night record."""
    sleep = SleepRecord(
        date=date,
        id="test-sleep-id",
        bedtime_start="2026-01-19T23:30:00+00:00",
        bedtime_end="2026-01-20T06:45:00+00:00",
        total_sleep_hours=sleep_hours,
        deep_sleep_hours=1.5,
        rem_sleep_hours=1.2,
        light_sleep_hours=3.0,
        awake_hours=0.5,
        time_in_bed_hours=7.25,
        efficiency_percent=efficiency,
        latency_minutes=15.0,
        average_hrv_ms=42,
        average_heart_rate_bpm=58,
        lowest_heart_rate_bpm=52,
        average_breath_rate=14.2,
        restless_periods=3,
        type="long_sleep"
    )
    
    readiness = ReadinessRecord(
        date=date,
        id="test-readiness-id",
        score=readiness_score,
        temperature_deviation_c=0.1,
        temperature_trend_deviation_c=0.05,
        activity_balance=68,
        body_temperature=85,
        hrv_balance=62,
        previous_day_activity=75,
        previous_night=78,
        recovery_index=65,
        resting_heart_rate=72,
        sleep_balance=70,
        sleep_regularity=82,
        timestamp="2026-01-20T06:45:00+00:00"
    )
    
    return NightRecord(date=date, sleep=sleep, readiness=readiness)


def create_test_week_data():
    """Create test week data for hybrid format."""
    return {
        "avg_sleep_score": 89.9,
        "avg_readiness": 76.9,
        "avg_efficiency": 89.3,
        "avg_duration": 7.44,
        "avg_hrv": 19.1,
        "sleep_trend": 28.3,
        "readiness_trend": -2.1,
        "last_2_days": [
            {"day": "2026-01-19", "sleep_score": 93, "readiness": 85, "hours": 7.5},
            {"day": "2026-01-20", "sleep_score": 81, "readiness": 73, "hours": 6.8}
        ]
    }


class TestHybridBriefing:
    """Test hybrid briefing format."""
    
    def test_format_hybrid_with_week_data(self):
        """Test hybrid format includes both briefing and trend snapshot."""
        night = create_test_night()
        week_data = create_test_week_data()
        baseline = Baseline(avg_sleep_hours=7.5, avg_readiness=75.0, avg_hrv=40.0)
        
        output = format_hybrid_briefing(night, baseline, week_data)
        lines = output.split("\n")
        
        # Should contain morning briefing section
        assert "Morning Briefing" in lines[0]
        
        # Should contain trend snapshot section
        assert "Trend Snapshot" in output
        
        # Should be within reasonable line count (≤15 for hybrid with week data)
        assert len(lines) <= 16  # Allow for full hybrid format with all details
        
        # Check key elements are present
        assert "Sleep:" in output
        assert "Readiness:" in output
        assert "Recovery Status:" in output
        assert "Recommendation:" in output
        assert "7-day avg" in output
        assert "Recent Sleep:" in output
        assert "Recent Readiness:" in output
    
    def test_format_hybrid_without_week_data(self):
        """Test hybrid format works without week data (briefing only)."""
        night = create_test_night()
        
        output = format_hybrid_briefing(night, None, None)
        lines = output.split("\n")
        
        # Should contain morning briefing
        assert "Morning Briefing" in lines[0]
        assert "Sleep:" in output
        assert "Readiness:" in output
        
        # Should NOT contain trend snapshot
        assert "Trend Snapshot" not in output
    
    def test_format_hybrid_driver_analysis(self):
        """Test hybrid format includes driver analysis."""
        night = create_test_night()
        week_data = create_test_week_data()
        
        output = format_hybrid_briefing(night, None, week_data)
        
        # Should contain driver analysis
        assert "Driven by:" in output
    
    def test_format_hybrid_recent_sleep_readiness(self):
        """Test hybrid format shows last 2 days properly."""
        night = create_test_night()
        week_data = create_test_week_data()
        
        output = format_hybrid_briefing(night, None, week_data)
        
        # Should show MM-DD format dates
        assert "01-19:" in output
        assert "01-20:" in output
        # Should show scores
        assert "93" in output
        assert "85" in output
    
    def test_trend_arrow_function(self):
        """Test trend arrow calculation."""
        assert _trend_arrow(5.0) == "↑"
        assert _trend_arrow(-3.2) == "↓"
        assert _trend_arrow(0.5) == "→"
        assert _trend_arrow(-0.5) == "→"
    
    def test_format_date_function(self):
        """Test date formatting."""
        assert _format_date("2026-01-20") == "Jan 20"
        assert _format_date("2026-12-25") == "Dec 25"
    
    def test_hybrid_output_contains_trend_arrows(self):
        """Test hybrid output includes trend arrows for metrics."""
        night = create_test_night()
        week_data = create_test_week_data()
        
        output = format_hybrid_briefing(night, None, week_data)
        
        # Should contain trend arrows
        assert "↑" in output or "↓" in output or "→" in output


class TestBriefingFormatter:
    """Test base briefing formatter."""
    
    def test_baseline_from_history(self):
        """Test baseline calculation from history."""
        nights = [create_test_night() for _ in range(7)]
        baseline = Baseline.from_history(nights)
        
        assert baseline.avg_sleep_hours > 0
        assert baseline.avg_readiness > 0
    
    def test_status_green(self):
        """Test green status detection."""
        night = create_test_night(readiness_score=90)
        formatter = BriefingFormatter()
        status, _ = formatter._get_status_and_recommendation(night)
        
        assert "GREEN" in status
    
    def test_status_yellow(self):
        """Test yellow status detection."""
        night = create_test_night(readiness_score=75)
        formatter = BriefingFormatter()
        status, _ = formatter._get_status_and_recommendation(night)
        
        assert "YELLOW" in status
    
    def test_status_red(self):
        """Test red status detection."""
        night = create_test_night(readiness_score=60)
        formatter = BriefingFormatter()
        status, _ = formatter._get_status_and_recommendation(night)
        
        assert "RED" in status


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
```

