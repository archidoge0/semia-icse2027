---
name: raindrop
description: Search, list, and manage Raindrop.io bookmarks via CLI. Use when the user wants to find saved links, browse collections, add new bookmarks, organize with tags, move bookmarks between collections, or work with their Raindrop library. Supports reading (search, list, get, tags) and writing (add, delete, move, update, bulk operations).
metadata:
  openclaw:
    emoji: '🌧️'
    homepage: https://developer.raindrop.io/
    requires:
      env:
        - RAINDROP_TOKEN
      bins:
        - bash
        - curl
        - jq
        - bc
      config:
        - ~/.config/raindrop.env
    primaryEnv: RAINDROP_TOKEN
---

# Raindrop.io Bookmarks

Manage bookmarks via the Raindrop.io API.

## Setup

```bash
# Get token from: https://app.raindrop.io/settings/integrations → "Create test token"
echo 'RAINDROP_TOKEN="your-token"' > ~/.config/raindrop.env

# Or pass token at runtime (recommended for ephemeral use)
{baseDir}/scripts/raindrop.sh --token "your-token" whoami
```

## Quick Start

```bash
# Search bookmarks
{baseDir}/scripts/raindrop.sh search "AI tools"

# List unsorted bookmarks
{baseDir}/scripts/raindrop.sh list -1 --limit 50

# Count unsorted
{baseDir}/scripts/raindrop.sh count -1

# Create collection and move bookmarks
{baseDir}/scripts/raindrop.sh create-collection "AI Coding"
{baseDir}/scripts/raindrop.sh move 12345 66016720

# Bulk move (efficient!)
{baseDir}/scripts/raindrop.sh bulk-move "123,456,789" 66016720
```

## Commands

### Reading

| Command | Description |
|---------|-------------|
| `whoami` | Show authenticated user |
| `collections` | List all collections with IDs |
| `list [ID]` | List bookmarks (default: 0 = all) |
| `count [ID]` | Count bookmarks in collection |
| `search QUERY [ID]` | Search bookmarks |
| `get ID` | Get bookmark details |
| `tags` | List all tags with counts |
| `list-untagged [ID]` | Find bookmarks without tags |
| `cache ID` | Get permanent copy (Pro only) |

### Writing

| Command | Description |
|---------|-------------|
| `add URL [ID]` | Add bookmark (default: -1 = Unsorted) |
| `delete ID` | Delete bookmark |
| `create-collection NAME` | Create new collection |
| `move ID COLLECTION` | Move bookmark to collection |
| `update ID [opts]` | Update tags/title/collection |
| `bulk-move IDS TARGET [SOURCE]` | Move multiple bookmarks (source defaults to -1/Unsorted) |
| `suggest URL` | Get AI-suggested tags/title |

### Options

| Flag | Description |
|------|-------------|
| `--json` | Raw JSON output |
| `--limit N` | Max results (default: 25) |
| `--page N` | Pagination (0-indexed) |
| `--delay MS` | Delay between API calls (rate limiting) |
| `--token TOKEN` | Override API token |

### Update Options

For the `update` command:

| Flag | Description |
|------|-------------|
| `--tags TAG1,TAG2` | Set tags (comma-separated) |
| `--title TITLE` | Set title |
| `--collection ID` | Move to collection |

### Collection IDs

- `0` = All bookmarks
- `-1` = Unsorted
- `-99` = Trash
- `N` = Specific collection (get IDs from `collections`)

## Examples

```bash
# List unsorted with pagination
{baseDir}/scripts/raindrop.sh list -1 --limit 50 --page 0
{baseDir}/scripts/raindrop.sh list -1 --limit 50 --page 1

# Create collection
{baseDir}/scripts/raindrop.sh create-collection "AI Coding"
# Output: Created: AI Coding / ID: 66016720

# Move single bookmark
{baseDir}/scripts/raindrop.sh move 1234567 66016720

# Update bookmark with tags and move
{baseDir}/scripts/raindrop.sh update 1234567 --tags "claude-code,workflow,tips" --collection 66016720

# Bulk move with rate limiting (100ms between calls)
{baseDir}/scripts/raindrop.sh bulk-move "123,456,789,101112" 66016720 --delay 100

# Find untagged bookmarks in unsorted
{baseDir}/scripts/raindrop.sh list-untagged -1 --limit 100

# Get JSON for scripting
{baseDir}/scripts/raindrop.sh list -1 --json --limit 50 | jq '.items[]._id'

# Count unsorted bookmarks
{baseDir}/scripts/raindrop.sh count -1
```

## Bulk Operations

For large batch operations, use `bulk-move` which uses the Raindrop batch API (up to 100 items per request):

