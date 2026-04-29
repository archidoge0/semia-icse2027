---
name: sun-path
version: 1.4.1
description: Generates a sun path diagram, calculates solar position, performs building shadow analysis, and analyzes thermal comfort.
author: qrost
permissions:
  - shell:exec
---

# Sun Path & Environmental Analysis

This skill provides comprehensive environmental analysis tools for architects and designers.

## Dependencies

This skill requires Python and the following libraries:

- `pysolar` (solar calculations)
- `matplotlib` (plotting)
- `pytz` (timezone handling)
- `shapely` (geometry calculations for shadows)
- `numpy` (math)
- `rasterio` (for terrain/DEM shadow; optional for DEM features)

**Setup:** OpenClaw does not install Python packages automatically. After installing this skill (e.g. via `clawhub install sun-path`), run once from the skill folder or with the path to it: `pip install -r requirements.txt`. If a script fails with `ModuleNotFoundError`, install the missing package from the list above or from `requirements.txt`.

## Sending images to Telegram

Used from the OpenClaw Telegram conversation. Scripts that produce images (`plot_sunpath.py`, `shadow_calc.py`, `comfort_calc.py`, `annual_sun_hours.py --output`, `terrain_shadow.py --plot`) write PNG/JPG to the path you pass. Run the script with an `--output` (or `--plot` and use the script’s default image path), then **send that image file** to the user via the OpenClaw message/media tool so they see it in chat.

**OpenClaw allowed paths:** The message tool only sends files from allowed dirs (`~/.openclaw/media/`, `~/.openclaw/agents/`, or `/tmp`). Always pass an output path under one of these (e.g. `--output ~/.openclaw/media/sunpath.png` or `/tmp/shadow.png`); do not use the skill install directory or sending will fail.

**Agent behavior:** When the user asks for sun position, sun path diagram, shadow, annual sun hours chart, comfort chart, or terrain shadow, **run the corresponding script directly** with `exec` and pass an image output path under an allowed dir; then send the generated PNG/JPG to the user. Do not ask for confirmation; execute and return the image and a short summary.

## Usage

### 1. Calculate Sun Position

Get the current azimuth and altitude for a specific location.

```bash
python3 scripts/sun_calc.py --lat 34.05 --lon -118.24 --timezone "America/Los_Angeles"
```

### 2. Generate Sun Path Diagram

Create a polar chart showing the sun's path throughout the year.

```bash
python3 scripts/plot_sunpath.py --lat 34.05 --lon -118.24 --output sunpath.png
```

### 3. Shadow Analysis (2D)

Simulate the shadow cast by a simple building (cuboid) at a specific time.

**Parameters:**

- `--lat`, `--lon`: Location coordinates.
- `--time`: Date/Time in ISO format (e.g., "2024-06-21T12:00:00") or "now".
- `--width`, `--depth`: Building footprint dimensions (meters).
- `--height`: Building height (meters).
- `--rotation`: Rotation in degrees clockwise from North.
- `--output`: Output image filename.

```bash
python3 scripts/shadow_calc.py --lat 34.05 --lon -118.24 --time "2024-06-21T15:00:00" --width 15 --depth 10 --height 20 --rotation 45 --output shadow_analysis.png
```

### 4. Annual Sun / Shadow Hours at a Point

Compute how many hours per year a given point is in **direct sun**, in **building shadow**, or **night** (sun below horizon). Uses the same building cuboid and 2D shadow model as Shadow Analysis; point is given in meters from building center.

**Parameters:**

- `--lat`, `--lon`: Location coordinates.
- `--width`, `--depth`, `--height`, `--rotation`: Building dimensions and rotation (same as shadow analysis).
- `--point-x`, `--point-y`: Point to evaluate (meters from building center; e.g. North = positive X if rotation 0).
- `--year`: Year (default: current year).
- `--interval`: Sample interval in minutes (default 60; smaller = more accurate, slower).
- `--timezone`: Timezone for the year (e.g. `Asia/Shanghai`).
- `--output`: Optional; save a monthly bar chart (sun / shadow / night hours) to this file.

```bash
# Example: point 15 m north of building center, Shanghai, 2024
python3 scripts/annual_sun_hours.py --lat 31.23 --lon 121.47 --width 10 --depth 10 --height 20 --point-x 15 --point-y 0 --year 2024 --timezone Asia/Shanghai

# With monthly chart
python3 scripts/annual_sun_hours.py --lat 31.23 --lon 121.47 --width 10 --depth 10 --height 20 --point-x 15 --point-y 0 --year 2024 --timezone Asia/Shanghai --output annual_hours.png
```

