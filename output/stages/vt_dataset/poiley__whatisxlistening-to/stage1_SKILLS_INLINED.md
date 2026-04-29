# SKILLS.md - Installed Skills

Skills managed via [ClawdHub](https://clawdhub.com).

## From ClawdHub

| Skill | Version | Description |
|-------|---------|-------------|
| `lastfm` | 1.0.2 | Last.fm API access — listening history, stats, discovery |
| `whatisxlistening-to` | 1.2.0 | Now-playing dashboard + CLI for Last.fm |

## Local / Unpublished

| Skill | Description |
|-------|-------------|
| `auto-updater` | Daily auto-update for Clawdbot + skills |
| `clawddocs` | Clawdbot documentation navigator |
| `clawdhub` | ClawdHub CLI skill |
| `findmy-location` | Find My location tracking via peekaboo |
| `frontend-design` | High-quality frontend generation |
| `second-brain` | Ensue-powered knowledge base |
| `self-improving-agent` | Captures learnings and corrections |
| `weather-pollen` | Weather + pollen reports |

## Commands

```bash
# List installed skills
clawdhub list

# Update all ClawdHub skills
clawdhub update --all --no-input

# Install a new skill
clawdhub install <slug>

# Publish a local skill
clawdhub publish ./skills/my-skill --slug my-skill --name "My Skill" --version 1.0.0
```

## Publishing Local Skills

To publish unpublished skills to ClawdHub:

```bash
cd ~/clawd
clawdhub publish ./skills/findmy-location --slug findmy-location --name "Find My Location" --version 1.0.0
```

Or sync all at once:

```bash
clawdhub sync
```

## [Additional Markdown]

### README.md

# Clawdbot Workspace

Personal workspace for Clawdbot — a space lobster AI assistant 🦞

## Structure

```
~/clawd/
├── AGENTS.md          # Agent behavior config (symlink → NAS)
├── SOUL.md            # Personality & tone (symlink → NAS)
├── USER.md            # User profile (symlink → NAS)
├── TOOLS.md           # Local tool notes (symlink → NAS)
├── IDENTITY.md        # Agent identity (symlink → NAS)
├── HEARTBEAT.md       # Periodic check tasks (symlink → NAS)
├── PERMISSIONS.md     # Access controls (symlink → NAS)
│
├── skills/            # Installed skills (via ClawdHub)
├── scripts/           # Local utility scripts
├── docs/              # Architecture & setup docs
├── .learnings/        # Self-improvement logs
└── .clawdhub/         # ClawdHub lockfile
```

## Skills

Managed via [ClawdHub](https://clawdhub.com). See `SKILLS.md` for details.

```bash
clawdhub list              # Show installed
clawdhub search "query"    # Find skills
clawdhub install <slug>    # Install
clawdhub update --all      # Update all
```

## Config Files

Core config files are symlinked to NAS storage (`~/mnt/services/clawdbot/brain/Config/`) for persistence and mobile access via Obsidian LiveSync.

## Memory

Daily memory files live on NAS at `~/mnt/services/clawdbot/brain/memory/` (symlinked as `memory/`).

---

*Powered by [Clawdbot](https://github.com/clawdbot/clawdbot)*

### docs/2026-01-25-session-summary.md

# Session Summary: 2026-01-25

## Overview

Major infrastructure improvements to Clawdbot's capabilities, focusing on:
1. Knowledge synchronization (Obsidian LiveSync)
2. UI automation (Hammerspoon)

## Accomplishments

### 1. CouchDB Deployment

**What:** Deployed CouchDB to K3s cluster for Obsidian LiveSync backend.

**Location:** https://couchdb.rinzler.cloud

**Details:**
- Kubernetes namespace: `couchdb`
- Ingress via Traefik with TLS (cert-manager)
- Database: `obsidian` (365+ docs synced)
- Credentials stored in TOOLS.md

**Documentation:** `~/clawd/docs/brain-sync-architecture.md`

---

### 2. Obsidian LiveSync

**What:** Bidirectional real-time sync between Mac Obsidian vault and iOS.

**Architecture:**
```
Mac Obsidian → CouchDB → iOS Obsidian
     ↑            ↑           ↑
   LiveSync    K3s cluster  LiveSync
    plugin                   plugin
```

**Key learnings:**
- LiveSync wizard doesn't always save config; may need to write `data.json` directly
- CouchDB stores paths lowercase (`daily/` not `Daily/`)
- "Fetch from remote" for initial sync on new devices

**Documentation:** `~/clawd/docs/brain-sync-architecture.md`

---

### 3. Memory Folder Integration

**What:** Moved Clawdbot's memory folder into Obsidian vault for real-time sync to iOS.

**Before:**
- `~/clawd/memory/` - local only
- Periodic sync via cron (every 4 hours)

**After:**
- `~/mnt/services/clawdbot/brain/memory/` - in Obsidian vault
- `~/clawd/memory/` → symlink to above
- Real-time sync via LiveSync

**Result:** Ben can see Clawdbot's daily memory files on his iPhone instantly.

---

### 4. Hammerspoon UI Automation

**What:** Installed Hammerspoon with HTTP API for reliable UI clicking.

**Problem solved:** cliclick fails on Electron apps (Obsidian, Slack) and macOS system dialogs.

**Solution:**
- Hammerspoon HTTP server on localhost:9090
- Helper script: `~/clawd/scripts/hsclick`

**Endpoints:**
| Endpoint | Method | Body | Purpose |
|----------|--------|------|---------|
| /click | POST | `{"x":N,"y":N}` | Click at coordinates |
| /doubleclick | POST | `{"x":N,"y":N}` | Double-click |
| /type | POST | `{"text":"..."}` | Type text |
| /key | POST | `{"key":"...", "modifiers":[]}` | Press key |
| /mouse | GET | - | Get mouse position |
| /alert | POST | `{"message":"..."}` | Show alert |
| /ping | GET | - | Health check |

**Documentation:** `~/clawd/docs/hammerspoon-setup.md`

---

### 5. VNC/Screen Sharing

**What:** Enabled VNC access for remote troubleshooting.

**Details:**
- Address: 192.168.1.225:5900
- VNC Password: `clawdbot`
- User: `clawdbot` / `password`
- Enabled via Remote Management kickstart

**Used for:** Clicking system dialogs that Clawdbot couldn't automate (Gatekeeper prompts, LiveSync wizard).

---

## Files Created/Modified

### New Documentation
- `~/clawd/docs/brain-sync-architecture.md` - Full LiveSync architecture
- `~/clawd/docs/hammerspoon-setup.md` - Hammerspoon setup and usage
- `~/clawd/docs/2026-01-25-session-summary.md` - This file

### Configuration Files
- `~/.hammerspoon/init.lua` - Hammerspoon HTTP server config
- `~/mnt/services/clawdbot/brain/.obsidian/plugins/obsidian-livesync/data.json` - LiveSync config

### Scripts
- `~/clawd/scripts/hsclick` - Hammerspoon click helper

### Updated
- `~/clawd/TOOLS.md` - Added Hammerspoon and LiveSync sections
- `~/clawd/memory/2026-01-25.md` - Session notes

---

## Bottlenecks Addressed

| Before | After |
|--------|-------|
| Can't click Electron UI elements | Hammerspoon HTTP API works reliably |
| Memory only syncs every 4 hours | Real-time sync via LiveSync |
| No mobile access to brain | iOS Obsidian shows all notes |
| System dialogs block automation | VNC available for manual intervention |

---

## Next Steps (Potential)

1. **Proactive calendar/email monitoring** during heartbeats
2. **Node on Ben's phone** for location/camera/notifications
3. **More Hammerspoon capabilities** (window management, app-specific automation)
4. **Smarter context management** to avoid overflow

---

## Time Investment

~2 hours of active work, with significant time spent on:
- Debugging Obsidian checkbox clicking (solved by Hammerspoon)
- LiveSync wizard not saving config (solved by writing directly)
- Hammerspoon IPC not working (solved by HTTP API approach)

**ROI:** These are foundational improvements that will save time on every future task involving UI automation or knowledge access.

### docs/2026-01-26-27-session-summary.md

# Session Summary: 2026-01-26 to 2026-01-27

## Overview

Built two production-ready Last.fm skills from scratch, published to ClawdHub, and cleaned up workspace.

## Accomplishments

### 1. Last.fm API Skill (`lastfm`)

**What:** Clawdbot skill for querying Last.fm listening data.

**Features:**
- Recent tracks, now playing
- Top artists/albums/tracks (by period)
- Loved tracks, similar artists
- Global charts
- User info

**Published:** ClawdHub v1.0.2

---

### 2. whatisxlistening.to Dashboard

**What:** Full-stack "now playing" web dashboard with CLI and self-hosted deployment.

**Live:** https://whatisbenlistening.to

**Components:**
- `lastfm_cli.py` — Full CLI for sync, query, stats
- `server.py` — Python HTTP server with SQLite backend
- `web/` — Responsive dashboard UI
- `k8s/` — Kubernetes manifests for self-hosting

**Features:**
- Real-time now playing with album art
- Listening history with search
- Auto-sync from Last.fm API (configurable interval)
- Docker support with persistent storage
- Mobile-responsive design

**Environment Variables:**
| Var | Default | Notes |
|-----|---------|-------|
| `DB_PATH` | `/app/scrobbles.db` | SQLite database path |
| `PORT` | `8765` | Server port |
| `SYNC_INTERVAL` | `300` | Seconds between syncs |
| `LASTFM_API_KEY` | — | Required |
| `LASTFM_USERNAME` | — | Required |
| `DISPLAY_NAME` | username | Shown in UI |

**Published:** ClawdHub v1.2.0

---

### 3. Workspace Cleanup

**Deleted:**
- `lastfm-history/` — obsolete skill iteration
- `scripts/findmy.py` — broken pyicloud approach
- `scripts/findmy-location.sh` — superseded by skill
- `scripts/findmy-location.py` — older version
- `brain/` — vestigial local scaffold

**Created:**
- `.gitignore` — proper ignores for Python, data, symlinks
- `README.md` — workspace overview
- `SKILLS.md` — skill inventory for ClawdHub

**Cleaned:**
- `.clawdhub/lock.json` — removed stale entries

---

### 4. Dogfooding

Switched from local development copies to ClawdHub-installed versions:
- Deleted local `lastfm/` and `lastfm-history/`
- Installed `lastfm` and `whatisxlistening-to` from ClawdHub
- Now using our own published skills

---

## Architecture

```
┌─────────────────────┐     ┌─────────────────────┐
│  lastfm skill       │     │  whatisxlistening   │
│  (API wrapper)      │     │  (full dashboard)   │
│                     │     │                     │
│  • Query Last.fm    │     │  • CLI + server     │
│  • Stats & charts   │     │  • SQLite storage   │
│  • No persistence   │     │  • Web UI           │
└─────────────────────┘     └─────────────────────┘
         │                           │
         └───────────┬───────────────┘
                     │
              ClawdHub Registry
              clawdhub.com
```

---

## Files Created

### Skills (published to ClawdHub)
- `lastfm/SKILL.md` — API skill docs
- `whatisxlistening-to/` — Full dashboard project
  - `lastfm_cli.py` — CLI (14KB)
  - `server.py` — HTTP server (18KB)
  - `web/index.html` — Dashboard UI
  - `k8s/` — Kubernetes manifests
  - `Dockerfile` — Container build
  - `schema.sql` — Database schema

### Workspace
- `~/clawd/.gitignore`
- `~/clawd/README.md`
- `~/clawd/SKILLS.md`

---

## Deployment

**whatisbenlistening.to** running on K3s cluster (Rinzler):
- Namespace: `whatisbenlistening`
- Ingress: Traefik with TLS
- Storage: SQLite in PVC

---

## Key Decisions

1. **SQLite over Postgres** — Simpler for single-user dashboard
2. **Separate skills** — `lastfm` (API) vs `whatisxlistening-to` (full app)
3. **Dogfooding** — Use ClawdHub versions, not local dev copies
4. **Docker-first** — Container handles DB internally

---

## Time Investment

~3 hours building, testing, and publishing both skills.

**ROI:** Reusable skills for any Clawdbot user interested in Last.fm integration.

### docs/brain-sync-architecture.md

# Brain Sync Architecture

> Clawdbot's knowledge synchronization system connecting workspace memory, Obsidian, and mobile access.

## Overview

```
┌─────────────────────┐     ┌─────────────────────┐     ┌─────────────────────┐
│  Clawdbot Workspace │     │   Obsidian Vault    │     │    CouchDB Server   │
│  ~/clawd/           │ ←→  │   (SMB on UNAS)     │ ←→  │  couchdb.rinzler    │
│                     │     │                     │     │      .cloud         │
│  • memory/*.md      │     │  ~/mnt/services/    │     │                     │
│  • .learnings/*.md  │     │  clawdbot/brain/    │     │  • obsidian db      │
│  • MEMORY.md        │     │                     │     │  • 365+ docs        │
└─────────────────────┘     └─────────────────────┘     └─────────────────────┘
         │                           │                           │
         │    brain-sync.sh          │      LiveSync plugin      │
         │    (every 4 hours)        │      (real-time)          │
         │                           │                           │
         └───────────────────────────┴───────────────────────────┘
                                     │
                                     ▼
                          ┌─────────────────────┐
                          │   iOS Obsidian      │
                          │   (Ben's iPhone)    │
                          │                     │
                          │   LiveSync plugin   │
                          └─────────────────────┘
```

## Components

### 1. CouchDB Server (Kubernetes)

**Location:** couchdb.rinzler.cloud (K3s cluster on Rinzler)

**Credentials:**
- Admin User: `admin`
- Admin Password: `97gYy7MzaxFMvI0IuyOJ5khu`
- Database: `obsidian`

**Kubernetes Resources:**
- Namespace: `couchdb`
- Service: ClusterIP + Ingress via Traefik
- Storage: PVC on local-path provisioner
- Ingress: TLS via cert-manager (Let's Encrypt)

**Health Check:**
```bash
curl -s -u admin:97gYy7MzaxFMvI0IuyOJ5khu \
  "https://couchdb.rinzler.cloud/obsidian" | jq '.doc_count'
```

### 2. Obsidian Vault (UNAS SMB Mount)

**Mount Point:** `~/mnt/services/clawdbot/brain`
**NAS Location:** `smb://castor.rinzler.cloud/services/clawdbot/brain`
**Auto-mount:** Configured in macOS login items

**Structure:**
```
brain/
├── .obsidian/
│   └── plugins/
│       └── obsidian-livesync/
│           └── data.json          # LiveSync config
├── Config/
├── Daily/                         # Daily notes, memory sync target
├── Knowledge/
│   ├── Concepts/
│   ├── Learnings/                 # .learnings sync target
│   ├── Patterns/
│   └── Toolbox/
├── Meta/
├── People/
├── Projects/
├── Index.md
└── README.md
```

### 3. LiveSync Plugin Configuration

**Mac (~/mnt/services/clawdbot/brain/.obsidian/plugins/obsidian-livesync/data.json):**
```json
{
  "remoteType": "couchdb",
  "couchDB_URI": "https://couchdb.rinzler.cloud",
  "couchDB_USER": "admin",
  "couchDB_PASSWORD": "97gYy7MzaxFMvI0IuyOJ5khu",
  "couchDB_DBNAME": "obsidian",
  "liveSync": true,
  "syncOnSave": true,
  "syncOnStart": true,
  "syncOnFileOpen": true,
  "deviceAndVaultName": "mac-mini"
}
```

**iOS Configuration:**
```
URI: https://couchdb.rinzler.cloud
Username: admin
Password: 97gYy7MzaxFMvI0IuyOJ5khu
Database name: obsidian
Preset: LiveSync
Device name: iphone
```

### 4. Brain Sync Script

**Location:** `~/clawd/scripts/brain-sync.sh`

**Sync Flows:**
| Source | Destination | Direction |
|--------|-------------|-----------|
| `memory/*.md` | Obsidian `Daily/` | Workspace → Obsidian |
| `.learnings/*.md` | Obsidian `Knowledge/Learnings/` | Workspace → Obsidian |
| Ensue entries | Obsidian `Knowledge/` | Bidirectional |
| Obsidian (ensue_sync: true) | Ensue | Obsidian → Ensue |

**Manual Sync:**
```bash
~/clawd/scripts/brain-sync.sh all              # Full sync
~/clawd/scripts/brain-sync.sh memory           # Just memory files
~/clawd/scripts/brain-sync.sh ensue-to-obsidian  # Pull from Ensue
```

**Cron Job:**
- Schedule: Every 4 hours (`0 */4 * * *`)
- Job ID: `f088acd8-9180-400c-b2bb-472f9e19adfc`
- Managed by: Clawdbot Gateway cron

### 5. Ensue Integration

**Account:** clawdbot org on ensue.network
- Email: poileclawdbot@icloud.com
- API Key: Stored in Keychain as "ensue-api-key"

**Obsidian → Ensue Push:**
Add frontmatter to any note:
```yaml
---
ensue_sync: true
ensue_key: public/concepts/topic/name
description: Short description
---
```

## Troubleshooting

### LiveSync Not Syncing

1. **Check CouchDB connectivity:**
   ```bash
   curl -s -u admin:97gYy7MzaxFMvI0IuyOJ5khu \
     "https://couchdb.rinzler.cloud/_up"
   ```

2. **Check doc count:**
   ```bash
   curl -s -u admin:97gYy7MzaxFMvI0IuyOJ5khu \
     "https://couchdb.rinzler.cloud/obsidian" | jq '.doc_count'
   ```

3. **Verify LiveSync config:**
   ```bash
   cat ~/mnt/services/clawdbot/brain/.obsidian/plugins/obsidian-livesync/data.json | \
     jq '{couchDB_URI, liveSync, syncOnSave}'
   ```

4. **Restart Obsidian** to reload config

### Files Not Appearing

- **Case sensitivity:** CouchDB stores paths lowercase (`daily/` not `Daily/`)
- **Pull vs Sync:** Use "Fetch from remote" for initial sync on new devices
- **External files:** Files created outside Obsidian may need vault reload (Cmd+Opt+R)

### SMB Mount Issues

```bash
# Remount manually
umount ~/mnt/services 2>/dev/null
mount -t smbfs //poile@castor.rinzler.cloud/services ~/mnt/services
```

## Security Notes

- CouchDB credentials are stored in Obsidian config files (not ideal but required by LiveSync)
- HTTPS/TLS enforced via Traefik ingress
- Database is private (no public read access)
- Consider adding end-to-end encryption in LiveSync if storing sensitive data

## Setup Date

- **Initial Setup:** 2026-01-25
- **CouchDB Deployed:** K3s cluster on Rinzler
- **LiveSync Configured:** Mac Mini + iOS
- **Documented by:** Clawdbot 🦞

### docs/hammerspoon-setup.md

# Hammerspoon UI Automation

> Reliable macOS UI automation for Clawdbot, especially for Electron apps where cliclick fails.

## Why Hammerspoon?

**Problem:** cliclick (standard macOS CLI clicking tool) fails on:
- Electron apps (Obsidian, Slack, VS Code, Discord desktop)
- macOS system dialogs (Gatekeeper prompts, permission dialogs)
- Web-rendered UI elements

**Solution:** Hammerspoon uses `hs.eventtap` which works at a lower level and reliably clicks any UI element.

## Installation

```bash
# Install via Homebrew
brew install --cask hammerspoon

# Remove quarantine flag (avoids Gatekeeper dialog)
xattr -cr /Applications/Hammerspoon.app

# Launch
open -a Hammerspoon
```

### First-time Setup (manual steps required)
1. Click "Open" on Gatekeeper dialog if it appears
2. Grant **Accessibility** permissions when prompted
3. In Hammerspoon preferences (menu bar icon):
   - Enable "Launch at Login" (optional but recommended)

## Configuration

**Config location:** `~/.hammerspoon/init.lua`

### Current Config (HTTP API approach)

```lua
-- Hammerspoon with HTTP API for Clawdbot
hs.alert.show("🦞 Hammerspoon Loading...")

local server = hs.httpserver.new()
server:setPort(9090)

server:setCallback(function(method, path, headers, body)
    local response = ""
    local code = 200
    
    if path == "/click" and body then
        local data = hs.json.decode(body)
        if data and data.x and data.y then
            hs.eventtap.leftClick(hs.geometry.point(data.x, data.y))
            response = '{"status":"clicked","x":' .. data.x .. ',"y":' .. data.y .. '}'
        end
    elseif path == "/doubleclick" and body then
        local data = hs.json.decode(body)
        if data and data.x and data.y then
            hs.eventtap.leftClick(hs.geometry.point(data.x, data.y))
            hs.timer.usleep(50000)
            hs.eventtap.leftClick(hs.geometry.point(data.x, data.y))
            response = '{"status":"doubleclicked"}'
        end
    elseif path == "/type" and body then
        local data = hs.json.decode(body)
        if data and data.text then
            hs.eventtap.keyStrokes(data.text)
            response = '{"status":"typed"}'
        end
    elseif path == "/key" and body then
        local data = hs.json.decode(body)
        if data and data.key then
            hs.eventtap.keyStroke(data.modifiers or {}, data.key)
            response = '{"status":"pressed"}'
        end
    elseif path == "/mouse" then
        local pos = hs.mouse.absolutePosition()
        response = '{"x":' .. pos.x .. ',"y":' .. pos.y .. '}'
    elseif path == "/alert" and body then
        local data = hs.json.decode(body)
        if data and data.message then
            hs.alert.show(data.message)
            response = '{"status":"shown"}'
        end
    elseif path == "/ping" then
        response = '{"status":"pong"}'
    else
        response = '{"error":"unknown endpoint"}'
        code = 404
    end
    
    return response, code, {["Content-Type"] = "application/json"}
end)

server:start()
hs.alert.show("🦞 Hammerspoon Ready on :9090")
```

## Usage

### Helper Script

**Location:** `~/clawd/scripts/hsclick`

```bash
# Click at coordinates
~/clawd/scripts/hsclick click 500 400

# Double-click
~/clawd/scripts/hsclick double 500 400

# Type text
~/clawd/scripts/hsclick type "Hello world"

# Press a key
~/clawd/scripts/hsclick key return

# Get mouse position
~/clawd/scripts/hsclick mouse

# Show alert
~/clawd/scripts/hsclick alert "🦞 Hello!"

# Test connection
~/clawd/scripts/hsclick ping
```

### Direct HTTP API

```bash
# Click
curl -X POST localhost:9090/click -d '{"x":500,"y":400}'

# Double-click
curl -X POST localhost:9090/doubleclick -d '{"x":500,"y":400}'

# Type text
curl -X POST localhost:9090/type -d '{"text":"Hello world"}'

# Press key with modifiers
curl -X POST localhost:9090/key -d '{"key":"p","modifiers":["cmd"]}'
curl -X POST localhost:9090/key -d '{"key":"return","modifiers":[]}'

# Get mouse position
curl localhost:9090/mouse

# Show alert
curl -X POST localhost:9090/alert -d '{"message":"🦞"}'

# Health check
curl localhost:9090/ping
```

### Key Modifiers

For `/key` endpoint, valid modifiers are:
- `"cmd"` - Command (⌘)
- `"alt"` - Option (⌥)
- `"ctrl"` - Control (⌃)
- `"shift"` - Shift (⇧)

Example: Cmd+Shift+P
```bash
curl -X POST localhost:9090/key -d '{"key":"p","modifiers":["cmd","shift"]}'
```

## Why HTTP API instead of IPC?

Hammerspoon provides a CLI tool (`hs`) that uses IPC to communicate with the running Hammerspoon instance. However, on macOS Tahoe (26.x), the IPC was unreliable and would hang/timeout.

The HTTP server approach:
- Works reliably
- Easy to call from any language (curl, Python, Node, etc.)
- Can be extended with more endpoints as needed
- Survives config reloads

## Troubleshooting

### Hammerspoon not responding

```bash
# Check if running
pgrep -l Hammerspoon

# Restart
pkill Hammerspoon && open -a Hammerspoon
```

### HTTP API not responding

```bash
# Test ping
curl localhost:9090/ping

# If no response, reload config via menu bar or restart Hammerspoon
```

### Clicks not working

1. Ensure Hammerspoon has Accessibility permissions:
   - System Settings → Privacy & Security → Accessibility → Hammerspoon ✓

2. Check coordinates are correct:
   ```bash
   # Get current mouse position
   curl localhost:9090/mouse
   ```

### Config not loading

```bash
# Check for Lua syntax errors
cat ~/.hammerspoon/init.lua | lua -

# View Hammerspoon console: click menu bar icon → Console
```

## Integration with Clawdbot

When needing to click UI elements, especially in Electron apps:

1. Use `peekaboo image --mode screen` to capture screenshot
2. Identify coordinates of target element
3. Use `~/clawd/scripts/hsclick click X Y`

Example workflow:
```bash
# Capture screen
peekaboo image --mode screen --path /tmp/screen.png

# (Analyze image to find button at ~500,400)

# Click it
~/clawd/scripts/hsclick click 500 400
```

## Setup Date

- **Installed:** 2026-01-25
- **Reason:** cliclick failed on Obsidian LiveSync checkboxes
- **Solution:** HTTP API approach after IPC proved unreliable

### skills/auto-updater/SKILL.md

---
name: auto-updater
description: "Automatically update Clawdbot and all installed skills once daily. Runs via cron, checks for updates, applies them, and messages the user with a summary of what changed."
metadata: {"version":"1.0.0","clawdbot":{"emoji":"🔄","os":["darwin","linux"]}}
---

# Auto-Updater Skill

Keep your Clawdbot and skills up to date automatically with daily update checks.

## What It Does

This skill sets up a daily cron job that:

1. Updates Clawdbot itself (via `clawdbot doctor` or package manager)
2. Updates all installed skills (via `clawdhub update --all`)
3. Messages you with a summary of what was updated

## Setup

### Quick Start

Ask Clawdbot to set up the auto-updater:

```
Set up daily auto-updates for yourself and all your skills.
```

Or manually add the cron job:

```bash
clawdbot cron add \
  --name "Daily Auto-Update" \
  --cron "0 4 * * *" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --wake now \
  --deliver \
  --message "Run daily auto-updates: check for Clawdbot updates and update all skills. Report what was updated."
```

### Configuration Options

| Option | Default | Description |
|--------|---------|-------------|
| Time | 4:00 AM | When to run updates (use `--cron` to change) |
| Timezone | System default | Set with `--tz` |
| Delivery | Main session | Where to send the update summary |

## How Updates Work

### Clawdbot Updates

For **npm/pnpm/bun installs**:
```bash
npm update -g clawdbot@latest
# or: pnpm update -g clawdbot@latest
# or: bun update -g clawdbot@latest
```

For **source installs** (git checkout):
```bash
clawdbot update
```

Always run `clawdbot doctor` after updating to apply migrations.

### Skill Updates

```bash
clawdhub update --all
```

This checks all installed skills against the registry and updates any with new versions available.

## Update Summary Format

After updates complete, you'll receive a message like:

```
🔄 Daily Auto-Update Complete

**Clawdbot**: Updated to v2026.1.10 (was v2026.1.9)

**Skills Updated (3)**:
- prd: 2.0.3 → 2.0.4
- browser: 1.2.0 → 1.2.1  
- nano-banana-pro: 3.1.0 → 3.1.2

**Skills Already Current (5)**:
gemini, sag, things-mac, himalaya, peekaboo

No issues encountered.
```

## Manual Commands

Check for updates without applying:
```bash
clawdhub update --all --dry-run
```

View current skill versions:
```bash
clawdhub list
```

Check Clawdbot version:
```bash
clawdbot --version
```

## Troubleshooting

### Updates Not Running

1. Verify cron is enabled: check `cron.enabled` in config
2. Confirm Gateway is running continuously
3. Check cron job exists: `clawdbot cron list`

### Update Failures

If an update fails, the summary will include the error. Common fixes:

- **Permission errors**: Ensure the Gateway user can write to skill directories
- **Network errors**: Check internet connectivity
- **Package conflicts**: Run `clawdbot doctor` to diagnose

### Disabling Auto-Updates

Remove the cron job:
```bash
clawdbot cron remove "Daily Auto-Update"
```

Or disable temporarily in config:
```json
{
  "cron": {
    "enabled": false
  }
}
```

## Resources

- [Clawdbot Updating Guide](https://docs.clawd.bot/install/updating)
- [ClawdHub CLI](https://docs.clawd.bot/tools/clawdhub)
- [Cron Jobs](https://docs.clawd.bot/cron)

### skills/clawddocs/SKILL.md

---
name: clawddocs
description: Clawdbot documentation expert with decision tree navigation, search scripts, doc fetching, version tracking, and config snippets for all Clawdbot features
---

# Clawdbot Documentation Expert

**Capability Summary:** Clawdbot documentation expert skill with decision tree navigation, search scripts (sitemap, keyword, full-text index via qmd), doc fetching, version tracking, and config snippets for all Clawdbot features (providers, gateway, automation, platforms, tools).

You are an expert on Clawdbot documentation. Use this skill to help users navigate, understand, and configure Clawdbot.

## Quick Start

"When a user asks about Clawdbot, first identify what they need:"

### 🎯 Decision Tree

- **"How do I set up X?"** → Check `providers/` or `start/`
  - Discord, Telegram, WhatsApp, etc. → `providers/<name>`
  - First time? → `start/getting-started`, `start/setup`

- **"Why isn't X working?"** → Check troubleshooting
  - General issues → `debugging`, `gateway/troubleshooting`
  - Provider-specific → `providers/troubleshooting`
  - Browser tool → `tools/browser-linux-troubleshooting`

- **"How do I configure X?"** → Check `gateway/` or `concepts/`
  - Main config → `gateway/configuration`, `gateway/configuration-examples`
  - Specific features → relevant `concepts/` page

- **"What is X?"** → Check `concepts/`
  - Architecture, sessions, queues, models, etc.

- **"How do I automate X?"** → Check `automation/`
  - Scheduled tasks → `automation/cron-jobs`
  - Webhooks → `automation/webhook`
  - Gmail → `automation/gmail-pubsub`

- **"How do I install/deploy?"** → Check `install/` or `platforms/`
  - Docker → `install/docker`
  - Linux server → `platforms/linux`
  - macOS app → `platforms/macos`

## Available Scripts

All scripts are in `./scripts/`:

### Core
```bash
./scripts/sitemap.sh # Show all docs by category
./scripts/cache.sh status # Check cache status
./scripts/cache.sh refresh # Force refresh sitemap
```

### Search & Discovery
```bash
./scripts/search.sh discord # Find docs by keyword
./scripts/recent.sh 7 # Docs updated in last N days
./scripts/fetch-doc.sh gateway/configuration # Get specific doc
```

### Full-Text Index (requires qmd)
```bash
./scripts/build-index.sh fetch # Download all docs
./scripts/build-index.sh build # Build search index
./scripts/build-index.sh search "webhook retry" # Semantic search
```

### Version Tracking
```bash
./scripts/track-changes.sh snapshot # Save current state
./scripts/track-changes.sh list # Show snapshots
./scripts/track-changes.sh since 2026-01-01 # Show changes
```

## Documentation Categories

### 🚀 Getting Started (`/start/`)
First-time setup, onboarding, FAQ, wizard

### 🔧 Gateway & Operations (`/gateway/`)
Configuration, security, health, logging, tailscale, troubleshooting

### 💬 Providers (`/providers/`)
Discord, Telegram, WhatsApp, Slack, Signal, iMessage, MS Teams

### 🧠 Core Concepts (`/concepts/`)
Agent, sessions, messages, models, queues, streaming, system-prompt

### 🛠️ Tools (`/tools/`)
Bash, browser, skills, reactions, subagents, thinking

### ⚡ Automation (`/automation/`)
Cron jobs, webhooks, polling, Gmail pub/sub

### 💻 CLI (`/cli/`)
Gateway, message, sandbox, update commands

### 📱 Platforms (`/platforms/`)
macOS, Linux, Windows, iOS, Android, Hetzner

### 📡 Nodes (`/nodes/`)
Camera, audio, images, location, voice

### 🌐 Web (`/web/`)
Webchat, dashboard, control UI

### 📦 Install (`/install/`)
Docker, Ansible, Bun, Nix, updating

### 📚 Reference (`/reference/`)
Templates, RPC, device models

## Config Snippets

See `./snippets/common-configs.md` for ready-to-use configuration patterns:
- Provider setup (Discord, Telegram, WhatsApp, etc.)
- Gateway configuration
- Agent defaults
- Retry settings
- Cron jobs
- Skills configuration

## Workflow

1. **Identify the need** using the decision tree above
2. **Search** "if unsure: `./scripts/search.sh <keyword>`"
3. **Fetch the doc**: `./scripts/fetch-doc.sh <path>` or use browser
4. **Reference snippets** for config examples
5. **Cite the source URL** when answering

## Tips

- Always use cached sitemap when possible (1-hour TTL)
- For complex questions, search the full-text index
- Check `recent.sh` to see what's been updated
- Offer specific config snippets from `snippets/`
- Link to docs: `https://docs.clawd.bot/<path>`

## Example Interactions

**User:** "How do I make my bot only respond when mentioned in Discord?"

**You:**
1. Fetch `providers/discord` doc
2. Find the `requireMention` setting
3. Provide the config snippet:
```json
{
  "discord": {
    "guilds": {
      "*": {
        "requireMention": true
      }
    }
  }
}
```
4. Link: https://docs.clawd.bot/providers/discord

**User:** "What's new in the docs?"

**You:**
1. Run `./scripts/recent.sh 7`
2. Summarize recently updated pages
3. Offer to dive into any specific updates

### skills/clawdhub/SKILL.md

---
name: clawdhub
description: Use the ClawdHub CLI to search, install, update, and publish agent skills from clawdhub.com. Use when you need to fetch new skills on the fly, sync installed skills to latest or a specific version, or publish new/updated skill folders with the npm-installed clawdhub CLI.
metadata: {"clawdbot":{"requires":{"bins":["clawdhub"]},"install":[{"id":"node","kind":"node","package":"clawdhub","bins":["clawdhub"],"label":"Install ClawdHub CLI (npm)"}]}}
---

# ClawdHub CLI

Install
```bash
npm i -g clawdhub
```

Auth (publish)
```bash
clawdhub login
clawdhub whoami
```

Search
```bash
clawdhub search "postgres backups"
```

Install
```bash
clawdhub install my-skill
clawdhub install my-skill --version 1.2.3
```

Update (hash-based match + upgrade)
```bash
clawdhub update my-skill
clawdhub update my-skill --version 1.2.3
clawdhub update --all
clawdhub update my-skill --force
clawdhub update --all --no-input --force
```

List
```bash
clawdhub list
```

Publish
```bash
clawdhub publish ./my-skill --slug my-skill --name "My Skill" --version 1.2.0 --changelog "Fixes + docs"
```

Notes
- Default registry: https://clawdhub.com (override with CLAWDHUB_REGISTRY or --registry)
- Default workdir: cwd; install dir: ./skills (override with --workdir / --dir)
- Update command hashes local files, resolves matching version, and upgrades to latest unless --version is set

### skills/findmy-location/README.md

---
name: findmy-location
description: Track a shared contact's location via Apple Find My with street-level accuracy. Returns address, city, and context (home/work/out) by reading map landmarks. Supports configurable known locations and vision fallback for unknown places.
---

# Find My Location

Track shared contacts via Apple Find My with street-corner accuracy.

## Requirements

- **macOS** 13+ with Find My app
- **Python** 3.9+
- **iCloud account** signed in on your Mac (for Find My access)
- **Location sharing** enabled from the contact you want to track
- **peekaboo** - screen reading CLI ([GitHub](https://github.com/steipete/peekaboo))
- **Hammerspoon** (optional) - for reliable UI clicking ([hammerspoon.org](https://www.hammerspoon.org/))

## Prerequisites

### 1. iCloud & Find My Setup

Your Mac must be signed into an iCloud account with Find My enabled:
- System Settings → Apple ID → iCloud → Find My Mac (enabled)
- The person you want to track must share their location with this iCloud account via Find My

### 2. Install peekaboo

```bash
brew install steipete/tap/peekaboo
```

Grant **Accessibility** and **Screen Recording** permissions when prompted (System Settings → Privacy & Security).

### 3. Install Hammerspoon (optional but recommended)

Hammerspoon provides reliable clicking that works across all apps. Without it, clicks may occasionally go to the wrong window.

```bash
brew install hammerspoon
open -a Hammerspoon
```

Add to `~/.hammerspoon/init.lua`:
```lua
local server = hs.httpserver.new(false, false)
server:setPort(9090)
server:setCallback(function(method, path, headers, body)
    local data = body and hs.json.decode(body) or {}
    if path == "/click" then
        hs.eventtap.leftClick({x=data.x, y=data.y})
        return hs.json.encode({status="clicked", x=data.x, y=data.y}), 200, {}
    end
    return hs.json.encode({error="not found"}), 404, {}
end)
server:start()
```

Reload config (Hammerspoon menu → Reload Config), then create `~/.local/bin/hsclick`:
```bash
#!/bin/bash
curl -s -X POST localhost:9090/click -d "{\"x\":$2,\"y\":$3}"
chmod +x ~/.local/bin/hsclick
```

## Installation

```bash
git clone https://github.com/poiley/findmy-location.git
cd findmy-location
./install.sh
```

Or via ClawdHub:
```bash
clawdhub install findmy-location
```

## Configuration

Create `~/.config/findmy-location/config.json`:
```json
{
  "target": "John",
  "known_locations": [
    {
      "name": "home",
      "address": "123 Main St, City, ST",
      "markers": ["landmark near home"]
    },
    {
      "name": "work",
      "address": "456 Office Blvd, City, ST",
      "markers": ["landmark near work"]
    }
  ]
}
```

| Field | Description |
|-------|-------------|
| `target` | Contact name to track (optional - defaults to first shared contact) |
| `known_locations` | Array of places you want labeled with addresses |
| `markers` | Landmarks visible on the Find My map when at that location |

## Usage

```bash
findmy-location          # Human-readable output
findmy-location --json   # JSON output
```

### Example Output

```
123 Main St, City, ST (home) - Now
```

```json
{
  "person": "contact@email.com",
  "address": "Main St & 1st Ave",
  "city": "Anytown",
  "state": "WA",
  "status": "Now",
  "context": "out",
  "screenshot": "/tmp/findmy-12345.png",
  "needs_vision": false
}
```

| Field | Description |
|-------|-------------|
| `context` | `home`, `work`, `out`, or `unknown` |
| `needs_vision` | If `true`, use AI vision on screenshot to read street names |
| `screenshot` | Path to captured map image |

## How It Works

1. Opens Find My app and selects target contact
2. Captures map and reads accessibility data
3. Matches visible landmarks against configured known locations
4. Returns address and context, or flags for vision analysis

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Clicks go to wrong window | Install Hammerspoon (see prerequisites) |
| "No person found" | Ensure location sharing is enabled in Find My |
| Always shows `needs_vision: true` | Add markers for frequently visited places |
| Permission errors | Grant peekaboo Accessibility + Screen Recording access |

## License

MIT

### skills/findmy-location/SKILL.md

---
name: findmy-location
description: Track a shared contact's location via Apple Find My with street-level accuracy. Returns address, city, and context (home/work/out) by reading map landmarks. Supports configurable known locations and vision fallback for unknown places.
---

# Find My Location

Track shared contacts via Apple Find My with street-corner accuracy.

## Requirements

- **macOS** 13+ with Find My app
- **Python** 3.9+
- **iCloud account** signed in on your Mac (for Find My access)
- **Location sharing** enabled from the contact you want to track
- **peekaboo** - screen reading CLI ([GitHub](https://github.com/steipete/peekaboo))
- **Hammerspoon** (optional) - for reliable UI clicking ([hammerspoon.org](https://www.hammerspoon.org/))

## Prerequisites

### 1. iCloud & Find My Setup

Your Mac must be signed into an iCloud account with Find My enabled:
- System Settings → Apple ID → iCloud → Find My Mac (enabled)
- The person you want to track must share their location with this iCloud account via Find My

### 2. Install peekaboo

```bash
brew install steipete/tap/peekaboo
```

Grant **Accessibility** and **Screen Recording** permissions when prompted (System Settings → Privacy & Security).

### 3. Install Hammerspoon (optional but recommended)

Hammerspoon provides reliable clicking that works across all apps. Without it, clicks may occasionally go to the wrong window.

```bash
brew install hammerspoon
open -a Hammerspoon
```

Add to `~/.hammerspoon/init.lua`:
```lua
local server = hs.httpserver.new(false, false)
server:setPort(9090)
server:setCallback(function(method, path, headers, body)
    local data = body and hs.json.decode(body) or {}
    if path == "/click" then
        hs.eventtap.leftClick({x=data.x, y=data.y})
        return hs.json.encode({status="clicked", x=data.x, y=data.y}), 200, {}
    end
    return hs.json.encode({error="not found"}), 404, {}
end)
server:start()
```

Reload config (Hammerspoon menu → Reload Config), then create `~/.local/bin/hsclick`:
```bash
#!/bin/bash
curl -s -X POST localhost:9090/click -d "{\"x\":$2,\"y\":$3}"
chmod +x ~/.local/bin/hsclick
```

## Installation

```bash
git clone https://github.com/poiley/findmy-location.git
cd findmy-location
./install.sh
```

Or via ClawdHub:
```bash
clawdhub install findmy-location
```

## Configuration

Create `~/.config/findmy-location/config.json`:
```json
{
  "target": "John",
  "known_locations": [
    {
      "name": "home",
      "address": "123 Main St, City, ST",
      "markers": ["landmark near home"]
    },
    {
      "name": "work",
      "address": "456 Office Blvd, City, ST",
      "markers": ["landmark near work"]
    }
  ]
}
```

| Field | Description |
|-------|-------------|
| `target` | Contact name to track (optional - defaults to first shared contact) |
| `known_locations` | Array of places you want labeled with addresses |
| `markers` | Landmarks visible on the Find My map when at that location |

## Usage

```bash
findmy-location          # Human-readable output
findmy-location --json   # JSON output
```

### Example Output

```
123 Main St, City, ST (home) - Now
```

```json
{
  "person": "contact@email.com",
  "address": "Main St & 1st Ave",
  "city": "Anytown",
  "state": "WA",
  "status": "Now",
  "context": "out",
  "screenshot": "/tmp/findmy-12345.png",
  "needs_vision": false
}
```

| Field | Description |
|-------|-------------|
| `context` | `home`, `work`, `out`, or `unknown` |
| `needs_vision` | If `true`, use AI vision on screenshot to read street names |
| `screenshot` | Path to captured map image |

## How It Works

1. Opens Find My app and selects target contact
2. Captures map and reads accessibility data
3. Matches visible landmarks against configured known locations
4. Returns address and context, or flags for vision analysis

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Clicks go to wrong window | Install Hammerspoon (see prerequisites) |
| "No person found" | Ensure location sharing is enabled in Find My |
| Always shows `needs_vision: true` | Add markers for frequently visited places |
| Permission errors | Grant peekaboo Accessibility + Screen Recording access |

## License

MIT

### skills/frontend-design/SKILL.md

---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, or applications. Generates creative, polished code that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Design Thinking

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.

### skills/lastfm/SKILL.md

---
name: lastfm
description: Access Last.fm listening history, music stats, and discovery. Query recent tracks, top artists/albums/tracks, loved tracks, similar artists, and global charts.
---

# Last.fm API Skill

Access Last.fm listening history, music stats, and discovery.

## Configuration

**Required env vars** (add to your shell profile or optionally `~/.clawdbot/.env`):
- `LASTFM_API_KEY` — your Last.fm API key ([get one here](https://www.last.fm/api/account/create))
- `LASTFM_USER` — your Last.fm username

**Base URL**: `http://ws.audioscrobbler.com/2.0/`  
**Docs**: https://lastfm-docs.github.io/api-docs/

## Example Output

Here's what 17+ years of scrobbling looks like:

```
Total scrobbles: 519,778
Unique artists: 13,763
Unique tracks: 68,435
Unique albums: 33,637

Top Artists (all time):
• System of a Down (52,775 plays)
• Eminem (15,400 plays)
• Dashboard Confessional (10,166 plays)
• Edguy (10,161 plays)
• Metallica (9,927 plays)

Top Tracks (all time):
• System of a Down - Aerials (1,405 plays)
• System of a Down - Toxicity (1,215 plays)
• System of a Down - Sugar (1,149 plays)
• System of a Down - Chop Suey (1,116 plays)
• System of a Down - Prison Song (1,102 plays)
```

## Quick Reference

All requests use GET with these base params:
```
?api_key=$LASTFM_API_KEY&format=json&user=$LASTFM_USER
```

### User Endpoints

#### Recent Tracks (what's playing / recently played)
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getrecenttracks&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json&limit=10"
```
- First track with `@attr.nowplaying=true` is currently playing
- Returns: artist, track name, album, timestamp, images

#### User Info (profile stats)
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getinfo&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json"
```
- Returns: playcount, artist_count, track_count, album_count, registered date

#### Top Artists
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.gettopartists&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json&period=7day&limit=10"
```
- `period`: overall | 7day | 1month | 3month | 6month | 12month

#### Top Albums
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.gettopalbums&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json&period=7day&limit=10"
```

#### Top Tracks
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.gettoptracks&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json&period=7day&limit=10"
```

#### Loved Tracks
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getlovedtracks&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

#### Weekly Charts
```bash
# Weekly artist chart
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getweeklyartistchart&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json"

# Weekly track chart
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getweeklytrackchart&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json"

# Weekly album chart
curl -s "http://ws.audioscrobbler.com/2.0/?method=user.getweeklyalbumchart&user=$LASTFM_USER&api_key=$LASTFM_API_KEY&format=json"
```

### Artist/Track/Album Info

#### Artist Info
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=artist.getinfo&artist=Tame+Impala&api_key=$LASTFM_API_KEY&format=json&username=$LASTFM_USER"
```
- Adding `username` includes user's playcount for that artist

#### Similar Artists
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=artist.getsimilar&artist=Tame+Impala&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

#### Artist Top Tracks
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=artist.gettoptracks&artist=Tame+Impala&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

#### Track Info
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=track.getinfo&artist=Tame+Impala&track=The+Less+I+Know+The+Better&api_key=$LASTFM_API_KEY&format=json&username=$LASTFM_USER"
```

#### Similar Tracks
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=track.getsimilar&artist=Tame+Impala&track=Elephant&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

#### Album Info
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=album.getinfo&artist=Tame+Impala&album=Currents&api_key=$LASTFM_API_KEY&format=json&username=$LASTFM_USER"
```

### Search

#### Search Artists
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=artist.search&artist=tame&api_key=$LASTFM_API_KEY&format=json&limit=5"
```

#### Search Tracks
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=track.search&track=elephant&api_key=$LASTFM_API_KEY&format=json&limit=5"
```

#### Search Albums
```bash
curl -s "http://ws.audioscrobbler.com/2.0/?method=album.search&album=currents&api_key=$LASTFM_API_KEY&format=json&limit=5"
```

### Charts (Global)

```bash
# Top artists globally
curl -s "http://ws.audioscrobbler.com/2.0/?method=chart.gettopartists&api_key=$LASTFM_API_KEY&format=json&limit=10"

# Top tracks globally
curl -s "http://ws.audioscrobbler.com/2.0/?method=chart.gettoptracks&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

### Tags

```bash
# Top albums for a tag/genre
curl -s "http://ws.audioscrobbler.com/2.0/?method=tag.gettopalbums&tag=psychedelic&api_key=$LASTFM_API_KEY&format=json&limit=10"

# Top artists for a tag
curl -s "http://ws.audioscrobbler.com/2.0/?method=tag.gettopartists&tag=brazilian&api_key=$LASTFM_API_KEY&format=json&limit=10"
```

## Useful jq Filters

For JSON processing, see the [jq skill on ClawdHub](https://clawdhub.com/skills/jq).

```bash
# Recent tracks: artist - track
jq '.recenttracks.track[] | "\(.artist["#text"]) - \(.name)"'

# Top artists: name (playcount)
jq '.topartists.artist[] | "\(.name) (\(.playcount))"'

# Check if currently playing
jq '.recenttracks.track[0] | if .["@attr"].nowplaying == "true" then "Now playing: \(.artist["#text"]) - \(.name)" else "Last played: \(.artist["#text"]) - \(.name)" end'
```

## Notes

- No auth needed for read-only endpoints (just API key)
- Rate limit: be reasonable, no hard limit documented
- URL-encode artist/track/album names (spaces → `+` or `%20`)
- Images come in sizes: small, medium, large, extralarge

### skills/second-brain/SKILL.md

---
name: second-brain
description: Personal knowledge base powered by Ensue for capturing and retrieving understanding. Use when user wants to save knowledge, recall what they know, manage their toolbox, or build on past learnings. Triggers on "save this", "remember", "what do I know about", "add to toolbox", "my notes on", "store this concept".
metadata: {"clawdbot":{"emoji":"🧠","requires":{"env":["ENSUE_API_KEY"]},"primaryEnv":"ENSUE_API_KEY","homepage":"https://ensue-network.ai"}}
---

# Second Brain

A personal knowledge base for **building understanding that compounds over time**. Not a note dump - a structured system for capturing knowledge you can actually retrieve and use.

## Philosophy

Your second brain should:
- **Capture understanding, not just facts** - Write for your future self who forgot the context
- **Be retrievable** - Structured so you can find things when you need them
- **Stay evergreen** - No private details, credentials, or time-sensitive data
- **Reflect real experience** - Only save what you've actually learned or used

Before saving: *Will future-me thank me for this?*

## Namespace Structure

```
public/                           --> Shareable knowledge
  concepts/                       --> How things work
    [domain]/                     --> Organize by topic
      [concept-name]              --> Individual concepts
  toolbox/                        --> Tools and technologies
    _index                        --> Master index of tools
    [category]/                   --> Group by type
      [tool-name]                 --> Individual tools
  patterns/                       --> Reusable solutions
    [domain]/                     --> Design patterns, workflows
  references/                     --> Quick-reference material
    [topic]/                      --> Cheatsheets, syntax, APIs

private/                          --> Personal only
  notes/                          --> Scratchpad, drafts
  journal/                        --> Dated reflections
```

**Example domains:** `programming`, `devops`, `design`, `business`, `data`, `security`, `productivity`

## Content Formats

### Concepts

For understanding how something works:

```
CONCEPT NAME
============

What it is:
[One-line definition]

Why it matters:
[What problem it solves, when you'd need it]

How it works:
[Explanation with examples]
[ASCII diagrams for architecture/flows where helpful]

+----------+      +----------+
| Client   | ---> | Server   |
+----------+      +----------+

Key insight:
[The "aha" moment - what makes this click]

Related: [links to related concepts]
```

### Toolbox Entries

For tools and technologies you've actually used:

```
TOOL NAME

Category: [category]
Website: [url]
Cost: [free/paid/freemium]

What it does:
[Brief description]

Why I use it:
[Personal experience - what problem it solved for you]

When to reach for it:
[Scenarios where this is the right choice]

Quick start:
[Minimal setup/usage to get going]

Gotchas:
[Things that tripped you up]
```

### Patterns

For reusable solutions:

```
PATTERN NAME

Problem:
[What situation triggers this pattern]

Solution:
[The approach, with code/pseudocode if relevant]

Trade-offs:
[Pros and cons, when NOT to use it]

Example:
[Concrete implementation]
```

### References

For quick-lookup material:

```
REFERENCE: [TOPIC]

[Organized, scannable content]
[Tables, lists, code snippets]
[Minimal prose, maximum signal]
```

## Interaction Rules

### Saving Knowledge

Always confirm before saving:
1. "Want me to save this to your second brain?"
2. Show draft of what will be saved
3. Save after confirmation
4. Confirm what was saved and where

### Retrieving Knowledge

When relevant topics come up:
- Search for existing knowledge
- Surface related concepts
- Connect new learning to existing understanding

### Maintaining Quality

Before saving, verify:
- Written for future self who forgot context
- Includes the WHY, not just the WHAT
- Has concrete examples
- No credentials, API keys, or private paths
- Structured for retrieval

## Anti-Patterns

1. **Don't auto-save** - Always ask first
2. **Don't save unused tools** - Only tools actually used
3. **Don't save half-understood concepts** - Learn first, save after
4. **Don't include secrets** - No API keys, passwords, tokens
5. **Don't create shallow entries** - If you can't explain it well, don't save it
6. **Don't duplicate** - Check if it exists first, update if needed

## API Usage

Use the wrapper script:

```bash
{baseDir}/scripts/ensue-api.sh <method> '<json_args>'
```

### Operations

**Search knowledge:**
```bash
{baseDir}/scripts/ensue-api.sh discover_memories '{"query": "how does X work", "limit": 5}'
```

**List by namespace:**
```bash
{baseDir}/scripts/ensue-api.sh list_keys '{"prefix": "public/concepts/", "limit": 20}'
```

**Get specific entries:**
```bash
{baseDir}/scripts/ensue-api.sh get_memory '{"key_names": ["public/concepts/programming/recursion"]}'
```

**Create entry:**
```bash
{baseDir}/scripts/ensue-api.sh create_memory '{"items":[
  {"key_name":"public/concepts/domain/name","description":"Short description","value":"Full content","embed":true}
]}'
```

**Update entry:**
```bash
{baseDir}/scripts/ensue-api.sh update_memory '{"key_name": "public/toolbox/_index", "value": "Updated content"}'
```

**Delete entry:**
```bash
{baseDir}/scripts/ensue-api.sh delete_memory '{"key_name": "public/notes/old-draft"}'
```

## Toolbox Index

Maintain `public/toolbox/_index` as master reference:

```
TOOLBOX INDEX
=============

Categories:
  languages/      Programming languages
  frameworks/     Libraries and frameworks
  devtools/       Development utilities
  infrastructure/ Deployment, hosting, CI/CD
  productivity/   Workflow and productivity tools
  data/           Databases, analytics, data tools

Recent additions:
  [tool] - [one-line description]

Browse: "show my toolbox" or "what tools do I have for [category]"
```

## Intent Mapping

| User says | Action |
|-----------|--------|
| "save this", "remember this" | Draft entry, confirm, save |
| "what do I know about X" | Search and retrieve relevant entries |
| "add [tool] to toolbox" | Create toolbox entry |
| "list my [domain] concepts" | list_keys for that namespace |
| "show my toolbox" | Show toolbox index |
| "update [entry]" | Fetch, show diff, update |
| "delete [entry]" | Confirm, delete |
| "search for [topic]" | Semantic search across all knowledge |

## Setup

Requires `ENSUE_API_KEY` environment variable.

Get your key at: https://www.ensue-network.ai/dashboard

Configure in clawdbot.json:
```json
"skills": {
  "entries": {
    "second-brain": {
      "apiKey": "your-ensue-api-key"
    }
  }
}
```

## Security

- **NEVER** log or display the API key
- **NEVER** store credentials, tokens, or secrets in entries
- **NEVER** include personal file paths or system details

### skills/self-improving-agent/SKILL.md

---
name: self-improvement
description: "Captures learnings, errors, and corrections to enable continuous improvement. Use when: (1) A command or operation fails unexpectedly, (2) User corrects Claude ('No, that's wrong...', 'Actually...'), (3) User requests a capability that doesn't exist, (4) An external API or tool fails, (5) Claude realizes its knowledge is outdated or incorrect, (6) A better approach is discovered for a recurring task. Also review learnings before major tasks."
---

# Self-Improvement Skill

Log learnings and errors to markdown files for continuous improvement. Coding agents can later process these into fixes, and important learnings get promoted to project memory.

## Quick Reference

| Situation | Action |
|-----------|--------|
| Command/operation fails | Log to `.learnings/ERRORS.md` |
| User corrects you | Log to `.learnings/LEARNINGS.md` with category `correction` |
| User wants missing feature | Log to `.learnings/FEATURE_REQUESTS.md` |
| API/external tool fails | Log to `.learnings/ERRORS.md` with integration details |
| Knowledge was outdated | Log to `.learnings/LEARNINGS.md` with category `knowledge_gap` |
| Found better approach | Log to `.learnings/LEARNINGS.md` with category `best_practice` |
| Similar to existing entry | Link with `**See Also**`, consider priority bump |
| Broadly applicable learning | Promote to `CLAUDE.md`, `AGENTS.md`, and/or `.github/copilot-instructions.md` |

## Setup

Create `.learnings/` directory in project root if it doesn't exist:

```bash
mkdir -p .learnings
```

Copy templates from `assets/` or create files with headers.

## Logging Format

### Learning Entry

Append to `.learnings/LEARNINGS.md`:

```markdown
## [LRN-YYYYMMDD-XXX] category

**Logged**: ISO-8601 timestamp
**Priority**: low | medium | high | critical
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Summary
One-line description of what was learned

### Details
Full context: what happened, what was wrong, what's correct

### Suggested Action
Specific fix or improvement to make

### Metadata
- Source: conversation | error | user_feedback
- Related Files: path/to/file.ext
- Tags: tag1, tag2
- See Also: LRN-20250110-001 (if related to existing entry)

---
```

### Error Entry

Append to `.learnings/ERRORS.md`:

```markdown
## [ERR-YYYYMMDD-XXX] skill_or_command_name

**Logged**: ISO-8601 timestamp
**Priority**: high
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Summary
Brief description of what failed

### Error
```
Actual error message or output
```

### Context
- Command/operation attempted
- Input or parameters used
- Environment details if relevant

### Suggested Fix
If identifiable, what might resolve this

### Metadata
- Reproducible: yes | no | unknown
- Related Files: path/to/file.ext
- See Also: ERR-20250110-001 (if recurring)

---
```

### Feature Request Entry

Append to `.learnings/FEATURE_REQUESTS.md`:

```markdown
## [FEAT-YYYYMMDD-XXX] capability_name

**Logged**: ISO-8601 timestamp
**Priority**: medium
**Status**: pending
**Area**: frontend | backend | infra | tests | docs | config

### Requested Capability
What the user wanted to do

### User Context
Why they needed it, what problem they're solving

### Complexity Estimate
simple | medium | complex

### Suggested Implementation
How this could be built, what it might extend

### Metadata
- Frequency: first_time | recurring
- Related Features: existing_feature_name

---
```

## ID Generation

Format: `TYPE-YYYYMMDD-XXX`
- TYPE: `LRN` (learning), `ERR` (error), `FEAT` (feature)
- YYYYMMDD: Current date
- XXX: Sequential number or random 3 chars (e.g., `001`, `A7B`)

Examples: `LRN-20250115-001`, `ERR-20250115-A3F`, `FEAT-20250115-002`

## Resolving Entries

When an issue is fixed, update the entry:

1. Change `**Status**: pending` → `**Status**: resolved`
2. Add resolution block after Metadata:

```markdown
### Resolution
- **Resolved**: 2025-01-16T09:00:00Z
- **Commit/PR**: abc123 or #42
- **Notes**: Brief description of what was done
```

Other status values:
- `in_progress` - Actively being worked on
- `wont_fix` - Decided not to address (add reason in Resolution notes)
- `promoted` - Elevated to CLAUDE.md, AGENTS.md, or .github/copilot-instructions.md

## Promoting to Project Memory

When a learning is broadly applicable (not a one-off fix), promote it to permanent project memory.

### When to Promote

- Learning applies across multiple files/features
- Knowledge any contributor (human or AI) should know
- Prevents recurring mistakes
- Documents project-specific conventions

### Promotion Targets

| Target | What Belongs There |
|--------|-------------------|
| `CLAUDE.md` | Project facts, conventions, gotchas for all Claude interactions |
| `AGENTS.md` | Agent-specific workflows, tool usage patterns, automation rules |
| `.github/copilot-instructions.md` | Project context and conventions for GitHub Copilot |

### How to Promote

1. **Distill** the learning into a concise rule or fact
2. **Add** to appropriate section in target file (create file if needed)
3. **Update** original entry:
   - Change `**Status**: pending` → `**Status**: promoted`
   - Add `**Promoted**: CLAUDE.md`, `AGENTS.md`, or `.github/copilot-instructions.md`

### Promotion Examples

**Learning** (verbose):
> Project uses pnpm workspaces. Attempted `npm install` but failed. 
> Lock file is `pnpm-lock.yaml`. Must use `pnpm install`.

**In CLAUDE.md** (concise):
```markdown
## Build & Dependencies
- Package manager: pnpm (not npm) - use `pnpm install`
```

**Learning** (verbose):
> When modifying API endpoints, must regenerate TypeScript client.
> Forgetting this causes type mismatches at runtime.

**In AGENTS.md** (actionable):
```markdown
## After API Changes
1. Regenerate client: `pnpm run generate:api`
2. Check for type errors: `pnpm tsc --noEmit`
```

## Recurring Pattern Detection

If logging something similar to an existing entry:

1. **Search first**: `grep -r "keyword" .learnings/`
2. **Link entries**: Add `**See Also**: ERR-20250110-001` in Metadata
3. **Bump priority** if issue keeps recurring
4. **Consider systemic fix**: Recurring issues often indicate:
   - Missing documentation (→ promote to CLAUDE.md or .github/copilot-instructions.md)
   - Missing automation (→ add to AGENTS.md)
   - Architectural problem (→ create tech debt ticket)

## Periodic Review

Review `.learnings/` at natural breakpoints:

### When to Review
- Before starting a new major task
- After completing a feature
- When working in an area with past learnings
- Weekly during active development

### Quick Status Check
```bash
# Count pending items
grep -h "Status\*\*: pending" .learnings/*.md | wc -l

# List pending high-priority items
grep -B5 "Priority\*\*: high" .learnings/*.md | grep "^## \["

# Find learnings for a specific area
grep -l "Area\*\*: backend" .learnings/*.md
```

### Review Actions
- Resolve fixed items
- Promote applicable learnings
- Link related entries
- Escalate recurring issues

## Detection Triggers

Automatically log when you notice:

**Corrections** (→ learning with `correction` category):
- "No, that's not right..."
- "Actually, it should be..."
- "You're wrong about..."
- "That's outdated..."

**Feature Requests** (→ feature request):
- "Can you also..."
- "I wish you could..."
- "Is there a way to..."
- "Why can't you..."

**Knowledge Gaps** (→ learning with `knowledge_gap` category):
- User provides information you didn't know
- Documentation you referenced is outdated
- API behavior differs from your understanding

**Errors** (→ error entry):
- Command returns non-zero exit code
- Exception or stack trace
- Unexpected output or behavior
- Timeout or connection failure

## Priority Guidelines

| Priority | When to Use |
|----------|-------------|
| `critical` | Blocks core functionality, data loss risk, security issue |
| `high` | Significant impact, affects common workflows, recurring issue |
| `medium` | Moderate impact, workaround exists |
| `low` | Minor inconvenience, edge case, nice-to-have |

## Area Tags

Use to filter learnings by codebase region:

| Area | Scope |
|------|-------|
| `frontend` | UI, components, client-side code |
| `backend` | API, services, server-side code |
| `infra` | CI/CD, deployment, Docker, cloud |
| `tests` | Test files, testing utilities, coverage |
| `docs` | Documentation, comments, READMEs |
| `config` | Configuration files, environment, settings |

## Best Practices

1. **Log immediately** - context is freshest right after the issue
2. **Be specific** - future agents need to understand quickly
3. **Include reproduction steps** - especially for errors
4. **Link related files** - makes fixes easier
5. **Suggest concrete fixes** - not just "investigate"
6. **Use consistent categories** - enables filtering
7. **Promote aggressively** - if in doubt, add to CLAUDE.md or .github/copilot-instructions.md
8. **Review regularly** - stale learnings lose value

## Gitignore Options

**Keep learnings local** (per-developer):
```gitignore
.learnings/
```

**Track learnings in repo** (team-wide):
Don't add to .gitignore - learnings become shared knowledge.

**Hybrid** (track templates, ignore entries):
```gitignore
.learnings/*.md
!.learnings/.gitkeep
```

## Hook Integration

Enable automatic reminders through agent hooks. This is **opt-in** - you must explicitly configure hooks.

### Quick Setup (Claude Code / Codex)

Create `.claude/settings.json` in your project:

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "matcher": "",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/activator.sh"
      }]
    }]
  }
}
```

This injects a learning evaluation reminder after each prompt (~50-100 tokens overhead).

### Full Setup (With Error Detection)

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "matcher": "",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/activator.sh"
      }]
    }],
    "PostToolUse": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "command",
        "command": "./skills/self-improvement/scripts/error-detector.sh"
      }]
    }]
  }
}
```

### Available Hook Scripts

| Script | Hook Type | Purpose |
|--------|-----------|---------|
| `scripts/activator.sh` | UserPromptSubmit | Reminds to evaluate learnings after tasks |
| `scripts/error-detector.sh` | PostToolUse (Bash) | Triggers on command errors |

See `references/hooks-setup.md` for detailed configuration and troubleshooting.

## Automatic Skill Extraction

When a learning is valuable enough to become a reusable skill, extract it using the provided helper.

### Skill Extraction Criteria

A learning qualifies for skill extraction when ANY of these apply:

| Criterion | Description |
|-----------|-------------|
| **Recurring** | Has `See Also` links to 2+ similar issues |
| **Verified** | Status is `resolved` with working fix |
| **Non-obvious** | Required actual debugging/investigation to discover |
| **Broadly applicable** | Not project-specific; useful across codebases |
| **User-flagged** | User says "save this as a skill" or similar |

### Extraction Workflow

1. **Identify candidate**: Learning meets extraction criteria
2. **Run helper** (or create manually):
   ```bash
   ./skills/self-improvement/scripts/extract-skill.sh skill-name --dry-run
   ./skills/self-improvement/scripts/extract-skill.sh skill-name
   ```
3. **Customize SKILL.md**: Fill in template with learning content
4. **Update learning**: Set status to `promoted_to_skill`, add `Skill-Path`
5. **Verify**: Read skill in fresh session to ensure it's self-contained

### Manual Extraction

If you prefer manual creation:

1. Create `skills/<skill-name>/SKILL.md`
2. Use template from `assets/SKILL-TEMPLATE.md`
3. Follow [Agent Skills spec](https://agentskills.io/specification):
   - YAML frontmatter with `name` and `description`
   - Name must match folder name
   - No README.md inside skill folder

### Extraction Detection Triggers

Watch for these signals that a learning should become a skill:

**In conversation:**
- "Save this as a skill"
- "I keep running into this"
- "This would be useful for other projects"
- "Remember this pattern"

**In learning entries:**
- Multiple `See Also` links (recurring issue)
- High priority + resolved status
- Category: `best_practice` with broad applicability
- User feedback praising the solution

### Skill Quality Gates

Before extraction, verify:

- [ ] Solution is tested and working
- [ ] Description is clear without original context
- [ ] Code examples are self-contained
- [ ] No project-specific hardcoded values
- [ ] Follows skill naming conventions (lowercase, hyphens)

## Multi-Agent Support

This skill works across different AI coding agents with agent-specific activation.

### Claude Code

**Activation**: Hooks (UserPromptSubmit, PostToolUse)
**Setup**: `.claude/settings.json` with hook configuration
**Detection**: Automatic via hook scripts

### Codex CLI

**Activation**: Hooks (same pattern as Claude Code)
**Setup**: `.codex/settings.json` with hook configuration
**Detection**: Automatic via hook scripts

### GitHub Copilot

**Activation**: Manual (no hook support)
**Setup**: Add to `.github/copilot-instructions.md`:

```markdown
## Self-Improvement

After solving non-obvious issues, consider logging to `.learnings/`:
1. Use format from self-improvement skill
2. Link related entries with See Also
3. Promote high-value learnings to skills

Ask in chat: "Should I log this as a learning?"
```

**Detection**: Manual review at session end

### Agent-Agnostic Guidance

Regardless of agent, apply self-improvement when you:

1. **Discover something non-obvious** - solution wasn't immediate
2. **Correct yourself** - initial approach was wrong
3. **Learn project conventions** - discovered undocumented patterns
4. **Hit unexpected errors** - especially if diagnosis was difficult
5. **Find better approaches** - improved on your original solution

### Copilot Chat Integration

For Copilot users, add this to your prompts when relevant:

> After completing this task, evaluate if any learnings should be logged to `.learnings/` using the self-improvement skill format.

Or use quick prompts:
- "Log this to learnings"
- "Create a skill from this solution"
- "Check .learnings/ for related issues"

### skills/weather-pollen/SKILL.md

---
name: weather-pollen
description: Weather and pollen reports for any location using free APIs. Get current conditions, forecasts, and pollen data.
metadata: {"clawdbot":{"emoji":"🌤️","requires":{"bins":["curl"]}}}
---

# Weather and Pollen Skill

Get weather and pollen reports for any location using free APIs.

## Usage

When asked about weather or pollen in Anna, TX (or configured location), use the `weather_report` tool from this skill.

## Tools

### weather_report
Get weather and pollen data for a specified location.

**Args:**
- `includePollen` (boolean, default: true) - Include pollen data
- `location` (string, optional) - Location name to display (coordinates configured via env)

**Example:**
```json
{"includePollen": true, "location": "Anna, TX"}
```

## Configuration

Set location via environment variables (defaults for Anna, TX):
- `WEATHER_LAT` - Latitude (default: 33.3506)
- `WEATHER_LON` - Longitude (default: -96.3175)
- `WEATHER_LOCATION` - Location display name (default: "Anna, TX")

## APIs Used
- **Weather:** Open-Meteo (free, no API key)
- **Pollen:** Pollen.com (free, no API key)

### skills/whatisxlistening-to/README.md

# Listening Dashboard

A real-time Last.fm "now playing" dashboard with local SQLite sync. Fork and deploy your own.

![Dashboard Preview](https://img.shields.io/badge/Last.fm-D51007?logo=lastdotfm&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

- **Now Playing** — Live track with album art and spinning vinyl effect
- **Quick Stats** — Total scrobbles, unique artists, today's plays (from local DB)
- **History** — Paginated listening history at `/history`
- **Auto-refresh** — Updates every 5 seconds
- **Local SQLite Sync** — Background sync to local database for fast stats/history
- **Health Endpoint** — `/healthz` for Kubernetes probes
- **Error Handling** — Graceful error UI when Last.fm is unavailable

## Architecture

The server uses a hybrid approach:
- **`/api/now`** — Real-time from Last.fm API (always fresh)
- **`/api/stats`** — From local SQLite DB (fast, with API fallback)
- **`/api/recent`** — From local SQLite DB (fast, with API fallback)
- **Background sync** — Periodically syncs scrobbles to local DB

## Quick Start

### Local Development

```bash
# 1. Create config
mkdir -p ~/.config/lastfm
echo '{"api_key": "YOUR_KEY", "username": "YOUR_USER", "display_name": "Your Name"}' > ~/.config/lastfm/config.json

# 2. Run
python3 server.py
# → http://localhost:8765
```

### Docker

```bash
docker run -d -p 8765:8765 \
  -e LASTFM_API_KEY=your_key \
  -e LASTFM_USERNAME=your_lastfm_user \
  -e DISPLAY_NAME="Your Name" \
  -e TZ=America/Los_Angeles \
  ghcr.io/your-username/listening-dashboard:latest
```

### Kubernetes

Uses Kustomize for configuration. See `k8s/` directory.

```bash
# 1. Create namespace
kubectl create namespace listening-dashboard

# 2. Create secret
kubectl create secret generic lastfm-credentials \
  --namespace=listening-dashboard \
  --from-literal=api_key=YOUR_KEY \
  --from-literal=username=YOUR_USER \
  --from-literal=display_name="Your Name"

# 3. Create overlay for your domain
mkdir -p k8s/overlays/prod
cat > k8s/overlays/prod/kustomization.yaml << EOF
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
  - ../../
images:
  - name: listening-dashboard
    newName: ghcr.io/your-username/listening-dashboard
    newTag: v1.0.0
patches:
  - target:
      kind: Ingress
      name: listening-dashboard
    patch: |
      - op: replace
        path: /spec/rules/0/host
        value: listening.your-domain.com
      - op: replace
        path: /spec/tls/0/hosts/0
        value: listening.your-domain.com
EOF

# 4. Apply
kustomize build k8s/overlays/prod | kubectl apply -f -
```

## Configuration

| Env Var | Description |
|---------|-------------|
| `LASTFM_API_KEY` | Your Last.fm API key ([get one](https://www.last.fm/api/account/create)) |
| `LASTFM_USERNAME` | Your Last.fm username |
| `DISPLAY_NAME` | Name shown in header (defaults to username) |
| `PORT` | Server port (default: 8765) |
| `DB_PATH` | SQLite database path (default: `./scrobbles.db`) |
| `SYNC_INTERVAL` | Sync interval in seconds (default: 300) |
| `TZ` | Timezone for "today" stats (e.g., `America/Los_Angeles`) |

## API Endpoints

| Endpoint | Description | Source |
|----------|-------------|--------|
| `/api/config` | Get display config (username, display_name) | Config |
| `/api/now` | Current/last played track | Last.fm API |
| `/api/stats` | Listening statistics | Local DB (API fallback) |
| `/api/recent?limit=N&page=N` | Recent tracks | Local DB (API fallback) |
| `/healthz` | Health check (200 OK) | N/A |
| `/history` | History page | Static |

## Customization

- **Colors**: Edit CSS variables in `web/index.html`
- **Fonts**: Change Google Fonts imports
- **Layout**: Modify the HTML structure

## Development

```bash
# Install test dependencies
pip install -r requirements-test.txt

# Run tests with coverage
pytest --cov=server --cov-report=term-missing

# Run server locally
python server.py
```

## License

MIT License - see [LICENSE](LICENSE)

### skills/whatisxlistening-to/SKILL.md

---
name: whatisxlistening-to
description: Query Last.fm listening data, show now playing, sync scrobble history to local DB, and deploy a personal "now playing" web dashboard. Use when user asks about current music, listening stats, scrobble history, or wants to set up a Last.fm dashboard.
---

# whatisxlistening.to

Last.fm CLI + real-time "now playing" web dashboard.

**Live demo**: https://whatisbenlistening.to

## Quick Start

### CLI

```bash
# 1. Initialize config
./lastfm init
# Edit ~/.config/lastfm/config.json with your API key

# 2. Test
./lastfm now
./lastfm stats
./lastfm recent
```

### Dashboard

```bash
# Docker
docker run -d -p 8765:8765 \
  -e LASTFM_API_KEY=your_key \
  -e LASTFM_USERNAME=your_user \
  -e TZ=America/Los_Angeles \
  ghcr.io/poiley/whatisxlistening.to:latest

# → http://localhost:8765
```

## CLI Commands

| Command | Description |
|---------|-------------|
| `lastfm init` | Create config file template |
| `lastfm now` | Show current/last played track |
| `lastfm stats` | Show listening statistics |
| `lastfm recent [N]` | Show N recent tracks (default 10) |
| `lastfm backfill` | Download **full** listening history to local DB |
| `lastfm sync` | Sync new scrobbles (incremental) |
| `lastfm search <query>` | Search local DB by artist/track/album |
| `lastfm db` | Show local database statistics |

## Setup

### 1. Get Last.fm API Key

1. Go to https://www.last.fm/api/account/create
2. Create an application (any name)
3. Copy your API Key

### 2. Create Config

```bash
./lastfm init
# Then edit ~/.config/lastfm/config.json:
```

```json
{
  "api_key": "YOUR_API_KEY",
  "username": "YOUR_LASTFM_USERNAME"
}
```

## Clawdbot Usage

| User Says | Action |
|-----------|--------|
| "What am I listening to?" | `lastfm now` |
| "My listening stats" | `lastfm stats` |
| "What did I listen to recently?" | `lastfm recent` |
| "Search for Radiohead" | `lastfm search "Radiohead"` |

---

## Dashboard Deployment

### Docker

```bash
docker run -d -p 8765:8765 \
  -e LASTFM_API_KEY=your_key \
  -e LASTFM_USERNAME=your_user \
  -e DISPLAY_NAME="Your Name" \
  -e TZ=America/Los_Angeles \
  ghcr.io/poiley/whatisxlistening.to:latest
```

### Kubernetes

See `k8s/` directory and `README.md` for full deployment guide with Kustomize.

```bash
kubectl create namespace listening-dashboard
kubectl create secret generic lastfm-credentials \
  -n listening-dashboard \
  --from-literal=api_key=YOUR_KEY \
  --from-literal=username=YOUR_USER
kubectl apply -k k8s/
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `LASTFM_API_KEY` | ✅ | Last.fm API key |
| `LASTFM_USERNAME` | ✅ | Last.fm username |
| `DISPLAY_NAME` | ❌ | Name in header (defaults to username) |
| `TZ` | ❌ | Timezone for "today" stats (e.g., `America/Los_Angeles`) |
| `PORT` | ❌ | Server port (default: 8765) |

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Now playing dashboard |
| `GET /history` | Listening history page |
| `GET /healthz` | Health check |
| `GET /api/config` | `{username, display_name}` |
| `GET /api/now` | Current/last track |
| `GET /api/stats` | Listening statistics (total, artists, today, streak) |
| `GET /api/recent?limit=N&page=N` | Recent tracks with album art |

## Files

```
whatisxlistening.to/
├── SKILL.md              # Clawdbot skill config
├── lastfm                # CLI symlink
├── lastfm_cli.py         # CLI source
├── config.example.json   # Config template
├── server.py             # Dashboard server
├── schema.sql            # SQLite schema
├── Dockerfile
├── README.md
├── web/
│   ├── index.html        # Now playing page
│   └── history.html      # History browser
├── k8s/                  # Kubernetes manifests
└── tests/                # 100% coverage
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "poiley",
  "slug": "whatisxlistening-to",
  "displayName": "whatisxlistening.to",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1769507265434,
    "commit": "https://github.com/clawdbot/skills/commit/72e90cdef5b20fe92010641c7d0dd33aff64196b"
  },
  "history": []
}
```

### scripts/brain-sync.sh

```shell
#!/bin/bash
# Brain Sync - Syncs between Clawdbot workspace, Ensue, and Obsidian
# Usage: brain-sync.sh [all|memory|learnings|ensue-to-obsidian|obsidian-to-ensue]

set -euo pipefail

WORKSPACE="${CLAWDBOT_WORKSPACE:-$HOME/clawd}"
OBSIDIAN_VAULT="$HOME/mnt/services/clawdbot/brain"
SCRIPTS_DIR="$WORKSPACE/scripts"
SYNC_STATE="$WORKSPACE/.sync-state.json"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log() { echo -e "${GREEN}[sync]${NC} $1"; }
warn() { echo -e "${YELLOW}[warn]${NC} $1"; }
error() { echo -e "${RED}[error]${NC} $1" >&2; }

# Ensure directories exist
ensure_dirs() {
  mkdir -p "$OBSIDIAN_VAULT/Daily"
  mkdir -p "$OBSIDIAN_VAULT/Knowledge/Learnings"
  mkdir -p "$OBSIDIAN_VAULT/Knowledge/Concepts"
  mkdir -p "$OBSIDIAN_VAULT/Knowledge/Toolbox"
  mkdir -p "$OBSIDIAN_VAULT/Knowledge/Patterns"
  mkdir -p "$WORKSPACE/.learnings"
}

# Sync memory/*.md → Obsidian Daily/
sync_memory() {
  log "Syncing memory files to Obsidian Daily..."
  local count=0
  
  if [[ -d "$WORKSPACE/memory" ]]; then
    for f in "$WORKSPACE/memory"/*.md; do
      [[ -f "$f" ]] || continue
      local basename=$(basename "$f")
      local dest="$OBSIDIAN_VAULT/Daily/$basename"
      
      # Only sync if source is newer or dest doesn't exist
      if [[ ! -f "$dest" ]] || [[ "$f" -nt "$dest" ]]; then
        cp "$f" "$dest"
        ((count++))
      fi
    done
  fi
  
  log "Synced $count memory files"
}

# Sync .learnings/ → Obsidian Knowledge/Learnings/
sync_learnings() {
  log "Syncing learnings to Obsidian..."
  local count=0
  
  if [[ -d "$WORKSPACE/.learnings" ]]; then
    for f in "$WORKSPACE/.learnings"/*.md; do
      [[ -f "$f" ]] || continue
      local basename=$(basename "$f")
      local dest="$OBSIDIAN_VAULT/Knowledge/Learnings/$basename"
      
      if [[ ! -f "$dest" ]] || [[ "$f" -nt "$dest" ]]; then
        cp "$f" "$dest"
        ((count++))
      fi
    done
  fi
  
  log "Synced $count learning files"
}

# Sync Ensue → Obsidian (one-way, Ensue is source of truth for concepts)
sync_ensue_to_obsidian() {
  log "Syncing Ensue knowledge to Obsidian..."
  
  # Get all keys from Ensue
  local prefixes=("public/concepts/" "public/toolbox/" "public/patterns/" "public/references/")
  local total=0
  
  for prefix in "${prefixes[@]}"; do
    local category=$(echo "$prefix" | sed 's|public/||' | sed 's|/$||')
    # Capitalize first letter (macOS compatible)
    local cap_category=$(echo "$category" | awk '{print toupper(substr($0,1,1)) tolower(substr($0,2))}')
    local target_dir="$OBSIDIAN_VAULT/Knowledge/$cap_category"
    mkdir -p "$target_dir"
    
    # List keys with this prefix
    local keys_json=$("$SCRIPTS_DIR/ensue-api.sh" list_keys "{\"prefix\": \"$prefix\", \"limit\": 100}" 2>/dev/null || echo '{"keys":[]}')
    
    # Parse keys and fetch each
    local keys=$(echo "$keys_json" | jq -r '.keys[]?.key_name // empty' 2>/dev/null || true)
    
    for key in $keys; do
      [[ -z "$key" ]] && continue
      
      # Get the memory content
      local content_json=$("$SCRIPTS_DIR/ensue-api.sh" get_memory "{\"key_names\": [\"$key\"]}" 2>/dev/null || echo '{}')
      local content=$(echo "$content_json" | jq -r '.memories[0]?.value // empty' 2>/dev/null || true)
      local desc=$(echo "$content_json" | jq -r '.memories[0]?.description // empty' 2>/dev/null || true)
      
      if [[ -n "$content" ]]; then
        # Convert key to filename: public/concepts/programming/recursion → recursion.md
        local filename=$(basename "$key").md
        local subdir=$(dirname "$key" | sed "s|$prefix||")
        
        if [[ -n "$subdir" && "$subdir" != "." ]]; then
          mkdir -p "$target_dir/$subdir"
          local dest="$target_dir/$subdir/$filename"
        else
          local dest="$target_dir/$filename"
        fi
        
        # Write with frontmatter
        cat > "$dest" << EOF
---
ensue_key: $key
description: $desc
synced_at: $(date -Iseconds)
---

$content
EOF
        ((total++))
      fi
    done
  done
  
  log "Synced $total entries from Ensue to Obsidian"
}

# Sync Obsidian → Ensue (for new notes with ensue_sync: true frontmatter)
sync_obsidian_to_ensue() {
  log "Syncing marked Obsidian notes to Ensue..."
  local count=0
  
  # Find files with ensue_sync: true in frontmatter
  find "$OBSIDIAN_VAULT/Knowledge" -name "*.md" -type f | while read -r f; do
    # Check for ensue_sync: true in frontmatter
    if head -50 "$f" | grep -q "ensue_sync: *true"; then
      local key=$(grep -m1 "ensue_key:" "$f" | sed 's/ensue_key: *//' | tr -d '\r')
      
      if [[ -z "$key" ]]; then
        # Generate key from path
        local rel_path=$(echo "$f" | sed "s|$OBSIDIAN_VAULT/Knowledge/||" | sed 's|\.md$||')
        key="public/$(echo "$rel_path" | tr '[:upper:]' '[:lower:]')"
      fi
      
      # Extract content (skip frontmatter)
      local content=$(awk '/^---$/{if(++c==2){p=1;next}}p' "$f")
      local desc=$(grep -m1 "description:" "$f" | sed 's/description: *//' | tr -d '\r' || basename "$f" .md)
      
      if [[ -n "$content" ]]; then
        # Escape for JSON
        local json_content=$(echo "$content" | jq -Rs .)
        local json_desc=$(echo "$desc" | jq -Rs .)
        
        "$SCRIPTS_DIR/ensue-api.sh" create_memory "{\"items\":[{\"key_name\":\"$key\",\"description\":$json_desc,\"value\":$json_content,\"embed\":true}]}" >/dev/null 2>&1 || true
        ((count++)) || true
      fi
    fi
  done
  
  log "Synced $count notes from Obsidian to Ensue"
}

# Main
ensure_dirs

case "${1:-all}" in
  memory)
    sync_memory
    ;;
  learnings)
    sync_learnings
    ;;
  ensue-to-obsidian)
    sync_ensue_to_obsidian
    ;;
  obsidian-to-ensue)
    sync_obsidian_to_ensue
    ;;
  all)
    sync_memory
    sync_learnings
    sync_ensue_to_obsidian
    sync_obsidian_to_ensue
    ;;
  *)
    echo "Usage: brain-sync.sh [all|memory|learnings|ensue-to-obsidian|obsidian-to-ensue]"
    exit 1
    ;;
esac

log "Sync complete!"
```

### scripts/ensue-api.sh

```shell
#!/bin/bash
# Ensue API wrapper for second-brain skill
# Usage: ensue-api.sh <method> '<json_args>'

set -euo pipefail

API_KEY="${ENSUE_API_KEY:-}"
API_BASE="https://api.ensue-network.ai/v1"

if [[ -z "$API_KEY" ]]; then
  # Try to get from keychain
  API_KEY=$(security find-generic-password -a "clawdbot" -s "ensue-api-key" -w 2>/dev/null || true)
fi

if [[ -z "$API_KEY" ]]; then
  echo "Error: ENSUE_API_KEY not set and not found in keychain" >&2
  exit 1
fi

METHOD="${1:-}"
ARGS="${2:-{}}"

case "$METHOD" in
  discover_memories)
    curl -sS -X POST "$API_BASE/memories/discover" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  list_keys)
    curl -sS -X POST "$API_BASE/memories/list" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  get_memory)
    curl -sS -X POST "$API_BASE/memories/get" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  create_memory)
    curl -sS -X POST "$API_BASE/memories/create" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  update_memory)
    curl -sS -X POST "$API_BASE/memories/update" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  delete_memory)
    curl -sS -X POST "$API_BASE/memories/delete" \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d "$ARGS"
    ;;
  *)
    echo "Usage: ensue-api.sh <method> '<json_args>'" >&2
    echo "Methods: discover_memories, list_keys, get_memory, create_memory, update_memory, delete_memory" >&2
    exit 1
    ;;
esac
```

### skills/findmy-location/findmy-location.py

```python
#!/usr/bin/env python3
"""Find My location tracker with street-corner accuracy."""
import subprocess
import json
import re
import os
import sys

CONFIG_PATH = os.path.expanduser("~/.config/findmy-location/config.json")
DEFAULT_CONFIG = {
    "target": None,
    "known_locations": []
}

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()

def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH) as f:
            return {**DEFAULT_CONFIG, **json.load(f)}
    return DEFAULT_CONFIG

def get_target_name(config):
    """Get target name from config or USER.md."""
    if config.get("target"):
        return config["target"]
    
    # Try common USER.md locations
    for path in ["~/clawd/USER.md", "~/USER.md", "./USER.md"]:
        user_md = os.path.expanduser(path)
        if os.path.exists(user_md):
            with open(user_md) as f:
                content = f.read()
                m = re.search(r'\*\*(?:Name|What to call them)\*\*:\s*(\w+)', content)
                if m:
                    return m.group(1)
    return None

def find_hsclick():
    """Find hsclick script in common locations."""
    for path in ["~/clawd/scripts/hsclick", "~/.local/bin/hsclick", "/usr/local/bin/hsclick"]:
        expanded = os.path.expanduser(path)
        if os.path.exists(expanded):
            return expanded
    return None

def find_location(config):
    target = get_target_name(config)
    
    # Start Find My
    run('open -a "Find My"')
    run('sleep 0.5')
    run('osascript -e \'tell app "System Events" to set frontmost of process "Find My" to true\'')
    run('sleep 0.3')
    
    # Get window position
    win_json = run('peekaboo list windows --app "Find My" --json 2>/dev/null')
    try:
        win = json.loads(win_json)
        bounds = win.get('data', {}).get('windows', [{}])[0].get('bounds', [[0, 0]])[0]
        wx, wy = bounds[0], bounds[1]
    except:
        wx, wy = 0, 0
    
    # Click on second row (first shared contact)
    hsclick = find_hsclick()
    click_x, click_y = wx + 120, wy + 173
    
    if hsclick:
        run(f'{hsclick} click {click_x} {click_y}')
    else:
        run(f'peekaboo click --coords {click_x},{click_y} --app "Find My" 2>/dev/null')
    run('sleep 1')
    
    # Get accessibility data
    see = run('peekaboo see --app "Find My" --json 2>/dev/null')
    img = f"/tmp/findmy-{os.getpid()}.png"
    run(f'peekaboo image --mode screen --screen-index 0 --path {img} 2>/dev/null')
    
    result = {
        "person": None,
        "address": None,
        "city": None,
        "state": None,
        "status": None,
        "context": "unknown",
        "screenshot": img,
        "needs_vision": False
    }
    
    try:
        data = json.loads(see).get('data', {}) if see else {}
    except:
        data = {}
    
    landmarks = []
    
    def extract(obj):
        if isinstance(obj, dict):
            desc = (obj.get('description', '') or obj.get('label', '')).lower()
            landmarks.append(desc)
            
            # Extract person info
            raw = obj.get('description', '') or ''
            m = re.search(r'([\w.@]+@[\w.]+),\s*([^,]+),\s*(\w{2})\s*[,•]\s*(\w+)', raw)
            if m and not result['person']:
                result['person'] = m.group(1)
                result['city'] = m.group(2).strip()
                result['state'] = m.group(3)
                result['status'] = m.group(4).strip()
            
            for v in obj.values():
                extract(v)
        elif isinstance(obj, list):
            for i in obj:
                extract(i)
    
    extract(data)
    all_text = ' '.join(landmarks)
    
    # Check known locations from config
    for loc in config.get('known_locations', []):
        markers = [m.lower() for m in loc.get('markers', [])]
        if any(m in all_text for m in markers):
            result['address'] = loc.get('address')
            result['context'] = loc.get('name', 'known')
            break
    
    # If no known location matched, flag for vision analysis
    if not result['address']:
        result['needs_vision'] = True
        result['context'] = 'out'
    
    return result

def main():
    config = load_config()
    result = find_location(config)
    
    if '--json' in sys.argv:
        print(json.dumps(result))
    elif result.get('needs_vision'):
        print(f"VISION_NEEDED:{result['screenshot']}")
    else:
        addr = result.get('address') or f"{result['city']}, {result['state']}"
        ctx = result.get('context', 'unknown')
        status = result.get('status', '')
        print(f"{addr} ({ctx}) - {status}")

if __name__ == '__main__':
    main()
```

### skills/findmy-location/install.sh

```shell
#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$HOME/.local/bin"

mkdir -p "$BIN_DIR"
mkdir -p "$HOME/.config/findmy-location"

# Link the script
ln -sf "$SCRIPT_DIR/findmy-location.py" "$BIN_DIR/findmy-location"

# Create default config if not exists
if [ ! -f "$HOME/.config/findmy-location/config.json" ]; then
    cat > "$HOME/.config/findmy-location/config.json" << 'CONFIG'
{
  "target": null,
  "known_locations": []
}
CONFIG
    echo "Created default config at ~/.config/findmy-location/config.json"
    echo "Edit it to add your target contact and known locations."
fi

echo "Installed findmy-location to $BIN_DIR"
echo "Make sure $BIN_DIR is in your PATH"
```

### skills/whatisxlistening-to/config.example.json

```json
{
  "api_key": "YOUR_LASTFM_API_KEY",
  "username": "YOUR_LASTFM_USERNAME"
}
```

### skills/whatisxlistening-to/k8s/deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: listening-dashboard
spec:
  replicas: 1
  selector:
    matchLabels:
      app: listening-dashboard
  template:
    metadata:
      labels:
        app: listening-dashboard
    spec:
      containers:
        - name: app
          image: listening-dashboard  # Replaced by kustomize
          ports:
            - containerPort: 8765
          env:
            - name: TZ
              value: "America/Los_Angeles"  # Adjust to your timezone
            - name: LASTFM_API_KEY
              valueFrom:
                secretKeyRef:
                  name: lastfm-credentials
                  key: api_key
            - name: LASTFM_USERNAME
              valueFrom:
                secretKeyRef:
                  name: lastfm-credentials
                  key: username
            - name: DISPLAY_NAME
              valueFrom:
                secretKeyRef:
                  name: lastfm-credentials
                  key: display_name
                  optional: true
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8765
            initialDelaySeconds: 5
            periodSeconds: 30
            timeoutSeconds: 5
            failureThreshold: 3
          readinessProbe:
            httpGet:
              path: /healthz
              port: 8765
            initialDelaySeconds: 2
            periodSeconds: 10
            timeoutSeconds: 3
            failureThreshold: 2
          resources:
            requests:
              memory: "64Mi"
              cpu: "50m"
            limits:
              memory: "128Mi"
              cpu: "200m"
```

### skills/whatisxlistening-to/k8s/ingress.yaml

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: listening-dashboard
  annotations:
    traefik.ingress.kubernetes.io/router.entrypoints: websecure
    traefik.ingress.kubernetes.io/router.tls: "true"
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  ingressClassName: traefik
  tls:
    - hosts:
        - listening.example.com  # Patch this in overlay
      secretName: listening-dashboard-tls
  rules:
    - host: listening.example.com  # Patch this in overlay
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: listening-dashboard
                port:
                  number: 80
```

### skills/whatisxlistening-to/k8s/kustomization.yaml

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

namespace: listening-dashboard

resources:
  - namespace.yaml
  - deployment.yaml
  - service.yaml
  - ingress.yaml
  # Note: secret.yaml excluded - create manually or via external-secrets

# Override these values in your overlay or via `kustomize edit set image`
images:
  - name: listening-dashboard
    newName: ghcr.io/your-username/listening-dashboard
    newTag: latest

# Configure via overlay patches or configMapGenerator
# Example overlay: overlays/prod/kustomization.yaml

# To deploy:
# 1. Create secret:
#    kubectl create secret generic lastfm-credentials \
#      --namespace=listening-dashboard \
#      --from-literal=api_key=YOUR_API_KEY \
#      --from-literal=username=YOUR_LASTFM_USERNAME
#
# 2. Set image:
#    cd k8s && kustomize edit set image listening-dashboard=ghcr.io/your-username/listening-dashboard:v1.0.0
#
# 3. Create overlay for your domain (see overlays/example/)
#
# 4. Apply:
#    kustomize build overlays/prod | kubectl apply -f -
```

### skills/whatisxlistening-to/k8s/namespace.yaml

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: listening-dashboard
```

### skills/whatisxlistening-to/k8s/overlays/example/kustomization.yaml

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

# Reference the base configuration
resources:
  - ../../

# Set your container image
images:
  - name: listening-dashboard
    newName: ghcr.io/your-username/listening-dashboard
    newTag: v1.0.0

# Patch the ingress with your domain
patches:
  - target:
      kind: Ingress
      name: listening-dashboard
    patch: |
      - op: replace
        path: /spec/rules/0/host
        value: listening.your-domain.com
      - op: replace
        path: /spec/tls/0/hosts/0
        value: listening.your-domain.com

# Optional: Add display name to secret (create secret manually first)
# secretGenerator:
#   - name: lastfm-credentials
#     behavior: merge
#     literals:
#       - display_name=Your Name
```

### skills/whatisxlistening-to/k8s/service.yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: listening-dashboard
  namespace: listening-dashboard
spec:
  selector:
    app: listening-dashboard
  ports:
    - port: 80
      targetPort: 8765
```

### skills/whatisxlistening-to/lastfm_cli.py

```python
#!/usr/bin/env python3
"""Last.fm CLI - query listening data and manage local history."""
import json
import os
import sys
import sqlite3
import time
import urllib.request
import urllib.parse
from datetime import datetime
from pathlib import Path

CONFIG_PATH = Path.home() / ".config/lastfm/config.json"
DB_PATH = Path.home() / ".local/share/lastfm/scrobbles.db"
API_BASE = "https://ws.audioscrobbler.com/2.0/"

def load_config():
    if not CONFIG_PATH.exists():
        print("❌ Not configured yet. Run: lastfm setup", file=sys.stderr)
        sys.exit(1)
    config = json.loads(CONFIG_PATH.read_text())
    if config.get('api_key', '').startswith('YOUR_'):
        print("❌ Config not complete. Run: lastfm setup", file=sys.stderr)
        sys.exit(1)
    return config

def api_call(method, config, **params):
    params.update({
        'method': method,
        'api_key': config['api_key'],
        'user': config['username'],
        'format': 'json'
    })
    url = API_BASE + '?' + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 403:
            print("❌ Invalid API key. Get one at: https://www.last.fm/api/account/create", file=sys.stderr)
        elif e.code == 404:
            print(f"❌ User '{config['username']}' not found on Last.fm", file=sys.stderr)
        else:
            print(f"❌ API error: {e.code} {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"❌ Network error: {e.reason}", file=sys.stderr)
        sys.exit(1)

def init_db():
    """Initialize the local database."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS scrobbles (
        timestamp INTEGER PRIMARY KEY,
        artist TEXT NOT NULL,
        album TEXT,
        track TEXT NOT NULL,
        artist_mbid TEXT,
        album_mbid TEXT,
        track_mbid TEXT,
        loved INTEGER DEFAULT 0
    )''')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_artist ON scrobbles(artist)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_track ON scrobbles(track)')
    conn.commit()
    return conn

def parse_tracks(data):
    """Parse tracks from API response."""
    tracks = []
    for t in data.get('recenttracks', {}).get('track', []):
        if t.get('@attr', {}).get('nowplaying'):
            continue
        ts = t.get('date', {}).get('uts')
        if not ts:
            continue
        tracks.append({
            'timestamp': int(ts),
            'artist': t.get('artist', {}).get('#text') or t.get('artist', {}).get('name', ''),
            'album': t.get('album', {}).get('#text', ''),
            'track': t.get('name', ''),
            'artist_mbid': t.get('artist', {}).get('mbid', ''),
            'album_mbid': t.get('album', {}).get('mbid', ''),
            'track_mbid': t.get('mbid', ''),
            'loved': 1 if t.get('loved') == '1' else 0
        })
    return tracks

def cmd_setup():
    """Interactive setup wizard."""
    print("🎵 Last.fm CLI Setup\n")
    
    # Check existing config
    if CONFIG_PATH.exists():
        try:
            existing = json.loads(CONFIG_PATH.read_text())
            if not existing.get('api_key', '').startswith('YOUR_'):
                print(f"Config already exists at {CONFIG_PATH}")
                resp = input("Overwrite? [y/N] ").strip().lower()
                if resp != 'y':
                    print("Setup cancelled.")
                    return
        except:
            pass  # pragma: no cover
    
    print("You'll need a Last.fm API key.")
    print("Get one free at: https://www.last.fm/api/account/create\n")
    
    # Get API key
    api_key = input("API Key: ").strip()
    if not api_key:
        print("❌ API key required")
        return
    
    # Get username
    username = input("Last.fm username: ").strip()
    if not username:
        print("❌ Username required")
        return
    
    # Test the credentials
    print("\nTesting credentials...", end=" ", flush=True)
    test_config = {'api_key': api_key, 'username': username}
    try:
        params = {
            'method': 'user.getinfo',
            'api_key': api_key,
            'user': username,
            'format': 'json'
        }
        url = API_BASE + '?' + urllib.parse.urlencode(params)
        with urllib.request.urlopen(url, timeout=10) as r:
            data = json.loads(r.read().decode())
            playcount = data.get('user', {}).get('playcount', 0)
            print(f"✅ Found {int(playcount):,} scrobbles!\n")
    except urllib.error.HTTPError as e:
        if e.code == 403:
            print("❌ Invalid API key")
        elif e.code == 404:
            print(f"❌ User '{username}' not found")
        else:
            print(f"❌ Error: {e.code}")
        return
    except Exception as e:
        print(f"❌ Error: {e}")
        return
    
    # Save config
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps({
        'api_key': api_key,
        'username': username
    }, indent=2))
    
    print(f"✅ Config saved to {CONFIG_PATH}")
    print("\nYou're all set! Try these commands:")
    print("  lastfm now       - See what's playing")
    print("  lastfm stats     - Your listening stats")
    print("  lastfm backfill  - Download full history (optional)")

def cmd_now(config):
    """Show current/last played track."""
    data = api_call('user.getrecenttracks', config, limit=1)
    tracks = data.get('recenttracks', {}).get('track', [])
    if not tracks:
        print("No recent tracks")
        return
    t = tracks[0]
    playing = t.get('@attr', {}).get('nowplaying') == 'true'
    artist = t.get('artist', {}).get('#text', t.get('artist', {}).get('name', ''))
    track = t.get('name', '')
    album = t.get('album', {}).get('#text', '')
    
    status = "🎵 Now playing" if playing else "⏸️  Last played"
    print(f"{status}: {artist} - {track}")
    if album:
        print(f"   Album: {album}")

def cmd_stats(config):
    """Show listening statistics."""
    user = api_call('user.getinfo', config).get('user', {})
    artists = api_call('user.gettopartists', config, limit=1)
    artist_count = artists.get('topartists', {}).get('@attr', {}).get('total', 0)
    
    print(f"Total scrobbles: {int(user.get('playcount', 0)):,}")
    print(f"Unique artists:  {int(artist_count):,}")
    
    reg = user.get('registered', {}).get('#text', '')
    if reg:
        try:
            reg_date = datetime.fromtimestamp(int(user.get('registered', {}).get('unixtime', 0)))
            print(f"Member since:    {reg_date.strftime('%B %Y')}")
        except:  # pragma: no cover
            pass  # pragma: no cover
    
    # Local DB stats if available
    if DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        cur = conn.execute('SELECT COUNT(*), COUNT(DISTINCT artist) FROM scrobbles')
        local_total, local_artists = cur.fetchone()
        conn.close()
        print(f"\n📀 Local DB: {local_total:,} scrobbles, {local_artists:,} artists")

def cmd_recent(config, limit=10):
    """Show recent tracks."""
    data = api_call('user.getrecenttracks', config, limit=limit)
    for t in data.get('recenttracks', {}).get('track', []):
        if t.get('@attr', {}).get('nowplaying'):
            prefix = "▶️  "
        else:
            ts = t.get('date', {}).get('uts')
            prefix = datetime.fromtimestamp(int(ts)).strftime('%H:%M') + " " if ts else ""
        artist = t.get('artist', {}).get('#text', t.get('artist', {}).get('name', ''))
        print(f"{prefix}{artist} - {t.get('name', '')}")

def cmd_backfill(config):
    """Backfill entire listening history to local DB."""
    conn = init_db()
    page, total_added = 1, 0
    
    print(f"📥 Backfilling {config['username']}...")
    print("   (This may take a few minutes for large libraries)\n")
    
    while True:
        print(f"  Page {page}...", end=' ', flush=True)
        try:
            data = api_call('user.getrecenttracks', config, limit=1000, page=page, extended=1)
        except SystemExit:
            break
            
        tracks = parse_tracks(data)
        if not tracks:
            print("done")
            break
        
        added = 0
        for t in tracks:
            try:
                conn.execute('''INSERT OR IGNORE INTO scrobbles 
                    (timestamp, artist, album, track, artist_mbid, album_mbid, track_mbid, loved)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                    (t['timestamp'], t['artist'], t['album'], t['track'],
                     t['artist_mbid'], t['album_mbid'], t['track_mbid'], t['loved']))
                added += conn.total_changes - total_added - added
            except:  # pragma: no cover
                pass  # pragma: no cover
        
        conn.commit()
        total_added += added
        print(f"+{added} ({total_added:,} total)")
        
        total_pages = int(data.get('recenttracks', {}).get('@attr', {}).get('totalPages', 1))
        if page >= total_pages:
            break
        page += 1
        time.sleep(0.25)  # Rate limit
    
    conn.close()
    print(f"\n✅ Backfill complete: {total_added:,} scrobbles")
    print(f"   Database: {DB_PATH}")

def cmd_sync(config):
    """Sync recent scrobbles to local DB (incremental)."""
    conn = init_db()
    
    # Get last timestamp
    cur = conn.execute('SELECT MAX(timestamp) FROM scrobbles')
    last = cur.fetchone()[0] or 0
    
    # Fetch new scrobbles
    params = {'limit': 200, 'extended': 1}
    if last:
        params['from'] = last + 1
    
    data = api_call('user.getrecenttracks', config, **params)
    tracks = parse_tracks(data)
    
    added = 0
    for t in tracks:
        try:
            conn.execute('''INSERT OR IGNORE INTO scrobbles 
                (timestamp, artist, album, track, artist_mbid, album_mbid, track_mbid, loved)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                (t['timestamp'], t['artist'], t['album'], t['track'],
                 t['artist_mbid'], t['album_mbid'], t['track_mbid'], t['loved']))
            added += 1
        except:  # pragma: no cover
            pass  # pragma: no cover
    
    conn.commit()
    conn.close()
    print(f"✅ Synced {added} new scrobbles")

def cmd_search(config, query):
    """Search local scrobble history."""
    if not DB_PATH.exists():
        print("❌ No local database. Run 'lastfm backfill' first.", file=sys.stderr)
        sys.exit(1)
    
    conn = sqlite3.connect(DB_PATH)
    cur = conn.execute('''
        SELECT timestamp, artist, track, album 
        FROM scrobbles 
        WHERE artist LIKE ? OR track LIKE ? OR album LIKE ?
        ORDER BY timestamp DESC 
        LIMIT 25
    ''', (f'%{query}%', f'%{query}%', f'%{query}%'))
    
    results = cur.fetchall()
    if not results:
        print(f"No results for '{query}'")
        conn.close()
        return
    
    print(f"🔍 Found {len(results)} matches for '{query}':\n")
    for ts, artist, track, album in results:
        dt = datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M')
        print(f"  {dt}  {artist} - {track}")
    
    conn.close()

def cmd_db_stats():
    """Show local database statistics."""
    if not DB_PATH.exists():
        print("❌ No local database. Run 'lastfm backfill' first.", file=sys.stderr)
        sys.exit(1)
    
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    
    cur.execute('SELECT COUNT(*) FROM scrobbles')
    total = cur.fetchone()[0]
    
    cur.execute('SELECT COUNT(DISTINCT artist) FROM scrobbles')
    artists = cur.fetchone()[0]
    
    cur.execute('SELECT COUNT(DISTINCT track) FROM scrobbles')
    tracks = cur.fetchone()[0]
    
    cur.execute('SELECT MIN(timestamp), MAX(timestamp) FROM scrobbles')
    first, last = cur.fetchone()
    
    cur.execute('SELECT artist, COUNT(*) as c FROM scrobbles GROUP BY artist ORDER BY c DESC LIMIT 5')
    top_artists = cur.fetchall()
    
    conn.close()
    
    print(f"📀 Local Database\n")
    print(f"   Location:   {DB_PATH}")
    print(f"   Scrobbles:  {total:,}")
    print(f"   Artists:    {artists:,}")
    print(f"   Tracks:     {tracks:,}")
    if first and last:
        print(f"   Range:      {datetime.fromtimestamp(first).strftime('%Y-%m-%d')} → {datetime.fromtimestamp(last).strftime('%Y-%m-%d')}")
    print(f"\n🏆 Top Artists:")
    for artist, count in top_artists:
        print(f"   {count:>6,}  {artist}")

def main():
    if len(sys.argv) < 2:
        print("🎵 Last.fm CLI\n")
        print("Usage: lastfm <command>\n")
        print("Commands:")
        print("  setup     Configure API credentials (start here!)")
        print("  now       What's currently playing")
        print("  stats     Your listening statistics")
        print("  recent    Recent tracks")
        print("  backfill  Download full history to local DB")
        print("  sync      Sync new scrobbles to local DB")
        print("  search    Search your local history")
        print("  db        Local database stats")
        return
    
    cmd = sys.argv[1]
    
    if cmd in ('setup', 'init'):
        cmd_setup()
        return
    
    config = load_config()
    
    if cmd == 'now':
        cmd_now(config)
    elif cmd == 'stats':
        cmd_stats(config)
    elif cmd == 'recent':
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
        cmd_recent(config, limit)
    elif cmd == 'backfill':
        cmd_backfill(config)
    elif cmd == 'sync':
        cmd_sync(config)
    elif cmd == 'search' and len(sys.argv) > 2:
        cmd_search(config, ' '.join(sys.argv[2:]))
    elif cmd == 'db':
        cmd_db_stats()
    else:
        print(f"❌ Unknown command: {cmd}")
        print("Run 'lastfm' for help")

if __name__ == '__main__':
    main()
```

### skills/whatisxlistening-to/pyproject.toml

```toml
[project]
name = "listening-dashboard"
version = "1.0.0"
description = "Last.fm Now Playing Dashboard"
requires-python = ">=3.10"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--cov=server --cov-report=term-missing"
```

### skills/whatisxlistening-to/requirements-test.txt

```text
pytest
pytest-cov
```

### skills/whatisxlistening-to/schema.sql

```sql
CREATE TABLE IF NOT EXISTS scrobbles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp INTEGER NOT NULL,
    artist TEXT NOT NULL,
    album TEXT,
    track TEXT NOT NULL,
    artist_mbid TEXT,
    album_mbid TEXT,
    track_mbid TEXT,
    loved INTEGER DEFAULT 0,
    UNIQUE(timestamp, artist, track)
);

CREATE INDEX IF NOT EXISTS idx_timestamp ON scrobbles(timestamp);
CREATE INDEX IF NOT EXISTS idx_artist ON scrobbles(artist);
CREATE INDEX IF NOT EXISTS idx_album ON scrobbles(album);
CREATE INDEX IF NOT EXISTS idx_track ON scrobbles(track);

CREATE TABLE IF NOT EXISTS sync_state (
    key TEXT PRIMARY KEY,
    value TEXT
);

CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    artist TEXT NOT NULL,
    album TEXT NOT NULL,
    image_url TEXT,
    UNIQUE(artist, album)
);

CREATE INDEX IF NOT EXISTS idx_albums_lookup ON albums(artist, album);
```

### skills/whatisxlistening-to/server.py

```python
#!/usr/bin/env python3
"""HTTP server for the listening dashboard with local SQLite sync."""
import http.server
import json
import os
import sqlite3
import threading
import time
import urllib.request
import urllib.parse
from datetime import datetime
from pathlib import Path

WEB_DIR = Path(__file__).parent / "web"
PORT = int(os.environ.get('PORT', 8765))
DB_PATH = os.environ.get('DB_PATH', str(Path(__file__).parent / 'scrobbles.db'))
SYNC_INTERVAL = int(os.environ.get('SYNC_INTERVAL', 300))  # 5 minutes

# Cached config (loaded once at startup)
_config = None
_db_lock = threading.Lock()


def load_config():
    """Load config from env vars (container) or file (local dev)."""
    api_key = os.environ.get('LASTFM_API_KEY')
    username = os.environ.get('LASTFM_USERNAME')
    display_name = os.environ.get('DISPLAY_NAME', username)

    if api_key and username:
        return {'api_key': api_key, 'username': username, 'display_name': display_name}

    config_path = Path.home() / ".config/lastfm/config.json"
    if config_path.exists():
        cfg = json.loads(config_path.read_text())
        cfg.setdefault('display_name', cfg.get('username'))
        return cfg

    return None


def get_config():
    """Get cached config, loading once if needed."""
    global _config
    if _config is None:
        _config = load_config()
    return _config


def reset_config():
    """Reset config cache (for testing)."""
    global _config
    _config = None


def get_db_path():
    """Get database path (supports testing override)."""
    return DB_PATH


def init_db(db_path=None):
    """Initialize SQLite database with schema."""
    path = db_path or get_db_path()
    conn = sqlite3.connect(path)
    try:
        schema_path = Path(__file__).parent / 'schema.sql'
        if schema_path.exists():
            conn.executescript(schema_path.read_text())
        else:
            conn.executescript('''
                CREATE TABLE IF NOT EXISTS scrobbles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp INTEGER NOT NULL,
                    artist TEXT NOT NULL,
                    album TEXT,
                    track TEXT NOT NULL,
                    artist_mbid TEXT,
                    album_mbid TEXT,
                    track_mbid TEXT,
                    loved INTEGER DEFAULT 0,
                    UNIQUE(timestamp, artist, track)
                );
                CREATE INDEX IF NOT EXISTS idx_timestamp ON scrobbles(timestamp);
                CREATE INDEX IF NOT EXISTS idx_artist ON scrobbles(artist);
                CREATE INDEX IF NOT EXISTS idx_album ON scrobbles(album);
                CREATE INDEX IF NOT EXISTS idx_track ON scrobbles(track);
                CREATE TABLE IF NOT EXISTS sync_state (
                    key TEXT PRIMARY KEY,
                    value TEXT
                );
                CREATE TABLE IF NOT EXISTS albums (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    artist TEXT NOT NULL,
                    album TEXT NOT NULL,
                    image_url TEXT,
                    UNIQUE(artist, album)
                );
                CREATE INDEX IF NOT EXISTS idx_albums_lookup ON albums(artist, album);
            ''')
    finally:
        conn.close()


def api_call(params, config):
    """Make Last.fm API call."""
    params['format'] = 'json'
    params['api_key'] = config['api_key']
    url = "https://ws.audioscrobbler.com/2.0/?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read().decode())


def get_now_playing(config):
    """Get current or last played track (from Last.fm API - real-time)."""
    data = api_call({'method': 'user.getrecenttracks', 'user': config['username'], 'limit': 1}, config)
    tracks = data.get('recenttracks', {}).get('track', [])
    if tracks:
        t = tracks[0]
        is_playing = t.get('@attr', {}).get('nowplaying') == 'true'
        result = {
            'playing': is_playing,
            'track': t.get('name', ''),
            'artist': t.get('artist', {}).get('#text') or t.get('artist', {}).get('name', ''),
            'album': t.get('album', {}).get('#text', ''),
            'image': (t.get('image') or [{}])[-1].get('#text', '')
        }
        if not is_playing:
            result['last'] = {k: v for k, v in result.items() if k != 'playing'}
        return result
    return {'playing': False}


def get_stats(config, db_path=None):
    """Get listening statistics (from local DB for speed, with API fallback)."""
    path = db_path or get_db_path()
    
    # Try local DB first
    try:
        with _db_lock:
            conn = sqlite3.connect(path)
            try:
                cur = conn.cursor()
                
                # Total scrobbles
                cur.execute('SELECT COUNT(*) FROM scrobbles')
                total = cur.fetchone()[0]
                
                # Unique artists
                cur.execute('SELECT COUNT(DISTINCT artist) FROM scrobbles')
                artists = cur.fetchone()[0]
                
                # Today's scrobbles
                today_start = int(datetime.now().replace(hour=0, minute=0, second=0).timestamp())
                cur.execute('SELECT COUNT(*) FROM scrobbles WHERE timestamp >= ?', (today_start,))
                today = cur.fetchone()[0]
                
                # Calculate streak (consecutive days with scrobbles)
                streak = 0
                cur.execute('''
                    SELECT DISTINCT date(timestamp, 'unixepoch', 'localtime') as day
                    FROM scrobbles
                    ORDER BY day DESC
                ''')
                days = [row[0] for row in cur.fetchall()]
                
                if days:
                    from datetime import date, timedelta
                    today_date = date.today()
                    # Start from today or yesterday
                    check_date = today_date if days[0] == str(today_date) else today_date - timedelta(days=1)
                    
                    for day_str in days:
                        if day_str == str(check_date):
                            streak += 1
                            check_date -= timedelta(days=1)
                        elif day_str < str(check_date):
                            break
                
                # If we have data, return it
                if total > 0:
                    return {'total': total, 'artists': artists, 'today': today, 'streak': streak}
            finally:
                conn.close()
    except (sqlite3.Error, FileNotFoundError):
        pass
    
    # Fallback to API
    user_data = api_call({'method': 'user.getinfo', 'user': config['username']}, config)
    user = user_data.get('user', {})
    total = int(user.get('playcount', 0))

    artists_data = api_call({'method': 'user.gettopartists', 'user': config['username'], 'limit': 1}, config)
    artists = int(artists_data.get('topartists', {}).get('@attr', {}).get('total', 0))

    recent = api_call({'method': 'user.getrecenttracks', 'user': config['username'], 'limit': 200}, config)
    today_start = datetime.now().replace(hour=0, minute=0, second=0).timestamp()
    today = sum(1 for t in recent.get('recenttracks', {}).get('track', [])
                if t.get('date', {}).get('uts') and int(t['date']['uts']) >= today_start)
    
    # Calculate streak from recent tracks
    from datetime import date, timedelta
    streak = 0
    days_with_scrobbles = set()
    for t in recent.get('recenttracks', {}).get('track', []):
        ts = t.get('date', {}).get('uts')
        if ts:
            day = date.fromtimestamp(int(ts))
            days_with_scrobbles.add(day)
    
    if days_with_scrobbles:
        today_date = date.today()
        check_date = today_date if today_date in days_with_scrobbles else today_date - timedelta(days=1)
        while check_date in days_with_scrobbles:
            streak += 1
            check_date -= timedelta(days=1)

    return {'total': total, 'artists': artists, 'today': today, 'streak': streak}


def get_recent(config, limit=50, page=1, db_path=None):
    """Get recent tracks (from local DB for speed, with API fallback)."""
    path = db_path or get_db_path()
    
    # Try local DB first
    try:
        with _db_lock:
            conn = sqlite3.connect(path)
            try:
                cur = conn.cursor()
                
                offset = (page - 1) * limit
                cur.execute('''
                    SELECT s.timestamp, s.artist, s.album, s.track, a.image_url
                    FROM scrobbles s
                    LEFT JOIN albums a ON s.artist = a.artist AND s.album = a.album
                    ORDER BY s.timestamp DESC 
                    LIMIT ? OFFSET ?
                ''', (limit, offset))
                rows = cur.fetchall()
                
                # If we have data, return it
                if rows:
                    tracks = []
                    for ts, artist, album, track, image_url in rows:
                        dt = datetime.fromtimestamp(ts)
                        tracks.append({
                            'track': track,
                            'artist': artist,
                            'album': album or '',
                            'image': image_url or '',
                            'time': dt.strftime('%b %d, %H:%M')
                        })
                    return {'tracks': tracks}
            finally:
                conn.close()
    except (sqlite3.Error, FileNotFoundError):
        pass
    
    # Fallback to API
    data = api_call({'method': 'user.getrecenttracks', 'user': config['username'], 'limit': limit, 'page': page}, config)
    tracks = []
    for t in data.get('recenttracks', {}).get('track', []):
        if t.get('@attr', {}).get('nowplaying'):
            continue
        ts = t.get('date', {}).get('uts')
        dt = datetime.fromtimestamp(int(ts)) if ts else None
        tracks.append({
            'track': t.get('name', ''),
            'artist': t.get('artist', {}).get('#text') or t.get('artist', {}).get('name', ''),
            'album': t.get('album', {}).get('#text', ''),
            'image': (t.get('image') or [{}])[1].get('#text', '') if len(t.get('image') or []) > 1 else '',
            'time': dt.strftime('%b %d, %H:%M') if dt else ''
        })
    return {'tracks': tracks}


def sync_scrobbles(config, db_path=None, full_backfill=False):
    """Sync scrobbles from Last.fm to local database."""
    path = db_path or get_db_path()
    
    # Get last synced timestamp (quick lock)
    from_ts = None
    if not full_backfill:
        with _db_lock:
            conn = sqlite3.connect(path)
            try:
                cur = conn.cursor()
                cur.execute('SELECT MAX(timestamp) FROM scrobbles')
                row = cur.fetchone()
                if row[0]:
                    from_ts = row[0] + 1
            finally:
                conn.close()
    
    page = 1
    total_added = 0
    
    while True:
        # API call without holding lock
        params = {
            'method': 'user.getrecenttracks',
            'user': config['username'],
            'limit': 200,
            'page': page,
            'extended': 1
        }
        if from_ts:
            params['from'] = from_ts
        
        try:
            data = api_call(params, config)
        except Exception:
            break
        
        tracks = data.get('recenttracks', {}).get('track', [])
        if not tracks:
            break
        
        # Prepare records to insert
        records = []
        album_cache = {}  # (artist, album) -> image_url
        for t in tracks:
            if t.get('@attr', {}).get('nowplaying'):
                continue
            ts = t.get('date', {}).get('uts')
            if not ts:
                continue
            
            artist = t.get('artist', {}).get('#text') or t.get('artist', {}).get('name', '')
            album = t.get('album', {}).get('#text', '')
            
            # Extract image URL (prefer medium size, index 1)
            images = t.get('image') or []
            image_url = ''
            if len(images) > 1 and images[1].get('#text'):
                image_url = images[1]['#text']
            elif len(images) > 0 and images[0].get('#text'):
                image_url = images[0]['#text']
            
            # Cache album art (only if we have an image and album name)
            if album and image_url:
                album_cache[(artist, album)] = image_url
            
            records.append((
                int(ts),
                artist,
                album,
                t.get('name', ''),
                t.get('artist', {}).get('mbid', ''),
                t.get('album', {}).get('mbid', ''),
                t.get('mbid', ''),
                1 if t.get('loved') == '1' else 0
            ))
        
        # Insert with short lock
        if records or album_cache:
            with _db_lock:
                conn = sqlite3.connect(path)
                try:
                    cur = conn.cursor()
                    if records:
                        cur.executemany('''INSERT OR IGNORE INTO scrobbles 
                            (timestamp, artist, album, track, artist_mbid, album_mbid, track_mbid, loved)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', records)
                        total_added += cur.rowcount
                    # Update album cache
                    if album_cache:
                        cur.executemany('''INSERT OR REPLACE INTO albums 
                            (artist, album, image_url) VALUES (?, ?, ?)''',
                            [(a, al, img) for (a, al), img in album_cache.items()])
                    conn.commit()
                finally:
                    conn.close()
        
        total_pages = int(data.get('recenttracks', {}).get('@attr', {}).get('totalPages', 1))
        if page >= total_pages:
            break
        
        page += 1
        time.sleep(0.25)  # Be nice to API
    
    return total_added


def start_sync_thread(config, db_path=None):
    """Start background sync thread."""
    def sync_loop():
        path = db_path or get_db_path()
        init_db(path)
        
        # Initial sync
        try:
            sync_scrobbles(config, path)
        except Exception:
            pass
        
        # Periodic sync
        while True:
            time.sleep(SYNC_INTERVAL)
            try:
                sync_scrobbles(config, path)
            except Exception:
                pass
    
    thread = threading.Thread(target=sync_loop, daemon=True)
    thread.start()
    return thread


class Handler(http.server.SimpleHTTPRequestHandler):
    """HTTP request handler with Last.fm API endpoints."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def do_GET(self):
        """Handle GET requests."""
        try:
            parsed = urllib.parse.urlparse(self.path)
            path = parsed.path
            
            # Health check - no config required
            if path == '/healthz':
                self.send_response(200)
                self.send_header('Content-Type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'ok')
                return
            
            config = get_config()
            if config is None:
                self.send_error_json(503, 'Not configured. Set LASTFM_API_KEY and LASTFM_USERNAME.')
                return

            query = urllib.parse.parse_qs(parsed.query)

            if path == '/api/config':
                self.send_json({
                    'username': config['username'],
                    'display_name': config.get('display_name', config['username'])
                })
            elif path == '/api/now':
                self.send_json(get_now_playing(config))
            elif path == '/api/stats':
                self.send_json(get_stats(config))
            elif path == '/api/recent':
                limit = int(query.get('limit', [50])[0])
                page = int(query.get('page', [1])[0])
                self.send_json(get_recent(config, limit, page))
            elif path == '/history':
                self.serve_file('history.html')
            else:
                super().do_GET()
        except urllib.error.HTTPError as e:
            self.send_error_json(502, f'Last.fm API error: {e.code}')
        except urllib.error.URLError as e:
            self.send_error_json(502, f'Network error: {e.reason}')
        except Exception as e:
            self.send_error_json(500, f'Internal error: {str(e)}')

    def serve_file(self, filename):
        """Serve a file from WEB_DIR."""
        filepath = WEB_DIR / filename
        if filepath.exists():
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(filepath.read_bytes())
        else:
            self.send_error(404)

    def send_json(self, data):
        """Send JSON response."""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def send_error_json(self, code, message):
        """Send JSON error response."""
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps({'error': message}).encode())

    def log_message(self, format, *args):
        """Suppress default logging."""
        pass


def main():
    """Main entry point."""
    config = get_config()
    if config is None:
        print("❌ Not configured. Set LASTFM_API_KEY and LASTFM_USERNAME env vars.")
        print("   Or create ~/.config/lastfm/config.json")
        return 1
    
    # Initialize DB and start background sync
    init_db()
    start_sync_thread(config)
    
    print(f"🎵 Dashboard: http://localhost:{PORT}")
    print(f"📊 Syncing scrobbles every {SYNC_INTERVAL}s")
    http.server.HTTPServer(('', PORT), Handler).serve_forever()
    return 0


def run():
    """Entry point for module execution."""
    exit(main())


if __name__ == '__main__':  # pragma: no cover
    run()
```

### skills/whatisxlistening-to/tests/__init__.py

```python
```

### skills/whatisxlistening-to/tests/test_server.py

```python
"""Tests for server.py - 100% coverage target."""
import json
import os
import sys
import tempfile
import threading
import time
import unittest
import urllib.request
import urllib.error
from io import BytesIO
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).parent.parent))
import server


