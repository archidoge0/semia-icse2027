---
name: trains
description: Query UK National Rail live departure boards, arrivals, delays, and train services. Use when asked about train times, departures, arrivals, delays, platforms, or "when is the next train" for UK railways. Supports all GB stations via Darwin/Huxley2 API.
---

# UK Trains

Query National Rail Darwin API for live train departures and arrivals.

## Setup

Requires free Darwin API token:
1. Register at https://realtime.nationalrail.co.uk/OpenLDBWSRegistration/
2. Set `NATIONAL_RAIL_TOKEN` in environment (or configure in skills.entries.uk-trains.apiKey)

## Commands

```bash
# Departures
./scripts/trains.py departures PAD
./scripts/trains.py departures PAD to OXF --rows 5

# Arrivals  
./scripts/trains.py arrivals MAN
./scripts/trains.py arrivals MAN from EUS

# Station search
./scripts/trains.py search paddington
./scripts/trains.py search kings
```

## Station Codes

Use 3-letter CRS codes:
- `PAD` = London Paddington
- `EUS` = London Euston  
- `KGX` = London Kings Cross
- `VIC` = London Victoria
- `WAT` = London Waterloo
- `MAN` = Manchester Piccadilly
- `BHM` = Birmingham New Street
- `EDB` = Edinburgh Waverley
- `GLC` = Glasgow Central
- `BRI` = Bristol Temple Meads
- `LDS` = Leeds
- `LIV` = Liverpool Lime Street
- `RDG` = Reading
- `OXF` = Oxford
- `CBG` = Cambridge

## Response Format

JSON with:
- `locationName`, `crs` - Station info
- `messages[]` - Service alerts
- `trainServices[]` - List of trains:
  - `std`/`sta` - Scheduled departure/arrival time
  - `etd`/`eta` - Expected time ("On time", "Delayed", or actual time)
  - `platform` - Platform number
  - `operator` - Train operating company
  - `destination[].name` - Final destination
  - `isCancelled`, `cancelReason`, `delayReason` - Disruption info

## Message Template

Use this compact format for WhatsApp/chat responses:

```
🚂 {Origin} → {Destination}

*{dep} → {arr}* │📍{platform} │ 🚃 {coaches}
{status}

*{dep} → {arr}* │📍{platform} │ 🚃 {coaches}
{status}
```

### Elements
- **Header:** 🚂 emoji + origin → destination
- **Time:** Bold, departure → arrival times
- **Platform:** 📍 + number (or "TBC" if unknown)
- **Coaches:** 🚃 + space + number
- **Status:**
  - ✅ On time
  - ⚠️ Delayed (exp {time})
  - ❌ Cancelled — {reason}
  - 🔄 Starts here

### Example

```
🚂 Hemel Hempstead → Euston

*20:18 → 20:55* │📍4 │ 🚃 4
✅ On time

*20:55 → 21:30* │📍4 │ 🚃 12
✅ On time

*21:11 → 21:41* │📍4 │ 🚃 8
✅ On time
```

### Getting Arrival Times
To show arrival times, make two API calls:
1. `departures {origin} to {dest}` — get departure times + service IDs
2. `arrivals {dest} from {origin}` — get arrival times

Match services by the numeric prefix in serviceID (e.g., `4748110HEMLHMP_` matches `4748110EUSTON__`).

### Notes
- Separate each service with a blank line
- Omit coaches if formation data unavailable
- For delays, show expected time: `⚠️ Delayed (exp 20:35)`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jabbslad",
  "slug": "uk-trains",
  "displayName": "UK Trains",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769373160787,
    "commit": "https://github.com/clawdbot/skills/commit/1f1facd9e1446d2aa63867f2b3cff5bb299ccb33"
  },
  "history": []
}
```

### scripts/trains.py

```python
#!/usr/bin/env python3
"""UK Trains CLI - Query National Rail Darwin API directly via SOAP"""