```bash
# Get IDs from unsorted
ids=$({baseDir}/scripts/raindrop.sh list -1 --json --limit 100 | jq -r '[.items[]._id] | join(",")')

# Move all to collection
{baseDir}/scripts/raindrop.sh bulk-move "$ids" 66016720
```

## Rate Limiting

Raindrop API has rate limits. For bulk operations:

1. Use `--delay 100` (100ms between calls)
2. Use `bulk-move` instead of individual `move` calls
3. Process in batches of 50-100

## Direct API

For operations not covered:

```bash
source ~/.config/raindrop.env

# Update tags
curl -X PUT "https://api.raindrop.io/rest/v1/raindrop/ID" \
  -H "Authorization: Bearer $RAINDROP_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"tags": ["tag1", "tag2"]}'

# Bulk update (up to 100 IDs)
curl -X PUT "https://api.raindrop.io/rest/v1/raindrops" \
  -H "Authorization: Bearer $RAINDROP_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"ids": [123, 456, 789], "collectionId": 12345}'
```

API docs: https://developer.raindrop.io/

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "velvet-shark",
  "slug": "raindrop",
  "displayName": "Raindrop.io Bookmarks",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771333661904,
    "commit": "https://github.com/openclaw/skills/commit/ff69c8230b46f2c5dbb487c8601467af427f8aa7"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771333268117,
      "commit": "https://github.com/openclaw/skills/commit/a043ac3f206994da265e046dfe6093a774d15e26"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769379934129,
      "commit": "https://github.com/clawdbot/skills/commit/eaa1c9a7c530ecc5d14152f34df3e8b3391a8690"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769340084434,
      "commit": "https://github.com/clawdbot/skills/commit/69f40e76a5a4001699bdbd8800e79f56c2f2be58"
    }
  ]
}
```

### scripts/raindrop.sh

```shell
#!/usr/bin/env bash
# raindrop.sh - Raindrop.io CLI wrapper
# Requires: RAINDROP_TOKEN env var or --token flag

set -euo pipefail

API="https://api.raindrop.io/rest/v1"
TOKEN="${RAINDROP_TOKEN:-}"
FORMAT="pretty"  # pretty or json
DELAY=0  # ms delay between requests for rate limiting

# Auto-source token from config if not set
if [[ -z "$TOKEN" && -f ~/.config/raindrop.env ]]; then
  source ~/.config/raindrop.env
fi

usage() {
  cat <<EOF
Raindrop.io Bookmarks CLI

Usage: raindrop.sh [OPTIONS] COMMAND [ARGS]

Commands:
  whoami                      Show authenticated user info
  collections                 List all collections
  create-collection NAME      Create a new collection
  list [COLLECTION_ID]        List bookmarks (default: 0 = all)
  count [COLLECTION_ID]       Count bookmarks in collection
  search QUERY [COLLECTION]   Search bookmarks
  get ID                      Get bookmark by ID
  add URL [COLLECTION_ID]     Add bookmark (default: -1 = Unsorted)
  delete ID                   Delete bookmark
  move ID COLLECTION_ID       Move bookmark to collection
  update ID [OPTIONS]         Update bookmark (--tags, --title, --collection)
  bulk-move IDS COLLECTION    Move multiple bookmarks (comma-separated IDs)
  tags                        List all tags with counts
  suggest URL                 Get AI-suggested tags/title for URL
  list-untagged [COLLECTION]  List bookmarks without tags
  cache ID                    Get permanent copy (Pro only)

Options:
  --token TOKEN    API token (or set RAINDROP_TOKEN)
  --json           Output raw JSON
  --limit N        Max results (default: 25)
  --delay MS       Delay between API calls in ms (for bulk ops)
  --page N         Page number for pagination (0-indexed)
  -h, --help       Show this help

Update Options (for 'update' command):
  --tags TAG1,TAG2    Set tags (comma-separated)
  --title TITLE       Set title
  --collection ID     Move to collection

Collection IDs:
  0   = All bookmarks
  -1  = Unsorted
  -99 = Trash
  N   = Specific collection ID

Examples:
  raindrop.sh collections
  raindrop.sh create-collection "AI Coding"
  raindrop.sh list -1 --limit 50              # List unsorted
  raindrop.sh count -1                         # Count unsorted
  raindrop.sh move 12345 50436390             # Move to collection
  raindrop.sh update 12345 --tags "ai,coding" --collection 50436390
  raindrop.sh bulk-move "123,456,789" 50436390 --delay 100
  raindrop.sh list-untagged -1                 # Untagged in unsorted
EOF
  exit 0
}

die() { echo "Error: $1" >&2; exit 1; }

is_int() {
  [[ "${1:-}" =~ ^-?[0-9]+$ ]]
}

is_uint() {
  [[ "${1:-}" =~ ^[0-9]+$ ]]
}

