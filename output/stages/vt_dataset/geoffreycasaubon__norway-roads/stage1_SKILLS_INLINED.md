---
name: norway-roads
description: Query real-time road conditions, closures, and traffic issues in Norway. Use when the user asks about road status, closed roads, traffic conditions, weather on roads, or planning a route in Norway. Handles queries like "Are there road closures between Oslo and Bergen?", "What's the road condition on E6?", "Any issues driving to Trondheim today?", or general road condition checks for Norwegian roads.
---

# Norway Roads

Query real-time road closures and conditions from Statens Vegvesen NVDB API.

## Quick Start

Check all current road closures:
```bash
./scripts/query_roads.py
```

Check route between two cities:
```bash
./scripts/query_roads.py --from Oslo --to Bergen
```

Check specific road/location:
```bash
./scripts/query_roads.py --road "Strynefjell"
```

Get JSON output:
```bash
./scripts/query_roads.py --json
```

## Usage Examples

### Check Route Conditions

When planning a trip between two Norwegian cities:

```bash
./scripts/query_roads.py --from Oslo --to Bergen
./scripts/query_roads.py --from Oslo --to Trondheim
./scripts/query_roads.py --from Bergen --to Stavanger
```

Supported cities: Oslo, Bergen, Stavanger, Trondheim, Tromsø, Kristiansand, Ålesund, Bodø

### Filter by Location Name

```bash
./scripts/query_roads.py --road "Strynefjell"
./scripts/query_roads.py --road "E6"
```

## What Data is Returned

The skill queries two types of road restrictions from NVDB:

1. **Vegstengning (Road Closures)** - Scheduled or permanent closures
   - Seasonal closures (winter mountain passes)
   - Landslide/avalanche closures
   - Maintenance closures
   - Causes: Snow (Snø), Ice (Is), Rock (Stein)

2. **Vegsperring (Physical Barriers)** - Physical blocking of roads
   - Gates, barriers, concrete blocks
   - Permanent restrictions

## API Response Format

Each closure includes:
- **location**: Street/road name
- **county**: Norwegian county (fylke)
- **municipality**: Kommune
- **from_date/to_date**: Closure period
- **cause**: Reason (Snø=snow, Is=ice, Stein=rock)
- **type**: closure or barrier

## Data Source

- **API**: NVDB v3 (Nasjonal VegDataBank)
- **URL**: https://nvdbapiles-v3.atlas.vegvesen.no
- **Object types**: 485 (Vegstengning), 607 (Vegsperring)
- **Update frequency**: Real-time from official database
- **No API key required**: Open public data

## Common Norwegian Terms

| Norwegian | English |
|-----------|---------|
| Vegstengning | Road closure |
| Vegsperring | Road barrier |
| Snø | Snow |
| Is | Ice |
| Stein | Rock |
| Fylke | County |
| Stengt | Closed |

## Major Routes & Counties

**Counties (Fylker):**
- Viken (Oslo region)
- Vestland (Bergen region)
- Rogaland (Stavanger region)
- Trøndelag (Trondheim region)
- Troms og Finnmark (North)
- Agder (South)
- Møre og Romsdal (Ålesund region)
- Nordland (Bodø region)

**Major Roads:**
- E6: North-south trunk (Kirkenes-Halden)
- E16: Bergen-Oslo via Lærdal tunnel
- E39: West coast route

## Limitations

- Shows registered closures in NVDB, not real-time traffic incidents
- For live traffic, use Vegvesen mobile app or call 175
- Winter closures are often seasonal and recurring
- Some recent incidents may not yet be registered

## Reference

See [references/api-docs.md](references/api-docs.md) for API details and city mappings.

## [Additional Markdown]

### references/api-docs.md

# Norway Roads API Reference

## Statens Vegvesen NVDB API

Base URL: `https://nvdbapiles-v3.atlas.vegvesen.no`

### Object Types (vegobjekttyper)

- **207** - Trafikkmelding (Traffic messages/road closures)
- **305** - Føreforhold (Road surface conditions)
- **540** - Vegarbeid (Road work)

### Key Endpoints

#### Road Closures & Traffic Messages
```
GET /vegobjekter/207
```

Query parameters:
- `inkluder=alle` - Include all properties
- `lat={lat}&lon={lon}&radius={meters}` - Location-based search
- `vegreferanse={road}` - Filter by road reference (E6, E16, etc.)

Headers required:
```
Accept: application/vnd.vegvesen.nvdb-v3-rev1+json
User-Agent: norway-roads-skill/1.0
```

### Response Properties (egenskaper)

Common fields for traffic messages (type 207):

| Norwegian | English | Description |
|-----------|---------|-------------|
| Vegidentitet | Road identity | Road number (E6, Rv7, etc.) |
| Beskrivelse | Description | Human-readable description |
| Status | Status | Open/Closed/Partial |
| Alvorlighetsgrad | Severity | Høy/High, Middels/Medium, Lav/Low |
| Gyldig fra | Valid from | Start time |
| Gyldig til | Valid to | End time |
| Årsak | Cause | Reason for closure |