import sys
import os
import json
import urllib.request
import xml.etree.ElementTree as ET
from urllib.error import URLError, HTTPError

TOKEN = os.environ.get('NATIONAL_RAIL_TOKEN', '')
ENDPOINT = 'https://lite.realtime.nationalrail.co.uk/OpenLDBWS/ldb12.asmx'

# Namespace mappings
NS = {
    'soap': 'http://schemas.xmlsoap.org/soap/envelope/',
    'lt': 'http://thalesgroup.com/RTTI/2012-01-13/ldb/types',
    'lt4': 'http://thalesgroup.com/RTTI/2015-11-27/ldb/types',
    'lt5': 'http://thalesgroup.com/RTTI/2016-02-16/ldb/types',
    'lt7': 'http://thalesgroup.com/RTTI/2017-10-01/ldb/types',
    'lt8': 'http://thalesgroup.com/RTTI/2021-11-01/ldb/types',
    'ldb': 'http://thalesgroup.com/RTTI/2021-11-01/ldb/',
}

def soap_request(action: str, body: str) -> str:
    """Make a SOAP request to the Darwin API."""
    envelope = f'''<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Header>
    <AccessToken xmlns="http://thalesgroup.com/RTTI/2013-11-28/Token/types">
      <TokenValue>{TOKEN}</TokenValue>
    </AccessToken>
  </soap:Header>
  <soap:Body>
    {body}
  </soap:Body>
</soap:Envelope>'''
    
    req = urllib.request.Request(
        ENDPOINT,
        data=envelope.encode('utf-8'),
        headers={
            'Content-Type': 'text/xml;charset=UTF-8',
            'SOAPAction': action,
        }
    )
    
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode('utf-8')
    except HTTPError as e:
        print(json.dumps({'error': f'HTTP {e.code}: {e.reason}'}), file=sys.stderr)
        sys.exit(1)
    except URLError as e:
        print(json.dumps({'error': str(e.reason)}), file=sys.stderr)
        sys.exit(1)

def get_text(elem, path: str, ns=NS) -> str:
    """Get text from an element, trying multiple namespace prefixes."""
    for prefix in ['lt4', 'lt5', 'lt8', 'lt']:
        try:
            full_path = '/'.join(f'{prefix}:{p}' if ':' not in p else p for p in path.split('/'))
            found = elem.find(full_path, ns)
            if found is not None and found.text:
                return found.text.strip()
        except:
            pass
    return ''

def parse_location(loc_elem) -> dict:
    """Parse a location element."""
    return {
        'name': get_text(loc_elem, 'location/locationName') or get_text(loc_elem, 'locationName'),
        'crs': get_text(loc_elem, 'location/crs') or get_text(loc_elem, 'crs'),
        'via': get_text(loc_elem, 'location/via') or get_text(loc_elem, 'via'),
    }

def parse_service(svc) -> dict:
    """Parse a train service element."""
    # Get origin(s)
    origins = []
    for orig in svc.findall('.//lt5:origin/lt4:location', NS) or svc.findall('.//lt4:origin/lt4:location', NS):
        origins.append({
            'name': get_text(orig, 'locationName'),
            'crs': get_text(orig, 'crs'),
        })
    
    # Get destination(s)
    destinations = []
    for dest in svc.findall('.//lt5:destination/lt4:location', NS) or svc.findall('.//lt4:destination/lt4:location', NS):
        destinations.append({
            'name': get_text(dest, 'locationName'),
            'crs': get_text(dest, 'crs'),
            'via': get_text(dest, 'via'),
        })
    
    # Count coaches if formation data exists
    coaches = svc.findall('.//lt7:coach', NS) or svc.findall('.//{http://thalesgroup.com/RTTI/2017-10-01/ldb/types}coach')
    coach_count = len(coaches) if coaches else None
    
    # Also check for explicit length field
    length = get_text(svc, 'length')
    carriages = int(length) if length else coach_count
    
    return {
        'std': get_text(svc, 'std'),  # Scheduled departure
        'etd': get_text(svc, 'etd'),  # Expected departure
        'sta': get_text(svc, 'sta'),  # Scheduled arrival
        'eta': get_text(svc, 'eta'),  # Expected arrival
        'platform': get_text(svc, 'platform'),
        'operator': get_text(svc, 'operator'),
        'operatorCode': get_text(svc, 'operatorCode'),
        'serviceType': get_text(svc, 'serviceType'),
        'serviceID': get_text(svc, 'serviceID'),
        'carriages': carriages,
        'isCancelled': get_text(svc, 'isCancelled') == 'true',
        'cancelReason': get_text(svc, 'cancelReason'),
        'delayReason': get_text(svc, 'delayReason'),
        'origin': origins,
        'destination': destinations,
    }