Output: total hours in sun, in shadow, and at night, plus optional monthly breakdown chart.

### 5. Terrain Shadow (DEM)

Compute binary shadow (sun vs shadow) on terrain from a GeoTIFF DEM at a given time. Uses sun position and ray casting; suitable for modest DEM sizes (for 1GB RAM, keep grid under ~2000×2000 or process smaller crops).

**Parameters:**

- `dem`: Path to GeoTIFF DEM.
- `--lat`, `--lon`: Latitude/longitude for sun position.
- `--time`: Time in ISO format or "now" (interpreted in `--timezone` then converted to UTC).
- `--timezone`: Timezone name (e.g. `Asia/Shanghai`).
- `--output`: Output GeoTIFF path (default: `terrain_shadow.tif`).
- `--plot`: Also save a PNG visualization.
- `--step`: Ray step in pixels (default 1; larger = faster, less accurate).

```bash
# Example: shadow at noon local time
python3 scripts/terrain_shadow.py /path/to/dem.tif --lat 31.23 --lon 121.47 --time "2024-06-21T12:00:00" --timezone Asia/Shanghai --output shadow.tif --plot
```

### 6. Comfort Analysis (Psychrometric Chart)

Visualize current temperature and humidity on a psychrometric chart to assess thermal comfort.

**Parameters:**

- `--temp`: Dry bulb temperature (°C).
- `--rh`: Relative humidity (%).
- `--output`: Output image filename.

```bash
python3 scripts/comfort_calc.py --temp 28 --rh 60 --output comfort_chart.png
```

## Examples

**User:** "What is the sun position in Los Angeles right now?"
**Action:**

1. Identify coordinates for Los Angeles (Lat: 34.05, Lon: -118.24).
2. Run `sun_calc.py`.
3. Return azimuth and altitude.

**User:** "Show me the shadow of a 20m tall, 10x10m building in Shanghai on winter solstice at 2 PM."
**Action:**

1. Identify coordinates (Shanghai: 31.23, 121.47).
2. Identify time (Winter Solstice: 2024-12-21 14:00).
3. Run `shadow_calc.py`:

   ```bash
   python3 scripts/shadow_calc.py --lat 31.23 --lon 121.47 --time "2024-12-21T14:00:00" --width 10 --depth 10 --height 20 --output shanghai_shadow.png
   ```

4. Return the image.

**User:** "Is it comfortable in Singapore right now? Temp is 32C, Humidity 80%."
**Action:**

1. Run `comfort_calc.py`:

   ```bash
   python3 scripts/comfort_calc.py --temp 32 --rh 80 --output singapore_comfort.png
   ```

2. Return the image and analysis.

**User:** "How many hours per year is this point in sun vs shadow? Building 10×10×20m, point 15m north."
**Action:**

1. Run `annual_sun_hours.py` with site lat/lon, building dimensions, and `--point-x 15 --point-y 0`.
2. Return the printed summary (direct sun / shadow / night hours) and optionally the monthly chart if `--output` was used.

**User:** "Where is the terrain in shadow at this site at 2 PM? I have a DEM."
**Action:**

1. Run `terrain_shadow.py` with the DEM path, site `--lat`/`--lon`, and `--time` (e.g. 14:00 local), `--timezone`, and `--output`/`--plot`.
2. Return the shadow raster and/or PNG and a short summary.

## [Additional Markdown]

### PUBLISH.md

# sun-path — Version and publishing

## Version (current: 1.3.0)

- Version is set in the `version` field in the front matter of `SKILL.md`.
- Before publishing, ensure there is no debug or test-only code. Optionally tag in git:  
  `git tag skill/sun-path-v1.3.0`

## Deploy to SSH OpenClaw (VPS)

From your **local** project root (replace with your key path and host):

```bash
rsync -avz -e "ssh -i /path/to/your-key.key" \
  ClawSkills/sun-path/ \
  ubuntu@170.9.8.41:~/.openclaw/skills/sun-path/
```

After syncing, OpenClaw on the VPS will load the new version on the next session; no service restart needed.

## Publish to ClawHub (public install)

**Where to run:** Use your **local machine** (zsh on your Mac), not the VPS. Your repo is the source of truth; publishing from local ensures the exact files you version-control are what get uploaded. The VPS is only for running OpenClaw (deploy with rsync); keep ClawHub publish on your dev machine.

1. **Install CLI and log in** (first time, on your Mac):

   ```bash
   npm i -g clawhub
   clawhub login
   ```
   Follow the prompts (browser or `--token`) to complete login.

