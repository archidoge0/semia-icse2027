---
name: vitavault
description: Import and query VitaVault health exports (JSON/CSV from iOS app). Use when user asks about their health data, lab results, medications, sleep trends, heart rate, steps, weight, nutrition, or wants health summaries for morning briefings. Also use when setting up VitaVault data import, querying health trends, or preparing health context for AI analysis.
---

# VitaVault Health Data Skill

Import health data exported from the VitaVault iOS app and make it queryable by your AI agent.

## What This Does

VitaVault exports Apple Health data (48 types) as JSON or CSV from your iPhone. This skill:

1. **Imports** export files into `~/vitavault/data/`
2. **Parses** health records into queryable format
3. **Summarizes** health metrics for briefings and analysis
4. **Trends** data over time (sleep, steps, HR, weight, labs)

## Quick Start

```bash
# 1. Import a VitaVault export (JSON or CSV)
python3 scripts/import.py ~/Downloads/vitavault-export.json

# 2. Get today's health summary
python3 scripts/summary.py

# 3. Query specific metrics
python3 scripts/query.py --type heartRate --days 7
python3 scripts/query.py --type sleepAnalysis --days 30
python3 scripts/query.py --type bodyMass --days 90

# 4. Get a prompt-ready health context block (for morning briefings)
python3 scripts/briefing.py
```

## Import

VitaVault exports health data in two formats:

**JSON** (recommended for AI use):
```bash
python3 scripts/import.py ~/Downloads/vitavault-export.json
python3 scripts/import.py ~/Downloads/vitavault-export.json --tag "feb-2026"
```

**CSV**:
```bash
python3 scripts/import.py ~/Downloads/vitavault-export.csv
```

Files are normalized and stored in `~/vitavault/data/`. Each import is timestamped. The latest import is always symlinked at `~/vitavault/data/latest.json`.

Multiple imports merge — newer records update older ones (matched by record ID).

### Getting Export Files

Transfer from iPhone via:
- **AirDrop** to a Mac, then scp to server
- **iCloud Drive / Files app** share → download
- **Email** the export to yourself
- **Direct share** to any cloud storage

## Query

```bash
# All available metric types
python3 scripts/query.py --list-types

# Specific metric with time range
python3 scripts/query.py --type stepCount --days 7
python3 scripts/query.py --type heartRate --days 30 --json
python3 scripts/query.py --type sleepAnalysis --days 14

# Multiple metrics at once
python3 scripts/query.py --type stepCount,heartRate,sleepAnalysis --days 7

# Stats only (avg, min, max, trend direction)
python3 scripts/query.py --type bodyMass --days 90 --stats

# Date range
python3 scripts/query.py --type heartRate --start 2026-02-01 --end 2026-02-15
```

Output defaults to human-readable. Add `--json` for structured output.

## Summary

```bash
# Full health summary (all available metrics, last 24h)
python3 scripts/summary.py

# Week summary
python3 scripts/summary.py --days 7

# JSON output for piping
python3 scripts/summary.py --json
```

## Morning Briefing Integration

```bash
# Generate a compact health block for morning briefings
python3 scripts/briefing.py
```

Output example:
```
🏥 Health (last 24h)
Steps: 8,432 | HR: 72 avg (58-142) | Sleep: 7h 23m
Weight: 185.2 lbs | HRV: 45ms | SpO2: 98%
Trend: Sleep ↑ this week, steps ↓ vs last week
```

This integrates directly with OpenClaw morning briefing cron jobs.

## Supported Data Types

See `references/data-types.md` for the full list of 48 health metrics VitaVault exports, grouped by category (Activity, Body, Vitals, Sleep, Nutrition, Mindfulness).

## Data Format

See `references/schema.md` for the VitaVault JSON export schema (HealthRecord format, metadata structure, schema version 2.0).

## File Layout

```
~/vitavault/
├── data/
│   ├── latest.json          → symlink to most recent import
│   ├── 2026-02-19T06-30.json
│   └── 2026-02-18T18-00.json
└── config.json              → preferences (units, default days, etc.)
```

## [Additional Markdown]

### references/data-types.md

# VitaVault Data Types (Schema v2.0)

48 health metrics exported from Apple Health via VitaVault.

