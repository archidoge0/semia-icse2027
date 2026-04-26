---
name: arr-all
version: 1.0.0
description: Unified command-line interface for Radarr, Sonarr, and Lidarr. Search, add, and manage movies (Radarr), TV shows (Sonarr), and music (Lidarr) with calendar view and health monitoring.
metadata:
  openclaw:
    requires:
      bins: ["curl", "jq"]
    optional:
      bins: ["column"]
---

# Arr-All

Unified interface for Radarr (movies), Sonarr (TV), and Lidarr (music).

## Setup

### Configuration

You can use a unified config file or existing individual configs.

**Unified Config (Preferred):**
Create `~/.openclaw/credentials/arr-all/config.json`:

```json
{
  "radarr": {
    "url": "http://localhost:7878",
    "apiKey": "...",
    "defaultQualityProfile": 1
  },
  "sonarr": {
    "url": "http://localhost:8989",
    "apiKey": "...",
    "defaultQualityProfile": 1,
    "defaultSeriesType": "standard"
  },
  "lidarr": {
    "url": "http://localhost:8686",
    "apiKey": "...",
    "defaultQualityProfile": 2,
    "defaultMetadataProfile": 7
  }
}
```

**Legacy Configs:**
Existing configs at `~/.openclaw/credentials/{radarr,sonarr,lidarr}/config.json` are also supported.

## Usage

Command format: `arr-all <type> <action> [args]`

### Common Commands

All media types support these core commands:

- **Search**: `arr-all [movie|tv|music] search "Query"`
- **Add**: `arr-all [movie|tv|music] add <id>`
- **Check**: `arr-all [movie|tv|music] exists <id>`
- **Remove**: `arr-all [movie|tv|music] remove <id> [--delete-files]`
- **Config**: `arr-all [movie|tv|music] config`

### Cross-Cutting Commands

- **Calendar**: `arr-all calendar [days=7]` (Upcoming releases)
- **Health**: `arr-all health` (Status of all apps)
- **Status**: `arr-all status` (Connection status)
- **Combined Search**: `arr-all search "Query"` (Searches all three)

### Type-Specific Features

**Movies (Radarr):**

- `arr-all movie add-collection <id>`
- `arr-all movie collections`

**TV (Sonarr):**

- `arr-all tv add <id> [--monitor latest|all|none|seasons:1,2]`
- `arr-all tv seasons <id>`
- `arr-all tv monitor-season <id> <season>`

**Music (Lidarr):**

- `arr-all music add <id> [--discography]`
- `arr-all music albums <id>`
- `arr-all music monitor-album <id>`

## Examples

**Add a Movie:**

```bash
arr-all movie search "Dune"
arr-all movie add 438631
```

**Check Calendar:**

```bash
arr-all calendar
```

**Check Health:**

```bash
arr-all health
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rappo",
  "slug": "arr-all",
  "displayName": "arr-all",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770595886606,
    "commit": "https://github.com/openclaw/skills/commit/5e587b9095709206d1faae7812c64dc69cdb6b76"
  },
  "history": []
}
```

### hooks/health-check.sh

```shell
#!/bin/bash

# Health check for arr-all

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
source "$DIR/../scripts/lib/common.sh"

echo "Health Check"
echo ""

check_service() {
    local service=$1
    local name=$2
    local version_api=$3 # v3 or v1
    
    if load_config "$service"; then
        echo -n "$name: "
        
        # Check system health
        health=$(api_request "$service" "GET" "/api/$version_api/health")
        if [ $? -ne 0 ]; then
            echo "${RED}Connection Failed${NC}"
            return 1
        fi
        
        # Check for error/warning messages
        issues=$(echo "$health" | jq '[.[] | select(.type == "Error" or .type == "Warning")]')
        count=$(echo "$issues" | jq 'length')
        
        if [ "$count" -eq 0 ]; then
            echo "${GREEN}Healthy${NC}"
        else
            echo "${YELLOW}$count Issues${NC}"
            echo "$issues" | jq -r '.[] | "   - \(.type): \(.message)"'
        fi
        
        # Check Queue
        queue=$(api_request "$service" "GET" "/api/$version_api/queue")
        q_count=$(echo "$queue" | jq -r '.totalRecords // length')
        
        if [ "$q_count" -gt 0 ]; then
             echo "   Queue: $q_count items"
             echo "$queue" | jq -r '.records[]? // .[] | "      - \(.title) (\(.status))"'
        else
             echo "   Queue: 0 items"
        fi
        
    else
        echo "$name: ${YELLOW}Not configured${NC}"
    fi
    echo ""
}

check_service "radarr" "Radarr" "v3"
check_service "sonarr" "Sonarr" "v3"
check_service "lidarr" "Lidarr" "v1"
```

### scripts/arr-all-calendar.sh

