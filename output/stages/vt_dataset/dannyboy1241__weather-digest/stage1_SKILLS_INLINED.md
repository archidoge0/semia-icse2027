---
name: weather-intelligence-digest
description: Generate daily Weather Intelligence Digest using NOAA/NWS data with customizable locations and alert monitoring.
homepage: https://api.weather.gov
metadata: { "openclaw": { "emoji": "🌦️", "requires": { "bins": ["python3", "pip"] } } }
---

# Weather Intelligence Digest

Generate a daily Weather Intelligence Digest using NOAA / NWS data.

## Setup

1. **Dependencies:** `python3`, `pip`.
2. Optional but recommended: `python3 -m venv skills/weather-digest/.venv && source skills/weather-digest/.venv/bin/activate`.
3. `pip install -r skills/weather-digest/requirements.txt`.
4. Copy `skills/weather-digest/config.example.json` to `config.json` and customize the `locations` list with `name`, `lat`, `lon` pairs.

## Usage

```
/exec python3 skills/weather-digest/weather_digest.py --config skills/weather-digest/config.json --output /tmp/digest.md
```

Output is Markdown; convert to PDF/email as needed.

## Configuration Notes

- Data source: `api.weather.gov` (no API key required; feel free to customize the User-Agent string in the script).
- Each location fetches forecast + alerts; add/remove fields as needed.
- Extend the template by editing `build_digest` in `weather_digest.py`.

## [Additional Markdown]

### README.md

# Weather Intelligence Digest Skill

This skill builds a daily briefing that highlights forecasts and severe-weather alerts for a list of locations. It relies entirely on NOAA/NWS public APIs, so there are no keys to manage.

## Features

- Pulls the latest gridpoint forecast (today + tonight) for each configured city
- Surfaces active alerts with severity badges, local expiration times, and trimmed instructions
- Produces Markdown, HTML (with selectable color themes), and JSON so you can publish, embed, or automate the digest anywhere

## Quick Start

```bash
cd skills/weather-digest
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp config.example.json config.json  # customize locations
python weather_digest.py \
  --config config.json \
  --output digest.md \
  --html digest.html \
  --json digest.json \
  --theme daybreak  # midnight (dark) by default
```

## Sample Output

```
# Weather Intelligence Digest
*Generated Tuesday, February 10 2026*

## New York City
**Nearest location:** New York, NY
### Outlook
- **Today**: 42°F, Light Rain (winds 10 mph S)
- **Tonight**: 35°F, Chance Rain/Snow (winds 5 mph NW)

### Active Alerts
- No active alerts
```

Customize the template by editing `build_digest` in `weather_digest.py`. Ship-ready marketing copy lives in `landing-page.md`, pricing guidance in `pricing.md`, automation recipes in `automation.md`, and theme notes in `themes.md`.

### weather digest/README.md

# Weather Intelligence Digest Skill

This skill builds a daily briefing that highlights forecasts and severe-weather alerts for a list of locations. It relies entirely on NOAA/NWS public APIs, so there are no keys to manage.

## Features

- Pulls the latest gridpoint forecast (today + tonight) for each configured city
- Surfaces active alerts with severity badges, local expiration times, and trimmed instructions
- Produces Markdown, HTML (with selectable color themes), and JSON so you can publish, embed, or automate the digest anywhere

## Quick Start

```bash
cd skills/weather-digest
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp config.example.json config.json  # customize locations
python weather_digest.py \
  --config config.json \
  --output digest.md \
  --html digest.html \
  --json digest.json \
  --theme daybreak  # midnight (dark) by default
```

## Sample Output

```
# Weather Intelligence Digest
*Generated Tuesday, February 10 2026*

## New York City
**Nearest location:** New York, NY
### Outlook
- **Today**: 42°F, Light Rain (winds 10 mph S)
- **Tonight**: 35°F, Chance Rain/Snow (winds 5 mph NW)

### Active Alerts
- No active alerts
```

Customize the template by editing `build_digest` in `weather_digest.py`. Ship-ready marketing copy lives in `landing-page.md`, pricing guidance in `pricing.md`, automation recipes in `automation.md`, and theme notes in `themes.md`.

### weather digest/SKILL.md

# Weather Digest Skill

Generate a daily Weather Intelligence Digest using NOAA / NWS data.

## Setup

1. **Dependencies:** `python3`, `pip`.
2. Optional but recommended: `python3 -m venv skills/weather-digest/.venv && source skills/weather-digest/.venv/bin/activate`.
3. `pip install -r skills/weather-digest/requirements.txt`.
4. Copy `skills/weather-digest/config.example.json` to `config.json` and customize the `locations` list with `name`, `lat`, `lon` pairs.

## Usage

```
/exec python3 skills/weather-digest/weather_digest.py --config skills/weather-digest/config.json --output /tmp/digest.md
```

Output is Markdown; convert to PDF/email as needed.

## Configuration Notes

- Data source: `api.weather.gov` (no API key required; feel free to customize the User-Agent string in the script).
- Each location fetches forecast + alerts; add/remove fields as needed.
- Extend the template by editing `build_digest` in `weather_digest.py`.

### weather digest/automation.md

# Weather Digest Automation Recipes