2. **Publish this skill** (from your local project root):

   ```bash
   clawhub publish ClawSkills/sun-path --slug sun-path --name "Sun Path & Environmental Analysis" --version 1.3.0 --tags latest --changelog "Annual sun hours, terrain DEM shadow, doc updates"
   ```

   If the slug already exists, this creates a new version. You can omit or shorten `--changelog`.

3. **Later updates**: Bump the version (e.g. to 1.3.1), then run:

   ```bash
   clawhub publish ClawSkills/sun-path --slug sun-path --version 1.3.1 --tags latest --changelog "Bug fix: ..."
   ```

Once published, others can install with `clawhub install sun-path`.

**Note:** Before publishing, set `support_url` and `homepage` in `clawhub.json` to your actual repository URLs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qrost",
  "slug": "sun-path",
  "displayName": "Sun Path & Environmental Analysis",
  "latest": {
    "version": "1.4.1",
    "publishedAt": 1771637502064,
    "commit": "https://github.com/openclaw/skills/commit/303adb238f12a388dc7de14f1b611ebd0940ab5d"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1771574601397,
      "commit": "https://github.com/openclaw/skills/commit/e052e750bff4d10346c448f71813301b50c8a4be"
    }
  ]
}
```

### clawhub.json

```json
{
  "name": "Sun Path & Environmental Analysis",
  "tagline": "Sun path diagrams, solar position, building shadow and terrain shadow, annual sun hours, psychrometric comfort.",
  "description": "Architectural and environmental analysis: sun position (altitude/azimuth), polar sun path diagrams, 2D building shadow, annual sun/shadow hours at a point, terrain shadow from DEM, and psychrometric comfort chart. For architects and designers.",
  "category": "utility",
  "tags": ["sun", "solar", "shadow", "architecture", "dem", "psychrometric"],
  "version": "1.4.1",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/QROST",
  "homepage": "https://github.com/QROST"
}
```

### requirements.txt

```text
pysolar
matplotlib
pytz
shapely
numpy
psychrolib
rasterio
```

### scripts/annual_sun_hours.py

```python
"""
Annual sun/shadow hours at a point.
Given a building (footprint + height + rotation) and a point (x,y in meters from building center),
compute total hours per year the point is in direct sun vs in building shadow vs night.
Samples at configurable interval (default 1 hour) for memory efficiency on 1GB VPS.
"""
import argparse
import datetime
import pytz
import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import box, Point
from shapely.affinity import rotate, translate
from pysolar.solar import get_altitude, get_azimuth
import sys


def get_shadow_polygon(lat, lon, dt_utc, width, depth, height, rotation):
    """
    Return (sun_altitude_deg, shadow_polygon).
    If sun below horizon, returns (altitude, None).
    Shadow polygon is in same 2D plane as building (meters), building center at (0,0).
    """
    altitude = get_altitude(lat, lon, dt_utc)
    if altitude <= 0:
        return altitude, None
    azimuth = get_azimuth(lat, lon, dt_utc)
    shadow_len = height / np.tan(np.radians(altitude))
    shadow_dir_deg = (azimuth + 180) % 360
    shadow_dir_rad = np.radians(90 - shadow_dir_deg)
    dx = shadow_len * np.cos(shadow_dir_rad)
    dy = shadow_len * np.sin(shadow_dir_rad)
    building_base = box(-width / 2, -depth / 2, width / 2, depth / 2)
    building_base = rotate(building_base, -rotation, origin="center")
    building_roof_proj = translate(building_base, xoff=dx, yoff=dy)
    total_shadow = building_base.union(building_roof_proj).convex_hull
    return altitude, total_shadow


def run_annual(
    lat,
    lon,
    width,
    depth,
    height,
    rotation,
    point_x,
    point_y,
    year,
    interval_minutes,
    tz_name,
):
    """
    Run annual sampling. Returns (hours_sun, hours_shadow, hours_night), and
    list of (month, sun_h, shadow_h, night_h) for optional plotting.
    """
    tz = pytz.timezone(tz_name) if tz_name else pytz.UTC
    start = datetime.datetime(year, 1, 1, 0, 0, 0, tzinfo=tz)
    end = datetime.datetime(year, 12, 31, 23, 59, 59, tzinfo=tz)
    point = Point(point_x, point_y)
    interval = datetime.timedelta(minutes=interval_minutes)
    hours_sun = 0.0
    hours_shadow = 0.0
    hours_night = 0.0
    # Monthly breakdown: month_index (1-12) -> (sun, shadow, night) in hours
    monthly = {m: [0.0, 0.0, 0.0] for m in range(1, 13)}
    current = start
    while current <= end:
        dt_utc = current.astimezone(pytz.UTC)
        alt, shadow_poly = get_shadow_polygon(
            lat, lon, dt_utc, width, depth, height, rotation
        )
        frac = interval.total_seconds() / 3600.0
        month = current.month
        if alt <= 0:
            hours_night += frac
            monthly[month][2] += frac
        elif shadow_poly is not None and shadow_poly.contains(point):
            hours_shadow += frac
            monthly[month][1] += frac
        else:
            hours_sun += frac
            monthly[month][0] += frac
        current += interval
    return (hours_sun, hours_shadow, hours_night), monthly