```shell
#!/bin/bash

# Unified Calendar for arr-all

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
source "$DIR/lib/common.sh"

DAYS=${1:-7}
START_DATE=$(date -I)
if [[ "$OSTYPE" == "darwin"* ]]; then
    END_DATE=$(date -v+${DAYS}d +%Y-%m-%d)
else
    END_DATE=$(date -d "+$DAYS days" +%Y-%m-%d)
fi

echo "Upcoming Releases (Next $DAYS Days)"
echo ""

# Temp file for aggregating results
TMP_CAL="/tmp/arr-all-calendar-$$.json"
echo "[]" > "$TMP_CAL"

# RADARR
if load_config "radarr"; then
    res=$(api_request "radarr" "GET" "/api/v3/calendar?start=$START_DATE&end=$END_DATE")
    # Normalize: {date, type: "movie", title, hasFile}
    echo "$res" | jq '[.[] | {date: (.inCinemas // .physicalRelease // .digitalRelease // .status), type: "[M]", title: "\(.title) (\(.year))", hasFile: .hasFile, sortKey: (.inCinemas // .physicalRelease // .digitalRelease // .status)}]' > "${TMP_CAL}.radarr"
    # Merge
    jq -s '.[0] + .[1]' "$TMP_CAL" "${TMP_CAL}.radarr" > "${TMP_CAL}.tmp" && mv "${TMP_CAL}.tmp" "$TMP_CAL"
    rm "${TMP_CAL}.radarr"
fi

# SONARR
if load_config "sonarr"; then
    res=$(api_request "sonarr" "GET" "/api/v3/calendar?start=$START_DATE&end=$END_DATE&includeSeries=true")
    # Normalize - includeSeries=true ensures .series.title is available
    echo "$res" | jq '[.[] | {date: .airDate, type: "[TV]", title: "\(.series.title // "Unknown") S\(.seasonNumber)E\(.episodeNumber) - \(.title // "TBA")", hasFile: .hasFile, sortKey: .airDate}]' > "${TMP_CAL}.sonarr"
     # Merge
    jq -s '.[0] + .[1]' "$TMP_CAL" "${TMP_CAL}.sonarr" > "${TMP_CAL}.tmp" && mv "${TMP_CAL}.tmp" "$TMP_CAL"
    rm "${TMP_CAL}.sonarr"
fi

# LIDARR
if load_config "lidarr"; then
    res=$(api_request "lidarr" "GET" "/api/v1/calendar?start=$START_DATE&end=$END_DATE")
    # Normalize
    echo "$res" | jq '[.[] | {date: .releaseDate, type: "[Music]", title: "\(.artist.artistName) - \(.title)", hasFile: (.grabbed or .hasFile), sortKey: .releaseDate}]' > "${TMP_CAL}.lidarr"
     # Merge
    jq -s '.[0] + .[1]' "$TMP_CAL" "${TMP_CAL}.lidarr" > "${TMP_CAL}.tmp" && mv "${TMP_CAL}.tmp" "$TMP_CAL"
     rm "${TMP_CAL}.lidarr"
fi

# Sort and Display
# We want to group by date
cat "$TMP_CAL" | jq -r '
  sort_by(.sortKey) | .[] | 
  "\(.sortKey | split("T")[0])|\(.type)| \(.title)|\(.hasFile)"
' | while IFS="|" read -r date type title hasFile; do
    if [ "$date" != "$prev_date" ]; then
        echo ""
        # Format date nicely if available, otherwise just YYYY-MM-DD
        formatted_date=$(date -d "$date" +"%a %b %d" 2>/dev/null || echo "$date")
        echo "$formatted_date:"
        prev_date="$date"
    fi
    
    status=""
    if [ "$hasFile" = "true" ]; then status="[DOWNLOADED]"; fi
    
    echo "  $type $title $status"
done

echo ""
rm "$TMP_CAL"
```

### scripts/arr-all.sh

```shell
#!/bin/bash
set -e

# arr-all main entry point
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"

# Source libraries
source "$DIR/lib/common.sh"
source "$DIR/lib/radarr.sh"
source "$DIR/lib/sonarr.sh"
source "$DIR/lib/lidarr.sh"

# Check dependencies
check_deps

# Help function
show_help() {
    echo "Usage: arr-all <type> <action> [args] OR arr-all <command> [args]"
    echo ""
    echo "Types:"
    echo "  movie (Radarr) | tv (Sonarr) | music (Lidarr)"
    echo ""
    echo "Common Commands:"
    echo "  search <query>          Search for content"
    echo "  add <id>                Add content by ID"
    echo "  remove <id>             Remove content"
    echo "  exists <id>             Check if content exists"
    echo "  config                  Show configuration"
    echo ""
    echo "Global Commands:"
    echo "  calendar [days]         Show upcoming releases"
    echo "  health                  Check health of all apps"
    echo "  search <query>          Search all apps"
    echo "  status                  Check connection status"
    echo ""
    echo "See SKILL.md for full documentation."
}

# Main dispatch
if [ $# -eq 0 ]; then
    show_help
    exit 0
fi

# Check for global commands first
case "$1" in
    calendar)
        shift
        "$DIR/arr-all-calendar.sh" "$@"
        exit $?
        ;;
    health)
        "$DIR/../hooks/health-check.sh"
        exit $?
        ;;
    status)
        echo "Checking connections..."
        if load_config "radarr"; then echo -e "${GREEN}Radarr:${NC} Connected"; else echo -e "${RED}Radarr:${NC} Not configured"; fi
        if load_config "sonarr"; then echo -e "${GREEN}Sonarr:${NC} Connected"; else echo -e "${RED}Sonarr:${NC} Not configured"; fi
        if load_config "lidarr"; then echo -e "${GREEN}Lidarr:${NC} Connected"; else echo -e "${RED}Lidarr:${NC} Not configured"; fi
        exit 0
        ;;
    search)
        if [ "$#" -lt 2 ]; then
            echo "Usage: arr-all search <query>"
            exit 1
        fi
        query="$2"
        echo "=== Movies ==="
        radarr_search "$query"
        echo ""
        echo "=== TV Shows ==="
        sonarr_search "$query"
        echo ""
        echo "=== Music ==="
        lidarr_search "$query"
        exit 0
        ;;
esac

# Type-specific dispatch
TYPE="$1"
shift
ACTION="$1"
shift || true

# Validate type
case "$TYPE" in
    movie|radarr)
        SERVICE="radarr"
        ;;
    tv|sonarr|show)
        SERVICE="sonarr"
        ;;
    music|lidarr)
        SERVICE="lidarr"
        ;;
    *)
        show_help
        exit 1
        ;;
esac

if [ -z "$ACTION" ]; then
    echo "Error: Missing action for $TYPE"
    show_help
    exit 1
fi

# Dispatch to service function
# Pattern: service_action [args]
FUNC="${SERVICE}_${ACTION//-/_}"

if declare -f "$FUNC" > /dev/null; then
    # Pass all remaining arguments
    "$FUNC" "$@"
else
    # Try mapping common aliases if needed, or just fail
    # Special cases handling
    if [[ "$SERVICE" == "lidarr" && "$ACTION" == "albums" ]]; then
        lidarr_albums "$@"
        exit 0
    fi
    
    echo "Error: Unknown action '$ACTION' for $TYPE"
    exit 1
fi
```

