---
name: garmer
description: Extract health and fitness data from Garmin Connect including activities, sleep, heart rate, stress, steps, and body composition. Use when the user asks about their Garmin data, fitness metrics, sleep analysis, or health insights.
license: MIT
compatibility: Requires Python 3.10+, pip/uv for installation. Requires Garmin Connect account credentials for authentication.
metadata:
  author: MoltBot Team
  version: "0.1.0"
  moltbot:
    emoji: "⌚"
    primaryEnv: "GARMER_TOKEN_DIR"
    requires:
      bins:
        - garmer
    install:
      - id: uv
        kind: uv
        package: garmer
        bins:
          - garmer
        label: Install garmer (uv)
      - id: pip
        kind: pip
        package: garmer
        bins:
          - garmer
        label: Install garmer (pip)
---

# Garmer - Garmin Data Extraction Skill

This skill enables extraction of health and fitness data from Garmin Connect for analysis and insights.

## Prerequisites

1. A Garmin Connect account with health data
2. The `garmer` CLI tool installed (see installation options in metadata)

## Authentication (One-Time Setup)

Before using garmer, authenticate with Garmin Connect:

```bash
garmer login
```

This will prompt for your Garmin Connect email and password. Tokens are saved to `~/.garmer/garmin_tokens` for future use.

To check authentication status:

```bash
garmer status
```

## Available Commands

### Daily Summary

Get today's health summary (steps, calories, heart rate, stress):

```bash
garmer summary
# For a specific date:
garmer summary --date 2025-01-15
# Include last night's sleep data:
garmer summary --with-sleep
garmer summary -s
# JSON output for programmatic use:
garmer summary --json
# Combine flags:
garmer summary --date 2025-01-15 --with-sleep --json
```

### Sleep Data

Get sleep analysis (duration, phases, score, HRV):

```bash
garmer sleep
# For a specific date:
garmer sleep --date 2025-01-15
```

### Activities

List recent fitness activities:

```bash
garmer activities
# Limit number of results:
garmer activities --limit 5
# Filter by specific date:
garmer activities --date 2025-01-15
# JSON output for programmatic use:
garmer activities --json
```

### Activity Detail

Get detailed information for a single activity:

```bash
# Latest activity:
garmer activity
# Specific activity by ID:
garmer activity 12345678
# Include lap data:
garmer activity --laps
# Include heart rate zone data:
garmer activity --zones
# JSON output:
garmer activity --json
# Combine flags:
garmer activity 12345678 --laps --zones --json
```

### Health Snapshot

Get comprehensive health data for a day:

```bash
garmer snapshot
# For a specific date:
garmer snapshot --date 2025-01-15
# As JSON for programmatic use:
garmer snapshot --json
```

### Export Data

Export multiple days of data to JSON:

```bash
# Last 7 days (default)
garmer export

# Custom date range
garmer export --start-date 2025-01-01 --end-date 2025-01-31 --output my_data.json

# Last N days
garmer export --days 14
```

### Utility Commands

```bash
# Update garmer to latest version (git pull):
garmer update

# Show version information:
garmer version
```

## Python API Usage

For more complex data processing, use the Python API:

```python
from garmer import GarminClient
from datetime import date, timedelta

# Use saved tokens
client = GarminClient.from_saved_tokens()

# Or login with credentials
client = GarminClient.from_credentials(email="user@example.com", password="pass")
```

### User Profile

```python
# Get user profile
profile = client.get_user_profile()
print(f"User: {profile.display_name}")

# Get registered devices
devices = client.get_user_devices()
```

### Daily Summary

```python
# Get daily summary (defaults to today)
summary = client.get_daily_summary()
print(f"Steps: {summary.total_steps}")

# Get for specific date
summary = client.get_daily_summary(date(2025, 1, 15))

# Get weekly summary
weekly = client.get_weekly_summary()
```

### Sleep Data

```python
# Get sleep data (defaults to today)
sleep = client.get_sleep()
print(f"Sleep: {sleep.total_sleep_hours:.1f} hours")

# Get last night's sleep
sleep = client.get_last_night_sleep()

# Get sleep for date range
sleep_data = client.get_sleep_range(
    start_date=date(2025, 1, 1),
    end_date=date(2025, 1, 7)
)
```

### Activities

```python
# Get recent activities
activities = client.get_recent_activities(limit=5)
for activity in activities:
    print(f"{activity.activity_name}: {activity.distance_km:.1f} km")

# Get activities with filters
activities = client.get_activities(
    start_date=date(2025, 1, 1),
    end_date=date(2025, 1, 31),
    activity_type="running",
    limit=20
)

# Get single activity by ID
activity = client.get_activity(12345678)
```

### Heart Rate

```python
# Get heart rate data for a day
hr = client.get_heart_rate()
print(f"Resting HR: {hr.resting_heart_rate} bpm")

# Get just resting heart rate
resting_hr = client.get_resting_heart_rate(date(2025, 1, 15))
```

### Stress & Body Battery

```python
# Get stress data
stress = client.get_stress()
print(f"Avg stress: {stress.avg_stress_level}")

# Get body battery data
battery = client.get_body_battery()
```

### Steps

```python
# Get detailed step data
steps = client.get_steps()
print(f"Total: {steps.total_steps}, Goal: {steps.step_goal}")

# Get just total steps
total = client.get_total_steps(date(2025, 1, 15))
```

### Body Composition

```python
# Get latest weight
weight = client.get_latest_weight()
print(f"Weight: {weight.weight_kg} kg")

# Get weight for specific date
weight = client.get_weight(date(2025, 1, 15))

# Get full body composition
body = client.get_body_composition()
```

### Hydration & Respiration

```python
# Get hydration data
hydration = client.get_hydration()
print(f"Intake: {hydration.total_intake_ml} ml")

# Get respiration data
resp = client.get_respiration()
print(f"Avg breathing: {resp.avg_waking_respiration} breaths/min")
```

### Comprehensive Reports

```python
# Get health snapshot (all metrics for a day)
snapshot = client.get_health_snapshot()
# Returns: daily_summary, sleep, heart_rate, stress, steps, hydration, respiration

# Get weekly health report with trends
report = client.get_weekly_health_report()
# Returns: activities summary, sleep stats, steps stats, HR trends, stress trends

# Export data for date range
data = client.export_data(
    start_date=date(2025, 1, 1),
    end_date=date(2025, 1, 31),
    include_activities=True,
    include_sleep=True,
    include_daily=True
)
```

## Common Workflows

### Health Check Query

When a user asks "How did I sleep?" or "What's my health summary?":

```bash
garmer snapshot --json
```

### Activity Analysis

When a user asks about workouts or exercise:

```bash
garmer activities --limit 10
```

### Trend Analysis

When analyzing health trends over time:

```bash
garmer export --days 30 --output health_data.json
```

Then process the JSON file with Python for analysis.

## Data Types Available

- **Activities**: Running, cycling, swimming, strength training, etc.
- **Sleep**: Duration, phases (deep, light, REM), score, HRV
- **Heart Rate**: Resting HR, samples, zones
- **Stress**: Stress levels, body battery
- **Steps**: Total steps, distance, floors
- **Body Composition**: Weight, body fat, muscle mass
- **Hydration**: Water intake tracking
- **Respiration**: Breathing rate data

## Error Handling

If not authenticated:

```
Not logged in. Use 'garmer login' first.
```

If session expired, re-authenticate:

```bash
garmer login
```

## Environment Variables

- `GARMER_TOKEN_DIR`: Custom directory for token storage
- `GARMER_LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR)
- `GARMER_CACHE_ENABLED`: Enable/disable data caching (true/false)

## References

For detailed API documentation and MoltBot integration examples, see `references/REFERENCE.md`.

## [Additional Markdown]

### README.md

# Garmer - Garmin Data Extraction Tool

A Python library for extracting health and fitness data from Garmin Connect, designed for integration with MoltBot and other health insight applications.

## Features

- **Comprehensive Data Extraction**: Access activities, sleep, heart rate, stress, steps, body composition, hydration, and more
- **Easy Authentication**: OAuth-based authentication with token persistence
- **MoltBot Integration Ready**: Designed for seamless integration with AI health assistants
- **CLI Tool**: Command-line interface for quick data access
- **Type-Safe Models**: Pydantic-based data models with full type hints
- **Flexible Export**: Export data in JSON format for analysis

## Installation

```bash
# Install from source
pip install -e .

# Or with development dependencies
pip install -e ".[dev]"
```

## Quick Start

### Command Line

```bash
# Login to Garmin Connect
garmer login

# Check authentication status
garmer status

# Get today's summary
garmer summary

# Get sleep data
garmer sleep

# Get recent activities
garmer activities

# Get full health snapshot
garmer snapshot --json

# Export data
garmer export --days 7 -o my_data.json
```

### Python API

```python
from garmer import GarminClient

# Login with credentials (tokens are saved automatically)
client = GarminClient.from_credentials(
    email="your-email@example.com",
    password="your-password",
)

# Or use saved tokens
client = GarminClient.from_saved_tokens()

# Get today's summary
summary = client.get_daily_summary()
print(f"Steps: {summary.total_steps}")

# Get sleep data
sleep = client.get_sleep()
print(f"Sleep: {sleep.total_sleep_hours:.1f} hours")

# Get recent activities
activities = client.get_recent_activities(limit=5)
for activity in activities:
    print(f"{activity.activity_name}: {activity.distance_km:.1f} km")

# Get comprehensive health snapshot
snapshot = client.get_health_snapshot()

# Get weekly report
report = client.get_weekly_health_report()
```

## Available Data Types

### Activities
- Running, cycling, swimming, and 20+ activity types
- Duration, distance, pace, heart rate zones
- Laps, splits, GPS data (via detailed endpoints)
- Training effect metrics

### Sleep
- Total sleep duration and phases (deep, light, REM)
- Sleep score and quality metrics
- Heart rate, HRV, respiration during sleep
- Sleep phases timeline

### Heart Rate
- Resting heart rate
- Heart rate samples throughout the day
- Heart rate zones
- 7-day averages

### Stress
- Overall stress level
- Stress samples throughout the day
- Rest vs. stress duration
- Body Battery correlation

### Steps & Activity
- Total steps and goal tracking
- Distance traveled
- Floors climbed
- Intensity minutes (moderate/vigorous)
- Sedentary time

### Body Composition
- Weight tracking
- Body fat percentage
- Muscle mass, bone mass
- BMI, metabolic age

### Hydration
- Water intake tracking
- Daily goals
- Sweat loss correlation

### Respiration
- Breathing rate (waking and sleeping)
- Respiratory trends

## MoltBot Integration

Garmer is designed to work seamlessly with MoltBot for health insights:

```python
from garmer.examples.moltbot_integration import GarminIntegration

integration = GarminIntegration()

# Get health summary for AI analysis
summary = integration.get_health_summary()
# Returns structured data with metrics and insights

# Get activity analysis
activities = integration.get_activity_insights(days=7)

# Get sleep trend analysis
sleep_trends = integration.get_sleep_trends(days=7)

# Generate daily briefing
briefing = integration.get_daily_briefing()
```

## Configuration

Garmer stores configuration and tokens in `~/.garmer/`:

```
~/.garmer/
├── garmin_tokens    # OAuth tokens (auto-created after login)
├── config.json      # Optional configuration file
└── exports/         # Default export directory
```

### Environment Variables

- `GARMER_TOKEN_DIR`: Directory for token storage
- `GARMER_LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR)
- `GARMER_CACHE_ENABLED`: Enable/disable caching (true/false)

## Data Models

All data is returned as Pydantic models with type hints:

```python
from garmer.models import (
    Activity,
    SleepData,
    HeartRateData,
    StressData,
    StepsData,
    DailySummary,
    UserProfile,
)

# Models can be converted to dictionaries
activity_dict = activity.to_dict()

# Or accessed with full type support
print(activity.distance_km)  # float
print(activity.avg_heart_rate)  # int | None
```

## Error Handling

```python
from garmer.auth import AuthenticationError, SessionExpiredError

try:
    client = GarminClient.from_saved_tokens()
except AuthenticationError:
    print("Please login first: garmer login")

try:
    data = client.get_daily_summary()
except SessionExpiredError:
    # Token expired, need to re-authenticate
    client.login(email, password)
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Type checking
mypy src/garmer

# Linting
ruff check src/garmer
```

## License

MIT License

## Acknowledgments