# Rate limiting helper
rate_limit() {
  if [[ "$DELAY" -gt 0 ]]; then
    sleep "$(echo "scale=3; $DELAY/1000" | bc)"
  fi
}

LIMIT=25
PAGE=0
POSITIONAL=()
UPDATE_TAGS=""
UPDATE_TITLE=""
UPDATE_COLLECTION=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --token) TOKEN="$2"; shift 2 ;;
    --json) FORMAT="json"; shift ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --delay) DELAY="$2"; shift 2 ;;
    --page) PAGE="$2"; shift 2 ;;
    --tags) UPDATE_TAGS="$2"; shift 2 ;;
    --title) UPDATE_TITLE="$2"; shift 2 ;;
    --collection) UPDATE_COLLECTION="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) POSITIONAL+=("$1"); shift ;;
  esac
done
set -- "${POSITIONAL[@]:-}"

[[ -z "$TOKEN" ]] && die "Missing token. Set RAINDROP_TOKEN or use --token"

cmd="${1:-}"; shift || true

api() {
  local method="$1" endpoint="$2"
  shift 2
  rate_limit
  curl -sf -X "$method" \
    -H "Authorization: Bearer $TOKEN" \
    -H "Content-Type: application/json" \
    "$@" "${API}${endpoint}"
}

format_bookmarks() {
  if [[ "$FORMAT" == "json" ]]; then
    cat
  else
    jq -r '.items[] | "[\(.collectionId)] \(.title)\n    \(.link)\n    tags: \(.tags | join(", ") | if . == "" then "-" else . end)\n    id: \(._id)\n"'
  fi
}

format_collections() {
  if [[ "$FORMAT" == "json" ]]; then
    cat
  else
    jq -r '.items[] | "\(.title) (id: \(._id), count: \(.count))"'
  fi
}

