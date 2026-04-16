---
name: flight-tracker
version: 1.0.0
description: Track flights in real-time with detailed status, gate info, delays, and live position. Use when user asks to track a flight, check flight status, look up flight information by flight number (e.g., "track AA100", "what's the status of United 2402", "check my flight BA123"), or wants to display flight data in a formatted view similar to Flighty app.
---

# Flight Tracker

Track any flight worldwide using AviationStack API and display in a clean, Flighty-style format.

## Quick Start

Track a flight by its IATA code:

```bash
scripts/track_flight.py AA100
scripts/track_flight.py UA2402
scripts/track_flight.py BA123
```

## First-Time Setup

Before using this skill, you need an API key (one-time setup):

1. **Get a free API key** at https://aviationstack.com/signup/free (100 requests/month)
2. **Set environment variable:**
   ```bash
   export AVIATIONSTACK_API_KEY='your-key-here'
   ```
3. **Install dependencies:**
   ```bash
   pip3 install requests
   ```

For detailed setup instructions, see [api-setup.md](references/api-setup.md).

## Output Format

The skill displays flight information in a clean, readable format with:

- ✈️ Airline and flight number
- 🛩️ Aircraft type and registration
- 🛫 Departure airport, terminal, gate, times
- 🛬 Arrival airport, terminal, gate, times
- 📊 Flight status with visual indicators
- ⏱️ Delay calculations (if applicable)
- 🌐 Live position, altitude, speed (when airborne)

Status indicators:
- 🟢 Active/Airborne/En-route
- ✅ Landed/Arrived
- 🟡 Scheduled
- 🟠 Delayed
- 🔴 Cancelled

## Advanced Usage

**Get raw JSON data:**
```bash
scripts/track_flight.py AA100 --json
```

**Check help:**
```bash
scripts/track_flight.py --help
```

## Workflow

When a user asks to track a flight:

1. Extract the flight number from the request
2. Run the tracking script with the flight number
3. Present the formatted output to the user
4. If data is needed for further processing, use `--json` flag

## Flight Number Formats

Accept IATA flight codes:
- AA100 (American Airlines)
- UA2402 (United)
- BA123 (British Airways)
- DL456 (Delta)

The script automatically converts to uppercase and handles the lookup.

## Error Handling

The script handles common errors:
- Missing API key → Shows setup instructions
- Flight not found → Suggests verification
- API errors → Displays error message
- Rate limit exceeded → Indicates limit reached

## API Limits

Free tier: 100 requests/month. Track usage to stay within limits. For heavy usage, consider upgrading or alternative APIs (see references/api-setup.md).

## Notes

- Uses AviationStack free tier (no HTTPS on free plan)
- Real-time data updated frequently
- Historical flight data available
- Worldwide coverage (250+ countries, 13,000+ airlines)

## [Additional Markdown]

### references/api-setup.md

# AviationStack API Setup

## Getting Started

AviationStack provides a free tier with 100 API requests per month, which is perfect for occasional flight tracking.

### 1. Get Your Free API Key

1. Visit: https://aviationstack.com/signup/free
2. Sign up for a free account
3. Get your API access key from the dashboard

### 2. Set Up Environment Variable

Add your API key to your environment:

```bash
export AVIATIONSTACK_API_KEY='your-api-key-here'
```

To make it permanent, add this line to your shell profile:

**Bash/Zsh:**
```bash
echo "export AVIATIONSTACK_API_KEY='your-api-key-here'" >> ~/.zshrc
source ~/.zshrc
```

**Fish:**
```fish
set -Ux AVIATIONSTACK_API_KEY 'your-api-key-here'
```

### 3. Install Python Dependencies

The script requires the `requests` library:

```bash
pip3 install requests
```

## API Limits

**Free Tier:**
- 100 requests/month
- Real-time flight data
- Historical flights
- Airport/airline lookup
- HTTP only (no HTTPS)

**Paid Tiers:** (Starting at $49.99/month)
- Up to 500,000 requests/month
- HTTPS support
- Priority support
- Historical data access

## Supported Flight Number Formats

The API accepts IATA flight codes:
- `AA100` - American Airlines 100
- `UA2402` - United 2402
- `BA123` - British Airways 123
- `DL456` - Delta 456

## API Response Data

The API returns comprehensive flight information:

- **Flight Status**: Scheduled, Active, Landed, Cancelled, Delayed
- **Departure Data**: Airport, terminal, gate, scheduled/estimated/actual times
- **Arrival Data**: Airport, terminal, gate, scheduled/estimated/actual times
- **Live Tracking**: Current position (lat/lon), altitude, speed
- **Aircraft Info**: Registration, type (IATA/ICAO codes)
- **Airline Info**: Name, IATA/ICAO codes

