# plexctl — Plex Media Server Control

> Standalone CLI for controlling Plex Media Server and clients via the Plex API

## When to Use

**Trigger phrases:**
- "play [title] on Plex"
- "search Plex for [query]"
- "what's playing on Plex"
- "pause/resume Plex"
- "show me what's on deck"
- "what's new on Plex"
- "list Plex clients"
- "tell me about [movie/show]"

**Use this skill when:**
- User wants to play specific content on Plex
- User wants to search their Plex library
- User wants to control playback (pause, resume, stop, next, prev)
- User wants to see what's currently playing
- User wants to browse recently added content
- User wants to see continue watching (on-deck)
- User wants detailed info about a title

**Don't use this skill when:**
- User wants Apple TV-specific navigation (use ClawTV instead)
- User wants vision-based automation (use ClawTV instead)
- User wants to manage Plex server settings (use Plex web UI)

## Commands

### Setup
```bash
plexctl setup
```
Interactive first-time setup:
- Plex server URL (e.g., http://192.168.86.86:32400)
- Plex token
- Default client selection

### Playback
```bash
# Play a movie (fuzzy search)
plexctl play "Fight Club"
plexctl play "inception"

# Play specific TV episode
plexctl play "The Office" -s 3 -e 10
plexctl play "Westworld" --season 2 --episode 6

# Play on specific client (overrides default)
plexctl play "Matrix" -c "Living Room TV"
```

### Playback Control
```bash
plexctl pause              # Pause current playback
plexctl resume             # Resume playback
plexctl stop               # Stop playback
plexctl next               # Skip to next track/episode
plexctl prev               # Go to previous track/episode
```

### Search & Discovery
```bash
# Search across all libraries
plexctl search "matrix"
plexctl search "breaking bad"

# Recently added content
plexctl recent             # Last 10 items
plexctl recent -n 20       # Last 20 items

# Continue watching (on-deck)
plexctl on-deck

# What's currently playing
plexctl now-playing

# Detailed info about a title
plexctl info "Inception"
plexctl info "The Office"
```

### Library Management
```bash
# List all libraries
plexctl libraries

# List available clients
plexctl clients
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install plexapi
```

### 2. Run Setup
```bash
plexctl setup
```

You'll need:
- **Plex server URL**: Usually `http://[local-ip]:32400`
- **Plex token**: Get from Settings → Account → Authorized Devices
  - Or from browser URL when logged into Plex Web
  - Look for `X-Plex-Token` parameter
- **Default client**: The tool will discover available clients

### 3. Verify
```bash
plexctl clients            # Should list your devices
plexctl libraries          # Should list your libraries
plexctl search "test"      # Should return results
```

## Required Credentials

Config stored in `~/.plexctl/config.json`:

```json
{
  "plex_url": "http://192.168.86.86:32400",
  "plex_token": "your-plex-token-here",
  "default_client": "Apple TV"
}
```

### Getting Your Plex Token

**Method 1: Settings Page**
1. Log into Plex Web (app.plex.tv)
2. Settings → Account → Authorized Devices
3. Look for your token in the page source or URL

**Method 2: Browser URL**
1. Open any Plex Web page while logged in
2. Check the URL for `X-Plex-Token=...`
3. Copy the token value

**Method 3: XML Direct Method**
1. Navigate to: `http://[your-plex-ip]:32400/?X-Plex-Token=`
2. View page source
3. Look for `authToken` attribute

## Privacy & Data

- **Local only**: Connects directly to your Plex Media Server on your local network
- **No cloud APIs**: All communication is local (unless using Plex cloud discovery as fallback)
- **No external services**: No data sent to third parties
- **No telemetry**: No usage tracking or analytics
- **Config storage**: Only stores Plex URL, token, and default client locally

**Note**: Plex cloud discovery (MyPlex) is only used as a fallback when local GDM discovery fails. All media playback is direct to your local server.

## Common Use Cases

### 1. Quick Movie Playback
```bash
plexctl play "Fight Club"
```
Searches library, finds best match, starts playing on default client.

### 2. Binge Watching TV Shows
```bash
plexctl play "Breaking Bad" -s 1 -e 1
# ... watch episode ...
plexctl next                    # Next episode
plexctl next                    # Next episode
```

### 3. Continue Watching
```bash
plexctl on-deck                 # See what's in progress
plexctl play "Show Name"        # Resume from where you left off
```

### 4. Browse New Content
```bash
plexctl recent                  # See what's new
plexctl info "Movie Title"      # Get details
plexctl play "Movie Title"      # Watch it
```

### 5. Multi-Client Control
```bash
plexctl clients                           # List all clients
plexctl play "Movie" -c "Bedroom TV"      # Play on specific client
plexctl pause -c "Living Room TV"         # Pause specific client
```

### 6. Library Search
```bash
plexctl search "christopher nolan"        # Find all Nolan films
plexctl search "breaking"                 # Fuzzy search
plexctl info "Inception"                  # Get details before watching
```

## Fuzzy Matching

The `play` and `info` commands use fuzzy search:
- "fight club" → "Fight Club (1999)"
- "inception" → "Inception"
- "office" → "The Office (U.S.)"

Exact matches are prioritized over partial matches.

## Error Handling

**Client not found:**
```
Error: Client 'Apple TV' not found

Available clients:
  Local:
    • Living Room TV (Plex for Apple TV)
    • Bedroom (Plex Web)
```

**No results:**
```
No results found for: xyz123
```

**Connection failed:**
```
Error connecting to Plex server: [Errno 61] Connection refused
URL: http://192.168.86.86:32400
Check your plex_url and plex_token in config
```

## Integration with OpenClaw

When a user asks to play something on Plex:

1. **Parse the request** — extract title, season, episode
2. **Choose command:**
   - Movie: `plexctl play "Title"`
   - TV show specific episode: `plexctl play "Show" -s N -e N`
   - Search first: `plexctl search "query"` then `plexctl play "Title"`
3. **Execute and report** — run command, share output with user

**Example agent flow:**
```
User: "Play Fight Club on Plex"
Agent: [exec] plexctl play "Fight Club"
Output: Found: Fight Club (1999) (movie)
        ✓ Playing on Apple TV
Agent: "Now playing Fight Club on your Apple TV"
```

## Troubleshooting

**Can't connect to Plex:**
- Verify server is running
- Check URL (should be http://IP:32400, not https)
- Verify token is correct
- Check firewall settings

**Client not found:**
- Make sure Plex app is open on the client device
- Run `plexctl clients` to see available clients
- Try cloud discovery (automatic fallback)
- Restart Plex app on client device

**Playback fails:**
- Verify client can play the content type
- Check client is still active (`plexctl clients`)
- Try playing manually in Plex app first
- Check Plex server logs

**Search returns no results:**
- Verify content exists in your library
- Try broader search terms
- Check library is scanned and up-to-date
- Run `plexctl libraries` to verify library access

## Performance

- **Local GDM discovery**: ~100ms
- **Cloud fallback discovery**: ~500-1000ms
- **Search**: ~200-500ms depending on library size
- **Playback start**: ~500ms
- **Control commands**: ~100ms

All operations are direct Plex API calls — no vision, no screenshots, no AI inference needed.

## Differences from ClawTV

| Feature | plexctl | ClawTV |
|---------|---------|--------|
| Plex control | ✅ Direct API | ✅ API + Vision |
| Apple TV remote | ❌ | ✅ |
| Vision-based navigation | ❌ | ✅ |
| Any streaming app | ❌ | ✅ |
| Speed | ⚡ Instant | 🐢 Slower (screenshots) |
| Dependencies | plexapi only | pyatv, Anthropic API, QuickTime |
| Use case | Plex-only control | Universal TV automation |

**When to use plexctl**: Fast, direct Plex control  
**When to use ClawTV**: Complex navigation, non-Plex apps, vision-based automation

## [Additional Markdown]

### README.md

# plexctl

> Standalone CLI for controlling Plex Media Server and clients via the Plex API

Fast, simple Plex control from the command line. No Apple TV, no vision, no automation — just direct Plex API calls.

## What It Does

- **Play content** — Movies, TV shows, music with fuzzy search
- **Control playback** — Pause, resume, stop, next, previous
- **Search library** — Find content across all your Plex libraries
- **Browse content** — Recently added, on-deck (continue watching)
- **Get info** — Detailed metadata about any title
- **Multi-client** — Control any Plex client on your network

## Quick Start

### 1. Install
```bash
pip install plexapi
```

### 2. Setup
```bash
chmod +x plexctl.py
./plexctl.py setup
```

You'll need:
- Plex server URL (e.g., `http://192.168.86.86:32400`)
- Plex token (see [Getting Your Plex Token](#getting-your-plex-token))
- Default client (auto-discovered during setup)

### 3. Use
```bash
./plexctl.py play "Fight Club"
./plexctl.py search "matrix"
./plexctl.py now-playing
./plexctl.py pause
```

## All Commands

### Playback
```bash
# Play a movie
plexctl play "Inception"
plexctl play "fight club"

# Play TV show episode
plexctl play "The Office" -s 3 -e 10
plexctl play "Breaking Bad" --season 5 --episode 14

# Play on specific client
plexctl play "Matrix" -c "Bedroom TV"
```

### Playback Control
```bash
plexctl pause              # Pause current playback
plexctl resume             # Resume playback
plexctl stop               # Stop playback
plexctl next               # Next track/episode
plexctl prev               # Previous track/episode
```

### Search & Discovery
```bash
# Search library
plexctl search "christopher nolan"
plexctl search "breaking"

# Recently added
plexctl recent             # Last 10 items
plexctl recent -n 20       # Last 20 items

# Continue watching
plexctl on-deck

# What's playing
plexctl now-playing

# Get detailed info
plexctl info "Inception"
```

### Library
```bash
plexctl libraries          # List all libraries
plexctl clients            # List available clients
```

## Setup Guide

### Getting Your Plex Token

**Option 1: Settings Page**
1. Log into [Plex Web](https://app.plex.tv)
2. Go to Settings → Account → Authorized Devices
3. Look for `X-Plex-Token` in the URL or page source

**Option 2: Browser URL**
1. Open any Plex Web page while logged in
2. Look for `X-Plex-Token=...` in the URL
3. Copy the token value

**Option 3: XML Direct Method**
```bash
# Navigate to this URL in your browser:
http://[your-plex-ip]:32400/?X-Plex-Token=

# View page source, look for "authToken" attribute
```

### Finding Your Plex Server URL

Your Plex server URL is typically:
```
http://[local-ip]:32400
```

Common patterns:
- `http://192.168.1.100:32400`
- `http://192.168.86.86:32400`
- `http://10.0.0.50:32400`

**Finding your server IP:**
1. Open Plex Web at app.plex.tv
2. Settings → Network → Show Advanced
3. Look for "LAN Networks" or check your router's device list

### Config File

Config is stored at `~/.plexctl/config.json`:

```json
{
  "plex_url": "http://192.168.86.86:32400",
  "plex_token": "your-plex-token-here",
  "default_client": "Apple TV"
}
```

You can manually edit this file or run `plexctl setup` to reconfigure.

## Features

### Fuzzy Search
The `play` and `info` commands use fuzzy matching:
- "fight club" → "Fight Club (1999)"
- "inception" → "Inception"
- "office" → "The Office (U.S.)"

Exact matches are prioritized.

### Multi-Client Support
Control any Plex client on your network:
- Apple TV
- Roku
- Shield TV
- Web browsers
- Mobile apps
- Smart TVs

Discovers clients via local GDM and cloud MyPlex (fallback).

### Smart Episode Navigation
For TV shows, specify season and episode:
```bash
plexctl play "Show Name" -s 2 -e 6
```

The tool searches for the show, navigates to the specific season and episode, then plays it.

### Now Playing Status
See what's playing across all clients:
```bash
plexctl now-playing
```

Shows:
- Client name
- Currently playing title
- Playback state (playing/paused)
- Progress (time position)

### Recently Added
Browse new content:
```bash
plexctl recent
```

Shows last 10 items added to your library (movies, TV episodes, music).

### On-Deck (Continue Watching)
Pick up where you left off:
```bash
plexctl on-deck
```

Shows all in-progress content with completion percentage.

### Detailed Info
Get metadata about any title:
```bash
plexctl info "Inception"
```

Shows:
- Year, rating, content rating
- Duration, genres, cast, director
- Full plot summary
- Season/episode counts (for TV shows)

## Examples

### Binge Watching
```bash
# Start a show
plexctl play "Breaking Bad" -s 1 -e 1

# Next episode
plexctl next

# Pause for snacks
plexctl pause

# Resume
plexctl resume

# Next episode
plexctl next
```

### Movie Night
```bash
# Browse recent additions
plexctl recent

# Get details
plexctl info "The Matrix"

# Play it
plexctl play "The Matrix"

# Pause for bathroom break
plexctl pause

# Resume
plexctl resume
```

### Search & Play
```bash
# Search for Nolan films
plexctl search "christopher nolan"

# Get info about one
plexctl info "Interstellar"

# Play it
plexctl play "Interstellar"
```

### Multi-Room Control
```bash
# List all clients
plexctl clients

# Play on bedroom TV
plexctl play "Movie" -c "Bedroom TV"

# Pause living room
plexctl pause -c "Living Room TV"

# Check what's playing everywhere
plexctl now-playing
```

## Troubleshooting

### Can't Connect to Plex Server
**Symptoms:**
```
Error connecting to Plex server: [Errno 61] Connection refused
```

**Solutions:**
- Verify Plex Media Server is running
- Check the URL (should be `http://`, not `https://`)
- Verify the IP address is correct
- Check firewall settings
- Try accessing the URL in a browser: `http://[ip]:32400/web`

### Client Not Found
**Symptoms:**
```
Error: Client 'Apple TV' not found
```

**Solutions:**
- Make sure the Plex app is open on the client device
- Run `plexctl clients` to see available clients
- Check client name spelling (case-sensitive)
- Restart the Plex app on the client
- Wait a few seconds for client to appear on network

### No Search Results
**Symptoms:**
```
No results found for: [query]
```

**Solutions:**
- Verify content exists in your library
- Try broader search terms
- Check library has been scanned recently
- Run `plexctl libraries` to verify library access
- Rescan library in Plex Web

### Playback Fails
**Symptoms:**
```
Error: Playback failed: [error]
```

**Solutions:**
- Verify client can play the content format
- Check client is still active: `plexctl clients`
- Try playing manually in Plex app first
- Check Plex server logs for errors
- Verify network connectivity

## Performance

All operations are direct Plex API calls:

| Operation | Typical Speed |
|-----------|---------------|
| Local client discovery | ~100ms |
| Cloud fallback discovery | ~500-1000ms |
| Search | ~200-500ms |
| Playback start | ~500ms |
| Control commands | ~100ms |

No vision processing, no screenshots, no AI inference — just fast API calls.

## Requirements

- Python 3.7+
- `plexapi` library (`pip install plexapi`)
- Plex Media Server (running on your network)
- At least one Plex client (Apple TV, Roku, etc.)

## Privacy

- **Local only**: All communication is with your local Plex server
- **No cloud APIs**: Direct network connection (cloud discovery is optional fallback)
- **No external services**: No data sent to third parties
- **No telemetry**: No usage tracking or analytics
- **Local config**: Token stored only on your machine

## Differences from ClawTV

**plexctl** is a focused, fast Plex control tool.  
**ClawTV** is a universal Apple TV automation tool with vision.

| Feature | plexctl | ClawTV |
|---------|---------|--------|
| Plex control | ✅ Direct API | ✅ API + Vision |
| Apple TV remote | ❌ | ✅ |
| Vision navigation | ❌ | ✅ |
| Any streaming app | ❌ | ✅ |
| Speed | ⚡ Instant | 🐢 Slower |
| Dependencies | plexapi only | pyatv, Anthropic, QuickTime |

**Use plexctl when**: You want fast, direct Plex control  
**Use ClawTV when**: You need universal TV automation or vision-based navigation

## License

MIT License — Copyright 2026 Akiva Solutions LLC

## Author

Built for the OpenClaw skill ecosystem.

Part of the Akiva Solutions AI agent toolkit.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akivasolutions",
  "slug": "plex-ctl",
  "displayName": "PLEX-CTL",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771046104704,
    "commit": "https://github.com/openclaw/skills/commit/26a767c7046581e42d3b1e722e36ebecafccea0c"
  },
  "history": []
}
```

### plexctl.py

```python
#!/usr/bin/env python3
"""
plexctl — Standalone Plex Media Server CLI

Control your Plex server and clients directly via the Plex API.
No Apple TV, no vision, no automation — just fast, simple Plex control.

Usage:
    plexctl setup                           # First-time setup (URL, token, client)
    plexctl play "Movie Title"              # Play a movie
    plexctl play "Show Name" -s 2 -e 6      # Play specific episode
    plexctl search "query"                  # Search across all libraries
    plexctl now-playing                     # What's currently playing
    plexctl pause                           # Pause playback
    plexctl resume                          # Resume playback
    plexctl stop                            # Stop playback
    plexctl next                            # Next track/episode
    plexctl prev                            # Previous track/episode
    plexctl clients                         # List available clients
    plexctl libraries                       # List all libraries
    plexctl recent                          # Recently added content
    plexctl on-deck                         # Continue watching
    plexctl info "Title"                    # Detailed info about a title

Config: ~/.plexctl/config.json
"""

import argparse
import json
import os
import sys
from typing import Optional


CONFIG_PATH = os.path.expanduser("~/.plexctl/config.json")


# ---------------------------------------------------------------------------
# Config Management
# ---------------------------------------------------------------------------

def load_config():
    """Load config from ~/.plexctl/config.json"""
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH) as f:
            return json.load(f)
    return {}


def save_config(cfg):
    """Save config to ~/.plexctl/config.json"""
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump(cfg, f, indent=2)
    print(f"✓ Config saved to {CONFIG_PATH}")


# ---------------------------------------------------------------------------
# Plex Connection
# ---------------------------------------------------------------------------

def connect_plex():
    """Connect to Plex server using config credentials."""
    try:
        from plexapi.server import PlexServer
    except ImportError:
        print("Error: plexapi not installed")
        print("Install with: pip install plexapi")
        sys.exit(1)

    cfg = load_config()
    url = cfg.get("plex_url")
    token = cfg.get("plex_token")

    if not url or not token:
        print("Error: Plex not configured")
        print("Run: plexctl setup")
        sys.exit(1)

    try:
        return PlexServer(url, token)
    except Exception as e:
        print(f"Error connecting to Plex server: {e}")
        print(f"URL: {url}")
        print("Check your plex_url and plex_token in config")
        sys.exit(1)


def get_client(plex, client_name: Optional[str] = None):
    """Get a Plex client. Tries local GDM first, then cloud resources."""
    cfg = load_config()
    if client_name is None:
        client_name = cfg.get("default_client")
    
    if not client_name:
        print("Error: No client specified and no default_client in config")
        print("Run: plexctl setup")
        sys.exit(1)

    # Try local GDM discovery first (fastest)
    try:
        return plex.client(client_name)
    except Exception:
        pass

    # Fallback: cloud discovery via MyPlex account
    try:
        account = plex.myPlexAccount()
        for res in account.resources():
            if "player" in res.provides and res.name == client_name:
                return res.connect()
    except Exception:
        pass

    # Show what's available
    print(f"Error: Client '{client_name}' not found")
    print("\nAvailable clients:")
    
    # Local clients
    local_clients = plex.clients()
    if local_clients:
        print("  Local:")
        for c in local_clients:
            print(f"    • {c.title} ({c.product})")
    
    # Cloud clients
    try:
        account = plex.myPlexAccount()
        cloud_players = [r for r in account.resources() if "player" in r.provides]
        if cloud_players:
            print("  Cloud:")
            for r in cloud_players:
                print(f"    • {r.name}")
    except Exception:
        pass
    
    print("\nMake sure the Plex app is open on your client device.")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_setup():
    """Interactive first-time setup."""
    print("=== Plex Setup ===\n")
    
    # Get Plex server URL
    default_url = "http://192.168.86.86:32400"
    url = input(f"Plex server URL [{default_url}]: ").strip() or default_url
    
    # Get Plex token
    print("\nHow to get your Plex token:")
    print("  1. Go to Settings → Account → Authorized Devices")
    print("  2. Or copy from browser URL: app.plex.tv/desktop/#!/settings/account")
    print("  3. Look for X-Plex-Token in the URL or page source")
    token = input("\nPlex token: ").strip()
    
    if not token:
        print("Error: Token required")
        sys.exit(1)
    
    # Test connection
    print("\nConnecting to Plex...")
    try:
        from plexapi.server import PlexServer
        plex = PlexServer(url, token)
        print(f"✓ Connected to: {plex.friendlyName}")
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        sys.exit(1)
    
    # Discover clients
    print("\nDiscovering clients...")
    clients = plex.clients()
    
    if not clients:
        print("Warning: No local clients found (make sure Plex app is open)")
        default_client = input("Default client name: ").strip()
    else:
        print("\nAvailable clients:")
        for i, c in enumerate(clients):
            print(f"  [{i}] {c.title} ({c.product} on {c.platform})")
        
        if len(clients) == 1:
            idx = 0
        else:
            idx = int(input(f"\nSelect default client [0-{len(clients)-1}]: "))
        
        default_client = clients[idx].title
    
    # Save config
    cfg = {
        "plex_url": url,
        "plex_token": token,
        "default_client": default_client
    }
    save_config(cfg)
    
    print(f"\n✓ Setup complete!")
    print(f"  Default client: {default_client}")
    print(f"\nTry: plexctl search \"fight club\"")


def cmd_play(query: str, season: Optional[int] = None, episode: Optional[int] = None, 
             client_name: Optional[str] = None):
    """Play content via Plex API with fuzzy search."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    # Search across all libraries
    results = plex.search(query)
    if not results:
        print(f"No results found for: {query}")
        return False
    
    # Prefer exact matches, fallback to first result
    item = results[0]
    for r in results:
        if r.title.lower() == query.lower():
            item = r
            break
    
    print(f"Found: {item.title} ({item.type})", end="")
    if hasattr(item, 'year') and item.year:
        print(f" [{item.year}]", end="")
    print()
    
    # Navigate to specific episode if requested
    if season is not None and hasattr(item, 'season'):
        try:
            ep = item.season(season).episode(episode or 1)
            print(f"  → S{season:02d}E{(episode or 1):02d}: {ep.title}")
            item = ep
        except Exception as e:
            print(f"Error: Could not find S{season}E{episode or 1}: {e}")
            return False
    
    # Play it
    try:
        client.playMedia(item)
        print(f"✓ Playing on {client.title}")
        return True
    except Exception as e:
        print(f"Error: Playback failed: {e}")
        return False


def cmd_search(query: str):
    """Search Plex library and display results."""
    plex = connect_plex()
    results = plex.search(query)
    
    if not results:
        print(f"No results for: {query}")
        return
    
    print(f"Results for '{query}':\n")
    for r in results[:20]:
        icon = {
            "movie": "🎬",
            "show": "📺",
            "episode": "  📺",
            "artist": "🎵",
            "album": "💿",
            "track": "  🎵"
        }.get(r.type, "  ")
        
        extra = ""
        if r.type == "movie" and hasattr(r, 'year') and r.year:
            extra = f" ({r.year})"
        elif r.type == "show" and hasattr(r, 'childCount'):
            extra = f" ({r.childCount} seasons)"
        elif r.type == "episode":
            extra = f" — S{r.parentIndex:02d}E{r.index:02d}"
        elif r.type == "album" and hasattr(r, 'year') and r.year:
            extra = f" ({r.year})"
        
        print(f"{icon} {r.title}{extra}")


def cmd_now_playing():
    """Show what's currently playing on all clients."""
    plex = connect_plex()
    clients = plex.clients()
    
    if not clients:
        print("No active clients found")
        return
    
    print("Currently playing:\n")
    for client in clients:
        try:
            timeline = client.timeline
            if timeline and timeline.state != "stopped":
                media = timeline
                pos_min = int(media.time / 60000) if media.time else 0
                dur_min = int(media.duration / 60000) if media.duration else 0
                print(f"🔊 {client.title}")
                print(f"   {media.title}")
                if hasattr(media, 'grandparentTitle') and media.grandparentTitle:
                    print(f"   {media.grandparentTitle} — S{media.parentIndex:02d}E{media.index:02d}")
                print(f"   {media.state.upper()} [{pos_min}:{pos_min%60:02d} / {dur_min}:{dur_min%60:02d}]")
            else:
                print(f"⏸️  {client.title} — idle")
        except Exception as e:
            print(f"⚠️  {client.title} — {e}")
        print()


def cmd_pause(client_name: Optional[str] = None):
    """Pause current playback."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    try:
        client.pause()
        print(f"⏸️  Paused on {client.title}")
    except Exception as e:
        print(f"Error: {e}")


def cmd_resume(client_name: Optional[str] = None):
    """Resume playback."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    try:
        client.play()
        print(f"▶️  Resumed on {client.title}")
    except Exception as e:
        print(f"Error: {e}")


def cmd_stop(client_name: Optional[str] = None):
    """Stop playback."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    try:
        client.stop()
        print(f"⏹️  Stopped on {client.title}")
    except Exception as e:
        print(f"Error: {e}")


def cmd_next(client_name: Optional[str] = None):
    """Skip to next track/episode."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    try:
        client.skipNext()
        print(f"⏭️  Next on {client.title}")
    except Exception as e:
        print(f"Error: {e}")


def cmd_prev(client_name: Optional[str] = None):
    """Skip to previous track/episode."""
    plex = connect_plex()
    client = get_client(plex, client_name)
    
    try:
        client.skipPrevious()
        print(f"⏮️  Previous on {client.title}")
    except Exception as e:
        print(f"Error: {e}")


def cmd_clients():
    """List available Plex clients."""
    plex = connect_plex()
    clients = plex.clients()
    
    print("Available clients:\n")
    if clients:
        print("Local (GDM):")
        for c in clients:
            print(f"  • {c.title}")
            print(f"    {c.product} on {c.platform}")
            print(f"    {c.address}:{c.port}")
            print()
    else:
        print("  (none)")
    
    # Also check cloud
    try:
        account = plex.myPlexAccount()
        cloud_players = [r for r in account.resources() if "player" in r.provides]
        if cloud_players:
            print("\nCloud (MyPlex):")
            for r in cloud_players:
                print(f"  • {r.name}")
                print(f"    {r.product}")
                print()
    except Exception:
        pass


def cmd_libraries():
    """List all Plex libraries with item counts."""
    plex = connect_plex()
    
    print("Libraries:\n")
    for section in plex.library.sections():
        icon = {
            "movie": "🎬",
            "show": "📺",
            "artist": "🎵"
        }.get(section.type, "📁")
        
        print(f"{icon} {section.title}")
        print(f"   {section.type} — {section.totalSize} items")
        print()


def cmd_recent(limit: int = 10):
    """Show recently added content."""
    plex = connect_plex()
    
    print(f"Recently added (last {limit}):\n")
    recent = plex.library.recentlyAdded()[:limit]
    
    for item in recent:
        icon = {
            "movie": "🎬",
            "show": "📺",
            "episode": "  📺",
            "album": "💿",
            "track": "  🎵"
        }.get(item.type, "  ")
        
        title = item.title
        extra = ""
        
        if item.type == "movie" and hasattr(item, 'year') and item.year:
            extra = f" ({item.year})"
        elif item.type == "episode":
            title = f"{item.grandparentTitle} — S{item.parentIndex:02d}E{item.index:02d}: {item.title}"
        elif item.type == "show" and hasattr(item, 'year') and item.year:
            extra = f" ({item.year})"
        
        print(f"{icon} {title}{extra}")


def cmd_on_deck():
    """Show on-deck (continue watching) items."""
    plex = connect_plex()
    
    print("On Deck (continue watching):\n")
    on_deck = plex.library.onDeck()
    
    if not on_deck:
        print("  (nothing on deck)")
        return
    
    for item in on_deck:
        icon = {
            "movie": "🎬",
            "episode": "📺"
        }.get(item.type, "  ")
        
        title = item.title
        if item.type == "episode":
            title = f"{item.grandparentTitle} — S{item.parentIndex:02d}E{item.index:02d}: {item.title}"
        
        # Show progress if available
        if hasattr(item, 'viewOffset') and item.viewOffset:
            progress = int((item.viewOffset / item.duration) * 100) if item.duration else 0
            print(f"{icon} {title} [{progress}%]")
        else:
            print(f"{icon} {title}")


def cmd_info(query: str):
    """Show detailed info about a specific title."""
    plex = connect_plex()
    results = plex.search(query)
    
    if not results:
        print(f"No results found for: {query}")
        return
    
    # Prefer exact matches
    item = results[0]
    for r in results:
        if r.title.lower() == query.lower():
            item = r
            break
    
    print(f"\n{item.title}\n{'=' * len(item.title)}\n")
    
    # Type-specific info
    if item.type == "movie":
        if hasattr(item, 'year') and item.year:
            print(f"Year: {item.year}")
        if hasattr(item, 'rating') and item.rating:
            print(f"Rating: {item.rating}/10")
        if hasattr(item, 'contentRating') and item.contentRating:
            print(f"Content Rating: {item.contentRating}")
        if hasattr(item, 'duration') and item.duration:
            minutes = int(item.duration / 60000)
            print(f"Duration: {minutes} min")
        if hasattr(item, 'genres'):
            genres = [g.tag for g in item.genres]
            print(f"Genres: {', '.join(genres)}")
        if hasattr(item, 'directors'):
            directors = [d.tag for d in item.directors]
            print(f"Directors: {', '.join(directors)}")
        if hasattr(item, 'roles'):
            actors = [a.tag for a in item.roles[:5]]
            print(f"Cast: {', '.join(actors)}")
    
    elif item.type == "show":
        if hasattr(item, 'year') and item.year:
            print(f"Year: {item.year}")
        if hasattr(item, 'rating') and item.rating:
            print(f"Rating: {item.rating}/10")
        if hasattr(item, 'contentRating') and item.contentRating:
            print(f"Content Rating: {item.contentRating}")
        if hasattr(item, 'childCount'):
            print(f"Seasons: {item.childCount}")
        if hasattr(item, 'leafCount'):
            print(f"Episodes: {item.leafCount}")
        if hasattr(item, 'genres'):
            genres = [g.tag for g in item.genres]
            print(f"Genres: {', '.join(genres)}")
    
    elif item.type == "episode":
        print(f"Show: {item.grandparentTitle}")
        print(f"Season: {item.parentIndex}")
        print(f"Episode: {item.index}")
        if hasattr(item, 'rating') and item.rating:
            print(f"Rating: {item.rating}/10")
        if hasattr(item, 'duration') and item.duration:
            minutes = int(item.duration / 60000)
            print(f"Duration: {minutes} min")
    
    # Summary (all types)
    if hasattr(item, 'summary') and item.summary:
        print(f"\nSummary:\n{item.summary}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="plexctl — Standalone Plex Media Server CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  plexctl setup
  plexctl play "Fight Club"
  plexctl play "The Office" -s 3 -e 10
  plexctl search "matrix"
  plexctl now-playing
  plexctl pause
  plexctl resume
  plexctl clients
  plexctl libraries
  plexctl recent
  plexctl on-deck
  plexctl info "Inception"
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command")
    
    # setup
    subparsers.add_parser("setup", help="First-time setup")
    
    # play
    play_parser = subparsers.add_parser("play", help="Play content")
    play_parser.add_argument("query", help="Title to search for")
    play_parser.add_argument("-s", "--season", type=int, help="Season number (for TV shows)")
    play_parser.add_argument("-e", "--episode", type=int, help="Episode number (for TV shows)")
    play_parser.add_argument("-c", "--client", help="Client name (overrides default)")
    
    # search
    search_parser = subparsers.add_parser("search", help="Search library")
    search_parser.add_argument("query", help="Search query")
    
    # now-playing
    subparsers.add_parser("now-playing", help="Show what's currently playing")
    
    # playback controls
    pause_parser = subparsers.add_parser("pause", help="Pause playback")
    pause_parser.add_argument("-c", "--client", help="Client name")
    
    resume_parser = subparsers.add_parser("resume", help="Resume playback")
    resume_parser.add_argument("-c", "--client", help="Client name")
    
    stop_parser = subparsers.add_parser("stop", help="Stop playback")
    stop_parser.add_argument("-c", "--client", help="Client name")
    
    next_parser = subparsers.add_parser("next", help="Next track/episode")
    next_parser.add_argument("-c", "--client", help="Client name")
    
    prev_parser = subparsers.add_parser("prev", help="Previous track/episode")
    prev_parser.add_argument("-c", "--client", help="Client name")
    
    # discovery
    subparsers.add_parser("clients", help="List available clients")
    subparsers.add_parser("libraries", help="List all libraries")
    
    # content discovery
    recent_parser = subparsers.add_parser("recent", help="Recently added content")
    recent_parser.add_argument("-n", "--limit", type=int, default=10, help="Number of items")
    
    subparsers.add_parser("on-deck", help="Continue watching")
    
    # info
    info_parser = subparsers.add_parser("info", help="Detailed info about a title")
    info_parser.add_argument("query", help="Title to look up")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(0)
    
    # Route to command handlers
    if args.command == "setup":
        cmd_setup()
    elif args.command == "play":
        cmd_play(args.query, args.season, args.episode, args.client)
    elif args.command == "search":
        cmd_search(args.query)
    elif args.command == "now-playing":
        cmd_now_playing()
    elif args.command == "pause":
        cmd_pause(args.client)
    elif args.command == "resume":
        cmd_resume(args.client)
    elif args.command == "stop":
        cmd_stop(args.client)
    elif args.command == "next":
        cmd_next(args.client)
    elif args.command == "prev":
        cmd_prev(args.client)
    elif args.command == "clients":
        cmd_clients()
    elif args.command == "libraries":
        cmd_libraries()
    elif args.command == "recent":
        cmd_recent(args.limit)
    elif args.command == "on-deck":
        cmd_on_deck()
    elif args.command == "info":
        cmd_info(args.query)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
plexapi>=4.15.0
```

### verify.sh

```shell
#!/bin/bash
# Verification script for plexctl installation

echo "=== plexctl Installation Verification ==="
echo

# Check directory
echo "📁 Directory: $(pwd)"
echo

# Check files
echo "📄 Files:"
ls -lh plexctl.py SKILL.md README.md requirements.txt LICENSE
echo

# Check executable
echo "🔧 Executable permissions:"
ls -l plexctl.py | cut -d' ' -f1
echo

# Check Python
echo "🐍 Python version:"
python3 --version
echo

# Check plexapi
echo "📦 plexapi status:"
python3 -c "import plexapi; print(f'✓ plexapi {plexapi.__version__} installed')" 2>/dev/null || echo "⚠️  plexapi not installed (run: pip install plexapi)"
echo

# Check git
echo "📚 Git status:"
git log --oneline -1
echo

# Check GitHub
echo "🌐 GitHub repo:"
git remote -v | grep fetch
echo

# Check help
echo "📖 Help text:"
./plexctl.py --help | head -20
echo

echo "✅ Verification complete!"
echo
echo "Next steps:"
echo "  1. Install dependencies: pip install -r requirements.txt"
echo "  2. Run setup: ./plexctl.py setup"
echo "  3. Test: ./plexctl.py clients"
```

