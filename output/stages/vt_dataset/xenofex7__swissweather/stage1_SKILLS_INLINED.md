---
name: swissweather
description: Get current weather and forecasts from MeteoSwiss (official Swiss weather service). Use when querying Swiss weather data, local measurements from Swiss weather stations, or Swiss-specific forecasts. Provides real-time measurements (temperature, humidity, wind, precipitation, pressure) from 100+ Swiss stations and multi-day forecasts by postal code. Ideal for Swiss locations - more accurate than generic weather services for Switzerland.
---

# SwissWeather

Get current weather measurements and forecasts from MeteoSwiss, the official Swiss Federal Office of Meteorology and Climatology.

## Why Use This

- **Official Swiss data**: Direct from MeteoSwiss government service
- **Real measurements**: 100+ automated weather stations across Switzerland
- **No API key required**: Free public data
- **Swiss-optimized**: Better coverage and accuracy for Switzerland than generic services
- **Comprehensive**: Temperature, humidity, wind, precipitation, pressure, sunshine, radiation

## Quick Start

### Current Weather by Station

Get real-time measurements from a specific Swiss weather station:

**Option 1: Shell script (no dependencies)**
```bash
scripts/current_weather_curl.sh --station RAG
```

**Option 2: Python script (requires: pip3 install requests)**
```bash
scripts/current_weather.py --station RAG
```

Example output:
```
Station: RAG
Time: 2026-01-15 11:40 UTC
Temperature (°C)........................ 8.6
Rel. humidity (%)...................... 56.3
Wind speed (km/h)...................... 6.8
Precipitation (mm)..................... 0.0
```

Popular stations:
- **RAG** - Rapperswil (Zurich region)
- **BER** - Bern
- **ZRH** - Zurich Airport
- **BAS** - Basel
- **GVE** - Geneva
- **LUG** - Lugano

### List All Stations

```bash
scripts/current_weather_curl.sh --list
# or
scripts/current_weather.py --list
```

Returns 100+ Swiss weather stations with codes and last update time.

### Forecast by Postal Code

Get multi-day weather forecast:

```bash
scripts/forecast.py 8640            # Rapperswil-Jona
scripts/forecast.py 8001 --days 7   # Zurich, 7-day forecast
```

**Note**: The forecast API may occasionally be unstable. If it fails, fall back to current weather measurements.

## Available Data

### Current Weather Measurements

Updated every 10 minutes from automated stations:

- **Temperature** (°C) - Air temperature at 2m height
- **Humidity** (%) - Relative humidity
- **Wind** - Speed (km/h), direction (°), gust peak
- **Precipitation** (mm) - Recent rainfall
- **Pressure** (hPa) - Station level, sea level
- **Sunshine** (min) - Duration of sunshine
- **Radiation** (W/m²) - Global solar radiation
- **Dew point** (°C)

### Weather Forecasts

Multi-day forecasts by Swiss postal code:

- Daily temperature (min/max)
- Weather conditions with icons
- Precipitation amount and probability
- Hourly forecasts (when available)

## Station Selection

Choose the nearest station to your location:

- **Major cities**: BER (Bern), ZRH (Zurich), BAS (Basel), GVE (Geneva), LUG (Lugano)
- **Zurich region**: KLO (Kloten), RAG (Rapperswil), TAE (Tänikon)
- **Central**: LUZ (Lucerne), ALT (Altdorf), ENG (Engelberg)
- **Mountains**: SMA (Säntis), JUN (Jungfraujoch), PIL (Pilatus)

**Tip**: Avoid mountain stations for valley locations due to altitude differences.

See `references/api_info.md` for complete station list and details.

## JSON Output

All scripts support `--json` flag for programmatic use:

```bash
scripts/current_weather.py --station RAG --json
scripts/forecast.py 8640 --json
```

## Advanced Usage

### Multiple Stations

Show all current measurements:

```bash
scripts/current_weather.py --all
```

### Find Nearest Station

1. List all stations: `scripts/current_weather.py --list`
2. Identify closest by name/location
3. Use that station code