## Alternative APIs

If you need more requests or different features, consider:

- **FlightAware AeroAPI**: Enterprise-grade, excellent historical data
- **OpenSky Network**: Free, open-source, community-driven
- **AeroDataBox**: Good pricing, comprehensive data
- **Flightradar24 API**: Real-time tracking, visual data

## Troubleshooting

**Error: "AVIATIONSTACK_API_KEY environment variable not set"**
- Make sure you've exported the environment variable
- Restart your terminal after adding to shell profile

**Error: "No flight found with that number"**
- Verify the flight number is correct (use IATA code)
- Some flights may not be in the system yet (check scheduled flights)
- Try searching on aviationstack.com first to confirm the flight exists

**API Rate Limit Exceeded:**
- Free tier allows 100 requests/month
- Track your usage or upgrade to paid tier


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "copey02",
  "slug": "aviationstack-flight-tracker",
  "displayName": "Flight Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769364033237,
    "commit": "https://github.com/clawdbot/skills/commit/702e7503fa009f012629f2d348384c62c0bf985f"
  },
  "history": []
}
```

### scripts/track_flight.py

```python
#!/usr/bin/env python3
"""
Flight tracker using AviationStack API
Fetches real-time flight data and displays in Flighty-style format
"""

import argparse
import json
import os
import sys
from datetime import datetime
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: 'requests' library not installed. Install with: pip3 install requests")
    sys.exit(1)


def get_api_key() -> Optional[str]:
    """Get API key from environment variable"""
    api_key = os.environ.get('AVIATIONSTACK_API_KEY')
    if not api_key:
        print("Error: AVIATIONSTACK_API_KEY environment variable not set")
        print("Get your free API key at: https://aviationstack.com/signup/free")
        print("Then set it: export AVIATIONSTACK_API_KEY='your-key-here'")
        sys.exit(1)
    return api_key