## Activity
| Type | Display Name | Unit |
|------|-------------|------|
| stepCount | Step Count | count |
| distanceWalkingRunning | Walking + Running Distance | mi |
| distanceCycling | Cycling Distance | mi |
| distanceSwimming | Swimming Distance | yd |
| activeEnergyBurned | Active Energy | kcal |
| basalEnergyBurned | Resting Energy (BMR) | kcal |
| appleExerciseTime | Exercise Minutes | min |
| appleStandTime | Stand Hours | hr |
| flightsClimbed | Flights Climbed | count |
| vo2Max | VO2 Max | mL/kg/min |

## Body
| Type | Display Name | Unit |
|------|-------------|------|
| bodyMass | Weight | lb |
| bodyMassIndex | BMI | count |
| height | Height | in |
| bodyFatPercentage | Body Fat | % |
| leanBodyMass | Lean Body Mass | lb |
| waistCircumference | Waist Circumference | in |

## Vitals
| Type | Display Name | Unit |
|------|-------------|------|
| heartRate | Heart Rate | bpm |
| restingHeartRate | Resting Heart Rate | bpm |
| walkingHeartRateAverage | Walking Heart Rate | bpm |
| heartRateVariabilitySDNN | HRV (SDNN) | ms |
| oxygenSaturation | Blood Oxygen (SpO2) | % |
| bloodPressureSystolic | Systolic BP | mmHg |
| bloodPressureDiastolic | Diastolic BP | mmHg |
| respiratoryRate | Respiratory Rate | breaths/min |
| bodyTemperature | Body Temperature | °F |
| bloodGlucose | Blood Glucose | mg/dL |
| electrodermalActivity | Electrodermal Activity | μS |

## Sleep
| Type | Display Name | Unit |
|------|-------------|------|
| sleepAnalysis | Sleep Analysis | category |

Sleep records include category values: InBed, Asleep, AsleepCore, AsleepDeep, AsleepREM, Awake.

## Nutrition
| Type | Display Name | Unit |
|------|-------------|------|
| dietaryEnergyConsumed | Calories | kcal |
| dietaryProtein | Protein | g |
| dietaryCarbohydrates | Carbs | g |
| dietaryFatTotal | Total Fat | g |
| dietaryFatSaturated | Saturated Fat | g |
| dietaryFiber | Fiber | g |
| dietarySugar | Sugar | g |
| dietarySodium | Sodium | mg |
| dietaryCholesterol | Cholesterol | mg |
| dietaryCaffeine | Caffeine | mg |
| dietaryWater | Water | fl_oz |
| dietaryPotassium | Potassium | mg |
| dietaryCalcium | Calcium | mg |
| dietaryIron | Iron | mg |
| dietaryVitaminC | Vitamin C | mg |
| dietaryVitaminD | Vitamin D | IU |

## Mindfulness
| Type | Display Name | Unit |
|------|-------------|------|
| mindfulSession | Mindful Minutes | min |

### references/schema.md

# VitaVault Export Schema (v2.0)

## JSON Export Structure

```json
{
  "exportDate": "2026-02-19T12:30:00Z",
  "schemaVersion": "2.0",
  "deviceInfo": { "model": "iPhone 16 Pro", "os": "iOS 19.3" },
  "recordCount": 14523,
  "records": [ ...HealthRecord objects... ]
}
```

## HealthRecord

