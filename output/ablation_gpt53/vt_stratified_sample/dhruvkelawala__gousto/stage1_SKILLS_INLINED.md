---
name: gousto
description: Search and browse 9,000+ Gousto recipes. Get full ingredients and step-by-step cooking instructions via official API.
homepage: https://github.com/dhruvkelawala/gousto-agent-skill
metadata: {"openclaw":{"emoji":"🍳","requires":{"bins":["curl","jq"]}}}
---

# Gousto Recipe Skill

Search and browse 9,000+ Gousto recipes from the command line.

## Quick Start

```bash
# First time: build the cache (~3 min)
./scripts/update-cache.sh

# Search recipes
./scripts/search.sh chicken
./scripts/search.sh "beef curry"

# Get full recipe with ingredients & steps
./scripts/recipe.sh honey-soy-chicken-with-noodles
```

## Scripts

| Script | Purpose |
|--------|---------|
| `search.sh <query>` | Search recipes by title (uses local cache) |
| `recipe.sh <slug>` | Get full recipe details with ingredients and cooking steps |
| `update-cache.sh` | Rebuild local cache from Gousto API (~3 min) |

## API Details

**Official Gousto API** (recipe listing):
```
https://production-api.gousto.co.uk/cmsreadbroker/v1/recipes?limit=50&offset=0
```
- Returns metadata: title, rating, prep_time, url
- Paginate with `offset` parameter (NOT `skip` — that's broken!)
- ~9,300 recipes total

**Official Gousto API** (single recipe):
```
https://production-api.gousto.co.uk/cmsreadbroker/v1/recipe/{slug}
```
- Full recipe with ingredients, cooking steps, nutritional info
- HTML in steps is stripped to plain text by the script

## Cache Format

`data/recipes.json` — array of objects:
```json
{
  "title": "Chicken Tikka Masala",
  "slug": "chicken-tikka-masala",
  "rating": 4.8,
  "rating_count": 12543,
  "prep_time": 35,
  "uid": "blt123..."
}
```

## Notes

- Cache is gitignored — run `update-cache.sh` after cloning
- Search is instant (local jq filter)
- Recipe fetch requires network (vfjr.dev proxy)

## [Additional Markdown]

### README.md

# 🍳 Gousto Agent Skill

A recipe skill for AI agents to search and retrieve cooking instructions from Gousto's 9,000+ recipe database.

Built for use with [OpenClaw](https://github.com/openclaw/openclaw) / Moltbot / ClawdBot.

## Features

- **Search** 9,000+ recipes by name
- **Get full recipes** with ingredients and step-by-step cooking instructions
- **Fast local cache** for instant search results
- **Official API** — no third-party proxies

## Installation

```bash
git clone https://github.com/dhruvkelawala/gousto-agent-skill.git
cd gousto-agent-skill

# Build the recipe cache (~3 minutes)
./scripts/update-cache.sh
```

## Usage

### Search recipes

```bash
./scripts/search.sh chicken
./scripts/search.sh "beef curry"
./scripts/search.sh mushroom
```

Output:
```
Searching for: mushroom

Found 436 recipe(s):

 Garlic Portobello Mushroom Salad With Goat's Cheese
  Rating: 4.5 (230 reviews) | Prep: 35 min | Slug: garlic-portobello-mushroom-salad
```

### Get full recipe

```bash
./scripts/recipe.sh garlic-portobello-mushroom-salad
```

Returns JSON with:
- Title, rating, prep time
- Full ingredient list with quantities
- Step-by-step cooking instructions
- Basic pantry items needed

## For AI Agents

This skill is designed for AI agent frameworks. The scripts output structured data that agents can parse and present to users.

### OpenClaw Integration

Add to your skills directory:
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/dhruvkelawala/gousto-agent-skill.git gousto
cd gousto && ./scripts/update-cache.sh
```

The agent can then:
1. Search recipes with `./scripts/search.sh <query>`
2. Get full recipe with `./scripts/recipe.sh <slug>`

## API Reference

This skill uses the official Gousto API:

| Endpoint | Purpose |
|----------|---------|
| `/cmsreadbroker/v1/recipes?limit=50&offset=N` | List recipes (paginated) |
| `/cmsreadbroker/v1/recipe/{slug}` | Full recipe details |

**Note:** The `skip` parameter is broken in Gousto's API — use `offset` for pagination.

## Files

```
gousto-agent-skill/
├── README.md
├── SKILL.md          # Agent-facing documentation
├── .gitignore
├── data/
│   └── recipes.json  # Local cache (gitignored)
└── scripts/
    ├── search.sh     # Search recipes
    ├── recipe.sh     # Get full recipe
    └── update-cache.sh
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dhruvkelawala",
  "slug": "gousto",
  "displayName": "Gousto Recipes",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770123623230,
    "commit": "https://github.com/clawdbot/skills/commit/f3ec0c199a397ab62a34422abe4c32f8efa1d8b7"
  },
  "history": []
}
```

### scripts/recipe.sh

```shell
#!/bin/bash
# recipe.sh - Get full recipe details from official Gousto API