case "$cmd" in
  whoami)
    api GET "/user" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '.user | "User: \(.name)\nEmail: \(.email)\nPro: \(.pro)"'; fi
    ;;
  
  collections)
    api GET "/collections" | format_collections
    ;;
  
  create-collection)
    [[ -z "${1:-}" ]] && die "Collection name required"
    name="$1"
    payload=$(jq -cn --arg title "$name" '{title: $title}')
    api POST "/collection" -d "$payload" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Created: \(.item.title)\nID: \(.item._id)"'; fi
    ;;
  
  list)
    collection="${1:-0}"
    is_int "$collection" || die "Collection ID must be an integer"
    api GET "/raindrops/${collection}?perpage=${LIMIT}&page=${PAGE}" | format_bookmarks
    ;;
  
  count)
    collection="${1:-0}"
    if [[ "$collection" == "0" ]]; then
      # For "all", get user stats
      api GET "/user" | jq -r '.user.files.count'
    else
      # For specific collection, get collection info
      if [[ "$collection" == "-1" ]]; then
        # Unsorted - need to query and get count from response
        api GET "/raindrops/-1?perpage=1" | jq -r '.count'
      elif [[ "$collection" == "-99" ]]; then
        api GET "/raindrops/-99?perpage=1" | jq -r '.count'
      else
        is_int "$collection" || die "Collection ID must be an integer"
        api GET "/collection/$collection" | jq -r '.item.count'
      fi
    fi
    ;;
  
  search)
    [[ -z "${1:-}" ]] && die "Search query required"
    query="$1"
    collection="${2:-0}"
    is_int "$collection" || die "Collection ID must be an integer"
    encoded=$(printf '%s' "$query" | jq -sRr @uri)
    api GET "/raindrops/${collection}?search=${encoded}&perpage=${LIMIT}" | format_bookmarks
    ;;
  
  get)
    [[ -z "${1:-}" ]] && die "Bookmark ID required"
    id="$1"
    is_uint "$id" || die "Bookmark ID must be an unsigned integer"
    api GET "/raindrop/$id" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '.item | "Title: \(.title)\nURL: \(.link)\nCollection: \(.collectionId)\nTags: \(.tags | join(", "))\nCreated: \(.created)\nNote: \(.note // "-")\nCache: \(.cache.status // "none")"'; fi
    ;;
  
  add)
    [[ -z "${1:-}" ]] && die "URL required"
    url="$1"
    collection="${2:--1}"
    is_int "$collection" || die "Collection ID must be an integer"
    payload=$(jq -cn --arg link "$url" --argjson collectionId "$collection" '{link: $link, collectionId: $collectionId}')
    api POST "/raindrop" -d "$payload" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Added: \(.item.title)\nID: \(.item._id)"'; fi
    ;;
  
  delete)
    [[ -z "${1:-}" ]] && die "Bookmark ID required"
    id="$1"
    is_uint "$id" || die "Bookmark ID must be an unsigned integer"
    api DELETE "/raindrop/$id" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r 'if .result then "Deleted" else "Failed" end'; fi
    ;;
  
  move)
    [[ -z "${1:-}" ]] && die "Bookmark ID required"
    [[ -z "${2:-}" ]] && die "Collection ID required"
    id="$1"
    collection="$2"
    is_uint "$id" || die "Bookmark ID must be an unsigned integer"
    is_int "$collection" || die "Collection ID must be an integer"
    payload=$(jq -cn --argjson collectionId "$collection" '{collectionId: $collectionId}')
    api PUT "/raindrop/$id" -d "$payload" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Moved: \(.item.title) -> collection \(.item.collectionId)"'; fi
    ;;
  
  update)
    [[ -z "${1:-}" ]] && die "Bookmark ID required"
    id="$1"
    is_uint "$id" || die "Bookmark ID must be an unsigned integer"
    
    if [[ -n "$UPDATE_COLLECTION" ]]; then
      is_int "$UPDATE_COLLECTION" || die "--collection must be an integer"
    fi

    payload=$(jq -cn \
      --arg tags "$UPDATE_TAGS" \
      --arg title "$UPDATE_TITLE" \
      --arg collection "$UPDATE_COLLECTION" \
      '
      (if ($tags | length) > 0 then
        {
          tags: (
            $tags
            | split(",")
            | map(gsub("^\\s+|\\s+$"; ""))
            | map(select(length > 0))
          )
        }
      else {} end)
      +
      (if ($title | length) > 0 then {title: $title} else {} end)
      +
      (if ($collection | length) > 0 then {collectionId: ($collection | tonumber)} else {} end)
      ')

    [[ "$payload" == "{}" ]] && die "No update options provided. Use --tags, --title, or --collection"

    api PUT "/raindrop/$id" -d "$payload" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Updated: \(.item.title)\nTags: \(.item.tags | join(", "))\nCollection: \(.item.collectionId)"'; fi
    ;;
  
  bulk-move)
    [[ -z "${1:-}" ]] && die "Comma-separated bookmark IDs required"
    [[ -z "${2:-}" ]] && die "Target collection ID required"
    ids="$1"
    target_collection="$2"
    source_collection="${3:--1}"  # Default to Unsorted (-1) if not specified

    is_int "$target_collection" || die "Target collection ID must be an integer"
    is_int "$source_collection" || die "Source collection ID must be an integer"

    ids_json=$(jq -cn --arg ids "$ids" '
      $ids
      | split(",")
      | map(gsub("^\\s+|\\s+$"; ""))
      | map(select(length > 0))
      | map(tonumber)
    ')
    payload=$(jq -cn --argjson ids "$ids_json" --argjson target "$target_collection" '{ids: $ids, collection: {"$id": $target}}')

    # Use bulk update API - requires source collection in path, target as collection.$id in body
    api PUT "/raindrops/${source_collection}" -d "$payload" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Moved \(.modified) bookmarks to collection '"$target_collection"'"'; fi
    ;;
  
  tags)
    api GET "/tags" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '.items[] | "\(._id) (\(.count))"'; fi
    ;;
  
  suggest)
    [[ -z "${1:-}" ]] && die "URL required"
    url="$1"
    encoded=$(printf '%s' "$url" | jq -sRr @uri)
    api GET "/import/url/parse?url=${encoded}" | if [[ "$FORMAT" == "json" ]]; then cat; else jq -r '"Title: \(.item.title // "-")\nType: \(.item.type // "-")\nSuggested tags: \(.item.meta.tags // [] | join(", ") | if . == "" then "-" else . end)"'; fi
    ;;
  
  list-untagged)
    collection="${1:--1}"
    is_int "$collection" || die "Collection ID must be an integer"
    # Search for bookmarks and filter those with empty tags
    api GET "/raindrops/${collection}?perpage=${LIMIT}&page=${PAGE}" | \
      if [[ "$FORMAT" == "json" ]]; then
        jq '{items: [.items[] | select(.tags | length == 0)], count: .count}'
      else
        jq -r '.items[] | select(.tags | length == 0) | "[\(.collectionId)] \(.title)\n    \(.link)\n    id: \(._id)\n"'
      fi
    ;;
  
  cache)
    [[ -z "${1:-}" ]] && die "Bookmark ID required"
    id="$1"
    is_uint "$id" || die "Bookmark ID must be an unsigned integer"
    curl -sL -H "Authorization: Bearer $TOKEN" "${API}/raindrop/$id/cache"
    ;;
  
  ""|help)
    usage
    ;;
  
  *)
    die "Unknown command: $cmd. Run with --help for usage."
    ;;
esac
```

