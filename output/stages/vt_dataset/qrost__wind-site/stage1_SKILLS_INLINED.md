---
name: wind-site
version: 1.1.1
description: Wind rose, wind speed/direction at a site; supports site and urban wind assessment (data only; detailed CFD is out of scope).
author: qrost
permissions:
  - shell:exec
---

# Wind & Site

Wind climate and current wind at a location: wind rose (direction and speed frequency) and latest wind conditions. Uses Open-Meteo (no API key). For detailed **urban or building wind effects** (pedestrian comfort, corner acceleration), use CFD tools; this skill provides the **site wind data** needed for context and input to such studies.

## Dependencies

- `requests`
- `numpy`
- `matplotlib`

**Setup:** OpenClaw does not install Python packages automatically. After installing this skill, run once: `pip install -r requirements.txt` (from the skill folder). If a script fails with `ModuleNotFoundError`, install the missing package.

## Usage

### 1. Current or recent wind

**Parameters:** `--lat`, `--lon`, optional `--days` (0 = current from forecast; >0 = last N days from archive).

```bash
python3 scripts/wind_info.py --lat 31.23 --lon 121.47
python3 scripts/wind_info.py --lat 34.05 --lon -118.24 --days 7
```

Output: latest wind speed (m/s) and direction (°), and period mean if multiple hours.

### 2. Wind rose

**Parameters:** `--lat`, `--lon`, `--days` (default 30), `--output` (default `wind_rose.png`).

```bash
python3 scripts/wind_rose.py --lat 31.23 --lon 121.47 --days 30 --output wind_rose.png
```

Fetches hourly wind from Open-Meteo historical API and plots a wind rose (% of hours by direction and speed bins).

## Sending images to Telegram

Used from the OpenClaw Telegram conversation. The wind rose is an image: run `wind_rose.py` with `--output <path>.png`. Then **send that PNG** to the user via the OpenClaw message/media tool. `wind_info.py` is text-only; use it for numbers and use the wind rose image for the visual.

**OpenClaw allowed paths:** The message tool can only send files from allowed directories. If you see "Local media path is not under an allowed directory", the image was saved outside them. **Always use an allowed output path** for the PNG:

- `~/.openclaw/media/` (e.g. `--output ~/.openclaw/media/wind_rose.png`)
- `~/.openclaw/agents/`
- The system temp dir (e.g. `/tmp/wind_rose.png`)

Do **not** use the skill install directory (e.g. `~/.openclaw/skills/windsite/`) as `--output`; that path is not allowed and sending will fail.

**Agent behavior:** When the user asks for wind at a site or a wind rose (with location or lat/lon), **run the script directly** with `exec`: use `wind_info.py` for current/recent wind text, and `wind_rose.py --output <path>.png` for the diagram, where `<path>` must be under an allowed directory (e.g. `~/.openclaw/media/wind_rose.png` or `/tmp/wind_rose.png`); then send the wind rose PNG and summarize the numbers. Do not ask for confirmation; execute and return the image and data.

## Urban wind effect

This skill does **not** run CFD or pedestrian wind simulation. It provides:

- **Wind rose** and **wind speed/direction** for the site, so you can see prevailing wind and strength.
- Use that data as input to CFD or specialist tools (e.g. SimScale, OpenFOAM, or wind-tunnel studies) for building/urban wind effects and comfort.

## Examples

**User:** "What's the wind like at this site?"  
**Action:** Run `wind_info.py` for the site lat/lon; return speed, direction, and brief interpretation.

**User:** "Give me a wind rose for Shanghai for the last 30 days."  
**Action:** Run `wind_rose.py --lat 31.23 --lon 121.47 --days 30 --output ~/.openclaw/media/wind_rose.png` (or `/tmp/wind_rose.png`); send that file and return a short summary.

**User:** "I need to assess urban wind around a new tower."  
**Action:** Run wind_rose and wind_info for the site; explain that for building/urban effects they should use CFD or wind-tunnel studies, with this data as climate input.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qrost",
  "slug": "wind-site",
  "displayName": "Wind & Site",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771637907785,
    "commit": "https://github.com/openclaw/skills/commit/4d98ccbde1f3649bceda5d56b8b5c9a9261705be"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "Wind & Site",
  "tagline": "Wind rose and wind speed/direction at a site; Open-Meteo data, no API key.",
  "description": "Wind climate and current wind at a location: wind rose (direction and speed frequency) and latest wind conditions. Uses Open-Meteo historical and forecast API (no key). For site and urban wind assessment context; detailed CFD is out of scope.",
  "category": "utility",
  "tags": ["wind", "wind rose", "site", "architecture", "weather", "open-meteo"],
  "version": "1.1.1",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/QROST",
  "homepage": "https://github.com/QROST"
}
```

### requirements.txt

```text
requests
numpy
matplotlib
```

### scripts/wind_info.py

```python
#!/usr/bin/env python3
"""
Get current or recent wind conditions at a location (speed and direction).
Uses Open-Meteo API (no API key required).
"""
import argparse
import sys
from datetime import datetime, timedelta