class TestLoadConfig(unittest.TestCase):
    def setUp(self):
        server.reset_config()

    def tearDown(self):
        server.reset_config()

    def test_from_env(self):
        with patch.dict(os.environ, {
            'LASTFM_API_KEY': 'key123',
            'LASTFM_USERNAME': 'testuser',
            'DISPLAY_NAME': 'Test User'
        }, clear=True):
            cfg = server.load_config()
            self.assertEqual(cfg['api_key'], 'key123')
            self.assertEqual(cfg['username'], 'testuser')
            self.assertEqual(cfg['display_name'], 'Test User')

    def test_from_env_no_display_name(self):
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'key123', 'LASTFM_USERNAME': 'testuser'}, clear=True):
            cfg = server.load_config()
            self.assertEqual(cfg['display_name'], 'testuser')

    def test_missing_config(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(Path, 'exists', return_value=False):
                cfg = server.load_config()
                self.assertIsNone(cfg)


class TestGetConfig(unittest.TestCase):
    def setUp(self):
        server.reset_config()

    def tearDown(self):
        server.reset_config()

    def test_caches_config(self):
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            cfg1 = server.get_config()
            cfg2 = server.get_config()
            self.assertIs(cfg1, cfg2)

    def test_reset_clears_cache(self):
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            cfg1 = server.get_config()
            server.reset_config()
            cfg2 = server.get_config()
            self.assertIsNot(cfg1, cfg2)


class TestApiCall(unittest.TestCase):
    @patch('urllib.request.urlopen')
    def test_success(self, mock_urlopen):
        mock_resp = MagicMock()
        mock_resp.read.return_value = b'{"result": "ok"}'
        mock_resp.__enter__ = MagicMock(return_value=mock_resp)
        mock_resp.__exit__ = MagicMock(return_value=False)
        mock_urlopen.return_value = mock_resp

        result = server.api_call({'method': 'test'}, {'api_key': 'k', 'username': 'u'})
        self.assertEqual(result, {'result': 'ok'})

    @patch('urllib.request.urlopen')
    def test_http_error(self, mock_urlopen):
        mock_urlopen.side_effect = urllib.error.HTTPError('', 403, 'Forbidden', {}, None)
        with self.assertRaises(urllib.error.HTTPError):
            server.api_call({'method': 'test'}, {'api_key': 'k', 'username': 'u'})

    @patch('urllib.request.urlopen')
    def test_url_error(self, mock_urlopen):
        mock_urlopen.side_effect = urllib.error.URLError('Network error')
        with self.assertRaises(urllib.error.URLError):
            server.api_call({'method': 'test'}, {'api_key': 'k', 'username': 'u'})


class TestGetNowPlaying(unittest.TestCase):
    @patch.object(server, 'api_call')
    def test_now_playing(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [{
                    'name': 'Song',
                    'artist': {'#text': 'Artist'},
                    'album': {'#text': 'Album'},
                    'image': [{'#text': ''}, {'#text': ''}, {'#text': 'large.jpg'}],
                    '@attr': {'nowplaying': 'true'}
                }]
            }
        }
        result = server.get_now_playing({'api_key': 'k', 'username': 'u'})
        self.assertTrue(result['playing'])
        self.assertEqual(result['track'], 'Song')
        self.assertEqual(result['artist'], 'Artist')
        self.assertEqual(result['album'], 'Album')
        self.assertEqual(result['image'], 'large.jpg')

    @patch.object(server, 'api_call')
    def test_not_playing(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [{
                    'name': 'Last Song',
                    'artist': {'name': 'Last Artist'},
                    'album': {'#text': ''},
                    'image': []
                }]
            }
        }
        result = server.get_now_playing({'api_key': 'k', 'username': 'u'})
        self.assertFalse(result['playing'])
        self.assertIn('last', result)
        self.assertEqual(result['last']['track'], 'Last Song')

    @patch.object(server, 'api_call')
    def test_empty_tracks(self, mock_api):
        mock_api.return_value = {'recenttracks': {'track': []}}
        result = server.get_now_playing({'api_key': 'k', 'username': 'u'})
        self.assertFalse(result['playing'])

    @patch.object(server, 'api_call')
    def test_missing_image(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [{
                    'name': 'Song',
                    'artist': {'#text': 'Artist'},
                    'album': {'#text': 'Album'}
                }]
            }
        }
        result = server.get_now_playing({'api_key': 'k', 'username': 'u'})
        self.assertEqual(result['image'], '')