```json
{
  "id": "UUID-string",
  "schemaVersion": "2.0",
  "type": "heartRate",
  "value": 72.0,
  "categoryValue": null,
  "unit": "count/min",
  "startDate": "2026-02-19T08:30:00Z",
  "endDate": "2026-02-19T08:30:00Z",
  "timezoneOffsetMinutes": -360,
  "sourceName": "Apple Watch",
  "sourceBundle": "com.apple.health.8FA19FF3",
  "sourceVersion": "11.3",
  "sourceProductType": "Watch7,3",
  "deviceName": "Apple Watch",
  "deviceManufacturer": "Apple Inc.",
  "deviceModel": "Watch",
  "deviceSoftwareVersion": "11.3",
  "metadata": {
    "HKMetadataKeyHeartRateMotionContext": 0
  }
}
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| id | string | Unique record UUID from HealthKit |
| schemaVersion | string | Always "2.0" |
| type | string | One of 48 HealthDataType values |
| value | number/null | Numeric value (null for category types) |
| categoryValue | string/null | Category value (sleep stages, etc.) |
| unit | string | HealthKit unit string |
| startDate | string | ISO 8601 UTC |
| endDate | string | ISO 8601 UTC |
| timezoneOffsetMinutes | int | Local TZ offset at sample time |
| sourceName | string | Data source (Apple Watch, iPhone, etc.) |
| sourceBundle | string/null | Bundle ID of source app |
| metadata | object/null | Optional HealthKit metadata |

### Category Types

Sleep (`sleepAnalysis`) uses `categoryValue` instead of `value`:
- `InBed` - Time in bed
- `Asleep` - Generic asleep (older records)
- `AsleepCore` - Core/light sleep
- `AsleepDeep` - Deep sleep
- `AsleepREM` - REM sleep
- `Awake` - Awake during sleep session

### MetadataValue

Metadata values can be: string, number (double), date (ISO 8601 string), or boolean.

## CSV Export Structure

```csv
id,schemaVersion,type,value,categoryValue,unit,startDate,endDate,timezoneOffsetMinutes,sourceName,sourceBundle
abc-123,2.0,heartRate,72.0,,count/min,2026-02-19T08:30:00Z,2026-02-19T08:30:00Z,-360,Apple Watch,com.apple.health.8FA19FF3
```

Same fields as JSON, flattened. Metadata is omitted in CSV exports.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "brandons7",
  "slug": "vitavault",
  "displayName": "VitaVault",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771509973651,
    "commit": "https://github.com/openclaw/skills/commit/66f4b94390feb299e4c207db51f00670e668ae2b"
  },
  "history": []
}
```

### scripts/briefing.py

