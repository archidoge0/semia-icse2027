---
name: home-music
description: Control whole-house music scenes combining Spotify playback with Airfoil speaker routing. Quick presets for morning, party, chill modes.
homepage: local
metadata: {"clawdbot":{"emoji":"🏠","os":["darwin"]}}
triggers:
  - music scene
  - morning music
  - party mode
  - chill music
  - house music
  - stop music
---

```
    ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫
    
    🏠  H O M E   M U S I C  🎵
    
    ╔══════════════════════════════════════════╗
    ║   Whole-House Music Scenes               ║
    ║   One command. All speakers. Perfect.    ║
    ╚══════════════════════════════════════════╝
    
    ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫ ♪ ♫
```

> *"Why click 17 times when one command does the job?"* – Owen 🐸

---

## 🎯 What Does This Skill Do?

**Home Music** combines Spotify + Airfoil into magical music scenes. One command – and the right playlist plays on the right speakers at the perfect volume.

**Imagine:**
- You wake up → `home-music morning` → Gentle tunes in the bathroom
- Friends arrive → `home-music party` → All speakers blasting rock
- Time to relax → `home-music chill` → Lounge vibes everywhere
- Done for the day → `home-music off` → Silence. Peace. Serenity.

---

## 📋 Dependencies

| What | Why | Link |
|------|-----|------|
| 🍏 **macOS** | This skill uses AppleScript | — |
| 🟢 **Spotify Desktop App** | The music source! Must be running. | [spotify.com](https://spotify.com) |
| 📡 **Airfoil** | Routes audio to AirPlay speakers | [rogueamoeba.com](https://rogueamoeba.com/airfoil/) |
| 🎵 **spotify-applescript** | Clawdbot skill for Spotify control | `skills/spotify-applescript/` |

> ⚠️ **Important:** Both Spotify and Airfoil must be running before you start any scenes!

---

## 🎬 Scenes

### 🌅 Morning
*A gentle start to your day*

```bash
home-music morning
```
- **Speaker:** Sonos Move
- **Volume:** 40%
- **Playlist:** Morning Playlist
- **Vibe:** ☕ Coffee + good vibes

---

### 🎉 Party
*Time to celebrate!*

```bash
home-music party
```
- **Speaker:** ALL (Computer, MacBook, Sonos Move, Living Room TV)
- **Volume:** 70%
- **Playlist:** Rock Party Mix
- **Vibe:** 🤘 Neighbors hate this one trick

---

### 😌 Chill
*Pure relaxation*

```bash
home-music chill
```
- **Speaker:** Sonos Move
- **Volume:** 30%
- **Playlist:** Chill Lounge
- **Vibe:** 🧘 Om...

---

### 🔇 Off
*Silence*

```bash
home-music off
```
- Pauses Spotify
- Disconnects all speakers
- **Vibe:** 🤫 Finally, peace and quiet

---

### 📊 Status
*What's playing right now?*

```bash
home-music status
```

Shows:
- Current Spotify track
- Connected speakers

---

## 🔧 Installation

```bash
# Make the script executable
chmod +x ~/clawd/skills/home-music/home-music.sh

# Symlink for global access
sudo ln -sf ~/clawd/skills/home-music/home-music.sh /usr/local/bin/home-music
```

Now `home-music` works from anywhere in your terminal! 🎉

---

## 🎨 Custom Playlists & Scenes

### Changing Playlists

Open `home-music.sh` and find the playlist configuration:

```bash
# === PLAYLIST CONFIGURATION ===
PLAYLIST_MORNING="spotify:playlist:19n65kQ5NEKgkvSAla5IF6"
PLAYLIST_PARTY="spotify:playlist:37i9dQZF1DXaXB8fQg7xif"
PLAYLIST_CHILL="spotify:playlist:37i9dQZF1DWTwnEm1IYyoj"
```

**How to find Playlist URIs:**
1. Right-click on a playlist in Spotify
2. "Share" → "Copy Spotify URI"
3. Or copy the URL and extract the `/playlist/` part

### Adding a New Scene

Add a new case in the `main` block:

```bash
# In home-music.sh after the "scene_chill" function:

scene_workout() {
    echo "💪 Starting Workout scene..."
    airfoil_set_source_spotify
    airfoil_connect "Sonos Move"
    sleep 0.5
    airfoil_volume "Sonos Move" 0.8
    "$SPOTIFY_CMD" play "spotify:playlist:YOUR_WORKOUT_PLAYLIST"
    "$SPOTIFY_CMD" volume 100
    echo "✅ Workout: Sonos Move @ 80%, Pump it up!"
}

# And in the case block:
    workout)
        scene_workout
        ;;
```

### Available Speakers

```bash
ALL_SPEAKERS=("Computer" "Andy's M5 Macbook" "Sonos Move" "Living Room TV")
```

You can add any AirPlay speaker – they just need to be visible in Airfoil.

---

## 🐛 Troubleshooting

### ❌ "Speaker won't connect"

**Check 1:** Is Airfoil running?
```bash
pgrep -x Airfoil || echo "Airfoil is not running!"
```

**Check 2:** Is the speaker on the network?
- Open the Airfoil app
- Check if the speaker appears in the list
- Try connecting manually

**Check 3:** Is the name exactly correct?
- Speaker names are case-sensitive!
- Open Airfoil and copy the exact name

---

### ❌ "No sound"

**Check 1:** Is Spotify playing?
```bash
~/clawd/skills/spotify-applescript/spotify.sh status
```

**Check 2:** Is the Airfoil source correct?
- Open Airfoil
- Check if "Spotify" is selected as the audio source
- If not: Click "Source" → Select Spotify

**Check 3:** Speaker volume?
```bash
# Manually check volume
osascript -e 'tell application "Airfoil" to get volume of (first speaker whose name is "Sonos Move")'
```

---

### ❌ "Spotify won't start"

**Is Spotify open?**
```bash
pgrep -x Spotify || open -a Spotify
```

**Is spotify-applescript installed?**
```bash
ls ~/clawd/skills/spotify-applescript/spotify.sh
```

---

### ❌ "Permission denied"

```bash
chmod +x ~/clawd/skills/home-music/home-music.sh
```

---

## 🔊 Direct Airfoil Commands

If you want to control Airfoil manually:

```bash
# Connect a speaker
osascript -e 'tell application "Airfoil" to connect to (first speaker whose name is "Sonos Move")'

# Set speaker volume (0.0 - 1.0)
osascript -e 'tell application "Airfoil" to set (volume of (first speaker whose name is "Sonos Move")) to 0.5'

# Disconnect a speaker
osascript -e 'tell application "Airfoil" to disconnect from (first speaker whose name is "Sonos Move")'

# List connected speakers
osascript -e 'tell application "Airfoil" to get name of every speaker whose connected is true'

# Set audio source
osascript -e 'tell application "Airfoil"
    set theSource to (first application source whose name contains "Spotify")
    set current audio source to theSource
end tell'
```

---

## 📁 Files

```
skills/home-music/
├── SKILL.md        # This documentation
└── home-music.sh   # The main script
```

---

## 💡 Pro Tips

1. **Set aliases** for even faster access:
   ```bash
   alias mm="home-music morning"
   alias mp="home-music party"
   alias mc="home-music chill"
   alias mo="home-music off"
   ```

2. **Use with Clawdbot:**
   > "Hey, start party mode"
   > "Put on some chill music"
   > "Stop the music"

3. **Combine scenes:** Create a `dinner` scene with a jazz playlist at 25% – perfect for guests!

---

## 🐸 Credits

```
╭─────────────────────────────────────────────╮
│                                             │
│   Crafted with 💚 by Owen the Frog 🐸      │
│                                             │
│   "Ribbit. Music makes everything better."  │
│                                             │
╰─────────────────────────────────────────────╯
```

**Author:** Andy Steinberger (with help from his Clawdbot Owen the Frog 🐸)  
**Version:** 1.0.0  
**License:** MIT  
**Pond:** The one with the water lilies 🪷

---

*Did this skill improve your life? Owen appreciates flies. 🪰*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "asteinberger",
  "slug": "home-music",
  "displayName": "Home Music",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769324742847,
    "commit": "https://github.com/clawdbot/skills/commit/cea9c9f3812f278496a27baf988fe165b10d3214"
  },
  "history": []
}
```

### home-music.sh

```shell
#!/bin/bash
# ============================================================================
# Home Music - Whole-house music scenes via Spotify + Airfoil
# Author: Andy Steinberger (with help from his Clawdbot Owen the Frog 🐸)
# License: MIT
# ============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SPOTIFY_CMD="/Users/asteinberger/clawd/skills/spotify-applescript/spotify.sh"

