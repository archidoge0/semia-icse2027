---
name: maps
description: Distance, routing, and geocoding using free APIs (OSRM + Nominatim/OSM). Use when the user asks about distance between places, travel time, directions, how far something is, or needs to convert a place name to coordinates. No API key required. Requires python3 (3.6+).
metadata:
  openclaw:
    requires:
      bins: [python3]
---

# Maps

Free distance/routing (OSRM) and geocoding (Nominatim/OSM). No API keys needed.

## Geocoding (place name → coordinates)

```bash
bash scripts/geocode.sh "Times Square, New York"
```

Returns lat,lon and display name. Use this first when you have place names instead of coordinates.

## Distance & Route

```bash
bash scripts/distance.sh <origin_lat>,<origin_lon> <dest_lat>,<dest_lon> [mode]
```

Modes: `driving` (default), `foot`, `bicycle`

Examples:
```bash
# Manhattan to JFK Airport
bash scripts/distance.sh 40.7580,-73.9855 40.6413,-73.7781 driving

# Golden Gate Park to Fisherman's Wharf (walking)
bash scripts/distance.sh 37.7694,-122.4862 37.8080,-122.4177 foot
```

## Workflow

1. If user gives place names → geocode both with `geocode.sh`
2. Use returned lat,lon pairs with `distance.sh`
3. Report distance in km and duration in minutes

## Limits

- OSRM: free public demo server, no hard rate limit but be reasonable
- Nominatim: max 1 request/second (OSM policy), include User-Agent
- No live traffic data — durations are estimates based on road type/speed
- Routing is road-network only (no public transit)

## [Additional Markdown]

### README.md

# Maps Skill

Free distance, routing, and geocoding for OpenClaw — no API keys required.

## What it does

- **Geocode** place names to coordinates using [Nominatim](https://nominatim.openstreetmap.org/) (OpenStreetMap)
- **Route & distance** between two points using [OSRM](https://router.project-osrm.org/) (Open Source Routing Machine)
- Supports driving, walking, and cycling modes

## Requirements

- `python3` (3.6+)
- POSIX shell (bash)

## Usage

### Geocode a place

```bash
bash scripts/geocode.sh "Central Park, New York"
# [1] Central Park, Manhattan, New York, USA
#     lat,lon: 40.7828647,-73.9653551
#     type: park / leisure
```

### Get distance & travel time

```bash
bash scripts/distance.sh 40.7580,-73.9855 40.6413,-73.7781 driving
# Mode: driving
# Distance: 20.3 km
# Duration: 22 min
```

### Modes

| Mode | Aliases |
|------|---------|
| Driving | `driving`, `car` |
| Walking | `foot`, `walk`, `walking` |
| Cycling | `bicycle`, `bike`, `cycling` |

## How it works

- **Geocoding**: Queries Nominatim's free API (1 req/sec rate limit per OSM policy)
- **Routing**: Queries OSRM's public demo server for shortest path on the road network
- **No API keys** needed — both services are free and open

## Limitations

- No live traffic data — durations are road-type estimates
- No public transit routing
- OSRM demo server is best-effort (not for high-volume production use)
- Nominatim rate limit: 1 request per second

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adhishthite",
  "slug": "maps-osrm",
  "displayName": "OSRM Maps Skill",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771829962808,
    "commit": "https://github.com/openclaw/skills/commit/0ef892beca028a0eb472d0badaf3b9fa35aad856"
  },
  "history": []
}
```

### scripts/distance.sh

```shell
#!/bin/bash
# Distance & route lookup via OSRM (free, no API key)
# Usage: distance.sh <origin_lat>,<origin_lon> <dest_lat>,<dest_lon> [mode]
# Mode: driving (default), foot, bicycle
# Example: distance.sh 40.7580,-73.9855 40.6413,-73.7781

set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Usage: distance.sh <lat>,<lon> <lat>,<lon> [driving|foot|bicycle]"
  exit 1
fi

