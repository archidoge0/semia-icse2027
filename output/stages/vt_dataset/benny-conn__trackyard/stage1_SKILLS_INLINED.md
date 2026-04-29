---
name: trackyard
description: Search and download licensed music from Trackyard's AI-powered catalog. Use for finding background music for videos, social content, podcasts, or any project needing royalty-free tracks. Supports natural language search ("upbeat electronic for tech video"), smart audio trimming to exact durations with hit-point alignment, and filtering by genre, mood, BPM, vocals, energy, and instruments.
homepage: https://trackyard.com
metadata: {"openclaw":{"emoji":"🎵","requires":{"bins":["curl","jq"],"env":["TRACKYARD_API_KEY"]},"primaryEnv":"TRACKYARD_API_KEY"}}
---

# Trackyard Music API

Trackyard gives you instant access to tens of thousands of curated tracks — every song 100% legally cleared for social media, YouTube, podcasts, and online content (non-film/TV). Three things make it stand out:

1. **Massive cleared catalog** — tens of thousands of hand-curated songs ready to use on any social platform, no licensing headaches.
2. **AI-powered search** — describe what you need in plain English ("moody lo-fi for a coffee shop vlog") and the API finds the right track, even inferring genre, mood, BPM, and instrumentation from your description.
3. **Smart clip downloader** — trim any track to an exact duration and the algorithm automatically finds the best-sounding segment. Optionally specify a hit point so the biggest moment in the song lands exactly where you need it in your video.

## Use Cases

- **Social media content farms** — automate music selection at scale for TikTok, Reels, and Shorts pipelines; search once per video brief and clip to the exact platform duration (15s, 30s, 60s)
- **Social media ads** — find brand-safe tracks that match your ad's energy, trimmed to exact ad lengths with the hook or drop landing right at the key visual moment
- **AI video generation** — pair AI-generated video with AI-selected music; feed the video description into search and clip the result to match the video length exactly
- **YouTube & podcast backgrounds** — find instrumental, low-energy tracks to sit under voiceover without competing with it
- **Product demo & unboxing videos** — match music energy to product vibe; minimal synth for a productivity app, high-energy for a fitness brand
- **Real estate & property walkthroughs** — calm, spacious ambient tracks that complement visuals without distraction
- **Corporate & training videos** — professional, neutral background music that keeps viewers engaged without distracting from content
- **App & game trailers** — build tension or excitement with the hit point placed exactly on the key reveal moment

## Setup