- Uses the [garth](https://github.com/matin/garth) library for Garmin Connect authentication
- Inspired by the need for comprehensive health data integration with AI assistants

### references/REFERENCE.md

# Garmer API Reference

Detailed documentation for the garmer Python API and data models.

## GarminClient

The main client class for interacting with Garmin Connect.

### Initialization

```python
from garmer import GarminClient

# From saved tokens (recommended)
client = GarminClient.from_saved_tokens()

# From credentials (saves tokens automatically)
client = GarminClient.from_credentials(
    email="user@example.com",
    password="password",
    save_tokens=True
)

# With custom token directory
client = GarminClient.from_saved_tokens(token_dir="/custom/path")
```

### Methods

#### get_daily_summary(target_date=None) -> DailySummary

Returns daily health metrics.

```python
summary = client.get_daily_summary()  # Today
summary = client.get_daily_summary(date(2024, 1, 15))  # Specific date

# DailySummary fields:
summary.total_steps           # int
summary.daily_step_goal       # int
summary.total_distance_meters # float
summary.total_kilocalories    # int
summary.active_kilocalories   # int
summary.floors_ascended       # int
summary.resting_heart_rate    # int | None
summary.avg_stress_level      # int | None
summary.body_battery_most_recent_value  # int | None
summary.moderate_intensity_minutes      # int
summary.vigorous_intensity_minutes      # int
```

#### get_sleep(target_date=None) -> SleepData

Returns sleep data for the night ending on the target date.

```python
sleep = client.get_sleep()  # Last night
sleep = client.get_sleep(date(2024, 1, 15))

# SleepData fields:
sleep.total_sleep_seconds     # int
sleep.total_sleep_hours       # float (computed)
sleep.deep_sleep_seconds      # int
sleep.deep_sleep_hours        # float (computed)
sleep.light_sleep_seconds     # int
sleep.rem_sleep_seconds       # int
sleep.rem_sleep_hours         # float (computed)
sleep.awake_seconds           # int
sleep.overall_score           # int | None (0-100)
sleep.avg_sleep_heart_rate    # int | None
sleep.avg_hrv                 # float | None
sleep.sleep_efficiency        # float | None (percentage)
sleep.deep_sleep_percentage   # float (computed)
sleep.rem_sleep_percentage    # float (computed)
sleep.sleep_phases            # list[SleepPhase]
sleep.sleep_movements         # list[SleepMovement]
```

#### get_recent_activities(limit=10) -> list[Activity]

Returns recent fitness activities.

```python
activities = client.get_recent_activities(limit=5)

# Activity fields:
activity.activity_id          # int
activity.activity_name        # str
activity.activity_type_key    # str (e.g., "running", "cycling")
activity.start_time           # datetime
activity.duration_seconds     # float
activity.duration_minutes     # float (computed)
activity.distance_meters      # float
activity.distance_km          # float (computed)
activity.calories             # float
activity.avg_heart_rate       # int | None
activity.max_heart_rate       # int | None
activity.avg_speed            # float | None
activity.max_speed            # float | None
activity.elevation_gain       # float | None
activity.training_effect_label # str | None
```

#### get_activities(start_date, end_date, limit=100) -> list[Activity]

Returns activities within a date range.

```python
from datetime import date, timedelta

end = date.today()
start = end - timedelta(days=30)
activities = client.get_activities(start_date=start, end_date=end)
```

#### get_activity_details(activity_id) -> Activity

Returns detailed information for a specific activity.

```python
activity = client.get_activity_details(12345678)
```

#### get_activity_laps(activity_id) -> list[Lap]

Returns lap data for an activity.

```python
laps = client.get_activity_laps(12345678)

# Lap fields:
lap.lap_index         # int
lap.start_time        # datetime
lap.duration_seconds  # float
lap.distance_meters   # float
lap.avg_heart_rate    # int | None
lap.max_heart_rate    # int | None
lap.calories          # float
```

#### get_heart_rate(target_date=None) -> HeartRateData

Returns heart rate data for a day.

```python
hr = client.get_heart_rate()

# HeartRateData fields:
hr.resting_heart_rate   # int | None
hr.max_heart_rate       # int | None
hr.min_heart_rate       # int | None
hr.samples              # list[HeartRateSample]
hr.zones                # list[HeartRateZone]
```

#### get_stress(target_date=None) -> StressData

Returns stress data for a day.

```python
stress = client.get_stress()

# StressData fields:
stress.avg_stress_level      # int | None
stress.max_stress_level      # int | None
stress.high_stress_seconds   # int
stress.medium_stress_seconds # int
stress.low_stress_seconds    # int
stress.rest_stress_seconds   # int
stress.samples               # list[StressSample]
```

#### get_steps(target_date=None) -> StepsData

Returns step data for a day.

```python
steps = client.get_steps()

# StepsData fields:
steps.total_steps       # int
steps.step_goal         # int
steps.total_distance    # float
steps.calories_burned   # int
steps.samples           # list[StepsSample]
```

#### get_body_composition(target_date=None) -> BodyComposition

Returns body composition data.

```python
body = client.get_body_composition()

# BodyComposition fields:
body.weight_kg          # float | None
body.bmi                # float | None
body.body_fat_percent   # float | None
body.muscle_mass_kg     # float | None
body.bone_mass_kg       # float | None
body.body_water_percent # float | None
body.metabolic_age      # int | None
```

#### get_hydration(target_date=None) -> HydrationData

Returns hydration tracking data.

```python
hydration = client.get_hydration()

# HydrationData fields:
hydration.intake_ml         # int
hydration.goal_ml           # int
hydration.sweat_loss_ml     # int | None
hydration.goal_percentage   # float (computed)
```

#### get_respiration(target_date=None) -> RespirationData

Returns respiration data.

```python
resp = client.get_respiration()

# RespirationData fields:
resp.avg_waking_respiration   # float | None
resp.avg_sleeping_respiration # float | None
resp.highest_respiration      # float | None
resp.lowest_respiration       # float | None
resp.samples                  # list[RespirationSample]
```

#### get_user_profile() -> UserProfile

Returns the user's Garmin profile.

```python
profile = client.get_user_profile()

# UserProfile fields:
profile.profile_id    # int
profile.display_name  # str | None
profile.email         # str | None
profile.gender        # str | None
profile.birth_date    # date | None
profile.height_cm     # float | None
profile.weight_kg     # float | None
```

#### get_devices() -> list[dict]

Returns registered Garmin devices.

```python
devices = client.get_devices()
for device in devices:
    print(device["deviceId"], device["displayName"])
```

#### get_health_snapshot(target_date=None) -> dict

Returns a comprehensive health snapshot as a dictionary.

```python
snapshot = client.get_health_snapshot()

# Returns dict with keys:
# - date: str
# - steps: dict (total, goal, goal_reached)
# - sleep: dict (sleep metrics)
# - heart_rate: dict (resting, max, min)
# - stress: dict (avg_level, max_level, etc.)
# - hydration: dict (intake, goal, percentage)
# - body_composition: dict (weight, bmi, etc.)
```

#### get_weekly_health_report() -> dict

Returns a weekly health summary.

```python
report = client.get_weekly_health_report()
```

#### export_data(start_date, end_date, ...) -> dict

Exports comprehensive data for a date range.

```python
data = client.export_data(
    start_date=date(2024, 1, 1),
    end_date=date(2024, 1, 31),
    include_activities=True,
    include_sleep=True,
    include_daily=True,
)
```

## MoltBot Integration

For AI health assistant integration, use the `GarminIntegration` class:

```python
from garmer.examples.moltbot_integration import GarminIntegration

integration = GarminIntegration()

# Check connection
if integration.is_connected():
    # Get formatted health summary
    summary = integration.get_health_summary()

    # Get activity insights
    insights = integration.get_activity_insights(days=7)

    # Get sleep trends
    trends = integration.get_sleep_trends(days=7)

    # Generate daily briefing
    briefing = integration.get_daily_briefing()
```

### GarminIntegration Methods

- `is_connected() -> bool` - Check if authenticated
- `get_health_summary() -> dict` - Formatted health data with insights
- `get_activity_insights(days=7) -> dict` - Activity analysis with recommendations
- `get_sleep_trends(days=7) -> dict` - Sleep trend analysis
- `get_daily_briefing() -> str` - Formatted health briefing text
- `format_for_chat(data) -> str` - Format dict as JSON for chat

## Activity Types

Common activity type keys returned by the API:

| Key                 | Description        |
| ------------------- | ------------------ |
| `running`           | Running/jogging    |
| `cycling`           | Cycling            |
| `swimming`          | Swimming           |
| `walking`           | Walking            |
| `hiking`            | Hiking             |
| `strength_training` | Weight training    |
| `yoga`              | Yoga               |
| `elliptical`        | Elliptical trainer |
| `indoor_cycling`    | Stationary bike    |
| `treadmill_running` | Treadmill          |

## Error Handling

```python
from garmer.auth import AuthenticationError, SessionExpiredError

try:
    client = GarminClient.from_saved_tokens()
except AuthenticationError:
    # No tokens found - need to login
    pass

try:
    data = client.get_daily_summary()
except SessionExpiredError:
    # Token expired - re-authenticate
    client.login(email, password)
```

## Token Storage

Tokens are stored in `~/.garmer/garmin_tokens` by default. The file contains OAuth tokens that are automatically refreshed when needed.

To customize the location:

```python
client = GarminClient.from_saved_tokens(token_dir=Path("/custom/path"))
```

Or use environment variable:

```bash
export GARMER_TOKEN_DIR=/custom/path
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "garrza",
  "slug": "garmer",
  "displayName": "Garmer",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770223425899,
    "commit": "https://github.com/clawdbot/skills/commit/92fa6ecffd5b7a5b4da7fc557920b27f4f632775"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770180036972,
      "commit": "https://github.com/clawdbot/skills/commit/66b54924fa3c187d302b4e2312484e8624e9e069"
    }
  ]
}
```

### examples/basic_usage.py

```python
#!/usr/bin/env python3
"""
Basic usage examples for Garmer - Garmin data extraction tool.

This script demonstrates how to use Garmer to extract various health
and fitness data from Garmin Connect.
"""

from datetime import date, timedelta

from garmer import GarminClient


def main():
    """Demonstrate basic Garmer usage."""

    # =========================================================================
    # Authentication
    # =========================================================================

    # Option 1: Login with credentials (tokens are saved automatically)
    # client = GarminClient.from_credentials(
    #     email="your-email@example.com",
    #     password="your-password",
    # )

    # Option 2: Use previously saved tokens
    client = GarminClient.from_saved_tokens()

    # =========================================================================
    # User Profile
    # =========================================================================

    print("=== User Profile ===")
    profile = client.get_user_profile()
    if profile:
        print(f"Name: {profile.display_name}")
        print(f"Email: {profile.email}")
        if profile.height_cm:
            print(f"Height: {profile.height_cm} cm")
        if profile.weight_kg:
            print(f"Weight: {profile.weight_kg} kg")

    # =========================================================================
    # User Devices
    # =========================================================================

    print("\n=== User Devices ===")
    devices = client.get_user_devices()
    if devices:
        for device in devices:
            print(
                f"- {device.get('deviceTypeName', 'Unknown')} ({device.get('deviceId', 'N/A')})"
            )
    else:
        print("No devices found")

    # =========================================================================
    # Today's Summary
    # =========================================================================

    print("\n=== Today's Summary ===")
    summary = client.get_daily_summary()
    if summary:
        print(f"Steps: {summary.total_steps:,} / {summary.daily_step_goal:,}")
        print(f"Calories: {summary.total_kilocalories:,}")
        print(f"Distance: {summary.total_distance_meters / 1000:.2f} km")
        print(f"Floors: {summary.floors_ascended}")
        if summary.resting_heart_rate:
            print(f"Resting HR: {summary.resting_heart_rate} bpm")

    # =========================================================================
    # Weekly Summary
    # =========================================================================

    print("\n=== Weekly Summary ===")
    weekly = client.get_weekly_summary()
    if weekly:
        print(f"Period: {weekly.get('start_date')} to {weekly.get('end_date')}")
        print(f"Total Steps: {weekly.get('total_steps', 0):,}")
        print(f"Avg Daily Steps: {weekly.get('avg_daily_steps', 0):,.0f}")
        print(f"Total Calories: {weekly.get('total_calories', 0):,}")

    # =========================================================================
    # Last Night's Sleep
    # =========================================================================

    print("\n=== Last Night's Sleep ===")
    sleep = client.get_sleep()
    if sleep:
        print(f"Total Sleep: {sleep.total_sleep_hours:.1f} hours")
        print(f"Deep Sleep: {sleep.deep_sleep_hours:.1f} hours")
        print(f"REM Sleep: {sleep.rem_sleep_hours:.1f} hours")
        if sleep.overall_score:
            print(f"Sleep Score: {sleep.overall_score}")
        if sleep.avg_sleep_heart_rate:
            print(f"Avg HR during sleep: {sleep.avg_sleep_heart_rate} bpm")

    # Alternative: get_last_night_sleep() is a convenience alias
    # sleep = client.get_last_night_sleep()

    # =========================================================================
    # Sleep for Date Range
    # =========================================================================

    print("\n=== Sleep History (Last 3 Days) ===")
    end_date = date.today()
    start_date = end_date - timedelta(days=2)
    sleep_history = client.get_sleep_range(start_date=start_date, end_date=end_date)
    for sleep_record in sleep_history:
        print(
            f"- {sleep_record.calendar_date}: {sleep_record.total_sleep_hours:.1f} hours"
        )

    # =========================================================================
    # Today's Stress
    # =========================================================================

    print("\n=== Today's Stress ===")
    stress = client.get_stress()
    if stress:
        if stress.avg_stress_level:
            print(f"Average Stress: {stress.avg_stress_level}")
        print(f"Rest Time: {stress.rest_duration_hours:.1f} hours")
        print(f"High Stress Time: {stress.high_stress_hours:.1f} hours")

    # =========================================================================
    # Body Battery
    # =========================================================================

    print("\n=== Body Battery ===")
    battery = client.get_body_battery()
    if battery:
        print(f"Current: {battery.get('charged', 'N/A')}")
        print(f"High: {battery.get('max', 'N/A')}")
        print(f"Low: {battery.get('min', 'N/A')}")

    # =========================================================================
    # Steps Data
    # =========================================================================

    print("\n=== Steps Data ===")
    steps = client.get_steps()
    if steps:
        print(f"Total Steps: {steps.total_steps:,}")
        print(f"Step Goal: {steps.step_goal:,}")
        print(f"Goal Reached: {steps.goal_reached}")
        print(f"Distance: {steps.total_distance_km:.2f} km")
        print(f"Floors Ascended: {steps.floors_ascended}")
        print(f"Intensity Minutes: {steps.total_intensity_minutes}")

    # Convenience method for just the step count
    total_steps = client.get_total_steps()
    print(f"Total Steps (quick): {total_steps:,}" if total_steps else "N/A")

    # =========================================================================
    # Recent Activities
    # =========================================================================

    print("\n=== Recent Activities ===")
    activities = client.get_recent_activities(limit=5)
    for activity in activities:
        print(f"- [{activity.activity_type_key}] {activity.activity_name}")
        print(f"  Duration: {activity.duration_minutes:.1f} min")
        if activity.distance_km > 0:
            print(f"  Distance: {activity.distance_km:.2f} km")
        print(f"  Calories: {activity.calories:.0f}")

    # =========================================================================
    # Activities with Filters
    # =========================================================================

    print("\n=== Activities with Filters ===")
    end_date = date.today()
    start_date = end_date - timedelta(days=30)
    filtered_activities = client.get_activities(
        start_date=start_date,
        end_date=end_date,
        activity_type="running",  # Filter by type
        limit=5,
    )
    print(f"Running activities in last 30 days: {len(filtered_activities)}")
    for activity in filtered_activities:
        print(f"- {activity.activity_name}: {activity.distance_km:.2f} km")

    # =========================================================================
    # Single Activity Detail
    # =========================================================================

    print("\n=== Single Activity Detail ===")
    if activities:
        # Get the most recent activity's full details
        latest = activities[0]
        activity_detail = client.get_activity(latest.activity_id)
        if activity_detail:
            print(f"Activity: {activity_detail.activity_name}")
            print(f"Type: {activity_detail.activity_type_key}")
            print(f"Duration: {activity_detail.duration_minutes:.1f} min")
            if activity_detail.avg_heart_rate:
                print(f"Avg HR: {activity_detail.avg_heart_rate} bpm")
            if activity_detail.aerobic_training_effect:
                print(f"Aerobic TE: {activity_detail.aerobic_training_effect}")

    # =========================================================================
    # Heart Rate
    # =========================================================================

    print("\n=== Heart Rate ===")
    hr = client.get_heart_rate()
    if hr:
        if hr.resting_heart_rate:
            print(f"Resting HR: {hr.resting_heart_rate} bpm")
        if hr.max_heart_rate:
            print(f"Max HR: {hr.max_heart_rate} bpm")
        if hr.min_heart_rate:
            print(f"Min HR: {hr.min_heart_rate} bpm")

    # Convenience method for just resting HR
    resting_hr = client.get_resting_heart_rate()
    print(f"Resting HR (quick): {resting_hr} bpm" if resting_hr else "N/A")

    # =========================================================================
    # Hydration
    # =========================================================================

    print("\n=== Hydration ===")
    hydration = client.get_hydration()
    if hydration:
        print(f"Water Intake: {hydration.total_intake_ml} ml")
        print(f"Goal: {hydration.goal_ml} ml ({hydration.goal_percentage:.0f}%)")

    # =========================================================================
    # Weight
    # =========================================================================

    print("\n=== Weight ===")
    weight = client.get_latest_weight()
    if weight:
        print(f"Latest Weight: {weight.weight_kg:.1f} kg ({weight.weight_lbs:.1f} lbs)")

    # Get weight for specific date
    # weight_on_date = client.get_weight(date(2025, 1, 15))

    # =========================================================================
    # Body Composition
    # =========================================================================

    print("\n=== Body Composition ===")
    body = client.get_body_composition()
    if body:
        if body.weight_kg:
            print(f"Weight: {body.weight_kg:.1f} kg")
        if body.body_fat_percentage:
            print(f"Body Fat: {body.body_fat_percentage:.1f}%")
        if body.muscle_mass_kg:
            print(f"Muscle Mass: {body.muscle_mass_kg:.1f} kg")
        if body.bmi:
            print(f"BMI: {body.bmi:.1f}")

    # =========================================================================
    # Respiration
    # =========================================================================

    print("\n=== Respiration ===")
    resp = client.get_respiration()
    if resp:
        if resp.avg_waking_respiration:
            print(f"Avg Waking: {resp.avg_waking_respiration:.1f} breaths/min")
        if resp.avg_sleeping_respiration:
            print(f"Avg Sleeping: {resp.avg_sleeping_respiration:.1f} breaths/min")
        if resp.highest_respiration:
            print(f"Highest: {resp.highest_respiration:.1f} breaths/min")
        if resp.lowest_respiration:
            print(f"Lowest: {resp.lowest_respiration:.1f} breaths/min")

    # =========================================================================
    # Health Snapshot (All Data at Once)
    # =========================================================================

    print("\n=== Health Snapshot ===")
    snapshot = client.get_health_snapshot()
    print(f"Date: {snapshot['date']}")

    if snapshot.get("steps"):
        steps = snapshot["steps"]
        print(f"Steps: {steps['total']:,} (Goal reached: {steps['goal_reached']})")

    if snapshot.get("sleep"):
        sleep_data = snapshot["sleep"]
        print(
            f"Sleep Duration: {sleep_data.get('total_sleep_seconds', 0) / 3600:.1f} hours"
        )

    # =========================================================================
    # Weekly Report
    # =========================================================================

    print("\n=== Weekly Health Report ===")
    report = client.get_weekly_health_report()
    print(f"Period: {report['period']['start']} to {report['period']['end']}")

    if report.get("activities"):
        act = report["activities"]
        print(f"Activities: {act['count']} workouts")
        print(f"Total Duration: {act['total_duration_hours']:.1f} hours")
        print(f"Total Distance: {act['total_distance_km']:.1f} km")

    if report.get("steps"):
        steps = report["steps"]
        print(f"Avg Daily Steps: {steps['avg_daily']:.0f}")
        print(f"Days Goal Reached: {steps['days_goal_reached']}/7")

    if report.get("sleep"):
        sleep = report["sleep"]
        print(f"Avg Sleep: {sleep['avg_hours']:.1f} hours")

    # =========================================================================
    # Export Data
    # =========================================================================

    print("\n=== Data Export ===")
    end_date = date.today()
    start_date = end_date - timedelta(days=6)

    export = client.export_data(
        start_date=start_date,
        end_date=end_date,
        include_activities=True,
        include_sleep=True,
        include_daily=True,
    )

    print(f"Exported {len(export.get('activities', []))} activities")
    print(f"Exported {len(export.get('sleep', []))} sleep records")
    print(f"Exported {len(export.get('daily_summaries', []))} daily summaries")


if __name__ == "__main__":
    main()
```

### examples/moltbot_integration.py

```python
#!/usr/bin/env python3
"""
Example MoltBot integration using Garmer.

This module demonstrates how to integrate Garmer with MoltBot for
health insights and recommendations.
"""

import json
from datetime import date, datetime, timedelta
from typing import Any

from garmer import GarminClient
from garmer.auth import AuthenticationError


class GarminIntegration:
    """
    MoltBot integration for Garmin health data.

    This class provides methods that can be called by MoltBot to retrieve
    health insights and formatted data for AI analysis.
    """

    def __init__(self, client: GarminClient | None = None):
        """
        Initialize the Garmin integration.

        Args:
            client: Optional pre-configured GarminClient
        """
        self._client = client

    def _get_client(self) -> GarminClient:
        """Get or create the Garmin client."""
        if self._client is None:
            try:
                self._client = GarminClient.from_saved_tokens()
            except AuthenticationError:
                raise RuntimeError(
                    "Garmin not authenticated. Please run 'garmer login' first."
                )
        return self._client

    def is_connected(self) -> bool:
        """Check if Garmin is connected and authenticated."""
        try:
            self._get_client()
            return True
        except RuntimeError:
            return False

    def get_health_summary(self) -> dict[str, Any]:
        """
        Get a health summary suitable for MoltBot analysis.

        Returns:
            Dictionary with formatted health data for AI processing
        """
        client = self._get_client()
        snapshot = client.get_health_snapshot()

        # Format for AI consumption
        summary = {
            "date": snapshot["date"],
            "metrics": {},
            "insights": [],
        }

        # Process steps
        if snapshot.get("steps"):
            steps = snapshot["steps"]
            summary["metrics"]["steps"] = {
                "value": steps["total"],
                "goal": steps["goal"],
                "goal_reached": steps["goal_reached"],
                "percentage": (steps["total"] / steps["goal"]) * 100 if steps["goal"] else 0,
            }
            if steps["total"] < steps["goal"] * 0.5:
                summary["insights"].append("Step count is below 50% of daily goal")
            elif steps["goal_reached"]:
                summary["insights"].append("Daily step goal achieved!")

        # Process sleep
        if snapshot.get("sleep"):
            sleep = snapshot["sleep"]
            total_hours = sleep.get("total_sleep_seconds", 0) / 3600
            summary["metrics"]["sleep"] = {
                "hours": round(total_hours, 1),
                "score": sleep.get("overall_score"),
                "deep_sleep_hours": sleep.get("deep_sleep_seconds", 0) / 3600,
                "rem_sleep_hours": sleep.get("rem_sleep_seconds", 0) / 3600,
            }
            if total_hours < 6:
                summary["insights"].append("Sleep duration is below recommended 7-9 hours")
            if sleep.get("overall_score") and sleep["overall_score"] < 70:
                summary["insights"].append("Sleep quality score is below average")

        # Process heart rate
        if snapshot.get("heart_rate"):
            hr = snapshot["heart_rate"]
            summary["metrics"]["heart_rate"] = {
                "resting": hr.get("resting"),
                "max": hr.get("max"),
                "min": hr.get("min"),
            }
            if hr.get("resting") and hr["resting"] > 80:
                summary["insights"].append("Resting heart rate is elevated")

        # Process stress
        if snapshot.get("stress"):
            stress = snapshot["stress"]
            summary["metrics"]["stress"] = {
                "average_level": stress.get("avg_level"),
                "max_level": stress.get("max_level"),
                "high_stress_hours": stress.get("high_stress_hours", 0),
            }
            if stress.get("avg_level") and stress["avg_level"] > 50:
                summary["insights"].append("Average stress level is elevated")
            if stress.get("high_stress_hours", 0) > 4:
                summary["insights"].append("Extended periods of high stress detected")

        # Process hydration
        if snapshot.get("hydration"):
            hydration = snapshot["hydration"]
            summary["metrics"]["hydration"] = {
                "intake_ml": hydration.get("intake_ml", 0),
                "goal_ml": hydration.get("goal_ml", 0),
                "percentage": hydration.get("goal_percentage", 0),
            }
            if hydration.get("goal_percentage", 0) < 50:
                summary["insights"].append("Hydration is below 50% of daily goal")

        return summary

    def get_activity_insights(self, days: int = 7) -> dict[str, Any]:
        """
        Get activity insights for MoltBot analysis.

        Args:
            days: Number of days to analyze

        Returns:
            Dictionary with activity analysis
        """
        client = self._get_client()
        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)

        activities = client.get_activities(
            start_date=start_date,
            end_date=end_date,
            limit=100,
        )

        insights = {
            "period_days": days,
            "total_activities": len(activities),
            "activity_breakdown": {},
            "totals": {
                "duration_hours": 0,
                "distance_km": 0,
                "calories": 0,
            },
            "recommendations": [],
        }

        # Analyze activities
        activity_types: dict[str, dict[str, Any]] = {}
        for activity in activities:
            type_key = activity.activity_type_key

            if type_key not in activity_types:
                activity_types[type_key] = {
                    "count": 0,
                    "duration_hours": 0,
                    "distance_km": 0,
                    "calories": 0,
                }

            activity_types[type_key]["count"] += 1
            activity_types[type_key]["duration_hours"] += activity.duration_seconds / 3600
            activity_types[type_key]["distance_km"] += activity.distance_km
            activity_types[type_key]["calories"] += activity.calories

            insights["totals"]["duration_hours"] += activity.duration_seconds / 3600
            insights["totals"]["distance_km"] += activity.distance_km
            insights["totals"]["calories"] += activity.calories

        insights["activity_breakdown"] = activity_types

        # Generate recommendations
        total_hours = insights["totals"]["duration_hours"]

        if total_hours < 2.5:
            insights["recommendations"].append(
                "Activity level is below WHO recommendation of 150+ minutes per week"
            )
        elif total_hours >= 5:
            insights["recommendations"].append(
                "Excellent activity level! Meeting or exceeding recommendations"
            )

        if len(activity_types) == 1:
            insights["recommendations"].append(
                "Consider adding variety to your workouts for better overall fitness"
            )

        if len(activities) == 0:
            insights["recommendations"].append(
                "No activities recorded this period. Consider starting with light exercise"
            )

        return insights

    def get_sleep_trends(self, days: int = 7) -> dict[str, Any]:
        """
        Get sleep trend analysis for MoltBot.

        Args:
            days: Number of days to analyze

        Returns:
            Dictionary with sleep trend analysis
        """
        client = self._get_client()
        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)

        sleep_data = client._sleep.get_for_date_range(start_date, end_date)

        trends = {
            "period_days": days,
            "days_with_data": len(sleep_data),
            "averages": {},
            "trends": [],
            "recommendations": [],
        }

        if not sleep_data:
            trends["recommendations"].append("No sleep data available for analysis")
            return trends

        # Calculate averages
        total_sleep = sum(s.total_sleep_seconds for s in sleep_data)
        total_deep = sum(s.deep_sleep_seconds for s in sleep_data)
        total_rem = sum(s.rem_sleep_seconds for s in sleep_data)
        scores = [s.overall_score for s in sleep_data if s.overall_score]
        hrs = [s.avg_sleep_heart_rate for s in sleep_data if s.avg_sleep_heart_rate]

        days_count = len(sleep_data)
        trends["averages"] = {
            "sleep_hours": round(total_sleep / days_count / 3600, 1),
            "deep_sleep_hours": round(total_deep / days_count / 3600, 1),
            "rem_sleep_hours": round(total_rem / days_count / 3600, 1),
            "sleep_score": round(sum(scores) / len(scores)) if scores else None,
            "sleep_hr": round(sum(hrs) / len(hrs)) if hrs else None,
        }

        # Analyze trends
        avg_hours = trends["averages"]["sleep_hours"]
        if avg_hours < 7:
            trends["trends"].append("Average sleep is below recommended 7-9 hours")
            trends["recommendations"].append(
                "Try to increase sleep duration by going to bed 30 minutes earlier"
            )

        deep_percentage = (total_deep / total_sleep * 100) if total_sleep > 0 else 0
        if deep_percentage < 15:
            trends["trends"].append("Deep sleep percentage is below optimal")
            trends["recommendations"].append(
                "Avoid alcohol and heavy meals close to bedtime to improve deep sleep"
            )

        return trends

    def format_for_chat(self, data: dict[str, Any]) -> str:
        """
        Format health data as a chat message for MoltBot.

        Args:
            data: Health data dictionary

        Returns:
            Formatted string for chat display
        """
        return json.dumps(data, indent=2, default=str)

    def get_daily_briefing(self) -> str:
        """
        Generate a daily health briefing for MoltBot.

        Returns:
            Formatted briefing text
        """
        summary = self.get_health_summary()

        lines = [f"# Daily Health Briefing - {summary['date']}\n"]

        metrics = summary.get("metrics", {})

        if "steps" in metrics:
            s = metrics["steps"]
            lines.append(f"**Steps:** {s['value']:,} / {s['goal']:,} ({s['percentage']:.0f}%)")

        if "sleep" in metrics:
            sl = metrics["sleep"]
            lines.append(f"**Sleep:** {sl['hours']} hours (Score: {sl.get('score', 'N/A')})")

        if "heart_rate" in metrics:
            hr = metrics["heart_rate"]
            lines.append(f"**Resting HR:** {hr.get('resting', 'N/A')} bpm")

        if "stress" in metrics:
            st = metrics["stress"]
            lines.append(f"**Avg Stress:** {st.get('average_level', 'N/A')}")

        if "hydration" in metrics:
            h = metrics["hydration"]
            lines.append(f"**Hydration:** {h['percentage']:.0f}% of goal")

        if summary.get("insights"):
            lines.append("\n**Insights:**")
            for insight in summary["insights"]:
                lines.append(f"- {insight}")

        return "\n".join(lines)


# Example usage for MoltBot
def moltbot_health_query_handler(query: str) -> str:
    """
    Handle health-related queries from MoltBot.

    Args:
        query: The user's query

    Returns:
        Response text
    """
    integration = GarminIntegration()

    if not integration.is_connected():
        return "Garmin is not connected. Please authenticate first."

    query_lower = query.lower()

    if "summary" in query_lower or "today" in query_lower:
        return integration.get_daily_briefing()

    if "activity" in query_lower or "exercise" in query_lower or "workout" in query_lower:
        insights = integration.get_activity_insights()
        return integration.format_for_chat(insights)

    if "sleep" in query_lower:
        trends = integration.get_sleep_trends()
        return integration.format_for_chat(trends)

    # Default: return full health summary
    summary = integration.get_health_summary()
    return integration.format_for_chat(summary)


if __name__ == "__main__":
    # Example usage
    integration = GarminIntegration()

    if integration.is_connected():
        print(integration.get_daily_briefing())
        print("\n" + "=" * 50 + "\n")
        print("Activity Insights:")
        print(integration.format_for_chat(integration.get_activity_insights()))
    else:
        print("Please run 'garmer login' to authenticate first.")
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "garmer"
version = "0.1.0"
description = "Garmin data extraction tool for health insights and MoltBot integration"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.10"
authors = [
    {name = "MoltBot Team"}
]
keywords = ["garmin", "health", "fitness", "data-extraction", "moltbot"]
classifiers = [
    "Development Status :: 3 - Alpha",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Health/Fitness",
]

dependencies = [
    "garth>=0.4.0",
    "pydantic>=2.0.0",
    "httpx>=0.25.0",
    "python-dateutil>=2.8.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-asyncio>=0.21.0",
    "ruff>=0.1.0",
    "mypy>=1.0.0",
]

[project.scripts]
garmer = "garmer.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.ruff]
target-version = "py310"
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W", "UP"]

[tool.mypy]
python_version = "3.10"
strict = true
```

### scripts/health_query.py

```python
#!/usr/bin/env python3
"""
Simple health query script for agent use.

Usage:
    python health_query.py summary      # Today's health summary
    python health_query.py sleep        # Sleep analysis
    python health_query.py activities   # Recent activities
    python health_query.py snapshot     # Full health snapshot (JSON)
"""

import json
import sys
from datetime import date

try:
    from garmer import GarminClient
    from garmer.auth import AuthenticationError
except ImportError:
    print("Error: garmer not installed. Run: pip install garmer", file=sys.stderr)
    sys.exit(1)


def get_client() -> GarminClient:
    """Get authenticated Garmin client."""
    try:
        return GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Error: Not authenticated. Run 'garmer login' first.", file=sys.stderr)
        sys.exit(1)


def cmd_summary():
    """Print today's health summary."""
    client = get_client()
    summary = client.get_daily_summary()

    print(f"Date: {date.today()}")
    print(f"Steps: {summary.total_steps:,} / {summary.daily_step_goal:,}")
    print(f"Distance: {summary.total_distance_meters / 1000:.2f} km")
    print(f"Calories: {summary.total_kilocalories:,}")
    if summary.resting_heart_rate:
        print(f"Resting HR: {summary.resting_heart_rate} bpm")
    if summary.avg_stress_level:
        print(f"Avg Stress: {summary.avg_stress_level}")


def cmd_sleep():
    """Print sleep data."""
    client = get_client()
    sleep = client.get_sleep()

    if sleep:
        print(f"Total Sleep: {sleep.total_sleep_hours:.1f} hours")
        print(f"Deep Sleep: {sleep.deep_sleep_hours:.1f} hours")
        print(f"REM Sleep: {sleep.rem_sleep_hours:.1f} hours")
        if sleep.overall_score:
            print(f"Sleep Score: {sleep.overall_score}")
        if sleep.avg_hrv:
            print(f"HRV: {sleep.avg_hrv:.1f} ms")
    else:
        print("No sleep data available")


def cmd_activities():
    """Print recent activities."""
    client = get_client()
    activities = client.get_recent_activities(limit=5)

    if activities:
        for a in activities:
            print(f"- {a.activity_name} ({a.activity_type_key})")
            print(
                f"  Duration: {a.duration_minutes:.0f} min, Distance: {a.distance_km:.2f} km"
            )
    else:
        print("No recent activities")


def cmd_snapshot():
    """Print full health snapshot as JSON."""
    client = get_client()
    snapshot = client.get_health_snapshot()
    print(json.dumps(snapshot, indent=2, default=str))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    command = sys.argv[1].lower()

    commands = {
        "summary": cmd_summary,
        "sleep": cmd_sleep,
        "activities": cmd_activities,
        "snapshot": cmd_snapshot,
    }

    if command in commands:
        commands[command]()
    else:
        print(f"Unknown command: {command}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/moltbot_integration.py

```python
#!/usr/bin/env python3
"""
Example MoltBot integration using Garmer.

This module demonstrates how to integrate Garmer with MoltBot for
health insights and recommendations.
"""

import json
from datetime import date, datetime, timedelta
from typing import Any

from garmer import GarminClient
from garmer.auth import AuthenticationError


class GarminIntegration:
    """
    MoltBot integration for Garmin health data.

    This class provides methods that can be called by MoltBot to retrieve
    health insights and formatted data for AI analysis.
    """

    def __init__(self, client: GarminClient | None = None):
        """
        Initialize the Garmin integration.

        Args:
            client: Optional pre-configured GarminClient
        """
        self._client = client

    def _get_client(self) -> GarminClient:
        """Get or create the Garmin client."""
        if self._client is None:
            try:
                self._client = GarminClient.from_saved_tokens()
            except AuthenticationError:
                raise RuntimeError(
                    "Garmin not authenticated. Please run 'garmer login' first."
                )
        return self._client

    def is_connected(self) -> bool:
        """Check if Garmin is connected and authenticated."""
        try:
            self._get_client()
            return True
        except RuntimeError:
            return False

    def get_health_summary(self) -> dict[str, Any]:
        """
        Get a health summary suitable for MoltBot analysis.

        Returns:
            Dictionary with formatted health data for AI processing
        """
        client = self._get_client()
        snapshot = client.get_health_snapshot()

        # Format for AI consumption
        summary = {
            "date": snapshot["date"],
            "metrics": {},
            "insights": [],
        }

        # Process steps
        if snapshot.get("steps"):
            steps = snapshot["steps"]
            summary["metrics"]["steps"] = {
                "value": steps["total"],
                "goal": steps["goal"],
                "goal_reached": steps["goal_reached"],
                "percentage": (steps["total"] / steps["goal"]) * 100 if steps["goal"] else 0,
            }
            if steps["total"] < steps["goal"] * 0.5:
                summary["insights"].append("Step count is below 50% of daily goal")
            elif steps["goal_reached"]:
                summary["insights"].append("Daily step goal achieved!")

        # Process sleep
        if snapshot.get("sleep"):
            sleep = snapshot["sleep"]
            total_hours = sleep.get("total_sleep_seconds", 0) / 3600
            summary["metrics"]["sleep"] = {
                "hours": round(total_hours, 1),
                "score": sleep.get("overall_score"),
                "deep_sleep_hours": sleep.get("deep_sleep_seconds", 0) / 3600,
                "rem_sleep_hours": sleep.get("rem_sleep_seconds", 0) / 3600,
            }
            if total_hours < 6:
                summary["insights"].append("Sleep duration is below recommended 7-9 hours")
            if sleep.get("overall_score") and sleep["overall_score"] < 70:
                summary["insights"].append("Sleep quality score is below average")

        # Process heart rate
        if snapshot.get("heart_rate"):
            hr = snapshot["heart_rate"]
            summary["metrics"]["heart_rate"] = {
                "resting": hr.get("resting"),
                "max": hr.get("max"),
                "min": hr.get("min"),
            }
            if hr.get("resting") and hr["resting"] > 80:
                summary["insights"].append("Resting heart rate is elevated")

        # Process stress
        if snapshot.get("stress"):
            stress = snapshot["stress"]
            summary["metrics"]["stress"] = {
                "average_level": stress.get("avg_level"),
                "max_level": stress.get("max_level"),
                "high_stress_hours": stress.get("high_stress_hours", 0),
            }
            if stress.get("avg_level") and stress["avg_level"] > 50:
                summary["insights"].append("Average stress level is elevated")
            if stress.get("high_stress_hours", 0) > 4:
                summary["insights"].append("Extended periods of high stress detected")

        # Process hydration
        if snapshot.get("hydration"):
            hydration = snapshot["hydration"]
            summary["metrics"]["hydration"] = {
                "intake_ml": hydration.get("intake_ml", 0),
                "goal_ml": hydration.get("goal_ml", 0),
                "percentage": hydration.get("goal_percentage", 0),
            }
            if hydration.get("goal_percentage", 0) < 50:
                summary["insights"].append("Hydration is below 50% of daily goal")

        return summary

    def get_activity_insights(self, days: int = 7) -> dict[str, Any]:
        """
        Get activity insights for MoltBot analysis.

        Args:
            days: Number of days to analyze

        Returns:
            Dictionary with activity analysis
        """
        client = self._get_client()
        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)

        activities = client.get_activities(
            start_date=start_date,
            end_date=end_date,
            limit=100,
        )

        insights = {
            "period_days": days,
            "total_activities": len(activities),
            "activity_breakdown": {},
            "totals": {
                "duration_hours": 0,
                "distance_km": 0,
                "calories": 0,
            },
            "recommendations": [],
        }

        # Analyze activities
        activity_types: dict[str, dict[str, Any]] = {}
        for activity in activities:
            type_key = activity.activity_type_key

            if type_key not in activity_types:
                activity_types[type_key] = {
                    "count": 0,
                    "duration_hours": 0,
                    "distance_km": 0,
                    "calories": 0,
                }

            activity_types[type_key]["count"] += 1
            activity_types[type_key]["duration_hours"] += activity.duration_seconds / 3600
            activity_types[type_key]["distance_km"] += activity.distance_km
            activity_types[type_key]["calories"] += activity.calories

            insights["totals"]["duration_hours"] += activity.duration_seconds / 3600
            insights["totals"]["distance_km"] += activity.distance_km
            insights["totals"]["calories"] += activity.calories

        insights["activity_breakdown"] = activity_types

        # Generate recommendations
        total_hours = insights["totals"]["duration_hours"]

        if total_hours < 2.5:
            insights["recommendations"].append(
                "Activity level is below WHO recommendation of 150+ minutes per week"
            )
        elif total_hours >= 5:
            insights["recommendations"].append(
                "Excellent activity level! Meeting or exceeding recommendations"
            )

        if len(activity_types) == 1:
            insights["recommendations"].append(
                "Consider adding variety to your workouts for better overall fitness"
            )

        if len(activities) == 0:
            insights["recommendations"].append(
                "No activities recorded this period. Consider starting with light exercise"
            )

        return insights

    def get_sleep_trends(self, days: int = 7) -> dict[str, Any]:
        """
        Get sleep trend analysis for MoltBot.

        Args:
            days: Number of days to analyze

        Returns:
            Dictionary with sleep trend analysis
        """
        client = self._get_client()
        end_date = date.today()
        start_date = end_date - timedelta(days=days - 1)

        sleep_data = client._sleep.get_for_date_range(start_date, end_date)

        trends = {
            "period_days": days,
            "days_with_data": len(sleep_data),
            "averages": {},
            "trends": [],
            "recommendations": [],
        }

        if not sleep_data:
            trends["recommendations"].append("No sleep data available for analysis")
            return trends

        # Calculate averages
        total_sleep = sum(s.total_sleep_seconds for s in sleep_data)
        total_deep = sum(s.deep_sleep_seconds for s in sleep_data)
        total_rem = sum(s.rem_sleep_seconds for s in sleep_data)
        scores = [s.overall_score for s in sleep_data if s.overall_score]
        hrs = [s.avg_sleep_heart_rate for s in sleep_data if s.avg_sleep_heart_rate]

        days_count = len(sleep_data)
        trends["averages"] = {
            "sleep_hours": round(total_sleep / days_count / 3600, 1),
            "deep_sleep_hours": round(total_deep / days_count / 3600, 1),
            "rem_sleep_hours": round(total_rem / days_count / 3600, 1),
            "sleep_score": round(sum(scores) / len(scores)) if scores else None,
            "sleep_hr": round(sum(hrs) / len(hrs)) if hrs else None,
        }

        # Analyze trends
        avg_hours = trends["averages"]["sleep_hours"]
        if avg_hours < 7:
            trends["trends"].append("Average sleep is below recommended 7-9 hours")
            trends["recommendations"].append(
                "Try to increase sleep duration by going to bed 30 minutes earlier"
            )

        deep_percentage = (total_deep / total_sleep * 100) if total_sleep > 0 else 0
        if deep_percentage < 15:
            trends["trends"].append("Deep sleep percentage is below optimal")
            trends["recommendations"].append(
                "Avoid alcohol and heavy meals close to bedtime to improve deep sleep"
            )

        return trends

    def format_for_chat(self, data: dict[str, Any]) -> str:
        """
        Format health data as a chat message for MoltBot.

        Args:
            data: Health data dictionary

        Returns:
            Formatted string for chat display
        """
        return json.dumps(data, indent=2, default=str)

    def get_daily_briefing(self) -> str:
        """
        Generate a daily health briefing for MoltBot.

        Returns:
            Formatted briefing text
        """
        summary = self.get_health_summary()

        lines = [f"# Daily Health Briefing - {summary['date']}\n"]

        metrics = summary.get("metrics", {})

        if "steps" in metrics:
            s = metrics["steps"]
            lines.append(f"**Steps:** {s['value']:,} / {s['goal']:,} ({s['percentage']:.0f}%)")

        if "sleep" in metrics:
            sl = metrics["sleep"]
            lines.append(f"**Sleep:** {sl['hours']} hours (Score: {sl.get('score', 'N/A')})")

        if "heart_rate" in metrics:
            hr = metrics["heart_rate"]
            lines.append(f"**Resting HR:** {hr.get('resting', 'N/A')} bpm")

        if "stress" in metrics:
            st = metrics["stress"]
            lines.append(f"**Avg Stress:** {st.get('average_level', 'N/A')}")

        if "hydration" in metrics:
            h = metrics["hydration"]
            lines.append(f"**Hydration:** {h['percentage']:.0f}% of goal")

        if summary.get("insights"):
            lines.append("\n**Insights:**")
            for insight in summary["insights"]:
                lines.append(f"- {insight}")

        return "\n".join(lines)