def get_departures(station: str, rows: int = 10, filter_to: str = None) -> dict:
    """Get departure board for a station."""
    filter_xml = ''
    if filter_to:
        filter_xml = f'<filterCrs>{filter_to.upper()}</filterCrs><filterType>to</filterType>'
    
    body = f'''<GetDepartureBoardRequest xmlns="http://thalesgroup.com/RTTI/2021-11-01/ldb/">
      <numRows>{rows}</numRows>
      <crs>{station.upper()}</crs>
      {filter_xml}
    </GetDepartureBoardRequest>'''
    
    xml_resp = soap_request('http://thalesgroup.com/RTTI/2012-01-13/ldb/GetDepartureBoard', body)
    return parse_board_response(xml_resp)

def get_arrivals(station: str, rows: int = 10, filter_from: str = None) -> dict:
    """Get arrival board for a station."""
    filter_xml = ''
    if filter_from:
        filter_xml = f'<filterCrs>{filter_from.upper()}</filterCrs><filterType>from</filterType>'
    
    body = f'''<GetArrivalBoardRequest xmlns="http://thalesgroup.com/RTTI/2021-11-01/ldb/">
      <numRows>{rows}</numRows>
      <crs>{station.upper()}</crs>
      {filter_xml}
    </GetArrivalBoardRequest>'''
    
    xml_resp = soap_request('http://thalesgroup.com/RTTI/2012-01-13/ldb/GetArrivalBoard', body)
    return parse_board_response(xml_resp)

def parse_board_response(xml_resp: str) -> dict:
    """Parse a departure/arrival board response."""
    root = ET.fromstring(xml_resp)
    
    # Find the result element
    result = root.find('.//ldb:GetStationBoardResult', NS)
    if result is None:
        result = root.find('.//{http://thalesgroup.com/RTTI/2021-11-01/ldb/}GetStationBoardResult')
    
    if result is None:
        # Check for fault
        fault = root.find('.//soap:Fault/faultstring', NS)
        if fault is not None:
            return {'error': fault.text}
        return {'error': 'Could not parse response'}
    
    # Parse messages
    messages = []
    for msg in result.findall('.//lt:message', NS):
        if msg.text:
            messages.append(msg.text.strip())
    
    # Parse services
    services = []
    for svc in result.findall('.//lt8:service', NS):
        services.append(parse_service(svc))
    
    return {
        'generatedAt': get_text(result, 'generatedAt'),
        'locationName': get_text(result, 'locationName'),
        'crs': get_text(result, 'crs'),
        'messages': messages,
        'trainServices': services,
    }

def cmd_departures(args):
    """Handle departures command."""
    station = args[0] if args else None
    if not station:
        print('Usage: trains.py departures <station> [to <dest>] [--rows N]', file=sys.stderr)
        sys.exit(1)
    
    rows = 10
    filter_to = None
    i = 1
    while i < len(args):
        if args[i] == 'to' and i + 1 < len(args):
            filter_to = args[i + 1]
            i += 2
        elif args[i] == '--rows' and i + 1 < len(args):
            rows = int(args[i + 1])
            i += 2
        else:
            i += 1
    
    result = get_departures(station, rows, filter_to)
    print(json.dumps(result, indent=2))

