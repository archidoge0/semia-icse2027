---
name: devialet
description: "Control Devialet Phantom speakers via HTTP API. Use for: play/pause, volume control, mute/unmute, source selection, and speaker status. Requires DOS 2.14+ firmware. Works with Phantom I, Phantom II, Phantom Reactor, and Dialog."
---

# Devialet Speaker Control

Control Devialet speakers (Phantom, Mania) over your local network with Spotify integration.

## Natural Language Commands

When the user says things like:
- **"Play Nines - Lick Shots on my speaker"** → Search and play via Spotify
- **"Set speaker volume to 40"** → Adjust volume
- **"Pause the music"** → Pause playback
- **"What's playing?"** → Check current track and status

## Setup

1. Find your speaker's IP address (check router or Devialet app)
2. Set the `DEVIALET_IP` environment variable, or add to `TOOLS.md`:
   ```
   ## Devialet Speaker
   - IP: 192.168.x.x
   ```
3. For Spotify integration: install Spotify desktop app, playerctl, and xdotool

## Quick Usage

```bash
# Set your speaker IP
export DEVIALET_IP="192.168.x.x"

# Play a song (search and play)
./scripts/play-on-devialet.sh "Drake - God's Plan"

# Play by Spotify URI
./scripts/play-on-devialet.sh spotify:track:4YZNJOA9d8wiO5ELNY5WxC

# Pause / Resume
./scripts/play-on-devialet.sh pause
./scripts/play-on-devialet.sh resume

# Volume
./scripts/play-on-devialet.sh volume 50

# Status
./scripts/play-on-devialet.sh status
```

## Requirements

- **Devialet speaker** with DOS 2.14+ or SDOS 1.3+ firmware
- **Spotify integration** (optional):
  - Spotify desktop app running and logged in
  - `playerctl` and `xdotool` installed (`sudo apt install playerctl xdotool`)
  - Speaker set as Spotify Connect device (select once in Spotify app)

## How It Works

1. Searches for track via Spotify desktop app (D-Bus/MPRIS)
2. Opens track URI in Spotify
3. Spotify Connect streams to Devialet
4. Devialet API controls playback/volume

## Direct Devialet API