# Example usage for MoltBot
def moltbot_health_query_handler(query: str) -> str:
    """
    Handle health-related queries from MoltBot.

    Args:
        query: The user's query

    Returns:
        Response text
    """
    integration = GarminIntegration()

    if not integration.is_connected():
        return "Garmin is not connected. Please authenticate first."

    query_lower = query.lower()

    if "summary" in query_lower or "today" in query_lower:
        return integration.get_daily_briefing()

    if "activity" in query_lower or "exercise" in query_lower or "workout" in query_lower:
        insights = integration.get_activity_insights()
        return integration.format_for_chat(insights)

    if "sleep" in query_lower:
        trends = integration.get_sleep_trends()
        return integration.format_for_chat(trends)

    # Default: return full health summary
    summary = integration.get_health_summary()
    return integration.format_for_chat(summary)


if __name__ == "__main__":
    # Example usage
    integration = GarminIntegration()

    if integration.is_connected():
        print(integration.get_daily_briefing())
        print("\n" + "=" * 50 + "\n")
        print("Activity Insights:")
        print(integration.format_for_chat(integration.get_activity_insights()))
    else:
        print("Please run 'garmer login' to authenticate first.")
```

### src/garmer/__init__.py

```python
"""
Garmer - Garmin data extraction tool for health insights and MoltBot integration.

This package provides a clean interface to extract health and fitness data
from Garmin Connect, including activities, sleep, heart rate, stress, and more.
"""

from garmer.client import GarminClient
from garmer.models import (
    Activity,
    DailySummary,
    HeartRateData,
    SleepData,
    StepsData,
    StressData,
    UserProfile,
)

__version__ = "0.1.0"
__all__ = [
    "GarminClient",
    "Activity",
    "DailySummary",
    "HeartRateData",
    "SleepData",
    "StepsData",
    "StressData",
    "UserProfile",
]
```

### src/garmer/auth.py

```python
"""Authentication handler for Garmin Connect using garth library."""

import json
import logging
from pathlib import Path
from typing import Any

import garth
from garth.exc import GarthException, GarthHTTPError

logger = logging.getLogger(__name__)


class AuthenticationError(Exception):
    """Raised when authentication with Garmin Connect fails."""

    pass


class SessionExpiredError(AuthenticationError):
    """Raised when the Garmin Connect session has expired."""

    pass


class GarminAuth:
    """
    Handle Garmin Connect authentication.

    Uses the garth library for OAuth-based authentication with Garmin Connect.
    Supports saving and loading session tokens for persistent authentication.
    """

    DEFAULT_TOKEN_DIR = Path.home() / ".garmer"
    DEFAULT_TOKEN_FILE = "garmin_tokens"

    def __init__(
        self,
        token_dir: Path | str | None = None,
        token_file: str | None = None,
    ):
        """
        Initialize the authentication handler.

        Args:
            token_dir: Directory to store authentication tokens.
                      Defaults to ~/.garmer
            token_file: Name of the token file. Defaults to 'garmin_tokens'
        """
        self.token_dir = Path(token_dir) if token_dir else self.DEFAULT_TOKEN_DIR
        self.token_file = token_file or self.DEFAULT_TOKEN_FILE
        self._is_authenticated = False

    @property
    def token_path(self) -> Path:
        """Get the full path to the token file."""
        return self.token_dir / self.token_file

    @property
    def is_authenticated(self) -> bool:
        """Check if currently authenticated."""
        return self._is_authenticated

    def login(self, email: str, password: str, save_tokens: bool = True) -> bool:
        """
        Authenticate with Garmin Connect using email and password.

        Args:
            email: Garmin Connect email address
            password: Garmin Connect password
            save_tokens: Whether to save tokens for future use

        Returns:
            True if authentication was successful

        Raises:
            AuthenticationError: If authentication fails
        """
        try:
            logger.info("Attempting to log in to Garmin Connect...")
            garth.login(email, password)
            self._is_authenticated = True
            logger.info("Successfully logged in to Garmin Connect")

            if save_tokens:
                self.save_tokens()

            return True

        except GarthHTTPError as e:
            logger.error(f"HTTP error during login: {e}")
            raise AuthenticationError(f"Failed to authenticate: {e}") from e
        except GarthException as e:
            logger.error(f"Garth error during login: {e}")
            raise AuthenticationError(f"Authentication error: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error during login: {e}")
            raise AuthenticationError(f"Unexpected authentication error: {e}") from e

    def save_tokens(self) -> None:
        """
        Save authentication tokens to disk.

        Creates the token directory if it doesn't exist.
        """
        try:
            self.token_dir.mkdir(parents=True, exist_ok=True)
            garth.save(self.token_path)
            logger.info(f"Saved authentication tokens to {self.token_path}")
        except Exception as e:
            logger.warning(f"Failed to save tokens: {e}")

    def load_tokens(self) -> bool:
        """
        Load authentication tokens from disk.

        Returns:
            True if tokens were loaded successfully and are valid
        """
        if not self.token_path.exists():
            logger.debug(f"No token file found at {self.token_path}")
            return False

        try:
            garth.resume(self.token_path)
            self._is_authenticated = True
            logger.info("Successfully loaded authentication tokens")
            return True
        except GarthException as e:
            logger.warning(f"Failed to load tokens: {e}")
            return False
        except Exception as e:
            logger.warning(f"Unexpected error loading tokens: {e}")
            return False

    def logout(self, delete_tokens: bool = True) -> None:
        """
        Log out and optionally delete saved tokens.

        Args:
            delete_tokens: Whether to delete the saved token file
        """
        self._is_authenticated = False

        if delete_tokens and self.token_path.exists():
            try:
                self.token_path.unlink()
                logger.info("Deleted authentication tokens")
            except Exception as e:
                logger.warning(f"Failed to delete tokens: {e}")

    def ensure_authenticated(self) -> None:
        """
        Ensure we have valid authentication.

        First tries to load saved tokens, then raises an error if not authenticated.

        Raises:
            AuthenticationError: If not authenticated and no saved tokens
        """
        if self._is_authenticated:
            return

        if self.load_tokens():
            return

        raise AuthenticationError(
            "Not authenticated. Please call login() with your credentials first."
        )

    def refresh_if_needed(self) -> bool:
        """
        Refresh the authentication token if needed.

        Returns:
            True if refresh was successful or not needed
        """
        try:
            # garth handles token refresh automatically
            # This method can be called to ensure tokens are current
            if self._is_authenticated:
                self.save_tokens()  # Save refreshed tokens
            return True
        except GarthException as e:
            logger.warning(f"Failed to refresh token: {e}")
            self._is_authenticated = False
            return False

    def get_client(self) -> garth.Client:
        """
        Get the underlying garth client for direct API calls.

        Returns:
            The garth Client instance

        Raises:
            AuthenticationError: If not authenticated
        """
        self.ensure_authenticated()
        return garth.client

    def request(
        self,
        method: str,
        endpoint: str,
        api_base: str = "connectapi",
        **kwargs: Any,
    ) -> Any:
        """
        Make an authenticated request to the Garmin Connect API.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            api_base: API base to use (connectapi, gcs, etc.)
            **kwargs: Additional arguments passed to the request

        Returns:
            The response data

        Raises:
            AuthenticationError: If not authenticated
            SessionExpiredError: If the session has expired
        """
        self.ensure_authenticated()

        try:
            if api_base == "connectapi":
                response = garth.connectapi(endpoint, method=method, **kwargs)
            else:
                # For other APIs, use the generic request
                client = garth.client
                response = client.request(method, api_base, endpoint, **kwargs)
            return response
        except GarthHTTPError as e:
            if e.status == 401:
                self._is_authenticated = False
                raise SessionExpiredError("Session expired. Please log in again.") from e
            raise
        except GarthException as e:
            logger.error(f"API request failed: {e}")
            raise


def create_auth(
    email: str | None = None,
    password: str | None = None,
    token_dir: Path | str | None = None,
    auto_login: bool = True,
) -> GarminAuth:
    """
    Create and optionally authenticate a GarminAuth instance.

    This is a convenience function that:
    1. Creates a GarminAuth instance
    2. Tries to load saved tokens
    3. If no saved tokens and credentials provided, performs login

    Args:
        email: Garmin Connect email (optional if tokens are saved)
        password: Garmin Connect password (optional if tokens are saved)
        token_dir: Directory for token storage
        auto_login: Whether to automatically login if credentials provided

    Returns:
        An authenticated GarminAuth instance

    Raises:
        AuthenticationError: If authentication fails
    """
    auth = GarminAuth(token_dir=token_dir)

    # Try to load existing tokens first
    if auth.load_tokens():
        logger.info("Using saved authentication tokens")
        return auth

    # If no saved tokens and credentials provided, try to login
    if auto_login and email and password:
        auth.login(email, password)
        return auth

    # Return unauthenticated auth instance
    return auth
```

### src/garmer/cli.py

```python
"""Command-line interface for Garmer."""

import argparse
import getpass
import json
import logging
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from garmer.auth import AuthenticationError
from garmer.client import GarminClient
from garmer.config import load_config

logger = logging.getLogger(__name__)


def _get_package_root() -> Path | None:
    """Get the root directory of the garmer package (where .git lives)."""
    # First, try walking up from this file's location (works for editable installs)
    current = Path(__file__).resolve().parent
    for _ in range(5):  # Walk up at most 5 levels
        if (current / ".git").exists():
            return current
        current = current.parent

    # Check common source locations
    common_locations = [
        Path.home() / ".openclaw" / "skills" / "garmer",
        Path.home() / "Desktop" / "code" / "garmer",
        Path.home() / "code" / "garmer",
        Path.home() / "projects" / "garmer",
    ]

    for location in common_locations:
        if (location / ".git").exists():
            return location

    # Try to find from pip's direct_url.json (for editable installs)
    try:
        import importlib.metadata

        dist = importlib.metadata.distribution("garmer")
        direct_url_file = dist._path.parent / "direct_url.json"  # type: ignore
        if direct_url_file.exists():
            import json

            with open(direct_url_file) as f:
                data = json.load(f)
                if "url" in data and data["url"].startswith("file://"):
                    source_path = Path(data["url"].replace("file://", ""))
                    if (source_path / ".git").exists():
                        return source_path
    except Exception:
        pass

    return None


def setup_logging(verbose: bool = False) -> None:
    """Set up logging for CLI."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(levelname)s: %(message)s",
    )


def cmd_login(args: argparse.Namespace) -> int:
    """Handle login command."""
    email = args.email or input("Garmin Connect email: ")
    password = args.password or getpass.getpass("Garmin Connect password: ")

    try:
        client = GarminClient.from_credentials(
            email=email,
            password=password,
            save_tokens=True,
        )
        print("Successfully logged in and saved authentication tokens.")
        return 0
    except AuthenticationError as e:
        print(f"Login failed: {e}", file=sys.stderr)
        return 1


def cmd_logout(args: argparse.Namespace) -> int:
    """Handle logout command."""
    config = load_config()
    token_path = config.token_dir / config.token_file

    if token_path.exists():
        token_path.unlink()
        print("Logged out and deleted saved tokens.")
    else:
        print("No saved tokens found.")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    """Handle status command."""
    try:
        client = GarminClient.from_saved_tokens()
        profile = client.get_user_profile()
        if profile:
            print(f"Logged in as: {profile.display_name or profile.email}")
            print(f"User ID: {profile.profile_id}")
        else:
            print("Authenticated but could not retrieve profile.")
        return 0
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' to authenticate.")
        return 1


def cmd_summary(args: argparse.Namespace) -> int:
    """Handle summary command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    # Default to yesterday to avoid timezone issues and ensure complete data
    target_date = args.date or (date.today() - timedelta(days=1))
    if isinstance(target_date, str):
        target_date = datetime.strptime(target_date, "%Y-%m-%d").date()

    summary = client.get_daily_summary(target_date)

    # Optionally fetch sleep data for a complete picture
    sleep = None
    if args.with_sleep:
        sleep = client.get_sleep(target_date)

    if not summary:
        if args.json:
            print(json.dumps({"date": str(target_date), "error": "No data available"}))
        else:
            print(f"No data available for {target_date}")
        return 1

    # JSON output for programmatic access (OpenClaw, scripts, etc.)
    if args.json:
        data = {
            "date": str(target_date),
            "steps": {
                "total": summary.total_steps,
                "goal": summary.daily_step_goal,
                "goal_percentage": round(summary.step_goal_percentage, 1),
                "goal_reached": summary.total_steps >= summary.daily_step_goal,
            },
            "distance_km": round(summary.total_distance_meters / 1000, 2),
            "calories": {
                "total": summary.total_kilocalories,
                "active": summary.active_kilocalories,
                "bmr": summary.bmr_kilocalories,
            },
            "floors": {
                "ascended": summary.floors_ascended,
                "descended": summary.floors_descended,
                "goal": summary.floors_ascended_goal,
            },
            "heart_rate": {
                "resting": summary.resting_heart_rate,
                "min": summary.min_heart_rate,
                "max": summary.max_heart_rate,
                "avg": summary.avg_heart_rate,
            },
            "stress": {
                "avg": summary.avg_stress_level,
                "max": summary.max_stress_level,
            },
            "body_battery": {
                "current": summary.body_battery_most_recent_value,
                "high": summary.body_battery_highest_value,
                "low": summary.body_battery_lowest_value,
                "charged": summary.body_battery_charged_value,
                "drained": summary.body_battery_drained_value,
                "net_change": summary.body_battery_net_change,
            },
            "intensity_minutes": {
                "moderate": summary.moderate_intensity_minutes,
                "vigorous": summary.vigorous_intensity_minutes,
                "total": summary.total_intensity_minutes,
                "goal": summary.intensity_minutes_goal,
            },
            "respiration": {
                "avg_waking": summary.avg_waking_respiration_value,
                "highest": summary.highest_respiration_value,
                "lowest": summary.lowest_respiration_value,
            },
            "spo2": {
                "avg": summary.avg_spo2_value,
                "lowest": summary.lowest_spo2_value,
                "latest": summary.latest_spo2_value,
            },
            "hrv_status": summary.hrv_status,
            "activity_time": {
                "highly_active_hours": round(summary.highly_active_seconds / 3600, 2),
                "active_hours": round(summary.active_seconds / 3600, 2),
                "sedentary_hours": round(summary.sedentary_seconds / 3600, 2),
            },
            "activities_count": summary.activities_count,
        }
        if sleep:
            data["sleep"] = {
                "total_hours": round(sleep.total_sleep_hours, 2),
                "deep_hours": round(sleep.deep_sleep_hours, 2),
                "light_hours": round(sleep.light_sleep_hours, 2),
                "rem_hours": round(sleep.rem_sleep_hours, 2),
                "awake_hours": round(sleep.awake_hours, 2),
                "score": sleep.overall_score,
                "avg_hr": sleep.avg_sleep_heart_rate,
                "avg_hrv": sleep.avg_hrv,
            }
        print(json.dumps(data, indent=2))
        return 0

    # Human-readable output
    print(f"\n=== Daily Summary for {target_date} ===\n")

    # Steps with goal percentage
    step_pct = summary.step_goal_percentage
    step_status = "achieved" if step_pct >= 100 else f"{step_pct:.0f}%"
    print(
        f"Steps: {summary.total_steps:,} / {summary.daily_step_goal:,} ({step_status})"
    )
    print(f"Distance: {summary.total_distance_meters / 1000:.2f} km")

    # Calories
    print(
        f"Calories: {summary.total_kilocalories:,} (Active: {summary.active_kilocalories:,}, BMR: {summary.bmr_kilocalories:,})"
    )

    # Floors with goal
    floors_pct = (
        (summary.floors_ascended / summary.floors_ascended_goal * 100)
        if summary.floors_ascended_goal > 0
        else 0
    )
    print(
        f"Floors: {summary.floors_ascended:.0f} / {summary.floors_ascended_goal} ({floors_pct:.0f}%)"
    )

    # Heart rate
    hr_parts = []
    if summary.resting_heart_rate:
        hr_parts.append(f"Resting: {summary.resting_heart_rate}")
    if summary.min_heart_rate and summary.max_heart_rate:
        hr_parts.append(f"Range: {summary.min_heart_rate}-{summary.max_heart_rate}")
    if summary.avg_heart_rate:
        hr_parts.append(f"Avg: {summary.avg_heart_rate}")
    if hr_parts:
        print(f"Heart Rate: {', '.join(hr_parts)} bpm")

    # Stress
    if summary.avg_stress_level:
        stress_label = _stress_level_label(summary.avg_stress_level)
        print(f"Stress: {summary.avg_stress_level} avg ({stress_label})", end="")
        if summary.max_stress_level:
            print(f", {summary.max_stress_level} max")
        else:
            print()

    # Body battery with details
    if summary.body_battery_most_recent_value:
        bb_parts = [f"Current: {summary.body_battery_most_recent_value}"]
        if summary.body_battery_highest_value and summary.body_battery_lowest_value:
            bb_parts.append(
                f"Range: {summary.body_battery_lowest_value}-{summary.body_battery_highest_value}"
            )
        if summary.body_battery_net_change is not None:
            sign = "+" if summary.body_battery_net_change >= 0 else ""
            bb_parts.append(f"Net: {sign}{summary.body_battery_net_change}")
        print(f"Body Battery: {', '.join(bb_parts)}")

    # Intensity minutes with goal
    total_intensity = summary.total_intensity_minutes
    intensity_pct = (
        (total_intensity / summary.intensity_minutes_goal * 100)
        if summary.intensity_minutes_goal > 0
        else 0
    )
    print(
        f"Intensity: {summary.moderate_intensity_minutes} moderate + {summary.vigorous_intensity_minutes} vigorous "
        f"= {total_intensity} total ({intensity_pct:.0f}% of {summary.intensity_minutes_goal} goal)"
    )

    # Respiration
    if summary.avg_waking_respiration_value:
        print(
            f"Respiration: {summary.avg_waking_respiration_value:.1f} breaths/min avg"
        )

    # SpO2
    if summary.avg_spo2_value:
        spo2_str = f"SpO2: {summary.avg_spo2_value:.0f}% avg"
        if summary.lowest_spo2_value:
            spo2_str += f", {summary.lowest_spo2_value:.0f}% lowest"
        print(spo2_str)

    # HRV status
    if summary.hrv_status:
        print(f"HRV Status: {summary.hrv_status}")

    # Activity time breakdown
    if summary.highly_active_seconds > 0 or summary.active_seconds > 0:
        active_mins = summary.highly_active_seconds // 60
        light_active_mins = summary.active_seconds // 60
        sedentary_hrs = summary.sedentary_seconds / 3600
        print(
            f"Activity: {active_mins} min highly active, {light_active_mins} min active, "
            f"{sedentary_hrs:.1f} hrs sedentary"
        )

    # Activities count
    if summary.activities_count > 0:
        print(f"Recorded Activities: {summary.activities_count}")

    # Sleep (if requested)
    if sleep:
        print(f"\n--- Last Night's Sleep ---")
        print(f"Total: {sleep.total_sleep_hours:.1f} hrs")
        print(
            f"Stages: {sleep.deep_sleep_hours:.1f}h deep, {sleep.light_sleep_hours:.1f}h light, "
            f"{sleep.rem_sleep_hours:.1f}h REM"
        )
        if sleep.overall_score:
            print(f"Score: {sleep.overall_score}")
        if sleep.avg_hrv:
            print(f"Avg HRV: {sleep.avg_hrv:.0f} ms")

    return 0


def _stress_level_label(level: int) -> str:
    """Convert stress level to descriptive label."""
    if level <= 25:
        return "rest"
    elif level <= 50:
        return "low"
    elif level <= 75:
        return "medium"
    else:
        return "high"


def cmd_sleep(args: argparse.Namespace) -> int:
    """Handle sleep command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    # Default to yesterday to avoid timezone issues and ensure complete data
    target_date = args.date or (date.today() - timedelta(days=1))
    if isinstance(target_date, str):
        target_date = datetime.strptime(target_date, "%Y-%m-%d").date()

    sleep = client.get_sleep(target_date)
    if sleep:
        print(f"\n=== Sleep Data for night ending {target_date} ===\n")
        print(f"Total Sleep: {sleep.total_sleep_hours:.1f} hours")
        print(
            f"Deep Sleep: {sleep.deep_sleep_hours:.1f} hours ({sleep.deep_sleep_percentage:.1f}%)"
        )
        print(f"Light Sleep: {sleep.light_sleep_hours:.1f} hours")
        print(
            f"REM Sleep: {sleep.rem_sleep_hours:.1f} hours ({sleep.rem_sleep_percentage:.1f}%)"
        )

        if sleep.overall_score:
            print(f"\nSleep Score: {sleep.overall_score}")

        if sleep.avg_sleep_heart_rate:
            print(f"Avg HR: {sleep.avg_sleep_heart_rate} bpm")

        if sleep.avg_hrv:
            print(f"Avg HRV: {sleep.avg_hrv:.1f} ms")

        efficiency = sleep.sleep_efficiency
        if efficiency:
            print(f"Sleep Efficiency: {efficiency:.1f}%")
    else:
        print(f"No sleep data available for {target_date}")

    return 0


def cmd_activities(args: argparse.Namespace) -> int:
    """Handle activities command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    # Get activities - either for a specific date or recent
    if args.date:
        target_date = args.date
        if isinstance(target_date, str):
            target_date = datetime.strptime(target_date, "%Y-%m-%d").date()
        activities = client._activities.get_activities_for_date(target_date)
        title = f"Activities for {target_date}"
    else:
        activities = client.get_recent_activities(limit=args.limit)
        title = f"Recent Activities ({len(activities)})"

    if not activities:
        if args.json:
            print(json.dumps({"activities": [], "count": 0}))
        else:
            print("No activities found.")
        return 0

    # JSON output
    if args.json:
        data = {
            "count": len(activities),
            "activities": [_activity_to_dict(a) for a in activities],
        }
        print(json.dumps(data, indent=2, default=str))
        return 0

    # Human-readable output
    print(f"\n=== {title} ===\n")
    for activity in activities:
        _print_activity_brief(activity)
        print()

    return 0


