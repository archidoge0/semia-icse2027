---
name: iqair
description: Get real-time air quality data from IQAir API for any location worldwide. Returns AQI (Air Quality Index) with visual indicators and quality levels. Use when asked about air quality, pollution levels, or AQI in specific cities/locations (e.g., "How is the air in Riga?", "Is it safe to go outside in Beijing?", "What's the air quality like?"). Also use when asked about general weather to supplement weather data with air quality information (e.g., "What's the weather in Budapest?", "How's the weather today?").
metadata:
  openclaw:
    homepage: https://github.com/atesluks/openclaw-skill-iqair
    requires:
      env: ["IQAIR_API_KEY"]
---

# IQAir Air Quality Checker

Get real-time air quality data from the IQAir API with formatted output including AQI score, emoji indicator, and quality level.

## Prerequisites

**API Key Required**: User must have a free IQAir API key stored in the `IQAIR_API_KEY` environment variable.

If the key is not set, guide the user:
1. Visit https://dashboard.iqair.com/personal/api-keys
2. Sign up/sign in and subscribe to the free Community plan
3. Copy the API key
4. Set it: `export IQAIR_API_KEY="your_key_here"`

## Quick Usage

**By city name:**
```bash
python scripts/get_aqi.py Riga Latvia
python scripts/get_aqi.py London "United Kingdom"
python scripts/get_aqi.py Budapest Hungary
```

**By coordinates (most reliable):**
```bash
python scripts/get_aqi.py --lat 56.9496 --lon 24.1052
```

**Nearest city (based on IP):**
```bash
python scripts/get_aqi.py --nearest
```

## How to Respond to User Queries

When a user asks about air quality:

1. **Determine the location** - Extract city/country from their query
2. **Run the script** - Use `scripts/get_aqi.py` with appropriate arguments
3. **Return formatted output** - The script provides emoji, AQI value, level, and location

**Example interaction:**

User: "How good is air in Riga?"

Response process:
- Location: Riga, Latvia
- Run: `python scripts/get_aqi.py Riga Latvia`
- Output: `🟢 19 - Good\nRiga, Latvia`
- Reply: "Air quality in Riga is currently excellent! 🟢 19 (Good)"

## Handling Location Names

**City/country names**:
- Use exact names as they appear in IQAir's database
- Capital cities: Often the state/province matches the city name
- If city lookup fails, try coordinates instead

**Common location patterns**:
- Riga, Latvia → `Riga Latvia` (state defaults to city)
- London, UK → `London "United Kingdom"` (quote if spaces)
- New York, USA → `"New York" "United States" "New York"` (city, country, state)

**When in doubt**: Use coordinate-based lookup with `--lat` and `--lon` (more reliable).

## Output Format

The script returns a concise, formatted string:
```
🟢 45 - Good
Riga, Latvia
```

Customize your response based on the AQI level:
- **0-50 (🟢 Good)**: "Excellent", "Perfect for outdoor activities"
- **51-100 (🟡 Moderate)**: "Acceptable", "Sensitive people should limit prolonged outdoor exertion"
- **101-150 (🟠 USG)**: "Unhealthy for sensitive groups", "Children and people with respiratory issues should reduce outdoor exertion"
- **151-200 (🔴 Unhealthy)**: "Everyone may experience health effects", "Reduce outdoor activities"
- **201-300 (🟣 Very Unhealthy)**: "Health alert", "Avoid outdoor activities"
- **301+ (🟤 Hazardous)**: "Emergency conditions", "Stay indoors"

## Technical Details

For API specifications, endpoints, and error handling, see `references/api.md`.

## Rate Limits

Free Community plan limits:
- 5 calls/minute
- 500 calls/day
- 10,000 calls/month

Avoid making repeated calls for the same location within short time periods.

## [Additional Markdown]

### references/api.md

# IQAir API Reference

## API Key Setup

Users must get a free API key from IQAir:
1. Visit https://dashboard.iqair.com/personal/api-keys
2. Sign up or sign in
3. Subscribe to the free Community plan
4. Copy the API key

Store the key as an environment variable: `IQAIR_API_KEY`

## Endpoints

### Get City Air Quality (Nearest)

Finds the nearest city based on IP geolocation:

```bash
curl "https://api.airvisual.com/v2/nearest_city?key=YOUR_API_KEY"
```

### Get City Air Quality (By Name)

Get air quality for a specific city:

```bash
curl "https://api.airvisual.com/v2/city?city=Riga&state=Riga&country=Latvia&key=YOUR_API_KEY"
```

**Note**: City, state, and country names are case-sensitive and must match IQAir's database exactly.

### Get City Air Quality (By Coordinates)

Get air quality by GPS coordinates (most flexible):

```bash
curl "https://api.airvisual.com/v2/nearest_city?lat=56.9496&lon=24.1052&key=YOUR_API_KEY"
```

## Response Format

All endpoints return similar JSON:

```json
{
  "status": "success",
  "data": {
    "city": "Riga",
    "state": "Riga",
    "country": "Latvia",
    "location": {
      "type": "Point",
      "coordinates": [24.1052, 56.9496]
    },
    "current": {
      "pollution": {
        "ts": "2026-02-16T22:00:00.000Z",
        "aqius": 45,
        "mainus": "p2",
        "aqicn": 15,
        "maincn": "p2"
      },
      "weather": {
        "ts": "2026-02-16T22:00:00.000Z",
        "tp": -5,
        "pr": 1015,
        "hu": 85,
        "ws": 3.6,
        "wd": 270,
        "ic": "03n"
      }
    }
  }
}
```