```python
#!/usr/bin/env python3
"""Generate a compact health block for OpenClaw morning briefings."""

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path.home() / "vitavault" / "data"
LATEST = DATA_DIR / "latest.json"


def load_data():
    if not LATEST.exists():
        return None
    with open(LATEST, encoding="utf-8") as f:
        return json.load(f)


def parse_date(s):
    s = s.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


def get_latest_value(records, type_key, cutoff):
    """Get most recent value for a metric type within cutoff."""
    matches = []
    for r in records:
        if r.get("type") != type_key:
            continue
        try:
            d = parse_date(r.get("startDate", ""))
        except Exception:
            continue
        if d >= cutoff and r.get("value") is not None:
            matches.append((d, float(r["value"])))
    if not matches:
        return None, None
    matches.sort(key=lambda x: x[0])
    return matches[-1]  # most recent


def get_avg_value(records, type_key, cutoff):
    """Get average value for a metric type within cutoff."""
    values = []
    for r in records:
        if r.get("type") != type_key:
            continue
        try:
            d = parse_date(r.get("startDate", ""))
        except Exception:
            continue
        if d >= cutoff and r.get("value") is not None:
            values.append(float(r["value"]))
    if not values:
        return None
    return sum(values) / len(values)


def get_total_value(records, type_key, cutoff):
    """Get sum of values for a metric type within cutoff (steps, calories, etc.)."""
    total = 0
    for r in records:
        if r.get("type") != type_key:
            continue
        try:
            d = parse_date(r.get("startDate", ""))
        except Exception:
            continue
        if d >= cutoff and r.get("value") is not None:
            total += float(r["value"])
    return total if total > 0 else None


def get_sleep_hours(records, cutoff):
    """Calculate sleep hours from sleep analysis records."""
    total_sec = 0
    for r in records:
        if r.get("type") != "sleepAnalysis":
            continue
        if r.get("categoryValue") not in ("Asleep", "AsleepCore", "AsleepDeep", "AsleepREM"):
            continue
        try:
            start = parse_date(r["startDate"])
            end = parse_date(r["endDate"])
        except Exception:
            continue
        if start >= cutoff - timedelta(hours=12):  # Sleep spans midnight
            total_sec += (end - start).total_seconds()
    if total_sec <= 0:
        return None
    hours = total_sec / 3600
    h, m = int(hours), int((hours % 1) * 60)
    return f"{h}h {m:02d}m"


def week_trend(records, type_key):
    """Compare this week vs last week average."""
    now = datetime.now(timezone.utc)
    this_week = now - timedelta(days=7)
    last_week = now - timedelta(days=14)

    this_vals = []
    last_vals = []
    for r in records:
        if r.get("type") != type_key or r.get("value") is None:
            continue
        try:
            d = parse_date(r.get("startDate", ""))
        except Exception:
            continue
        v = float(r["value"])
        if d >= this_week:
            this_vals.append(v)
        elif d >= last_week:
            last_vals.append(v)

    if not this_vals or not last_vals:
        return None

    this_avg = sum(this_vals) / len(this_vals)
    last_avg = sum(last_vals) / len(last_vals)
    pct = ((this_avg - last_avg) / last_avg) * 100
    if abs(pct) < 2:
        return "→"
    return f"↑{pct:.0f}%" if pct > 0 else f"↓{abs(pct):.0f}%"


def generate_briefing(as_json=False):
    data = load_data()
    if not data:
        if as_json:
            print(json.dumps({"error": "No VitaVault data imported"}))
        else:
            print("No VitaVault data imported yet.")
        return

    records = data.get("records", [])
    now = datetime.now(timezone.utc)
    cutoff_24h = now - timedelta(hours=24)

    # Gather metrics
    steps = get_total_value(records, "stepCount", cutoff_24h)
    hr_avg = get_avg_value(records, "heartRate", cutoff_24h)
    hr_min = None
    hr_max = None
    hr_vals = [float(r["value"]) for r in records
               if r.get("type") == "heartRate" and r.get("value")
               and parse_date(r.get("startDate", "")) >= cutoff_24h]
    if hr_vals:
        hr_min, hr_max = min(hr_vals), max(hr_vals)

    sleep = get_sleep_hours(records, cutoff_24h)
    _, weight = get_latest_value(records, "bodyMass", now - timedelta(days=7))
    hrv = get_avg_value(records, "heartRateVariabilitySDNN", cutoff_24h)
    spo2 = get_avg_value(records, "oxygenSaturation", cutoff_24h)
    rhr = get_avg_value(records, "restingHeartRate", cutoff_24h)
    active_cal = get_total_value(records, "activeEnergyBurned", cutoff_24h)
    exercise = get_total_value(records, "appleExerciseTime", cutoff_24h)

    # Trends
    sleep_trend = week_trend(records, "sleepAnalysis")
    step_trend = week_trend(records, "stepCount")

    if as_json:
        result = {
            "period": "24h",
            "steps": int(steps) if steps else None,
            "heartRate": {"avg": round(hr_avg) if hr_avg else None,
                          "min": round(hr_min) if hr_min else None,
                          "max": round(hr_max) if hr_max else None},
            "sleep": sleep,
            "weight": round(weight, 1) if weight else None,
            "hrv": round(hrv) if hrv else None,
            "spo2": round(spo2, 1) if spo2 else None,
            "restingHR": round(rhr) if rhr else None,
            "activeCal": round(active_cal) if active_cal else None,
            "exercise": round(exercise) if exercise else None,
            "trends": {"sleep": sleep_trend, "steps": step_trend},
        }
        print(json.dumps(result, indent=2))
        return

    # Human-readable output
    lines = ["🏥 Health (last 24h)"]

    line1 = []
    if steps:
        line1.append(f"Steps: {steps:,.0f}")
    if hr_avg:
        hr_str = f"HR: {hr_avg:.0f} avg"
        if hr_min and hr_max:
            hr_str += f" ({hr_min:.0f}-{hr_max:.0f})"
        line1.append(hr_str)
    if sleep:
        line1.append(f"Sleep: {sleep}")
    if line1:
        lines.append(" | ".join(line1))

    line2 = []
    if weight:
        line2.append(f"Weight: {weight:.1f} lbs")
    if hrv:
        line2.append(f"HRV: {hrv:.0f}ms")
    if spo2:
        line2.append(f"SpO2: {spo2:.0f}%")
    if rhr:
        line2.append(f"RHR: {rhr:.0f} bpm")
    if line2:
        lines.append(" | ".join(line2))

    line3 = []
    if active_cal:
        line3.append(f"Active Cal: {active_cal:,.0f}")
    if exercise:
        line3.append(f"Exercise: {exercise:.0f} min")
    if line3:
        lines.append(" | ".join(line3))

    # Trends
    trends = []
    if sleep_trend and sleep_trend != "→":
        trends.append(f"Sleep {sleep_trend} vs last week")
    if step_trend and step_trend != "→":
        trends.append(f"Steps {step_trend} vs last week")
    if trends:
        lines.append(f"Trend: {', '.join(trends)}")

    print("\n".join(lines))


if __name__ == "__main__":
    as_json = "--json" in sys.argv
    generate_briefing(as_json=as_json)
```