def cmd_activity(args: argparse.Namespace) -> int:
    """Handle single activity detail command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    # Get activity - by ID or latest
    if args.id:
        activity = client.get_activity(args.id)
        if not activity:
            print(f"Activity {args.id} not found.", file=sys.stderr)
            return 1
    else:
        # Get latest activity
        activities = client.get_recent_activities(limit=1)
        if not activities:
            print("No activities found.", file=sys.stderr)
            return 1
        activity = activities[0]

    # Get additional details if requested
    laps = []
    hr_zones = None
    if args.laps:
        laps = client._activities.get_activity_laps(activity.activity_id)
    if args.zones:
        hr_zones = client._activities.get_activity_hr_zones(activity.activity_id)

    # JSON output
    if args.json:
        data = _activity_to_dict(activity, detailed=True)
        if laps:
            data["laps"] = [_lap_to_dict(lap) for lap in laps]
        if hr_zones:
            data["hr_zones"] = hr_zones
        print(json.dumps(data, indent=2, default=str))
        return 0

    # Human-readable output
    _print_activity_detailed(activity, laps, hr_zones)
    return 0


def _activity_to_dict(activity, detailed: bool = False) -> dict:
    """Convert activity to dictionary for JSON output."""
    data = {
        "id": activity.activity_id,
        "name": activity.activity_name,
        "type": activity.activity_type_key,
        "date": str(activity.start_time),
        "duration_minutes": round(activity.duration_minutes, 1),
        "distance_km": (
            round(activity.distance_km, 2) if activity.distance_meters > 0 else None
        ),
        "calories": int(activity.calories),
        "heart_rate": {
            "avg": activity.avg_heart_rate,
            "max": activity.max_heart_rate,
            "min": activity.min_heart_rate,
        },
    }

    if detailed or activity.elevation_gain:
        data["elevation"] = {
            "gain": activity.elevation_gain,
            "loss": activity.elevation_loss,
            "min": activity.min_elevation,
            "max": activity.max_elevation,
        }

    if activity.pace_per_km:
        data["pace_min_per_km"] = round(activity.pace_per_km, 2)

    if activity.aerobic_training_effect or activity.anaerobic_training_effect:
        data["training_effect"] = {
            "aerobic": activity.aerobic_training_effect,
            "anaerobic": activity.anaerobic_training_effect,
            "label": activity.training_effect_label,
        }

    if activity.avg_cadence:
        data["cadence"] = {
            "avg": activity.avg_cadence,
            "max": activity.max_cadence,
        }

    if activity.avg_power:
        data["power"] = {
            "avg": activity.avg_power,
            "max": activity.max_power,
            "normalized": activity.normalized_power,
        }

    if activity.steps:
        data["steps"] = activity.steps

    # Swimming metrics
    if activity.total_strokes:
        data["swimming"] = {
            "total_strokes": activity.total_strokes,
            "avg_strokes": activity.avg_stroke_count,
            "pool_length": activity.pool_length,
            "avg_swolf": activity.avg_swolf,
        }

    return data


def _lap_to_dict(lap) -> dict:
    """Convert lap to dictionary."""
    return {
        "lap_number": lap.lap_number,
        "duration_seconds": lap.duration_seconds,
        "distance_meters": lap.distance_meters,
        "calories": lap.calories,
        "avg_hr": lap.avg_heart_rate,
        "max_hr": lap.max_heart_rate,
        "avg_speed": lap.avg_speed,
        "elevation_gain": lap.elevation_gain,
    }


def _print_activity_brief(activity) -> None:
    """Print brief activity summary."""
    print(f"[{activity.activity_type_key}] {activity.activity_name}")
    print(f"  Date: {activity.start_time}")
    print(f"  Duration: {activity.duration_minutes:.1f} min")
    if activity.distance_meters > 0:
        print(f"  Distance: {activity.distance_km:.2f} km", end="")
        if activity.pace_per_km:
            pace_min = int(activity.pace_per_km)
            pace_sec = int((activity.pace_per_km - pace_min) * 60)
            print(f" ({pace_min}:{pace_sec:02d}/km)")
        else:
            print()
    print(f"  Calories: {activity.calories:.0f}")
    if activity.avg_heart_rate:
        hr_str = f"  HR: {activity.avg_heart_rate} avg"
        if activity.max_heart_rate:
            hr_str += f", {activity.max_heart_rate} max"
        print(hr_str)
    if activity.aerobic_training_effect:
        print(
            f"  Training Effect: {activity.aerobic_training_effect:.1f} aerobic", end=""
        )
        if activity.anaerobic_training_effect:
            print(f", {activity.anaerobic_training_effect:.1f} anaerobic")
        else:
            print()


def _print_activity_detailed(activity, laps: list, hr_zones: dict | None) -> None:
    """Print detailed activity information."""
    print(f"\n=== {activity.activity_name} ===")
    print(f"Type: {activity.activity_type_key}")
    print(f"Date: {activity.start_time}")
    print(f"ID: {activity.activity_id}")

    print(f"\n--- Performance ---")
    # Duration
    duration_mins = activity.duration_minutes
    if duration_mins >= 60:
        hours = int(duration_mins // 60)
        mins = int(duration_mins % 60)
        print(f"Duration: {hours}h {mins}m")
    else:
        print(f"Duration: {duration_mins:.1f} min")

    # Distance and pace
    if activity.distance_meters > 0:
        print(
            f"Distance: {activity.distance_km:.2f} km ({activity.distance_miles:.2f} mi)"
        )
        if activity.pace_per_km:
            pace_min = int(activity.pace_per_km)
            pace_sec = int((activity.pace_per_km - pace_min) * 60)
            print(f"Pace: {pace_min}:{pace_sec:02d}/km")

    # Speed
    if activity.avg_speed:
        avg_speed_kmh = activity.avg_speed * 3.6  # m/s to km/h
        print(f"Speed: {avg_speed_kmh:.1f} km/h avg", end="")
        if activity.max_speed:
            max_speed_kmh = activity.max_speed * 3.6
            print(f", {max_speed_kmh:.1f} km/h max")
        else:
            print()

    print(f"Calories: {activity.calories:.0f} ({activity.active_calories:.0f} active)")

    # Heart rate
    if activity.avg_heart_rate:
        print(f"\n--- Heart Rate ---")
        print(f"Average: {activity.avg_heart_rate} bpm")
        if activity.max_heart_rate:
            print(f"Max: {activity.max_heart_rate} bpm")
        if activity.min_heart_rate:
            print(f"Min: {activity.min_heart_rate} bpm")

    # Elevation
    if activity.elevation_gain:
        print(f"\n--- Elevation ---")
        print(f"Gain: {activity.elevation_gain:.0f} m")
        if activity.elevation_loss:
            print(f"Loss: {activity.elevation_loss:.0f} m")
        if activity.min_elevation and activity.max_elevation:
            print(
                f"Range: {activity.min_elevation:.0f} - {activity.max_elevation:.0f} m"
            )

    # Training effect
    if activity.aerobic_training_effect:
        print(f"\n--- Training Effect ---")
        print(f"Aerobic: {activity.aerobic_training_effect:.1f}")
        if activity.anaerobic_training_effect:
            print(f"Anaerobic: {activity.anaerobic_training_effect:.1f}")
        if activity.training_effect_label:
            print(f"Label: {activity.training_effect_label}")

    # Cadence
    if activity.avg_cadence:
        print(f"\n--- Cadence ---")
        print(f"Average: {activity.avg_cadence:.0f} spm")
        if activity.max_cadence:
            print(f"Max: {activity.max_cadence:.0f} spm")

    # Power
    if activity.avg_power:
        print(f"\n--- Power ---")
        print(f"Average: {activity.avg_power:.0f} W")
        if activity.max_power:
            print(f"Max: {activity.max_power:.0f} W")
        if activity.normalized_power:
            print(f"Normalized: {activity.normalized_power:.0f} W")

    # Steps
    if activity.steps:
        print(f"\nSteps: {activity.steps:,}")

    # Swimming
    if activity.total_strokes:
        print(f"\n--- Swimming ---")
        print(f"Total Strokes: {activity.total_strokes}")
        if activity.avg_stroke_count:
            print(f"Avg Strokes/Length: {activity.avg_stroke_count:.1f}")
        if activity.avg_swolf:
            print(f"Avg SWOLF: {activity.avg_swolf:.0f}")
        if activity.pool_length:
            print(f"Pool Length: {activity.pool_length:.0f} m")

    # HR Zones
    if hr_zones:
        print(f"\n--- HR Zones ---")
        if isinstance(hr_zones, list):
            for zone in hr_zones:
                zone_num = zone.get("zoneNumber", "?")
                seconds = zone.get("secsInZone", 0)
                mins = seconds // 60
                print(f"Zone {zone_num}: {mins} min")

    # Laps
    if laps:
        print(f"\n--- Laps ({len(laps)}) ---")
        for lap in laps:
            lap_dist = lap.distance_meters / 1000 if lap.distance_meters else 0
            lap_dur = lap.duration_seconds / 60 if lap.duration_seconds else 0
            print(
                f"Lap {lap.lap_number + 1}: {lap_dist:.2f} km in {lap_dur:.1f} min",
                end="",
            )
            if lap.avg_heart_rate:
                print(f" @ {lap.avg_heart_rate} bpm")
            else:
                print()


def cmd_snapshot(args: argparse.Namespace) -> int:
    """Handle health snapshot command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    # Default to yesterday to avoid timezone issues and ensure complete data
    target_date = args.date or (date.today() - timedelta(days=1))
    if isinstance(target_date, str):
        target_date = datetime.strptime(target_date, "%Y-%m-%d").date()

    snapshot = client.get_health_snapshot(target_date)

    if args.json:
        print(json.dumps(snapshot, indent=2, default=str))
    else:
        print(f"\n=== Health Snapshot for {target_date} ===\n")

        if snapshot.get("steps"):
            steps = snapshot["steps"]
            print(f"Steps: {steps['total']:,} / {steps['goal']:,}")

        if snapshot.get("sleep"):
            sleep = snapshot["sleep"]
            print(f"Sleep Score: {sleep.get('overall_score', 'N/A')}")

        if snapshot.get("heart_rate"):
            hr = snapshot["heart_rate"]
            print(f"Resting HR: {hr.get('resting', 'N/A')} bpm")

        if snapshot.get("stress"):
            stress = snapshot["stress"]
            print(f"Avg Stress: {stress.get('avg_level', 'N/A')}")

        if snapshot.get("hydration"):
            hydration = snapshot["hydration"]
            print(f"Hydration: {hydration.get('goal_percentage', 0):.0f}% of goal")

    return 0


def cmd_export(args: argparse.Namespace) -> int:
    """Handle export command."""
    try:
        client = GarminClient.from_saved_tokens()
    except AuthenticationError:
        print("Not logged in. Use 'garmer login' first.", file=sys.stderr)
        return 1

    end_date = args.end_date or date.today()
    if isinstance(end_date, str):
        end_date = datetime.strptime(end_date, "%Y-%m-%d").date()

    start_date = args.start_date
    if start_date:
        if isinstance(start_date, str):
            start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
    else:
        start_date = end_date - timedelta(days=args.days - 1)

    print(f"Exporting data from {start_date} to {end_date}...")

    data = client.export_data(
        start_date=start_date,
        end_date=end_date,
        include_activities=True,
        include_sleep=True,
        include_daily=True,
    )

    output_path = (
        Path(args.output)
        if args.output
        else Path(f"garmin_export_{start_date}_{end_date}.json")
    )

    with open(output_path, "w") as f:
        json.dump(data, f, indent=2, default=str)

    print(f"Exported data to {output_path}")
    return 0


def cmd_update(args: argparse.Namespace) -> int:
    """Handle update command - pull latest changes from git."""
    package_root = _get_package_root()

    if not package_root:
        print("Could not find garmer package root directory.", file=sys.stderr)
        print("Make sure garmer is installed from a git repository.", file=sys.stderr)
        return 1

    print(f"Updating garmer from {package_root}...")

    try:
        # Fetch first to see what's available
        subprocess.run(
            ["git", "fetch"],
            cwd=package_root,
            check=True,
            capture_output=True,
        )

        # Check if there are updates
        result = subprocess.run(
            ["git", "status", "-uno"],
            cwd=package_root,
            check=True,
            capture_output=True,
            text=True,
        )

        if "Your branch is up to date" in result.stdout:
            print("Already up to date.")
            return 0

        # Show what will change
        log_result = subprocess.run(
            ["git", "log", "--oneline", "HEAD..@{u}"],
            cwd=package_root,
            capture_output=True,
            text=True,
        )
        if log_result.stdout.strip():
            print("\nIncoming changes:")
            print(log_result.stdout)

        # Pull the changes
        pull_result = subprocess.run(
            ["git", "pull", "--ff-only"],
            cwd=package_root,
            check=True,
            capture_output=True,
            text=True,
        )

        print(pull_result.stdout)
        print(
            "Update complete! Changes will take effect immediately (editable install)."
        )
        return 0

    except subprocess.CalledProcessError as e:
        print(f"Git error: {e.stderr if e.stderr else e}", file=sys.stderr)
        return 1
    except FileNotFoundError:
        print("Git is not installed or not in PATH.", file=sys.stderr)
        return 1


def cmd_version(args: argparse.Namespace) -> int:
    """Handle version command."""
    from garmer import __version__

    print(f"garmer {__version__}")

    package_root = _get_package_root()
    if package_root:
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--short", "HEAD"],
                cwd=package_root,
                capture_output=True,
                text=True,
            )
            if result.returncode == 0:
                print(f"git: {result.stdout.strip()}")
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass

    return 0


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser."""
    parser = argparse.ArgumentParser(
        prog="garmer",
        description="Garmin data extraction tool for MoltBot integration",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable verbose output"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Login command
    login_parser = subparsers.add_parser("login", help="Login to Garmin Connect")
    login_parser.add_argument("-e", "--email", help="Garmin Connect email")
    login_parser.add_argument("-p", "--password", help="Garmin Connect password")

    # Logout command
    subparsers.add_parser("logout", help="Logout and delete saved tokens")

    # Status command
    subparsers.add_parser("status", help="Show authentication status")

    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Show daily summary")
    summary_parser.add_argument(
        "-d", "--date", help="Date (YYYY-MM-DD), defaults to yesterday"
    )
    summary_parser.add_argument(
        "--json", action="store_true", help="Output as JSON (for scripts/AI agents)"
    )
    summary_parser.add_argument(
        "-s",
        "--with-sleep",
        action="store_true",
        help="Include last night's sleep data",
    )

    # Sleep command
    sleep_parser = subparsers.add_parser("sleep", help="Show sleep data")
    sleep_parser.add_argument(
        "-d", "--date", help="Date (YYYY-MM-DD), defaults to yesterday"
    )

    # Activities command (list)
    activities_parser = subparsers.add_parser(
        "activities", help="List recent activities"
    )
    activities_parser.add_argument(
        "-n", "--limit", type=int, default=10, help="Number of activities"
    )
    activities_parser.add_argument(
        "-d", "--date", help="Get activities for specific date (YYYY-MM-DD)"
    )
    activities_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # Activity command (single activity detail)
    activity_parser = subparsers.add_parser(
        "activity", help="Show detailed activity info"
    )
    activity_parser.add_argument(
        "id", type=int, nargs="?", help="Activity ID (omit for latest)"
    )
    activity_parser.add_argument("--laps", action="store_true", help="Include lap data")
    activity_parser.add_argument(
        "--zones", action="store_true", help="Include HR zone data"
    )
    activity_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # Snapshot command
    snapshot_parser = subparsers.add_parser("snapshot", help="Get health snapshot")
    snapshot_parser.add_argument(
        "-d", "--date", help="Date (YYYY-MM-DD), defaults to yesterday"
    )
    snapshot_parser.add_argument("--json", action="store_true", help="Output as JSON")

    # Export command
    export_parser = subparsers.add_parser("export", help="Export data to file")
    export_parser.add_argument("-s", "--start-date", help="Start date (YYYY-MM-DD)")
    export_parser.add_argument("-e", "--end-date", help="End date (YYYY-MM-DD)")
    export_parser.add_argument(
        "-n", "--days", type=int, default=7, help="Number of days (if no start date)"
    )
    export_parser.add_argument("-o", "--output", help="Output file path")

    # Update command
    subparsers.add_parser("update", help="Update garmer to latest version (git pull)")

    # Version command
    subparsers.add_parser("version", help="Show version information")

    return parser


def main() -> int:
    """Main entry point for CLI."""
    parser = create_parser()
    args = parser.parse_args()

    setup_logging(args.verbose)

    if args.command is None:
        parser.print_help()
        return 0

    commands = {
        "login": cmd_login,
        "logout": cmd_logout,
        "status": cmd_status,
        "summary": cmd_summary,
        "sleep": cmd_sleep,
        "activities": cmd_activities,
        "activity": cmd_activity,
        "snapshot": cmd_snapshot,
        "export": cmd_export,
        "update": cmd_update,
        "version": cmd_version,
    }

    handler = commands.get(args.command)
    if handler:
        return handler(args)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### src/garmer/client.py

```python
"""
Main Garmin Client for MoltBot integration.

This module provides the primary interface for extracting health and fitness
data from Garmin Connect.
"""

import logging
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

from garmer.auth import GarminAuth, create_auth
from garmer.extractors import (
    ActivityExtractor,
    BodyExtractor,
    DailyExtractor,
    HeartRateExtractor,
    SleepExtractor,
    StepsExtractor,
    StressExtractor,
    UserExtractor,
)
from garmer.models import (
    Activity,
    BodyComposition,
    DailySummary,
    HeartRateData,
    HydrationData,
    RespirationData,
    SleepData,
    StepsData,
    StressData,
    UserProfile,
    Weight,
)

logger = logging.getLogger(__name__)


class GarminClient:
    """
    Main client for Garmin data extraction.

    This class provides a unified interface for authenticating with Garmin Connect
    and extracting various health and fitness data. It's designed to be used as
    an integration for MoltBot.

    Example usage:
        ```python
        # Initialize and login
        client = GarminClient()
        client.login("email@example.com", "password")

        # Or use saved tokens
        client = GarminClient.from_saved_tokens()

        # Get today's summary
        summary = client.get_daily_summary()

        # Get comprehensive health snapshot
        snapshot = client.get_health_snapshot()
        ```
    """

    def __init__(
        self,
        auth: GarminAuth | None = None,
        token_dir: Path | str | None = None,
    ):
        """
        Initialize the Garmin client.

        Args:
            auth: Optional pre-configured GarminAuth instance
            token_dir: Directory to store authentication tokens
        """
        self.auth = auth or GarminAuth(token_dir=token_dir)

        # Initialize extractors (they will be lazily authenticated)
        self._activities = ActivityExtractor(self.auth)
        self._sleep = SleepExtractor(self.auth)
        self._heart_rate = HeartRateExtractor(self.auth)
        self._stress = StressExtractor(self.auth)
        self._steps = StepsExtractor(self.auth)
        self._daily = DailyExtractor(self.auth)
        self._body = BodyExtractor(self.auth)
        self._user = UserExtractor(self.auth)

    @classmethod
    def from_credentials(
        cls,
        email: str,
        password: str,
        token_dir: Path | str | None = None,
        save_tokens: bool = True,
    ) -> "GarminClient":
        """
        Create a client and login with credentials.

        Args:
            email: Garmin Connect email
            password: Garmin Connect password
            token_dir: Directory for token storage
            save_tokens: Whether to save tokens for future use

        Returns:
            Authenticated GarminClient instance
        """
        auth = GarminAuth(token_dir=token_dir)
        auth.login(email, password, save_tokens=save_tokens)
        return cls(auth=auth)

    @classmethod
    def from_saved_tokens(
        cls,
        token_dir: Path | str | None = None,
    ) -> "GarminClient":
        """
        Create a client using saved authentication tokens.

        Args:
            token_dir: Directory containing saved tokens

        Returns:
            GarminClient instance (may not be authenticated if no tokens found)

        Raises:
            AuthenticationError: If no saved tokens are found
        """
        auth = create_auth(token_dir=token_dir)
        if not auth.is_authenticated:
            from garmer.auth import AuthenticationError
            raise AuthenticationError(
                "No saved tokens found. Please login with credentials first."
            )
        return cls(auth=auth)

    def login(
        self,
        email: str,
        password: str,
        save_tokens: bool = True,
    ) -> bool:
        """
        Login to Garmin Connect.

        Args:
            email: Garmin Connect email
            password: Garmin Connect password
            save_tokens: Whether to save tokens for future use

        Returns:
            True if login was successful
        """
        return self.auth.login(email, password, save_tokens=save_tokens)

    def logout(self, delete_tokens: bool = True) -> None:
        """
        Logout and optionally delete saved tokens.

        Args:
            delete_tokens: Whether to delete saved tokens
        """
        self.auth.logout(delete_tokens=delete_tokens)

    @property
    def is_authenticated(self) -> bool:
        """Check if the client is authenticated."""
        return self.auth.is_authenticated

    # -------------------------------------------------------------------------
    # User Profile Methods
    # -------------------------------------------------------------------------

    def get_user_profile(self) -> UserProfile | None:
        """Get the user's profile information."""
        return self._user.get_profile()

    def get_user_devices(self) -> list[dict[str, Any]]:
        """Get the user's registered Garmin devices."""
        return self._user.get_devices()

    # -------------------------------------------------------------------------
    # Activity Methods
    # -------------------------------------------------------------------------

    def get_activities(
        self,
        start_date: date | datetime | str | None = None,
        end_date: date | datetime | str | None = None,
        activity_type: str | None = None,
        limit: int = 20,
    ) -> list[Activity]:
        """
        Get fitness activities.

        Args:
            start_date: Filter activities after this date
            end_date: Filter activities before this date
            activity_type: Filter by activity type
            limit: Maximum number of activities

        Returns:
            List of activities
        """
        return self._activities.get_activities(
            start_date=start_date,
            end_date=end_date,
            activity_type=activity_type,
            limit=limit,
        )

    def get_recent_activities(self, limit: int = 10) -> list[Activity]:
        """Get the most recent activities."""
        return self._activities.get_recent_activities(limit=limit)

    def get_activity(self, activity_id: int) -> Activity | None:
        """Get a specific activity by ID."""
        return self._activities.get_activity_by_id(activity_id)

    # -------------------------------------------------------------------------
    # Sleep Methods
    # -------------------------------------------------------------------------

    def get_sleep(
        self,
        target_date: date | datetime | str | None = None,
    ) -> SleepData | None:
        """
        Get sleep data for a date.

        Args:
            target_date: Date to get sleep for (defaults to today)

        Returns:
            Sleep data or None
        """
        target_date = target_date or date.today()
        return self._sleep.get_for_date(target_date)

    def get_sleep_range(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> list[SleepData]:
        """Get sleep data for a date range."""
        return self._sleep.get_for_date_range(start_date, end_date)

    def get_last_night_sleep(self) -> SleepData | None:
        """Get last night's sleep data."""
        return self._sleep.get_today()

    # -------------------------------------------------------------------------
    # Heart Rate Methods
    # -------------------------------------------------------------------------

    def get_heart_rate(
        self,
        target_date: date | datetime | str | None = None,
    ) -> HeartRateData | None:
        """
        Get heart rate data for a date.

        Args:
            target_date: Date to get HR for (defaults to today)

        Returns:
            Heart rate data or None
        """
        target_date = target_date or date.today()
        return self._heart_rate.get_for_date(target_date)

    def get_resting_heart_rate(
        self,
        target_date: date | datetime | str | None = None,
    ) -> int | None:
        """Get resting heart rate for a date."""
        target_date = target_date or date.today()
        return self._heart_rate.get_resting_heart_rate(target_date)

    # -------------------------------------------------------------------------
    # Stress Methods
    # -------------------------------------------------------------------------

    def get_stress(
        self,
        target_date: date | datetime | str | None = None,
    ) -> StressData | None:
        """
        Get stress data for a date.

        Args:
            target_date: Date to get stress for (defaults to today)

        Returns:
            Stress data or None
        """
        target_date = target_date or date.today()
        return self._stress.get_for_date(target_date)

    def get_body_battery(
        self,
        target_date: date | datetime | str | None = None,
    ) -> dict | None:
        """Get body battery data for a date."""
        target_date = target_date or date.today()
        return self._stress.get_body_battery(target_date)

    # -------------------------------------------------------------------------
    # Steps Methods
    # -------------------------------------------------------------------------

    def get_steps(
        self,
        target_date: date | datetime | str | None = None,
    ) -> StepsData | None:
        """
        Get step data for a date.

        Args:
            target_date: Date to get steps for (defaults to today)

        Returns:
            Steps data or None
        """
        target_date = target_date or date.today()
        return self._steps.get_for_date(target_date)

    def get_total_steps(
        self,
        target_date: date | datetime | str | None = None,
    ) -> int | None:
        """Get total steps for a date."""
        target_date = target_date or date.today()
        return self._steps.get_total_steps(target_date)

    # -------------------------------------------------------------------------
    # Daily Summary Methods
    # -------------------------------------------------------------------------

    def get_daily_summary(
        self,
        target_date: date | datetime | str | None = None,
    ) -> DailySummary | None:
        """
        Get daily summary for a date.

        Args:
            target_date: Date to get summary for (defaults to today)

        Returns:
            Daily summary or None
        """
        target_date = target_date or date.today()
        return self._daily.get_for_date(target_date)

    def get_weekly_summary(self) -> dict:
        """Get summary for the current week."""
        return self._daily.get_weekly_summary()

    # -------------------------------------------------------------------------
    # Body Composition Methods
    # -------------------------------------------------------------------------

    def get_weight(
        self,
        target_date: date | datetime | str | None = None,
    ) -> Weight | None:
        """Get weight for a date."""
        target_date = target_date or date.today()
        return self._body.get_weight_for_date(target_date)

    def get_latest_weight(self) -> Weight | None:
        """Get the most recent weight measurement."""
        return self._body.get_latest_weight()

    def get_body_composition(
        self,
        target_date: date | datetime | str | None = None,
    ) -> BodyComposition | None:
        """Get body composition for a date."""
        target_date = target_date or date.today()
        return self._body.get_for_date(target_date)

    def get_hydration(
        self,
        target_date: date | datetime | str | None = None,
    ) -> HydrationData | None:
        """Get hydration data for a date."""
        target_date = target_date or date.today()
        return self._body.get_hydration_for_date(target_date)

    def get_respiration(
        self,
        target_date: date | datetime | str | None = None,
    ) -> RespirationData | None:
        """Get respiration data for a date."""
        target_date = target_date or date.today()
        return self._body.get_respiration_for_date(target_date)

    # -------------------------------------------------------------------------
    # Comprehensive Health Data Methods (for MoltBot Integration)
    # -------------------------------------------------------------------------

    def get_health_snapshot(
        self,
        target_date: date | datetime | str | None = None,
    ) -> dict[str, Any]:
        """
        Get a comprehensive health snapshot for a date.

        This method is designed for MoltBot integration, providing all
        relevant health metrics in a single call.

        Args:
            target_date: Date to get snapshot for (defaults to today)

        Returns:
            Dictionary containing all health metrics
        """
        target_date = target_date or date.today()

        snapshot = {
            "date": str(target_date),
            "daily_summary": None,
            "sleep": None,
            "heart_rate": None,
            "stress": None,
            "steps": None,
            "hydration": None,
            "respiration": None,
        }

        # Get daily summary
        try:
            daily = self.get_daily_summary(target_date)
            if daily:
                snapshot["daily_summary"] = daily.to_dict()
        except Exception as e:
            logger.warning(f"Failed to get daily summary: {e}")

        # Get sleep (for the night ending on this date)
        try:
            sleep = self.get_sleep(target_date)
            if sleep:
                snapshot["sleep"] = sleep.to_dict()
        except Exception as e:
            logger.warning(f"Failed to get sleep data: {e}")

        # Get heart rate
        try:
            hr = self.get_heart_rate(target_date)
            if hr:
                snapshot["heart_rate"] = {
                    "resting": hr.resting_heart_rate,
                    "max": hr.max_heart_rate,
                    "min": hr.min_heart_rate,
                    "avg": hr.avg_heart_rate,
                }
        except Exception as e:
            logger.warning(f"Failed to get heart rate data: {e}")

        # Get stress
        try:
            stress = self.get_stress(target_date)
            if stress:
                snapshot["stress"] = {
                    "avg_level": stress.avg_stress_level,
                    "max_level": stress.max_stress_level,
                    "rest_hours": stress.rest_duration_hours,
                    "high_stress_hours": stress.high_stress_hours,
                }
        except Exception as e:
            logger.warning(f"Failed to get stress data: {e}")

        # Get steps
        try:
            steps = self.get_steps(target_date)
            if steps:
                snapshot["steps"] = {
                    "total": steps.total_steps,
                    "goal": steps.step_goal,
                    "goal_reached": steps.goal_reached,
                    "distance_km": steps.total_distance_km,
                    "floors_ascended": steps.floors_ascended,
                    "intensity_minutes": steps.total_intensity_minutes,
                }
        except Exception as e:
            logger.warning(f"Failed to get steps data: {e}")

        # Get hydration
        try:
            hydration = self.get_hydration(target_date)
            if hydration:
                snapshot["hydration"] = {
                    "intake_ml": hydration.total_intake_ml,
                    "goal_ml": hydration.goal_ml,
                    "goal_percentage": hydration.goal_percentage,
                }
        except Exception as e:
            logger.warning(f"Failed to get hydration data: {e}")

        # Get respiration
        try:
            respiration = self.get_respiration(target_date)
            if respiration:
                snapshot["respiration"] = {
                    "avg_waking": respiration.avg_waking_respiration,
                    "avg_sleeping": respiration.avg_sleeping_respiration,
                    "highest": respiration.highest_respiration,
                    "lowest": respiration.lowest_respiration,
                }
        except Exception as e:
            logger.warning(f"Failed to get respiration data: {e}")

        return snapshot

    def get_weekly_health_report(self) -> dict[str, Any]:
        """
        Get a comprehensive weekly health report.

        Returns:
            Dictionary containing weekly health metrics and trends
        """
        end_date = date.today()
        start_date = end_date - timedelta(days=6)

        report = {
            "period": {
                "start": str(start_date),
                "end": str(end_date),
            },
            "activities": None,
            "sleep": None,
            "steps": None,
            "heart_rate": None,
            "stress": None,
        }

        # Activities summary
        try:
            activities = self.get_activities(
                start_date=start_date,
                end_date=end_date,
                limit=100,
            )
            if activities:
                report["activities"] = {
                    "count": len(activities),
                    "total_duration_hours": sum(a.duration_seconds for a in activities) / 3600,
                    "total_distance_km": sum(a.distance_meters for a in activities) / 1000,
                    "total_calories": sum(a.calories for a in activities),
                    "types": list(set(a.activity_type_key for a in activities)),
                }
        except Exception as e:
            logger.warning(f"Failed to get activities: {e}")

        # Sleep summary
        try:
            sleep_stats = self._sleep.get_sleep_stats(start_date, end_date)
            report["sleep"] = {
                "days_with_data": sleep_stats.get("days_with_data", 0),
                "avg_hours": sleep_stats.get("avg_sleep_hours", 0),
                "avg_deep_hours": sleep_stats.get("avg_deep_sleep_hours", 0),
                "avg_rem_hours": sleep_stats.get("avg_rem_sleep_hours", 0),
                "avg_score": sleep_stats.get("avg_sleep_score"),
            }
        except Exception as e:
            logger.warning(f"Failed to get sleep stats: {e}")

        # Steps summary
        try:
            steps_stats = self._steps.get_steps_stats(start_date, end_date)
            report["steps"] = {
                "total": steps_stats.get("total_steps", 0),
                "avg_daily": steps_stats.get("avg_daily_steps", 0),
                "max_day": steps_stats.get("max_steps_day", 0),
                "days_goal_reached": steps_stats.get("days_goal_reached", 0),
            }
        except Exception as e:
            logger.warning(f"Failed to get steps stats: {e}")

        # Heart rate summary
        try:
            hr_stats = self._heart_rate.get_heart_rate_stats(start_date, end_date)
            report["heart_rate"] = {
                "avg_resting": hr_stats.get("avg_resting_hr"),
                "min_resting": hr_stats.get("min_resting_hr"),
                "max_resting": hr_stats.get("max_resting_hr"),
            }
        except Exception as e:
            logger.warning(f"Failed to get heart rate stats: {e}")

        # Stress summary
        try:
            stress_stats = self._stress.get_stress_stats(start_date, end_date)
            report["stress"] = {
                "avg_level": stress_stats.get("avg_stress_level"),
                "avg_rest_hours": stress_stats.get("avg_rest_hours", 0),
                "avg_high_stress_hours": stress_stats.get("avg_high_stress_hours", 0),
            }
        except Exception as e:
            logger.warning(f"Failed to get stress stats: {e}")

        return report

    def export_data(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
        include_activities: bool = True,
        include_sleep: bool = True,
        include_daily: bool = True,
    ) -> dict[str, Any]:
        """
        Export comprehensive data for a date range.

        Useful for data analysis or backup.

        Args:
            start_date: Start date
            end_date: End date
            include_activities: Include activity data
            include_sleep: Include sleep data
            include_daily: Include daily summaries

        Returns:
            Dictionary with all requested data
        """
        export = {
            "period": {
                "start": str(start_date),
                "end": str(end_date),
            },
        }

        if include_activities:
            try:
                activities = self.get_activities(
                    start_date=start_date,
                    end_date=end_date,
                    limit=1000,
                )
                export["activities"] = [a.to_dict() for a in activities]
            except Exception as e:
                logger.warning(f"Failed to export activities: {e}")
                export["activities"] = []

        if include_sleep:
            try:
                sleep_data = self._sleep.get_for_date_range(start_date, end_date)
                export["sleep"] = [s.to_dict() for s in sleep_data]
            except Exception as e:
                logger.warning(f"Failed to export sleep data: {e}")
                export["sleep"] = []

        if include_daily:
            try:
                daily_data = self._daily.get_for_date_range(start_date, end_date)
                export["daily_summaries"] = [d.to_dict() for d in daily_data]
            except Exception as e:
                logger.warning(f"Failed to export daily summaries: {e}")
                export["daily_summaries"] = []

        return export
```

### src/garmer/config.py

```python
"""Configuration management for Garmer."""

import json
import logging
import os
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)


