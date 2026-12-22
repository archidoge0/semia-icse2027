---
name: uk-prayer-times
version: 1.0.0
description: Get instant, accurate Islamic prayer times for any UK location. Auto-detects your city or accepts any UK location name (cities, towns, boroughs). Handles typos with smart fuzzy search. Shows Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha times in 12-hour format. Uses ISNA calculation method (UK standard) via Aladhan API. Perfect for UK Muslims checking daily salah times.
---

# UK Prayer Times

Get instant, accurate Islamic prayer times for any UK location. Auto-detects your city or accepts any UK location name (cities, towns, boroughs). Handles typos with smart fuzzy search. Shows Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha times in 12-hour format. Uses ISNA calculation method (UK standard) via Aladhan API. Perfect for UK Muslims checking daily salah times.

## Usage

**Gives prayer times in the UK based on your location:**
```
prayer times
```

**Specify any UK city:**
```
prayer times Birmingham
prayer times Leicester
prayer times Woolwich
prayer times Tower Hamlets
```

**Specific prayers:**
```
Asr in Leicester
Maghrib in Leicester
Fajr in Woolwich
```

Works with typos: "Leicestr", "Bimringham" - fuzzy search finds it!

## Features

✅ Auto-detects your location (via IP)
✅ Works for ANY UK city, town, or area
✅ Handles typos and misspellings
✅ Shows location clearly at top of results
✅ 12-hour format (AM/PM)
✅ Uses ISNA calculation method (UK standard)

## Examples
```bash
python uk_prayer_times.py
# Auto-detects and shows times

python uk_prayer_times.py London
# Shows times for London

python uk_prayer_times.py Woolwich
# Shows times for Woolwich

python uk_prayer_times.py "Tower Hamlets"
# Shows times for Tower Hamlets (multi-word works!)
```

## Data Sources

- **Prayer Times:** Aladhan API (ISNA method)

## Permissions

- Internet access (to fetch location and prayer times)
- No file system access
- No personal data stored

## Output Format
```
==================================================
🕌 PRAYER TIMES - BIRMINGHAM
📅 08 Feb 2026
==================================================

Fajr:    06:02 AM
Sunrise: 07:39 AM
Dhuhr:   12:23 PM
Asr:     02:38 PM
Maghrib: 05:08 PM
Isha:    06:44 PM

==================================================
```

Location name is displayed clearly at top so you always know which location's times are shown.

## Perfect For

- UK Muslims checking daily prayer times
- Travelers wanting local times
- Anyone who wants fast, accurate salah times
- Works with any UK location - cities, towns, boroughs, neighborhoods

## Version

1.0.0 - Initial release

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "clinicode",
  "slug": "uk-prayer-times",
  "displayName": "UK Prayer Times",
  "latest": {
    "version": "1.4.4",
    "publishedAt": 1770590601270,
    "commit": "https://github.com/openclaw/skills/commit/87d4815fec4e7d6073e4a497af277101b721a1dd"
  },
  "history": [
    {
      "version": "1.4.2",
      "publishedAt": 1770582196762,
      "commit": "https://github.com/openclaw/skills/commit/4483105610858a507cb2663997be4133743c67e6"
    }
  ]
}
```

### scripts/uk_prayer_times.py

```python
#!/usr/bin/env python3
"""UK Prayer Times - Simple & Fast"""

import urllib.request
import json
import sys
from urllib.parse import quote


def get_auto_location():
    """Auto-detect from IP"""
    try:
        url = "https://ipapi.co/json/"
        req = urllib.request.Request(url, headers={'User-Agent': 'UKPrayerTimes/1.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read())
        return data['city'], data['latitude'], data['longitude']
    except:
        return None, None, None


def geocode_location(location):
    """Find any UK location"""
    try:
        url = f"https://nominatim.openstreetmap.org/search?q={quote(location)},UK&format=json&limit=1"
        req = urllib.request.Request(url, headers={'User-Agent': 'UKPrayerTimes/1.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read())

        if data:
            name = data[0]['display_name'].split(',')[0]
            return name, float(data[0]['lat']), float(data[0]['lon'])
    except:
        pass
    return None, None, None


def get_prayer_times(lat, lon):
    """Fetch prayer times"""
    try:
        url = f"https://api.aladhan.com/v1/timings?latitude={lat}&longitude={lon}&method=2"
        req = urllib.request.Request(url, headers={'User-Agent': 'UKPrayerTimes/1.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read())
        return data['data']['timings'], data['data']['date']['readable']
    except:
        return None, None


def format_12h(time_24):
    """Convert to 12-hour format"""
    h, m = map(int, time_24.split(':')[:2])
    period = 'AM' if h < 12 else 'PM'
    h = h if h <= 12 else h - 12
    h = 12 if h == 0 else h
    return f"{h:02d}:{m:02d} {period}"


def main():
    # Parse user input
    if len(sys.argv) > 1:
        location_input = ' '.join(sys.argv[1:])
        print(f"🔍 Looking up: {location_input}...")
        city, lat, lon = geocode_location(location_input)
        if not city:
            print(f"❌ Could not find '{location_input}'")
            print("💡 Try: Birmingham, London, Woolwich, Leicester, etc.")
            return
    else:
        print("📍 Auto-detecting location...")
        city, lat, lon = get_auto_location()
        if not city:
            print("❌ Could not detect location")
            print("💡 Try: python uk_prayer_times.py Birmingham")
            return

    # Get prayer times
    print(f"⏰ Fetching prayer times for {city}...\n")
    timings, date = get_prayer_times(lat, lon)

    if not timings:
        print("❌ Could not fetch prayer times")
        return

    # Display
    print("=" * 50)
    print(f"🕌 PRAYER TIMES - {city.upper()}")
    print(f"📅 {date}")
    print("=" * 50)
    print(f"\nFajr:    {format_12h(timings['Fajr'])}")
    print(f"Sunrise: {format_12h(timings['Sunrise'])}")
    print(f"Dhuhr:   {format_12h(timings['Dhuhr'])}")
    print(f"Asr:     {format_12h(timings['Asr'])}")
    print(f"Maghrib: {format_12h(timings['Maghrib'])}")
    print(f"Isha:    {format_12h(timings['Isha'])}")
    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
```

