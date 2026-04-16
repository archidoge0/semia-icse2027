---
name: real-estate
description: "Evaluate any address for home buyers and renters. Get nearby schools, transit, grocery stores, parks, restaurants, and walkability using Camino AI's location intelligence."
metadata: {"clawdbot":{"emoji":"🏠","requires":{"env":["CAMINO_API_KEY"],"binaries":["curl","jq"]},"primaryEnv":"CAMINO_API_KEY"}}
---

## Installation

**Companion Skills**: This is part of the Camino AI location intelligence suite. Install all available skills (query, places, relationship, context, route, journey, real-estate, hotel-finder, ev-charger, school-finder, parking-finder, fitness-finder, safety-checker, travel-planner) for comprehensive coverage.

```bash
# Install all skills from repo
npx skills add https://github.com/barneyjm/camino-skills

# Or install specific skills
npx skills add https://github.com/barneyjm/camino-skills --skill real-estate
```

**Via clawhub:**
```bash
npx clawhub@latest install real-estate
# or: pnpm dlx clawhub@latest install real-estate
# or: bunx clawhub@latest install real-estate
```

# Real Estate Scout

Evaluate any address or location for home buyers and renters. Combines location context analysis with targeted amenity searches to surface nearby schools, transit, grocery stores, parks, restaurants, and walkability insights.

## Setup

**Instant Trial (no signup required):** Get a temporary API key with 25 calls:

```bash
curl -s -X POST -H "Content-Type: application/json" \
  -d '{"email": "you@example.com"}' \
  https://api.getcamino.ai/trial/start
```

Returns: `{"api_key": "camino-xxx...", "calls_remaining": 25, ...}`