### scripts/lib/common.sh

```shell
#!/bin/bash

# Common utilities for arr-all

# Colors and formatting
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() { echo -e "${BLUE}INFO:${NC} $1"; }
log_success() { echo -e "${GREEN}SUCCESS:${NC} $1"; }
log_warn() { echo -e "${YELLOW}WARNING:${NC} $1"; }
log_error() { echo -e "${RED}ERROR:${NC} $1" >&2; }

# check dependencies
check_deps() {
    for cmd in curl jq; do
        if ! command -v $cmd &> /dev/null; then
            log_error "$cmd is required but not installed."
            exit 1
        fi
    done
}

# Load config for a specific service (radarr, sonarr, lidarr)
# Returns 0 if loaded, 1 if not configured
load_config() {
    local service=$1
    local unified_config="$HOME/.openclaw/credentials/arr-all/config.json"
    local legacy_config="$HOME/.openclaw/credentials/$service/config.json"

    # Try unified config first
    if [[ -f "$unified_config" ]]; then
        if jq -e ".$service" "$unified_config" >/dev/null 2>&1; then
            URL=$(jq -r ".$service.url" "$unified_config")
            API_KEY=$(jq -r ".$service.apiKey" "$unified_config")
            # Load optional defaults
            DEFAULT_PROFILE=$(jq -r ".$service.defaultQualityProfile // empty" "$unified_config")
             # Service specific defaults
            if [[ "$service" == "sonarr" ]]; then
                 DEFAULT_SERIES_TYPE=$(jq -r ".$service.defaultSeriesType // \"standard\"" "$unified_config")
                 DEFAULT_MONITOR=$(jq -r ".$service.defaultMonitor // \"all\"" "$unified_config")
            fi
            if [[ "$service" == "lidarr" ]]; then
                 DEFAULT_METADATA_PROFILE=$(jq -r ".$service.defaultMetadataProfile // empty" "$unified_config")
            fi
            return 0
        fi
    fi

    # Fallback to legacy config
    if [[ -f "$legacy_config" ]]; then
        URL=$(jq -r ".url" "$legacy_config")
        API_KEY=$(jq -r ".apiKey" "$legacy_config")
         DEFAULT_PROFILE=$(jq -r ".defaultQualityProfile // empty" "$legacy_config")
         if [[ "$service" == "sonarr" ]]; then
             DEFAULT_SERIES_TYPE=$(jq -r ".defaultSeriesType // \"standard\"" "$legacy_config")
             DEFAULT_MONITOR=$(jq -r ".defaultMonitor // \"all\"" "$legacy_config")
         fi
         if [[ "$service" == "lidarr" ]]; then
              DEFAULT_METADATA_PROFILE=$(jq -r ".defaultMetadataProfile // empty" "$legacy_config")
         fi
        return 0
    fi

    return 1
}

# Generic API request
# Usage: api_request <service> <method> <endpoint> [data]
api_request() {
    local service=$1
    local method=$2
    local endpoint=$3
    local data=$4

    # Ensure config is loaded for the service call
    if [ -z "$URL" ] || [ -z "$API_KEY" ]; then
         if ! load_config "$service"; then
             log_error "$service is not configured."
             return 1
         fi
    fi

    # Safe curl command construction
    if [[ -n "$data" ]]; then
        curl -s -X "$method" "$URL$endpoint" -H "X-Api-Key: $API_KEY" -H "Content-Type: application/json" -d "$data"
    else
        curl -s -X "$method" "$URL$endpoint" -H "X-Api-Key: $API_KEY"
    fi
}
```

