---
name: dexcom
description: Monitor blood glucose via Dexcom G7/G6 CGM
homepage: https://www.dexcom.com
metadata: {"clawdbot":{"emoji":"🩸","requires":{"bins":["uv"],"env":["DEXCOM_USER","DEXCOM_PASSWORD"]},"primaryEnv":"DEXCOM_USER","install":[{"id":"uv-brew","kind":"brew","formula":"uv","bins":["uv"],"label":"Install uv (brew)"}]}}
---

# Dexcom CGM

Real-time blood glucose monitoring via Dexcom G6/G7 continuous glucose monitor.

## Setup

Set environment variables:
```bash
export DEXCOM_USER="your@email.com"
export DEXCOM_PASSWORD="your-password"
export DEXCOM_REGION="ous"  # or "us" (optional, defaults to "ous")
```

Or configure in `~/.clawdbot/clawdbot.json`:
```json5
{
  skills: {
    "dexcom": {
      env: {
        DEXCOM_USER: "your@email.com",
        DEXCOM_PASSWORD: "your-password",
        DEXCOM_REGION: "ous"
      }
    }
  }
}
```

## Usage

**Formatted report:**
```bash
uv run {baseDir}/scripts/glucose.py now
```

**Raw JSON:**
```bash
uv run {baseDir}/scripts/glucose.py json
```

## Example Output

```
🩸 Glucose: 100 mg/dL (5.6 mmol/L)
📈 Trend: steady ➡️
🎯 Status: 🟢 In range
⏰ 2026-01-18 09:30:00
```

## Requirements

- Dexcom G6 or G7 with Share enabled
- uv (Python package manager)
- Valid Dexcom Share credentials

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chris-clem",
  "slug": "dexcom",
  "displayName": "Dexcom CGM",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1768731960533,
    "commit": "https://github.com/clawdbot/skills/commit/8fa2c9178abc0df429c69ba4f853588ce7e7f795"
  },
  "history": []
}
```

### scripts/glucose.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pydexcom", "fire"]
# ///

import json
import os

from pydexcom import Dexcom
import fire


def get_reading():
    """Get current glucose reading."""
    username = os.getenv("DEXCOM_USER")
    password = os.getenv("DEXCOM_PASSWORD")
    region = os.getenv("DEXCOM_REGION", "ous")

    if not username or not password:
        raise SystemExit("Missing DEXCOM_USER or DEXCOM_PASSWORD")

    dexcom = Dexcom(username=username, password=password, region=region)
    reading = dexcom.get_current_glucose_reading()
    return {
        "mg_dl": reading.mg_dl,
        "mmol_l": reading.mmol_l,
        "trend": reading.trend_description,
        "time": str(reading.datetime),
    }


def report():
    """Print formatted glucose report."""
    r = get_reading()
    trend_emoji = {
        "rising quickly": "⬆️⬆️",
        "rising": "⬆️",
        "rising slightly": "↗️",
        "steady": "➡️",
        "falling slightly": "↘️",
        "falling": "⬇️",
        "falling quickly": "⬇️⬇️",
    }.get(r["trend"].lower(), "❓")

    mg = r["mg_dl"]
    if mg < 70:
        status = "🔴 LOW"
    elif mg < 80:
        status = "🟡 Low"
    elif mg <= 140:
        status = "🟢 In range"
    elif mg <= 180:
        status = "🟡 High"
    else:
        status = "🔴 HIGH"

    print(f"🩸 Glucose: {mg} mg/dL ({r['mmol_l']:.1f} mmol/L)")
    print(f"📈 Trend: {r['trend']} {trend_emoji}")
    print(f"🎯 Status: {status}")
    print(f"⏰ {r['time']}")


def json_output():
    """Print raw reading as JSON."""
    print(json.dumps(get_reading(), indent=2, sort_keys=True))


if __name__ == "__main__":
    fire.Fire(
        {
            "now": report,
            "json": json_output,
        }
    )
```