Requires `TRACKYARD_API_KEY` environment variable. Users get an API key at [trackyard.com](https://trackyard.com).

```bash
export TRACKYARD_API_KEY="trackyard_live_..."
```

Or add to OpenClaw config: `env.vars.TRACKYARD_API_KEY`

## Quick Reference

### Search for music

```bash
scripts/trackyard.sh search "upbeat electronic for tech startup video"
```

With filters:

```bash
scripts/trackyard.sh search "chill background music" --limit 5 --no-vocals --energy medium
```

### Download a track

Full track:

```bash
scripts/trackyard.sh download TRACK_ID
```

Trimmed to 22 seconds:

```bash
scripts/trackyard.sh download TRACK_ID --duration 22
```

With hit-point alignment (drop lands at 12s mark):

```bash
scripts/trackyard.sh download TRACK_ID --duration 22 --hit-point 12
```

### Check credits

```bash
scripts/trackyard.sh me
```

## Workflow

1. **Search** with natural language → get track IDs and metadata
2. **Download** the chosen track (1 credit), optionally trimmed

## Filter Options

| Filter | Values |
|--------|--------|
| `--genres` | electronicDance, pop, rock, hiphop, ambient, classical, jazz, etc. |
| `--moods` | happy, energetic, sad, calm, dramatic, mysterious, romantic |
| `--energy` | low, medium, high |
| `--min-bpm` / `--max-bpm` | 60-200 |
| `--no-vocals` | Instrumental only |
| `--instruments` | synthesizer, guitar, piano, drums, strings, etc. |

## Trimming

When downloading with `--duration`:
- Algorithm finds the most energetic segment with smooth cut points
- `--hit-point N` places the peak/drop at N seconds into the clip
- Perfect for syncing music hits to video moments

## Credits

- Search: 1 credit
- Download: 1 credit
- Account info: Free

## Output

- Search returns JSON with track metadata
- Downloads save as `.mp3` to current directory (filename from track title)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "benny-conn",
  "slug": "trackyard",
  "displayName": "Trackyard",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771456477318,
    "commit": "https://github.com/openclaw/skills/commit/f68e189b3f0132b33fe7a5b3b3f9550e72977b87"
  },
  "history": []
}
```

### scripts/trackyard.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_URL="https://api.trackyard.com/api/external/v1"

check_api_key() {
  if [[ -z "${TRACKYARD_API_KEY:-}" ]]; then
    echo "Error: TRACKYARD_API_KEY environment variable not set" >&2
    echo "Get your API key at https://trackyard.com" >&2
    exit 1
  fi
}

usage() {
  cat <<EOF
Usage: trackyard.sh <command> [options]

Commands:
  search <query>     Search for music (1 credit)
  download <id>      Download a track (1 credit)
  me                 Show account info and credits (free)
  usage              Show usage history (free)

Search options:
  --limit N          Max results (default: 10)
  --offset N         Pagination offset
  --genres X,Y       Filter by genres (comma-separated)
  --moods X,Y        Filter by moods (comma-separated)
  --min-bpm N        Minimum BPM
  --max-bpm N        Maximum BPM
  --energy LEVEL     Energy level: low, medium, high
  --no-vocals        Instrumental only
  --instruments X,Y  Filter by instruments (comma-separated)

Download options:
  --duration N       Trim to N seconds (smart segment selection)
  --hit-point N      Align peak/drop to N seconds into clip
  --output FILE      Output filename (default: track title)

Examples:
  trackyard.sh search "upbeat electronic for tech video"
  trackyard.sh search "calm piano" --no-vocals --energy low --limit 5
  trackyard.sh download 2YzqBZtG5W9Xk8mKQ3TnLvN4pRv
  trackyard.sh download 2YzqBZtG5W9Xk8mKQ3TnLvN4pRv --duration 22 --hit-point 12
EOF
  exit 1
}

cmd_search() {
  local query=""
  local limit=10
  local offset=0
  local genres=""
  local moods=""
  local min_bpm=""
  local max_bpm=""
  local energy=""
  local no_vocals=false
  local instruments=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --limit) limit="$2"; shift 2 ;;
      --offset) offset="$2"; shift 2 ;;
      --genres) genres="$2"; shift 2 ;;
      --moods) moods="$2"; shift 2 ;;
      --min-bpm) min_bpm="$2"; shift 2 ;;
      --max-bpm) max_bpm="$2"; shift 2 ;;
      --energy) energy="$2"; shift 2 ;;
      --no-vocals) no_vocals=true; shift ;;
      --instruments) instruments="$2"; shift 2 ;;
      -*) echo "Unknown option: $1" >&2; exit 1 ;;
      *) query="$1"; shift ;;
    esac
  done

  if [[ -z "$query" ]]; then
    echo "Error: search query required" >&2
    exit 1
  fi

  # Build filters JSON
  local filters="{"
  local has_filter=false

  if [[ -n "$genres" ]]; then
    filters+="\"genres\":[$(echo "$genres" | sed 's/,/","/g' | sed 's/^/"/;s/$/"/')]"
    has_filter=true
  fi
  if [[ -n "$moods" ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"moods\":[$(echo "$moods" | sed 's/,/","/g' | sed 's/^/"/;s/$/"/')]"
    has_filter=true
  fi
  if [[ -n "$min_bpm" ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"min_bpm\":$min_bpm"
    has_filter=true
  fi
  if [[ -n "$max_bpm" ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"max_bpm\":$max_bpm"
    has_filter=true
  fi
  if [[ -n "$energy" ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"energy_level\":\"$energy\""
    has_filter=true
  fi
  if [[ "$no_vocals" == true ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"has_vocals\":false"
    has_filter=true
  fi
  if [[ -n "$instruments" ]]; then
    [[ "$has_filter" == true ]] && filters+=","
    filters+="\"instruments\":[$(echo "$instruments" | sed 's/,/","/g' | sed 's/^/"/;s/$/"/')]"
    has_filter=true
  fi

  filters+="}"

  # Build request body
  local body
  if [[ "$has_filter" == true ]]; then
    body=$(jq -n \
      --arg query "$query" \
      --argjson limit "$limit" \
      --argjson offset "$offset" \
      --argjson filters "$filters" \
      '{query: $query, limit: $limit, offset: $offset, filters: $filters}')
  else
    body=$(jq -n \
      --arg query "$query" \
      --argjson limit "$limit" \
      --argjson offset "$offset" \
      '{query: $query, limit: $limit, offset: $offset}')
  fi

  curl -sS -X POST "$BASE_URL/search" \
    -H "Authorization: Bearer $TRACKYARD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body" | jq .
}

cmd_download() {
  local track_id=""
  local duration=""
  local hit_point=""
  local output=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --duration) duration="$2"; shift 2 ;;
      --hit-point) hit_point="$2"; shift 2 ;;
      --output) output="$2"; shift 2 ;;
      -*) echo "Unknown option: $1" >&2; exit 1 ;;
      *) track_id="$1"; shift ;;
    esac
  done

  if [[ -z "$track_id" ]]; then
    echo "Error: track ID required" >&2
    exit 1
  fi

  # Build request body
  local body
  body=$(jq -n --arg id "$track_id" '{track_id: $id}')

  if [[ -n "$duration" ]]; then
    body=$(echo "$body" | jq --argjson d "$duration" '. + {duration_seconds: $d}')
  fi
  if [[ -n "$hit_point" ]]; then
    body=$(echo "$body" | jq --argjson h "$hit_point" '. + {hit_point_seconds: $h}')
  fi

  # Determine output filename
  if [[ -z "$output" ]]; then
    # Get track title for filename
    local title
    title=$(curl -sS -X POST "$BASE_URL/search" \
      -H "Authorization: Bearer $TRACKYARD_API_KEY" \
      -H "Content-Type: application/json" \
      -d "{\"query\":\"$track_id\",\"limit\":1}" | jq -r '.tracks[0].title // "track"' 2>/dev/null || echo "track")
    
    # Sanitize filename
    output=$(echo "$title" | tr ' ' '_' | tr -cd '[:alnum:]_-').mp3
  fi

  echo "Downloading to: $output" >&2

  curl -sS -X POST "$BASE_URL/download-track" \
    -H "Authorization: Bearer $TRACKYARD_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$body" \
    --output "$output"

  echo "Downloaded: $output"
}

cmd_me() {
  curl -sS -X GET "$BASE_URL/me" \
    -H "Authorization: Bearer $TRACKYARD_API_KEY" | jq .
}

cmd_usage() {
  local limit=100
  local offset=0

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --limit) limit="$2"; shift 2 ;;
      --offset) offset="$2"; shift 2 ;;
      *) shift ;;
    esac
  done

  curl -sS -X GET "$BASE_URL/usage?limit=$limit&offset=$offset" \
    -H "Authorization: Bearer $TRACKYARD_API_KEY" | jq .
}

# Main dispatch
[[ $# -lt 1 ]] && usage

case "$1" in
  -h|--help|help) usage ;;
  search) check_api_key; shift; cmd_search "$@" ;;
  download) check_api_key; shift; cmd_download "$@" ;;
  me) check_api_key; cmd_me ;;
  usage) check_api_key; shift; cmd_usage "$@" ;;
  *) echo "Unknown command: $1" >&2; usage ;;
esac
```