### scripts/import.py

```python
#!/usr/bin/env python3
"""Import VitaVault health exports (JSON or CSV) into ~/vitavault/data/."""

import argparse
import csv
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

DATA_DIR = Path.home() / "vitavault" / "data"
LATEST_LINK = DATA_DIR / "latest.json"


def ensure_dirs():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def parse_csv(path: Path) -> list[dict]:
    """Convert CSV export to list of HealthRecord dicts."""
    records = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rec = dict(row)
            # Convert numeric fields
            if rec.get("value") and rec["value"] != "":
                try:
                    rec["value"] = float(rec["value"])
                except ValueError:
                    pass
            else:
                rec["value"] = None
            if rec.get("timezoneOffsetMinutes"):
                try:
                    rec["timezoneOffsetMinutes"] = int(rec["timezoneOffsetMinutes"])
                except ValueError:
                    rec["timezoneOffsetMinutes"] = 0
            rec["categoryValue"] = rec.get("categoryValue") or None
            rec["metadata"] = None
            records.append(rec)
    return records


def load_export(path: Path) -> dict:
    """Load a VitaVault export file (JSON or CSV) and return normalized payload."""
    suffix = path.suffix.lower()

    if suffix == ".json":
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        # Handle both wrapped (with metadata) and raw array formats
        if isinstance(data, list):
            return {
                "exportDate": datetime.now(timezone.utc).isoformat(),
                "schemaVersion": "2.0",
                "recordCount": len(data),
                "records": data,
            }
        return data

    elif suffix == ".csv":
        records = parse_csv(path)
        return {
            "exportDate": datetime.now(timezone.utc).isoformat(),
            "schemaVersion": "2.0",
            "recordCount": len(records),
            "records": records,
        }

    else:
        print(f"Error: unsupported file type '{suffix}'. Use .json or .csv", file=sys.stderr)
        sys.exit(1)


def merge_records(existing: list[dict], new: list[dict]) -> list[dict]:
    """Merge records, newer wins on ID collision."""
    by_id = {}
    for rec in existing:
        rid = rec.get("id")
        if rid:
            by_id[rid] = rec
    for rec in new:
        rid = rec.get("id")
        if rid:
            by_id[rid] = rec
        else:
            by_id[id(rec)] = rec
    merged = sorted(by_id.values(), key=lambda r: r.get("startDate", ""))
    return merged


def import_file(source: Path, tag: str | None = None):
    """Import a VitaVault export into ~/vitavault/data/."""
    ensure_dirs()
    data = load_export(source)
    records = data.get("records", [])

    if not records:
        print("Warning: no records found in export file.", file=sys.stderr)

    # Merge with existing latest if present
    if LATEST_LINK.exists():
        with open(LATEST_LINK, encoding="utf-8") as f:
            existing = json.load(f)
        existing_records = existing.get("records", [])
        merged = merge_records(existing_records, records)
        data["records"] = merged
        data["recordCount"] = len(merged)
        print(f"Merged: {len(existing_records)} existing + {len(records)} new = {len(merged)} total")
    else:
        print(f"First import: {len(records)} records")

    # Save timestamped file
    ts = datetime.now().strftime("%Y-%m-%dT%H-%M")
    if tag:
        ts = f"{ts}-{tag}"
    dest = DATA_DIR / f"{ts}.json"
    with open(dest, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    # Update latest symlink
    if LATEST_LINK.is_symlink() or LATEST_LINK.exists():
        LATEST_LINK.unlink()
    LATEST_LINK.symlink_to(dest.name)

    print(f"Imported {data['recordCount']} records to {dest}")
    print(f"Latest: {LATEST_LINK} -> {dest.name}")

    # Print type summary
    type_counts: dict[str, int] = {}
    for rec in data["records"]:
        t = rec.get("type", "unknown")
        type_counts[t] = type_counts.get(t, 0) + 1
    print(f"\nData types ({len(type_counts)}):")
    for t, count in sorted(type_counts.items(), key=lambda x: -x[1])[:15]:
        print(f"  {t}: {count:,}")
    if len(type_counts) > 15:
        print(f"  ... and {len(type_counts) - 15} more types")


def main():
    parser = argparse.ArgumentParser(description="Import VitaVault health export")
    parser.add_argument("file", help="Path to VitaVault export (.json or .csv)")
    parser.add_argument("--tag", help="Optional tag for this import (e.g. 'feb-2026')")
    args = parser.parse_args()

    source = Path(args.file).expanduser().resolve()
    if not source.exists():
        print(f"Error: file not found: {source}", file=sys.stderr)
        sys.exit(1)

    import_file(source, args.tag)


if __name__ == "__main__":
    main()
```