ORIGIN="$1"
DEST="$2"
MODE="${3:-driving}"

# Validate and route using python3 (avoids shell injection, proper input checking)
python3 -c "
import json, sys, urllib.request, re

origin = sys.argv[1]
dest = sys.argv[2]
mode = sys.argv[3]

# Validate coordinate format: lat,lon (decimal numbers)
coord_re = re.compile(r'^-?\d+(\.\d+)?,-?\d+(\.\d+)?$')
if not coord_re.match(origin):
    print(f'Invalid origin format: {origin} (expected: lat,lon)', file=sys.stderr)
    sys.exit(1)
if not coord_re.match(dest):
    print(f'Invalid destination format: {dest} (expected: lat,lon)', file=sys.stderr)
    sys.exit(1)

# Validate ranges
olat, olon = [float(x) for x in origin.split(',')]
dlat, dlon = [float(x) for x in dest.split(',')]
for name, lat, lon in [('Origin', olat, olon), ('Dest', dlat, dlon)]:
    if not (-90 <= lat <= 90):
        print(f'{name} latitude out of range: {lat}', file=sys.stderr)
        sys.exit(1)
    if not (-180 <= lon <= 180):
        print(f'{name} longitude out of range: {lon}', file=sys.stderr)
        sys.exit(1)

# Map mode to OSRM profile
profiles = {
    'driving': 'car', 'car': 'car',
    'foot': 'foot', 'walk': 'foot', 'walking': 'foot',
    'bicycle': 'bike', 'bike': 'bike', 'cycling': 'bike',
}
profile = profiles.get(mode)
if not profile:
    print(f'Unknown mode: {mode} (use driving, foot, bicycle)', file=sys.stderr)
    sys.exit(1)

# OSRM wants lon,lat
url = f'https://router.project-osrm.org/route/v1/{profile}/{olon},{olat};{dlon},{dlat}?overview=false&steps=false'

try:
    req = urllib.request.Request(url, headers={'User-Agent': 'OpenClaw-Maps-Skill/1.0'})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read())
except Exception as e:
    print(f'Request error: {e}', file=sys.stderr)
    sys.exit(1)

if data.get('code') != 'Ok':
    print(f\"OSRM error: {data.get('code', 'unknown')}\", file=sys.stderr)
    sys.exit(1)

route = data['routes'][0]
dist_km = route['distance'] / 1000
dur_min = route['duration'] / 60

print(f'Mode: {mode}')
print(f'Distance: {dist_km:.1f} km')
print(f'Duration: {dur_min:.0f} min')
print(f'Raw: {route[\"distance\"]:.0f}m / {route[\"duration\"]:.0f}s')
" "$ORIGIN" "$DEST" "$MODE"
```

### scripts/geocode.sh

```shell
#!/bin/bash
# Geocode a place name to lat,lon using Nominatim (OSM, free, no key)
# Usage: geocode.sh "Times Square, New York"
# Rate limit: 1 req/sec (Nominatim policy)

set -euo pipefail

if [ $# -lt 1 ] || [ -z "$1" ]; then
  echo "Usage: geocode.sh <place name>"
  exit 1
fi

QUERY="$1"

# URL-encode and fetch using python3 (avoids shell injection)
RESULT=$(python3 -c "
import urllib.parse, urllib.request, json, sys

query = sys.argv[1]
encoded = urllib.parse.quote(query)
url = f'https://nominatim.openstreetmap.org/search?q={encoded}&format=json&limit=3'
req = urllib.request.Request(url, headers={'User-Agent': 'OpenClaw-Maps-Skill/1.0'})

try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read())
except Exception as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)

if not data:
    print(f'No results for: {query}')
    sys.exit(1)

for i, r in enumerate(data):
    print(f\"[{i+1}] {r['display_name']}\")
    print(f\"    lat,lon: {r['lat']},{r['lon']}\")
    print(f\"    type: {r.get('type','?')} / {r.get('class','?')}\")
" "$QUERY")

echo "$RESULT"
```