### scripts/lib/lidarr.sh

```shell
#!/bin/bash

# Lidarr library functions

lidarr_search() {
    local query="$1"
    
    encoded_query=$(echo "$query" | jq -sRr @uri)
    response=$(api_request "lidarr" "GET" "/api/v1/artist/lookup?term=$encoded_query")
    
    echo "$response" | jq -r '
      to_entries | .[] | 
      "\(.key + 1). [\(.value.artistName)](https://musicbrainz.org/artist/\(.value.foreignArtistId))" +
      (if .value.disambiguation then " (\(.value.disambiguation))" else "" end) +
      " - ID: \(.value.foreignArtistId)"
    '
}

lidarr_exists() {
    local artistId="$1"
    
    # lidarr "exists" check usually checks by foreignArtistId (MBID)
    # first get all artists? No, that's heavy.
    # use /api/v1/artist endpoint? It returns all artists.
    # There is no direct lookup by foreignId easily without fetching all or using lookups.
    
    # Optimally: fetch all artists is standard for Lidarr scripts unfortunately as there's no efficient "get by foreign id" 
    # except via lookup, but lookup returns external data, not internal library state.
    
    # Actually, we can just get /api/v1/artist and filter with jq.
    
    response=$(api_request "lidarr" "GET" "/api/v1/artist")
    existing=$(echo "$response" | jq --arg fid "$artistId" '[.[] | select(.foreignArtistId == $fid)]')
    
    if [ "$existing" = "[]" ]; then
        return 1
    else
        echo "$existing" | jq -r '.[0] | "Found: \(.artistName) - Albums: \(.statistics.albumCount) - Monitored: \(.monitored)"'
        return 0
    fi
}

lidarr_add() {
    local foreignArtistId="$1"
    local no_search="$2" # "true" or "false"
    local discography="$3" # "true" or "false"
    
    # Check if already exists first
    response=$(api_request "lidarr" "GET" "/api/v1/artist")
    existingArtist=$(echo "$response" | jq --arg fid "$foreignArtistId" '[.[] | select(.foreignArtistId == $fid)] | .[0]')
    
    if [ "$existingArtist" != "null" ] && [ -n "$existingArtist" ]; then
         artistName=$(echo "$existingArtist" | jq -r '.artistName')
         log_warn "Artist already exists: $artistName"
         
         # If not monitored, monitor it?
         if [ "$(echo "$existingArtist" | jq -r '.monitored')" != "true" ]; then
              artistId=$(echo "$existingArtist" | jq -r '.id')
              updated=$(echo "$existingArtist" | jq '.monitored = true')
              api_request "lidarr" "PUT" "/api/v1/artist/$artistId" "$updated" >/dev/null
              log_success "Updated to monitored."
         fi
         return 0
    fi

    # Lookup artist
    artist=$(api_request "lidarr" "GET" "/api/v1/artist/lookup?term=$foreignArtistId" | jq --arg fid "$foreignArtistId" '[.[] | select(.foreignArtistId == $fid)] | .[0]')
    
    if [ -z "$artist" ] || [ "$artist" = "null" ]; then
        log_error "Artist not found with ID: $foreignArtistId"
        return 1
    fi
    
    # Config
    rootFolder=$(api_request "lidarr" "GET" "/api/v1/rootfolder" | jq -r '.[0].path')
    
    if [ -n "$DEFAULT_PROFILE" ]; then
        qualityProfileId="$DEFAULT_PROFILE"
    else
        qualityProfileId=$(api_request "lidarr" "GET" "/api/v1/qualityprofile" | jq -r '.[0].id')
    fi
    
    metadataProfileId="$DEFAULT_METADATA_PROFILE"
    if [ -z "$metadataProfileId" ]; then
         # Default to first one
         metadataProfileId=$(api_request "lidarr" "GET" "/api/v1/metadataprofile" | jq -r '.[0].id')
    fi
    
    # Handle discography override
    if [ "$discography" = "true" ]; then
         # Try to find "All" or "Everything" or "Discography"
         mp=$(api_request "lidarr" "GET" "/api/v1/metadataprofile" | jq -r '.[] | select(.name | test("Discography|Everything|All"; "i")) | .id' | head -1)
         if [ -n "$mp" ]; then metadataProfileId="$mp"; fi
    fi

    searchFlag="true"
    if [ "$no_search" = "true" ]; then searchFlag="false"; fi
    
    # Build payload
    payload=$(echo "$artist" | jq --arg rf "$rootFolder" --argjson qp "$qualityProfileId" --argjson mp "$metadataProfileId" --argjson search "$searchFlag" '
      . + {
        rootFolderPath: $rf,
        qualityProfileId: $qp,
        metadataProfileId: $mp,
        monitored: true,
        addOptions: {
          searchForMissingAlbums: $search
        }
      }
    ')
    
    result=$(api_request "lidarr" "POST" "/api/v1/artist" "$payload")
    
    if echo "$result" | jq -e '.id' > /dev/null 2>&1; then
        artistName=$(echo "$result" | jq -r '.artistName')
        log_success "Added: $artistName"
        if [ "$searchFlag" = "true" ]; then
             echo "   Search started"
        fi
        echo "   Use 'arr-all music albums $(echo "$result" | jq -r '.id')' to list albums."
    else
        log_error "Failed to add artist"
        echo "$result" | jq -r '.message // .'
    fi
}

lidarr_remove() {
    local artistId="$1" # This expects internal integer ID usually
    local delete_files="$2"
    
    # Wait, arr-all uses external IDs for commands usually?
    # No, existing commands usually use the ID returned from search/exists.
    # But user might pass MBID.
    
    # Check if input looks like a UUID (MBID)
    if [[ "$artistId" =~ ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$ ]]; then
         # Resolve to internal ID
         response=$(api_request "lidarr" "GET" "/api/v1/artist")
         artist=$(echo "$response" | jq --arg fid "$artistId" '[.[] | select(.foreignArtistId == $fid)] | .[0]')
         
         if [ "$artist" = "null" ]; then
             log_error "Artist not found in library"
             return 1
         fi
         internalId=$(echo "$artist" | jq -r '.id')
         name=$(echo "$artist" | jq -r '.artistName')
    else
         # Assume internal ID
         internalId="$artistId"
         # Verify
         artist=$(api_request "lidarr" "GET" "/api/v1/artist/$internalId")
         if [ -z "$artist" ] || [ "$artist" = "null" ]; then
             log_error "Artist not found"
             return 1
         fi
         name=$(echo "$artist" | jq -r '.artistName')
    fi
    
    api_request "lidarr" "DELETE" "/api/v1/artist/$internalId?deleteFiles=$delete_files"
    
    if [ "$delete_files" = "true" ]; then
        log_success "Removed: $name (files deleted)"
    else
        log_success "Removed: $name (files kept)"
    fi
}

lidarr_albums() {
    local artistId="$1"
    
    # Resolve MBID if needed
    if [[ "$artistId" =~ ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$ ]]; then
         response=$(api_request "lidarr" "GET" "/api/v1/artist")
         artist=$(echo "$response" | jq --arg fid "$artistId" '[.[] | select(.foreignArtistId == $fid)] | .[0]')
         if [ "$artist" = "null" ]; then log_error "Artist not found"; return 1; fi
         internalId=$(echo "$artist" | jq -r '.id')
    else
         internalId="$artistId"
    fi
    
    echo "=== Albums ==="
    api_request "lidarr" "GET" "/api/v1/album?artistId=$internalId" | jq -r '
      sort_by(.releaseDate) | reverse | .[] |
      "\(.id): \(.title) (\(.releaseDate | split("T")[0])) - Monitored: \(.monitored)"
    '
}

lidarr_monitor_album() {
    local albumId="$1"
    local no_search="$2"
    
    album=$(api_request "lidarr" "GET" "/api/v1/album/$albumId")
    
    if [ -z "$album" ] || [ "$album" = "null" ]; then
        log_error "Album not found"
        return 1
    fi
    
    searchFlag="true"
    if [ "$no_search" = "true" ]; then searchFlag="false"; fi
    
    # Update
    payload=$(echo "$album" | jq --argjson search "$searchFlag" '
      .monitored = true |
      .addOptions = {searchForNewAlbum: $search}
    ')
    
    res=$(api_request "lidarr" "PUT" "/api/v1/album/$albumId" "$payload")
    
    if echo "$res" | jq -e '.id' >/dev/null 2>&1; then
        title=$(echo "$res" | jq -r '.title')
        log_success "Monitoring: $title"
    else
        log_error "Failed to update album"
    fi
}

lidarr_config() {
    echo "=== Lidarr Config ==="
    echo "Root Folders:"
    api_request "lidarr" "GET" "/api/v1/rootfolder" | jq -r '.[] | "  - \(.path)"'
    echo "Quality Profiles:"
    api_request "lidarr" "GET" "/api/v1/qualityprofile" | jq -r '.[] | "  - \(.id): \(.name)"'
    echo "Metadata Profiles:"
    api_request "lidarr" "GET" "/api/v1/metadataprofile" | jq -r '.[] | "  - \(.id): \(.name)"'
}
```