class GarmerConfig(BaseModel):
    """Configuration settings for Garmer."""

    # Authentication
    token_dir: Path = Field(default_factory=lambda: Path.home() / ".garmer")
    token_file: str = "garmin_tokens"

    # Logging
    log_level: str = "INFO"
    log_file: Path | None = None

    # Data export
    export_dir: Path = Field(default_factory=lambda: Path.home() / ".garmer" / "exports")
    export_format: str = "json"  # json or csv

    # Cache settings
    cache_enabled: bool = True
    cache_ttl_seconds: int = 300  # 5 minutes

    # Request settings
    request_timeout: int = 30
    max_retries: int = 3

    model_config = {"extra": "ignore"}

    @classmethod
    def from_file(cls, config_path: Path | str) -> "GarmerConfig":
        """
        Load configuration from a JSON file.

        Args:
            config_path: Path to the configuration file

        Returns:
            GarmerConfig instance
        """
        config_path = Path(config_path)
        if not config_path.exists():
            logger.warning(f"Config file not found at {config_path}, using defaults")
            return cls()

        try:
            with open(config_path) as f:
                data = json.load(f)
            return cls.model_validate(data)
        except Exception as e:
            logger.warning(f"Failed to load config from {config_path}: {e}")
            return cls()

    @classmethod
    def from_env(cls) -> "GarmerConfig":
        """
        Load configuration from environment variables.

        Environment variables should be prefixed with GARMER_.
        Example: GARMER_TOKEN_DIR, GARMER_LOG_LEVEL

        Returns:
            GarmerConfig instance
        """
        config_data: dict[str, Any] = {}

        env_mappings = {
            "GARMER_TOKEN_DIR": "token_dir",
            "GARMER_TOKEN_FILE": "token_file",
            "GARMER_LOG_LEVEL": "log_level",
            "GARMER_LOG_FILE": "log_file",
            "GARMER_EXPORT_DIR": "export_dir",
            "GARMER_EXPORT_FORMAT": "export_format",
            "GARMER_CACHE_ENABLED": "cache_enabled",
            "GARMER_CACHE_TTL": "cache_ttl_seconds",
            "GARMER_REQUEST_TIMEOUT": "request_timeout",
            "GARMER_MAX_RETRIES": "max_retries",
        }

        for env_var, config_key in env_mappings.items():
            value = os.environ.get(env_var)
            if value is not None:
                # Handle type conversions
                if config_key in ("cache_enabled",):
                    config_data[config_key] = value.lower() in ("true", "1", "yes")
                elif config_key in ("cache_ttl_seconds", "request_timeout", "max_retries"):
                    config_data[config_key] = int(value)
                elif config_key in ("token_dir", "log_file", "export_dir"):
                    config_data[config_key] = Path(value)
                else:
                    config_data[config_key] = value

        return cls.model_validate(config_data)

    def save(self, config_path: Path | str) -> None:
        """
        Save configuration to a JSON file.

        Args:
            config_path: Path to save the configuration file
        """
        config_path = Path(config_path)
        config_path.parent.mkdir(parents=True, exist_ok=True)

        data = self.model_dump(mode="json")
        # Convert Path objects to strings
        for key, value in data.items():
            if isinstance(value, Path):
                data[key] = str(value)

        with open(config_path, "w") as f:
            json.dump(data, f, indent=2)

        logger.info(f"Saved configuration to {config_path}")

    def setup_logging(self) -> None:
        """Configure logging based on settings."""
        log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

        handlers: list[logging.Handler] = [logging.StreamHandler()]

        if self.log_file:
            self.log_file.parent.mkdir(parents=True, exist_ok=True)
            handlers.append(logging.FileHandler(self.log_file))

        logging.basicConfig(
            level=getattr(logging, self.log_level.upper()),
            format=log_format,
            handlers=handlers,
        )


def load_config() -> GarmerConfig:
    """
    Load configuration from standard locations.

    Checks in order:
    1. Environment variables
    2. ~/.garmer/config.json
    3. Default values

    Returns:
        GarmerConfig instance
    """
    # Start with defaults
    config = GarmerConfig()

    # Try to load from file
    default_config_path = Path.home() / ".garmer" / "config.json"
    if default_config_path.exists():
        config = GarmerConfig.from_file(default_config_path)

    # Override with environment variables
    env_config = GarmerConfig.from_env()
    config_dict = config.model_dump()
    env_dict = env_config.model_dump()

    # Merge env values that were explicitly set
    for key in env_dict:
        env_value = os.environ.get(f"GARMER_{key.upper()}")
        if env_value is not None:
            config_dict[key] = env_dict[key]

    return GarmerConfig.model_validate(config_dict)
```

### src/garmer/extractors/__init__.py

```python
"""Data extractors for Garmin Connect API."""

from garmer.extractors.activities import ActivityExtractor
from garmer.extractors.daily import DailyExtractor
from garmer.extractors.heart_rate import HeartRateExtractor
from garmer.extractors.sleep import SleepExtractor
from garmer.extractors.steps import StepsExtractor
from garmer.extractors.stress import StressExtractor
from garmer.extractors.body import BodyExtractor
from garmer.extractors.user import UserExtractor

__all__ = [
    "ActivityExtractor",
    "DailyExtractor",
    "HeartRateExtractor",
    "SleepExtractor",
    "StepsExtractor",
    "StressExtractor",
    "BodyExtractor",
    "UserExtractor",
]
```

### src/garmer/extractors/activities.py

```python
"""Activity data extractor for Garmin Connect."""

import logging
from datetime import date, datetime
from typing import Any

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import Activity, Lap

logger = logging.getLogger(__name__)


class ActivityExtractor(BaseExtractor[Activity]):
    """Extractor for Garmin fitness activities."""

    def __init__(self, auth: GarminAuth):
        """Initialize the activity extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> Activity | None:
        """
        Get the first/primary activity for a specific date.

        For multiple activities on a date, use get_activities_for_date().
        """
        activities = self.get_activities_for_date(target_date)
        return activities[0] if activities else None

    def get_activities_for_date(
        self,
        target_date: date | datetime | str,
    ) -> list[Activity]:
        """
        Get all activities for a specific date.

        Args:
            target_date: The date to get activities for

        Returns:
            List of activities for that date
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/activitylist-service/activities/search/activities",
                params={
                    "startDate": date_str,
                    "endDate": date_str,
                    "limit": 100,
                },
            )
            if response:
                return [Activity.from_garmin_response(a) for a in response]
            return []
        except Exception as e:
            logger.error(f"Failed to get activities for {date_str}: {e}")
            return []

    def get_activities(
        self,
        start_date: date | datetime | str | None = None,
        end_date: date | datetime | str | None = None,
        activity_type: str | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Activity]:
        """
        Get activities with optional filtering.

        Args:
            start_date: Filter activities after this date
            end_date: Filter activities before this date
            activity_type: Filter by activity type key
            limit: Maximum number of activities to return
            offset: Number of activities to skip (for pagination)

        Returns:
            List of matching activities
        """
        params: dict[str, Any] = {
            "limit": limit,
            "start": offset,
        }

        if start_date:
            params["startDate"] = self._format_date(start_date)
        if end_date:
            params["endDate"] = self._format_date(end_date)
        if activity_type:
            params["activityType"] = activity_type

        try:
            response = self._make_request(
                "/activitylist-service/activities/search/activities",
                params=params,
            )
            if response:
                return [Activity.from_garmin_response(a) for a in response]
            return []
        except Exception as e:
            logger.error(f"Failed to get activities: {e}")
            return []

    def get_recent_activities(self, limit: int = 10) -> list[Activity]:
        """
        Get the most recent activities.

        Args:
            limit: Maximum number of activities to return

        Returns:
            List of recent activities
        """
        return self.get_activities(limit=limit)

    def get_activity_by_id(self, activity_id: int) -> Activity | None:
        """
        Get a specific activity by its ID.

        Args:
            activity_id: The activity ID

        Returns:
            The activity or None if not found
        """
        try:
            response = self._make_request(
                f"/activity-service/activity/{activity_id}",
            )
            if response:
                return Activity.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get activity {activity_id}: {e}")
            return None

    def get_activity_details(self, activity_id: int) -> dict[str, Any] | None:
        """
        Get detailed data for an activity including GPS, HR samples, etc.

        Args:
            activity_id: The activity ID

        Returns:
            Dictionary with detailed activity data
        """
        try:
            response = self._make_request(
                f"/activity-service/activity/{activity_id}/details",
            )
            return response
        except Exception as e:
            logger.error(f"Failed to get activity details for {activity_id}: {e}")
            return None

    def get_activity_laps(self, activity_id: int) -> list[Lap]:
        """
        Get lap data for an activity.

        Args:
            activity_id: The activity ID

        Returns:
            List of laps
        """
        try:
            response = self._make_request(
                f"/activity-service/activity/{activity_id}/splits",
            )
            if response and "lapDTOs" in response:
                return [Lap.from_garmin_response(lap) for lap in response["lapDTOs"]]
            return []
        except Exception as e:
            logger.error(f"Failed to get laps for activity {activity_id}: {e}")
            return []

    def get_activity_hr_zones(self, activity_id: int) -> dict[str, Any] | None:
        """
        Get heart rate zone data for an activity.

        Args:
            activity_id: The activity ID

        Returns:
            Dictionary with HR zone data
        """
        try:
            response = self._make_request(
                f"/activity-service/activity/{activity_id}/hrTimeInZones",
            )
            return response
        except Exception as e:
            logger.error(f"Failed to get HR zones for activity {activity_id}: {e}")
            return None

    def get_activities_by_type(
        self,
        activity_type: str,
        limit: int = 20,
        start_date: date | datetime | str | None = None,
        end_date: date | datetime | str | None = None,
    ) -> list[Activity]:
        """
        Get activities filtered by type.

        Args:
            activity_type: Activity type key (e.g., 'running', 'cycling')
            limit: Maximum number to return
            start_date: Optional start date filter
            end_date: Optional end date filter

        Returns:
            List of matching activities
        """
        return self.get_activities(
            activity_type=activity_type,
            limit=limit,
            start_date=start_date,
            end_date=end_date,
        )

    def get_weekly_summary(
        self,
        week_start: date | datetime | str | None = None,
    ) -> dict[str, Any]:
        """
        Get a summary of activities for a week.

        Args:
            week_start: Start of the week (defaults to this week's Monday)

        Returns:
            Dictionary with weekly activity summary
        """
        if week_start is None:
            today = date.today()
            week_start = today - datetime.timedelta(days=today.weekday())

        start_str = self._format_date(week_start)
        end_date = (
            self._parse_date(start_str)
            if isinstance(week_start, str)
            else week_start
        )
        if isinstance(end_date, datetime):
            end_date = end_date.date()
        end = end_date + datetime.timedelta(days=6)

        activities = self.get_activities(start_date=week_start, end_date=end, limit=100)

        # Calculate summary
        total_distance = sum(a.distance_meters for a in activities)
        total_duration = sum(a.duration_seconds for a in activities)
        total_calories = sum(a.calories for a in activities)
        activity_count = len(activities)

        # Group by type
        by_type: dict[str, list[Activity]] = {}
        for activity in activities:
            type_key = activity.activity_type_key
            if type_key not in by_type:
                by_type[type_key] = []
            by_type[type_key].append(activity)

        return {
            "week_start": start_str,
            "activity_count": activity_count,
            "total_distance_km": total_distance / 1000.0,
            "total_duration_hours": total_duration / 3600.0,
            "total_calories": total_calories,
            "activities_by_type": {
                k: len(v) for k, v in by_type.items()
            },
            "activities": activities,
        }
```

### src/garmer/extractors/base.py

```python
"""Base extractor class for Garmin data extraction."""

import logging
from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta
from typing import Any, Generic, TypeVar

import garth

from garmer.auth import GarminAuth

logger = logging.getLogger(__name__)

T = TypeVar("T")


class BaseExtractor(ABC, Generic[T]):
    """
    Base class for all Garmin data extractors.

    Provides common functionality for making API requests and handling dates.
    """

    def __init__(self, auth: GarminAuth):
        """
        Initialize the extractor.

        Args:
            auth: Authenticated GarminAuth instance
        """
        self.auth = auth
        self._username: str | None = None

    def _ensure_authenticated(self) -> None:
        """Ensure we have valid authentication before making requests."""
        self.auth.ensure_authenticated()

    @property
    def username(self) -> str:
        """
        Get the authenticated user's username/display name.

        Required for certain API endpoints that include username in the path.
        """
        if self._username is None:
            self._ensure_authenticated()
            self._username = garth.client.username
        return self._username

    def _make_request(
        self,
        endpoint: str,
        method: str = "GET",
        **kwargs: Any,
    ) -> Any:
        """
        Make an authenticated API request.

        Args:
            endpoint: API endpoint path
            method: HTTP method
            **kwargs: Additional request parameters

        Returns:
            The response data
        """
        self._ensure_authenticated()
        return garth.connectapi(endpoint, method=method, **kwargs)

    @staticmethod
    def _format_date(d: date | datetime | str) -> str:
        """
        Format a date for API requests.

        Args:
            d: Date to format (date, datetime, or string)

        Returns:
            Date string in YYYY-MM-DD format
        """
        if isinstance(d, str):
            return d
        if isinstance(d, datetime):
            return d.strftime("%Y-%m-%d")
        return d.isoformat()

    @staticmethod
    def _parse_date(date_str: str) -> date:
        """
        Parse a date string.

        Args:
            date_str: Date string in YYYY-MM-DD format

        Returns:
            Parsed date object
        """
        return datetime.strptime(date_str, "%Y-%m-%d").date()

    @staticmethod
    def _get_date_range(
        start_date: date | datetime | str,
        end_date: date | datetime | str | None = None,
    ) -> tuple[str, str]:
        """
        Get a formatted date range.

        Args:
            start_date: Start date
            end_date: End date (defaults to start_date if not provided)

        Returns:
            Tuple of (start_date, end_date) as formatted strings
        """
        start = BaseExtractor._format_date(start_date)
        end = BaseExtractor._format_date(end_date) if end_date else start
        return start, end

    @staticmethod
    def _date_range_iterator(
        start_date: date,
        end_date: date,
    ):
        """
        Iterate through a date range.

        Args:
            start_date: Start date
            end_date: End date

        Yields:
            Each date in the range
        """
        current = start_date
        while current <= end_date:
            yield current
            current += timedelta(days=1)

    @abstractmethod
    def get_for_date(self, target_date: date | datetime | str) -> T | None:
        """
        Get data for a specific date.

        Args:
            target_date: The date to get data for

        Returns:
            The extracted data or None if not available
        """
        pass

    def get_for_date_range(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> list[T]:
        """
        Get data for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            List of extracted data for each date in the range
        """
        start = (
            self._parse_date(start_date)
            if isinstance(start_date, str)
            else (
                start_date.date() if isinstance(start_date, datetime) else start_date
            )
        )
        end = (
            self._parse_date(end_date)
            if isinstance(end_date, str)
            else end_date.date() if isinstance(end_date, datetime) else end_date
        )

        results = []
        for d in self._date_range_iterator(start, end):
            try:
                data = self.get_for_date(d)
                if data:
                    results.append(data)
            except Exception as e:
                logger.warning(f"Failed to get data for {d}: {e}")
                continue

        return results

    def get_today(self) -> T | None:
        """Get data for today."""
        return self.get_for_date(date.today())

    def get_yesterday(self) -> T | None:
        """Get data for yesterday."""
        return self.get_for_date(date.today() - timedelta(days=1))

    def get_last_n_days(self, n: int) -> list[T]:
        """
        Get data for the last n days.

        Args:
            n: Number of days to retrieve

        Returns:
            List of data for each day
        """
        end_date = date.today()
        start_date = end_date - timedelta(days=n - 1)
        return self.get_for_date_range(start_date, end_date)
```

### src/garmer/extractors/body.py

```python
"""Body composition and weight data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import BodyComposition, Weight, HydrationData, RespirationData

logger = logging.getLogger(__name__)


class BodyExtractor(BaseExtractor[BodyComposition]):
    """Extractor for Garmin body composition, weight, hydration, and respiration data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the body extractor."""
        super().__init__(auth)

    def get_for_date(
        self,
        target_date: date | datetime | str,
    ) -> BodyComposition | None:
        """
        Get body composition data for a specific date.

        Args:
            target_date: The date to get data for

        Returns:
            Body composition data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/weight-service/weight/dateRange",
                params={
                    "startDate": date_str,
                    "endDate": date_str,
                },
            )
            if response and "dailyWeightSummaries" in response:
                summaries = response["dailyWeightSummaries"]
                if summaries:
                    return BodyComposition.from_garmin_response(summaries[0])
            return None
        except Exception as e:
            logger.error(f"Failed to get body composition for {date_str}: {e}")
            return None

    def get_weight_for_date(
        self,
        target_date: date | datetime | str,
    ) -> Weight | None:
        """
        Get weight data for a specific date.

        Args:
            target_date: The date to get weight for

        Returns:
            Weight data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/weight-service/weight/dayview/{date_str}",
            )
            if response and response.get("totalAverage"):
                return Weight(
                    date=date_str,
                    weight_grams=int(response["totalAverage"]["weight"]),
                )
            return None
        except Exception as e:
            logger.error(f"Failed to get weight for {date_str}: {e}")
            return None

    def get_weight_range(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> list[Weight]:
        """
        Get weight data for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            List of weight measurements
        """
        start_str = self._format_date(start_date)
        end_str = self._format_date(end_date)

        try:
            response = self._make_request(
                f"/weight-service/weight/dateRange",
                params={
                    "startDate": start_str,
                    "endDate": end_str,
                },
            )
            if response and "dailyWeightSummaries" in response:
                return [
                    Weight.from_garmin_response(w)
                    for w in response["dailyWeightSummaries"]
                ]
            return []
        except Exception as e:
            logger.error(f"Failed to get weight range: {e}")
            return []

    def get_latest_weight(self) -> Weight | None:
        """
        Get the most recent weight measurement.

        Returns:
            Latest weight or None if not available
        """
        try:
            response = self._make_request(
                "/weight-service/weight/latest",
            )
            if response:
                return Weight.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get latest weight: {e}")
            return None

    def get_hydration_for_date(
        self,
        target_date: date | datetime | str,
    ) -> HydrationData | None:
        """
        Get hydration/water intake data for a specific date.

        Args:
            target_date: The date to get hydration data for

        Returns:
            Hydration data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            # Use the stats endpoint which is more reliable
            response = self._make_request(
                f"/usersummary-service/stats/hydration/daily/{date_str}/{date_str}",
            )
            if response and isinstance(response, list) and len(response) > 0:
                return HydrationData.from_garmin_response(response[0])
            return None
        except Exception as e:
            logger.error(f"Failed to get hydration data for {date_str}: {e}")
            return None

    def get_respiration_for_date(
        self,
        target_date: date | datetime | str,
    ) -> RespirationData | None:
        """
        Get respiration data for a specific date.

        Args:
            target_date: The date to get respiration data for

        Returns:
            Respiration data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/wellness-service/wellness/dailyRespiration/?date={date_str}",
            )
            if response:
                return RespirationData.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get respiration data for {date_str}: {e}")
            return None

    def get_weight_stats(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> dict:
        """
        Get weight statistics for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            Dictionary with weight statistics
        """
        weights = self.get_weight_range(start_date, end_date)

        if not weights:
            return {
                "measurements": 0,
                "start_weight_kg": None,
                "end_weight_kg": None,
                "min_weight_kg": None,
                "max_weight_kg": None,
                "weight_change_kg": None,
            }

        weight_kgs = [w.weight_kg for w in weights]

        return {
            "measurements": len(weights),
            "start_weight_kg": weights[0].weight_kg,
            "end_weight_kg": weights[-1].weight_kg,
            "min_weight_kg": min(weight_kgs),
            "max_weight_kg": max(weight_kgs),
            "avg_weight_kg": sum(weight_kgs) / len(weight_kgs),
            "weight_change_kg": weights[-1].weight_kg - weights[0].weight_kg,
            "weights": weights,
        }
```

### src/garmer/extractors/daily.py

```python
"""Daily summary data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import DailySummary