### scripts/query.py

```python
#!/usr/bin/env python3
"""Query VitaVault health data by type, date range, and output format."""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path.home() / "vitavault" / "data"
LATEST = DATA_DIR / "latest.json"

# All 48 VitaVault data types
ALL_TYPES = [
    "stepCount", "distanceWalkingRunning", "distanceCycling", "distanceSwimming",
    "activeEnergyBurned", "basalEnergyBurned", "appleExerciseTime", "appleStandTime",
    "flightsClimbed", "vo2Max", "bodyMass", "bodyMassIndex", "height",
    "bodyFatPercentage", "leanBodyMass", "waistCircumference", "heartRate",
    "restingHeartRate", "walkingHeartRateAverage", "heartRateVariabilitySDNN",
    "oxygenSaturation", "bloodPressureSystolic", "bloodPressureDiastolic",
    "respiratoryRate", "bodyTemperature", "bloodGlucose", "electrodermalActivity",
    "sleepAnalysis", "dietaryEnergyConsumed", "dietaryProtein", "dietaryCarbohydrates",
    "dietaryFatTotal", "dietaryFatSaturated", "dietaryFiber", "dietarySugar",
    "dietarySodium", "dietaryCholesterol", "dietaryCaffeine", "dietaryWater",
    "dietaryPotassium", "dietaryCalcium", "dietaryIron", "dietaryVitaminC",
    "dietaryVitaminD", "mindfulSession",
]


def load_data() -> list[dict]:
    if not LATEST.exists():
        print("No data imported yet. Run: python3 scripts/import.py <export-file>", file=sys.stderr)
        sys.exit(1)
    with open(LATEST, encoding="utf-8") as f:
        data = json.load(f)
    return data.get("records", [])


def parse_date(s: str) -> datetime:
    """Parse ISO 8601 date string."""
    s = s.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


def filter_records(records, types=None, days=None, start=None, end=None):
    """Filter records by type and date range."""
    now = datetime.now(timezone.utc)
    filtered = []

    for rec in records:
        if types and rec.get("type") not in types:
            continue
        try:
            rec_date = parse_date(rec.get("startDate", ""))
        except Exception:
            continue

        if days and rec_date < now - timedelta(days=days):
            continue
        if start and rec_date < start:
            continue
        if end and rec_date > end:
            continue

        filtered.append(rec)

    return filtered


def compute_stats(records: list[dict]) -> dict:
    """Compute stats for numeric records."""
    values = [r["value"] for r in records if r.get("value") is not None]
    if not values:
        return {"count": len(records), "numeric": False}

    sorted_vals = sorted(values)
    n = len(sorted_vals)

    # Trend: compare first half avg vs second half avg
    mid = n // 2
    if mid > 0:
        first_avg = sum(sorted_vals[:mid]) / mid
        second_avg = sum(sorted_vals[mid:]) / (n - mid)
        if second_avg > first_avg * 1.02:
            trend = "up"
        elif second_avg < first_avg * 0.98:
            trend = "down"
        else:
            trend = "stable"
    else:
        trend = "insufficient"

    return {
        "count": n,
        "numeric": True,
        "avg": round(sum(values) / n, 1),
        "min": round(min(values), 1),
        "max": round(max(values), 1),
        "latest": round(values[-1], 1) if values else None,
        "trend": trend,
    }


def format_human(records: list[dict], stats_only=False):
    """Format records for human reading."""
    if not records:
        print("No records found for this query.")
        return

    # Group by type
    by_type: dict[str, list[dict]] = {}
    for rec in records:
        t = rec.get("type", "unknown")
        by_type.setdefault(t, []).append(rec)

    for type_name, recs in sorted(by_type.items()):
        stats = compute_stats(recs)
        trend_arrow = {"up": "↑", "down": "↓", "stable": "→"}.get(stats.get("trend", ""), "")

        if stats.get("numeric"):
            unit = recs[0].get("unit", "")
            print(f"\n{type_name} ({stats['count']} records)")
            print(f"  Avg: {stats['avg']} {unit}  |  Min: {stats['min']}  |  Max: {stats['max']}  |  Trend: {trend_arrow}")
            if not stats_only:
                # Show last 5
                for rec in recs[-5:]:
                    dt = rec.get("startDate", "")[:16].replace("T", " ")
                    print(f"  {dt}  {rec.get('value', 'N/A')} {unit}")
        else:
            print(f"\n{type_name} ({stats['count']} records)")
            if not stats_only:
                for rec in recs[-5:]:
                    dt = rec.get("startDate", "")[:16].replace("T", " ")
                    cat = rec.get("categoryValue", "")
                    print(f"  {dt}  {cat}")


def main():
    parser = argparse.ArgumentParser(description="Query VitaVault health data")
    parser.add_argument("--type", "-t", help="Comma-separated data types (e.g. heartRate,stepCount)")
    parser.add_argument("--days", "-d", type=int, help="Look back N days")
    parser.add_argument("--start", help="Start date (ISO 8601)")
    parser.add_argument("--end", help="End date (ISO 8601)")
    parser.add_argument("--stats", action="store_true", help="Show stats only (no individual records)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--list-types", action="store_true", help="List all supported data types")
    args = parser.parse_args()

    if args.list_types:
        for t in ALL_TYPES:
            print(t)
        return

    records = load_data()

    types = args.type.split(",") if args.type else None
    start = parse_date(args.start) if args.start else None
    end = parse_date(args.end) if args.end else None

    filtered = filter_records(records, types=types, days=args.days, start=start, end=end)

    if args.json:
        if args.stats:
            by_type: dict[str, list[dict]] = {}
            for rec in filtered:
                by_type.setdefault(rec.get("type", "unknown"), []).append(rec)
            output = {t: compute_stats(recs) for t, recs in by_type.items()}
        else:
            output = filtered
        print(json.dumps(output, indent=2))
    else:
        format_human(filtered, stats_only=args.stats)


if __name__ == "__main__":
    main()
```