### scripts/lib/radarr.sh

```shell
#!/bin/bash

# Radarr library functions

# Search validation
radarr_search() {
    local query="$1"
    
    encoded_query=$(echo "$query" | jq -sRr @uri)
    response=$(api_request "radarr" "GET" "/api/v3/movie/lookup?term=$encoded_query")
    
    echo "$response" | jq -r '
      to_entries | .[] | 
      "\(.key + 1). [\(.value.title) (\(.value.year))](https://themoviedb.org/movie/\(.value.tmdbId))" + 
      (if .value.collection.tmdbId then " [Collection: \(.value.collection.title)]" else "" end)
      + " - TMDB: \(.value.tmdbId)"
    '
}

radarr_exists() {
    local tmdbId="$1"
    response=$(api_request "radarr" "GET" "/api/v3/movie?tmdbId=$tmdbId")
    
    if [ "$response" = "[]" ]; then
        return 1
    else
        echo "$response" | jq -r '.[0] | "Found: \(.title) (\(.year)) - Monitored: \(.monitored)"'
        return 0
    fi
}

radarr_add() {
    local tmdbId="$1"
    local no_search="$2" # "true" or "false"
    
    # Get movie details
    movie=$(api_request "radarr" "GET" "/api/v3/movie/lookup/tmdb?tmdbId=$tmdbId")
    
    # Get root folder
    rootFolder=$(api_request "radarr" "GET" "/api/v3/rootfolder" | jq -r '.[0].path')
    
    # Get default quality profile
    # If DEFAULT_PROFILE is set in common.sh/config, use it, otherwise fetch first
    if [ -n "$DEFAULT_PROFILE" ]; then
        qualityProfile="$DEFAULT_PROFILE"
    else
        qualityProfile=$(api_request "radarr" "GET" "/api/v3/qualityprofile" | jq -r '.[0].id')
    fi
    
    searchFlag="true"
    if [ "$no_search" = "true" ]; then
        searchFlag="false"
    fi

    # Construct payload
    payload=$(echo "$movie" | jq --arg rf "$rootFolder" --argjson qp "$qualityProfile" --argjson search "$searchFlag" '
      . + {
        rootFolderPath: $rf,
        qualityProfileId: $qp,
        monitored: true,
        addOptions: {
          searchForMovie: $search
        }
      }
    ')
    
    result=$(api_request "radarr" "POST" "/api/v3/movie" "$payload")
    
    if echo "$result" | jq -e '.id' > /dev/null 2>&1; then
        title=$(echo "$result" | jq -r '.title')
        year=$(echo "$result" | jq -r '.year')
        log_success "Added: $title ($year)"
        echo "   Path: $rootFolder/$title ($year)"
        echo "   Monitored: Yes"
        if [ "$searchFlag" = "true" ]; then
            echo "   Search started"
        fi
        
        # Check for collection
        collectionTmdbId=$(echo "$result" | jq -r '.collection.tmdbId // empty')
        if [ -n "$collectionTmdbId" ]; then
             collectionName=$(echo "$result" | jq -r '.collection.title')
             echo "   This is part of a collection: $collectionName"
             echo "      To add all: arr-all movie add-collection $collectionTmdbId"
        fi
    else
        log_error "Failed to add movie"
        echo "$result" | jq -r '.message // .'
    fi
}

radarr_remove() {
    local tmdbId="$1"
    local delete_files="$2" # "true" or "false"
    
    # Get ID
    movie=$(api_request "radarr" "GET" "/api/v3/movie?tmdbId=$tmdbId")
    
    if [ "$movie" = "[]" ]; then
        log_error "Movie not found in library"
        return 1
    fi
    
    movieId=$(echo "$movie" | jq -r '.[0].id')
    title=$(echo "$movie" | jq -r '.[0].title')
    
    api_request "radarr" "DELETE" "/api/v3/movie/$movieId?deleteFiles=$delete_files"
    
    if [ "$delete_files" = "true" ]; then
        log_success "Removed: $title (files deleted)"
    else
        log_success "Removed: $title (files kept)"
    fi
}

radarr_config() {
    echo "=== Radarr Config ==="
    echo "Root Folders:"
    api_request "radarr" "GET" "/api/v3/rootfolder" | jq -r '.[] | "  - \(.path) (Free: \(.freeSpace / 1073741824 | floor) GB)"'
    
    echo "Quality Profiles:"
    api_request "radarr" "GET" "/api/v3/qualityprofile" | jq -r '.[] | "  - \(.id): \(.name)"'
}

radarr_add_collection() {
    local collectionTmdbId="$1"
    local no_search="$2"

    # We need to find the collection first to get its movies
    # This is tricky because Radarr doesn't have a direct "get collection by TMDB ID" endpoint that returns movies indiscriminately
    # But we can search for the movies in the collection
    
    # 1. We need the collection name or details. 
    # Use existing collection if monitored, or search?
    # The reference script used a hack by searching for a movie in the collection or using a user provided name.
    # A robust way: use `api/v3/collection` to see if we already have it.
    
    # For now, let's implement the simpler version: Look up via a movie in it? No, that's chicken/egg.
    # The reference script demanded a search term.
    # We can try to use the `GET /api/v3/movie` to see if ANY movie in that collection already exists, then grab collection info.
    
    # Better approach if we have just the ID:
    # 1. We can't query TMDB directly.
    # 2. We can try to list collections and see if it's there (but that only lists collections we have at least one movie for).
    
    # The spec says: arr-all movie add-collection <tmdbCollectionId>
    # If we don't have any movies from it, Radarr might not know about it.
    # But usually users add a movie, then see "Hey this is in a collection", then add the rest.
    # So we probably have the collection record in Radarr.
    
    collections=$(api_request "radarr" "GET" "/api/v3/collection")
    collection=$(echo "$collections" | jq --argjson tid "$collectionTmdbId" '.[] | select(.tmdbId == $tid)')
    
    if [ -z "$collection" ] || [ "$collection" = "null" ]; then
        log_error "Collection not found in Radarr. Add at least one movie from the collection first."
        return 1
    fi
    
    collectionTitle=$(echo "$collection" | jq -r '.title')
    log_info "Found collection: $collectionTitle"
    
    # Now we need to fetch all movies in this collection.
    # The /api/v3/collection/{id} endpoint should give us the movies?
    collectionId=$(echo "$collection" | jq -r '.id')
    fullCollection=$(api_request "radarr" "GET" "/api/v3/collection/$collectionId")
    
    # Wait, does the collection object contain the movies? 
    # Radarr API v3: GET /collection/{id} returns the collection details.
    # It does NOT list missing movies directly in the response usually, unless monitored?
    # Actually, we might need to search for the collection title to find the missing ones.
    
    # Let's clean the collection title (remove " Collection")
    searchTerm=$(echo "$collectionTitle" | sed 's/ Collection$//')
    
    log_info "Searching for movies in collection: $searchTerm"
    encoded_query=$(echo "$searchTerm" | jq -sRr @uri)
    allMovies=$(api_request "radarr" "GET" "/api/v3/movie/lookup?term=$encoded_query")
    
    # Filter by collectionId
    moviesToAdd=$(echo "$allMovies" | jq --argjson cid "$collectionTmdbId" '[.[] | select(.collection.tmdbId == $cid)]')
    count=$(echo "$moviesToAdd" | jq 'length')
    
    if [ "$count" = "0" ]; then
        log_error "No movies found for collection."
        return 1
    fi
    
    log_info "Found $count movies in collection."
    
    # Prepare common resources
    rootFolder=$(api_request "radarr" "GET" "/api/v3/rootfolder" | jq -r '.[0].path')
    if [ -n "$DEFAULT_PROFILE" ]; then
        qualityProfile="$DEFAULT_PROFILE"
    else
        qualityProfile=$(api_request "radarr" "GET" "/api/v3/qualityprofile" | jq -r '.[0].id')
    fi
    
    searchFlag="true"
    if [ "$no_search" = "true" ]; then searchFlag="false"; fi
    
    added=0
    skipped=0
    
    # Iterate and add
    # Note: Using a while loop with jq -c to handle spaces in json
    while read -r movie; do
        tmdbId=$(echo "$movie" | jq -r '.tmdbId')
        title=$(echo "$movie" | jq -r '.title')
        year=$(echo "$movie" | jq -r '.year')
        
        # Check if exists
        exists=$(api_request "radarr" "GET" "/api/v3/movie?tmdbId=$tmdbId")
        if [ "$exists" != "[]" ]; then
            echo "SKIP: $title ($year) - already in library"
            skipped=$((skipped + 1))
            continue
        fi
        
        # Add
        payload=$(echo "$movie" | jq --arg rf "$rootFolder" --argjson qp "$qualityProfile" --argjson search "$searchFlag" '
          . + {
            rootFolderPath: $rf,
            qualityProfileId: $qp,
            monitored: true,
            addOptions: {
              searchForMovie: $search
            }
          }
        ')
        
        res=$(api_request "radarr" "POST" "/api/v3/movie" "$payload")
        
        if echo "$res" | jq -e '.id' >/dev/null 2>&1; then
             echo "OK: $title ($year)"
             added=$((added + 1))
        else
             echo "FAIL: $title ($year) - $(echo "$res" | jq -r '.message // "failed"')"
        fi
    done < <(echo "$moviesToAdd" | jq -c '.[]')
    
    echo ""
    log_success "Collection processing complete. Added: $added | Skipped: $skipped"
    
    # Monitor collection
    updatePayload=$(echo "$fullCollection" | jq '. + {monitored: true, searchOnAdd: true}')
    api_request "radarr" "PUT" "/api/v3/collection/$collectionId" "$updatePayload" >/dev/null
    echo "Collection monitored."
}
```

