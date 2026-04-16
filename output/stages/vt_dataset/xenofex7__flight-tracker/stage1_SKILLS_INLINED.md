---
name: flight-tracker
description: Flight tracking and scheduling. Track live flights in real-time by region, callsign, or airport using OpenSky Network. Search flight schedules between airports. Use for queries like "What flights are over Switzerland?" or "When do flights from Hamburg arrive in Zurich?" or "Track flight SWR123".
homepage: https://openskynetwork.github.io/opensky-api/
---

# Flight Tracker

Track flights in real-time and search flight schedules between airports.

## Quick Commands

### Live Flight Tracking

#### Flights over a region (bounding box)
```bash
# Switzerland (lat_min, lat_max, lon_min, lon_max)
curl -s "https://opensky-network.org/api/states/all?lamin=45.8&lomin=5.9&lamax=47.8&lomax=10.5" | \
  jq -r '.states[] | "\(.[1]) - \(.[2]) | Alt: \(.[7])m | Speed: \(.[9])m/s | From: \(.[5])"'
```

### Track specific flight by callsign
```bash
curl -s "https://opensky-network.org/api/states/all?icao24=<aircraft-icao>" | jq .
```

#### Get live flight info
```bash
# Use helper script
python3 scripts/track.py --region switzerland
python3 scripts/track.py --callsign SWR123
python3 scripts/track.py --airport LSZH
```

### Flight Schedules

Search for scheduled flights between airports:

```bash
# Basic usage (shows search links)
python3 scripts/schedule.py HAM ZRH

# With specific date
python3 scripts/schedule.py --from HAM --to ZRH --date 2026-01-15

# With API key (optional, for detailed results)
export AVIATIONSTACK_API_KEY='your_key_here'
python3 scripts/schedule.py HAM ZRH
```

**Without API key:** Shows helpful search links (Google Flights, FlightRadar24, airline websites)

**With API key:** Fetches live schedule data with departure/arrival times, terminals, gates, and status