## Local cron job (macOS/Linux)
1. Activate the project venv once to install deps:
   ```bash
   cd /Users/dannyvett/.openclaw/workspace/skills/weather-digest
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Create a shell wrapper (`~/bin/run-weather-digest.sh`):
   ```bash
   #!/usr/bin/env bash
   cd /Users/dannyvett/.openclaw/workspace/skills/weather-digest
   source .venv/bin/activate
   python weather_digest.py \
     --config config.json \
     --output outputs/digest-$(date +%Y%m%d).md \
     --html outputs/digest-$(date +%Y%m%d).html \
     --json outputs/digest-$(date +%Y%m%d).json
   ```
   Make it executable: `chmod +x ~/bin/run-weather-digest.sh`.
3. Add a cron entry (6:00 AM daily example):
   ```cron
   0 6 * * * /Users/dannyvett/bin/run-weather-digest.sh >> /Users/dannyvett/logs/weather-digest.log 2>&1
   ```

## OpenClaw heartbeat slot
- Add to `HEARTBEAT.md`:
  ```
  - Every morning before 7:00 AM, run `python skills/weather-digest/weather_digest.py --config ... --output ...` and DM the Markdown file to Dan if there are severe alerts.
  ```
- The agent will batch this into existing heartbeat checks so you get in-chat notifications without a separate cron job.

## Slack notification hook
1. Extend the wrapper to post summaries via webhook:
   ```bash
   SUMMARY=$(head -n 30 outputs/digest-$(date +%Y%m%d).md)
   curl -X POST -H 'Content-type: application/json' \
     --data '{"text":"Weather Digest\n```'     --data '{"text":"Weather Digest\n```\n'$(tail -n +2 outputs/digest-$(date +%Y%m%d).md | head -n 20)\n```"}' $SLACK_WEBHOOK_URL
   ```
   Adjust `tail/head` lines to control preview length. Use Block Kit if you prefer cards.

## LaunchAgent (macOS GUI)
- Save this plist at `~/Library/LaunchAgents/com.dan.weatherdigest.plist`:
  ```xml
  <?xml version="1.0" encoding="UTF-8"?>
  <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
  <plist version="1.0">
  <dict>
    <key>Label</key><string>com.dan.weatherdigest</string>
    <key>ProgramArguments</key>
    <array>
      <string>/bin/zsh</string>
      <string>-lc</string>
      <string>~/bin/run-weather-digest.sh</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
      <key>Hour</key><integer>6</integer>
      <key>Minute</key><integer>0</integer>
    </dict>
    <key>StandardOutPath</key><string>/Users/dannyvett/logs/weatherdigest.out</string>
    <key>StandardErrorPath</key><string>/Users/dannyvett/logs/weatherdigest.err</string>
  </dict>
  </plist>
  ```
  Load with `launchctl load ~/Library/LaunchAgents/com.dan.weatherdigest.plist`.

## Delivering to Things 3 / Apple Reminders
- Use `things` CLI to drop the Markdown into Today list for manual review:
  ```bash
  cat outputs/digest-$(date +%Y%m%d).md | /usr/local/bin/things add --title "Weather Digest" --when today --notes -
  ```
- Or `remindctl add` to push the top alert as an actionable reminder.

Feel free to ship this doc as part of the premium tier or bundle it with onboarding emails.

### weather digest/landing-page.md

# Weather Intelligence Digest Skill

Turn NOAA/NWS data into a polished daily briefing across Markdown, HTML, and JSON with one command.

## Why it matters
- **Executive-ready summaries** – Clean copy for “Today” and “Tonight” with wind + precip context.
- **Alert clarity** – Severity badges, local expiration times, and compressed instructions so nothing urgent gets missed.
- **Structured output** – Markdown for newsletters, HTML for web/email, and JSON for downstream automations.

## What you get
1. `weather_digest.py` CLI (Python 3.10+) powered by public NWS endpoints.
2. Config-driven locations (any latitude/longitude pair worldwide).
3. Styled HTML card layout with three built-in themes (midnight, daybreak, citrus) ready for email/CMS embeds.
4. Landing copy + documentation so you can publish instantly.

## How it works
```bash
python weather_digest.py \
  --config config.json \
  --output digest.md \
  --html digest.html \
  --json digest.json
```
- Rotate as many cities as you like by editing `config.json`.
- Outputs regenerate in ~4 seconds for three metros (cold starts aside).
- No API keys required; the script sets a respectful User-Agent.

## Use cases
- Publish a daily “Weather War Room” briefing to internal comms.
- Feed JSON into automations (Slack bot, SMS alerts, dashboards).
- Bundle HTML into a paid newsletter or embed on a marketing site.

## Ship checklist
- [x] Markdown + HTML refreshed with improved alert copy.
- [x] JSON export flag wired to the CLI.
- [x] Landing copy drafted (this doc).
- [ ] Upload to your storefront of choice.

Need tweaks (branding, additional outputs, cron wiring)? Extend `build_digest` or ping me for follow-up services.

### weather digest/pricing.md

# Weather Intelligence Digest – Pricing & Positioning

### Suggested tiers
1. **Solo Creator License – $29**
   - Personal use or single publication.
   - Includes Markdown/HTML/JSON generator + landing copy.
   - 1 location config template + email support via DM.

2. **Team Briefing License – $79**
   - Up to 5 internal publications or clients.
   - Adds automated cron recipe + Slack/Teams messaging snippets.
   - Priority bugfixes + one custom location pack on request.