def cmd_arrivals(args):
    """Handle arrivals command."""
    station = args[0] if args else None
    if not station:
        print('Usage: trains.py arrivals <station> [from <origin>] [--rows N]', file=sys.stderr)
        sys.exit(1)
    
    rows = 10
    filter_from = None
    i = 1
    while i < len(args):
        if args[i] == 'from' and i + 1 < len(args):
            filter_from = args[i + 1]
            i += 2
        elif args[i] == '--rows' and i + 1 < len(args):
            rows = int(args[i + 1])
            i += 2
        else:
            i += 1
    
    result = get_arrivals(station, rows, filter_from)
    print(json.dumps(result, indent=2))

def cmd_search(args):
    """Search for stations - uses static CRS code list."""
    query = ' '.join(args).lower() if args else ''
    
    # Common stations (subset - full list would be much larger)
    stations = [
        ('PAD', 'London Paddington'), ('EUS', 'London Euston'), ('KGX', 'London Kings Cross'),
        ('STP', 'London St Pancras International'), ('VIC', 'London Victoria'), ('WAT', 'London Waterloo'),
        ('CHX', 'London Charing Cross'), ('LST', 'London Liverpool Street'), ('FST', 'London Fenchurch Street'),
        ('MYB', 'London Marylebone'), ('BHM', 'Birmingham New Street'), ('BHI', 'Birmingham International'),
        ('MAN', 'Manchester Piccadilly'), ('MCV', 'Manchester Victoria'), ('LDS', 'Leeds'),
        ('EDB', 'Edinburgh Waverley'), ('GLC', 'Glasgow Central'), ('GLQ', 'Glasgow Queen Street'),
        ('BRI', 'Bristol Temple Meads'), ('BPW', 'Bristol Parkway'), ('LIV', 'Liverpool Lime Street'),
        ('NCL', 'Newcastle'), ('SHF', 'Sheffield'), ('NOT', 'Nottingham'), ('CBG', 'Cambridge'),
        ('OXF', 'Oxford'), ('RDG', 'Reading'), ('BTN', 'Brighton'), ('SOU', 'Southampton Central'),
        ('PLY', 'Plymouth'), ('EXD', 'Exeter St Davids'), ('YRK', 'York'), ('PBO', 'Peterborough'),
        ('DID', 'Didcot Parkway'), ('SWI', 'Swindon'), ('CLJ', 'Clapham Junction'), ('CRE', 'Crewe'),
        ('COV', 'Coventry'), ('WVH', 'Wolverhampton'), ('LUT', 'Luton'), ('LTN', 'Luton Airport Parkway'),
        ('STN', 'Stansted Airport'), ('GTW', 'Gatwick Airport'), ('LGW', 'London Gatwick Airport'),
        ('SRA', 'Stratford'), ('HHE', 'Heathrow Airport'), ('GDP', 'Gidea Park'), ('ROM', 'Romford'),
    ]
    
    matches = []
    for crs, name in stations:
        if query in name.lower() or query in crs.lower():
            matches.append({'crsCode': crs, 'stationName': name})
    
    print(json.dumps(matches, indent=2))

