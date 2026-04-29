---
name: bmkg-monitor
description: Monitoring earthquake data in Indonesia using BMKG official data. Use when the user asks for the latest earthquake, felt earthquakes, or information about a specific seismic event in Indonesia.
---

# BMKG Monitor

Monitor and analyze seismic activity in Indonesia using real-time data from the Badan Meteorologi, Klimatologi, dan Geofisika (BMKG).

## Quick Start

Run the monitor script to fetch the latest data:

```bash
# Get the latest significant earthquake (M5.0+)
python3 scripts/get_gempa.py latest

# Get list of earthquakes felt by people (including smaller ones)
python3 scripts/get_gempa.py felt

# Get recent history of M5.0+ earthquakes
python3 scripts/get_gempa.py recent

# Get detailed Moment Tensor and Phase history
python3 scripts/get_gempa.py detail <EVENT_ID>
```

## Workflows

### 1. Checking for Recent Shaking
If a user reports feeling a tremor or asks "Was there a quake?", run `get_gempa.py felt` first. This list includes smaller, shallow quakes that people actually feel.

### 2. Deep Analysis
When a significant quake occurs, use [references/seismology.md](references/seismology.md) to explain:
- The meaning of the Magnitude.
- The intensity levels (MMI scale) reported.
- Potential impact based on depth and location.

### 3. Coordinating with News
If the user provides a "Moment Tensor" or "Beach Ball" diagram (usually from a detailed BMKG report), refer to the "Moment Tensor" section in `references/seismology.md` to identify if the quake was Strike-Slip, Normal, or Thrust.

## References
- [seismology.md](references/seismology.md) - Magnitude, MMI scale, and fault types.

## [Additional Markdown]

### references/seismology.md

# Seismology Reference

## Magnitude (Mw/M)
- **< 3.0:** Micro - Rarely felt.
- **3.0 - 3.9:** Minor - Felt by some, no damage.
- **4.0 - 4.9:** Light - Felt by most, shaking of indoor items.
- **5.0 - 5.9:** Moderate - Can cause damage to poorly constructed buildings.
- **6.0 - 6.9:** Strong - Destructive in populated areas.
- **7.0+:** Major/Great - Severe damage, possible tsunami.

## MMI Scale (Modified Mercalli Intensity)
- **I:** Not felt.
- **II:** Felt by persons at rest.
- **III:** Felt indoors, like a vibration of a passing truck.
- **IV:** Windows and doors rattle.
- **V:** Felt by nearly everyone; many awakened.
- **VI:** Felt by all; many frightened. Damage slight.

## Moment Tensor & Beach Ball
- **Strike-Slip (Geser):** Horizontal movement. Result of horizontal pressure.
- **Normal (Turun):** Vertical movement, blocks move apart.
- **Thrust/Reverse (Naik):** Vertical movement, blocks move toward each other (common in subduction zones).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bluemeda",
  "slug": "bmkg-monitor",
  "displayName": "BMKG Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769504729794,
    "commit": "https://github.com/clawdbot/skills/commit/df2a7befd2f51e42682817dbc9c3532b5d8b09e8"
  },
  "history": []
}
```

### scripts/get_gempa.py

```python
#!/usr/bin/env python3
import requests
import sys
import json

BASE_URL = "https://data.bmkg.go.id/DataMKG/TEWS/"

def fetch_data(endpoint):
    try:
        response = requests.get(BASE_URL + endpoint, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

def format_gempa(g):
    return (f"Time: {g.get('Tanggal')} {g.get('Jam')}\n"
            f"Magnitude: {g.get('Magnitude')}\n"
            f"Depth: {g.get('Kedalaman')}\n"
            f"Location: {g.get('Wilayah')}\n"
            f"Coords: {g.get('Coordinates')}\n"
            f"Potensi: {g.get('Potensi', 'N/A')}\n"
            f"Felt: {g.get('Dirasakan', 'N/A')}")

def fetch_raw(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "latest"
    
    if mode == "latest":
        data = fetch_data("autogempa.json")
        if "error" in data:
            print(f"Error: {data['error']}")
            return
        g = data.get("Infogempa", {}).get("gempa", {})
        print("--- LATEST SIGNIFICANT EARTHQUAKE (M5.0+) ---")
        print(format_gempa(g))
        
        # Link logic for additional details
        dt = g.get("DateTime", "")
        if dt:
            print("\n[TIP] Check detailed static reports if available:")
            print("- History: https://static.bmkg.go.id/history.<EVENT_ID>.txt")
            print("- Moment Tensor: https://static.bmkg.go.id/mt.<EVENT_ID>.txt")

    elif mode == "detail":
        if len(sys.argv) < 3:
            print("Usage: get_gempa.py detail <EVENT_ID>")
            return
        eid = sys.argv[2]
        history = fetch_raw(f"https://static.bmkg.go.id/history.{eid}.txt")
        mt = fetch_raw(f"https://static.bmkg.go.id/mt.{eid}.txt")
        
        print(f"--- DETAILED DATA FOR EVENT: {eid} ---")
        print("\n[MOMENT TENSOR]")
        print(mt)
        print("\n[HISTORY/PHASES]")
        print(history)

    elif mode == "felt":
        data = fetch_data("gempadirasakan.json")
        if "error" in data:
            print(f"Error: {data['error']}")
            return
        list_g = data.get("Infogempa", {}).get("gempa", [])
        print("--- LATEST FELT EARTHQUAKES ---")
        for g in list_g[:5]:  # Show top 5
            print(format_gempa(g))
            print("-" * 20)
            
    elif mode == "recent":
        data = fetch_data("gempaterkini.json")
        if "error" in data:
            print(f"Error: {data['error']}")
            return
        list_g = data.get("Infogempa", {}).get("gempa", [])
        print("--- RECENT EARTHQUAKES (M5.0+) ---")
        for g in list_g[:5]:
            print(format_gempa(g))
            print("-" * 20)
    else:
        print("Usage: get_gempa.py [latest|felt|recent|detail]")

if __name__ == "__main__":
    main()
```