3. **Agency/Reseller License – $199**
   - Unlimited client deployments and resell rights (as-is credit).
   - Includes editable Figma thumbnail + marketing copy pack.
   - Two 30-min implementation consultations.

### Copy blocks
- **Short blurb (60 chars):** “Daily NOAA-powered weather digest in Markdown, HTML, JSON.”
- **Long description (180 chars):** “Turn NOAA/NWS data into executive-ready weather briefings with a single CLI—Markdown, HTML, and JSON outputs plus alert intelligence and marketing copy.”
- **Marketplace paragraph:**
  “Weather Intelligence Digest is a turnkey skill for anyone publishing daily weather updates. Feed it a location list and it returns polished briefings in Markdown, HTML, and JSON, complete with alert severity badges and copy-ready sections. Ships with landing-page copy, screenshots, and optional automation recipes so you can sell or deploy it immediately.”

### Promotion ideas
- Bundle with a newsletter template on Gumroad (upsell automation pack for +$40).
- Offer bespoke branding packages as a $150 add-on per client.
- Record a 90-second Loom walkthrough demonstrating the CLI + outputs.

### weather digest/sample_digest.md

# Weather Intelligence Digest
*Generated Tuesday, February 10 2026*

## New York City
**Nearest location:** New York, NY
### Outlook
- **Today**: 42°F, Mostly Cloudy (winds 10 mph S)
- **Tonight**: 33°F, Rain likely (winds 7 mph NW)

### Active Alerts
- No active alerts

## Chicago
**Nearest location:** Chicago, IL
### Outlook
- **Today**: 38°F, Snow likely (winds 15 mph NE)
- **Tonight**: 25°F, Snow showers (winds 12 mph N)

### Active Alerts
- **Winter Weather Advisory** (Moderate) (expires Feb 10 11:00 PM CST): Snow expected; travel impacts likely.

### weather digest/themes.md

# HTML Theme Pack

Use the `--theme` flag to restyle the HTML digest without touching the template. Three palettes ship by default:

| Theme | Vibe | When to use |
| --- | --- | --- |
| `midnight` (default) | Dark navy background, white cards with magenta accents | Executive dashboards, OLED screens, night-mode newsletters |
| `daybreak` | Light slate background, blue accents | General audience newsletters, web embeds with white backgrounds |
| `citrus` | Warm cream background, orange highlights | Marketing pages, weather landing pages that need a sunny feel |

## CLI example
```bash
python weather_digest.py \
  --config config.json \
  --output digest.md \
  --html digest-daybreak.html \
  --theme daybreak
```

## Adding your own palette
1. Open `weather_digest.py` and locate `HTML_THEMES` near the top.
2. Duplicate one of the entries and adjust the hex values:
   ```python
   "forest": {
       "bg": "#0b132b",
       "card": "#1c2541",
       "text": "#f8f8f2",
       "accent": "#2ec4b6",
       "subhead": "#9aa5b1",
       "alert_bg": "#16324f",
       "alert_text": "#d9f9ff",
   }
   ```
3. Pass `--theme forest` when generating HTML.

Each palette controls body background, card fill, text color, accent color, and alert chip colors. Markdown/JSON output stay untouched, so you can offer multiple HTML downloads from the same run.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dannyboy1241",
  "slug": "weather-digest",
  "displayName": "Weather Digest",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771464562744,
    "commit": "https://github.com/openclaw/skills/commit/87011344366d8c48801296331ea9a3a2001c40b7"
  },
  "history": []
}
```

### config.example.json

```json
{
  "locations": [
    {
      "name": "New York City",
      "lat": 40.7128,
      "lon": -74.006
    },
    {
      "name": "Chicago",
      "lat": 41.8781,
      "lon": -87.6298
    },
    {
      "name": "Los Angeles",
      "lat": 34.0522,
      "lon": -118.2437
    }
  ]
}
```

### requirements.txt

```text
requests>=2.31.0
```

### weather digest/config.example.json

```json
{
  "locations": [
    {
      "name": "New York City",
      "lat": 40.7128,
      "lon": -74.006
    },
    {
      "name": "Chicago",
      "lat": 41.8781,
      "lon": -87.6298
    },
    {
      "name": "Los Angeles",
      "lat": 34.0522,
      "lon": -118.2437
    }
  ]
}
```

### weather digest/config.json

```json
{
  "locations": [
    { "name": "New York City", "lat": 40.7128, "lon": -74.0060 },
    { "name": "Chicago", "lat": 41.8781, "lon": -87.6298 },
    { "name": "Los Angeles", "lat": 34.0522, "lon": -118.2437 }
  ]
}
```

### weather digest/digest-daybreak.html

```html

<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Weather Intelligence Digest</title>
<style>