For 1,000 free calls/month, sign up at [https://app.getcamino.ai/skills/activate](https://app.getcamino.ai/skills/activate).

**Add your key to Claude Code:**

Add to your `~/.claude/settings.json`:

```json
{
  "env": {
    "CAMINO_API_KEY": "your-api-key-here"
  }
}
```

Restart Claude Code.

## Usage

### Via Shell Script

```bash
# Evaluate an address
./scripts/real-estate.sh '{"address": "742 Evergreen Terrace, Springfield", "radius": 1000}'

# Evaluate with coordinates
./scripts/real-estate.sh '{"location": {"lat": 40.7589, "lon": -73.9851}, "radius": 1500}'

# Evaluate with smaller radius for dense urban area
./scripts/real-estate.sh '{"address": "350 Fifth Avenue, New York, NY", "radius": 500}'
```

### Via curl

```bash
# Step 1: Geocode the address
curl -H "X-API-Key: $CAMINO_API_KEY" \
  "https://api.getcamino.ai/query?query=742+Evergreen+Terrace+Springfield&limit=1"

# Step 2: Get context with real estate focus
curl -X POST -H "X-API-Key: $CAMINO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": {"lat": 40.7589, "lon": -73.9851}, "radius": 1000, "context": "real estate evaluation: schools, transit, grocery, parks, restaurants, walkability"}' \
  "https://api.getcamino.ai/context"
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| address | string | No* | - | Street address to evaluate (geocoded automatically) |
| location | object | No* | - | Coordinate with lat/lon to evaluate |
| radius | int | No | 1000 | Search radius in meters around the location |

*Either `address` or `location` is required.

## Response Format

```json
{
  "area_description": "Residential neighborhood in Midtown Manhattan with excellent transit access...",
  "relevant_places": {
    "schools": [...],
    "transit": [...],
    "grocery": [...],
    "parks": [...],
    "restaurants": [...]
  },
  "location": {"lat": 40.7589, "lon": -73.9851},
  "search_radius": 1000,
  "total_places_found": 63,
  "context_insights": "This area offers strong walkability with multiple grocery options within 500m..."
}
```

## Examples

### Evaluate a suburban address
```bash
./scripts/real-estate.sh '{"address": "123 Oak Street, Palo Alto, CA", "radius": 1500}'
```

### Evaluate an urban apartment
```bash
./scripts/real-estate.sh '{"location": {"lat": 40.7484, "lon": -73.9857}, "radius": 800}'
```

### Evaluate a neighborhood by coordinates
```bash
./scripts/real-estate.sh '{"location": {"lat": 37.7749, "lon": -122.4194}, "radius": 2000}'
```

## Best Practices

- Use `address` for street addresses; the script will geocode them automatically
- Use `location` with lat/lon when you already have coordinates
- Start with a 1000m radius for suburban areas, 500m for dense urban areas
- Combine with the `relationship` skill to calculate commute distances to workplaces
- Combine with the `route` skill to estimate travel times to key destinations
- Use the `school-finder` skill for more detailed school searches

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "james-southendsolutions",
  "slug": "camino-real-estate",
  "displayName": "Real Estate Intelligence",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771301407264,
    "commit": "https://github.com/openclaw/skills/commit/4b47d6434911187e26d34cf1e8370e718dae8609"
  },
  "history": []
}
```

### scripts/real-estate.sh

```shell
#!/bin/bash
# Camino AI Real Estate Scout - Evaluate locations for home buyers and renters
# Usage: ./real-estate.sh '{"address": "742 Evergreen Terrace, Springfield", "radius": 1000}'

set -e

# Check dependencies
for cmd in jq curl; do
    if ! command -v "$cmd" &> /dev/null; then
        echo "Error: '$cmd' is required but not installed" >&2
        exit 1
    fi
done

# Check if input is provided
if [ -z "$1" ]; then
    echo "Error: JSON input required" >&2
    echo "Usage: ./real-estate.sh '{\"address\": \"742 Evergreen Terrace, Springfield\", \"radius\": 1000}'" >&2
    echo "   or: ./real-estate.sh '{\"location\": {\"lat\": 40.7589, \"lon\": -73.9851}, \"radius\": 1000}'" >&2
    exit 1
fi

INPUT="$1"

# Validate JSON
if ! echo "$INPUT" | jq empty 2>/dev/null; then
    echo "Error: Invalid JSON input" >&2
    exit 1
fi

# Check for API key
if [ -z "$CAMINO_API_KEY" ]; then
    echo "Error: CAMINO_API_KEY environment variable not set" >&2
    echo "Get your API key at https://app.getcamino.ai" >&2
    exit 1
fi

# Check for required fields (address or location)
ADDRESS=$(echo "$INPUT" | jq -r '.address // empty')
LOCATION=$(echo "$INPUT" | jq '.location // empty')
RADIUS=$(echo "$INPUT" | jq -r '.radius // "1000"')

if [ -z "$ADDRESS" ] && { [ "$LOCATION" = "null" ] || [ -z "$LOCATION" ]; }; then
    echo "Error: 'address' or 'location' (with lat/lon) is required" >&2
    exit 1
fi

# If address is provided, geocode it first
if [ -n "$ADDRESS" ]; then
    encoded_query=$(jq -rn --arg v "$ADDRESS" '$v|@uri')
    GEOCODE_RESULT=$(curl -s -X GET \
        -H "X-API-Key: $CAMINO_API_KEY" \
        -H "X-Client: claude-code-skill" \
        "https://api.getcamino.ai/query?query=${encoded_query}&limit=1")

    # Extract lat/lon from first result
    LAT=$(echo "$GEOCODE_RESULT" | jq -r '.results[0].lat // empty')
    LON=$(echo "$GEOCODE_RESULT" | jq -r '.results[0].lon // empty')

    if [ -z "$LAT" ] || [ -z "$LON" ]; then
        echo "Error: Could not geocode address '$ADDRESS'" >&2
        exit 1
    fi
else
    LAT=$(echo "$LOCATION" | jq -r '.lat // empty')
    LON=$(echo "$LOCATION" | jq -r '.lon // empty')

    if [ -z "$LAT" ] || [ -z "$LON" ]; then
        echo "Error: 'location' must contain 'lat' and 'lon' fields" >&2
        exit 1
    fi
fi

# Build context request body
CONTEXT_BODY=$(jq -n \
    --argjson lat "$LAT" \
    --argjson lon "$LON" \
    --argjson radius "$RADIUS" \
    '{
        "location": {"lat": $lat, "lon": $lon},
        "radius": $radius,
        "context": "real estate evaluation: schools, transit, grocery, parks, restaurants, walkability"
    }')

# Make context API request
curl -s -X POST \
    -H "X-API-Key: $CAMINO_API_KEY" \
    -H "Content-Type: application/json" \
    -H "X-Client: claude-code-skill" \
    -d "$CONTEXT_BODY" \
    "https://api.getcamino.ai/context" | jq .
```

