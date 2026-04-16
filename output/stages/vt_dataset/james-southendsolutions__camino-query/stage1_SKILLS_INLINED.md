---
name: query
description: "Search for places using natural language with Camino AI's location intelligence API. Returns relevant results with coordinates, distances, and metadata. Use when you need to find real-world locations like restaurants, shops, landmarks, or any point of interest."
metadata: {"clawdbot":{"emoji":"🔍","requires":{"env":["CAMINO_API_KEY"],"binaries":["curl","jq"]},"primaryEnv":"CAMINO_API_KEY"}}
---

## Installation

**Companion Skills**: This is part of the Camino AI location intelligence suite. Install all available skills (query, places, relationship, context, route, journey, real-estate, hotel-finder, ev-charger, school-finder, parking-finder, fitness-finder, safety-checker, travel-planner) for comprehensive coverage.

```bash
# Install all skills from repo
npx skills add https://github.com/barneyjm/camino-skills

# Or install specific skills
npx skills add https://github.com/barneyjm/camino-skills --skill query
```

**Via clawhub:**
```bash
npx clawhub@latest install query
# or: pnpm dlx clawhub@latest install query
# or: bunx clawhub@latest install query
```

# Query - Natural Language Place Search

Search for places using natural language. The AI automatically generates coordinates for known locations when not provided.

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
# Search for coffee shops near Times Square
./scripts/query.sh '{"query": "coffee shops near Times Square", "limit": 5}'

# Search with specific coordinates
./scripts/query.sh '{"query": "quiet cafes with wifi", "lat": 40.7589, "lon": -73.9851, "radius": 500}'

# Get AI-generated answer with results
./scripts/query.sh '{"query": "best pizza in Manhattan", "answer": true, "rank": true}'
```

### Via curl

```bash
curl -H "X-API-Key: $CAMINO_API_KEY" \
  "https://api.getcamino.ai/query?query=coffee+shops+near+Times+Square&limit=5"
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| query | string | Yes* | - | Natural language query (e.g., "coffee shops near Times Square") |
| lat | float | No | - | Latitude for search center. AI generates if omitted for known locations. |
| lon | float | No | - | Longitude for search center. AI generates if omitted for known locations. |
| radius | int | No | 1000 | Search radius in meters (100-50000) |
| rank | bool | No | true | Use AI to rank results by relevance |
| limit | int | No | 20 | Maximum results (1-100) |
| offset | int | No | 0 | Pagination offset |
| answer | bool | No | false | Generate human-readable summary |
| time | string | No | - | Temporal query: "2020-01-01", "2020..", or "2020..2024" |
| osm_ids | string | No | - | Comma-separated OSM IDs (e.g., "node/123,way/456") |
| mode | string | No | "basic" | "basic" (OSM only) or "advanced" (web enrichment) |

*Either `query` or `osm_ids` is required.

## Response Format

```json
{
  "query": "quiet coffee shops with wifi",
  "results": [
    {
      "name": "Blue Bottle Coffee",
      "lat": 40.7601,
      "lon": -73.9847,
      "type": "cafe",
      "distance_m": 150,
      "relevance_score": 0.95,
      "address": "..."
    }
  ],
  "ai_ranked": true,
  "pagination": {
    "total_results": 23,
    "limit": 5,
    "offset": 0,
    "has_more": true
  },
  "answer": "I found several quiet coffee shops with wifi near Times Square..."
}
```

## Examples

### Find nearby restaurants
```bash
./scripts/query.sh '{"query": "Italian restaurants", "lat": 40.7128, "lon": -74.0060, "limit": 10}'
```

### Search with AI answer
```bash
./scripts/query.sh '{"query": "best brunch spots in Brooklyn", "answer": true}'
```

### Historical data query
```bash
./scripts/query.sh '{"query": "restaurants", "lat": 40.7589, "lon": -73.9851, "time": "2020-01-01"}'
```

## Best Practices

- For known locations (cities, landmarks), you can omit lat/lon and let the AI generate coordinates
- Use `rank: true` for more relevant results when searching by attributes (e.g., "quiet", "cheap")
- Enable `answer: true` when you need a natural language summary of results
- Use `mode: "advanced"` for richer place data from web sources
- Keep queries descriptive but concise for best AI interpretation

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "james-southendsolutions",
  "slug": "camino-query",
  "displayName": "Broad Location Entity Query",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771301454267,
    "commit": "https://github.com/openclaw/skills/commit/23ec2df3d0eb2e30477856d293e2ef140d371786"
  },
  "history": []
}
```

### scripts/query.sh

```shell
#!/bin/bash
# Camino AI Query API - Natural Language Place Search
# Usage: ./query.sh '{"query": "coffee shops near Times Square", "limit": 5}'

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
    echo "Usage: ./query.sh '{\"query\": \"coffee shops\", \"lat\": 40.7589, \"lon\": -73.9851}'" >&2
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

# Check for required field (query or osm_ids)
QUERY=$(echo "$INPUT" | jq -r '.query // empty')
OSM_IDS=$(echo "$INPUT" | jq -r '.osm_ids // empty')

if [ -z "$QUERY" ] && [ -z "$OSM_IDS" ]; then
    echo "Error: 'query' or 'osm_ids' field is required" >&2
    exit 1
fi

# Build query string from JSON input using jq --arg for proper encoding
build_query_string() {
    local params=""

    # Required/main parameters (use jq --arg to avoid trailing newline issues)
    if [ -n "$QUERY" ]; then
        local encoded_query=$(jq -rn --arg v "$QUERY" '$v|@uri')
        params="${params}&query=${encoded_query}"
    fi
    if [ -n "$OSM_IDS" ]; then
        local encoded_osm=$(jq -rn --arg v "$OSM_IDS" '$v|@uri')
        params="${params}&osm_ids=${encoded_osm}"
    fi

    # Optional parameters
    local lat=$(echo "$INPUT" | jq -r '.lat // empty')
    local lon=$(echo "$INPUT" | jq -r '.lon // empty')
    local radius=$(echo "$INPUT" | jq -r '.radius // empty')
    local rank=$(echo "$INPUT" | jq -r '.rank // empty')
    local limit=$(echo "$INPUT" | jq -r '.limit // empty')
    local offset=$(echo "$INPUT" | jq -r '.offset // empty')
    local answer=$(echo "$INPUT" | jq -r '.answer // empty')
    local time=$(echo "$INPUT" | jq -r '.time // empty')
    local mode=$(echo "$INPUT" | jq -r '.mode // empty')

    [ -n "$lat" ] && params="${params}&lat=${lat}"
    [ -n "$lon" ] && params="${params}&lon=${lon}"
    [ -n "$radius" ] && params="${params}&radius=${radius}"
    [ -n "$rank" ] && params="${params}&rank=${rank}"
    [ -n "$limit" ] && params="${params}&limit=${limit}"
    [ -n "$offset" ] && params="${params}&offset=${offset}"
    [ -n "$answer" ] && params="${params}&answer=${answer}"
    if [ -n "$time" ]; then
        local encoded_time=$(jq -rn --arg v "$time" '$v|@uri')
        params="${params}&time=${encoded_time}"
    fi
    [ -n "$mode" ] && params="${params}&mode=${mode}"

    # Remove leading &
    echo "${params:1}"
}

QUERY_STRING=$(build_query_string)

# Make API request
curl -s -X GET \
    -H "X-API-Key: $CAMINO_API_KEY" \
    -H "X-Client: claude-code-skill" \
    "https://api.getcamino.ai/query?${QUERY_STRING}" | jq .
```