# === PLAYLIST CONFIGURATION ===
# Edit these URIs to customize your music scenes
# Find URIs: Right-click playlist in Spotify → Share → Copy Spotify URI
PLAYLIST_MORNING="spotify:playlist:19n65kQ5NEKgkvSAla5IF6"  # Morning vibes
PLAYLIST_PARTY="spotify:playlist:37i9dQZF1DXaXB8fQg7xif"   # Rock Party
PLAYLIST_CHILL="spotify:playlist:37i9dQZF1DWTwnEm1IYyoj"   # Chill Lounge

# === SPEAKER CONFIGURATION ===
# All available AirPlay speakers in your home
# Names must match exactly as they appear in Airfoil (case-sensitive!)
ALL_SPEAKERS=("Computer" "Andy's M5 Macbook" "Sonos Move" "Living Room TV")

# ============================================================================
# AIRFOIL FUNCTIONS
# These functions control speaker connections and volume via AppleScript
# ============================================================================

# Connect a single speaker by name
airfoil_connect() {
    local speaker="$1"
    osascript -e "tell application \"Airfoil\" to connect to (first speaker whose name is \"$speaker\")" 2>/dev/null || true
}

# Disconnect a single speaker by name
airfoil_disconnect() {
    local speaker="$1"
    osascript -e "tell application \"Airfoil\" to disconnect from (first speaker whose name is \"$speaker\")" 2>/dev/null || true
}