For non-Spotify control (replace `$DEVIALET_IP` with your speaker's IP):

```bash
# Volume (0-100)
curl -X POST -H "Content-Type: application/json" \
  -d '{"volume": 50}' \
  "http://$DEVIALET_IP/ipcontrol/v1/systems/current/sources/current/soundControl/volume"

# Play/Pause
curl -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/play"
curl -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/pause"

# Mute/Unmute
curl -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/mute"
curl -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/unmute"

# Get status
curl -s "http://$DEVIALET_IP/ipcontrol/v1/devices/current" | jq .
```

## Supported Models

- Phantom I, Phantom II, Phantom Reactor (DOS 2.14+)
- Dialog
- Mania (SDOS 1.3+)

## API Reference

See `references/api.md` for complete endpoint documentation.

## [Additional Markdown]

### references/api.md

# Devialet HTTP API Reference

Official IP Control API available on DOS 2.14+ firmware.

## Base URL

```
http://<speaker-ip>:80/ipcontrol/v1
```

No authentication required. HTTP only (not HTTPS).

## Namespaces

| Namespace | Description |
|-----------|-------------|
| `/devices/{instance}` | Individual device properties |
| `/systems/{instance}` | System properties (stereo pairs) |
| `/groups/{instance}` | Group control (playback, volume) |

**Instance**: Currently only `current` is supported.

## Endpoints

### Device Information

```
GET /devices/current
```
Returns device properties (name, serial, firmware version).

```
GET /systems/current
```
Returns system properties (for stereo pairs).

### Volume Control

```
GET /groups/current/sources/current/soundControl/volume
```
Returns current volume (0-100).

```
POST /systems/current/sources/current/soundControl/volume
Content-Type: application/json

{"volume": 50}
```
Set volume to specific value (0-100).

```
POST /groups/current/sources/current/soundControl/volumeUp
POST /groups/current/sources/current/soundControl/volumeDown
```
Increment/decrement volume by step (default: ~5).

### Playback Control

```
POST /groups/current/sources/current/playback/play
```
Start or resume playback.

```
POST /groups/current/sources/current/playback/pause
```
Pause playback.

```
POST /groups/current/sources/current/playback/mute
POST /groups/current/sources/current/playback/unmute
```
Mute/unmute audio output.

### Source Selection

```
GET /groups/current/sources
```
List all available sources with their IDs and types.

```
GET /groups/current/sources/current
```
Get current source state.

```
POST /groups/current/sources/{sourceId}/playback/play
```
Switch to specific source by its UUID.

**Source types:**
- `airplay` — AirPlay 2
- `spotify` — Spotify Connect
- `opticaljack` — Optical/Line input
- `bluetooth` — Bluetooth (if supported)
- `roon` — Roon Ready
- `upnp` — UPnP/DLNA

### Power Control (DOS 2.16+)

```
POST /devices/{deviceId}/powerOff
```
Turn off device. **Note:** Requires physical button press to turn back on.

## Example: Switch to Optical Input

```bash
# 1. Get list of sources
curl -s "http://192.168.1.50/ipcontrol/v1/groups/current/sources" | jq

# 2. Find opticaljack sourceId from response
# 3. Switch to it
curl -X POST "http://192.168.1.50/ipcontrol/v1/groups/current/sources/UUID-HERE/playback/play"
```

## Discovery

Speakers advertise via mDNS on port 24242.

**UDP Discovery beacon:**
```
Send: DVL.WHO?
Recv: DVL.HERE + serial
```

**mDNS service type:** `_http._tcp`

**Typical hostnames:**
- `PhantomII98dB-XXXXXXXXXXXX.local`
- `PhantomIDarkChrome-XXXXXXXXXXXX.local`
- `PhantomReactor-XXXXXXXXXXXX.local`

## Notes

- No authentication — use only on trusted networks
- Volume defaults to 35 when switching sources (firmware limitation)
- Stereo pairs share group state — command either speaker
- Response format is JSON
- Empty request body `{}` required for POST commands without parameters


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jgm2025",
  "slug": "devialet",
  "displayName": "Devialet Speaker Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769602426780,
    "commit": "https://github.com/clawdbot/skills/commit/5a28b67bd18dde90a6c59d92848f2339c91bd2bb"
  },
  "history": []
}
```

### scripts/devialet.sh

```shell
#!/usr/bin/env bash
#
# Devialet Phantom Speaker Control
# Requires: curl, jq (optional for pretty output)
#
# Usage: devialet.sh <host> <command> [args]
#        devialet.sh discover
#
# Commands:
#   status    - Show speaker/system info
#   play      - Start/resume playback
#   pause     - Pause playback
#   volume    - Get volume, or set if value provided (0-100)
#   up        - Volume up (default step: 5)
#   down      - Volume down (default step: 5)
#   mute      - Mute speakers
#   unmute    - Unmute speakers
#   sources   - List available sources
#   source    - Switch to source by ID
#   discover  - Find Devialet speakers on network
#

set -euo pipefail

# Handle help before anything else
if [[ "${1:-}" == "--help" || "${1:-}" == "-h" || "${1:-}" == "help" ]]; then
    cat << 'EOF'
Devialet Phantom Speaker Control

Usage: devialet.sh <host> <command> [args]
       devialet.sh discover

Commands:
  status          Show speaker info
  play            Start/resume playback
  pause           Pause playback
  volume [0-100]  Get or set volume
  up              Volume up
  down            Volume down
  mute            Mute speakers
  unmute          Unmute speakers
  sources         List available sources
  source <id>     Switch to source

Environment:
  DEVIALET_HOST   Default speaker IP/hostname

Examples:
  devialet.sh 192.168.1.50 status
  devialet.sh 192.168.1.50 volume 40
  devialet.sh 192.168.1.50 play
  devialet.sh discover