### Caching

Data updates every 10 minutes. Cache responses appropriately:

```bash
# Cache current weather for 5-10 minutes
# Cache forecasts for 1-2 hours
```

## API Reference

See `references/api_info.md` for:
- Complete API documentation
- All available data fields
- Weather icon codes
- Warning levels and types
- Alternative data sources
- Technical details

## Dependencies

```bash
pip3 install requests
```

## Data Source

- **Provider**: MeteoSwiss (Federal Office of Meteorology and Climatology)
- **Authority**: Official Swiss government weather service
- **Update**: Every 10 minutes (current weather)
- **Coverage**: 100+ automated stations across Switzerland
- **URL**: https://data.geo.admin.ch / https://www.meteoschweiz.admin.ch

## Troubleshooting

**Forecast API fails**: The MeteoSwiss app API occasionally changes. If `forecast.py` fails, use current weather measurements instead, or check `references/api_info.md` for alternative methods.

**Station not found**: Use `--list` to see available stations. Station codes are 3-letter abbreviations (case-insensitive).

**Missing data**: Some stations don't measure all parameters. Look for `-` or `N/A` in output.

## Related

- **swiss-transport**: Swiss public transport schedules and connections
- **weather**: Generic weather service (wttr.in) - use swissweather for Switzerland

## [Additional Markdown]

### references/api_info.md

# MeteoSwiss API Reference

Official Swiss weather data from MeteoSwiss (Federal Office of Meteorology and Climatology).

## Data Sources

### 1. Current Weather Measurements (CSV)

**URL**: `https://data.geo.admin.ch/ch.meteoschweiz.messwerte-aktuell/VQHA80.csv`

**Format**: CSV with semicolon (;) delimiter  
**Update frequency**: Every 10 minutes  
**Authentication**: None required (public data)

**Available fields**:
- `tre200s0` - Air temperature 2m (°C)
- `rre150z0` - Precipitation (mm)
- `sre000z0` - Sunshine duration (min)
- `gre000z0` - Global radiation (W/m²)
- `ure200s0` - Relative humidity (%)
- `tde200s0` - Dew point (°C)
- `dkl010z0` - Wind direction (°)
- `fu3010z0` - Wind speed (km/h)
- `fu3010z1` - Gust peak (km/h)
- `prestas0` - Pressure station level (hPa)
- `pp0qffs0` - Pressure sea level QFF (hPa)
- `pp0qnhs0` - Pressure sea level QNH (hPa)

**Notes**: 
- Missing values are marked with `-`
- Station codes are 3-letter abbreviations (e.g., BER, ZRH, RAG)
- Date format: YYYYMMDDHHMM (UTC)

### 2. Weather Forecast API

**URL**: `https://app-prod-ws.meteoswiss-app.ch/v1/plzDetail?plz={postal_code}`

**Format**: JSON  
**Required Header**: `User-Agent: android-31 ch.admin.meteoswiss-2160000`  
**Authentication**: None required

**Parameters**:
- `plz` - Swiss postal code (4-5 digits, zero-padded to 6 digits)

**Response structure**:
```json
{
  "currentWeather": {
    "location": "Location Name",
    "temperature": 10.5,
    "icon": 2
  },
  "forecast": {
    "dayForecast": [
      {
        "date": "2026-01-15",
        "icon": 2,
        "temperatureMax": 12,
        "temperatureMin": 5,
        "precipitation": 0.5
      }
    ]
  }
}
```

**Status**: ⚠️ As of Jan 2026, this API may be unstable or changed. If it fails, use current weather CSV instead or check MeteoSwiss website for updated endpoints.

### 3. Weather Warnings

**URL**: Check MeteoSwiss app API or use Home Assistant integration  
**Format**: JSON with warning levels and types

**Warning levels**:
- 0 - No danger
- 1 - No/minimal hazard
- 2 - Moderate hazard
- 3 - Significant hazard
- 4 - Severe hazard
- 5 - Very severe hazard