# Set volume for a speaker (0.0 to 1.0)
airfoil_volume() {
    local speaker="$1"
    local volume="$2"
    osascript -e "tell application \"Airfoil\" to set (volume of (first speaker whose name is \"$speaker\")) to $volume" 2>/dev/null || true
}

# Disconnect all speakers in the ALL_SPEAKERS list
airfoil_disconnect_all() {
    for speaker in "${ALL_SPEAKERS[@]}"; do
        airfoil_disconnect "$speaker"
    done
}

# Set Airfoil's audio source to Spotify
# This ensures the right app's audio is being routed
airfoil_set_source_spotify() {
    osascript -e 'tell application "Airfoil"
        set theSource to (first application source whose name contains "Spotify")
        set current audio source to theSource
    end tell' 2>/dev/null || true
}

# Get a list of currently connected speakers
airfoil_connected_speakers() {
    osascript -e 'tell application "Airfoil" to get name of every speaker whose connected is true' 2>/dev/null || echo "None"
}

# ============================================================================
# SCENE FUNCTIONS
# Each scene configures speakers and starts a playlist
# ============================================================================

# Morning scene: Gentle start to the day
# - Sonos Move only at 40% volume
# - Morning playlist for a calm wake-up
scene_morning() {
    echo "🌅 Starting Morning scene..."
    
    # Set Airfoil source to Spotify
    airfoil_set_source_spotify
    
    # Connect Sonos Move at 40%
    airfoil_connect "Sonos Move"
    sleep 0.5
    airfoil_volume "Sonos Move" 0.4
    
    # Start playlist
    "$SPOTIFY_CMD" play "$PLAYLIST_MORNING"
    "$SPOTIFY_CMD" volume 100
    
    echo "✅ Morning: Sonos Move @ 40%, Morning Playlist"
}

# Party scene: All speakers, maximum fun
# - Every speaker in the house at 70%
# - Rock party playlist for maximum energy
scene_party() {
    echo "🎉 Starting Party scene..."
    
    # Set Airfoil source to Spotify
    airfoil_set_source_spotify
    
    # Connect all speakers at 70%
    for speaker in "${ALL_SPEAKERS[@]}"; do
        airfoil_connect "$speaker"
        sleep 0.3
        airfoil_volume "$speaker" 0.7
    done
    
    # Start playlist at full Spotify volume
    "$SPOTIFY_CMD" play "$PLAYLIST_PARTY"
    "$SPOTIFY_CMD" volume 100
    
    echo "✅ Party: All speakers @ 70%, Party Mix"
}

# Chill scene: Relaxation mode
# - Sonos Move only at 30% volume
# - Chill lounge playlist for unwinding
scene_chill() {
    echo "😌 Starting Chill scene..."
    
    # Set Airfoil source to Spotify
    airfoil_set_source_spotify
    
    # Connect Sonos Move at 30%
    airfoil_connect "Sonos Move"
    sleep 0.5
    airfoil_volume "Sonos Move" 0.3
    
    # Start playlist
    "$SPOTIFY_CMD" play "$PLAYLIST_CHILL"
    "$SPOTIFY_CMD" volume 100
    
    echo "✅ Chill: Sonos Move @ 30%, Chill Lounge"
}

# Off scene: Stop everything
# - Pause Spotify
# - Disconnect all speakers
scene_off() {
    echo "🔇 Stopping music..."
    
    # Pause Spotify
    "$SPOTIFY_CMD" pause 2>/dev/null || true
    
    # Disconnect all speakers
    airfoil_disconnect_all
    
    echo "✅ Music stopped, all speakers disconnected"
}

# Show current status: what's playing, which speakers are connected
show_status() {
    echo "🏠 Home Music Status"
    echo "===================="
    echo ""
    echo "Spotify:"
    "$SPOTIFY_CMD" status 2>/dev/null || echo "  Not playing"
    echo ""
    echo "Connected Speakers:"
    local connected
    connected=$(airfoil_connected_speakers)
    if [[ "$connected" == "None" || -z "$connected" ]]; then
        echo "  None"
    else
        echo "  $connected"
    fi
}

# ============================================================================
# MAIN - Command dispatcher
# ============================================================================
case "${1:-}" in
    morning)
        scene_morning
        ;;
    party)
        scene_party
        ;;
    chill)
        scene_chill
        ;;
    off|stop)
        scene_off
        ;;
    status)
        show_status
        ;;
    *)
        cat <<EOF
🏠 Home Music - Whole-house music scenes

Usage: home-music <scene>

Scenes:
  morning    Morning Playlist on Sonos Move (40% volume)
  party      Party Mode - all speakers at 70%
  chill      Chill Playlist on Sonos Move (30% volume)
  off        Stop music, disconnect all speakers
  status     Show current state

Examples:
  home-music morning
  home-music party
  home-music off
EOF
        exit 1
        ;;
esac
```