EOF
    exit 0
fi

# Use DEVIALET_HOST as default if set
HOST="${1:-${DEVIALET_HOST:-}}"
CMD="${2:-status}"
ARG="${3:-}"

BASE_URL="http://${HOST}:80/ipcontrol/v1"

# Check for jq, use cat if not available
if command -v jq &>/dev/null; then
    FORMAT="jq ."
else
    FORMAT="cat"
fi

usage() {
    echo "Error: $1"
    echo "Run '$0 --help' for usage"
    exit 1
}

discover() {
    echo "Searching for Devialet speakers..."
    
    if [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS: use dns-sd
        echo "(Press Ctrl+C after a few seconds)"
        dns-sd -B _http._tcp 2>/dev/null | grep -i "phantom\|devialet" || echo "No speakers found (or dns-sd timed out)"
    elif command -v avahi-browse &>/dev/null; then
        # Linux: use avahi
        timeout 5 avahi-browse -r _http._tcp 2>/dev/null | grep -i "phantom\|devialet" || echo "No speakers found"
    else
        echo "Install avahi-utils (Linux) for mDNS discovery"
        echo "Or check your router for devices named Phantom* or Devialet*"
    fi
}

get() {
    curl -s -H 'Content-Type:' -X GET "${BASE_URL}$1" | $FORMAT
}

post() {
    local endpoint="$1"
    local data="${2:-{}}"
    curl -s -H 'Content-Type: application/json' -X POST -d "$data" "${BASE_URL}${endpoint}" | $FORMAT
}

# Handle discover command specially (no host required)
if [[ "$HOST" == "discover" ]]; then
    discover
    exit 0
fi

# Validate host
if [[ -z "$HOST" ]]; then
    usage "No host specified. Set DEVIALET_HOST or pass host as first argument."
fi

case "$CMD" in
    status)
        echo "=== Device Info ==="
        get "/devices/current"
        echo ""
        echo "=== System Info ==="
        get "/systems/current"
        echo ""
        echo "=== Current Source ==="
        get "/groups/current/sources/current"
        ;;
    
    play)
        echo "Playing..."
        post "/groups/current/sources/current/playback/play"
        ;;
    
    pause)
        echo "Pausing..."
        post "/groups/current/sources/current/playback/pause"
        ;;
    
    volume)
        if [[ -z "$ARG" ]]; then
            # Get current volume
            get "/groups/current/sources/current/soundControl/volume"
        else
            # Set volume
            if [[ "$ARG" -lt 0 || "$ARG" -gt 100 ]]; then
                echo "Error: Volume must be 0-100"
                exit 1
            fi
            echo "Setting volume to ${ARG}..."
            post "/systems/current/sources/current/soundControl/volume" "{\"volume\": $ARG}"
        fi
        ;;
    
    up)
        echo "Volume up..."
        post "/groups/current/sources/current/soundControl/volumeUp"
        ;;
    
    down)
        echo "Volume down..."
        post "/groups/current/sources/current/soundControl/volumeDown"
        ;;
    
    mute)
        echo "Muting..."
        post "/groups/current/sources/current/playback/mute"
        ;;
    
    unmute)
        echo "Unmuting..."
        post "/groups/current/sources/current/playback/unmute"
        ;;
    
    sources)
        echo "Available sources:"
        get "/groups/current/sources"
        ;;
    
    source)
        if [[ -z "$ARG" ]]; then
            echo "Error: Source ID required"
            echo "Use 'sources' command to list available source IDs"
            exit 1
        fi
        echo "Switching to source ${ARG}..."
        post "/groups/current/sources/${ARG}/playback/play"
        ;;
    
    *)
        usage "Unknown command: $CMD"
        ;;
esac
```

### scripts/play-on-devialet.sh

```shell
#!/usr/bin/env bash
#
# Play a song on Devialet via Spotify
# Usage: play-on-devialet.sh "Artist - Song"
#        play-on-devialet.sh "spotify:track:xxx"
#        play-on-devialet.sh pause
#        play-on-devialet.sh resume
#        play-on-devialet.sh volume 50
#