**Warning types**:
Wind, Thunderstorms, Rain, Snow, Slippery roads, Frost, Thaw, Heat waves, Avalanches, Earthquakes, Forest fires, Flood, Drought

## Weather Icon Codes

MeteoSwiss uses numeric codes for weather conditions:

**Day conditions (1-50)**:
- 1 = Sunny
- 2-4 = Partly cloudy
- 5, 35 = Cloudy
- 6, 9, 14, 17 = Rainy
- 8, 11, 16, 19, 22 = Snowy
- 7, 10, 15, 18, 21 = Rain/Snow mix
- 12 = Thunderstorm
- 13, 23-25 = Thunderstorm with rain
- 26 = Windy
- 27-28 = Fog

**Night conditions (101-150)**:
- 101 = Clear night
- 102 = Partly cloudy night
- Similar pattern as day codes +100

## Alternative Data Sources

If MeteoSwiss API is unavailable:

1. **Public CSV data**: Always available at data.geo.admin.ch
2. **MeteoSwiss website**: https://www.meteoschweiz.admin.ch
3. **Open-Meteo**: Free weather API with Swiss coverage (https://open-meteo.com)
4. **SRF Meteo**: Swiss public broadcaster weather data

## Popular Station Codes

### Major Cities
- **BER** - Bern (Zollikofen)
- **BAS** - Basel (Binningen)
- **GVE** - Geneva (Cointrin)
- **LUG** - Lugano
- **ZRH** - Zurich Airport

### Zurich Region
- **KLO** - Zurich (Kloten)
- **SMA** - Säntis (mountain)
- **TAE** - Aadorf/Tänikon
- **REH** - Rünenberg (Schafmatt)
- **RAG** - Rapperswil

### Central Switzerland
- **LUZ** - Lucerne
- **ENG** - Engelberg
- **ALT** - Altdorf

### Mountain Stations
- **SMA** - Säntis (2502m)
- **JUN** - Jungfraujoch (3580m)
- **GUE** - Gütsch ob Andermatt (2283m)
- **PIL** - Pilatus (2106m)

### Ticino
- **LUG** - Lugano
- **COM** - Comprovasco
- **LOC** - Locarno-Monti

## Usage Tips

1. **Current weather**: Use CSV endpoint - always reliable
2. **Location matching**: 
   - Find nearest station to postal code
   - Consider altitude differences
   - Avoid mountain stations for valley locations
3. **Caching**: Data updates every 10 minutes, cache responses
4. **Error handling**: Always have fallback to CSV data

## References

- Official MeteoSwiss: https://www.meteoschweiz.admin.ch
- Open Data Platform: https://data.geo.admin.ch
- Station network: https://www.meteoschweiz.admin.ch/home/messsystem.html


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xenofex7",
  "slug": "swissweather",
  "displayName": "Swiss-Weather",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768479231585,
    "commit": "https://github.com/clawdbot/skills/commit/ce4cd4d740f8de463a068a1e8d7c70f3ae1811cf"
  },
  "history": []
}
```

### scripts/current_weather.py

```python
#!/usr/bin/env python3
"""
Get current weather from Swiss MeteoSwiss measurement stations.
Data source: https://data.geo.admin.ch (official Swiss government data)
"""
import argparse
import csv
import sys
from datetime import datetime
from io import StringIO

try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip3 install requests", file=sys.stderr)
    sys.exit(1)

CURRENT_WEATHER_URL = "https://data.geo.admin.ch/ch.meteoschweiz.messwerte-aktuell/VQHA80.csv"

# CSV column mappings (important fields)
FIELDS = {
    'tre200s0': 'Temperature (°C)',
    'rre150z0': 'Precipitation (mm)',
    'sre000z0': 'Sunshine duration (min)',
    'gre000z0': 'Global radiation (W/m²)',
    'ure200s0': 'Rel. humidity (%)',
    'tde200s0': 'Dew point (°C)',
    'dkl010z0': 'Wind direction (°)',
    'fu3010z0': 'Wind speed (km/h)',
    'fu3010z1': 'Wind gust (km/h)',
    'prestas0': 'Pressure station (hPa)',
    'pp0qffs0': 'Pressure sea level QFF (hPa)',
    'pp0qnhs0': 'Pressure sea level QNH (hPa)',
}