### City Coordinates

Used for route-based searches:

| City | Latitude | Longitude |
|------|----------|-----------|
| Oslo | 59.9139 | 10.7522 |
| Bergen | 60.3913 | 5.3221 |
| Stavanger | 58.9700 | 5.7331 |
| Trondheim | 63.4305 | 10.3951 |
| Tromsø | 69.6492 | 18.9553 |
| Kristiansand | 58.1467 | 7.9956 |
| Ålesund | 62.4722 | 6.1495 |
| Bodø | 67.2804 | 14.4049 |
| Fredrikstad | 59.2105 | 10.9362 |
| Sandnes | 58.8524 | 5.7352 |

### Severity Levels

- **Høy / High** - Critical, road closed or severe conditions
- **Middels / Medium** - Warning, partial closure or difficult conditions
- **Lav / Low** - Information, minor issues

### Road Numbering

- **E** - European routes (E6, E16, E18, E39)
- **Rv** - National roads (Rv7, Rv3, Rv15)
- **Fv** - County roads (Fv50, Fv60)

### Common Issues

1. **Winter closures** - Mountain passes often closed November-April
2. **Weather alerts** - High wind, snow, ice warnings
3. **Construction** - Road work with temporary closures
4. **Accidents** - Temporary closures due to incidents

### Alternative Data Sources

- Vegvesen.no mobile app API
- Trafikknytt (traffic news) RSS feeds
- Weather stations along roads


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "geoffreycasaubon",
  "slug": "norway-roads",
  "displayName": "Norway Roads",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770384596191,
    "commit": "https://github.com/openclaw/skills/commit/a44cf78f778c5db2811cedcdcb4ba371ca0dd8bf"
  },
  "history": []
}
```

### scripts/query_roads.py

```python
#!/usr/bin/env python3
"""
Norway Roads - Real-time road closures and conditions
Uses NVDB API to fetch Vegstengning (485) and Vegsperring (607) objects
"""

import sys
import json
import urllib.request
from datetime import datetime

# City to county mapping for filtering
CITY_COUNTIES = {
    'oslo': ['Oslo', 'Viken'],
    'bergen': ['Vestland'],
    'stavanger': ['Rogaland'],
    'trondheim': ['Trøndelag'],
    'tromsø': ['Troms og Finnmark'],
    'tromso': ['Troms og Finnmark'],
    'kristiansand': ['Agder'],
    'ålesund': ['Møre og Romsdal'],
    'alesund': ['Møre og Romsdal'],
    'bodø': ['Nordland'],
    'bodo': ['Nordland'],
}

# County to region mapping for major routes
ROUTE_COUNTIES = {
    ('oslo', 'bergen'): ['Viken', 'Vestland'],
    ('oslo', 'trondheim'): ['Viken', 'Innlandet', 'Trøndelag'],
    ('bergen', 'stavanger'): ['Vestland', 'Rogaland'],
    ('oslo', 'stavanger'): ['Viken', 'Rogaland'],
}