Free API key available at [aviationstack.com](https://aviationstack.com) (100 requests/month)

## Regions

Pre-defined regions in the script:

- **switzerland**: Swiss airspace
- **europe**: European airspace (rough bounds)
- **zurich**: Area around Zurich
- **geneva**: Area around Geneva

## API Endpoints

### All states
```bash
GET https://opensky-network.org/api/states/all
```

Optional parameters:
- `lamin`, `lomin`, `lamax`, `lomax`: Bounding box
- `icao24`: Specific aircraft (hex code)
- `time`: Unix timestamp (0 = now)

### Response Format

Each flight state contains:
```
[0]  icao24      - Aircraft ICAO24 address (hex)
[1]  callsign    - Flight callsign (e.g., "SWR123")
[2]  origin_country - Country name
[5]  origin      - Origin airport (if available)
[7]  baro_altitude - Altitude in meters
[9]  velocity    - Speed in m/s
[10] heading     - Direction in degrees
[11] vertical_rate - Climb/descent rate in m/s
```

## Airport Codes

### ICAO (for live tracking)
- **LSZH** - Zurich
- **LSGG** - Geneva
- **LSZB** - Bern
- **LSZA** - Lugano
- **LFSB** - Basel-Mulhouse (EuroAirport)

### IATA (for schedules)
- **ZRH** - Zurich
- **GVA** - Geneva
- **BSL** - Basel
- **BRN** - Bern
- **LUG** - Lugano
- **HAM** - Hamburg
- **FRA** - Frankfurt
- **MUC** - Munich
- **BER** - Berlin
- **LHR** - London Heathrow
- **CDG** - Paris CDG
- **AMS** - Amsterdam

## Notes

### Live Tracking (OpenSky Network)
- Free API with rate limits (anonymous: 400/day)
- Real-time data from ADS-B receivers worldwide
- No API key required
- Data updated every 10 seconds
- Create account for higher limits and historical data

### Flight Schedules (AviationStack)
- Optional API key for detailed schedule data
- Free tier: 100 requests/month
- Without API: provides search links to Google Flights, FlightRadar24, etc.
- Supports date-specific queries

## [Inlined Source Files]

### .clawdhub/origin.json

```json
{
  "version": 1,
  "registry": "https://clawdhub.com",
  "slug": "flight-tracker",
  "installedVersion": "1.0.0",
  "installedAt": 1768456543392
}
```

### _meta.json

```json
{
  "owner": "xenofex7",
  "slug": "flight-tracker",
  "displayName": "A simple Flight Tracker",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1768459980403,
    "commit": "https://github.com/clawdbot/skills/commit/c1c444dd255de68a747dd89bde98fbd264f96d8f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768420470253,
      "commit": "https://github.com/clawdbot/skills/commit/38c2931a7e6aee672d8a513d7c1c115a729feea5"
    }
  ]
}
```

### scripts/schedule.py

```python
#!/usr/bin/env python3
"""
Flight schedule checker - find scheduled flights between airports
Usage: 
    python3 schedule.py HAM ZRH
    python3 schedule.py --from HAM --to ZRH --date 2026-01-15
"""
import sys
import json
import urllib.request
import urllib.parse
from datetime import datetime, timedelta

# Airport codes mapping (IATA)
AIRPORTS = {
    'ZRH': 'Zurich',
    'HAM': 'Hamburg',
    'GVA': 'Geneva',
    'BSL': 'Basel',
    'BRN': 'Bern',
    'LUG': 'Lugano',
    'FRA': 'Frankfurt',
    'MUC': 'Munich',
    'BER': 'Berlin',
    'LHR': 'London Heathrow',
    'CDG': 'Paris CDG',
    'AMS': 'Amsterdam',
    'VIE': 'Vienna',
    'FCO': 'Rome',
    'BCN': 'Barcelona',
    'MAD': 'Madrid',
}

def format_time(time_str):
    """Format time from ISO or other formats"""
    try:
        if 'T' in time_str:
            dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
            return dt.strftime('%H:%M')
        return time_str
    except:
        return time_str

def get_aviationstack_schedule(origin, dest, api_key, date=None):
    """Query AviationStack API for flight schedules (requires API key)"""
    base_url = "http://api.aviationstack.com/v1/flights"
    
    params = {
        'access_key': api_key,
        'dep_iata': origin,
        'arr_iata': dest,
    }
    
    if date:
        params['flight_date'] = date
    
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read())
            return data
    except Exception as e:
        print(f"API Error: {e}", file=sys.stderr)
        return None

def print_aviationstack_results(data, origin, dest):
    """Print AviationStack flight results"""
    if not data or 'data' not in data:
        print("No flight data available.")
        return
    
    flights = data['data']
    
    if not flights:
        print(f"No scheduled flights found from {origin} to {dest}.")
        return
    
    origin_name = AIRPORTS.get(origin, origin)
    dest_name = AIRPORTS.get(dest, dest)
    
    print(f"\n✈️  Flight Schedule: {origin_name} ({origin}) → {dest_name} ({dest})")
    print(f"📊 Found {len(flights)} flight(s)\n")
    print("=" * 100)
    
    for flight in flights:
        flight_number = flight.get('flight', {}).get('number', 'N/A')
        airline = flight.get('airline', {}).get('name', 'Unknown')
        
        dep_time = flight.get('departure', {}).get('scheduled', 'N/A')
        arr_time = flight.get('arrival', {}).get('scheduled', 'N/A')
        
        dep_terminal = flight.get('departure', {}).get('terminal', '')
        dep_gate = flight.get('departure', {}).get('gate', '')
        arr_terminal = flight.get('arrival', {}).get('terminal', '')
        
        status = flight.get('flight_status', 'scheduled')
        
        print(f"\n{airline} {flight_number}")
        print(f"  Departure: {format_time(dep_time)}", end='')
        if dep_terminal:
            print(f" (Terminal {dep_terminal}", end='')
            if dep_gate:
                print(f", Gate {dep_gate}", end='')
            print(")", end='')
        print()
        
        print(f"  Arrival:   {format_time(arr_time)}", end='')
        if arr_terminal:
            print(f" (Terminal {arr_terminal})", end='')
        print()
        
        print(f"  Status:    {status.title()}")
    
    print("\n" + "=" * 100)

def show_manual_options(origin, dest, date=None):
    """Show manual search options when no API key available"""
    origin_name = AIRPORTS.get(origin, origin)
    dest_name = AIRPORTS.get(dest, dest)
    
    today = datetime.now().strftime('%Y-%m-%d') if not date else date
    
    print(f"\n✈️  Flight Schedule Search: {origin_name} ({origin}) → {dest_name} ({dest})")
    print(f"📅 Date: {today}\n")
    print("=" * 100)
    print("\n⚠️  No API key configured. Use these resources:\n")
    
    # Google Flights URL
    google_url = f"https://www.google.com/travel/flights?q=Flights%20from%20{origin}%20to%20{dest}%20on%20{today}"
    print(f"🔍 Google Flights:")
    print(f"   {google_url}\n")
    
    # FlightRadar24 route
    fr24_url = f"https://www.flightradar24.com/data/flights/{origin.lower()}-{dest.lower()}"
    print(f"📡 FlightRadar24:")
    print(f"   {fr24_url}\n")
    
    # Airline websites
    print(f"🏢 Check airline websites:")
    if origin == 'HAM' and dest == 'ZRH':
        print(f"   • SWISS: https://www.swiss.com")
        print(f"   • Lufthansa: https://www.lufthansa.com")
        print(f"   • Eurowings: https://www.eurowings.com")
    else:
        print(f"   • Search for direct carriers between {origin} and {dest}")
    
    print("\n" + "=" * 100)
    print("\n💡 Tip: Get a free API key at https://aviationstack.com (100 requests/month)")
    print("   Then set: export AVIATIONSTACK_API_KEY='your_key_here'\n")

def main():
    import argparse
    import os
    
    parser = argparse.ArgumentParser(description='Check flight schedules between airports')
    parser.add_argument('origin', nargs='?', help='Origin airport (IATA code, e.g., HAM)')
    parser.add_argument('destination', nargs='?', help='Destination airport (IATA code, e.g., ZRH)')
    parser.add_argument('--from', dest='from_airport', help='Origin airport (alternative)')
    parser.add_argument('--to', dest='to_airport', help='Destination airport (alternative)')
    parser.add_argument('--date', help='Flight date (YYYY-MM-DD)')
    
    args = parser.parse_args()
    
    # Determine origin and destination
    origin = (args.origin or args.from_airport or '').upper()
    dest = (args.destination or args.to_airport or '').upper()
    
    if not origin or not dest:
        print("Usage: python3 schedule.py HAM ZRH")
        print("       python3 schedule.py --from HAM --to ZRH --date 2026-01-15")
        print(f"\nCommon airports: {', '.join(sorted(AIRPORTS.keys()))}")
        sys.exit(1)
    
    # Check for API key
    api_key = os.environ.get('AVIATIONSTACK_API_KEY')
    
    if api_key:
        # Use API
        data = get_aviationstack_schedule(origin, dest, api_key, args.date)
        print_aviationstack_results(data, origin, dest)
    else:
        # Show manual options
        show_manual_options(origin, dest, args.date)

if __name__ == '__main__':
    main()
```

### scripts/track.py

```python
#!/usr/bin/env python3
"""
Simple flight tracker using OpenSky Network API
Usage: 
    python3 track.py --region switzerland
    python3 track.py --callsign SWR123
    python3 track.py --icao <aircraft-code>
"""
import sys
import json
import urllib.request
import urllib.parse
from datetime import datetime

# Pre-defined regions (lat_min, lon_min, lat_max, lon_max)
REGIONS = {
    'switzerland': (45.8, 5.9, 47.8, 10.5),
    'zurich': (47.3, 8.4, 47.5, 8.7),
    'geneva': (46.1, 6.0, 46.3, 6.3),
    'europe': (35.0, -10.0, 70.0, 40.0),
}

def format_altitude(alt_meters):
    """Convert meters to feet and format"""
    if alt_meters is None:
        return "N/A"
    feet = int(alt_meters * 3.28084)
    return f"{feet:,} ft ({int(alt_meters)}m)"

def format_speed(speed_ms):
    """Convert m/s to km/h and knots"""
    if speed_ms is None:
        return "N/A"
    kmh = int(speed_ms * 3.6)
    knots = int(speed_ms * 1.94384)
    return f"{kmh} km/h ({knots} kts)"

def format_heading(heading):
    """Format heading with cardinal direction"""
    if heading is None:
        return "N/A"
    
    directions = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']
    idx = int((heading + 22.5) / 45) % 8
    return f"{int(heading)}° {directions[idx]}"

def get_flights(region=None, callsign=None, icao24=None):
    """Query OpenSky Network API"""
    base_url = "https://opensky-network.org/api/states/all"
    params = {}
    
    if region and region in REGIONS:
        lamin, lomin, lamax, lomax = REGIONS[region]
        params = {
            'lamin': lamin,
            'lomin': lomin,
            'lamax': lamax,
            'lomax': lomax
        }
    elif icao24:
        params['icao24'] = icao24
    
    url = f"{base_url}?{urllib.parse.urlencode(params)}" if params else base_url
    
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read())
            return data
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

def print_flights(data, callsign_filter=None):
    """Print flight data in readable format"""
    states = data.get('states', [])
    
    if not states:
        print("No flights found.")
        return
    
    # Filter by callsign if specified
    if callsign_filter:
        states = [s for s in states if s[1] and callsign_filter.upper() in s[1].strip().upper()]
    
    if not states:
        print(f"No flights matching callsign '{callsign_filter}' found.")
        return
    
    timestamp = data.get('time', 0)
    dt = datetime.fromtimestamp(timestamp)
    
    print(f"\n✈️  Flight Tracker - {dt.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"📊 Found {len(states)} flight(s)\n")
    print("=" * 100)
    
    for state in states:
        icao24 = state[0]
        callsign = (state[1] or 'N/A').strip()
        country = state[2] or 'Unknown'
        altitude = format_altitude(state[7])
        velocity = format_speed(state[9])
        heading = format_heading(state[10])
        vertical_rate = state[11]
        on_ground = state[8]
        
        # Climb/descent indicator
        climb = ""
        if vertical_rate:
            if vertical_rate > 0.5:
                climb = "↗️ Climbing"
            elif vertical_rate < -0.5:
                climb = "↘️ Descending"
            else:
                climb = "→ Level"
        
        status = "🛬 On Ground" if on_ground else "✈️  In Flight"
        
        print(f"\n{callsign:12} | {country:20} | {status}")
        print(f"  ICAO24:    {icao24}")
        print(f"  Altitude:  {altitude}")
        print(f"  Speed:     {velocity}")
        print(f"  Heading:   {heading}")
        if climb:
            print(f"  Status:    {climb}")
    
    print("\n" + "=" * 100)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Track flights using OpenSky Network')
    parser.add_argument('--region', choices=list(REGIONS.keys()), 
                       help='Track flights in a region')
    parser.add_argument('--callsign', help='Filter by callsign (e.g., SWR123)')
    parser.add_argument('--icao', help='Track specific aircraft by ICAO24 code')
    
    args = parser.parse_args()
    
    if not any([args.region, args.callsign, args.icao]):
        print("Usage: python3 track.py --region switzerland")
        print("       python3 track.py --callsign SWR123")
        print("       python3 track.py --icao <icao24-code>")
        print(f"\nAvailable regions: {', '.join(REGIONS.keys())}")
        sys.exit(1)
    
    # Get flight data
    data = get_flights(
        region=args.region,
        icao24=args.icao
    )
    
    # Print results
    print_flights(data, callsign_filter=args.callsign)

if __name__ == '__main__':
    main()
```