try:
    import requests
except ImportError:
    print("Error: requests is required. pip install requests", file=sys.stderr)
    sys.exit(1)


def fetch_wind(lat: float, lon: float, days_back: int = 0):
    """Fetch wind from Open-Meteo. If days_back=0, use forecast; else use archive."""
    if days_back > 0:
        end = datetime.utcnow()
        start = end - timedelta(days=days_back)
        url = "https://archive-api.open-meteo.com/v1/archive"
        params = {
            "latitude": lat,
            "longitude": lon,
            "start_date": start.strftime("%Y-%m-%d"),
            "end_date": end.strftime("%Y-%m-%d"),
            "hourly": "wind_speed_10m,wind_direction_10m",
            "timezone": "UTC",
        }
    else:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "hourly": "wind_speed_10m,wind_direction_10m",
            "timezone": "UTC",
            "forecast_days": 1,
        }
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    return r.json()


def main():
    parser = argparse.ArgumentParser(description="Get wind speed and direction at a location.")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--days", type=int, default=0, help="0=current (forecast); >0=last N days (archive)")
    args = parser.parse_args()
    try:
        data = fetch_wind(args.lat, args.lon, args.days)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    h = data.get("hourly", {})
    times = h.get("time", [])
    speeds = h.get("wind_speed_10m", [])
    dirs = h.get("wind_direction_10m", [])
    if not times:
        print("No wind data returned.")
        return 0
    # Latest
    print(f"Location: {args.lat}, {args.lon}")
    print(f"Latest: {times[-1]} UTC  |  Wind speed: {speeds[-1]} m/s  |  Direction: {dirs[-1]}°")
    if len(speeds) > 1:
        avg_speed = sum(speeds) / len(speeds)
        print(f"Period mean speed: {avg_speed:.2f} m/s")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

### scripts/wind_rose.py

```python
#!/usr/bin/env python3
"""
Plot a wind rose (direction + speed frequency) for a location.
Fetches hourly wind from Open-Meteo historical API and draws a polar wind rose.
"""
import argparse
import sys
from datetime import datetime, timedelta

try:
    import requests
    import numpy as np
    import matplotlib.pyplot as plt
except ImportError as e:
    print(f"Error: {e}. Install requests, numpy, matplotlib.", file=sys.stderr)
    sys.exit(1)


def fetch_wind_series(lat: float, lon: float, start_date: str, end_date: str):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "wind_speed_10m,wind_direction_10m",
        "timezone": "UTC",
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


def plot_wind_rose(directions_deg, speeds_ms, output_path: str, n_speed_bins: int = 5):
    """Draw wind rose: direction in 16 bins, speed in n_speed_bins."""
    dir_bins = np.linspace(0, 360, 17)
    speed_bins = np.linspace(0, max(speeds_ms) * 1.01 or 1, n_speed_bins + 1)
    dir_centers = (dir_bins[:-1] + dir_bins[1:]) / 2
    width = 360 / 16 * np.pi / 180
    fig, ax = plt.subplots(subplot_kw=dict(projection="polar"))
    bottom = np.zeros(16)
    colors = plt.cm.viridis(np.linspace(0.2, 0.9, n_speed_bins))
    for i in range(n_speed_bins):
        low, high = speed_bins[i], speed_bins[i + 1]
        counts = np.zeros(16)
        for d, s in zip(directions_deg, speeds_ms):
            if np.isnan(d) or np.isnan(s):
                continue
            if low <= s < high:
                idx = int((d % 360) / (360 / 16)) % 16
                counts[idx] += 1
        total = sum(counts)
        if total > 0:
            counts = counts / total * 100
        ax.bar(dir_centers * np.pi / 180, counts, width=width, bottom=bottom, color=colors[i], label=f"{low:.1f}-{high:.1f} m/s")
        bottom += counts
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.legend(loc="upper left", bbox_to_anchor=(1.15, 1))
    ax.set_title("Wind rose (% of hours by direction and speed)")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description="Plot wind rose for a location (Open-Meteo historical).")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--days", type=int, default=30, help="Days of history (default 30)")
    parser.add_argument("--output", default="wind_rose.png", help="Output image path")
    args = parser.parse_args()
    end = datetime.utcnow()
    start = end - timedelta(days=args.days)
    start_str = start.strftime("%Y-%m-%d")
    end_str = end.strftime("%Y-%m-%d")
    try:
        data = fetch_wind_series(args.lat, args.lon, start_str, end_str)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    h = data.get("hourly", {})
    dirs = h.get("wind_direction_10m", [])
    speeds = h.get("wind_speed_10m", [])
    if not dirs or not speeds:
        print("No wind data in range.", file=sys.stderr)
        sys.exit(1)
    dirs = [float(x) if x is not None else np.nan for x in dirs]
    speeds = [float(x) if x is not None else np.nan for x in speeds]
    plot_wind_rose(np.array(dirs), np.array(speeds), args.output)
    print(f"Wind rose saved: {args.output} ({args.days} days, {args.lat}, {args.lon})")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