def main():
    parser = argparse.ArgumentParser(
        description="Annual sun/shadow hours at a point (building shadow only, flat ground)."
    )
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--width", type=float, default=10.0, help="Building width (m)")
    parser.add_argument("--depth", type=float, default=10.0, help="Building depth (m)")
    parser.add_argument("--height", type=float, default=20.0, help="Building height (m)")
    parser.add_argument(
        "--rotation",
        type=float,
        default=0.0,
        help="Building rotation (deg clockwise from North)",
    )
    parser.add_argument(
        "--point-x",
        type=float,
        default=0.0,
        help="Point X in meters from building center (North-South axis)",
    )
    parser.add_argument(
        "--point-y",
        type=float,
        default=0.0,
        help="Point Y in meters from building center (East-West axis)",
    )
    parser.add_argument("--year", type=int, default=None, help="Year (default: current)")
    parser.add_argument(
        "--interval",
        type=int,
        default=60,
        help="Sample interval in minutes (default 60)",
    )
    parser.add_argument(
        "--timezone",
        type=str,
        default="UTC",
        help="Timezone for date range (e.g. Asia/Shanghai)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="",
        help="Optional: save monthly bar chart to this file",
    )
    args = parser.parse_args()
    year = args.year or datetime.datetime.now().year
    (hours_sun, hours_shadow, hours_night), monthly = run_annual(
        args.lat,
        args.lon,
        args.width,
        args.depth,
        args.height,
        args.rotation,
        args.point_x,
        args.point_y,
        year,
        args.interval,
        args.timezone,
    )
    total = hours_sun + hours_shadow + hours_night
    print(f"Annual Sun/Shadow Hours (year={year}, point=({args.point_x}, {args.point_y}) m)")
    print(f"  Direct sun:  {hours_sun:.1f} h  ({100*hours_sun/total:.1f}%)")
    print(f"  In shadow:   {hours_shadow:.1f} h  ({100*hours_shadow/total:.1f}%)")
    print(f"  Night:       {hours_night:.1f} h  ({100*hours_night/total:.1f}%)")
    print(f"  Total:       {total:.1f} h")
    if args.output:
        fig, ax = plt.subplots(figsize=(10, 5))
        months = list(monthly.keys())
        sun_h = [monthly[m][0] for m in months]
        shadow_h = [monthly[m][1] for m in months]
        night_h = [monthly[m][2] for m in months]
        x = np.arange(len(months))
        w = 0.25
        ax.bar(x - w, sun_h, w, label="Sun", color="gold", alpha=0.9)
        ax.bar(x, shadow_h, w, label="Shadow", color="gray", alpha=0.7)
        ax.bar(x + w, night_h, w, label="Night", color="midnightblue", alpha=0.7)
        ax.set_xticks(x)
        ax.set_xticklabels([f"{m}" for m in months])
        ax.set_xlabel("Month")
        ax.set_ylabel("Hours")
        ax.legend()
        ax.set_title(f"Monthly Sun/Shadow/Night at point ({args.point_x}, {args.point_y}) m — {year}")
        plt.tight_layout()
        plt.savefig(args.output)
        print(f"Chart saved to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

### scripts/comfort_calc.py

```python
import argparse
import matplotlib.pyplot as plt
import numpy as np
import sys

# Simplified Psychrometric calculations to avoid extra heavy dependencies
def get_saturation_vapor_pressure(temp_c):
    # Magnus formula
    return 6.1094 * np.exp((17.625 * temp_c) / (temp_c + 243.04))

def get_humidity_ratio(temp_c, rh_percent, pressure_pa=101325):
    # rh is 0-100
    es = get_saturation_vapor_pressure(temp_c)
    e = es * (rh_percent / 100.0)
    # Humidity ratio W = 0.622 * e / (p - e)
    # Result in kg_water / kg_dry_air
    return 0.622 * e / ((pressure_pa / 100.0) - e)

def plot_psychrometric(temp, rh, output_file):
    try:
        plt.figure(figsize=(10, 8))
        
        # 1. Draw Saturation Curve (RH=100%)
        t_range = np.linspace(0, 40, 100)
        w_sat = [get_humidity_ratio(t, 100) * 1000 for t in t_range] # g/kg
        plt.plot(t_range, w_sat, 'k-', label='Saturation (100% RH)')

        # 2. Draw other RH curves
        for r in [20, 40, 60, 80]:
            w_r = [get_humidity_ratio(t, r) * 1000 for t in t_range]
            plt.plot(t_range, w_r, 'k--', linewidth=0.5, alpha=0.5)
            plt.text(40, w_r[-1], f'{r}%', fontsize=8)

        # 3. Draw Comfort Zone (Simplified ASHRAE 55 / Adaptive)
        # Assuming roughly 20C-26C and 30%-60% RH
        comfort_t = [20, 26, 26, 20, 20]
        comfort_rh = [30, 30, 60, 60, 30] # This is a box in T-RH space, not quite a polygon in Psychrometric chart
        
        # Convert comfort box to T-W coordinates
        comfort_w = []
        for t, r in zip(comfort_t, comfort_rh):
            comfort_w.append(get_humidity_ratio(t, r) * 1000)
            
        plt.fill(comfort_t, comfort_w, color='green', alpha=0.2, label='Comfort Zone (Approx)')

        # 4. Plot Current Point
        current_w = get_humidity_ratio(temp, rh) * 1000
        plt.plot(temp, current_w, 'ro', markersize=10, label='Current Condition')
        plt.text(temp + 0.5, current_w, f'{temp}°C, {rh}%', fontsize=10, fontweight='bold')

        # Formatting
        plt.xlim(0, 45)
        plt.ylim(0, 30)
        plt.xlabel("Dry Bulb Temperature (°C)")
        plt.ylabel("Humidity Ratio (g water / kg dry air)")
        plt.title("Psychrometric Chart & Comfort Analysis")
        plt.grid(True, which='both', linestyle='--', alpha=0.3)
        plt.legend(loc='upper left')

        plt.savefig(output_file)
        print(f"Comfort analysis plot saved to {output_file}")

    except Exception as e:
        print(f"Error generating plot: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Psychrometric Chart.")
    parser.add_argument("--temp", type=float, required=True, help="Temperature (C)")
    parser.add_argument("--rh", type=float, required=True, help="Relative Humidity (%)")
    parser.add_argument("--output", type=str, default="comfort.png", help="Output image filename")
    
    args = parser.parse_args()
    plot_psychrometric(args.temp, args.rh, args.output)
```

### scripts/plot_sunpath.py

```python
import argparse
import matplotlib.pyplot as plt
import numpy as np
from pysolar.solar import get_altitude, get_azimuth
import datetime
import pytz
import sys

def generate_sunpath_diagram(lat, lon, output_file):
    try:
        # Generate data points for the year (e.g., solstices and equinoxes)
        dates = [
            datetime.datetime(2024, 6, 21, tzinfo=pytz.utc), # Summer Solstice
            datetime.datetime(2024, 12, 21, tzinfo=pytz.utc), # Winter Solstice
            datetime.datetime(2024, 3, 21, tzinfo=pytz.utc)  # Equinox
        ]
        labels = ['Summer Solstice', 'Winter Solstice', 'Equinox']
        colors = ['#FF5733', '#33C1FF', '#FFC300']

        plt.figure(figsize=(10, 8))
        ax = plt.subplot(111, projection='polar')
        
        # Set North to top
        ax.set_theta_zero_location('N')
        ax.set_theta_direction(-1) # Clockwise

        for date, label, color in zip(dates, labels, colors):
            azimuths = []
            altitudes = []
            # Calculate for every hour of the day
            for hour in range(24):
                d = date + datetime.timedelta(hours=hour)
                alt = get_altitude(lat, lon, d)
                if alt > 0: # Only plot when sun is up
                    az = get_azimuth(lat, lon, d)
                    azimuths.append(np.radians(az))
                    altitudes.append(90 - alt) # Polar plot radius: 90 at center (zenith), 0 at edge (horizon)
            
            # Sort by azimuth to connect lines correctly
            if azimuths:
                sorted_indices = np.argsort(azimuths)
                azimuths = np.array(azimuths)[sorted_indices]
                altitudes = np.array(altitudes)[sorted_indices]
                ax.plot(azimuths, altitudes, label=label, color=color, linewidth=2)

        # Customize grid
        ax.set_rlim(0, 90)
        ax.set_yticks(range(0, 91, 15))
        ax.set_yticklabels([]) # Hide radial labels for cleaner look
        
        plt.title(f"Sun Path Diagram\nLat: {lat}, Lon: {lon}", y=1.08)
        plt.legend(loc='lower right', bbox_to_anchor=(1.1, -0.1))
        
        plt.savefig(output_file, bbox_inches='tight', dpi=100)
        print(f"Successfully generated sun path diagram: {output_file}")

    except Exception as e:
        print(f"Error generating plot: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate Sun Path Diagram.")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--output", type=str, default="sunpath.png", help="Output image filename")
    
    args = parser.parse_args()
    generate_sunpath_diagram(args.lat, args.lon, args.output)
```

### scripts/shadow_calc.py

```python
import argparse
import datetime
import pytz
import numpy as np
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, box
from shapely.affinity import rotate, translate
from pysolar.solar import get_altitude, get_azimuth
import sys

def calculate_shadow(lat, lon, time_str, width, depth, height, rotation, output_file):
    try:
        # Parse time
        # Expecting ISO format or similar, defaulting to current time if not specific
        if time_str == "now":
            now = datetime.datetime.now(pytz.utc)
        else:
            try:
                now = datetime.datetime.fromisoformat(time_str)
                if now.tzinfo is None:
                    now = now.replace(tzinfo=pytz.utc)
            except ValueError:
                print(f"Error: Invalid time format '{time_str}'. Use ISO format or 'now'.", file=sys.stderr)
                sys.exit(1)

        # Calculate Sun Position
        altitude = get_altitude(lat, lon, now)
        azimuth = get_azimuth(lat, lon, now)

        print(f"Time: {now}")
        print(f"Sun Altitude: {altitude:.2f} deg")
        print(f"Sun Azimuth: {azimuth:.2f} deg")

        if altitude <= 0:
            print("Sun is below horizon. No shadow.")
            # Still plot the building
            fig, ax = plt.subplots(figsize=(8, 8))
            building = box(-width/2, -depth/2, width/2, depth/2)
            building = rotate(building, rotation, origin='center')
            x, y = building.exterior.xy
            ax.fill(x, y, color='red', alpha=0.7, label='Building')
            ax.set_aspect('equal')
            plt.title(f"Building (Night)\nLat: {lat}, Lon: {lon}")
            plt.savefig(output_file)
            return

        # Calculate Shadow Vector
        # Shadow length on flat ground
        shadow_len = height / np.tan(np.radians(altitude))
        
        # Shadow direction (opposite to sun azimuth)
        # Pysolar azimuth: South=0, West=90, North=180/-180, East=-90 (check docs, usually S=0 in pysolar < 0.8, but N=0 in >= 0.8)
        # Actually pysolar 0.8+ uses N=0, E=90, S=180, W=270.
        # Let's assume standard compass: N=0, E=90, S=180, W=270.
        # Shadow points AWAY from sun.
        shadow_dir_deg = (azimuth + 180) % 360
        shadow_dir_rad = np.radians(90 - shadow_dir_deg) # Convert compass angle to math angle (CCW from East)

        dx = shadow_len * np.cos(shadow_dir_rad)
        dy = shadow_len * np.sin(shadow_dir_rad)

        # Create Building Polygon (centered at 0,0)
        building_base = box(-width/2, -depth/2, width/2, depth/2)
        building_base = rotate(building_base, -rotation, origin='center') # Negative for clockwise rotation usually expected by users

        # Create "Roof" projection (translated base)
        building_roof_proj = translate(building_base, xoff=dx, yoff=dy)

        # Create Shadow Polygon (Convex Hull of Base + Roof Projection)
        # This covers the entire area on ground occluded by the building
        total_shadow = building_base.union(building_roof_proj).convex_hull
        
        # The visible shadow is Total - Base (but for plotting we just layer them)
        
        # Plotting
        fig, ax = plt.subplots(figsize=(10, 10))
        
        # Plot Shadow
        sx, sy = total_shadow.exterior.xy
        ax.fill(sx, sy, color='gray', alpha=0.5, label='Shadow')
        
        # Plot Building
        bx, by = building_base.exterior.xy
        ax.fill(bx, by, color='red', alpha=0.7, label='Building')

        # Add North Arrow
        ax.arrow(width, depth, 0, 5, head_width=2, head_length=2, fc='k', ec='k')
        ax.text(width, depth + 6, 'N', ha='center')

        # Add Sun Direction Arrow (inverse of shadow)
        sun_dx = -dx * 0.2 # Short arrow pointing to sun
        sun_dy = -dy * 0.2
        # ax.arrow(0, 0, sun_dx, sun_dy, head_width=1, color='orange', label='Sun Direction')

        ax.set_aspect('equal')
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.3)
        
        plt.title(f"Shadow Analysis\nLat: {lat}, Lon: {lon}\nTime: {now.strftime('%Y-%m-%d %H:%M')} UTC\nSun Alt: {altitude:.1f}°, Azi: {azimuth:.1f}°")
        plt.xlabel("Meters")
        plt.ylabel("Meters")
        
        plt.savefig(output_file)
        print(f"Shadow plot saved to {output_file}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Calculate building shadow.")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--time", type=str, default="now", help="Time (ISO format or 'now')")
    parser.add_argument("--width", type=float, default=10.0, help="Building width (meters)")
    parser.add_argument("--depth", type=float, default=10.0, help="Building depth (meters)")
    parser.add_argument("--height", type=float, default=20.0, help="Building height (meters)")
    parser.add_argument("--rotation", type=float, default=0.0, help="Building rotation (degrees clockwise from North)")
    parser.add_argument("--output", type=str, default="shadow.png", help="Output image filename")
    
    args = parser.parse_args()
    calculate_shadow(args.lat, args.lon, args.time, args.width, args.depth, args.height, args.rotation, args.output)
```

### scripts/sun_calc.py

```python
import argparse
from pysolar.solar import get_altitude, get_azimuth
import datetime
import pytz
import sys

def calculate_sun_position(lat, lon, timezone_str):
    try:
        tz = pytz.timezone(timezone_str)
        now = datetime.datetime.now(tz)
        
        # Pysolar requires UTC datetime for calculation
        date_utc = now.astimezone(pytz.utc)

        altitude = get_altitude(lat, lon, date_utc)
        azimuth = get_azimuth(lat, lon, date_utc)

        print(f"Location: Lat {lat}, Lon {lon}")
        print(f"Time: {now.strftime('%Y-%m-%d %H:%M:%S %Z')}")
        print(f"Solar Altitude: {altitude:.2f} degrees")
        print(f"Solar Azimuth: {azimuth:.2f} degrees")
        
        if altitude > 0:
            print("Status: Day (Sun is up)")
        else:
            print("Status: Night (Sun is down)")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Calculate sun position.")
    parser.add_argument("--lat", type=float, required=True, help="Latitude")
    parser.add_argument("--lon", type=float, required=True, help="Longitude")
    parser.add_argument("--timezone", type=str, default="UTC", help="Timezone string (e.g., America/Los_Angeles)")
    
    args = parser.parse_args()
    calculate_sun_position(args.lat, args.lon, args.timezone)
```

### scripts/terrain_shadow.py

```python
"""
Terrain shadow from DEM at a given time.
Reads a GeoTIFF DEM, computes sun position, and outputs a binary shadow raster
(1 = in shadow, 0 = in sun) and optional hillshade-style plot.
Designed for modest memory use (process by blocks if needed); single read for small DEMs.
"""
import argparse
import datetime
import math
import sys
import numpy as np
import pytz

try:
    import rasterio
    from rasterio.transform import xy
    from rasterio.windows import Window
except ImportError:
    print("rasterio is required for terrain shadow. Install: pip install rasterio", file=sys.stderr)
    sys.exit(1)

from pysolar.solar import get_altitude, get_azimuth


def _horizontal_distance_m(transform, crs_is_geographic, x0, y0, x1, y1, lat_rad):
    """Approximate horizontal distance in meters between (x0,y0) and (x1,y1)."""
    if crs_is_geographic:
        # (x,y) as (lon, lat); 1 deg lat ~ 111320 m, 1 deg lon ~ 111320*cos(lat)
        dlon = (x1 - x0) * 111320 * math.cos(lat_rad)
        dlat = (y1 - y0) * 111320
        return math.sqrt(dlon * dlon + dlat * dlat)
    return math.sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)


def compute_shadow_grid(dem, transform, nodata, lat_deg, lon_deg, dt_utc, crs_is_geographic, step_pixels=1):
    """
    Compute binary shadow (1=shadow, 0=sun) for DEM array.
    dem: 2D float array (height, width); row-major [row, col].
    transform: rasterio Affine (col, row) -> (x, y).
    crs_is_geographic: if True, (x,y) are (lon,lat); horizontal distance uses degree-to-meter approx.
    """
    alt = get_altitude(lat_deg, lon_deg, dt_utc)
    az = get_azimuth(lat_deg, lon_deg, dt_utc)
    if alt <= 0:
        return np.ones(dem.shape, dtype=np.uint8), alt, az  # all shadow (night)

    alt_rad = math.radians(alt)
    az_rad = math.radians(az)
    east = math.cos(alt_rad) * math.sin(az_rad)
    north = math.cos(alt_rad) * math.cos(az_rad)
    lat_rad = math.radians(lat_deg)
    rows, cols = dem.shape
    # Step in pixel space so world direction is (east, north)
    cell_x = transform.a if transform.a != 0 else 1e-6
    cell_y = transform.e if transform.e != 0 else -1e-6
    dc = step_pixels * east / cell_x
    dr = step_pixels * north / cell_y
    max_steps = max(rows, cols) * 2
    shadow = np.zeros(dem.shape, dtype=np.uint8)

    for r in range(rows):
        for c in range(cols):
            z0 = dem[r, c]
            if nodata is not None and (np.isnan(z0) or z0 == nodata):
                shadow[r, c] = 1
                continue
            x0, y0 = xy(transform, r, c)
            in_shadow = False
            for k in range(1, max_steps):
                c1 = int(round(c + k * dc))
                r1 = int(round(r + k * dr))
                if r1 < 0 or r1 >= rows or c1 < 0 or c1 >= cols:
                    break
                x1, y1 = xy(transform, r1, c1)
                h_m = _horizontal_distance_m(
                    transform, crs_is_geographic, x0, y0, x1, y1, lat_rad
                )
                z_ray = z0 + h_m * math.tan(alt_rad)
                z_block = dem[r1, c1]
                if nodata is not None and (np.isnan(z_block) or z_block == nodata):
                    continue
                if z_block > z_ray:
                    in_shadow = True
                    break
            shadow[r, c] = 1 if in_shadow else 0
    return shadow, alt, az


def main():
    parser = argparse.ArgumentParser(
        description="Compute terrain shadow from DEM at a given time (sun position)."
    )
    parser.add_argument("dem", help="Path to GeoTIFF DEM")
    parser.add_argument("--lat", type=float, required=True, help="Latitude for sun position")
    parser.add_argument("--lon", type=float, required=True, help="Longitude for sun position")
    parser.add_argument(
        "--time",
        type=str,
        default="now",
        help="Time ISO or 'now' (UTC)",
    )
    parser.add_argument(
        "--timezone",
        type=str,
        default="UTC",
        help="Timezone for --time if not UTC",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="terrain_shadow.tif",
        help="Output shadow raster (GeoTIFF) or PNG base name",
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help="Also save a PNG visualization",
    )
    parser.add_argument(
        "--step",
        type=float,
        default=1.0,
        help="Ray step in pixels (1=fine, larger=faster, less accurate)",
    )
    args = parser.parse_args()

    if args.time == "now":
        dt_utc = datetime.datetime.now(pytz.UTC)
    else:
        try:
            dt = datetime.datetime.fromisoformat(args.time)
            if dt.tzinfo is None:
                dt = pytz.timezone(args.timezone).localize(dt)
            dt_utc = dt.astimezone(pytz.UTC)
        except Exception as e:
            print(f"Invalid --time: {e}", file=sys.stderr)
            sys.exit(1)

    with rasterio.open(args.dem) as src:
        dem = src.read(1)
        transform = src.transform
        nodata = src.nodata
        profile = src.profile.copy()
        try:
            crs_is_geographic = bool(src.crs and src.crs.is_geographic)
        except Exception:
            crs_is_geographic = True

    shadow, alt, az = compute_shadow_grid(
        dem, transform, nodata, args.lat, args.lon, dt_utc, crs_is_geographic, step_pixels=args.step
    )
    print(f"Time (UTC): {dt_utc}")
    print(f"Sun altitude: {alt:.2f} deg, azimuth: {az:.2f} deg")
    if alt <= 0:
        print("Sun below horizon; output is full shadow.")

    profile.update(dtype=np.uint8, count=1, nodata=None)
    out_path = args.output if args.output.endswith(".tif") or args.output.endswith(".tiff") else args.output + ".tif"
    with rasterio.open(out_path, "w", **profile) as dst:
        dst.write(shadow, 1)
    print(f"Shadow raster written to {out_path}")

    if args.plot:
        try:
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(figsize=(8, 8))
            ax.imshow(shadow, cmap="gray", vmin=0, vmax=1)
            ax.set_title(f"Terrain shadow\n{dt_utc.strftime('%Y-%m-%d %H:%M')} UTC, alt={alt:.1f}°")
            plot_path = out_path.replace(".tif", ".png").replace(".tiff", ".png")
            if plot_path == out_path:
                plot_path = args.output + ".png"
            plt.savefig(plot_path)
            print(f"Plot saved to {plot_path}")
        except Exception as e:
            print(f"Plot failed: {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