def fetch_closures():
    """Fetch road closures (Vegstengning, type 485)"""
    url = "https://nvdbapiles-v3.atlas.vegvesen.no/vegobjekter/485?inkluder=lokasjon,egenskaper&antall=100"
    
    req = urllib.request.Request(
        url,
        headers={
            'Accept': 'application/vnd.vegvesen.nvdb-v3-rev1+json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    )
    
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode('utf-8'))

def fetch_barriers():
    """Fetch road barriers (Vegsperring, type 607)"""
    url = "https://nvdbapiles-v3.atlas.vegvesen.no/vegobjekter/607?inkluder=lokasjon,egenskaper&antall=50"
    
    req = urllib.request.Request(
        url,
        headers={
            'Accept': 'application/vnd.vegvesen.nvdb-v3-rev1+json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    )
    
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode('utf-8'))

def parse_closure(obj):
    """Parse a closure object into readable format"""
    props = {p['navn']: p.get('verdi') for p in obj.get('egenskaper', [])}
    lokasjon = obj.get('lokasjon', {})
    
    # Get county/municipality
    fylker = lokasjon.get('fylker', [])
    kommuner = lokasjon.get('kommuner', [])
    
    result = {
        'type': 'closure',
        'id': obj.get('id'),
        'location': props.get('Stedsangivelse', 'Unknown location'),
        'road': None,
        'county': fylker[0] if fylker else None,
        'municipality': kommuner[0] if kommuner else None,
        'from_date': props.get('Stengt fra dato'),
        'from_time': props.get('Stengt fra klokkeslett'),
        'to_date': props.get('Stengt til dato'),
        'to_time': props.get('Stengt til klokkeslett'),
        'cause': props.get('Skredtype'),  # Snow, rock, etc.
        'description': None
    }
    
    # Build description
    desc = result['location']
    if result['cause']:
        desc += f" ({result['cause']})"
    if result['from_date']:
        desc += f" - Closed from {result['from_date']}"
        if result['to_date']:
            desc += f" to {result['to_date']}"
    
    result['description'] = desc
    return result

def parse_barrier(obj):
    """Parse a barrier object into readable format"""
    props = {p['navn']: p.get('verdi') for p in obj.get('egenskaper', [])}
    lokasjon = obj.get('lokasjon', {})
    
    fylker = lokasjon.get('fylker', [])
    kommuner = lokasjon.get('kommuner', [])
    
    return {
        'type': 'barrier',
        'id': obj.get('id'),
        'road': None,
        'county': fylker[0] if fylker else None,
        'municipality': kommuner[0] if kommuner else None,
        'description': props.get('Beskrivelse', 'Physical road barrier')
    }

def get_road_conditions(from_city=None, to_city=None, road_filter=None):
    """Get road conditions with optional filtering"""
    try:
        closures_data = fetch_closures()
        barriers_data = fetch_barriers()
        
        closures = [parse_closure(obj) for obj in closures_data.get('objekter', [])]
        barriers = [parse_barrier(obj) for obj in barriers_data.get('objekter', [])]
        
        all_conditions = closures + barriers
        
        # Filter by route
        if from_city and to_city:
            from_lower = from_city.lower()
            to_lower = to_city.lower()
            
            # Get relevant counties
            route_key = tuple(sorted([from_lower, to_lower]))
            if route_key in ROUTE_COUNTIES:
                relevant = ROUTE_COUNTIES[route_key]
            else:
                relevant = []
                if from_lower in CITY_COUNTIES:
                    relevant.extend(CITY_COUNTIES[from_lower])
                if to_lower in CITY_COUNTIES:
                    relevant.extend(CITY_COUNTIES[to_lower])
            
            if relevant:
                all_conditions = [
                    c for c in all_conditions 
                    if c.get('county') in relevant or 
                       any(r.lower() in str(c.get('description', '')).lower() for r in relevant)
                ]
        
        # Filter by road
        if road_filter:
            all_conditions = [
                c for c in all_conditions 
                if road_filter.upper() in str(c.get('description', '')).upper()
            ]
        
        return {
            'success': True,
            'count': len(all_conditions),
            'closures': closures,
            'barriers': barriers,
            'filtered': all_conditions if (from_city or to_city or road_filter) else None,
            'timestamp': datetime.now().isoformat()
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }

def format_output(data, from_city=None, to_city=None, road_filter=None):
    """Format conditions for display"""
    
    if not data['success']:
        return f"❌ Error: {data['error']}"
    
    conditions = data.get('filtered') or (data['closures'] + data['barriers'])
    
    if not conditions:
        if from_city and to_city:
            return f"✅ No road closures reported between {from_city} and {to_city}."
        elif road_filter:
            return f"✅ No closures reported on {road_filter}."
        else:
            return "✅ No road closures or barriers currently reported in Norway."
    
    lines = []
    
    if from_city and to_city:
        lines.append(f"🚧 {len(conditions)} closure(s)/barrier(s) on route {from_city} → {to_city}\n")
    elif road_filter:
        lines.append(f"🚧 {len(conditions)} issue(s) matching '{road_filter}'\n")
    else:
        lines.append(f"🚧 Road conditions in Norway\n")
        lines.append(f"   • {len(data['closures'])} scheduled closures")
        lines.append(f"   • {len(data['barriers'])} physical barriers\n")
    
    # Show closures
    closures_to_show = [c for c in conditions if c['type'] == 'closure'][:8]
    if closures_to_show:
        lines.append("🔴 ROAD CLOSURES:")
        for c in closures_to_show:
            county = c.get('county', 'Unknown')
            lines.append(f"  • {c['description']} [{county}]")
        lines.append("")
    
    # Show barriers
    barriers_to_show = [c for c in conditions if c['type'] == 'barrier'][:3]
    if barriers_to_show:
        lines.append("⚠️  PHYSICAL BARRIERS:")
        for b in barriers_to_show:
            county = b.get('county', 'Unknown')
            lines.append(f"  • {b['description']} [{county}]")
    
    return "\n".join(lines)

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Query Norway road conditions')
    parser.add_argument('--road', '-R', help='Filter by road/location name')
    parser.add_argument('--from', '-f', dest='from_city', help='Starting city')
    parser.add_argument('--to', '-t', help='Destination city')
    parser.add_argument('--json', '-j', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    data = get_road_conditions(args.from_city, args.to, args.road)
    
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(format_output(data, args.from_city, args.to, args.road))

if __name__ == '__main__':
    main()
```