def fetch_flight_data(flight_number: str, api_key: str) -> dict:
    """Fetch flight data from AviationStack API"""
    base_url = "http://api.aviationstack.com/v1/flights"
    
    params = {
        'access_key': api_key,
        'flight_iata': flight_number.upper()
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching flight data: {e}")
        sys.exit(1)


def format_time(time_str: Optional[str]) -> str:
    """Format ISO time string to readable format"""
    if not time_str:
        return "N/A"
    
    try:
        dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
        return dt.strftime("%I:%M %p %Z")
    except (ValueError, AttributeError):
        return time_str or "N/A"


def format_date(time_str: Optional[str]) -> str:
    """Format ISO time string to date"""
    if not time_str:
        return ""
    
    try:
        dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
        return dt.strftime("%b %d")
    except (ValueError, AttributeError):
        return ""


def get_status_emoji(status: Optional[str]) -> str:
    """Get emoji for flight status"""
    if not status:
        return "⚪"
    
    status_lower = status.lower()
    if "active" in status_lower or "airborne" in status_lower or "en-route" in status_lower:
        return "🟢"
    elif "landed" in status_lower or "arrived" in status_lower:
        return "✅"
    elif "scheduled" in status_lower:
        return "🟡"
    elif "delayed" in status_lower:
        return "🟠"
    elif "cancelled" in status_lower or "canceled" in status_lower:
        return "🔴"
    else:
        return "⚪"


def calculate_delay(scheduled: Optional[str], actual: Optional[str]) -> Optional[str]:
    """Calculate delay in minutes"""
    if not scheduled or not actual:
        return None
    
    try:
        sched_dt = datetime.fromisoformat(scheduled.replace('Z', '+00:00'))
        actual_dt = datetime.fromisoformat(actual.replace('Z', '+00:00'))
        diff = (actual_dt - sched_dt).total_seconds() / 60
        
        if diff > 5:
            return f"{int(diff)} min delay"
        elif diff < -5:
            return f"{int(abs(diff))} min early"
        else:
            return "On time"
    except (ValueError, AttributeError):
        return None


def display_flight(flight_data: dict) -> None:
    """Display flight data in Flighty-style format"""
    
    if not flight_data.get('data') or len(flight_data['data']) == 0:
        print("❌ No flight found with that number")
        return
    
    # Get first flight result
    flight = flight_data['data'][0]
    
    # Extract data
    flight_num = flight.get('flight', {})
    airline = flight.get('airline', {})
    departure = flight.get('departure', {})
    arrival = flight.get('arrival', {})
    aircraft = flight.get('aircraft', {})
    live = flight.get('live', {})
    flight_status = flight.get('flight_status', '')
    
    # Airline info
    airline_name = airline.get('name', 'Unknown Airline')
    flight_iata = flight_num.get('iata', flight_num.get('icao', 'N/A'))
    
    # Departure info
    dep_airport = departure.get('airport', 'Unknown')
    dep_iata = departure.get('iata', 'N/A')
    dep_terminal = departure.get('terminal', '')
    dep_gate = departure.get('gate', '')
    dep_scheduled = departure.get('scheduled')
    dep_estimated = departure.get('estimated')
    dep_actual = departure.get('actual')
    
    # Arrival info
    arr_airport = arrival.get('airport', 'Unknown')
    arr_iata = arrival.get('iata', 'N/A')
    arr_terminal = arrival.get('terminal', '')
    arr_gate = arrival.get('gate', '')
    arr_scheduled = arrival.get('scheduled')
    arr_estimated = arrival.get('estimated')
    arr_actual = arrival.get('actual')
    
    # Aircraft info
    aircraft_reg = aircraft.get('registration', '')
    aircraft_iata = aircraft.get('iata', '')
    aircraft_icao = aircraft.get('icao', '')
    
    # Live position
    altitude = live.get('altitude') if live else None
    speed = live.get('speed_horizontal') if live else None
    latitude = live.get('latitude') if live else None
    longitude = live.get('longitude') if live else None
    
    # Calculate delay
    dep_delay = calculate_delay(dep_scheduled, dep_actual or dep_estimated)
    arr_delay = calculate_delay(arr_scheduled, arr_actual or arr_estimated)
    
    # Status emoji
    status_emoji = get_status_emoji(flight_status)
    
    # Display in Flighty style
    print("─" * 50)
    print(f"\n✈️  **{airline_name.upper()} {flight_iata}**")
    if aircraft_iata or aircraft_icao:
        print(f"🛩️  {aircraft_icao or aircraft_iata}{' • ' + aircraft_reg if aircraft_reg else ''}")
    print()
    
    # Departure
    print("**🛫 DEPARTURE**")
    print(f"{dep_airport} ({dep_iata})")
    if dep_terminal:
        print(f"Terminal {dep_terminal}{', Gate ' + dep_gate if dep_gate else ''}")
    print(f"Scheduled: {format_time(dep_scheduled)}")
    if dep_estimated and dep_estimated != dep_scheduled:
        print(f"Estimated: {format_time(dep_estimated)}", end="")
        if dep_delay:
            print(f" ⏱️  *{dep_delay}*")
        else:
            print()
    if dep_actual:
        print(f"Actual: {format_time(dep_actual)}")
    print()
    
    # Arrival
    print("**🛬 ARRIVAL**")
    print(f"{arr_airport} ({arr_iata})")
    if arr_terminal:
        print(f"Terminal {arr_terminal}{', Gate ' + arr_gate if arr_gate else ''}")
    print(f"Scheduled: {format_time(arr_scheduled)}")
    if arr_estimated and arr_estimated != arr_scheduled:
        print(f"Estimated: {format_time(arr_estimated)}", end="")
        if arr_delay:
            print(f" ⏱️  *{arr_delay}*")
        else:
            print()
    if arr_actual:
        print(f"Actual: {format_time(arr_actual)}")
    print()
    
    # Flight status & progress
    print("**📊 FLIGHT STATUS**")
    print(f"Status: {status_emoji} **{flight_status.upper()}**")
    
    if altitude or speed:
        print()
        if altitude:
            print(f"Altitude: {int(altitude):,} ft")
        if speed:
            print(f"Speed: {int(speed)} km/h")
        if latitude and longitude:
            print(f"Position: {latitude:.4f}, {longitude:.4f}")
    
    print("\n" + "─" * 50)


def main():
    parser = argparse.ArgumentParser(
        description='Track flights in real-time using AviationStack API',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s AA100
  %(prog)s UA2402
  %(prog)s BA123 --json

Setup:
  1. Get free API key: https://aviationstack.com/signup/free
  2. Set environment: export AVIATIONSTACK_API_KEY='your-key-here'
        """
    )
    
    parser.add_argument(
        'flight_number',
        help='Flight number (e.g., AA100, UA2402)'
    )
    
    parser.add_argument(
        '--json',
        action='store_true',
        help='Output raw JSON data instead of formatted display'
    )
    
    args = parser.parse_args()
    
    # Get API key
    api_key = get_api_key()
    
    # Fetch flight data
    flight_data = fetch_flight_data(args.flight_number, api_key)
    
    # Display results
    if args.json:
        print(json.dumps(flight_data, indent=2))
    else:
        display_flight(flight_data)


if __name__ == '__main__':
    main()
```