set -euo pipefail

export DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$(id -u)/bus"

DEVIALET_IP="${DEVIALET_IP:-}"

if [[ -z "$DEVIALET_IP" ]]; then
    echo "Error: DEVIALET_IP not set. Set it with: export DEVIALET_IP=192.168.x.x"
    exit 1
fi
QUERY="${1:-}"
ARG2="${2:-}"

# Check Spotify is running
check_spotify() {
    if ! dbus-send --print-reply --dest=org.mpris.MediaPlayer2.spotify /org/mpris/MediaPlayer2 org.freedesktop.DBus.Properties.Get string:'org.mpris.MediaPlayer2.Player' string:'PlaybackStatus' &>/dev/null; then
        echo "Error: Spotify not running. Start Spotify first."
        exit 1
    fi
}

# Search for track URI using web search (fallback)
search_track() {
    local query="$1"
    # Use a simple web search to find the Spotify track URL
    # This is a workaround since we don't have API access
    local encoded=$(printf %s "$query" | sed 's/ /%20/g')
    
    # Try to find via web search (returns empty if can't find)
    local result=$(curl -s "https://www.google.com/search?q=site:open.spotify.com+track+$encoded" \
        -H "User-Agent: Mozilla/5.0" 2>/dev/null | \
        grep -oP 'open\.spotify\.com/track/[a-zA-Z0-9]+' | head -1)
    
    if [[ -n "$result" ]]; then
        echo "spotify:track:${result##*/}"
    fi
}

# Play a track
play_track() {
    local input="$1"
    local uri=""
    
    # Check if it's already a Spotify URI
    if [[ "$input" == spotify:track:* ]]; then
        uri="$input"
    elif [[ "$input" == https://open.spotify.com/track/* ]]; then
        # Extract track ID from URL
        local track_id=$(echo "$input" | grep -oP 'track/\K[a-zA-Z0-9]+')
        uri="spotify:track:$track_id"
    else
        # It's a search query - open search in Spotify
        local encoded=$(printf %s "$input" | sed 's/ /%20/g')
        echo "Searching for: $input"
        dbus-send --print-reply --dest=org.mpris.MediaPlayer2.spotify /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.OpenUri string:"spotify:search:$encoded" &>/dev/null
        sleep 1
        # Try to play the first result using keyboard
        export DISPLAY=:0
        xdotool key Return 2>/dev/null || true
        sleep 0.5
    fi
    
    if [[ -n "$uri" ]]; then
        echo "Playing: $uri"
        dbus-send --print-reply --dest=org.mpris.MediaPlayer2.spotify /org/mpris/MediaPlayer2 org.mpris.MediaPlayer2.Player.OpenUri string:"$uri" &>/dev/null
    fi
    
    sleep 1
    
    # Ensure Devialet is playing
    curl -s -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/play" &>/dev/null
    
    # Show what's playing
    sleep 1
    echo "Now playing: $(playerctl -p spotify metadata --format '{{artist}} - {{title}}' 2>/dev/null || echo 'unknown')"
}

# Main
case "${QUERY,,}" in
    pause|stop)
        check_spotify
        echo "Pausing..."
        curl -s -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/pause" &>/dev/null
        playerctl -p spotify pause 2>/dev/null || true
        echo "Paused"
        ;;
    
    resume|play)
        if [[ -z "$ARG2" ]]; then
            check_spotify
            echo "Resuming..."
            playerctl -p spotify play 2>/dev/null || true
            curl -s -X POST "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/playback/play" &>/dev/null
            echo "Playing: $(playerctl -p spotify metadata --format '{{artist}} - {{title}}' 2>/dev/null)"
        else
            check_spotify
            play_track "$ARG2"
        fi
        ;;
    
    volume|vol)
        if [[ -n "$ARG2" ]]; then
            echo "Setting volume to $ARG2%"
            curl -s -X POST -H "Content-Type: application/json" \
                -d "{\"volume\": $ARG2}" \
                "http://$DEVIALET_IP/ipcontrol/v1/systems/current/sources/current/soundControl/volume" &>/dev/null
            echo "Volume: $ARG2%"
        else
            vol=$(curl -s "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/soundControl/volume" | grep -oP '"volume":\s*\K\d+')
            echo "Current volume: $vol%"
        fi
        ;;
    
    status)
        check_spotify
        echo "=== Spotify ==="
        playerctl -p spotify metadata --format 'Track: {{artist}} - {{title}}