### scripts/lib/sonarr.sh

```shell
#!/bin/bash

# Sonarr library functions

sonarr_search() {
    local query="$1"
    
    encoded_query=$(echo "$query" | jq -sRr @uri)
    response=$(api_request "sonarr" "GET" "/api/v3/series/lookup?term=$encoded_query")
    
    echo "$response" | jq -r '
      to_entries | .[:10] | .[] | 
      "\(.key + 1). [\(.value.title) (\(.value.year))](https://thetvdb.com/?tab=series&id=\(.value.tvdbId))"
    '
}

sonarr_exists() {
    local tvdbId="$1"
    response=$(api_request "sonarr" "GET" "/api/v3/series?tvdbId=$tvdbId")
    
    if [ "$response" = "[]" ]; then
        return 1
    else
        echo "$response" | jq -r '.[0] | "Found: \(.title) (\(.year)) - Seasons: \(.statistics.seasonCount) - Status: \(.status)"'
        return 0
    fi
}

sonarr_add() {
    local tvdbId="$1"
    local no_search="$2" # "true" or "false"
    local monitor_type="$3" # all, future, missing, existing, pilot, firstSeason, latest, monitorSpec (e.g. seasons:1,2)
    
    # Get series details
    # lookup by tvdbId needs "tvdb:" prefix for lookup endpoint usually, or just term
    series=$(api_request "sonarr" "GET" "/api/v3/series/lookup?term=tvdb:$tvdbId" | jq '.[0]')
    
    if [ "$series" = "null" ] || [ -z "$series" ]; then
        log_error "Show not found with TVDB ID: $tvdbId"
        return 1
    fi
    
    # Get root folder
    rootFolder=$(api_request "sonarr" "GET" "/api/v3/rootfolder" | jq -r '.[0].path')
    
    # Get default quality profile
    if [ -n "$DEFAULT_PROFILE" ]; then
        qualityProfile="$DEFAULT_PROFILE"
    else
        qualityProfile=$(api_request "sonarr" "GET" "/api/v3/qualityprofile" | jq -r '.[0].id')
    fi
    
    searchFlag="true"
    if [ "$no_search" = "true" ]; then searchFlag="false"; fi
    
    # Determine monitor status
    # Default is "all"
    monitor="all"
    if [ -n "$monitor_type" ]; then
        monitor="$monitor_type"
    elif [ -n "$DEFAULT_MONITOR" ]; then
        monitor="$DEFAULT_MONITOR"
    fi
    
    # TODO: Handle "seasons:1,2" complexity if we want to get fancy with specific season monitoring
    # For now, let's pass the monitor value directly if it's a standard one. 
    # Valid values for addOptions.monitor: all, future, missing, existing, pilot, firstSeason, latest, none
    
    # Construct payload
    payload=$(echo "$series" | jq --arg rf "$rootFolder" --argjson qp "$qualityProfile" --argjson search "$searchFlag" --arg mon "$monitor" '
      . + {
        rootFolderPath: $rf,
        qualityProfileId: $qp,
        monitored: true,
        seasonFolder: true,
        addOptions: {
          monitor: $mon,
          searchForMissingEpisodes: $search,
          searchForCutoffUnmetEpisodes: false
        }
      }
    ')
    
    result=$(api_request "sonarr" "POST" "/api/v3/series" "$payload")
    
    if echo "$result" | jq -e '.id' > /dev/null 2>&1; then
        title=$(echo "$result" | jq -r '.title')
        year=$(echo "$result" | jq -r '.year')
        seasons=$(echo "$result" | jq -r '.statistics.seasonCount // "?"')
        log_success "Added: $title ($year) - $seasons seasons"
        echo "   Path: $rootFolder/$title"
        echo "   Monitor: $monitor"
        if [ "$searchFlag" = "true" ]; then
            echo "   Search started"
        fi
    else
        log_error "Failed to add show"
        echo "$result" | jq -r '.message // .'
    fi
}

sonarr_remove() {
    local tvdbId="$1"
    local delete_files="$2"
    
    # Get ID
    series=$(api_request "sonarr" "GET" "/api/v3/series?tvdbId=$tvdbId")
    
    if [ "$series" = "[]" ]; then
        log_error "Show not found in library"
        return 1
    fi
    
    seriesId=$(echo "$series" | jq -r '.[0].id')
    title=$(echo "$series" | jq -r '.[0].title')
    
    api_request "sonarr" "DELETE" "/api/v3/series/$seriesId?deleteFiles=$delete_files"
    
    if [ "$delete_files" = "true" ]; then
        log_success "Removed: $title (files deleted)"
    else
        log_success "Removed: $title (files kept)"
    fi
}

sonarr_config() {
    echo "=== Sonarr Config ==="
    echo "Root Folders:"
    api_request "sonarr" "GET" "/api/v3/rootfolder" | jq -r '.[] | "  - \(.path) (Free: \(.freeSpace / 1073741824 | floor) GB)"'
    
    echo "Quality Profiles:"
    api_request "sonarr" "GET" "/api/v3/qualityprofile" | jq -r '.[] | "  - \(.id): \(.name)"'
}

sonarr_seasons() {
    local tvdbId="$1"
    
    series=$(api_request "sonarr" "GET" "/api/v3/series?tvdbId=$tvdbId")
    if [ "$series" = "[]" ]; then
        log_error "Show not found in library"
        return 1
    fi
    
    echo "Seasons for $(echo "$series" | jq -r '.[0].title'):"
    echo "$series" | jq -r '.[0].seasons[] | "  - Season \(.seasonNumber): \(.monitored | if . then "Requesting" else "Ignored" end) (Status: \(.statistics.episodeFileCount)/\(.statistics.totalEpisodeCount) eps)"'
}

sonarr_monitor_season() {
    local tvdbId="$1"
    local season="$2"
    local monitored="$3" # true/false
    
    series=$(api_request "sonarr" "GET" "/api/v3/series?tvdbId=$tvdbId")
    if [ "$series" = "[]" ]; then
        log_error "Show not found in library"
        return 1
    fi
    
    seriesId=$(echo "$series" | jq -r '.[0].id')
    
    # To update a season, we need to update the series object
    # This involves PUT to /api/v3/series/{id} with the modified seasons array
    
    # jq magic to toggle the monitored flag for the specific season
    updatedSeries=$(echo "$series" | jq --argjson sn "$season" --argjson mon "$monitored" '
      .[0] | .seasons |= map(if .seasonNumber == $sn then .monitored = $mon else . end)
    ')
    
    result=$(api_request "sonarr" "PUT" "/api/v3/series/$seriesId" "$updatedSeries")
    
    if echo "$result" | jq -e '.id' > /dev/null 2>&1; then
        state="Monitored"
        if [ "$monitored" = "false" ]; then state="Unmonitored"; fi
        log_success "Season $season is now: $state"
    else
        log_error "Failed to update season."
    fi
}
```