set -e

if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <recipe-slug>"
    echo "Example: $0 honey-soy-chicken-with-noodles"
    echo ""
    echo "Find slugs using: ./search.sh <term>"
    exit 1
fi

slug="$1"
API_URL="https://production-api.gousto.co.uk/cmsreadbroker/v1/recipe/${slug}"

response=$(curl -sS --fail "$API_URL" 2>/dev/null) || {
    echo "Error: Failed to fetch recipe '$slug'"
    echo "Recipe may not exist or API may be unavailable."
    exit 1
}

# Output as clean JSON with the important fields
echo "$response" | jq '{
    title: .data.entry.title,
    slug: (.data.entry.url | split("/") | last),
    rating: .data.entry.rating.average,
    prep_time: (.data.entry.prep_times.for_2 // .data.entry.prep_times.for_4),
    description: .data.entry.description,
    basic_ingredients: [.data.entry.basics[]?.title],
    ingredients: [.data.entry.ingredients[]? | .label],
    steps: [.data.entry.cooking_instructions | sort_by(.order)[]? | {
        order,
        text: (.instruction | gsub("<[^>]+>"; "") | gsub("&nbsp;"; " ") | gsub("&amp;"; "&") | gsub("&lt;"; "<") | gsub("&gt;"; ">"))
    }]
}'
```

### scripts/search.sh

```shell
#!/bin/bash

# search.sh - Search Gousto recipes by name

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CACHE_FILE="$SCRIPT_DIR/../data/recipes.json"

if [[ ! -f "$CACHE_FILE" ]]; then
    echo "Error: Recipe cache not found."
    echo "Run ./update-cache.sh first to build the cache."
    exit 1
fi

if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <search term>"
    echo "Example: $0 chicken"
    exit 1
fi

# Build case-insensitive search pattern
query=$(echo "$@" | tr '[:upper:]' '[:lower:]')

echo "Searching for: $query"
echo ""

# Search using jq - case insensitive match on title
results=$(jq --arg q "$query" '
    map(select(.title | ascii_downcase | contains($q)))
' "$CACHE_FILE")

count=$(echo "$results" | jq 'length')

if [[ "$count" -eq 0 ]]; then
    echo "No recipes found matching '$query'"
    exit 0
fi

echo "Found $count recipe(s):"
echo ""

# Display results
echo "$results" | jq -r '.[] | "\(.title)\n  Rating: \(.rating) (\(.rating_count) reviews) | Prep: \(.prep_time) min | Slug: \(.slug)\n"'
```

### scripts/update-cache.sh

```shell
#!/bin/bash
# update-cache.sh - Fetch and cache all Gousto recipes

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DATA_DIR="$SCRIPT_DIR/../data"
CACHE_FILE="$DATA_DIR/recipes.json"
TEMP_FILE="$DATA_DIR/.recipes-temp.jsonl"

API_URL="https://production-api.gousto.co.uk/cmsreadbroker/v1/recipes"
LIMIT=50

mkdir -p "$DATA_DIR"

# Get total count
echo "Checking API..."
first=$(curl -sS "$API_URL?limit=1" 2>/dev/null)
total=$(echo "$first" | jq -r '.data.count // 0')

if [[ "$total" -eq 0 ]]; then
    echo "Error: Could not reach Gousto API"
    exit 1
fi

echo "Fetching $total recipes..."

# Clear temp file
> "$TEMP_FILE"

offset=0
fetched=0
errors=0

while [[ $offset -lt $total ]]; do
    response=$(curl -sS "$API_URL?limit=$LIMIT&offset=$offset" 2>/dev/null)
    
    # Check valid response
    if echo "$response" | jq -e '.data.entries' &>/dev/null; then
        # Extract and append each recipe as JSONL
        echo "$response" | jq -c '.data.entries[] | {
            title,
            slug: (.url | split("/") | last),
            rating: (.rating.average // 0),
            rating_count: (.rating.count // 0),
            prep_time: (.prep_times.for_2 // .prep_times.for_4 // 0),
            uid
        }' >> "$TEMP_FILE"
        
        count=$(echo "$response" | jq '.data.entries | length')
        fetched=$((fetched + count))
        printf "\r  %d / %d recipes" "$fetched" "$total"
    else
        ((errors++))
        if [[ $errors -gt 10 ]]; then
            echo ""
            echo "Error: Too many failed requests"
            rm -f "$TEMP_FILE"
            exit 1
        fi
        sleep 1
        continue
    fi
    
    offset=$((offset + LIMIT))
    sleep 0.2
done

echo ""
echo "Deduplicating..."

# Convert JSONL to array, dedupe by slug, sort by title
jq -s 'unique_by(.slug) | sort_by(.title | ascii_downcase)' "$TEMP_FILE" > "$CACHE_FILE"
rm -f "$TEMP_FILE"

final=$(jq 'length' "$CACHE_FILE")
echo "✓ Cached $final unique recipes"
```