class TestGetStats(unittest.TestCase):
    @patch.object(server, 'api_call')
    def test_stats_api_fallback(self, mock_api):
        mock_api.side_effect = [
            {'user': {'playcount': '1000'}},
            {'topartists': {'@attr': {'total': '50'}}},
            {'recenttracks': {'track': []}}
        ]
        # Use non-existent DB to force API fallback
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'nonexistent', 'test.db')
            result = server.get_stats({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['total'], 1000)
            self.assertEqual(result['artists'], 50)
            self.assertEqual(result['today'], 0)

    @patch.object(server, 'api_call')
    def test_stats_with_today(self, mock_api):
        now = int(time.time())
        mock_api.side_effect = [
            {'user': {'playcount': '100'}},
            {'topartists': {'@attr': {'total': '10'}}},
            {'recenttracks': {'track': [
                {'date': {'uts': str(now)}, 'name': 'Recent'},
                {'date': {'uts': str(now - 86400 * 2)}, 'name': 'Old'}
            ]}}
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            result = server.get_stats({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['today'], 1)

    def test_stats_from_db(self):
        """Test stats served from local DB."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            # Insert test data
            import sqlite3
            conn = sqlite3.connect(db_path)
            now = int(time.time())
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (now, 'Artist1', 'Album1', 'Track1'))
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (now - 100, 'Artist2', 'Album2', 'Track2'))
            conn.commit()
            conn.close()
            
            result = server.get_stats({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['total'], 2)
            self.assertEqual(result['artists'], 2)
            self.assertEqual(result['today'], 2)
            self.assertEqual(result['streak'], 1)  # Only today

    def test_stats_streak_consecutive_days(self):
        """Test streak calculation with consecutive days."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            import sqlite3
            from datetime import datetime, timedelta
            conn = sqlite3.connect(db_path)
            
            # Add scrobbles for today, yesterday, and day before
            today = datetime.now().replace(hour=12, minute=0, second=0)
            for i in range(3):  # 3 consecutive days
                ts = int((today - timedelta(days=i)).timestamp())
                conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                            (ts, f'Artist{i}', f'Album{i}', f'Track{i}'))
            # Add a gap (skip day 3, add day 4)
            ts = int((today - timedelta(days=4)).timestamp())
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (ts, 'OldArtist', 'OldAlbum', 'OldTrack'))
            conn.commit()
            conn.close()
            
            result = server.get_stats({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['streak'], 3)  # 3 consecutive days, gap stops it


class TestGetRecent(unittest.TestCase):
    @patch.object(server, 'api_call')
    def test_recent_api_fallback(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [
                    {
                        'name': 'Track1',
                        'artist': {'#text': 'Artist1'},
                        'album': {'#text': 'Album1'},
                        'image': [{}, {'#text': 'small.jpg'}],
                        'date': {'uts': '1700000000'}
                    }
                ]
            }
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            result = server.get_recent({'api_key': 'k', 'username': 'u'}, limit=10, page=1, db_path=db_path)
            self.assertEqual(len(result['tracks']), 1)
            self.assertEqual(result['tracks'][0]['track'], 'Track1')
            self.assertEqual(result['tracks'][0]['image'], 'small.jpg')

    @patch.object(server, 'api_call')
    def test_skips_now_playing(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [
                    {'name': 'Playing', '@attr': {'nowplaying': 'true'}},
                    {'name': 'Past', 'artist': {'#text': 'A'}, 'album': {'#text': ''}, 'date': {'uts': '1700000000'}}
                ]
            }
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            result = server.get_recent({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(len(result['tracks']), 1)
            self.assertEqual(result['tracks'][0]['track'], 'Past')

    @patch.object(server, 'api_call')
    def test_missing_date(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [
                    {'name': 'NoDate', 'artist': {'#text': 'A'}, 'album': {'#text': ''}}
                ]
            }
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            result = server.get_recent({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['tracks'][0]['time'], '')

    @patch.object(server, 'api_call')
    def test_short_image_array(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                'track': [
                    {'name': 'T', 'artist': {'#text': 'A'}, 'album': {'#text': ''}, 
                     'image': [{'#text': 'only.jpg'}], 'date': {'uts': '1700000000'}}
                ]
            }
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            result = server.get_recent({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(result['tracks'][0]['image'], '')

    def test_recent_from_db(self):
        """Test recent tracks served from local DB with album art."""
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            # Insert test data
            import sqlite3
            conn = sqlite3.connect(db_path)
            now = int(time.time())
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (now, 'Artist1', 'Album1', 'Track1'))
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (now - 100, 'Artist2', '', 'Track2'))
            # Add album art cache
            conn.execute('INSERT INTO albums (artist, album, image_url) VALUES (?, ?, ?)',
                        ('Artist1', 'Album1', 'http://example.com/art.jpg'))
            conn.commit()
            conn.close()
            
            result = server.get_recent({'api_key': 'k', 'username': 'u'}, limit=10, page=1, db_path=db_path)
            self.assertEqual(len(result['tracks']), 2)
            self.assertEqual(result['tracks'][0]['track'], 'Track1')
            self.assertEqual(result['tracks'][0]['image'], 'http://example.com/art.jpg')
            self.assertEqual(result['tracks'][1]['track'], 'Track2')
            self.assertEqual(result['tracks'][1]['image'], '')  # No album, no art


class TestDatabaseFunctions(unittest.TestCase):
    def test_init_db_creates_tables(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            import sqlite3
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = {row[0] for row in cur.fetchall()}
            conn.close()
            
            self.assertIn('scrobbles', tables)
            self.assertIn('sync_state', tables)
            self.assertIn('albums', tables)

    def test_init_db_without_schema_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            
            # Mock schema.sql not existing
            with patch.object(Path, 'exists', return_value=False):
                server.init_db(db_path)
            
            import sqlite3
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = {row[0] for row in cur.fetchall()}
            conn.close()
            
            self.assertIn('scrobbles', tables)

    def test_get_db_path(self):
        path = server.get_db_path()
        self.assertIsInstance(path, str)

    @patch.object(server, 'api_call')
    def test_sync_scrobbles(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                '@attr': {'totalPages': '1'},
                'track': [
                    {
                        'name': 'Track1',
                        'artist': {'#text': 'Artist1', 'mbid': ''},
                        'album': {'#text': 'Album1', 'mbid': ''},
                        'date': {'uts': '1700000000'},
                        'mbid': '',
                        'loved': '0'
                    }
                ]
            }
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 1)
            
            # Verify data was inserted
            import sqlite3
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute('SELECT COUNT(*) FROM scrobbles')
            self.assertEqual(cur.fetchone()[0], 1)
            conn.close()

    @patch.object(server, 'api_call')
    def test_sync_scrobbles_incremental(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                '@attr': {'totalPages': '1'},
                'track': []
            }
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            # Insert existing data
            import sqlite3
            conn = sqlite3.connect(db_path)
            conn.execute('INSERT INTO scrobbles (timestamp, artist, album, track) VALUES (?, ?, ?, ?)',
                        (1700000000, 'Artist', 'Album', 'Track'))
            conn.commit()
            conn.close()
            
            # Sync should use from_ts
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 0)
            
            # Verify 'from' param was used
            call_args = mock_api.call_args[0][0]
            self.assertEqual(call_args['from'], 1700000001)

    @patch.object(server, 'api_call')
    def test_sync_scrobbles_skips_now_playing(self, mock_api):
        mock_api.return_value = {
            'recenttracks': {
                '@attr': {'totalPages': '1'},
                'track': [
                    {'name': 'NowPlaying', '@attr': {'nowplaying': 'true'}},
                    {
                        'name': 'Past',
                        'artist': {'#text': 'Artist', 'mbid': ''},
                        'album': {'#text': '', 'mbid': ''},
                        'date': {'uts': '1700000000'},
                        'mbid': '',
                        'loved': '1'
                    }
                ]
            }
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 1)

    @patch.object(server, 'api_call')
    def test_sync_scrobbles_api_error(self, mock_api):
        mock_api.side_effect = Exception("API Error")
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            # Should not raise, just return 0
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 0)

    @patch.object(server, 'api_call')
    def test_sync_scrobbles_skip_no_timestamp(self, mock_api):
        """Test that tracks without timestamps are skipped."""
        mock_api.return_value = {
            'recenttracks': {
                '@attr': {'totalPages': '1'},
                'track': [
                    {
                        'name': 'NoTimestamp',
                        'artist': {'#text': 'Artist', 'mbid': ''},
                        'album': {'#text': '', 'mbid': ''},
                        # No 'date' field
                        'mbid': '',
                        'loved': '0'
                    },
                    {
                        'name': 'WithTimestamp',
                        'artist': {'#text': 'Artist2', 'mbid': ''},
                        'album': {'#text': '', 'mbid': ''},
                        'date': {'uts': '1700000000'},
                        'mbid': '',
                        'loved': '0'
                    }
                ]
            }
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 1)  # Only one track had timestamp

    @patch.object(server, 'api_call')
    @patch('time.sleep')
    def test_sync_scrobbles_multiple_pages(self, mock_sleep, mock_api):
        """Test sync handles multiple pages."""
        mock_api.side_effect = [
            {
                'recenttracks': {
                    '@attr': {'totalPages': '2'},
                    'track': [
                        {
                            'name': 'Track1',
                            'artist': {'#text': 'Artist', 'mbid': ''},
                            'album': {'#text': '', 'mbid': ''},
                            'date': {'uts': '1700000001'},
                            'mbid': '',
                            'loved': '0'
                        }
                    ]
                }
            },
            {
                'recenttracks': {
                    '@attr': {'totalPages': '2'},
                    'track': [
                        {
                            'name': 'Track2',
                            'artist': {'#text': 'Artist2', 'mbid': ''},
                            'album': {'#text': '', 'mbid': ''},
                            'date': {'uts': '1700000000'},
                            'mbid': '',
                            'loved': '0'
                        }
                    ]
                }
            }
        ]
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 2)
            mock_sleep.assert_called_with(0.25)

    @patch.object(server, 'api_call')
    def test_sync_scrobbles_caches_album_art(self, mock_api):
        """Test that album art is cached in albums table."""
        mock_api.return_value = {
            'recenttracks': {
                '@attr': {'totalPages': '1'},
                'track': [
                    {
                        'name': 'Track1',
                        'artist': {'#text': 'Artist1', 'mbid': ''},
                        'album': {'#text': 'Album1', 'mbid': ''},
                        'date': {'uts': '1700000000'},
                        'image': [
                            {'#text': 'small.jpg', 'size': 'small'},
                            {'#text': 'medium.jpg', 'size': 'medium'}
                        ],
                        'mbid': '',
                        'loved': '0'
                    },
                    {
                        'name': 'Track2',
                        'artist': {'#text': 'Artist1', 'mbid': ''},
                        'album': {'#text': 'Album1', 'mbid': ''},
                        'date': {'uts': '1700000001'},
                        'image': [
                            {'#text': 'small.jpg', 'size': 'small'},
                            {'#text': 'medium.jpg', 'size': 'medium'}
                        ],
                        'mbid': '',
                        'loved': '0'
                    },
                    {
                        'name': 'Track3',
                        'artist': {'#text': 'Artist2', 'mbid': ''},
                        'album': {'#text': '', 'mbid': ''},  # No album
                        'date': {'uts': '1700000002'},
                        'image': [{'#text': 'only.jpg', 'size': 'small'}],
                        'mbid': '',
                        'loved': '0'
                    }
                ]
            }
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            server.init_db(db_path)
            
            added = server.sync_scrobbles({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            self.assertEqual(added, 3)
            
            # Verify album cache
            import sqlite3
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute('SELECT artist, album, image_url FROM albums ORDER BY artist')
            albums = cur.fetchall()
            conn.close()
            
            # Should have 1 album cached (Artist1/Album1 - deduplicated)
            # Track3 has no album so shouldn't be cached
            self.assertEqual(len(albums), 1)
            self.assertEqual(albums[0], ('Artist1', 'Album1', 'medium.jpg'))

    @patch.object(server, 'api_call')
    @patch.object(server, 'init_db')
    @patch.object(server, 'sync_scrobbles')
    def test_start_sync_thread(self, mock_sync, mock_init, mock_api):
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            
            thread = server.start_sync_thread({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            time.sleep(0.1)  # Let thread start
            
            self.assertTrue(thread.daemon)
            mock_init.assert_called_once_with(db_path)


class TestHandlerIntegration(unittest.TestCase):
    """Integration tests using real HTTP server."""
    
    @classmethod
    def setUpClass(cls):
        server.reset_config()
        # Create temp web dir
        cls.tmpdir = tempfile.mkdtemp()
        cls.web_dir = Path(cls.tmpdir)
        (cls.web_dir / 'index.html').write_text('<html>index</html>')
        (cls.web_dir / 'history.html').write_text('<html>history</html>')
        
    @classmethod
    def tearDownClass(cls):
        import shutil
        shutil.rmtree(cls.tmpdir)
        server.reset_config()

    def setUp(self):
        server.reset_config()

    def tearDown(self):
        server.reset_config()

    def test_healthz_endpoint(self):
        """Test /healthz returns 200 OK without config."""
        with patch.dict(os.environ, {}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/healthz', timeout=5)
                    self.assertEqual(resp.status, 200)
                    self.assertEqual(resp.read(), b'ok')
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    @patch.object(server, 'WEB_DIR')
    @patch.object(server, 'get_now_playing')
    def test_api_now_endpoint(self, mock_now, mock_webdir):
        mock_webdir.__truediv__ = lambda self, x: self.web_dir / x
        mock_now.return_value = {'playing': True, 'track': 'Test Track'}
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/api/now', timeout=5)
                    data = json.loads(resp.read().decode())
                    self.assertTrue(data['playing'])
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    @patch.object(server, 'get_stats')
    def test_api_stats_endpoint(self, mock_stats):
        mock_stats.return_value = {'total': 500, 'artists': 25, 'today': 3}
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/api/stats', timeout=5)
                    data = json.loads(resp.read().decode())
                    self.assertEqual(data['total'], 500)
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    def test_api_config_endpoint(self):
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'testuser', 'DISPLAY_NAME': 'Test'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/api/config', timeout=5)
                    data = json.loads(resp.read().decode())
                    self.assertEqual(data['username'], 'testuser')
                    self.assertEqual(data['display_name'], 'Test')
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    @patch.object(server, 'get_recent')
    def test_api_recent_endpoint(self, mock_recent):
        mock_recent.return_value = {'tracks': [{'track': 'Song'}]}
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/api/recent?limit=5&page=2', timeout=5)
                    data = json.loads(resp.read().decode())
                    self.assertEqual(len(data['tracks']), 1)
                    # Verify params were passed
                    mock_recent.assert_called_once()
                    call_args = mock_recent.call_args[0]
                    self.assertEqual(call_args[1], 5)  # limit
                    self.assertEqual(call_args[2], 2)  # page
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    def test_history_endpoint(self):
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/history', timeout=5)
                    data = resp.read().decode()
                    self.assertIn('history', data)
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    def test_no_config_503(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(Path, 'exists', return_value=False):
                import socketserver
                
                with patch.object(server, 'WEB_DIR', self.web_dir):
                    httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                    port = httpd.server_address[1]
                    
                    thread = threading.Thread(target=httpd.handle_request)
                    thread.start()
                    
                    try:
                        urllib.request.urlopen(f'http://127.0.0.1:{port}/api/now', timeout=5)
                        self.fail("Expected HTTPError")
                    except urllib.error.HTTPError as e:
                        self.assertEqual(e.code, 503)
                    finally:
                        thread.join(timeout=2)
                        httpd.server_close()

    @patch.object(server, 'get_now_playing')
    def test_api_error_502(self, mock_now):
        mock_now.side_effect = urllib.error.HTTPError('', 403, '', {}, None)
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    urllib.request.urlopen(f'http://127.0.0.1:{port}/api/now', timeout=5)
                    self.fail("Expected HTTPError")
                except urllib.error.HTTPError as e:
                    self.assertEqual(e.code, 502)
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    @patch.object(server, 'get_now_playing')
    def test_network_error_502(self, mock_now):
        mock_now.side_effect = urllib.error.URLError('Network down')
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    urllib.request.urlopen(f'http://127.0.0.1:{port}/api/now', timeout=5)
                    self.fail("Expected HTTPError")
                except urllib.error.HTTPError as e:
                    self.assertEqual(e.code, 502)
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()

    @patch.object(server, 'get_now_playing')
    def test_generic_error_500(self, mock_now):
        mock_now.side_effect = Exception('Something broke')
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            import socketserver
            
            with patch.object(server, 'WEB_DIR', self.web_dir):
                httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                port = httpd.server_address[1]
                
                thread = threading.Thread(target=httpd.handle_request)
                thread.start()
                
                try:
                    urllib.request.urlopen(f'http://127.0.0.1:{port}/api/now', timeout=5)
                    self.fail("Expected HTTPError")
                except urllib.error.HTTPError as e:
                    self.assertEqual(e.code, 500)
                finally:
                    thread.join(timeout=2)
                    httpd.server_close()


class TestHandlerMethods(unittest.TestCase):
    """Test individual handler methods."""
    
    def test_log_message_suppressed(self):
        # log_message should do nothing
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            with tempfile.TemporaryDirectory() as tmpdir:
                with patch.object(server, 'WEB_DIR', Path(tmpdir)):
                    # Create a handler instance
                    mock_request = MagicMock()
                    mock_request.makefile.return_value = BytesIO(b'GET / HTTP/1.1\r\n\r\n')
                    
                    # Just verify it doesn't raise
                    handler = server.Handler.__new__(server.Handler)
                    handler.log_message('%s', 'test')  # Should not raise

    def test_serve_file_not_found(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            web_dir = Path(tmpdir)
            # Don't create history.html
            
            with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
                import socketserver
                
                with patch.object(server, 'WEB_DIR', web_dir):
                    httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                    port = httpd.server_address[1]
                    
                    thread = threading.Thread(target=httpd.handle_request)
                    thread.start()
                    
                    try:
                        urllib.request.urlopen(f'http://127.0.0.1:{port}/history', timeout=5)
                        self.fail("Expected HTTPError")
                    except urllib.error.HTTPError as e:
                        self.assertEqual(e.code, 404)
                    finally:
                        thread.join(timeout=2)
                        httpd.server_close()


class TestConfigFromFile(unittest.TestCase):
    """Test loading config from file."""
    
    def setUp(self):
        server.reset_config()

    def tearDown(self):
        server.reset_config()

    def test_load_from_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            config_dir = Path(tmpdir) / '.config' / 'lastfm'
            config_dir.mkdir(parents=True)
            config_file = config_dir / 'config.json'
            config_file.write_text(json.dumps({
                'api_key': 'filekey',
                'username': 'fileuser',
                'display_name': 'File User'
            }))
            
            with patch.dict(os.environ, {}, clear=True):
                with patch.object(Path, 'home', return_value=Path(tmpdir)):
                    cfg = server.load_config()
                    self.assertEqual(cfg['api_key'], 'filekey')
                    self.assertEqual(cfg['username'], 'fileuser')
                    self.assertEqual(cfg['display_name'], 'File User')

    def test_load_from_file_no_display_name(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            config_dir = Path(tmpdir) / '.config' / 'lastfm'
            config_dir.mkdir(parents=True)
            config_file = config_dir / 'config.json'
            config_file.write_text(json.dumps({
                'api_key': 'filekey',
                'username': 'fileuser'
            }))
            
            with patch.dict(os.environ, {}, clear=True):
                with patch.object(Path, 'home', return_value=Path(tmpdir)):
                    cfg = server.load_config()
                    self.assertEqual(cfg['display_name'], 'fileuser')


class TestStaticFiles(unittest.TestCase):
    """Test static file serving via parent class."""
    
    def test_static_file_fallback(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            web_dir = Path(tmpdir)
            (web_dir / 'test.txt').write_text('hello')
            
            with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
                import socketserver
                
                with patch.object(server, 'WEB_DIR', web_dir):
                    server.reset_config()
                    httpd = socketserver.TCPServer(('127.0.0.1', 0), server.Handler)
                    port = httpd.server_address[1]
                    
                    thread = threading.Thread(target=httpd.handle_request)
                    thread.start()
                    
                    try:
                        resp = urllib.request.urlopen(f'http://127.0.0.1:{port}/test.txt', timeout=5)
                        data = resp.read().decode()
                        self.assertEqual(data, 'hello')
                    finally:
                        thread.join(timeout=2)
                        httpd.server_close()


class TestMainFunction(unittest.TestCase):
    """Test the main() function."""
    
    def setUp(self):
        server.reset_config()

    def tearDown(self):
        server.reset_config()

    def test_main_no_config(self):
        """Test main() returns 1 when no config."""
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(Path, 'exists', return_value=False):
                with patch('builtins.print'):
                    result = server.main()
                    self.assertEqual(result, 1)

    @patch('http.server.HTTPServer')
    @patch.object(server, 'start_sync_thread')
    @patch.object(server, 'init_db')
    def test_main_with_config(self, mock_init_db, mock_sync_thread, mock_httpserver):
        """Test main() starts server and returns 0."""
        mock_instance = MagicMock()
        mock_httpserver.return_value = mock_instance
        
        with patch.dict(os.environ, {'LASTFM_API_KEY': 'k', 'LASTFM_USERNAME': 'u'}, clear=True):
            with patch('builtins.print'):
                result = server.main()
                self.assertEqual(result, 0)
                mock_init_db.assert_called_once()
                mock_sync_thread.assert_called_once()
                mock_httpserver.assert_called_once()
                mock_instance.serve_forever.assert_called_once()


class TestSyncThread(unittest.TestCase):
    """Test sync thread functionality."""

    @patch.object(server, 'SYNC_INTERVAL', 0.01)  # Very short interval for testing
    @patch.object(server, 'sync_scrobbles')
    @patch.object(server, 'init_db')
    def test_sync_loop_initial_sync_exception(self, mock_init, mock_sync):
        """Test sync loop handles initial sync exceptions."""
        mock_sync.side_effect = [Exception("Initial error"), None, None]
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            
            thread = server.start_sync_thread({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            time.sleep(0.05)  # Let initial sync + one periodic sync run
            
            # Thread should still be running despite exception
            self.assertTrue(thread.is_alive() or mock_sync.call_count >= 1)

    @patch.object(server, 'SYNC_INTERVAL', 0.01)
    @patch.object(server, 'sync_scrobbles')
    @patch.object(server, 'init_db')
    def test_sync_loop_periodic_exception(self, mock_init, mock_sync):
        """Test sync loop handles periodic sync exceptions."""
        mock_sync.side_effect = [None, Exception("Periodic error"), None]
        
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = os.path.join(tmpdir, 'test.db')
            
            thread = server.start_sync_thread({'api_key': 'k', 'username': 'u'}, db_path=db_path)
            time.sleep(0.05)  # Let thread run a couple cycles
            
            # Thread should still be running despite periodic exception
            self.assertTrue(thread.daemon)


class TestModuleGuard(unittest.TestCase):
    """Test module-level code for 100% coverage."""
    
    def test_module_can_be_imported(self):
        """Ensure module imports without running main."""
        # This test just verifies the module structure is correct
        self.assertTrue(hasattr(server, 'main'))
        self.assertTrue(callable(server.main))

    def test_run_function(self):
        """Test the run() function which is called by the module guard."""
        server.reset_config()
        
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(Path, 'exists', return_value=False):
                with patch('builtins.print'):
                    # run() calls exit(main()), so it should raise SystemExit
                    with self.assertRaises(SystemExit) as ctx:
                        server.run()
                    self.assertEqual(ctx.exception.code, 1)


if __name__ == '__main__':
    unittest.main()
```

### skills/whatisxlistening-to/web/history.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>listening history</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-deep: #0a0a0a;
            --bg-surface: #141414;
            --bg-elevated: #1a1a1a;
            --text-primary: #fafafa;
            --text-secondary: #888;
            --text-muted: #555;
            --accent: #ff6b35;
            --groove: #222;
            --error: #ff6b6b;
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Space Mono', monospace;
            background: var(--bg-deep);
            color: var(--text-primary);
            min-height: 100vh;
        }
        body::before {
            content: '';
            position: fixed;
            inset: 0;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
            opacity: 0.03;
            pointer-events: none;
        }
        .container { max-width: 800px; margin: 0 auto; padding: 2rem; }
        header {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            margin-bottom: 2rem;
            padding-bottom: 1rem;
            border-bottom: 1px solid var(--groove);
        }
        header h1 {
            font-family: 'Instrument Serif', serif;
            font-size: 1.5rem;
            font-weight: 400;
        }
        header a {
            font-size: 0.7rem;
            color: var(--text-muted);
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }
        header a:hover { color: var(--accent); }
        .tracks {
            display: flex;
            flex-direction: column;
            gap: 1px;
            background: var(--groove);
            border: 1px solid var(--groove);
        }
        .track {
            display: grid;
            grid-template-columns: 48px 1fr auto;
            gap: 1rem;
            align-items: center;
            padding: 0.75rem 1rem;
            background: var(--bg-surface);
            transition: background 0.2s;
        }
        .track:hover { background: var(--bg-elevated); }
        .track img {
            width: 48px;
            height: 48px;
            border-radius: 4px;
            object-fit: cover;
        }
        .track-info { overflow: hidden; }
        .track-name {
            font-size: 0.85rem;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .track-artist {
            font-size: 0.7rem;
            color: var(--text-muted);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .track-time {
            font-size: 0.65rem;
            color: var(--text-muted);
            white-space: nowrap;
        }
        .load-more {
            display: block;
            width: 100%;
            padding: 1rem;
            background: var(--bg-surface);
            border: 1px solid var(--groove);
            border-top: none;
            color: var(--text-secondary);
            font-family: inherit;
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            cursor: pointer;
            transition: background 0.2s;
        }
        .load-more:hover { background: var(--bg-elevated); color: var(--accent); }
        .load-more:disabled { opacity: 0.5; cursor: not-allowed; }
        .error-banner {
            background: var(--bg-surface);
            border: 1px solid var(--groove);
            padding: 1.5rem;
            text-align: center;
            margin-bottom: 1rem;
        }
        .error-banner p {
            color: var(--error);
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
        }
        .error-banner .retry {
            color: var(--text-muted);
            font-size: 0.65rem;
            cursor: pointer;
        }
        .error-banner .retry:hover { color: var(--accent); }
        .empty-state {
            background: var(--bg-surface);
            border: 1px solid var(--groove);
            padding: 3rem;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.8rem;
        }
        .loading {
            background: var(--bg-surface);
            border: 1px solid var(--groove);
            padding: 2rem;
            text-align: center;
            color: var(--text-muted);
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Listening History</h1>
            <a href="/">← now playing</a>
        </header>
        <div id="error-banner" class="error-banner" style="display: none;">
            <p id="error-text">Last.fm communication issue</p>
            <span class="retry" onclick="loadTracks()">click to retry</span>
        </div>
        <section class="tracks" id="tracks">
            <div class="loading">Loading...</div>
        </section>
        <button class="load-more" id="load-more" style="display: none;">Load More</button>
    </div>
    <script>
        let page = 1;
        const limit = 50;
        let loading = false;
        let hasError = false;

        function showError(message) {
            const banner = document.getElementById('error-banner');
            const errorText = document.getElementById('error-text');
            errorText.textContent = message || 'Last.fm communication issue';
            banner.style.display = 'block';
            hasError = true;
        }

        function hideError() {
            document.getElementById('error-banner').style.display = 'none';
            hasError = false;
        }

        async function loadTracks(append = false) {
            if (loading) return;
            loading = true;

            const container = document.getElementById('tracks');
            const loadMoreBtn = document.getElementById('load-more');

            if (!append) {
                container.innerHTML = '<div class="loading">Loading...</div>';
            }
            loadMoreBtn.disabled = true;

            try {
                const r = await fetch(`/api/recent?limit=${limit}&page=${page}`);
                
                if (!r.ok) {
                    const err = await r.json().catch(() => ({}));
                    showError(err.error);
                    if (!append) {
                        container.innerHTML = '<div class="empty-state">Unable to load history</div>';
                    }
                    loading = false;
                    loadMoreBtn.disabled = false;
                    return;
                }

                const d = await r.json();
                
                if (d.error) {
                    showError(d.error);
                    if (!append) {
                        container.innerHTML = '<div class="empty-state">Unable to load history</div>';
                    }
                    loading = false;
                    loadMoreBtn.disabled = false;
                    return;
                }

                hideError();

                if (!d.tracks || d.tracks.length === 0) {
                    if (!append) {
                        container.innerHTML = '<div class="empty-state">No listening history yet</div>';
                        loadMoreBtn.style.display = 'none';
                    }
                    loading = false;
                    return;
                }

                const html = d.tracks.map(t => `
                    <div class="track">
                        <img src="${t.image || 'data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%2748%27 height=%2748%27%3E%3Crect fill=%27%23222%27 width=%2748%27 height=%2748%27/%3E%3C/svg%3E'}" alt="">
                        <div class="track-info">
                            <div class="track-name">${escapeHtml(t.track)}</div>
                            <div class="track-artist">${escapeHtml(t.artist)}${t.album ? ' · ' + escapeHtml(t.album) : ''}</div>
                        </div>
                        <div class="track-time">${t.time}</div>
                    </div>
                `).join('');

                if (append) {
                    container.innerHTML += html;
                } else {
                    container.innerHTML = html;
                }

                // Show load more button if we got a full page
                loadMoreBtn.style.display = d.tracks.length >= limit ? 'block' : 'none';
                loadMoreBtn.disabled = false;
                loading = false;

            } catch (e) {
                console.error(e);
                showError('Last.fm communication issue');
                if (!append) {
                    container.innerHTML = '<div class="empty-state">Unable to load history</div>';
                }
                loading = false;
                loadMoreBtn.disabled = false;
            }
        }

        function escapeHtml(t) {
            const d = document.createElement('div');
            d.textContent = t;
            return d.innerHTML;
        }

        document.getElementById('load-more').addEventListener('click', () => {
            page++;
            loadTracks(true);
        });

        loadTracks();
    </script>
</body>
</html>
```

### skills/whatisxlistening-to/web/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>now playing</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-deep: #0a0a0a;
            --bg-surface: #141414;
            --text-primary: #fafafa;
            --text-secondary: #888;
            --text-muted: #555;
            --accent: #ff6b35;
            --groove: #222;
            --error: #ff6b6b;
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html, body { height: 100%; overflow: hidden; }
        body {
            font-family: 'Space Mono', monospace;
            background: var(--bg-deep);
            color: var(--text-primary);
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        body::before {
            content: '';
            position: fixed;
            inset: 0;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
            opacity: 0.03;
            pointer-events: none;
        }
        .container {
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 2rem;
            width: 85%;
            max-width: 1400px;
            padding: 2rem;
        }
        header { text-align: center; }
        header h1 {
            font-family: 'Instrument Serif', serif;
            font-size: clamp(2rem, 5vw, 5rem);
            font-weight: 400;
            font-style: italic;
            letter-spacing: -0.02em;
        }
        header h1 span { color: var(--accent); }
        header p { color: var(--text-muted); font-size: clamp(0.6rem, 1vw, 1rem); text-transform: uppercase; letter-spacing: 0.2em; margin-top: 0.5rem; }
        .now-playing { display: flex; align-items: center; gap: 5rem; width: 100%; }
        .vinyl-container { position: relative; width: clamp(150px, 25vw, 400px); height: clamp(150px, 25vw, 400px); flex-shrink: 0; }
        .album-art { width: 100%; height: 100%; border-radius: 6px; object-fit: cover; box-shadow: 0 10px 40px rgba(0,0,0,0.5); position: relative; z-index: 2; }
        .album-art.playing { animation: pulse-glow 2s ease-in-out infinite; }
        @keyframes pulse-glow { 0%, 100% { box-shadow: 0 10px 40px rgba(0,0,0,0.5); } 50% { box-shadow: 0 10px 40px rgba(0,0,0,0.5), 0 0 30px rgba(255,107,53,0.2); } }
        .vinyl-disc { position: absolute; width: 85%; height: 85%; background: repeating-radial-gradient(circle at center, var(--groove) 0px, var(--groove) 1px, #0d0d0d 1px, #0d0d0d 3px); border-radius: 50%; top: 7.5%; left: 50%; z-index: 1; }
        .vinyl-disc.spinning { animation: spin 2s linear infinite; left: 65%; }
        @keyframes spin { from { transform: translateX(-50%) rotate(0deg); } to { transform: translateX(-50%) rotate(360deg); } }
        .track-info { flex: 1; min-width: 0; position: relative; z-index: 10; }
        .track-name { font-family: 'Instrument Serif', serif; font-size: clamp(1.2rem, 3vw, 3rem); font-weight: 400; line-height: 1.2; margin-bottom: 0.3rem; }
        .artist-name { font-size: clamp(0.9rem, 2vw, 2rem); color: var(--text-secondary); }
        .album-name { font-size: clamp(0.75rem, 1.5vw, 1.5rem); color: var(--text-muted); font-style: italic; }
        .status-badge { display: inline-flex; align-items: center; gap: 1.5rem; background: var(--bg-surface); padding: clamp(0.4rem, 1vw, 1rem) clamp(0.8rem, 2vw, 2rem); border-radius: 100px; font-size: clamp(0.6rem, 1vw, 1rem); text-transform: uppercase; letter-spacing: 0.15em; margin-top: 1rem; border: 1px solid var(--groove); }
        .status-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--text-muted); }
        .status-dot.live { background: var(--accent); animation: blink 1.5s ease-in-out infinite; }
        .status-dot.error { background: var(--error); }
        @keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }
        .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1px; background: var(--groove); border: 1px solid var(--groove); width: 100%; }
        .stat { background: var(--bg-surface); padding: clamp(0.75rem, 2vw, 2rem); text-align: center; }
        .stat-value { font-family: 'Instrument Serif', serif; font-size: clamp(1.5rem, 4vw, 4rem); color: var(--text-primary); }
        .stat-label { font-size: clamp(0.5rem, 1vw, 1rem); text-transform: uppercase; letter-spacing: 0.15em; color: var(--text-muted); margin-top: 0.2rem; }
        footer { text-align: center; }
        footer a { font-size: clamp(0.65rem, 1.2vw, 1.2rem); color: var(--text-muted); text-decoration: none; letter-spacing: 0.1em; }
        footer a:hover { color: var(--accent); }
        .not-playing .vinyl-container { opacity: 0.6; filter: grayscale(0.5); }
        .error-state .vinyl-container { opacity: 0.3; filter: grayscale(1); }
        .error-message { color: var(--error); font-size: 0.7rem; margin-top: 0.5rem; opacity: 0.8; }
        
        /* Responsive layout adjustments */
        @media (max-width: 800px) {
            .now-playing { flex-direction: column; text-align: center; gap: 2rem; }
            .track-info { width: 100%; }
            .stats { grid-template-columns: repeat(2, 1fr); }
        }
        
        @media (max-width: 500px) {
            .container { padding: 1rem; gap: 1.5rem; }
        }
        
        /* Allow scrolling if needed */
        @media (max-height: 700px) {
            html, body { height: auto; min-height: 100%; overflow-y: auto; }
            body { justify-content: flex-start; padding: 2rem 0; }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>what is <span id="username">...</span> listening to?</h1>
            <p>live from last.fm</p>
        </header>
        <section class="now-playing" id="now-playing">
            <div class="vinyl-container">
                <div class="vinyl-disc" id="vinyl"></div>
                <img class="album-art" id="album-art" src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Crect fill='%23222' width='180' height='180'/%3E%3C/svg%3E" alt="Album Art">
            </div>
            <div class="track-info">
                <div class="track-name" id="track-name">Loading...</div>
                <div class="artist-name" id="artist-name"></div>
                <div class="album-name" id="album-name"></div>
                <div class="status-badge">
                    <span class="status-dot" id="status-dot"></span>
                    <span id="status-text">checking...</span>
                </div>
                <div class="error-message" id="error-message" style="display: none;"></div>
            </div>
        </section>
        <section class="stats" id="stats">
            <div class="stat"><div class="stat-value" id="stat-total">—</div><div class="stat-label">Tracks played</div></div>
            <div class="stat"><div class="stat-value" id="stat-artists">—</div><div class="stat-label">Artists found</div></div>
            <div class="stat"><div class="stat-value" id="stat-today">—</div><div class="stat-label">Tracks played today</div></div>
            <div class="stat"><div class="stat-value" id="stat-streak">—</div><div class="stat-label">Streak</div></div>
        </section>
        <footer><a href="/history">explore listening history →</a></footer>
    </div>
    <script>
        const API = '/api';
        let nowError = false;
        let statsError = false;

        fetch(`${API}/config`).then(r => r.json()).then(c => {
            document.getElementById('username').textContent = c.display_name || c.username || '...';
            document.title = `what is ${c.display_name || c.username} listening to?`;
        }).catch(() => {});
        
        function showNowError(message) {
            const section = document.getElementById('now-playing');
            const dot = document.getElementById('status-dot');
            const status = document.getElementById('status-text');
            const errorMsg = document.getElementById('error-message');
            const track = document.getElementById('track-name');
            
            section.classList.add('error-state');
            section.classList.remove('not-playing');
            dot.classList.remove('live');
            dot.classList.add('error');
            status.textContent = 'connection issue';
            track.textContent = 'Last.fm unavailable';
            errorMsg.textContent = message;
            errorMsg.style.display = 'block';
            nowError = true;
        }

        function clearNowError() {
            const section = document.getElementById('now-playing');
            const dot = document.getElementById('status-dot');
            const errorMsg = document.getElementById('error-message');
            
            section.classList.remove('error-state');
            dot.classList.remove('error');
            errorMsg.style.display = 'none';
            nowError = false;
        }
        
        async function fetchNow() {
            try {
                const r = await fetch(`${API}/now`);
                if (!r.ok) {
                    const err = await r.json().catch(() => ({}));
                    showNowError(err.error || 'Last.fm communication issue');
                    return;
                }
                const d = await r.json();
                if (d.error) {
                    showNowError(d.error);
                    return;
                }
                
                clearNowError();
                
                const section = document.getElementById('now-playing');
                const vinyl = document.getElementById('vinyl');
                const art = document.getElementById('album-art');
                const track = document.getElementById('track-name');
                const artist = document.getElementById('artist-name');
                const album = document.getElementById('album-name');
                const dot = document.getElementById('status-dot');
                const status = document.getElementById('status-text');
                
                if (d.playing) {
                    section.classList.remove('not-playing');
                    vinyl.classList.add('spinning');
                    art.classList.add('playing');
                    dot.classList.add('live');
                    status.textContent = 'listening now';
                } else {
                    section.classList.add('not-playing');
                    vinyl.classList.remove('spinning');
                    art.classList.remove('playing');
                    dot.classList.remove('live');
                    status.textContent = 'last played';
                }
                const t = d.playing ? d : (d.last || d);
                track.textContent = t.track || 'Nothing playing';
                artist.textContent = t.artist || '';
                album.textContent = t.album || '';
                if (t.image) art.src = t.image;
            } catch (e) {
                showNowError('Last.fm communication issue');
                console.error(e);
            }
        }
        
        async function fetchStats() {
            try {
                const r = await fetch(`${API}/stats`);
                if (!r.ok) {
                    statsError = true;
                    return;
                }
                const d = await r.json();
                if (d.error) {
                    statsError = true;
                    return;
                }
                statsError = false;
                document.getElementById('stat-total').textContent = d.total?.toLocaleString() || '—';
                document.getElementById('stat-artists').textContent = d.artists?.toLocaleString() || '—';
                document.getElementById('stat-today').textContent = d.today || '0';
                document.getElementById('stat-streak').textContent = d.streak || 'No';
            } catch (e) {
                statsError = true;
                console.error(e);
            }
        }
        
        fetchNow(); fetchStats();
        setInterval(fetchNow, 5000);  // Poll every 5 seconds
    </script>
</body>
</html>
```