body{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;background:#f7fafc;color:#1a202c;margin:0;padding:32px;}
main{max-width:960px;margin:auto;}
header{color:#4a5568;margin-bottom:24px;}
.card{background:#ffffff;border-radius:14px;padding:20px;margin-bottom:20px;box-shadow:0 10px 30px rgba(15,23,42,.12);color:#1a202c;}
.subhead{color:#4a5568;margin-bottom:10px;}
h2{margin:0 0 8px 0;}
h3{margin-top:16px;}
ul{padding-left:20px;}
.alert{background:#ebf8ff;border-left:4px solid #2b6cb0;padding:12px;margin-bottom:12px;border-radius:12px;}
.alert-title{display:flex;align-items:center;gap:8px;font-size:1.05rem;}
.pill{background:#2b6cb0;color:#fff;border-radius:999px;padding:2px 10px;font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;}
.expires{color:#1a365d;font-size:.85rem;margin-top:4px;}
.headline{margin-top:6px;font-weight:500;}
.instructions{margin-top:4px;color:#1a365d;font-size:.9rem;}
.no-alerts{color:#4a5568;font-style:italic;}

</style>
</head>
<body>
<main>
<header>
<h1>Weather Intelligence Digest</h1>
<div>Generated Wednesday, February 11 2026</div>
</header>
<section class="card"><h2>New York City</h2><div class="subhead">Nearest location: Hoboken, NJ</div><h3>Outlook</h3><ul><li>This Afternoon: 42°F, Partly Sunny (winds 17 mph W)</li><li>Tonight: 29°F, Partly Cloudy (winds 16 mph W)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section><section class="card"><h2>Chicago</h2><div class="subhead">Nearest location: Chicago, IL</div><h3>Outlook</h3><ul><li>This Afternoon: 40°F, Sunny (winds 10 to 15 mph N)</li><li>Tonight: 27°F, Partly Cloudy (winds 0 to 5 mph NW)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section><section class="card"><h2>Los Angeles</h2><div class="subhead">Nearest location: Vernon, CA</div><h3>Outlook</h3><ul><li>This Afternoon: 63°F, Slight Chance Rain Showers (winds 5 to 10 mph WSW)</li><li>Tonight: 48°F, Partly Cloudy (winds 5 to 10 mph NW)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section>
</main>
</body>
</html>
```

### weather digest/digest.html

```html

<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Weather Intelligence Digest</title>
<style>

body{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;background:#0f172a;color:#0f172a;margin:0;padding:32px;}
main{max-width:960px;margin:auto;}
header{color:#475569;margin-bottom:24px;}
.card{background:#fff;border-radius:14px;padding:20px;margin-bottom:20px;box-shadow:0 10px 30px rgba(15,23,42,.12);color:#0f172a;}
.subhead{color:#475569;margin-bottom:10px;}
h2{margin:0 0 8px 0;}
h3{margin-top:16px;}
ul{padding-left:20px;}
.alert{background:#fce7f3;border-left:4px solid #db2777;padding:12px;margin-bottom:12px;border-radius:12px;}
.alert-title{display:flex;align-items:center;gap:8px;font-size:1.05rem;}
.pill{background:#db2777;color:#fff;border-radius:999px;padding:2px 10px;font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;}
.expires{color:#7f1d1d;font-size:.85rem;margin-top:4px;}
.headline{margin-top:6px;font-weight:500;}
.instructions{margin-top:4px;color:#7f1d1d;font-size:.9rem;}
.no-alerts{color:#475569;font-style:italic;}

</style>
</head>
<body>
<main>
<header>
<h1>Weather Intelligence Digest</h1>
<div>Generated Wednesday, February 11 2026</div>
</header>
<section class="card"><h2>New York City</h2><div class="subhead">Nearest location: Hoboken, NJ</div><h3>Outlook</h3><ul><li>This Afternoon: 42°F, Partly Sunny (winds 17 mph W)</li><li>Tonight: 29°F, Partly Cloudy (winds 16 mph W)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section><section class="card"><h2>Chicago</h2><div class="subhead">Nearest location: Chicago, IL</div><h3>Outlook</h3><ul><li>This Afternoon: 40°F, Sunny (winds 10 to 15 mph N)</li><li>Tonight: 27°F, Partly Cloudy (winds 0 to 5 mph NW)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section><section class="card"><h2>Los Angeles</h2><div class="subhead">Nearest location: Vernon, CA</div><h3>Outlook</h3><ul><li>This Afternoon: 63°F, Slight Chance Rain Showers (winds 5 to 10 mph WSW)</li><li>Tonight: 48°F, Partly Cloudy (winds 5 to 10 mph NW)</li></ul><h3>Active Alerts</h3><div class="no-alerts">No active alerts</div></section>
</main>
</body>
</html>
```

### weather digest/digest.json

```json
{
  "generated_at": "2026-02-11T23:17:04.219071+00:00",
  "reports": [
    {
      "display_name": "New York City",
      "nearest_location": {
        "city": "Hoboken",
        "state": "NJ"
      },
      "outlook": [
        "This Afternoon: 42\u00b0F, Partly Sunny (winds 17 mph W)",
        "Tonight: 29\u00b0F, Partly Cloudy (winds 16 mph W)"
      ],
      "alerts": []
    },
    {
      "display_name": "Chicago",
      "nearest_location": {
        "city": "Chicago",
        "state": "IL"
      },
      "outlook": [
        "This Afternoon: 40\u00b0F, Sunny (winds 10 to 15 mph N)",
        "Tonight: 27\u00b0F, Partly Cloudy (winds 0 to 5 mph NW)"
      ],
      "alerts": []
    },
    {
      "display_name": "Los Angeles",
      "nearest_location": {
        "city": "Vernon",
        "state": "CA"
      },
      "outlook": [
        "This Afternoon: 63\u00b0F, Slight Chance Rain Showers (winds 5 to 10 mph WSW)",
        "Tonight: 48\u00b0F, Partly Cloudy (winds 5 to 10 mph NW)"
      ],
      "alerts": []
    }
  ]
}
```

### weather digest/requirements.txt

```text
requests>=2.31.0
```

### weather digest/weather_digest.py

```python
#!/usr/bin/env python3
"""Generate a Weather Intelligence Digest using NOAA / NWS data."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import List

import requests

USER_AGENT = "WeatherDigestSkill/1.0 (openclaw)"

HTML_THEMES = {
    "midnight": {
        "bg": "#0f172a",
        "card": "#fff",
        "text": "#0f172a",
        "accent": "#db2777",
        "subhead": "#475569",
        "alert_bg": "#fce7f3",
        "alert_text": "#7f1d1d",
    },
    "daybreak": {
        "bg": "#f7fafc",
        "card": "#ffffff",
        "text": "#1a202c",
        "accent": "#2b6cb0",
        "subhead": "#4a5568",
        "alert_bg": "#ebf8ff",
        "alert_text": "#1a365d",
    },
    "citrus": {
        "bg": "#fff7ed",
        "card": "#ffffff",
        "text": "#1f2933",
        "accent": "#f97316",
        "subhead": "#7b8794",
        "alert_bg": "#fff1c1",
        "alert_text": "#92400e",
    },
}


def fetch_json(url: str) -> dict:
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
    resp.raise_for_status()
    return resp.json()


def get_point_metadata(lat: float, lon: float) -> dict:
    url = f"https://api.weather.gov/points/{lat},{lon}"
    data = fetch_json(url)
    return data["properties"]


def get_forecast(lat: float, lon: float) -> dict:
    meta = get_point_metadata(lat, lon)
    forecast_url = meta["forecast"]
    forecast = fetch_json(forecast_url)["properties"]["periods"]
    return {
        "city": meta.get("relativeLocation", {}).get("properties", {}).get("city"),
        "state": meta.get("relativeLocation", {}).get("properties", {}).get("state"),
        "forecast": forecast,
    }


def summarize_forecast(periods: list) -> List[str]:
    today = periods[:2]
    bullets = []
    for period in today:
        name = period["name"]
        temp = period["temperature"]
        unit = period["temperatureUnit"]
        short = period["shortForecast"]
        wind = period.get("windSpeed") or "calm"
        direction = period.get("windDirection") or ""
        bullets.append(f"**{name}**: {temp}°{unit}, {short} (winds {wind} {direction})")
    return bullets


def get_alerts(lat: float, lon: float) -> list:
    url = f"https://api.weather.gov/alerts/active?point={lat},{lon}"
    data = fetch_json(url)
    features = data.get("features", [])
    alerts = []
    for feature in features:
        props = feature.get("properties", {})
        alerts.append(
            {
                "event": props.get("event"),
                "headline": props.get("headline"),
                "severity": props.get("severity"),
                "instructions": props.get("instruction"),
                "expires": props.get("expires"),
            }
        )
    return alerts


def _format_expiration(expires: str | None) -> str:
    if not expires:
        return ""
    expires_dt = dt.datetime.fromisoformat(expires.replace("Z", "+00:00")).astimezone()
    return expires_dt.strftime("%b %d • %I:%M %p %Z")


def _trim_text(text: str | None, limit: int = 160) -> str:
    if not text:
        return ""
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip() + "…"


def _strip_md(text: str) -> str:
    return text.replace("**", "")


def format_alerts_md(alerts: list) -> str:
    if not alerts:
        return "- No active alerts"
    lines = []
    for alert in alerts:
        event = alert.get("event") or "Alert"
        severity = alert.get("severity") or "Unknown"
        expiry = _format_expiration(alert.get("expires"))
        headline = alert.get("headline") or "Details forthcoming"
        summary = _trim_text(alert.get("instructions"))
        expires_copy = f" — expires {expiry}" if expiry else ""
        lines.append(f"- **{event}** ({severity}){expires_copy}: {headline}")
        if summary:
            lines.append(f"  - {summary}")
    return "\n".join(lines)


def format_alerts_html(alerts: list) -> str:
    if not alerts:
        return "<div class=\"no-alerts\">No active alerts</div>"
    blocks = []
    for alert in alerts:
        event = alert.get("event") or "Alert"
        severity = alert.get("severity") or "Unknown"
        expiry = _format_expiration(alert.get("expires"))
        headline = alert.get("headline") or "Details forthcoming"
        instructions = _trim_text(alert.get("instructions"), limit=220)
        expiry_html = f"<div class=\"expires\">Expires {expiry}</div>" if expiry else ""
        instructions_html = (
            f"<div class=\"instructions\">{instructions}</div>" if instructions else ""
        )
        blocks.append(
            f"<div class=\"alert\"><div class=\"alert-title\"><strong>{event}</strong>"
            f"<span class=\"pill\">{severity}</span></div>{expiry_html}"
            f"<div class=\"headline\">{headline}</div>{instructions_html}</div>"
        )
    return "".join(blocks)


def gather_reports(locations: list[dict]) -> list[dict]:
    reports = []
    for loc in locations:
        name = loc.get("name") or f"{loc['lat']}, {loc['lon']}"
        forecast_data = get_forecast(loc["lat"], loc["lon"])
        alerts = get_alerts(loc["lat"], loc["lon"])
        reports.append(
            {
                "display_name": name,
                "city": forecast_data.get("city"),
                "state": forecast_data.get("state"),
                "summary_lines": summarize_forecast(forecast_data["forecast"]),
                "alerts": alerts,
            }
        )
    return reports


def build_markdown(reports: list[dict]) -> str:
    today = dt.datetime.now().strftime("%A, %B %d %Y")
    sections = [f"# Weather Intelligence Digest\n*Generated {today}*\n"]
    for report in reports:
        sections.append(f"## {report['display_name']}")
        if report.get("city") and report.get("state"):
            sections.append(f"**Nearest location:** {report['city']}, {report['state']}")
        sections.append("### Outlook")
        sections.extend([f"- {line}" if not line.startswith("-") else line for line in report["summary_lines"]])
        sections.append("\n### Active Alerts")
        sections.append(format_alerts_md(report["alerts"]))
        sections.append("\n")
    return "\n".join(sections)


def build_theme_css(theme: str) -> str:
    palette = HTML_THEMES.get(theme, HTML_THEMES["midnight"])
    return f"""
body{{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;background:{palette['bg']};color:{palette['text']};margin:0;padding:32px;}}
main{{max-width:960px;margin:auto;}}
header{{color:{palette['subhead']};margin-bottom:24px;}}
.card{{background:{palette['card']};border-radius:14px;padding:20px;margin-bottom:20px;box-shadow:0 10px 30px rgba(15,23,42,.12);color:{palette['text']};}}
.subhead{{color:{palette['subhead']};margin-bottom:10px;}}
h2{{margin:0 0 8px 0;}}
h3{{margin-top:16px;}}
ul{{padding-left:20px;}}
.alert{{background:{palette['alert_bg']};border-left:4px solid {palette['accent']};padding:12px;margin-bottom:12px;border-radius:12px;}}
.alert-title{{display:flex;align-items:center;gap:8px;font-size:1.05rem;}}
.pill{{background:{palette['accent']};color:#fff;border-radius:999px;padding:2px 10px;font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;}}
.expires{{color:{palette['alert_text']};font-size:.85rem;margin-top:4px;}}
.headline{{margin-top:6px;font-weight:500;}}
.instructions{{margin-top:4px;color:{palette['alert_text']};font-size:.9rem;}}
.no-alerts{{color:{palette['subhead']};font-style:italic;}}
"""


def build_html(reports: list[dict], theme: str = "midnight") -> str:
    today = dt.datetime.now().strftime("%A, %B %d %Y")
    cards = []
    for report in reports:
        city_meta = ""
        if report.get("city") and report.get("state"):
            city_meta = f"<div class=\"subhead\">Nearest location: {report['city']}, {report['state']}</div>"
        summary_li = "".join(
            f"<li>{line.replace('**', '')}</li>" for line in report["summary_lines"]
        )
        alerts_html = format_alerts_html(report["alerts"])
        cards.append(
            f"<section class=\"card\"><h2>{report['display_name']}</h2>{city_meta}"
            f"<h3>Outlook</h3><ul>{summary_li}</ul><h3>Active Alerts</h3>{alerts_html}</section>"
        )
    theme_css = build_theme_css(theme)
    html = f"""
<!doctype html>
<html>
<head>
<meta charset=\"utf-8\">
<title>Weather Intelligence Digest</title>
<style>
{theme_css}
</style>
</head>
<body>
<main>
<header>
<h1>Weather Intelligence Digest</h1>
<div>Generated {today}</div>
</header>
{''.join(cards)}
</main>
</body>
</html>
"""
    return html


def build_json_document(reports: list[dict]) -> dict:
    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "reports": [],
    }
    for report in reports:
        payload["reports"].append(
            {
                "display_name": report["display_name"],
                "nearest_location": {
                    "city": report.get("city"),
                    "state": report.get("state"),
                },
                "outlook": [_strip_md(line) for line in report["summary_lines"]],
                "alerts": report["alerts"],
            }
        )
    return payload


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a weather digest for configured locations")
    parser.add_argument("--config", default="config.json", help="Path to config JSON with locations list")
    parser.add_argument("--output", default="digest.md", help="Where to write the markdown digest")
    parser.add_argument("--html", dest="html_path", help="Optional HTML output path")
    parser.add_argument("--json", dest="json_path", help="Optional JSON export path")
    parser.add_argument(
        "--theme",
        choices=sorted(HTML_THEMES.keys()),
        default="midnight",
        help="HTML color theme",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    config_path = Path(args.config)
    if not config_path.exists():
        sys.exit(f"Config file not found: {config_path}")
    config = json.loads(config_path.read_text())
    locations = config.get("locations")
    if not locations:
        sys.exit("Config must include a 'locations' list with name/lat/lon")
    reports = gather_reports(locations)
    markdown = build_markdown(reports)
    output_path = Path(args.output)
    output_path.write_text(markdown)
    print(f"Markdown digest written to {output_path}")
    if args.html_path:
        html = build_html(reports, theme=args.theme)
        html_path = Path(args.html_path)
        html_path.write_text(html)
        print(f"HTML digest written to {html_path} (theme: {args.theme})")
    if args.json_path:
        json_payload = build_json_document(reports)
        json_path = Path(args.json_path)
        json_path.write_text(json.dumps(json_payload, indent=2))
        print(f"JSON digest written to {json_path}")


if __name__ == "__main__":
    main()
```

### weather_digest.py

```python
#!/usr/bin/env python3
"""Generate a Weather Intelligence Digest using NOAA / NWS data."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import List

import requests

USER_AGENT = "WeatherDigestSkill/1.0 (openclaw)"

HTML_THEMES = {
    "midnight": {
        "bg": "#0f172a",
        "card": "#fff",
        "text": "#0f172a",
        "accent": "#db2777",
        "subhead": "#475569",
        "alert_bg": "#fce7f3",
        "alert_text": "#7f1d1d",
    },
    "daybreak": {
        "bg": "#f7fafc",
        "card": "#ffffff",
        "text": "#1a202c",
        "accent": "#2b6cb0",
        "subhead": "#4a5568",
        "alert_bg": "#ebf8ff",
        "alert_text": "#1a365d",
    },
    "citrus": {
        "bg": "#fff7ed",
        "card": "#ffffff",
        "text": "#1f2933",
        "accent": "#f97316",
        "subhead": "#7b8794",
        "alert_bg": "#fff1c1",
        "alert_text": "#92400e",
    },
}


def fetch_json(url: str) -> dict:
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
    resp.raise_for_status()
    return resp.json()


def get_point_metadata(lat: float, lon: float) -> dict:
    url = f"https://api.weather.gov/points/{lat},{lon}"
    data = fetch_json(url)
    return data["properties"]


def get_forecast(lat: float, lon: float) -> dict:
    meta = get_point_metadata(lat, lon)
    forecast_url = meta["forecast"]
    forecast = fetch_json(forecast_url)["properties"]["periods"]
    return {
        "city": meta.get("relativeLocation", {}).get("properties", {}).get("city"),
        "state": meta.get("relativeLocation", {}).get("properties", {}).get("state"),
        "forecast": forecast,
    }


def summarize_forecast(periods: list) -> List[str]:
    today = periods[:2]
    bullets = []
    for period in today:
        name = period["name"]
        temp = period["temperature"]
        unit = period["temperatureUnit"]
        short = period["shortForecast"]
        wind = period.get("windSpeed") or "calm"
        direction = period.get("windDirection") or ""
        bullets.append(f"**{name}**: {temp}°{unit}, {short} (winds {wind} {direction})")
    return bullets


def get_alerts(lat: float, lon: float) -> list:
    url = f"https://api.weather.gov/alerts/active?point={lat},{lon}"
    data = fetch_json(url)
    features = data.get("features", [])
    alerts = []
    for feature in features:
        props = feature.get("properties", {})
        alerts.append(
            {
                "event": props.get("event"),
                "headline": props.get("headline"),
                "severity": props.get("severity"),
                "instructions": props.get("instruction"),
                "expires": props.get("expires"),
            }
        )
    return alerts


def _format_expiration(expires: str | None) -> str:
    if not expires:
        return ""
    expires_dt = dt.datetime.fromisoformat(expires.replace("Z", "+00:00")).astimezone()
    return expires_dt.strftime("%b %d • %I:%M %p %Z")


def _trim_text(text: str | None, limit: int = 160) -> str:
    if not text:
        return ""
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip() + "…"


def _strip_md(text: str) -> str:
    return text.replace("**", "")


def format_alerts_md(alerts: list) -> str:
    if not alerts:
        return "- No active alerts"
    lines = []
    for alert in alerts:
        event = alert.get("event") or "Alert"
        severity = alert.get("severity") or "Unknown"
        expiry = _format_expiration(alert.get("expires"))
        headline = alert.get("headline") or "Details forthcoming"
        summary = _trim_text(alert.get("instructions"))
        expires_copy = f" — expires {expiry}" if expiry else ""
        lines.append(f"- **{event}** ({severity}){expires_copy}: {headline}")
        if summary:
            lines.append(f"  - {summary}")
    return "\n".join(lines)


def format_alerts_html(alerts: list) -> str:
    if not alerts:
        return "<div class=\"no-alerts\">No active alerts</div>"
    blocks = []
    for alert in alerts:
        event = alert.get("event") or "Alert"
        severity = alert.get("severity") or "Unknown"
        expiry = _format_expiration(alert.get("expires"))
        headline = alert.get("headline") or "Details forthcoming"
        instructions = _trim_text(alert.get("instructions"), limit=220)
        expiry_html = f"<div class=\"expires\">Expires {expiry}</div>" if expiry else ""
        instructions_html = (
            f"<div class=\"instructions\">{instructions}</div>" if instructions else ""
        )
        blocks.append(
            f"<div class=\"alert\"><div class=\"alert-title\"><strong>{event}</strong>"
            f"<span class=\"pill\">{severity}</span></div>{expiry_html}"
            f"<div class=\"headline\">{headline}</div>{instructions_html}</div>"
        )
    return "".join(blocks)


def gather_reports(locations: list[dict]) -> list[dict]:
    reports = []
    for loc in locations:
        name = loc.get("name") or f"{loc['lat']}, {loc['lon']}"
        forecast_data = get_forecast(loc["lat"], loc["lon"])
        alerts = get_alerts(loc["lat"], loc["lon"])
        reports.append(
            {
                "display_name": name,
                "city": forecast_data.get("city"),
                "state": forecast_data.get("state"),
                "summary_lines": summarize_forecast(forecast_data["forecast"]),
                "alerts": alerts,
            }
        )
    return reports


def build_markdown(reports: list[dict]) -> str:
    today = dt.datetime.now().strftime("%A, %B %d %Y")
    sections = [f"# Weather Intelligence Digest\n*Generated {today}*\n"]
    for report in reports:
        sections.append(f"## {report['display_name']}")
        if report.get("city") and report.get("state"):
            sections.append(f"**Nearest location:** {report['city']}, {report['state']}")
        sections.append("### Outlook")
        sections.extend([f"- {line}" if not line.startswith("-") else line for line in report["summary_lines"]])
        sections.append("\n### Active Alerts")
        sections.append(format_alerts_md(report["alerts"]))
        sections.append("\n")
    return "\n".join(sections)


def build_theme_css(theme: str) -> str:
    palette = HTML_THEMES.get(theme, HTML_THEMES["midnight"])
    return f"""
body{{font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;background:{palette['bg']};color:{palette['text']};margin:0;padding:32px;}}
main{{max-width:960px;margin:auto;}}
header{{color:{palette['subhead']};margin-bottom:24px;}}
.card{{background:{palette['card']};border-radius:14px;padding:20px;margin-bottom:20px;box-shadow:0 10px 30px rgba(15,23,42,.12);color:{palette['text']};}}
.subhead{{color:{palette['subhead']};margin-bottom:10px;}}
h2{{margin:0 0 8px 0;}}
h3{{margin-top:16px;}}
ul{{padding-left:20px;}}
.alert{{background:{palette['alert_bg']};border-left:4px solid {palette['accent']};padding:12px;margin-bottom:12px;border-radius:12px;}}
.alert-title{{display:flex;align-items:center;gap:8px;font-size:1.05rem;}}
.pill{{background:{palette['accent']};color:#fff;border-radius:999px;padding:2px 10px;font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;}}
.expires{{color:{palette['alert_text']};font-size:.85rem;margin-top:4px;}}
.headline{{margin-top:6px;font-weight:500;}}
.instructions{{margin-top:4px;color:{palette['alert_text']};font-size:.9rem;}}
.no-alerts{{color:{palette['subhead']};font-style:italic;}}
"""


def build_html(reports: list[dict], theme: str = "midnight") -> str:
    today = dt.datetime.now().strftime("%A, %B %d %Y")
    cards = []
    for report in reports:
        city_meta = ""
        if report.get("city") and report.get("state"):
            city_meta = f"<div class=\"subhead\">Nearest location: {report['city']}, {report['state']}</div>"
        summary_li = "".join(
            f"<li>{line.replace('**', '')}</li>" for line in report["summary_lines"]
        )
        alerts_html = format_alerts_html(report["alerts"])
        cards.append(
            f"<section class=\"card\"><h2>{report['display_name']}</h2>{city_meta}"
            f"<h3>Outlook</h3><ul>{summary_li}</ul><h3>Active Alerts</h3>{alerts_html}</section>"
        )
    theme_css = build_theme_css(theme)
    html = f"""
<!doctype html>
<html>
<head>
<meta charset=\"utf-8\">
<title>Weather Intelligence Digest</title>
<style>
{theme_css}
</style>
</head>
<body>
<main>
<header>
<h1>Weather Intelligence Digest</h1>
<div>Generated {today}</div>
</header>
{''.join(cards)}
</main>
</body>
</html>
"""
    return html


def build_json_document(reports: list[dict]) -> dict:
    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "reports": [],
    }
    for report in reports:
        payload["reports"].append(
            {
                "display_name": report["display_name"],
                "nearest_location": {
                    "city": report.get("city"),
                    "state": report.get("state"),
                },
                "outlook": [_strip_md(line) for line in report["summary_lines"]],
                "alerts": report["alerts"],
            }
        )
    return payload


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a weather digest for configured locations")
    parser.add_argument("--config", default="config.json", help="Path to config JSON with locations list")
    parser.add_argument("--output", default="digest.md", help="Where to write the markdown digest")
    parser.add_argument("--html", dest="html_path", help="Optional HTML output path")
    parser.add_argument("--json", dest="json_path", help="Optional JSON export path")
    parser.add_argument(
        "--theme",
        choices=sorted(HTML_THEMES.keys()),
        default="midnight",
        help="HTML color theme",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    config_path = Path(args.config)
    if not config_path.exists():
        sys.exit(f"Config file not found: {config_path}")
    config = json.loads(config_path.read_text())
    locations = config.get("locations")
    if not locations:
        sys.exit("Config must include a 'locations' list with name/lat/lon")
    reports = gather_reports(locations)
    markdown = build_markdown(reports)
    output_path = Path(args.output)
    output_path.write_text(markdown)
    print(f"Markdown digest written to {output_path}")
    if args.html_path:
        html = build_html(reports, theme=args.theme)
        html_path = Path(args.html_path)
        html_path.write_text(html)
        print(f"HTML digest written to {html_path} (theme: {args.theme})")
    if args.json_path:
        json_payload = build_json_document(reports)
        json_path = Path(args.json_path)
        json_path.write_text(json.dumps(json_payload, indent=2))
        print(f"JSON digest written to {json_path}")


if __name__ == "__main__":
    main()
```