logger = logging.getLogger(__name__)


class DailyExtractor(BaseExtractor[DailySummary]):
    """Extractor for Garmin daily summary data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the daily summary extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> DailySummary | None:
        """
        Get daily summary for a specific date.

        Args:
            target_date: The date to get the summary for

        Returns:
            Daily summary or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/usersummary-service/usersummary/daily/?calendarDate={date_str}",
            )
            if response:
                return DailySummary.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get daily summary for {date_str}: {e}")
            return None

    def get_weekly_summary(
        self,
        week_start: date | datetime | str | None = None,
    ) -> dict:
        """
        Get aggregated summary for a week.

        Args:
            week_start: Start of the week (defaults to this week's Monday)

        Returns:
            Dictionary with weekly summary data
        """
        if week_start is None:
            today = date.today()
            week_start = today - datetime.timedelta(days=today.weekday())

        start = (
            self._parse_date(week_start)
            if isinstance(week_start, str)
            else (
                week_start.date() if isinstance(week_start, datetime) else week_start
            )
        )
        end = start + datetime.timedelta(days=6)

        daily_data = self.get_for_date_range(start, end)

        if not daily_data:
            return {"days_with_data": 0}

        return {
            "days_with_data": len(daily_data),
            "total_steps": sum(d.total_steps for d in daily_data),
            "avg_steps": sum(d.total_steps for d in daily_data) / len(daily_data),
            "total_calories": sum(d.total_kilocalories for d in daily_data),
            "total_active_calories": sum(d.active_kilocalories for d in daily_data),
            "total_distance_km": sum(d.total_distance_meters for d in daily_data) / 1000,
            "avg_resting_hr": self._avg([d.resting_heart_rate for d in daily_data]),
            "avg_stress": self._avg([d.avg_stress_level for d in daily_data]),
            "total_floors": sum(d.floors_ascended for d in daily_data),
            "total_intensity_minutes": sum(
                d.moderate_intensity_minutes + (2 * d.vigorous_intensity_minutes)
                for d in daily_data
            ),
            "daily_summaries": daily_data,
        }

    def get_monthly_summary(
        self,
        year: int | None = None,
        month: int | None = None,
    ) -> dict:
        """
        Get aggregated summary for a month.

        Args:
            year: Year (defaults to current year)
            month: Month (defaults to current month)

        Returns:
            Dictionary with monthly summary data
        """
        today = date.today()
        year = year or today.year
        month = month or today.month

        start = date(year, month, 1)
        # Get last day of month
        if month == 12:
            end = date(year + 1, 1, 1) - datetime.timedelta(days=1)
        else:
            end = date(year, month + 1, 1) - datetime.timedelta(days=1)

        daily_data = self.get_for_date_range(start, end)

        if not daily_data:
            return {"days_with_data": 0}

        return {
            "year": year,
            "month": month,
            "days_with_data": len(daily_data),
            "total_steps": sum(d.total_steps for d in daily_data),
            "avg_steps": sum(d.total_steps for d in daily_data) / len(daily_data),
            "total_calories": sum(d.total_kilocalories for d in daily_data),
            "total_distance_km": sum(d.total_distance_meters for d in daily_data) / 1000,
            "avg_resting_hr": self._avg([d.resting_heart_rate for d in daily_data]),
            "avg_stress": self._avg([d.avg_stress_level for d in daily_data]),
        }

    @staticmethod
    def _avg(values: list) -> float | None:
        """Calculate average of non-None values."""
        valid = [v for v in values if v is not None]
        return sum(valid) / len(valid) if valid else None
```

### src/garmer/extractors/heart_rate.py

```python
"""Heart rate data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import HeartRateData

logger = logging.getLogger(__name__)


class HeartRateExtractor(BaseExtractor[HeartRateData]):
    """Extractor for Garmin heart rate data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the heart rate extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> HeartRateData | None:
        """
        Get heart rate data for a specific date.

        Args:
            target_date: The date to get heart rate data for

        Returns:
            Heart rate data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/wellness-service/wellness/dailyHeartRate/?date={date_str}",
            )
            if response:
                return HeartRateData.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get heart rate data for {date_str}: {e}")
            return None

    def get_resting_heart_rate(
        self,
        target_date: date | datetime | str,
    ) -> int | None:
        """
        Get resting heart rate for a specific date.

        Args:
            target_date: The date to get resting HR for

        Returns:
            Resting heart rate or None if not available
        """
        data = self.get_for_date(target_date)
        return data.resting_heart_rate if data else None

    def get_heart_rate_timeseries(
        self,
        target_date: date | datetime | str,
    ) -> list[tuple[datetime, int]]:
        """
        Get heart rate samples as a time series.

        Args:
            target_date: The date to get data for

        Returns:
            List of (timestamp, heart_rate) tuples
        """
        data = self.get_for_date(target_date)
        if not data:
            return []

        return [
            (sample.timestamp, sample.heart_rate)
            for sample in data.heart_rate_samples
            if sample.timestamp and sample.heart_rate > 0
        ]

    def get_resting_hr_trend(
        self,
        days: int = 30,
    ) -> list[tuple[str, int | None]]:
        """
        Get resting heart rate trend over time.

        Args:
            days: Number of days to include

        Returns:
            List of (date_string, resting_hr) tuples
        """
        data = self.get_last_n_days(days)
        return [
            (d.calendar_date, d.resting_heart_rate)
            for d in data
            if d.calendar_date
        ]

    def get_heart_rate_stats(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> dict:
        """
        Get aggregated heart rate statistics for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            Dictionary with heart rate statistics
        """
        hr_data = self.get_for_date_range(start_date, end_date)

        if not hr_data:
            return {
                "days_with_data": 0,
                "avg_resting_hr": None,
                "min_resting_hr": None,
                "max_resting_hr": None,
                "avg_max_hr": None,
            }

        resting_hrs = [d.resting_heart_rate for d in hr_data if d.resting_heart_rate]
        max_hrs = [d.max_heart_rate for d in hr_data if d.max_heart_rate]

        return {
            "days_with_data": len(hr_data),
            "avg_resting_hr": sum(resting_hrs) / len(resting_hrs) if resting_hrs else None,
            "min_resting_hr": min(resting_hrs) if resting_hrs else None,
            "max_resting_hr": max(resting_hrs) if resting_hrs else None,
            "avg_max_hr": sum(max_hrs) / len(max_hrs) if max_hrs else None,
            "hr_data": hr_data,
        }
```

### src/garmer/extractors/sleep.py

```python
"""Sleep data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import SleepData

logger = logging.getLogger(__name__)