### scripts/summary.py

```python
#!/usr/bin/env python3
"""Generate a health summary from VitaVault data."""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA_DIR = Path.home() / "vitavault" / "data"
LATEST = DATA_DIR / "latest.json"

# Priority metrics for summary (order matters)
SUMMARY_METRICS = [
    ("stepCount", "Steps", "count", "{:,.0f}"),
    ("heartRate", "Heart Rate", "bpm", "{:.0f}"),
    ("restingHeartRate", "Resting HR", "bpm", "{:.0f}"),
    ("heartRateVariabilitySDNN", "HRV", "ms", "{:.0f}"),
    ("oxygenSaturation", "SpO2", "%", "{:.1f}"),
    ("bodyMass", "Weight", "lbs", "{:.1f}"),
    ("activeEnergyBurned", "Active Cal", "kcal", "{:,.0f}"),
    ("appleExerciseTime", "Exercise", "min", "{:.0f}"),
    ("flightsClimbed", "Flights", "", "{:.0f}"),
    ("distanceWalkingRunning", "Distance", "mi", "{:.1f}"),
    ("vo2Max", "VO2 Max", "mL/kg/min", "{:.1f}"),
    ("bloodGlucose", "Glucose", "mg/dL", "{:.0f}"),
    ("bloodPressureSystolic", "BP Systolic", "mmHg", "{:.0f}"),
    ("bloodPressureDiastolic", "BP Diastolic", "mmHg", "{:.0f}"),
    ("respiratoryRate", "Resp Rate", "br/min", "{:.1f}"),
    ("bodyTemperature", "Temp", "F", "{:.1f}"),
]


def load_data():
    if not LATEST.exists():
        print("No data imported yet. Run: python3 scripts/import.py <export-file>", file=sys.stderr)
        sys.exit(1)
    with open(LATEST, encoding="utf-8") as f:
        return json.load(f)


def parse_date(s):
    s = s.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


def summarize_sleep(records, cutoff):
    """Compute sleep duration from sleep analysis records."""
    sleep_records = [
        r for r in records
        if r.get("type") == "sleepAnalysis"
        and r.get("categoryValue") in ("Asleep", "AsleepCore", "AsleepDeep", "AsleepREM")
    ]
    # Filter by date
    sleep_records = [
        r for r in sleep_records
        if parse_date(r.get("startDate", "")) >= cutoff
    ]
    if not sleep_records:
        return None

    total_ms = 0
    for r in sleep_records:
        try:
            start = parse_date(r["startDate"])
            end = parse_date(r["endDate"])
            total_ms += (end - start).total_seconds()
        except Exception:
            pass

    if total_ms <= 0:
        return None

    hours = total_ms / 3600
    h = int(hours)
    m = int((hours - h) * 60)
    return {"hours": round(hours, 1), "display": f"{h}h {m:02d}m"}


def generate_summary(records, days=1):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=days)

    result = {"period": f"last {days} day(s)", "metrics": {}, "sleep": None}

    # Numeric metrics
    for type_key, label, unit, fmt in SUMMARY_METRICS:
        values = []
        for rec in records:
            if rec.get("type") != type_key:
                continue
            try:
                rec_date = parse_date(rec.get("startDate", ""))
            except Exception:
                continue
            if rec_date < cutoff:
                continue
            v = rec.get("value")
            if v is not None:
                values.append(float(v))

        if not values:
            continue

        avg = sum(values) / len(values)
        result["metrics"][type_key] = {
            "label": label,
            "avg": round(avg, 2),
            "min": round(min(values), 2),
            "max": round(max(values), 2),
            "count": len(values),
            "unit": unit,
            "display": f"{fmt.format(avg)} {unit}".strip(),
        }

    # Sleep
    sleep = summarize_sleep(records, cutoff)
    if sleep:
        result["sleep"] = sleep

    return result


def format_human(summary):
    print(f"\n🏥 Health Summary ({summary['period']})")
    print("-" * 40)

    metrics = summary["metrics"]

    # Top line: key vitals
    parts = []
    for key in ["stepCount", "heartRate", "restingHeartRate"]:
        if key in metrics:
            m = metrics[key]
            parts.append(f"{m['label']}: {m['display']}")
    if summary.get("sleep"):
        parts.append(f"Sleep: {summary['sleep']['display']}")
    if parts:
        print(" | ".join(parts))

    # Second line: body + HRV + SpO2
    parts = []
    for key in ["bodyMass", "heartRateVariabilitySDNN", "oxygenSaturation"]:
        if key in metrics:
            m = metrics[key]
            parts.append(f"{m['label']}: {m['display']}")
    if parts:
        print(" | ".join(parts))

    # Additional metrics
    shown = {"stepCount", "heartRate", "restingHeartRate", "bodyMass",
             "heartRateVariabilitySDNN", "oxygenSaturation"}
    extras = [(k, v) for k, v in metrics.items() if k not in shown]
    if extras:
        print()
        for key, m in extras:
            range_str = f"({m['min']}-{m['max']})" if m["count"] > 1 else ""
            print(f"  {m['label']}: {m['display']} {range_str}  [{m['count']} samples]")

    if not metrics and not summary.get("sleep"):
        print("  No data available for this period.")

    print()


def main():
    parser = argparse.ArgumentParser(description="VitaVault health summary")
    parser.add_argument("--days", "-d", type=int, default=1, help="Number of days (default: 1)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    data = load_data()
    records = data.get("records", [])
    summary = generate_summary(records, days=args.days)

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        format_human(summary)


if __name__ == "__main__":
    main()
```