def fetch_current_weather():
    """Fetch current weather data CSV from MeteoSwiss."""
    try:
        response = requests.get(CURRENT_WEATHER_URL, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching weather data: {e}", file=sys.stderr)
        sys.exit(1)


def parse_csv(csv_text):
    """Parse MeteoSwiss CSV data."""
    reader = csv.DictReader(StringIO(csv_text), delimiter=';')
    return list(reader)


def format_value(value):
    """Format value, handling missing data."""
    if not value or value == '-':
        return 'N/A'
    try:
        return f"{float(value):.1f}"
    except ValueError:
        return value


def print_station_data(station_data):
    """Print formatted weather data for a station."""
    station = station_data['Station/Location']
    date = station_data['Date']
    
    # Parse date (format: YYYYMMDDHHMM)
    try:
        dt = datetime.strptime(date, '%Y%m%d%H%M')
        timestamp = dt.strftime('%Y-%m-%d %H:%M UTC')
    except:
        timestamp = date
    
    print(f"\n{'='*60}")
    print(f"Station: {station}")
    print(f"Time: {timestamp}")
    print(f"{'='*60}")
    
    for field_id, field_name in FIELDS.items():
        if field_id in station_data:
            value = format_value(station_data[field_id])
            print(f"{field_name:.<40} {value}")


def main():
    parser = argparse.ArgumentParser(
        description='Get current weather from Swiss MeteoSwiss stations',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s --station BER              # Berlin (Bern)
  %(prog)s --station ZRH              # Zurich Airport
  %(prog)s --station RAG              # Rapperswil
  %(prog)s --list                      # List all available stations
  %(prog)s --station BER --json       # Output as JSON

Popular stations:
  BER - Bern, ZRH - Zurich Airport, GVE - Geneva, LUG - Lugano,
  BAS - Basel, RAG - Rapperswil, SMA - Säntis, DAV - Davos
        '''
    )
    
    parser.add_argument('--station', '-s', help='Station code (e.g., BER, ZRH, RAG)')
    parser.add_argument('--list', '-l', action='store_true', help='List all available stations')
    parser.add_argument('--json', '-j', action='store_true', help='Output as JSON')
    parser.add_argument('--all', '-a', action='store_true', help='Show all stations')
    
    args = parser.parse_args()
    
    # Fetch data
    csv_text = fetch_current_weather()
    stations = parse_csv(csv_text)
    
    # List mode
    if args.list:
        print("\nAvailable MeteoSwiss stations:")
        print(f"{'Code':<8} {'Last Update (UTC)'}")
        print("-" * 40)
        for s in stations:
            code = s['Station/Location']
            date = s['Date']
            try:
                dt = datetime.strptime(date, '%Y%m%d%H%M')
                timestamp = dt.strftime('%Y-%m-%d %H:%M')
            except:
                timestamp = date
            print(f"{code:<8} {timestamp}")
        return
    
    # Show specific station
    if args.station:
        station_code = args.station.upper()
        for s in stations:
            if s['Station/Location'] == station_code:
                if args.json:
                    import json
                    print(json.dumps(s, indent=2))
                else:
                    print_station_data(s)
                return
        print(f"Error: Station '{station_code}' not found. Use --list to see available stations.", file=sys.stderr)
        sys.exit(1)
    
    # Show all stations
    if args.all:
        for s in stations:
            print_station_data(s)
        return
    
    # No arguments: show help
    parser.print_help()


if __name__ == '__main__':
    main()
```

### scripts/current_weather_curl.sh

```shell
#!/bin/bash
# Get current weather from Swiss MeteoSwiss measurement stations using curl
# No dependencies required - uses curl which is available on most systems

CURRENT_WEATHER_URL="https://data.geo.admin.ch/ch.meteoschweiz.messwerte-aktuell/VQHA80.csv"

usage() {
    cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Get current weather from Swiss MeteoSwiss stations

OPTIONS:
    -s, --station CODE    Show weather for specific station (e.g., RAG, BER, ZRH)
    -l, --list            List all available stations
    -a, --all             Show all stations with data
    -h, --help            Show this help message

EXAMPLES:
    $(basename "$0") --station RAG        # Rapperswil weather
    $(basename "$0") --station ZRH        # Zurich Airport
    $(basename "$0") --list                # List all stations

POPULAR STATIONS:
    BER - Bern, ZRH - Zurich Airport, BAS - Basel, GVE - Geneva,
    LUG - Lugano, RAG - Rapperswil, SMA - Säntis, KLO - Kloten
EOF
}

# Fetch weather data
fetch_data() {
    curl -s "$CURRENT_WEATHER_URL"
}

# List all stations
list_stations() {
    echo ""
    echo "Available MeteoSwiss stations:"
    echo "=============================="
    fetch_data | awk -F';' 'NR>1 {printf "%-8s %s\n", $1, $2}' | head -50
    echo ""
    echo "Use --station CODE to see detailed weather data"
}

# Show specific station
show_station() {
    local station="$1"
    local data=$(fetch_data | awk -F';' -v st="$station" 'toupper($1) == toupper(st) {print}')
    
    if [ -z "$data" ]; then
        echo "Error: Station '$station' not found. Use --list to see available stations." >&2
        exit 1
    fi
    
    # Parse CSV line
    IFS=';' read -ra FIELDS <<< "$data"
    
    echo ""
    echo "============================================================"
    echo "Station: ${FIELDS[0]}"
    
    # Parse date (format: YYYYMMDDHHMM)
    local date="${FIELDS[1]}"
    local year="${date:0:4}"
    local month="${date:4:2}"
    local day="${date:6:2}"
    local hour="${date:8:2}"
    local min="${date:10:2}"
    echo "Time: $year-$month-$day $hour:$min UTC"
    echo "============================================================"
    
    # Display weather data
    format_value() {
        [ "$1" = "-" ] && echo "N/A" || echo "$1"
    }
    
    printf "%-40s %s\n" "Temperature (°C)" "$(format_value ${FIELDS[2]})"
    printf "%-40s %s\n" "Precipitation (mm)" "$(format_value ${FIELDS[3]})"
    printf "%-40s %s\n" "Sunshine duration (min)" "$(format_value ${FIELDS[4]})"
    printf "%-40s %s\n" "Global radiation (W/m²)" "$(format_value ${FIELDS[5]})"
    printf "%-40s %s\n" "Rel. humidity (%)" "$(format_value ${FIELDS[6]})"
    printf "%-40s %s\n" "Dew point (°C)" "$(format_value ${FIELDS[7]})"
    printf "%-40s %s\n" "Wind direction (°)" "$(format_value ${FIELDS[8]})"
    printf "%-40s %s\n" "Wind speed (km/h)" "$(format_value ${FIELDS[9]})"
    printf "%-40s %s\n" "Wind gust (km/h)" "$(format_value ${FIELDS[10]})"
    printf "%-40s %s\n" "Pressure station (hPa)" "$(format_value ${FIELDS[11]})"
    printf "%-40s %s\n" "Pressure sea level QFF (hPa)" "$(format_value ${FIELDS[12]})"
    printf "%-40s %s\n" "Pressure sea level QNH (hPa)" "$(format_value ${FIELDS[13]})"
    echo ""
}

# Show all stations
show_all() {
    local data=$(fetch_data)
    echo "$data" | awk -F';' 'NR>1 {print $1}' | while read -r station; do
        show_station "$station"
    done
}

# Parse arguments
if [ $# -eq 0 ]; then
    usage
    exit 0
fi

while [ $# -gt 0 ]; do
    case "$1" in
        -s|--station)
            shift
            show_station "$1"
            exit 0
            ;;
        -l|--list)
            list_stations
            exit 0
            ;;
        -a|--all)
            show_all
            exit 0
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Error: Unknown option '$1'" >&2
            usage
            exit 1
            ;;
    esac
    shift
done
```

### scripts/forecast.py

```python
#!/usr/bin/env python3
"""
Get weather forecast for Swiss locations by postal code.
Data source: MeteoSwiss API (official Swiss government weather service)

Note: The MeteoSwiss API endpoint may change or require updates.
If this script fails, check references/api_info.md for alternative methods.
"""
import argparse
import json
import sys

try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip3 install requests", file=sys.stderr)
    sys.exit(1)

FORECAST_URL = "https://app-prod-ws.meteoswiss-app.ch/v1/plzDetail?plz={plz:06d}"
USER_AGENT = "android-31 ch.admin.meteoswiss-2160000"

# Weather condition mapping (from MeteoSwiss icon codes)
CONDITIONS = {
    1: "☀️ Sunny",
    2: "🌤️ Partly cloudy",
    3: "🌤️ Partly cloudy",
    4: "🌤️ Partly cloudy",
    5: "☁️ Cloudy",
    6: "🌧️ Rainy",
    7: "🌧️ Rainy/Snowy",
    8: "❄️ Snowy",
    9: "🌧️ Light rain",
    10: "🌨️ Rain/Snow mix",
    11: "❄️ Light snow",
    12: "⛈️ Thunderstorm",
    13: "⛈️ Thunderstorm with rain",
    101: "🌙 Clear night",
    102: "🌙 Partly cloudy night",
}


def fetch_forecast(plz):
    """Fetch forecast data from MeteoSwiss API."""
    try:
        url = FORECAST_URL.format(plz=int(plz))
        headers = {"User-Agent": USER_AGENT}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching forecast: {e}", file=sys.stderr)
        print("\nNote: The MeteoSwiss API may have changed.", file=sys.stderr)
        print("Check references/api_info.md for alternative methods.", file=sys.stderr)
        sys.exit(1)


def format_forecast(data, days=3):
    """Format forecast data for display."""
    if 'forecast' not in data:
        print("Error: Unexpected API response format", file=sys.stderr)
        return
    
    forecast = data['forecast']
    if 'dayForecast' in forecast:
        daily = forecast['dayForecast'][:days]
        
        print(f"\n{'='*60}")
        print(f"Weather Forecast - {data.get('currentWeather', {}).get('location', 'Unknown')}")
        print(f"{'='*60}\n")
        
        for day in daily:
            date = day.get('date', 'Unknown')
            icon = day.get('icon', 0)
            condition = CONDITIONS.get(icon, f"Code {icon}")
            temp_max = day.get('temperatureMax', 'N/A')
            temp_min = day.get('temperatureMin', 'N/A')
            precip = day.get('precipitation', 'N/A')
            
            print(f"{date}")
            print(f"  {condition}")
            print(f"  Temperature: {temp_min}°C - {temp_max}°C")
            print(f"  Precipitation: {precip} mm")
            print()


def main():
    parser = argparse.ArgumentParser(
        description='Get weather forecast for Swiss locations by postal code',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s 8640              # Rapperswil-Jona
  %(prog)s 8001              # Zurich
  %(prog)s 3000              # Bern
  %(prog)s 1200 --days 7     # Geneva, 7-day forecast
  %(prog)s 8640 --json       # Raw JSON output

Common postal codes:
  8001 - Zurich, 3000 - Bern, 1200 - Geneva, 4000 - Basel,
  6900 - Lugano, 8640 - Rapperswil-Jona, 9000 - St. Gallen
        '''
    )
    
    parser.add_argument('plz', type=int, help='Swiss postal code (4 or 5 digits)')
    parser.add_argument('--days', '-d', type=int, default=3, help='Number of days to show (default: 3)')
    parser.add_argument('--json', '-j', action='store_true', help='Output raw JSON')
    
    args = parser.parse_args()
    
    # Fetch forecast
    data = fetch_forecast(args.plz)
    
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        format_forecast(data, args.days)


if __name__ == '__main__':
    main()
```