class SleepExtractor(BaseExtractor[SleepData]):
    """Extractor for Garmin sleep data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the sleep extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> SleepData | None:
        """
        Get sleep data for a specific date.

        Note: Sleep data for a date represents the sleep that ended on that date
        (i.e., the previous night's sleep).

        Args:
            target_date: The date to get sleep data for

        Returns:
            Sleep data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/wellness-service/wellness/dailySleepData/{self.username}?"
                f"nonSleepBufferMinutes=60&date={date_str}",
            )
            if response:
                return SleepData.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get sleep data for {date_str}: {e}")
            return None

    def get_sleep_details(
        self,
        target_date: date | datetime | str,
    ) -> SleepData | None:
        """
        Get detailed sleep data including sleep phases and movements.

        Args:
            target_date: The date to get sleep data for

        Returns:
            Detailed sleep data or None if not available
        """
        # The get_for_date method already fetches detailed data with buffer minutes
        return self.get_for_date(target_date)

    def get_sleep_stats(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> dict:
        """
        Get aggregated sleep statistics for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            Dictionary with sleep statistics
        """
        sleep_data = self.get_for_date_range(start_date, end_date)

        if not sleep_data:
            return {
                "days_with_data": 0,
                "avg_sleep_hours": 0,
                "avg_deep_sleep_hours": 0,
                "avg_rem_sleep_hours": 0,
                "avg_sleep_score": None,
                "avg_resting_hr": None,
            }

        total_sleep = sum(s.total_sleep_seconds for s in sleep_data)
        total_deep = sum(s.deep_sleep_seconds for s in sleep_data)
        total_rem = sum(s.rem_sleep_seconds for s in sleep_data)

        days = len(sleep_data)

        scores = [s.overall_score for s in sleep_data if s.overall_score]
        avg_score = sum(scores) / len(scores) if scores else None

        hrs = [s.avg_sleep_heart_rate for s in sleep_data if s.avg_sleep_heart_rate]
        avg_hr = sum(hrs) / len(hrs) if hrs else None

        return {
            "days_with_data": days,
            "avg_sleep_hours": (total_sleep / days) / 3600.0 if days else 0,
            "avg_deep_sleep_hours": (total_deep / days) / 3600.0 if days else 0,
            "avg_rem_sleep_hours": (total_rem / days) / 3600.0 if days else 0,
            "avg_sleep_score": avg_score,
            "avg_resting_hr": avg_hr,
            "sleep_data": sleep_data,
        }

    def get_weekly_sleep_summary(self) -> dict:
        """
        Get sleep summary for the past week.

        Returns:
            Dictionary with weekly sleep statistics
        """
        end_date = date.today()
        start_date = end_date - datetime.timedelta(days=6)
        return self.get_sleep_stats(start_date, end_date)
```

### src/garmer/extractors/steps.py

```python
"""Steps data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import StepsData

logger = logging.getLogger(__name__)


class StepsExtractor(BaseExtractor[StepsData]):
    """Extractor for Garmin step data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the steps extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> StepsData | None:
        """
        Get step data for a specific date.

        Args:
            target_date: The date to get step data for

        Returns:
            Step data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/usersummary-service/usersummary/daily/?calendarDate={date_str}",
            )
            if response:
                return StepsData.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get step data for {date_str}: {e}")
            return None

    def get_total_steps(
        self,
        target_date: date | datetime | str,
    ) -> int | None:
        """
        Get total steps for a specific date.

        Args:
            target_date: The date to get steps for

        Returns:
            Total steps or None if not available
        """
        data = self.get_for_date(target_date)
        return data.total_steps if data else None

    def get_steps_timeseries(
        self,
        target_date: date | datetime | str,
    ) -> list[dict]:
        """
        Get step samples throughout the day.

        Args:
            target_date: The date to get data for

        Returns:
            List of step sample dictionaries
        """
        data = self.get_for_date(target_date)
        if not data:
            return []

        return [
            {
                "start_time": sample.start_time,
                "end_time": sample.end_time,
                "steps": sample.steps,
                "activity_type": sample.activity_type,
            }
            for sample in data.steps_samples
        ]

    def get_steps_stats(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> dict:
        """
        Get aggregated step statistics for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            Dictionary with step statistics
        """
        steps_data = self.get_for_date_range(start_date, end_date)

        if not steps_data:
            return {
                "days_with_data": 0,
                "total_steps": 0,
                "avg_daily_steps": 0,
                "max_steps_day": 0,
                "min_steps_day": 0,
                "days_goal_reached": 0,
            }

        total_steps = sum(d.total_steps for d in steps_data)
        days = len(steps_data)
        step_counts = [d.total_steps for d in steps_data]
        goals_reached = sum(1 for d in steps_data if d.goal_reached)

        return {
            "days_with_data": days,
            "total_steps": total_steps,
            "avg_daily_steps": total_steps / days if days else 0,
            "max_steps_day": max(step_counts) if step_counts else 0,
            "min_steps_day": min(step_counts) if step_counts else 0,
            "days_goal_reached": goals_reached,
            "goal_reached_percentage": (goals_reached / days) * 100 if days else 0,
            "steps_data": steps_data,
        }

    def get_weekly_steps_summary(self) -> dict:
        """
        Get step summary for the past week.

        Returns:
            Dictionary with weekly step statistics
        """
        end_date = date.today()
        start_date = end_date - datetime.timedelta(days=6)
        return self.get_steps_stats(start_date, end_date)

    def get_floors_for_date(
        self,
        target_date: date | datetime | str,
    ) -> tuple[int, int] | None:
        """
        Get floors ascended and descended for a date.

        Args:
            target_date: The date to get floor data for

        Returns:
            Tuple of (floors_ascended, floors_descended) or None
        """
        data = self.get_for_date(target_date)
        if data:
            return (data.floors_ascended, data.floors_descended)
        return None

    def get_intensity_minutes(
        self,
        target_date: date | datetime | str,
    ) -> tuple[int, int] | None:
        """
        Get moderate and vigorous intensity minutes for a date.

        Args:
            target_date: The date to get data for

        Returns:
            Tuple of (moderate_minutes, vigorous_minutes) or None
        """
        data = self.get_for_date(target_date)
        if data:
            return (data.moderate_intensity_minutes, data.vigorous_intensity_minutes)
        return None
```

### src/garmer/extractors/stress.py

```python
"""Stress data extractor for Garmin Connect."""

import logging
from datetime import date, datetime

from garmer.auth import GarminAuth
from garmer.extractors.base import BaseExtractor
from garmer.models import StressData

logger = logging.getLogger(__name__)


class StressExtractor(BaseExtractor[StressData]):
    """Extractor for Garmin stress data."""

    def __init__(self, auth: GarminAuth):
        """Initialize the stress extractor."""
        super().__init__(auth)

    def get_for_date(self, target_date: date | datetime | str) -> StressData | None:
        """
        Get stress data for a specific date.

        Args:
            target_date: The date to get stress data for

        Returns:
            Stress data or None if not available
        """
        date_str = self._format_date(target_date)
        try:
            # Use the stats endpoint which is more reliable
            response = self._make_request(
                f"/usersummary-service/stats/stress/daily/{date_str}/{date_str}",
            )
            if response and isinstance(response, list) and len(response) > 0:
                return StressData.from_garmin_response(response[0])
            return None
        except Exception as e:
            logger.error(f"Failed to get stress data for {date_str}: {e}")
            return None

    def get_stress_timeseries(
        self,
        target_date: date | datetime | str,
    ) -> list[tuple[datetime, int]]:
        """
        Get stress level samples as a time series.

        Args:
            target_date: The date to get data for

        Returns:
            List of (timestamp, stress_level) tuples
        """
        data = self.get_for_date(target_date)
        if not data:
            return []

        return [
            (sample.timestamp, sample.stress_level)
            for sample in data.stress_samples
            if sample.timestamp and sample.stress_level >= 0
        ]

    def get_stress_stats(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
    ) -> dict:
        """
        Get aggregated stress statistics for a date range.

        Args:
            start_date: Start date
            end_date: End date

        Returns:
            Dictionary with stress statistics
        """
        stress_data = self.get_for_date_range(start_date, end_date)

        if not stress_data:
            return {
                "days_with_data": 0,
                "avg_stress_level": None,
                "avg_rest_hours": 0,
                "avg_high_stress_hours": 0,
            }

        avg_levels = [d.avg_stress_level for d in stress_data if d.avg_stress_level]
        total_rest = sum(d.rest_stress_duration for d in stress_data)
        total_high = sum(d.high_stress_duration for d in stress_data)
        days = len(stress_data)

        return {
            "days_with_data": days,
            "avg_stress_level": sum(avg_levels) / len(avg_levels) if avg_levels else None,
            "avg_rest_hours": (total_rest / days) / 3600.0 if days else 0,
            "avg_high_stress_hours": (total_high / days) / 3600.0 if days else 0,
            "stress_data": stress_data,
        }

    def get_body_battery(
        self,
        target_date: date | datetime | str,
    ) -> dict | None:
        """
        Get body battery data for a specific date.

        Args:
            target_date: The date to get body battery data for

        Returns:
            Dictionary with body battery data or None
        """
        date_str = self._format_date(target_date)
        try:
            response = self._make_request(
                f"/wellness-service/wellness/bodyBattery/reports/daily",
                params={
                    "startDate": date_str,
                    "endDate": date_str,
                },
            )
            if response and isinstance(response, list) and len(response) > 0:
                return response[0]
            return None
        except Exception as e:
            logger.error(f"Failed to get body battery for {date_str}: {e}")
            return None
```

### src/garmer/extractors/user.py

```python
"""User profile and settings extractor for Garmin Connect."""

import logging
from typing import Any

from garmer.auth import GarminAuth
from garmer.models import UserProfile, UserSettings

logger = logging.getLogger(__name__)


class UserExtractor:
    """Extractor for Garmin user profile and settings."""

    def __init__(self, auth: GarminAuth):
        """Initialize the user extractor."""
        self.auth = auth

    def _ensure_authenticated(self) -> None:
        """Ensure we have valid authentication before making requests."""
        self.auth.ensure_authenticated()

    def _make_request(self, endpoint: str, **kwargs: Any) -> Any:
        """Make an authenticated API request."""
        import garth
        self._ensure_authenticated()
        return garth.connectapi(endpoint, **kwargs)

    def get_profile(self) -> UserProfile | None:
        """
        Get the user's profile information.

        Returns:
            User profile or None if not available
        """
        try:
            response = self._make_request("/userprofile-service/socialProfile")
            if response:
                return UserProfile.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get user profile: {e}")
            return None

    def get_user_settings(self) -> UserSettings | None:
        """
        Get the user's settings and preferences.

        Returns:
            User settings or None if not available
        """
        try:
            response = self._make_request("/userprofile-service/userprofile/user-settings")
            if response:
                return UserSettings.from_garmin_response(response)
            return None
        except Exception as e:
            logger.error(f"Failed to get user settings: {e}")
            return None

    def get_personal_info(self) -> dict[str, Any] | None:
        """
        Get the user's personal information.

        Returns:
            Dictionary with personal info or None
        """
        try:
            response = self._make_request(
                "/userprofile-service/userprofile/personal-information"
            )
            return response
        except Exception as e:
            logger.error(f"Failed to get personal info: {e}")
            return None

    def get_goals(self) -> dict[str, Any] | None:
        """
        Get the user's fitness goals.

        Returns:
            Dictionary with goals or None
        """
        try:
            response = self._make_request("/goal-service/goal/goals")
            return response
        except Exception as e:
            logger.error(f"Failed to get goals: {e}")
            return None

    def get_devices(self) -> list[dict[str, Any]]:
        """
        Get the user's registered Garmin devices.

        Returns:
            List of device information dictionaries
        """
        try:
            response = self._make_request("/device-service/deviceregistration/devices")
            return response if isinstance(response, list) else []
        except Exception as e:
            logger.error(f"Failed to get devices: {e}")
            return []

    def get_device_settings(self, device_id: int) -> dict[str, Any] | None:
        """
        Get settings for a specific device.

        Args:
            device_id: The device ID

        Returns:
            Device settings or None
        """
        try:
            response = self._make_request(
                f"/device-service/deviceservice/device-info/settings/{device_id}"
            )
            return response
        except Exception as e:
            logger.error(f"Failed to get device settings for {device_id}: {e}")
            return None

    def get_full_profile(self) -> dict[str, Any]:
        """
        Get a comprehensive profile including settings, goals, and devices.

        Returns:
            Dictionary with complete user information
        """
        profile = self.get_profile()
        settings = self.get_user_settings()
        goals = self.get_goals()
        devices = self.get_devices()

        return {
            "profile": profile.to_dict() if profile else None,
            "settings": settings.to_dict() if settings else None,
            "goals": goals,
            "devices": devices,
        }
```

### src/garmer/models/__init__.py

```python
"""Data models for Garmin health and fitness data."""

from garmer.models.activity import Activity, ActivityType, Lap, Split
from garmer.models.daily import DailySummary, DailyStats
from garmer.models.heart_rate import HeartRateData, HeartRateSample, HeartRateZone
from garmer.models.sleep import SleepData, SleepLevel, SleepPhase, SleepMovement
from garmer.models.steps import StepsData, StepsSample
from garmer.models.stress import StressData, StressSample
from garmer.models.user import UserProfile, UserSettings
from garmer.models.body_composition import BodyComposition, Weight
from garmer.models.hydration import HydrationData
from garmer.models.respiration import RespirationData

__all__ = [
    # Activity
    "Activity",
    "ActivityType",
    "Lap",
    "Split",
    # Daily
    "DailySummary",
    "DailyStats",
    # Heart Rate
    "HeartRateData",
    "HeartRateSample",
    "HeartRateZone",
    # Sleep
    "SleepData",
    "SleepLevel",
    "SleepPhase",
    "SleepMovement",
    # Steps
    "StepsData",
    "StepsSample",
    # Stress
    "StressData",
    "StressSample",
    # User
    "UserProfile",
    "UserSettings",
    # Body Composition
    "BodyComposition",
    "Weight",
    # Hydration
    "HydrationData",
    # Respiration
    "RespirationData",
]
```

### src/garmer/models/activity.py

```python
"""Activity data models for Garmin fitness activities."""

from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class ActivityType(str, Enum):
    """Common Garmin activity types."""

    RUNNING = "running"
    CYCLING = "cycling"
    SWIMMING = "swimming"
    WALKING = "walking"
    HIKING = "hiking"
    STRENGTH_TRAINING = "strength_training"
    CARDIO = "cardio"
    YOGA = "yoga"
    ELLIPTICAL = "elliptical"
    STAIR_CLIMBING = "stair_climbing"
    INDOOR_CYCLING = "indoor_cycling"
    INDOOR_RUNNING = "indoor_running"
    OPEN_WATER_SWIMMING = "open_water_swimming"
    POOL_SWIMMING = "pool_swimming"
    TRAIL_RUNNING = "trail_running"
    MOUNTAIN_BIKING = "mountain_biking"
    ROWING = "rowing"
    SKI = "ski"
    SNOWBOARD = "snowboard"
    GOLF = "golf"
    TENNIS = "tennis"
    BASKETBALL = "basketball"
    SOCCER = "soccer"
    OTHER = "other"


class Lap(GarminBaseModel):
    """Represents a lap within an activity."""

    lap_number: int = Field(alias="lapIndex", default=0)
    start_time: datetime | None = None
    end_time: datetime | None = None
    duration_seconds: float = Field(alias="duration", default=0.0)
    distance_meters: float = Field(alias="distance", default=0.0)
    calories: float = 0.0
    avg_heart_rate: int | None = Field(alias="averageHR", default=None)
    max_heart_rate: int | None = Field(alias="maxHR", default=None)
    avg_speed: float | None = Field(alias="averageSpeed", default=None)
    max_speed: float | None = Field(alias="maxSpeed", default=None)
    avg_cadence: float | None = Field(alias="averageRunCadence", default=None)
    elevation_gain: float | None = Field(alias="elevationGain", default=None)
    elevation_loss: float | None = Field(alias="elevationLoss", default=None)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "Lap":
        """Parse lap data from Garmin response."""
        return cls(
            lap_number=data.get("lapIndex", 0),
            start_time=parse_garmin_timestamp(data.get("startTimeGMT")),
            end_time=parse_garmin_timestamp(data.get("endTimeGMT")),
            duration_seconds=data.get("duration", 0.0),
            distance_meters=data.get("distance", 0.0),
            calories=data.get("calories", 0.0),
            avg_heart_rate=data.get("averageHR"),
            max_heart_rate=data.get("maxHR"),
            avg_speed=data.get("averageSpeed"),
            max_speed=data.get("maxSpeed"),
            avg_cadence=data.get("averageRunCadence"),
            elevation_gain=data.get("elevationGain"),
            elevation_loss=data.get("elevationLoss"),
        )


class Split(GarminBaseModel):
    """Represents a split (e.g., per-mile/km) within an activity."""

    split_number: int = 0
    distance_meters: float = 0.0
    duration_seconds: float = 0.0
    avg_pace_seconds: float | None = None
    avg_heart_rate: int | None = None
    elevation_change: float | None = None


class Activity(GarminBaseModel):
    """Represents a Garmin fitness activity."""

    activity_id: int = Field(alias="activityId")
    activity_name: str = Field(alias="activityName", default="")
    activity_type: str = Field(alias="activityType", default="other")
    activity_type_key: str = Field(alias="activityTypeKey", default="other")

    # Timing
    start_time: datetime | None = Field(alias="startTimeLocal", default=None)
    start_time_gmt: datetime | None = Field(alias="startTimeGMT", default=None)
    duration_seconds: float = Field(alias="duration", default=0.0)
    elapsed_duration: float = Field(alias="elapsedDuration", default=0.0)
    moving_duration: float = Field(alias="movingDuration", default=0.0)

    # Distance and speed
    distance_meters: float = Field(alias="distance", default=0.0)
    avg_speed: float | None = Field(alias="averageSpeed", default=None)
    max_speed: float | None = Field(alias="maxSpeed", default=None)

    # Heart rate
    avg_heart_rate: int | None = Field(alias="averageHR", default=None)
    max_heart_rate: int | None = Field(alias="maxHR", default=None)
    min_heart_rate: int | None = Field(alias="minHR", default=None)

    # Calories
    calories: float = Field(default=0.0)
    active_calories: float = Field(alias="activeCalories", default=0.0)

    # Elevation
    elevation_gain: float | None = Field(alias="elevationGain", default=None)
    elevation_loss: float | None = Field(alias="elevationLoss", default=None)
    min_elevation: float | None = Field(alias="minElevation", default=None)
    max_elevation: float | None = Field(alias="maxElevation", default=None)

    # Running/cycling specific
    avg_cadence: float | None = Field(alias="averageRunningCadenceInStepsPerMinute", default=None)
    max_cadence: float | None = Field(alias="maxRunningCadenceInStepsPerMinute", default=None)
    avg_power: float | None = Field(alias="avgPower", default=None)
    max_power: float | None = Field(alias="maxPower", default=None)
    normalized_power: float | None = Field(alias="normPower", default=None)

    # Training effect
    aerobic_training_effect: float | None = Field(alias="aerobicTrainingEffect", default=None)
    anaerobic_training_effect: float | None = Field(alias="anaerobicTrainingEffect", default=None)
    training_effect_label: str | None = Field(alias="trainingEffectLabel", default=None)

    # Location
    start_latitude: float | None = Field(alias="startLatitude", default=None)
    start_longitude: float | None = Field(alias="startLongitude", default=None)
    end_latitude: float | None = Field(alias="endLatitude", default=None)
    end_longitude: float | None = Field(alias="endLongitude", default=None)

    # Steps (for walking/running)
    steps: int | None = Field(default=None)

    # Swimming specific
    avg_stroke_count: float | None = Field(alias="avgStrokes", default=None)
    total_strokes: int | None = Field(alias="strokes", default=None)
    pool_length: float | None = Field(alias="poolLength", default=None)
    avg_swolf: float | None = Field(alias="avgSwolf", default=None)

    # Laps and splits
    laps: list[Lap] = Field(default_factory=list)
    splits: list[Split] = Field(default_factory=list)

    # Device info
    device_id: int | None = Field(alias="deviceId", default=None)
    device_name: str | None = Field(default=None)

    # Raw data for additional fields
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "Activity":
        """Parse activity from Garmin API response."""
        # Handle nested activity type
        activity_type_data = data.get("activityType", {})
        if isinstance(activity_type_data, dict):
            activity_type = activity_type_data.get("typeKey", "other")
        else:
            activity_type = str(activity_type_data) if activity_type_data else "other"

        return cls(
            activity_id=data.get("activityId", 0),
            activity_name=data.get("activityName", ""),
            activity_type=activity_type,
            activity_type_key=data.get("activityTypeKey", activity_type),
            start_time=parse_garmin_timestamp(data.get("startTimeLocal")),
            start_time_gmt=parse_garmin_timestamp(data.get("startTimeGMT")),
            duration_seconds=data.get("duration", 0.0),
            elapsed_duration=data.get("elapsedDuration", 0.0),
            moving_duration=data.get("movingDuration", 0.0),
            distance_meters=data.get("distance", 0.0),
            avg_speed=data.get("averageSpeed"),
            max_speed=data.get("maxSpeed"),
            avg_heart_rate=data.get("averageHR"),
            max_heart_rate=data.get("maxHR"),
            min_heart_rate=data.get("minHR"),
            calories=data.get("calories", 0.0),
            active_calories=data.get("activeCalories", 0.0),
            elevation_gain=data.get("elevationGain"),
            elevation_loss=data.get("elevationLoss"),
            min_elevation=data.get("minElevation"),
            max_elevation=data.get("maxElevation"),
            avg_cadence=data.get("averageRunningCadenceInStepsPerMinute"),
            max_cadence=data.get("maxRunningCadenceInStepsPerMinute"),
            avg_power=data.get("avgPower"),
            max_power=data.get("maxPower"),
            normalized_power=data.get("normPower"),
            aerobic_training_effect=data.get("aerobicTrainingEffect"),
            anaerobic_training_effect=data.get("anaerobicTrainingEffect"),
            training_effect_label=data.get("trainingEffectLabel"),
            start_latitude=data.get("startLatitude"),
            start_longitude=data.get("startLongitude"),
            end_latitude=data.get("endLatitude"),
            end_longitude=data.get("endLongitude"),
            steps=data.get("steps"),
            avg_stroke_count=data.get("avgStrokes"),
            total_strokes=data.get("strokes"),
            pool_length=data.get("poolLength"),
            avg_swolf=data.get("avgSwolf"),
            device_id=data.get("deviceId"),
            raw_data=data,
        )

    @property
    def distance_km(self) -> float:
        """Get distance in kilometers."""
        return self.distance_meters / 1000.0

    @property
    def distance_miles(self) -> float:
        """Get distance in miles."""
        return self.distance_meters / 1609.344

    @property
    def duration_minutes(self) -> float:
        """Get duration in minutes."""
        return self.duration_seconds / 60.0

    @property
    def pace_per_km(self) -> float | None:
        """Get pace in minutes per kilometer."""
        if self.distance_meters > 0 and self.duration_seconds > 0:
            return (self.duration_seconds / 60.0) / self.distance_km
        return None

    @property
    def pace_per_mile(self) -> float | None:
        """Get pace in minutes per mile."""
        if self.distance_meters > 0 and self.duration_seconds > 0:
            return (self.duration_seconds / 60.0) / self.distance_miles
        return None
```

### src/garmer/models/base.py

```python
"""Base model configuration for all Garmin data models."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class GarminBaseModel(BaseModel):
    """Base model with common configuration for all Garmin data models."""

    model_config = ConfigDict(
        populate_by_name=True,
        use_enum_values=True,
        extra="ignore",
    )

    def to_dict(self) -> dict[str, Any]:
        """Convert model to dictionary for serialization."""
        return self.model_dump(mode="json", exclude_none=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "GarminBaseModel":
        """
        Create model instance from raw Garmin API response.
        Override in subclasses for custom parsing logic.
        """
        return cls.model_validate(data)


def parse_garmin_timestamp(timestamp: int | str | None) -> datetime | None:
    """Parse Garmin timestamp (milliseconds since epoch) to datetime."""
    if timestamp is None:
        return None
    if isinstance(timestamp, str):
        try:
            timestamp = int(timestamp)
        except ValueError:
            return None
    # Garmin uses milliseconds
    return datetime.fromtimestamp(timestamp / 1000)


def parse_garmin_date(date_str: str | None) -> datetime | None:
    """Parse Garmin date string (YYYY-MM-DD) to datetime."""
    if date_str is None:
        return None
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return None
```

### src/garmer/models/body_composition.py

```python
"""Body composition data models for weight and body metrics."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class Weight(GarminBaseModel):
    """A single weight measurement."""

    # Identifiers
    sample_pk: int | None = Field(alias="samplePk", default=None)
    date: str | None = Field(alias="calendarDate", default=None)
    timestamp: datetime | None = None

    # Weight
    weight_grams: int = Field(alias="weight", default=0)

    # Source
    source_type: str | None = Field(alias="sourceType", default=None)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "Weight":
        """Parse weight data from Garmin response."""
        return cls(
            sample_pk=data.get("samplePk"),
            date=data.get("calendarDate"),
            timestamp=parse_garmin_timestamp(data.get("timestampGMT")),
            weight_grams=data.get("weight", 0),
            source_type=data.get("sourceType"),
        )

    @property
    def weight_kg(self) -> float:
        """Get weight in kilograms."""
        return self.weight_grams / 1000.0

    @property
    def weight_lbs(self) -> float:
        """Get weight in pounds."""
        return (self.weight_grams / 1000.0) * 2.20462


class BodyComposition(GarminBaseModel):
    """Body composition data including weight, body fat, muscle mass, etc."""

    # Identifiers
    sample_pk: int | None = Field(alias="samplePk", default=None)
    date: str | None = Field(alias="calendarDate", default=None)
    timestamp: datetime | None = None

    # Weight
    weight_grams: int = Field(alias="weight", default=0)

    # Body composition metrics (in grams or percentage)
    body_fat_percentage: float | None = Field(alias="bodyFat", default=None)
    body_water_percentage: float | None = Field(alias="bodyWater", default=None)
    bone_mass_grams: int | None = Field(alias="boneMass", default=None)
    muscle_mass_grams: int | None = Field(alias="muscleMass", default=None)
    visceral_fat_level: int | None = Field(alias="visceralFat", default=None)

    # Metabolic metrics
    metabolic_age: int | None = Field(alias="metabolicAge", default=None)
    physique_rating: int | None = Field(alias="physiqueRating", default=None)

    # BMI
    bmi: float | None = Field(alias="bMI", default=None)

    # Source
    source_type: str | None = Field(alias="sourceType", default=None)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "BodyComposition":
        """Parse body composition data from Garmin API response."""
        return cls(
            sample_pk=data.get("samplePk"),
            date=data.get("calendarDate"),
            timestamp=parse_garmin_timestamp(data.get("timestampGMT")),
            weight_grams=data.get("weight", 0),
            body_fat_percentage=data.get("bodyFat"),
            body_water_percentage=data.get("bodyWater"),
            bone_mass_grams=data.get("boneMass"),
            muscle_mass_grams=data.get("muscleMass"),
            visceral_fat_level=data.get("visceralFat"),
            metabolic_age=data.get("metabolicAge"),
            physique_rating=data.get("physiqueRating"),
            bmi=data.get("bMI"),
            source_type=data.get("sourceType"),
            raw_data=data,
        )

    @property
    def weight_kg(self) -> float:
        """Get weight in kilograms."""
        return self.weight_grams / 1000.0

    @property
    def weight_lbs(self) -> float:
        """Get weight in pounds."""
        return (self.weight_grams / 1000.0) * 2.20462

    @property
    def bone_mass_kg(self) -> float | None:
        """Get bone mass in kilograms."""
        if self.bone_mass_grams:
            return self.bone_mass_grams / 1000.0
        return None

    @property
    def muscle_mass_kg(self) -> float | None:
        """Get muscle mass in kilograms."""
        if self.muscle_mass_grams:
            return self.muscle_mass_grams / 1000.0
        return None

    @property
    def lean_body_mass_kg(self) -> float | None:
        """Calculate lean body mass (weight minus fat)."""
        if self.body_fat_percentage is not None:
            fat_mass = self.weight_kg * (self.body_fat_percentage / 100.0)
            return self.weight_kg - fat_mass
        return None
```

### src/garmer/models/daily.py

```python
"""Daily summary data models for comprehensive daily health metrics."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel


class DailyStats(GarminBaseModel):
    """Aggregated daily statistics across multiple metrics."""

    calendar_date: str

    # Steps and activity
    total_steps: int = 0
    step_goal: int = 10000
    total_distance_meters: float = 0.0
    active_calories: int = 0
    total_calories: int = 0
    floors_ascended: float = 0.0

    # Heart rate
    resting_heart_rate: int | None = None
    max_heart_rate: int | None = None
    min_heart_rate: int | None = None

    # Sleep (from previous night)
    sleep_duration_seconds: int = 0
    sleep_score: int | None = None

    # Stress
    avg_stress_level: int | None = None
    max_stress_level: int | None = None

    # Body battery
    body_battery_high: int | None = None
    body_battery_low: int | None = None
    body_battery_charged: int | None = None
    body_battery_drained: int | None = None

    # Intensity minutes
    moderate_intensity_minutes: int = 0
    vigorous_intensity_minutes: int = 0

    # Respiration
    avg_respiration_rate: float | None = None

    # SpO2
    avg_spo2: float | None = None
    lowest_spo2: float | None = None


class DailySummary(GarminBaseModel):
    """Complete daily summary with all available health metrics."""

    # Date info
    calendar_date: str = Field(alias="calendarDate")
    start_timestamp: datetime | None = Field(alias="startTimestampGMT", default=None)
    end_timestamp: datetime | None = Field(alias="endTimestampGMT", default=None)

    # Activity summary
    total_steps: int = Field(alias="totalSteps", default=0)
    daily_step_goal: int = Field(alias="dailyStepGoal", default=10000)
    total_distance_meters: int = Field(alias="totalDistanceMeters", default=0)

    # Calories
    total_kilocalories: int = Field(alias="totalKilocalories", default=0)
    active_kilocalories: int = Field(alias="activeKilocalories", default=0)
    bmr_kilocalories: int = Field(alias="bmrKilocalories", default=0)
    consumed_kilocalories: int | None = Field(
        alias="consumedKilocalories", default=None
    )
    net_calorie_goal: int | None = Field(alias="netCalorieGoal", default=None)
    remaining_kilocalories: int | None = Field(
        alias="remainingKilocalories", default=None
    )

    # Heart rate
    resting_heart_rate: int | None = Field(alias="restingHeartRate", default=None)
    min_heart_rate: int | None = Field(alias="minHeartRate", default=None)
    max_heart_rate: int | None = Field(alias="maxHeartRate", default=None)
    avg_heart_rate: int | None = Field(alias="averageHeartRate", default=None)

    # Stress
    avg_stress_level: int | None = Field(alias="averageStressLevel", default=None)
    max_stress_level: int | None = Field(alias="maxStressLevel", default=None)
    stress_duration: int = Field(alias="stressDuration", default=0)
    rest_stress_duration: int = Field(alias="restStressDuration", default=0)

    # Body battery
    body_battery_charged_value: int | None = Field(
        alias="bodyBatteryChargedValue", default=None
    )
    body_battery_drained_value: int | None = Field(
        alias="bodyBatteryDrainedValue", default=None
    )
    body_battery_highest_value: int | None = Field(
        alias="bodyBatteryHighestValue", default=None
    )
    body_battery_lowest_value: int | None = Field(
        alias="bodyBatteryLowestValue", default=None
    )
    body_battery_most_recent_value: int | None = Field(
        alias="bodyBatteryMostRecentValue", default=None
    )

    # Floors (API returns floats for partial floors)
    floors_ascended: float = Field(alias="floorsAscended", default=0.0)
    floors_descended: float = Field(alias="floorsDescended", default=0.0)
    floors_ascended_goal: int = Field(alias="floorsAscendedGoal", default=10)

    # Intensity minutes
    moderate_intensity_minutes: int = Field(alias="moderateIntensityMinutes", default=0)
    vigorous_intensity_minutes: int = Field(alias="vigorousIntensityMinutes", default=0)
    intensity_minutes_goal: int = Field(alias="intensityMinutesGoal", default=150)

    # Activity durations (in seconds)
    highly_active_seconds: int = Field(alias="highlyActiveSeconds", default=0)
    active_seconds: int = Field(alias="activeSeconds", default=0)
    sedentary_seconds: int = Field(alias="sedentarySeconds", default=0)
    sleeping_seconds: int = Field(alias="sleepingSeconds", default=0)

    # Respiration
    avg_waking_respiration_value: float | None = Field(
        alias="avgWakingRespirationValue", default=None
    )
    highest_respiration_value: float | None = Field(
        alias="highestRespirationValue", default=None
    )
    lowest_respiration_value: float | None = Field(
        alias="lowestRespirationValue", default=None
    )

    # SpO2
    avg_spo2_value: float | None = Field(alias="averageSpO2", default=None)
    lowest_spo2_value: float | None = Field(alias="lowestSpO2", default=None)
    latest_spo2_value: float | None = Field(alias="latestSpO2", default=None)

    # HRV
    hrv_status: str | None = Field(alias="hrvStatus", default=None)

    # Activity count
    activities_count: int = Field(alias="activitiesCount", default=0)

    # User profile
    user_daily_summary_id: int | None = Field(alias="userDailySummaryId", default=None)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "DailySummary":
        """Parse daily summary from Garmin API response."""

        # Helper to get value with None coalescing (handles explicit None from API)
        def get_int(key: str, default: int = 0) -> int:
            val = data.get(key)
            return val if val is not None else default

        def get_float(key: str, default: float | None = None) -> float | None:
            val = data.get(key)
            return val if val is not None else default

        return cls(
            calendar_date=data.get("calendarDate") or "",
            total_steps=get_int("totalSteps", 0),
            daily_step_goal=get_int("dailyStepGoal", 10000),
            total_distance_meters=get_int("totalDistanceMeters", 0),
            total_kilocalories=get_int("totalKilocalories", 0),
            active_kilocalories=get_int("activeKilocalories", 0),
            bmr_kilocalories=get_int("bmrKilocalories", 0),
            consumed_kilocalories=data.get("consumedKilocalories"),
            net_calorie_goal=data.get("netCalorieGoal"),
            remaining_kilocalories=data.get("remainingKilocalories"),
            resting_heart_rate=data.get("restingHeartRate"),
            min_heart_rate=data.get("minHeartRate"),
            max_heart_rate=data.get("maxHeartRate"),
            avg_heart_rate=data.get("averageHeartRate"),
            avg_stress_level=data.get("averageStressLevel"),
            max_stress_level=data.get("maxStressLevel"),
            stress_duration=get_int("stressDuration", 0),
            rest_stress_duration=get_int("restStressDuration", 0),
            body_battery_charged_value=data.get("bodyBatteryChargedValue"),
            body_battery_drained_value=data.get("bodyBatteryDrainedValue"),
            body_battery_highest_value=data.get("bodyBatteryHighestValue"),
            body_battery_lowest_value=data.get("bodyBatteryLowestValue"),
            body_battery_most_recent_value=data.get("bodyBatteryMostRecentValue"),
            floors_ascended=get_float("floorsAscended", 0.0) or 0.0,
            floors_descended=get_float("floorsDescended", 0.0) or 0.0,
            floors_ascended_goal=get_int("floorsAscendedGoal", 10),
            moderate_intensity_minutes=get_int("moderateIntensityMinutes", 0),
            vigorous_intensity_minutes=get_int("vigorousIntensityMinutes", 0),
            intensity_minutes_goal=get_int("intensityMinutesGoal", 150),
            highly_active_seconds=get_int("highlyActiveSeconds", 0),
            active_seconds=get_int("activeSeconds", 0),
            sedentary_seconds=get_int("sedentarySeconds", 0),
            sleeping_seconds=get_int("sleepingSeconds", 0),
            avg_waking_respiration_value=get_float("avgWakingRespirationValue"),
            highest_respiration_value=get_float("highestRespirationValue"),
            lowest_respiration_value=get_float("lowestRespirationValue"),
            avg_spo2_value=get_float("averageSpO2"),
            lowest_spo2_value=get_float("lowestSpO2"),
            latest_spo2_value=get_float("latestSpO2"),
            hrv_status=data.get("hrvStatus"),
            activities_count=get_int("activitiesCount", 0),
            user_daily_summary_id=data.get("userDailySummaryId"),
            raw_data=data,
        )

    @property
    def step_goal_percentage(self) -> float:
        """Calculate percentage of step goal achieved."""
        if self.daily_step_goal > 0:
            return (self.total_steps / self.daily_step_goal) * 100.0
        return 0.0

    @property
    def total_intensity_minutes(self) -> int:
        """Get total intensity minutes (moderate + 2*vigorous)."""
        return self.moderate_intensity_minutes + (2 * self.vigorous_intensity_minutes)

    @property
    def body_battery_net_change(self) -> int | None:
        """Get net body battery change for the day."""
        if (
            self.body_battery_charged_value is not None
            and self.body_battery_drained_value is not None
        ):
            return self.body_battery_charged_value - self.body_battery_drained_value
        return None

    def to_stats(self) -> DailyStats:
        """Convert to simplified DailyStats object."""
        return DailyStats(
            calendar_date=self.calendar_date,
            total_steps=self.total_steps,
            step_goal=self.daily_step_goal,
            total_distance_meters=float(self.total_distance_meters),
            active_calories=self.active_kilocalories,
            total_calories=self.total_kilocalories,
            floors_ascended=self.floors_ascended,
            resting_heart_rate=self.resting_heart_rate,
            max_heart_rate=self.max_heart_rate,
            min_heart_rate=self.min_heart_rate,
            avg_stress_level=self.avg_stress_level,
            max_stress_level=self.max_stress_level,
            body_battery_high=self.body_battery_highest_value,
            body_battery_low=self.body_battery_lowest_value,
            body_battery_charged=self.body_battery_charged_value,
            body_battery_drained=self.body_battery_drained_value,
            moderate_intensity_minutes=self.moderate_intensity_minutes,
            vigorous_intensity_minutes=self.vigorous_intensity_minutes,
            avg_respiration_rate=self.avg_waking_respiration_value,
            avg_spo2=self.avg_spo2_value,
            lowest_spo2=self.lowest_spo2_value,
        )
```

### src/garmer/models/heart_rate.py

```python
"""Heart rate data models for Garmin heart rate monitoring."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class HeartRateSample(GarminBaseModel):
    """A single heart rate measurement sample."""

    timestamp: datetime | None = None
    heart_rate: int = 0

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "HeartRateSample":
        """Parse heart rate sample from Garmin response."""
        return cls(
            timestamp=parse_garmin_timestamp(data.get("timestamp")),
            heart_rate=data.get("heartRate", data.get("value", 0)),
        )


class HeartRateZone(GarminBaseModel):
    """Heart rate training zone."""

    zone_number: int = 0
    zone_name: str = ""
    min_hr: int = 0
    max_hr: int = 0
    time_in_zone_seconds: int = Field(alias="secsInZone", default=0)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "HeartRateZone":
        """Parse heart rate zone from Garmin response."""
        return cls(
            zone_number=data.get("zoneNumber", 0),
            zone_name=data.get("zoneName", f"Zone {data.get('zoneNumber', 0)}"),
            min_hr=data.get("zoneLowBoundary", 0),
            max_hr=data.get("zoneHighBoundary", 0),
            time_in_zone_seconds=data.get("secsInZone", 0),
        )

    @property
    def time_in_zone_minutes(self) -> float:
        """Get time in zone in minutes."""
        return self.time_in_zone_seconds / 60.0


class HeartRateData(GarminBaseModel):
    """Heart rate data for a specific day or time period."""

    # Date info
    calendar_date: str | None = Field(alias="calendarDate", default=None)
    start_timestamp: datetime | None = Field(alias="startTimestampGMT", default=None)
    end_timestamp: datetime | None = Field(alias="endTimestampGMT", default=None)

    # Summary statistics
    resting_heart_rate: int | None = Field(alias="restingHeartRate", default=None)
    max_heart_rate: int | None = Field(alias="maxHeartRate", default=None)
    min_heart_rate: int | None = Field(alias="minHeartRate", default=None)
    avg_heart_rate: int | None = Field(alias="averageHeartRate", default=None)

    # Last 7-day average
    last_seven_days_avg_resting_hr: int | None = Field(
        alias="lastSevenDaysAvgRestingHeartRate", default=None
    )

    # Heart rate samples throughout the day
    heart_rate_samples: list[HeartRateSample] = Field(
        alias="heartRateValues", default_factory=list
    )

    # Heart rate zones
    heart_rate_zones: list[HeartRateZone] = Field(default_factory=list)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "HeartRateData":
        """Parse heart rate data from Garmin API response."""
        # Parse heart rate samples
        samples = []
        raw_samples = data.get("heartRateValues", [])
        if raw_samples:
            for sample in raw_samples:
                if isinstance(sample, list) and len(sample) >= 2:
                    samples.append(
                        HeartRateSample(
                            timestamp=parse_garmin_timestamp(sample[0]),
                            heart_rate=sample[1] if sample[1] else 0,
                        )
                    )
                elif isinstance(sample, dict):
                    samples.append(HeartRateSample.from_garmin_response(sample))

        # Parse heart rate zones
        zones = []
        raw_zones = data.get("heartRateZones", [])
        for zone_data in raw_zones:
            zones.append(HeartRateZone.from_garmin_response(zone_data))

        return cls(
            calendar_date=data.get("calendarDate"),
            start_timestamp=parse_garmin_timestamp(data.get("startTimestampGMT")),
            end_timestamp=parse_garmin_timestamp(data.get("endTimestampGMT")),
            resting_heart_rate=data.get("restingHeartRate"),
            max_heart_rate=data.get("maxHeartRate"),
            min_heart_rate=data.get("minHeartRate"),
            avg_heart_rate=data.get("averageHeartRate"),
            last_seven_days_avg_resting_hr=data.get("lastSevenDaysAvgRestingHeartRate"),
            heart_rate_samples=samples,
            heart_rate_zones=zones,
            raw_data=data,
        )

    def get_samples_in_range(
        self, start: datetime, end: datetime
    ) -> list[HeartRateSample]:
        """Get heart rate samples within a time range."""
        return [
            s
            for s in self.heart_rate_samples
            if s.timestamp and start <= s.timestamp <= end
        ]

    def get_average_in_range(self, start: datetime, end: datetime) -> float | None:
        """Calculate average heart rate within a time range."""
        samples = self.get_samples_in_range(start, end)
        valid_samples = [s.heart_rate for s in samples if s.heart_rate > 0]
        if valid_samples:
            return sum(valid_samples) / len(valid_samples)
        return None
```

### src/garmer/models/hydration.py

```python
"""Hydration data models for tracking water intake."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class HydrationData(GarminBaseModel):
    """Hydration/water intake data for a specific day."""

    # Date info
    calendar_date: str | None = Field(alias="calendarDate", default=None)

    # Intake metrics (in milliliters)
    total_intake_ml: int = Field(alias="valueInML", default=0)
    goal_ml: int = Field(alias="goalInML", default=2500)

    # Sweat loss (from activities)
    sweat_loss_ml: int = Field(alias="sweatLossInML", default=0)

    # Activity adjustment
    activity_intake_ml: int = Field(alias="activityIntakeInML", default=0)

    # Timestamp of last update
    last_entry_timestamp: datetime | None = Field(
        alias="lastEntryTimestampGMT", default=None
    )

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "HydrationData":
        """Parse hydration data from Garmin API response.

        Handles both the daily endpoint format and the stats endpoint format.
        """

        # Helper to get value from either camelCase or snake_case key
        def get_val(camel: str, snake: str, default: Any = None) -> Any:
            return data.get(camel, data.get(snake, default))

        return cls(
            calendar_date=get_val("calendarDate", "calendar_date"),
            total_intake_ml=int(get_val("valueInML", "value_in_ml", 0)),
            goal_ml=int(get_val("goalInML", "goal_in_ml", 2500)),
            sweat_loss_ml=int(get_val("sweatLossInML", "sweat_loss_in_ml", 0)),
            activity_intake_ml=int(
                get_val("activityIntakeInML", "activity_intake_in_ml", 0)
            ),
            last_entry_timestamp=parse_garmin_timestamp(
                get_val("lastEntryTimestampGMT", "last_entry_timestamp_gmt")
            ),
            raw_data=data,
        )

    @property
    def total_intake_liters(self) -> float:
        """Get total intake in liters."""
        return self.total_intake_ml / 1000.0

    @property
    def total_intake_oz(self) -> float:
        """Get total intake in fluid ounces."""
        return self.total_intake_ml / 29.5735

    @property
    def goal_liters(self) -> float:
        """Get goal in liters."""
        return self.goal_ml / 1000.0

    @property
    def goal_oz(self) -> float:
        """Get goal in fluid ounces."""
        return self.goal_ml / 29.5735

    @property
    def goal_percentage(self) -> float:
        """Calculate percentage of hydration goal achieved."""
        if self.goal_ml > 0:
            return (self.total_intake_ml / self.goal_ml) * 100.0
        return 0.0

    @property
    def goal_reached(self) -> bool:
        """Check if hydration goal was reached."""
        return self.total_intake_ml >= self.goal_ml

    @property
    def net_intake_ml(self) -> int:
        """Get net intake (total intake minus sweat loss)."""
        return self.total_intake_ml - self.sweat_loss_ml

    @property
    def remaining_ml(self) -> int:
        """Get remaining intake to reach goal."""
        return max(0, self.goal_ml - self.total_intake_ml)
```

### src/garmer/models/respiration.py

```python
"""Respiration data models for breathing rate tracking."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class RespirationSample(GarminBaseModel):
    """A single respiration rate sample."""

    timestamp: datetime | None = None
    respiration_value: float | None = None

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "RespirationSample":
        """Parse respiration sample from Garmin response."""
        return cls(
            timestamp=parse_garmin_timestamp(data.get("startTimeGMT")),
            respiration_value=data.get("respirationValue"),
        )


class RespirationData(GarminBaseModel):
    """Respiration rate data for a specific day."""

    # Date info
    calendar_date: str | None = Field(alias="calendarDate", default=None)
    start_timestamp: datetime | None = Field(alias="startTimestampGMT", default=None)
    end_timestamp: datetime | None = Field(alias="endTimestampGMT", default=None)

    # Summary statistics (breaths per minute)
    avg_waking_respiration: float | None = Field(
        alias="avgWakingRespirationValue", default=None
    )
    avg_sleeping_respiration: float | None = Field(
        alias="avgSleepingRespirationValue", default=None
    )
    highest_respiration: float | None = Field(
        alias="highestRespirationValue", default=None
    )
    lowest_respiration: float | None = Field(
        alias="lowestRespirationValue", default=None
    )

    # Respiration samples throughout the day
    respiration_samples: list[RespirationSample] = Field(
        alias="respirationValuesArray", default_factory=list
    )

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "RespirationData":
        """Parse respiration data from Garmin API response."""
        # Parse respiration samples
        samples = []
        raw_samples = data.get("respirationValuesArray", [])
        if raw_samples:
            for sample in raw_samples:
                if isinstance(sample, list) and len(sample) >= 2:
                    samples.append(
                        RespirationSample(
                            timestamp=parse_garmin_timestamp(sample[0]),
                            respiration_value=sample[1],
                        )
                    )
                elif isinstance(sample, dict):
                    samples.append(RespirationSample.from_garmin_response(sample))

        return cls(
            calendar_date=data.get("calendarDate"),
            start_timestamp=parse_garmin_timestamp(data.get("startTimestampGMT")),
            end_timestamp=parse_garmin_timestamp(data.get("endTimestampGMT")),
            avg_waking_respiration=data.get("avgWakingRespirationValue"),
            avg_sleeping_respiration=data.get("avgSleepingRespirationValue"),
            highest_respiration=data.get("highestRespirationValue"),
            lowest_respiration=data.get("lowestRespirationValue"),
            respiration_samples=samples,
            raw_data=data,
        )

    def get_valid_samples(self) -> list[RespirationSample]:
        """Get only valid respiration measurements."""
        return [s for s in self.respiration_samples if s.respiration_value is not None]

    @property
    def respiration_range(self) -> float | None:
        """Get the range between highest and lowest respiration."""
        if self.highest_respiration and self.lowest_respiration:
            return self.highest_respiration - self.lowest_respiration
        return None
```

### src/garmer/models/sleep.py

```python
"""Sleep data models for Garmin sleep tracking."""

from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class SleepLevel(str, Enum):
    """Sleep level/phase types."""

    DEEP = "deep"
    LIGHT = "light"
    REM = "rem"
    AWAKE = "awake"
    UNMEASURABLE = "unmeasurable"


class SleepPhase(GarminBaseModel):
    """Represents a phase/segment within a sleep session."""

    start_time: datetime | None = None
    end_time: datetime | None = None
    level: SleepLevel = SleepLevel.UNMEASURABLE
    duration_seconds: int = 0

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "SleepPhase":
        """Parse sleep phase from Garmin response."""
        level_map = {
            "deep": SleepLevel.DEEP,
            "light": SleepLevel.LIGHT,
            "rem": SleepLevel.REM,
            "awake": SleepLevel.AWAKE,
        }
        raw_level = data.get("sleepLevel", "unmeasurable").lower()
        level = level_map.get(raw_level, SleepLevel.UNMEASURABLE)

        return cls(
            start_time=parse_garmin_timestamp(data.get("startGMT")),
            end_time=parse_garmin_timestamp(data.get("endGMT")),
            level=level,
            duration_seconds=data.get("durationInSeconds", 0),
        )


class SleepMovement(GarminBaseModel):
    """Represents movement data during sleep."""

    start_time: datetime | None = None
    end_time: datetime | None = None
    activity_level: float = 0.0

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "SleepMovement":
        """Parse sleep movement from Garmin response."""
        return cls(
            start_time=parse_garmin_timestamp(data.get("startGMT")),
            end_time=parse_garmin_timestamp(data.get("endGMT")),
            activity_level=data.get("activityLevel", 0.0),
        )


class SleepData(GarminBaseModel):
    """Represents a complete sleep session with all metrics."""

    # Identifiers
    sleep_id: int | None = Field(alias="id", default=None)
    user_profile_pk: int | None = Field(alias="userProfilePK", default=None)
    calendar_date: str | None = Field(alias="calendarDate", default=None)

    # Timing
    sleep_start: datetime | None = Field(alias="sleepStartTimestampGMT", default=None)
    sleep_end: datetime | None = Field(alias="sleepEndTimestampGMT", default=None)
    sleep_start_local: datetime | None = Field(alias="sleepStartTimestampLocal", default=None)
    sleep_end_local: datetime | None = Field(alias="sleepEndTimestampLocal", default=None)

    # Duration metrics (in seconds)
    total_sleep_seconds: int = Field(alias="sleepTimeSeconds", default=0)
    deep_sleep_seconds: int = Field(alias="deepSleepSeconds", default=0)
    light_sleep_seconds: int = Field(alias="lightSleepSeconds", default=0)
    rem_sleep_seconds: int = Field(alias="remSleepSeconds", default=0)
    awake_seconds: int = Field(alias="awakeSleepSeconds", default=0)
    unmeasurable_seconds: int = Field(alias="unmeasurableSleepSeconds", default=0)

    # Quality metrics
    sleep_score: int | None = Field(alias="sleepScores", default=None)
    overall_score: int | None = Field(alias="overallScore", default=None)
    quality_score: int | None = Field(alias="qualityScore", default=None)
    recovery_score: int | None = Field(alias="recoveryScore", default=None)
    rem_score: int | None = Field(alias="remScore", default=None)
    light_score: int | None = Field(alias="lightScore", default=None)
    deep_score: int | None = Field(alias="deepScore", default=None)
    restlessness_score: int | None = Field(alias="restlessnessScore", default=None)

    # Heart rate during sleep
    avg_sleep_heart_rate: int | None = Field(alias="averageSleepHeartRate", default=None)
    lowest_sleep_heart_rate: int | None = Field(alias="lowestSleepHeartRate", default=None)
    highest_sleep_heart_rate: int | None = Field(alias="highestSleepHeartRate", default=None)

    # Respiration
    avg_sleep_respiration: float | None = Field(alias="averageSleepRespiration", default=None)
    lowest_sleep_respiration: float | None = Field(alias="lowestSleepRespiration", default=None)
    highest_sleep_respiration: float | None = Field(alias="highestSleepRespiration", default=None)

    # SpO2
    avg_spo2: float | None = Field(alias="averageSpO2", default=None)
    lowest_spo2: float | None = Field(alias="lowestSpO2", default=None)

    # Stress
    avg_sleep_stress: float | None = Field(alias="averageSleepStress", default=None)

    # HRV
    avg_hrv: float | None = Field(alias="avgSleepHrv", default=None)
    hrv_status: str | None = Field(alias="hrvStatus", default=None)

    # Body battery
    body_battery_change: int | None = Field(alias="bodyBatteryChange", default=None)

    # Sleep phases breakdown
    sleep_phases: list[SleepPhase] = Field(default_factory=list)
    sleep_movements: list[SleepMovement] = Field(default_factory=list)

    # Feedback
    sleep_feedback: str | None = Field(alias="sleepFeedback", default=None)
    sleep_need: int | None = Field(alias="sleepNeed", default=None)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "SleepData":
        """Parse sleep data from Garmin API response."""
        # Parse sleep phases if available
        sleep_phases = []
        raw_phases = data.get("sleepLevels", [])
        for phase_data in raw_phases:
            sleep_phases.append(SleepPhase.from_garmin_response(phase_data))

        # Parse sleep movements if available
        sleep_movements = []
        raw_movements = data.get("sleepMovement", [])
        for movement_data in raw_movements:
            sleep_movements.append(SleepMovement.from_garmin_response(movement_data))

        # Handle nested sleep scores
        sleep_scores = data.get("sleepScores", {})
        if isinstance(sleep_scores, dict):
            overall_score = sleep_scores.get("overall", {}).get("value")
            quality_score = sleep_scores.get("quality", {}).get("value")
            recovery_score = sleep_scores.get("recovery", {}).get("value")
            rem_score = sleep_scores.get("rem", {}).get("value")
            light_score = sleep_scores.get("light", {}).get("value")
            deep_score = sleep_scores.get("deep", {}).get("value")
        else:
            overall_score = quality_score = recovery_score = None
            rem_score = light_score = deep_score = None

        return cls(
            sleep_id=data.get("id"),
            user_profile_pk=data.get("userProfilePK"),
            calendar_date=data.get("calendarDate"),
            sleep_start=parse_garmin_timestamp(data.get("sleepStartTimestampGMT")),
            sleep_end=parse_garmin_timestamp(data.get("sleepEndTimestampGMT")),
            sleep_start_local=parse_garmin_timestamp(data.get("sleepStartTimestampLocal")),
            sleep_end_local=parse_garmin_timestamp(data.get("sleepEndTimestampLocal")),
            total_sleep_seconds=data.get("sleepTimeSeconds", 0),
            deep_sleep_seconds=data.get("deepSleepSeconds", 0),
            light_sleep_seconds=data.get("lightSleepSeconds", 0),
            rem_sleep_seconds=data.get("remSleepSeconds", 0),
            awake_seconds=data.get("awakeSleepSeconds", 0),
            unmeasurable_seconds=data.get("unmeasurableSleepSeconds", 0),
            overall_score=overall_score,
            quality_score=quality_score,
            recovery_score=recovery_score,
            rem_score=rem_score,
            light_score=light_score,
            deep_score=deep_score,
            restlessness_score=data.get("restlessnessScore"),
            avg_sleep_heart_rate=data.get("averageSleepHeartRate"),
            lowest_sleep_heart_rate=data.get("lowestSleepHeartRate"),
            highest_sleep_heart_rate=data.get("highestSleepHeartRate"),
            avg_sleep_respiration=data.get("averageSleepRespiration"),
            lowest_sleep_respiration=data.get("lowestSleepRespiration"),
            highest_sleep_respiration=data.get("highestSleepRespiration"),
            avg_spo2=data.get("averageSpO2"),
            lowest_spo2=data.get("lowestSpO2"),
            avg_sleep_stress=data.get("averageSleepStress"),
            avg_hrv=data.get("avgSleepHrv"),
            hrv_status=data.get("hrvStatus"),
            body_battery_change=data.get("bodyBatteryChange"),
            sleep_phases=sleep_phases,
            sleep_movements=sleep_movements,
            sleep_feedback=data.get("sleepFeedback"),
            sleep_need=data.get("sleepNeed"),
            raw_data=data,
        )

    @property
    def total_sleep_hours(self) -> float:
        """Get total sleep time in hours."""
        return self.total_sleep_seconds / 3600.0

    @property
    def deep_sleep_hours(self) -> float:
        """Get deep sleep time in hours."""
        return self.deep_sleep_seconds / 3600.0

    @property
    def light_sleep_hours(self) -> float:
        """Get light sleep time in hours."""
        return self.light_sleep_seconds / 3600.0

    @property
    def rem_sleep_hours(self) -> float:
        """Get REM sleep time in hours."""
        return self.rem_sleep_seconds / 3600.0

    @property
    def sleep_efficiency(self) -> float | None:
        """Calculate sleep efficiency (time asleep / time in bed)."""
        if self.sleep_start and self.sleep_end:
            time_in_bed = (self.sleep_end - self.sleep_start).total_seconds()
            if time_in_bed > 0:
                return (self.total_sleep_seconds / time_in_bed) * 100.0
        return None

    @property
    def deep_sleep_percentage(self) -> float:
        """Get deep sleep as percentage of total sleep."""
        if self.total_sleep_seconds > 0:
            return (self.deep_sleep_seconds / self.total_sleep_seconds) * 100.0
        return 0.0

    @property
    def rem_sleep_percentage(self) -> float:
        """Get REM sleep as percentage of total sleep."""
        if self.total_sleep_seconds > 0:
            return (self.rem_sleep_seconds / self.total_sleep_seconds) * 100.0
        return 0.0
```

### src/garmer/models/steps.py

```python
"""Steps data models for Garmin step tracking."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class StepsSample(GarminBaseModel):
    """A steps measurement for a time interval."""

    start_time: datetime | None = None
    end_time: datetime | None = None
    steps: int = 0
    activity_type: str | None = None

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "StepsSample":
        """Parse steps sample from Garmin response."""
        return cls(
            start_time=parse_garmin_timestamp(data.get("startGMT")),
            end_time=parse_garmin_timestamp(data.get("endGMT")),
            steps=data.get("steps", 0),
            activity_type=data.get("primaryActivityLevel"),
        )


class StepsData(GarminBaseModel):
    """Steps data for a specific day."""

    # Date info
    calendar_date: str | None = Field(alias="calendarDate", default=None)

    # Step counts
    total_steps: int = Field(alias="totalSteps", default=0)
    step_goal: int = Field(alias="stepGoal", default=10000)
    total_distance_meters: float = Field(alias="totalDistanceMeters", default=0.0)

    # Activity breakdown
    highly_active_seconds: int = Field(alias="highlyActiveSeconds", default=0)
    active_seconds: int = Field(alias="activeSeconds", default=0)
    sedentary_seconds: int = Field(alias="sedentarySeconds", default=0)
    sleeping_seconds: int = Field(alias="sleepingSeconds", default=0)

    # Floors
    floors_ascended: int = Field(alias="floorsAscended", default=0)
    floors_descended: int = Field(alias="floorsDescended", default=0)
    floors_goal: int = Field(alias="floorsGoal", default=10)

    # Intensity minutes
    moderate_intensity_minutes: int = Field(alias="moderateIntensityMinutes", default=0)
    vigorous_intensity_minutes: int = Field(alias="vigorousIntensityMinutes", default=0)
    intensity_minutes_goal: int = Field(alias="intensityMinutesGoal", default=150)

    # Steps samples throughout the day
    steps_samples: list[StepsSample] = Field(default_factory=list)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "StepsData":
        """Parse steps data from Garmin API response."""
        # Parse step samples if available
        samples = []
        raw_samples = data.get("stepsSamples", [])
        for sample_data in raw_samples:
            samples.append(StepsSample.from_garmin_response(sample_data))

        return cls(
            calendar_date=data.get("calendarDate"),
            total_steps=data.get("totalSteps", 0),
            step_goal=data.get("stepGoal", 10000),
            total_distance_meters=data.get("totalDistanceMeters", 0.0),
            highly_active_seconds=data.get("highlyActiveSeconds", 0),
            active_seconds=data.get("activeSeconds", 0),
            sedentary_seconds=data.get("sedentarySeconds", 0),
            sleeping_seconds=data.get("sleepingSeconds", 0),
            floors_ascended=data.get("floorsAscended", 0),
            floors_descended=data.get("floorsDescended", 0),
            floors_goal=data.get("floorsGoal", 10),
            moderate_intensity_minutes=data.get("moderateIntensityMinutes", 0),
            vigorous_intensity_minutes=data.get("vigorousIntensityMinutes", 0),
            intensity_minutes_goal=data.get("intensityMinutesGoal", 150),
            steps_samples=samples,
            raw_data=data,
        )

    @property
    def goal_percentage(self) -> float:
        """Calculate percentage of step goal achieved."""
        if self.step_goal > 0:
            return (self.total_steps / self.step_goal) * 100.0
        return 0.0

    @property
    def goal_reached(self) -> bool:
        """Check if step goal was reached."""
        return self.total_steps >= self.step_goal

    @property
    def total_distance_km(self) -> float:
        """Get total distance in kilometers."""
        return self.total_distance_meters / 1000.0

    @property
    def total_distance_miles(self) -> float:
        """Get total distance in miles."""
        return self.total_distance_meters / 1609.344

    @property
    def highly_active_minutes(self) -> float:
        """Get highly active time in minutes."""
        return self.highly_active_seconds / 60.0

    @property
    def active_minutes(self) -> float:
        """Get active time in minutes."""
        return self.active_seconds / 60.0

    @property
    def sedentary_hours(self) -> float:
        """Get sedentary time in hours."""
        return self.sedentary_seconds / 3600.0

    @property
    def total_intensity_minutes(self) -> int:
        """Get total intensity minutes (moderate + 2*vigorous)."""
        return self.moderate_intensity_minutes + (2 * self.vigorous_intensity_minutes)

    @property
    def floors_goal_reached(self) -> bool:
        """Check if floors goal was reached."""
        return self.floors_ascended >= self.floors_goal
```

### src/garmer/models/stress.py

```python
"""Stress data models for Garmin stress monitoring."""

from datetime import datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel, parse_garmin_timestamp


class StressSample(GarminBaseModel):
    """A single stress measurement sample."""

    timestamp: datetime | None = None
    stress_level: int = Field(default=-1)  # -1 indicates no measurement

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "StressSample":
        """Parse stress sample from Garmin response."""
        return cls(
            timestamp=parse_garmin_timestamp(data.get("timestamp")),
            stress_level=data.get("stressLevel", -1),
        )

    @property
    def is_valid(self) -> bool:
        """Check if this is a valid stress measurement."""
        return self.stress_level >= 0

    @property
    def stress_category(self) -> str:
        """Get stress level category."""
        if self.stress_level < 0:
            return "unmeasured"
        elif self.stress_level <= 25:
            return "rest"
        elif self.stress_level <= 50:
            return "low"
        elif self.stress_level <= 75:
            return "medium"
        else:
            return "high"


class StressData(GarminBaseModel):
    """Stress data for a specific day."""

    # Date info
    calendar_date: str | None = Field(alias="calendarDate", default=None)
    start_timestamp: datetime | None = Field(alias="startTimestampGMT", default=None)
    end_timestamp: datetime | None = Field(alias="endTimestampGMT", default=None)

    # Summary statistics
    overall_stress_level: int | None = Field(alias="overallStressLevel", default=None)
    avg_stress_level: int | None = Field(alias="avgStressLevel", default=None)
    max_stress_level: int | None = Field(alias="maxStressLevel", default=None)

    # Time in different stress states (in seconds)
    rest_stress_duration: int = Field(alias="restStressDuration", default=0)
    low_stress_duration: int = Field(alias="lowStressDuration", default=0)
    medium_stress_duration: int = Field(alias="mediumStressDuration", default=0)
    high_stress_duration: int = Field(alias="highStressDuration", default=0)

    # Activity duration
    activity_stress_duration: int = Field(alias="activityStressDuration", default=0)
    uncategorized_stress_duration: int = Field(
        alias="uncategorizedStressDuration", default=0
    )

    # Body battery correlation
    body_battery_charged: int | None = Field(alias="bodyBatteryCharged", default=None)
    body_battery_drained: int | None = Field(alias="bodyBatteryDrained", default=None)

    # Stress samples throughout the day
    stress_samples: list[StressSample] = Field(
        alias="stressValuesArray", default_factory=list
    )

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "StressData":
        """Parse stress data from Garmin API response.

        Handles both the daily wellness endpoint format and the stats endpoint format.
        """
        # Parse stress samples
        samples = []
        raw_samples = data.get("stressValuesArray", [])
        if raw_samples:
            for sample in raw_samples:
                if isinstance(sample, list) and len(sample) >= 2:
                    samples.append(
                        StressSample(
                            timestamp=parse_garmin_timestamp(sample[0]),
                            stress_level=sample[1] if sample[1] is not None else -1,
                        )
                    )
                elif isinstance(sample, dict):
                    samples.append(StressSample.from_garmin_response(sample))

        # Helper to get value from either camelCase or snake_case key
        def get_val(camel: str, snake: str, default: Any = None) -> Any:
            return data.get(camel, data.get(snake, default))

        return cls(
            calendar_date=get_val("calendarDate", "calendar_date"),
            start_timestamp=parse_garmin_timestamp(
                get_val("startTimestampGMT", "start_timestamp_gmt")
            ),
            end_timestamp=parse_garmin_timestamp(
                get_val("endTimestampGMT", "end_timestamp_gmt")
            ),
            overall_stress_level=get_val("overallStressLevel", "overall_stress_level"),
            avg_stress_level=get_val("avgStressLevel", "avg_stress_level"),
            max_stress_level=get_val("maxStressLevel", "max_stress_level"),
            rest_stress_duration=get_val("restStressDuration", "rest_stress_duration", 0),
            low_stress_duration=get_val("lowStressDuration", "low_stress_duration", 0),
            medium_stress_duration=get_val("mediumStressDuration", "medium_stress_duration", 0),
            high_stress_duration=get_val("highStressDuration", "high_stress_duration", 0),
            activity_stress_duration=get_val("activityStressDuration", "activity_stress_duration", 0),
            uncategorized_stress_duration=get_val("uncategorizedStressDuration", "uncategorized_stress_duration", 0),
            body_battery_charged=get_val("bodyBatteryChargedValue", "body_battery_charged_value"),
            body_battery_drained=get_val("bodyBatteryDrainedValue", "body_battery_drained_value"),
            stress_samples=samples,
            raw_data=data,
        )

    @property
    def rest_duration_hours(self) -> float:
        """Get rest duration in hours."""
        return self.rest_stress_duration / 3600.0

    @property
    def low_stress_hours(self) -> float:
        """Get low stress duration in hours."""
        return self.low_stress_duration / 3600.0

    @property
    def medium_stress_hours(self) -> float:
        """Get medium stress duration in hours."""
        return self.medium_stress_duration / 3600.0

    @property
    def high_stress_hours(self) -> float:
        """Get high stress duration in hours."""
        return self.high_stress_duration / 3600.0

    @property
    def total_measured_duration_hours(self) -> float:
        """Get total measured stress duration in hours."""
        total_seconds = (
            self.rest_stress_duration
            + self.low_stress_duration
            + self.medium_stress_duration
            + self.high_stress_duration
        )
        return total_seconds / 3600.0

    def get_valid_samples(self) -> list[StressSample]:
        """Get only valid stress measurements."""
        return [s for s in self.stress_samples if s.is_valid]
```

### src/garmer/models/user.py

```python
"""User profile and settings models for Garmin accounts."""

from datetime import date, datetime
from typing import Any

from pydantic import Field

from garmer.models.base import GarminBaseModel


class UserSettings(GarminBaseModel):
    """User settings and preferences."""

    # Display preferences
    preferred_locale: str | None = Field(alias="preferredLocale", default=None)
    measurement_system: str | None = Field(alias="measurementSystem", default=None)
    date_format: str | None = Field(alias="dateFormat", default=None)
    time_format: str | None = Field(alias="timeFormat", default=None)

    # Goals
    step_goal: int = Field(alias="stepGoal", default=10000)
    floors_goal: int = Field(alias="floorsGoal", default=10)
    intensity_minutes_goal: int = Field(alias="intensityMinutesGoal", default=150)
    calories_goal: int | None = Field(alias="caloriesGoal", default=None)

    # Heart rate zones
    max_heart_rate: int | None = Field(alias="maxHeartRate", default=None)
    resting_heart_rate: int | None = Field(alias="restingHeartRate", default=None)

    # Sleep
    sleep_time: str | None = Field(alias="sleepTime", default=None)
    wake_time: str | None = Field(alias="wakeTime", default=None)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "UserSettings":
        """Parse user settings from Garmin API response."""
        return cls.model_validate(data)


class UserProfile(GarminBaseModel):
    """Garmin user profile information."""

    # Identity
    profile_id: int | None = Field(alias="profileId", default=None)
    garmin_guid: str | None = Field(alias="garminGUID", default=None)
    display_name: str | None = Field(alias="displayName", default=None)
    full_name: str | None = Field(alias="fullName", default=None)
    user_name: str | None = Field(alias="userName", default=None)

    # Personal info
    email: str | None = Field(alias="email", default=None)
    gender: str | None = Field(alias="gender", default=None)
    birth_date: date | None = Field(alias="birthDate", default=None)
    age: int | None = Field(default=None)

    # Physical attributes
    height_cm: float | None = Field(alias="height", default=None)
    weight_kg: float | None = Field(alias="weight", default=None)

    # Location
    country_code: str | None = Field(alias="countryCode", default=None)
    time_zone: str | None = Field(alias="timeZone", default=None)
    locale: str | None = Field(alias="locale", default=None)

    # Account info
    registration_date: datetime | None = Field(alias="registrationDate", default=None)

    # Avatar
    profile_image_url: str | None = Field(alias="profileImageUrl", default=None)
    profile_image_url_large: str | None = Field(
        alias="profileImageUrlLarge", default=None
    )

    # Settings
    settings: UserSettings | None = Field(default=None)

    # Raw data
    raw_data: dict[str, Any] | None = Field(default=None, exclude=True)

    @classmethod
    def from_garmin_response(cls, data: dict[str, Any]) -> "UserProfile":
        """Parse user profile from Garmin API response."""
        # Parse birth date if string
        birth_date = data.get("birthDate")
        if isinstance(birth_date, str):
            try:
                birth_date = date.fromisoformat(birth_date)
            except ValueError:
                birth_date = None

        # Parse registration date
        reg_date = data.get("registrationDate")
        if isinstance(reg_date, str):
            try:
                reg_date = datetime.fromisoformat(reg_date.replace("Z", "+00:00"))
            except ValueError:
                reg_date = None

        # Parse settings if available
        settings_data = data.get("userSettings") or data.get("settings")
        settings = (
            UserSettings.from_garmin_response(settings_data) if settings_data else None
        )

        return cls(
            profile_id=data.get("profileId") or data.get("id"),
            garmin_guid=data.get("garminGUID"),
            display_name=data.get("displayName"),
            full_name=data.get("fullName"),
            user_name=data.get("userName"),
            email=data.get("email"),
            gender=data.get("gender"),
            birth_date=birth_date,
            age=data.get("age"),
            height_cm=data.get("height"),
            weight_kg=data.get("weight"),
            country_code=data.get("countryCode"),
            time_zone=data.get("timeZone"),
            locale=data.get("locale"),
            registration_date=reg_date,
            profile_image_url=data.get("profileImageUrl"),
            profile_image_url_large=data.get("profileImageUrlLarge"),
            settings=settings,
            raw_data=data,
        )

    @property
    def height_inches(self) -> float | None:
        """Get height in inches."""
        if self.height_cm:
            return self.height_cm / 2.54
        return None

    @property
    def height_feet_inches(self) -> tuple[int, float] | None:
        """Get height as (feet, inches) tuple."""
        if self.height_cm:
            total_inches = self.height_cm / 2.54
            feet = int(total_inches // 12)
            inches = total_inches % 12
            return (feet, round(inches, 1))
        return None

    @property
    def weight_lbs(self) -> float | None:
        """Get weight in pounds."""
        if self.weight_kg:
            return self.weight_kg * 2.20462
        return None

    @property
    def bmi(self) -> float | None:
        """Calculate BMI if height and weight are available."""
        if self.height_cm and self.weight_kg:
            height_m = self.height_cm / 100.0
            return self.weight_kg / (height_m**2)
        return None
```