### Key Fields

- `aqius`: US AQI (Air Quality Index) value
- `aqicn`: China AQI value
- `mainus`/`maincn`: Main pollutant (p2=PM2.5, p1=PM10, o3=Ozone, etc.)

## AQI Levels & Interpretation

| AQI Range | Level | Color | Emoji |
|-----------|-------|-------|-------|
| 0-50 | Good | Green | 🟢 |
| 51-100 | Moderate | Yellow | 🟡 |
| 101-150 | Unhealthy for Sensitive Groups | Orange | 🟠 |
| 151-200 | Unhealthy | Red | 🔴 |
| 201-300 | Very Unhealthy | Purple | 🟣 |
| 301+ | Hazardous | Maroon | 🟤 |

## Rate Limits (Community Plan)

- 5 calls per minute
- 500 calls per day
- 10,000 calls per month

## Error Handling

Common errors:

- `401`: Invalid API key
- `404`: City/location not found
- `429`: Rate limit exceeded
- `500`: Server error

Always check `status` field in response:
- `"success"`: Data retrieved successfully
- `"fail"`: Error occurred (check error message)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "atesluks",
  "slug": "iqair",
  "displayName": "IQAir Air Quality",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771295895405,
    "commit": "https://github.com/openclaw/skills/commit/bb6eb44d0349fd1ca9e1add168e3f78c6b9cfc95"
  },
  "history": []
}
```

### scripts/get_aqi.py

```python
#!/usr/bin/env python3
"""
Fetch air quality data from IQAir API and format it nicely.

Usage:
    python get_aqi.py Riga Latvia
    python get_aqi.py --lat 56.9496 --lon 24.1052
    python get_aqi.py --nearest

Requires IQAIR_API_KEY environment variable.
"""

import os
import sys
import json
import urllib.request
import urllib.parse
import urllib.error


def get_emoji_and_level(aqi):
    """Convert AQI value to emoji and level description."""
    if aqi <= 50:
        return "🟢", "Good"
    elif aqi <= 100:
        return "🟡", "Moderate"
    elif aqi <= 150:
        return "🟠", "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "🔴", "Unhealthy"
    elif aqi <= 300:
        return "🟣", "Very Unhealthy"
    else:
        return "🟤", "Hazardous"


def fetch_aqi(endpoint, params):
    """Fetch data from IQAir API."""
    api_key = os.getenv("IQAIR_API_KEY")
    if not api_key:
        print("Error: IQAIR_API_KEY environment variable not set", file=sys.stderr)
        print("Get your free key from: https://dashboard.iqair.com/personal/api-keys", file=sys.stderr)
        sys.exit(1)
    
    params["key"] = api_key
    url = f"https://api.airvisual.com/v2/{endpoint}?{urllib.parse.urlencode(params)}"
    
    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            
            if data.get("status") != "success":
                print(f"Error: {data.get('data', {}).get('message', 'Unknown error')}", file=sys.stderr)
                sys.exit(1)
            
            return data["data"]
    
    except urllib.error.HTTPError as e:
        if e.code == 401:
            print("Error: Invalid API key", file=sys.stderr)
        elif e.code == 404:
            print("Error: Location not found", file=sys.stderr)
        elif e.code == 429:
            print("Error: Rate limit exceeded", file=sys.stderr)
        else:
            print(f"Error: HTTP {e.code} - {e.reason}", file=sys.stderr)
        sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def format_output(data):
    """Format air quality data into a readable string."""
    city = data.get("city", "Unknown")
    state = data.get("state", "")
    country = data.get("country", "")
    
    pollution = data.get("current", {}).get("pollution", {})
    aqi = pollution.get("aqius", 0)
    
    emoji, level = get_emoji_and_level(aqi)
    
    location = f"{city}"
    if state and state != city:
        location += f", {state}"
    if country:
        location += f", {country}"
    
    return f"{emoji} {aqi} - {level}\n{location}"


def main():
    args = sys.argv[1:]
    
    if not args or args[0] in ["-h", "--help"]:
        print(__doc__)
        sys.exit(0)
    
    # Check for coordinate-based query
    if "--lat" in args and "--lon" in args:
        lat_idx = args.index("--lat")
        lon_idx = args.index("--lon")
        
        if lat_idx + 1 >= len(args) or lon_idx + 1 >= len(args):
            print("Error: --lat and --lon require values", file=sys.stderr)
            sys.exit(1)
        
        lat = args[lat_idx + 1]
        lon = args[lon_idx + 1]
        
        data = fetch_aqi("nearest_city", {"lat": lat, "lon": lon})
        print(format_output(data))
        return
    
    # Check for nearest city query
    if args[0] == "--nearest":
        data = fetch_aqi("nearest_city", {})
        print(format_output(data))
        return
    
    # City-based query
    if len(args) < 2:
        print("Error: Provide city and country (and optionally state)", file=sys.stderr)
        print("Usage: python get_aqi.py <city> <country> [state]", file=sys.stderr)
        sys.exit(1)
    
    city = args[0]
    country = args[1]
    state = args[2] if len(args) > 2 else city  # Default state to city name
    
    data = fetch_aqi("city", {"city": city, "state": state, "country": country})
    print(format_output(data))


if __name__ == "__main__":
    main()
```