Album: {{album}}
Status: {{status}}'
        echo ""
        echo "=== Devialet ==="
        curl -s "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current" | \
            jq -r '"Source: \(.source.type // "none")\nState: \(.playingState)"'
        vol=$(curl -s "http://$DEVIALET_IP/ipcontrol/v1/groups/current/sources/current/soundControl/volume" | grep -oP '"volume":\s*\K\d+')
        echo "Volume: $vol%"
        ;;
    
    help|--help|-h|"")
        echo "Play music on Devialet via Spotify"
        echo ""
        echo "Usage:"
        echo "  $0 \"Artist - Song\"     Search and play"
        echo "  $0 spotify:track:xxx   Play specific track"
        echo "  $0 pause               Pause playback"
        echo "  $0 resume              Resume playback"
        echo "  $0 volume [0-100]      Get/set volume"
        echo "  $0 status              Show current status"
        ;;
    
    *)
        check_spotify
        play_track "$QUERY"
        ;;
esac
```

### scripts/spotify.sh

```shell
#!/usr/bin/env bash
#
# Spotify Control for Devialet Speakers
# Requires: curl, jq
#
# Setup: Run with 'auth' to authenticate, then 'devices' to find your speaker
#
# Usage:
#   spotify.sh auth                    - Start OAuth flow
#   spotify.sh devices                 - List available devices
#   spotify.sh search "artist - track" - Search for a track
#   spotify.sh play "artist - track" [device_id] - Search and play
#   spotify.sh play-uri <spotify:track:xxx> [device_id] - Play specific URI
#   spotify.sh pause [device_id]       - Pause playback
#   spotify.sh resume [device_id]      - Resume playback
#   spotify.sh volume <0-100> [device_id] - Set volume
#

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/clawdbot"
SPOTIFY_CREDS="$CONFIG_DIR/spotify.json"
SPOTIFY_TOKEN="$CONFIG_DIR/spotify_token.json"

# Load credentials
load_creds() {
    if [[ ! -f "$SPOTIFY_CREDS" ]]; then
        echo "Error: Spotify credentials not found at $SPOTIFY_CREDS"
        echo "Create it with: {\"client_id\": \"xxx\", \"client_secret\": \"xxx\"}"
        exit 1
    fi
    CLIENT_ID=$(jq -r '.client_id' "$SPOTIFY_CREDS")
    CLIENT_SECRET=$(jq -r '.client_secret' "$SPOTIFY_CREDS")
}