def main():
    if not TOKEN:
        print(json.dumps({'error': 'NATIONAL_RAIL_TOKEN not set. Register at https://realtime.nationalrail.co.uk/OpenLDBWSRegistration/'}))
        sys.exit(1)
    
    if len(sys.argv) < 2:
        print('''UK Trains CLI - National Rail Darwin API

Usage: trains.py <command> [args]

Commands:
  departures <station> [to <dest>] [--rows N]   Show departures
  arrivals <station> [from <origin>] [--rows N] Show arrivals
  search <query>                                Search for stations

Examples:
  trains.py departures PAD
  trains.py departures PAD to OXF --rows 5
  trains.py arrivals MAN from EUS
  trains.py search paddington

Environment:
  NATIONAL_RAIL_TOKEN  Your Darwin API token (required)
''', file=sys.stderr)
        sys.exit(1)
    
    cmd = sys.argv[1]
    args = sys.argv[2:]
    
    if cmd == 'departures':
        cmd_departures(args)
    elif cmd == 'arrivals':
        cmd_arrivals(args)
    elif cmd == 'search':
        cmd_search(args)
    else:
        print(f'Unknown command: {cmd}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/trains.sh

```shell
#!/usr/bin/env bash
# UK Trains CLI - Query National Rail departures, arrivals, and services via Huxley2
# Requires: NATIONAL_RAIL_TOKEN environment variable (free from https://realtime.nationalrail.co.uk/OpenLDBWSRegistration/)

set -euo pipefail

HUXLEY_BASE="${HUXLEY_URL:-https://huxley2.azurewebsites.net}"
TOKEN="${NATIONAL_RAIL_TOKEN:-}"

usage() {
    cat <<EOF
UK Trains CLI - National Rail live departure boards

Usage: trains.sh <command> [options]

Commands:
  departures <station> [to <dest>] [--rows N]   Show departures (optionally to destination)
  arrivals <station> [from <origin>] [--rows N] Show arrivals (optionally from origin)
  all <station> [--rows N]                      Show all departures and arrivals
  next <station> to <dest>                      Next train to destination
  fastest <station> to <dest>                   Fastest train to destination
  service <id>                                  Service details (calling points, delays)
  search <query>                                Search for station by name
  delays <station> [from/to <filter>] --rows N  Check delays on route

Environment:
  NATIONAL_RAIL_TOKEN  Your Darwin API token (required)
                       Register free: https://realtime.nationalrail.co.uk/OpenLDBWSRegistration/
  HUXLEY_URL           Override Huxley2 endpoint (default: https://huxley2.azurewebsites.net)

Examples:
  trains.sh departures "London Paddington"
  trains.sh departures PAD to BRI
  trains.sh arrivals "Manchester Piccadilly" from "London Euston"
  trains.sh next "Kings Cross" to "Edinburgh"
  trains.sh fastest EUS to MAN
  trains.sh search "clapham"
  trains.sh delays CLJ from london --rows 20
EOF
    exit 1
}

check_token() {
    if [[ -z "$TOKEN" ]]; then
        echo "Error: NATIONAL_RAIL_TOKEN not set" >&2
        echo "Register for free at: https://realtime.nationalrail.co.uk/OpenLDBWSRegistration/" >&2
        exit 1
    fi
}

api_call() {
    local endpoint="$1"
    local url="${HUXLEY_BASE}${endpoint}"
    
    # Add token
    if [[ "$url" == *"?"* ]]; then
        url="${url}&accessToken=${TOKEN}"
    else
        url="${url}?accessToken=${TOKEN}"
    fi
    
    curl -sS "$url" | jq '.'
}

# Parse --rows N from args, return number and remaining args
parse_rows() {
    local rows=10
    local args=()
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --rows)
                rows="$2"
                shift 2
                ;;
            *)
                args+=("$1")
                shift
                ;;
        esac
    done
    echo "$rows"
    printf '%s\n' "${args[@]}"
}

cmd_departures() {
    check_token
    local station="$1"; shift
    local filter_type="" filter_station="" rows=10
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            to)
                filter_type="to"
                filter_station="$2"
                shift 2
                ;;
            --rows)
                rows="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    # URL encode station names
    station=$(printf '%s' "$station" | jq -sRr @uri)
    
    if [[ -n "$filter_station" ]]; then
        filter_station=$(printf '%s' "$filter_station" | jq -sRr @uri)
        api_call "/departures/${station}/${filter_type}/${filter_station}/${rows}?expand=true"
    else
        api_call "/departures/${station}/${rows}?expand=true"
    fi
}

cmd_arrivals() {
    check_token
    local station="$1"; shift
    local filter_type="" filter_station="" rows=10
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            from)
                filter_type="from"
                filter_station="$2"
                shift 2
                ;;
            --rows)
                rows="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    station=$(printf '%s' "$station" | jq -sRr @uri)
    
    if [[ -n "$filter_station" ]]; then
        filter_station=$(printf '%s' "$filter_station" | jq -sRr @uri)
        api_call "/arrivals/${station}/${filter_type}/${filter_station}/${rows}?expand=true"
    else
        api_call "/arrivals/${station}/${rows}?expand=true"
    fi
}

cmd_all() {
    check_token
    local station="$1"; shift
    local rows=10
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --rows)
                rows="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    station=$(printf '%s' "$station" | jq -sRr @uri)
    api_call "/all/${station}/${rows}?expand=true"
}

cmd_next() {
    check_token
    local station="$1"; shift
    local dest=""
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            to)
                dest="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    if [[ -z "$dest" ]]; then
        echo "Error: 'next' requires a destination (e.g., next PAD to BRI)" >&2
        exit 1
    fi
    
    station=$(printf '%s' "$station" | jq -sRr @uri)
    dest=$(printf '%s' "$dest" | jq -sRr @uri)
    api_call "/next/${station}/to/${dest}?expand=true"
}

cmd_fastest() {
    check_token
    local station="$1"; shift
    local dest=""
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            to)
                dest="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    if [[ -z "$dest" ]]; then
        echo "Error: 'fastest' requires a destination (e.g., fastest EUS to MAN)" >&2
        exit 1
    fi
    
    station=$(printf '%s' "$station" | jq -sRr @uri)
    dest=$(printf '%s' "$dest" | jq -sRr @uri)
    api_call "/fastest/${station}/to/${dest}?expand=true"
}

cmd_service() {
    check_token
    local service_id="$1"
    # URL encode the service ID (it may contain special chars)
    service_id=$(printf '%s' "$service_id" | jq -sRr @uri)
    api_call "/service/${service_id}"
}

cmd_search() {
    # Station search doesn't require token
    local query="$1"
    query=$(printf '%s' "$query" | jq -sRr @uri)
    curl -sS "${HUXLEY_BASE}/crs/${query}" | jq '.'
}

cmd_delays() {
    check_token
    local station="$1"; shift
    local filter_type="" filter_station="" rows=""
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            from|to)
                filter_type="$1"
                filter_station="$2"
                shift 2
                ;;
            --rows)
                rows="$2"
                shift 2
                ;;
            *)
                shift
                ;;
        esac
    done
    
    if [[ -z "$rows" ]]; then
        echo "Error: 'delays' requires --rows N" >&2
        exit 1
    fi
    
    station=$(printf '%s' "$station" | jq -sRr @uri)
    
    if [[ -n "$filter_station" ]]; then
        filter_station=$(printf '%s' "$filter_station" | jq -sRr @uri)
        api_call "/delays/${station}/${filter_type}/${filter_station}/${rows}"
    else
        api_call "/delays/${station}/${rows}"
    fi
}

# Main
[[ $# -lt 1 ]] && usage

command="$1"; shift

case "$command" in
    departures)
        [[ $# -lt 1 ]] && usage
        cmd_departures "$@"
        ;;
    arrivals)
        [[ $# -lt 1 ]] && usage
        cmd_arrivals "$@"
        ;;
    all)
        [[ $# -lt 1 ]] && usage
        cmd_all "$@"
        ;;
    next)
        [[ $# -lt 1 ]] && usage
        cmd_next "$@"
        ;;
    fastest)
        [[ $# -lt 1 ]] && usage
        cmd_fastest "$@"
        ;;
    service)
        [[ $# -lt 1 ]] && usage
        cmd_service "$@"
        ;;
    search)
        [[ $# -lt 1 ]] && usage
        cmd_search "$@"
        ;;
    delays)
        [[ $# -lt 1 ]] && usage
        cmd_delays "$@"
        ;;
    help|--help|-h)
        usage
        ;;
    *)
        echo "Unknown command: $command" >&2
        usage
        ;;
esac
```