# Get valid access token (refresh if needed)
get_token() {
    if [[ ! -f "$SPOTIFY_TOKEN" ]]; then
        echo "Error: Not authenticated. Run: $0 auth"
        exit 1
    fi
    
    local expires_at=$(jq -r '.expires_at // 0' "$SPOTIFY_TOKEN")
    local now=$(date +%s)
    
    if [[ $now -ge $expires_at ]]; then
        # Token expired, refresh it
        load_creds
        local refresh_token=$(jq -r '.refresh_token' "$SPOTIFY_TOKEN")
        
        local response=$(curl -s -X POST "https://accounts.spotify.com/api/token" \
            -H "Content-Type: application/x-www-form-urlencoded" \
            -d "grant_type=refresh_token&refresh_token=$refresh_token&client_id=$CLIENT_ID&client_secret=$CLIENT_SECRET")
        
        if echo "$response" | jq -e '.access_token' &>/dev/null; then
            local access_token=$(echo "$response" | jq -r '.access_token')
            local expires_in=$(echo "$response" | jq -r '.expires_in')
            local new_refresh=$(echo "$response" | jq -r '.refresh_token // empty')
            
            # Update token file
            jq --arg at "$access_token" \
               --arg ea "$((now + expires_in - 60))" \
               --arg rt "${new_refresh:-$refresh_token}" \
               '.access_token = $at | .expires_at = ($ea | tonumber) | .refresh_token = $rt' \
               "$SPOTIFY_TOKEN" > "${SPOTIFY_TOKEN}.tmp" && mv "${SPOTIFY_TOKEN}.tmp" "$SPOTIFY_TOKEN"
        else
            echo "Error refreshing token: $response"
            exit 1
        fi
    fi
    
    jq -r '.access_token' "$SPOTIFY_TOKEN"
}

# OAuth authentication flow
auth() {
    load_creds
    mkdir -p "$CONFIG_DIR"
    
    local REDIRECT_URI="http://localhost:8888/callback"
    local SCOPES="user-read-playback-state user-modify-playback-state user-read-currently-playing"
    local AUTH_URL="https://accounts.spotify.com/authorize?client_id=$CLIENT_ID&response_type=code&redirect_uri=$(printf %s "$REDIRECT_URI" | jq -sRr @uri)&scope=$(printf %s "$SCOPES" | jq -sRr @uri)"
    
    echo "Opening browser for Spotify authorization..."
    echo ""
    echo "If browser doesn't open, visit:"
    echo "$AUTH_URL"
    echo ""
    
    # Try to open browser
    xdg-open "$AUTH_URL" 2>/dev/null || open "$AUTH_URL" 2>/dev/null || echo "(Please open the URL manually)"
    
    echo "After authorizing, you'll be redirected to localhost:8888"
    echo "Paste the FULL redirect URL here (including ?code=...):"
    read -r callback_url
    
    # Extract code from URL
    local code=$(echo "$callback_url" | grep -oP 'code=\K[^&]+' || echo "$callback_url")
    
    if [[ -z "$code" ]]; then
        echo "Error: Could not extract authorization code"
        exit 1
    fi
    
    # Exchange code for token
    local response=$(curl -s -X POST "https://accounts.spotify.com/api/token" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "grant_type=authorization_code&code=$code&redirect_uri=$REDIRECT_URI&client_id=$CLIENT_ID&client_secret=$CLIENT_SECRET")
    
    if echo "$response" | jq -e '.access_token' &>/dev/null; then
        local now=$(date +%s)
        local expires_in=$(echo "$response" | jq -r '.expires_in')
        echo "$response" | jq --arg ea "$((now + expires_in - 60))" '. + {expires_at: ($ea | tonumber)}' > "$SPOTIFY_TOKEN"
        echo "✓ Authenticated successfully!"
        echo "Token saved to $SPOTIFY_TOKEN"
    else
        echo "Error: $response"
        exit 1
    fi
}

# List available devices
devices() {
    local token=$(get_token)
    curl -s -X GET "https://api.spotify.com/v1/me/player/devices" \
        -H "Authorization: Bearer $token" | jq '.devices[] | {id: .id, name: .name, type: .type, is_active: .is_active}'
}

# Search for a track
search() {
    local query="$1"
    local token=$(get_token)
    local encoded_query=$(printf %s "$query" | jq -sRr @uri)
    
    curl -s -X GET "https://api.spotify.com/v1/search?q=$encoded_query&type=track&limit=5" \
        -H "Authorization: Bearer $token" | jq '.tracks.items[] | {name: .name, artist: .artists[0].name, uri: .uri, album: .album.name}'
}

# Play a track (search and play first result)
play() {
    local query="$1"
    local device_id="${2:-}"
    local token=$(get_token)
    
    # Search for track
    local encoded_query=$(printf %s "$query" | jq -sRr @uri)
    local track_uri=$(curl -s -X GET "https://api.spotify.com/v1/search?q=$encoded_query&type=track&limit=1" \
        -H "Authorization: Bearer $token" | jq -r '.tracks.items[0].uri // empty')
    
    if [[ -z "$track_uri" ]]; then
        echo "No track found for: $query"
        exit 1
    fi
    
    local track_name=$(curl -s -X GET "https://api.spotify.com/v1/search?q=$encoded_query&type=track&limit=1" \
        -H "Authorization: Bearer $token" | jq -r '.tracks.items[0] | "\(.name) by \(.artists[0].name)"')
    
    echo "Playing: $track_name"
    
    # Build URL with device_id if provided
    local url="https://api.spotify.com/v1/me/player/play"
    [[ -n "$device_id" ]] && url="$url?device_id=$device_id"
    
    curl -s -X PUT "$url" \
        -H "Authorization: Bearer $token" \
        -H "Content-Type: application/json" \
        -d "{\"uris\": [\"$track_uri\"]}"
    
    echo "✓ Started playback"
}

# Play specific URI
play_uri() {
    local uri="$1"
    local device_id="${2:-}"
    local token=$(get_token)
    
    local url="https://api.spotify.com/v1/me/player/play"
    [[ -n "$device_id" ]] && url="$url?device_id=$device_id"
    
    curl -s -X PUT "$url" \
        -H "Authorization: Bearer $token" \
        -H "Content-Type: application/json" \
        -d "{\"uris\": [\"$uri\"]}"
    
    echo "✓ Playing $uri"
}

# Pause playback
pause() {
    local device_id="${1:-}"
    local token=$(get_token)
    
    local url="https://api.spotify.com/v1/me/player/pause"
    [[ -n "$device_id" ]] && url="$url?device_id=$device_id"
    
    curl -s -X PUT "$url" -H "Authorization: Bearer $token"
    echo "✓ Paused"
}

# Resume playback
resume() {
    local device_id="${1:-}"
    local token=$(get_token)
    
    local url="https://api.spotify.com/v1/me/player/play"
    [[ -n "$device_id" ]] && url="$url?device_id=$device_id"
    
    curl -s -X PUT "$url" -H "Authorization: Bearer $token"
    echo "✓ Resumed"
}

# Set volume
volume() {
    local vol="$1"
    local device_id="${2:-}"
    local token=$(get_token)
    
    local url="https://api.spotify.com/v1/me/player/volume?volume_percent=$vol"
    [[ -n "$device_id" ]] && url="$url&device_id=$device_id"
    
    curl -s -X PUT "$url" -H "Authorization: Bearer $token"
    echo "✓ Volume set to $vol%"
}

# Main
CMD="${1:-help}"
shift || true

case "$CMD" in
    auth)
        auth
        ;;
    devices)
        devices
        ;;
    search)
        search "$1"
        ;;
    play)
        play "$@"
        ;;
    play-uri)
        play_uri "$@"
        ;;
    pause)
        pause "$@"
        ;;
    resume)
        resume "$@"
        ;;
    volume)
        volume "$@"
        ;;
    *)
        echo "Spotify Control for Devialet"
        echo ""
        echo "Usage: $0 <command> [args]"
        echo ""
        echo "Commands:"
        echo "  auth                     - Authenticate with Spotify"
        echo "  devices                  - List available devices"
        echo "  search \"query\"           - Search for tracks"
        echo "  play \"artist - track\"    - Search and play"
        echo "  play-uri <uri>           - Play specific Spotify URI"
        echo "  pause                    - Pause playback"
        echo "  resume                   - Resume playback"
        echo "  volume <0-100>           - Set volume"
        echo ""
        echo "Setup:"
        echo "  1. Create $CONFIG_DIR/spotify.json with:"
        echo "     {\"client_id\": \"xxx\", \"client_secret\": \"xxx\"}"
        echo "  2. Run: $0 auth"
        ;;
esac
```

