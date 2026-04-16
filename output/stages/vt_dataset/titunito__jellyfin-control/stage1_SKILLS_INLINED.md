---
name: jellyfin-control
description: Control Jellyfin media server and TV. Search content, resume playback, manage sessions, control TV power and apps. Supports Home Assistant and direct WebOS backends. One command to turn on TV, launch Jellyfin, and play content.
metadata: {"version": "1.3.0", "author": "Titunito", "openclaw": {"emoji": "🎬", "requires": {"env": ["JF_URL", "JF_API_KEY"]}, "optionalEnv": ["JF_USER", "JF_PASS", "JF_USER_ID", "TV_BACKEND", "TV_PLATFORM", "HA_URL", "HA_TOKEN", "HA_TV_ENTITY", "TV_IP", "TV_MAC", "TV_CLIENT_KEY", "ADB_DEVICE", "TV_JELLYFIN_APP", "TV_BOOT_DELAY", "TV_APP_DELAY"], "tags": ["media", "streaming", "tv", "smart-home", "jellyfin", "webos", "androidtv", "home-assistant"]}}
---

# Jellyfin Control

A robust skill to control Jellyfin playback and TV power via CLI.

## Features

- **🎯 One-Command Play:** `tv play "Breaking Bad"` — turns on TV, launches Jellyfin, finds the next episode, and plays it.
- **Smart Resume:** Automatically finds the next unplayed episode for series.
- **Resume Position:** Resumes Movies/Episodes exactly where left off (with `Seek` fallback for LG WebOS/Tizen).
- **Device Discovery:** Auto-detects controllable sessions (TVs, Phones, Web).
- **Remote Control:** Full playback control (play, pause, stop, next, prev, volume, mute).
- **TV Power & Apps:** Turn TV on/off, launch apps — works with or without Home Assistant.
- **Two TV Backends:** Home Assistant integration or direct WebOS (LG TVs, no HA needed).
- **Android TV Support:** Direct ADB backend for Chromecast w/ Google TV, Nvidia Shield, Fire TV, Mi Box — no HA needed.
- **Three connection modes:** Home Assistant (any TV), direct WebOS (LG), direct ADB (Android TV/Fire TV).

## Quick Start

### Minimal setup (Jellyfin only, no TV control)

```json
{
  "skills": {
    "entries": {
      "jellyfin-control": {
        "env": {
          "JF_URL": "http://YOUR_IP:8096",
          "JF_API_KEY": "your-api-key-here",
          "JF_USER": "your-username"
        }
      }
    }
  }
}
```

### With Home Assistant (recommended for TV control)

```json
{
  "skills": {
    "entries": {
      "jellyfin-control": {
        "env": {
          "JF_URL": "http://192.168.1.50:8096",
          "JF_API_KEY": "your-jellyfin-api-key",
          "JF_USER": "victor",
          "HA_URL": "http://192.168.1.138:8123",
          "HA_TOKEN": "your-ha-long-lived-token",
          "HA_TV_ENTITY": "media_player.lg_webos_tv_oled48c34la",
          "TV_MAC": "AA:BB:CC:DD:EE:FF"
        }
      }
    }
  }
}
```

### Direct WebOS (LG TV, no Home Assistant needed)

```json
{
  "skills": {
    "entries": {
      "jellyfin-control": {
        "env": {
          "JF_URL": "http://192.168.1.50:8096",
          "JF_API_KEY": "your-jellyfin-api-key",
          "JF_USER": "victor",
          "TV_IP": "192.168.1.100",
          "TV_MAC": "AA:BB:CC:DD:EE:FF"
        }
      }
    }
  }
}
```

> **First time with WebOS direct:** The TV will show a pairing prompt. Accept it and save the `TV_CLIENT_KEY` the skill prints — add it to your env to skip the prompt next time.

### Direct ADB (Android TV / Fire TV / Chromecast with Google TV, no HA needed)

```json
{
  "skills": {
    "entries": {
      "jellyfin-control": {
        "env": {
          "JF_URL": "http://192.168.1.50:8096",
          "JF_API_KEY": "your-jellyfin-api-key",
          "JF_USER": "victor",
          "ADB_DEVICE": "192.168.1.100:5555",
          "TV_MAC": "AA:BB:CC:DD:EE:FF"
        }
      }
    }
  }
}
```

> **First time with ADB:** Enable Developer Options on your TV (Settings → About → tap Build Number 7 times), then enable Network/USB debugging. First connection will show "Allow debugging?" on the TV — accept it. Requires `adb` installed on the OpenClaw host (`sudo apt install adb`).

## Environment Variables

### Jellyfin (required)

| Variable      | Required | Description                                                       |
| ------------- | -------- | ----------------------------------------------------------------- |
| `JF_URL`      | **Yes**  | Base URL of your Jellyfin server, e.g. `http://192.168.1.50:8096` |
| `JF_API_KEY`  | **Yes**  | API key from Jellyfin Dashboard → Advanced → API Keys             |
| `JF_USER`     | No       | Username — used to resolve user ID for user-specific endpoints    |
| `JF_USER_ID`  | No       | User ID directly — avoids needing to call `/Users`                |
| `JF_PASS`     | No       | Password — only if authenticating by user session                 |

### TV Control (optional — choose one backend)

| Variable           | Backend   | Description                                                           |
| ------------------ | --------- | --------------------------------------------------------------------- |
| `TV_BACKEND`       | All       | Force backend: `homeassistant`, `webos`, `androidtv`, or `auto`       |
| `TV_PLATFORM`      | HA        | Force platform: `webos` or `androidtv` (auto-detected from entity)    |
| `HA_URL`           | HA        | Home Assistant URL, e.g. `http://192.168.1.138:8123`                  |
| `HA_TOKEN`         | HA        | HA long-lived access token (Profile → Long-Lived Access Tokens)       |
| `HA_TV_ENTITY`     | HA        | Entity ID of your TV, e.g. `media_player.lg_webos_tv_oled48c34la`     |
| `TV_IP`            | WebOS     | LG TV IP address for direct WebOS SSAP connection                     |
| `TV_CLIENT_KEY`    | WebOS     | Pairing key (printed on first connection — save it!)                  |
| `ADB_DEVICE`       | AndroidTV | TV address for ADB, e.g. `192.168.1.100:5555`                        |
| `TV_MAC`           | All       | TV MAC address for Wake-on-LAN (needed to turn on TV)                 |
| `TV_JELLYFIN_APP`  | All       | Override Jellyfin app ID (auto: `org.jellyfin.webos` / `org.jellyfin.androidtv`) |
| `TV_BOOT_DELAY`    | All       | Seconds to wait after TV wake (default: 10)                           |
| `TV_APP_DELAY`     | All       | Seconds to wait after launching Jellyfin (default: 8)                 |

**Auto-detection:** If `TV_BACKEND` is `auto` (default):
1. `HA_URL` + `HA_TOKEN` + `HA_TV_ENTITY` set → Home Assistant backend
2. `ADB_DEVICE` set → direct ADB (Android TV)
3. `TV_IP` set → direct WebOS (LG)
4. Nothing set → TV commands disabled, Jellyfin-only mode

## Usage

### 🎯 One-Command Play (the magic)

Turn on TV → launch Jellyfin → find next episode → play it. All in one command:

```bash
node skills/jellyfin-control/cli.js tv play "Breaking Bad"
node skills/jellyfin-control/cli.js tv play "The Matrix"
```

The skill validates the content exists BEFORE turning on the TV (fail fast).

### Resume / Play Smart

If TV and Jellyfin are already running:

```bash
node skills/jellyfin-control/cli.js resume "Breaking Bad"
node skills/jellyfin-control/cli.js resume "Matrix" --device "Chromecast"
```

### TV Control

```bash
node skills/jellyfin-control/cli.js tv on           # Turn on (Wake-on-LAN)
node skills/jellyfin-control/cli.js tv off          # Turn off
node skills/jellyfin-control/cli.js tv launch       # Launch Jellyfin app
node skills/jellyfin-control/cli.js tv launch com.webos.app.hdmi1  # Launch specific app
node skills/jellyfin-control/cli.js tv apps         # List installed apps
```

### Remote Control

```bash
node skills/jellyfin-control/cli.js control pause
node skills/jellyfin-control/cli.js control play
node skills/jellyfin-control/cli.js control next
node skills/jellyfin-control/cli.js control vol 50
```

### Search Content

```bash
node skills/jellyfin-control/cli.js search "Star Wars"
```

### Library Stats & Scan

```bash
node skills/jellyfin-control/cli.js stats
node skills/jellyfin-control/cli.js scan            # requires admin API key
```

### User History (requires admin API key)

```bash
node skills/jellyfin-control/cli.js history
node skills/jellyfin-control/cli.js history jorge --days 7
```

## Choosing a TV Backend

| Feature             | Home Assistant        | Direct WebOS            | Direct ADB (Android TV)     | No Backend     |
| ------------------- | --------------------- | ----------------------- | --------------------------- | -------------- |
| TV brands           | Any (via HA)          | LG only                 | Android TV, Fire TV, CCwGTV | —              |
| Turn on (WoL)       | ✅                    | ✅                      | ✅ (WoL or ADB wakeup)     | —              |
| Turn off            | ✅                    | ✅                      | ✅                          | —              |
| Launch apps         | ✅                    | ✅                      | ✅                          | —              |
| List apps           | ✅ (via HA logs)      | ✅ (direct output)      | ✅ (direct output)          | —              |
| Extra dependency    | None                  | `npm install ws`        | `apt install adb`           | None           |
| Setup complexity    | Medium (need HA)      | Low (TV IP + MAC)       | Low (enable ADB on TV)      | None           |
| Jellyfin playback   | ✅                    | ✅                      | ✅                          | ✅             |

**Recommendation:**
- Already have Home Assistant? → Use HA backend (most versatile, any TV brand)
- LG WebOS TV, no HA? → Use direct WebOS backend
- Android TV / Fire TV / Chromecast with Google TV, no HA? → Use direct ADB backend
- No smart TV control needed? → Skip TV config, `resume` works if Jellyfin app is already open

## Security Notes

- **API keys only in `openclaw.json` env** — never in workspace files, `.env` files, or markdown docs.
- **HA tokens** are long-lived and powerful. Create a dedicated HA user with limited permissions if possible.
- **TV_CLIENT_KEY** (WebOS) is sensitive — it allows full control of your TV. Treat it like a password.
- **ADB access** grants full control of your Android TV. Ensure your network is secured — anyone on the same network could connect via ADB if debugging is enabled.
- **Admin operations** (`history`, `scan`) require an admin-level Jellyfin API key and will fail gracefully with 403 if permissions are insufficient.

## Architecture

- `lib/jellyfin.js` — Jellyfin REST API (auth, search, sessions, playback control)
- `lib/tv.js` — TV control abstraction (HA backend, WebOS backend, Wake-on-LAN)
- `cli.js` — User-friendly CLI with all commands

## Workflow: Agent says "Play Star Trek on TV"

```
Agent → cli.js tv play "Star Trek"
         │
         ├── 1. Search Jellyfin for "Star Trek" (fail fast)
         ├── 2. Find next unplayed episode
         ├── 3. Wake-on-LAN → TV turns on
         ├── 4. Wait 10s for boot
         ├── 5. Launch Jellyfin app (HA or WebOS)
         ├── 6. Wait 8s for session registration
         ├── 7. Find Jellyfin session (retry 3x)
         └── 8. Play episode on session
```

## [Additional Markdown]

### README.md

# 🎬 Jellyfin Control for OpenClaw

Control your Jellyfin media server and TV with natural language through your AI assistant.

> *"Hey Francis, play Breaking Bad on the TV"*
> → TV turns on → Jellyfin launches → Next episode plays. Automatically.

## What's New in v1.2

- **📺 TV Control** — Turn on/off your TV, launch apps, all from the CLI
- **🎯 One-command play** — `tv play "Breaking Bad"` does everything: wake TV → launch Jellyfin → find episode → play
- **Two backends** — Home Assistant (any TV brand) or direct WebOS (LG TVs, no HA needed)
- **Wake-on-LAN** — Built-in, zero dependencies
- **Fail-fast** — Content is validated before the TV turns on

## Install

```bash
# In your OpenClaw skills directory
cd skills/jellyfin-control
npm install

# If using direct WebOS backend (LG TV without HA):
npm install ws

# If using direct ADB backend (Android TV / Fire TV):
sudo apt install adb    # Debian/Ubuntu
# or: brew install android-platform-tools   # macOS
```

## Setup

### 1. Jellyfin API Key

1. Open Jellyfin Dashboard → Advanced → API Keys
2. Create a new key (name it "OpenClaw")
3. Copy the key

### 2. Configure openclaw.json

**Minimal (Jellyfin only):**
```json
{
  "skills": {
    "entries": {
      "jellyfin-control": {
        "env": {
          "JF_URL": "http://YOUR_JELLYFIN_IP:8096",
          "JF_API_KEY": "your-api-key",
          "JF_USER": "your-username"
        }
      }
    }
  }
}
```

**With Home Assistant:**
```json
{
  "env": {
    "JF_URL": "http://192.168.1.50:8096",
    "JF_API_KEY": "your-jellyfin-api-key",
    "JF_USER": "victor",
    "HA_URL": "http://192.168.1.138:8123",
    "HA_TOKEN": "your-ha-long-lived-access-token",
    "HA_TV_ENTITY": "media_player.lg_webos_tv_oled48c34la",
    "TV_MAC": "AA:BB:CC:DD:EE:FF"
  }
}
```

**Direct WebOS (LG TV, no HA):**
```json
{
  "env": {
    "JF_URL": "http://192.168.1.50:8096",
    "JF_API_KEY": "your-jellyfin-api-key",
    "JF_USER": "victor",
    "TV_IP": "192.168.1.100",
    "TV_MAC": "AA:BB:CC:DD:EE:FF"
  }
}
```

**Direct ADB (Android TV / Fire TV / Chromecast with Google TV, no HA):**
```json
{
  "env": {
    "JF_URL": "http://192.168.1.50:8096",
    "JF_API_KEY": "your-jellyfin-api-key",
    "JF_USER": "victor",
    "ADB_DEVICE": "192.168.1.100:5555",
    "TV_MAC": "AA:BB:CC:DD:EE:FF"
  }
}
```

### 3. Finding your TV MAC address

- **Home Assistant:** Settings → Devices → Your TV → look for MAC in network info
- **Router admin:** Check DHCP leases for your TV's IP
- **TV Settings:** Network → WiFi/Ethernet → Advanced → MAC Address

### 4. Enabling ADB on Android TV (direct ADB backend only)

1. Go to **Settings → About** on your Android TV
2. Tap **Build Number** 7 times to enable Developer Options
3. Go back to **Settings → Developer Options**
4. Enable **Network debugging** (or USB debugging)
5. Note the IP address shown (or find it in Settings → Network)
6. Set `ADB_DEVICE` to `YOUR_TV_IP:5555`
7. First time you connect, the TV will show "Allow USB debugging?" — accept it

### 5. First-time WebOS pairing (direct WebOS backend only)

```bash
# Make sure TV is ON, then run:
node skills/jellyfin-control/cli.js tv apps

# TV will show "Allow connection?" prompt — accept it
# The skill prints a TV_CLIENT_KEY — add it to your env config
```

## Usage Examples

```bash
# The dream command — everything automated
node cli.js tv play "Star Trek"

# TV is already on with Jellyfin open
node cli.js resume "Breaking Bad"
node cli.js resume "Matrix" --device "Chromecast"

# TV control
node cli.js tv on
node cli.js tv off
node cli.js tv launch                    # Launch Jellyfin
node cli.js tv launch com.webos.app.netflix  # Launch Netflix
node cli.js tv apps                      # List installed apps

# Playback control
node cli.js control pause
node cli.js control play
node cli.js control vol 40

# Library
node cli.js search "Star Wars"
node cli.js stats
node cli.js scan
```

## How it works

```
"Play Star Trek on the TV"
        │
        ▼
  ┌─ Search Jellyfin ─── Found: Star Trek: SNW S2E05
  │
  ├─ Wake-on-LAN ──────── TV powers on
  │   └─ wait 10s
  │
  ├─ Launch App ────────── Jellyfin starts on TV
  │   ├─ (HA/WebOS)    POST webostv/command → system.launcher/launch
  │   ├─ (HA/Android)  POST androidtv/adb_command → monkey launch
  │   ├─ (WebOS direct) SSAP ws://TV:3000 → system.launcher/launch
  │   └─ (ADB direct)  adb shell monkey -p org.jellyfin.androidtv
  │   └─ wait 8s
  │
  └─ Play on Session ──── Episode starts, resumes where you left off
      └─ POST /Sessions/{id}/Playing
```

## Security

- Store all credentials in `openclaw.json` env config only
- Never commit API keys, tokens, or passwords to files
- Create a dedicated HA user with limited permissions for the token
- Admin commands (`scan`, `history`) fail gracefully if permissions are insufficient
- `TV_CLIENT_KEY` grants full TV control — treat it as sensitive

## Changelog

### v1.3.0
- Added Android TV / Fire TV / Chromecast with Google TV support via direct ADB backend
- Home Assistant backend now auto-detects WebOS vs Android TV entities (`TV_PLATFORM`)
- Auto-detection of Jellyfin app ID per platform (`org.jellyfin.webos` vs `org.jellyfin.androidtv`)
- Three connection modes: Home Assistant (any TV), direct WebOS (LG), direct ADB (Android TV)
- ADB backend uses system `adb` — no npm packages needed

### v1.2.0
- Added TV control module with Home Assistant and direct WebOS backends
- Added `tv play` composite command for full automation (wake → launch → play)
- Added `tv on`, `tv off`, `tv launch`, `tv apps` commands
- Built-in Wake-on-LAN (zero dependencies)
- Session detection retry (3 attempts) for `tv play`
- Content validation before TV startup (fail fast)
- `ws` package as optional dependency (only for WebOS direct)

### v1.1.0
- Security fixes: all env vars declared in SKILL.md metadata
- Removed hardcoded credentials and SECRETOS.md references
- `/Users/Me` preferred over `/Users` (no admin needed)
- Admin requirement warnings for `history` and `scan`

### v1.0.0
- Initial release: search, resume, remote control, stats, scan, history


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "titunito",
  "slug": "jellyfin-control",
  "displayName": "Jellyfin Control",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771229021559,
    "commit": "https://github.com/openclaw/skills/commit/d8085a951350ded07a56c6e705ffc43a758d5526"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770897090798,
      "commit": "https://github.com/openclaw/skills/commit/37077ae97830776d1333fa7c38ac23681b8aa7a0"
    }
  ]
}
```

### cli.js

```javascript
#!/usr/bin/env node
const yargs = require('yargs/yargs');
const { hideBin } = require('yargs/helpers');
const jf = require('./lib/jellyfin');
const tv = require('./lib/tv');

yargs(hideBin(process.argv))
    // ── Resume / Smart Play ─────────────────────────────────────────────────
    .command('resume [query]', 'Resume or play next episode of a series', (yargs) => {
        yargs.positional('query', { describe: 'Series or Movie name', type: 'string' });
        yargs.option('device', { alias: 'd', describe: 'Target device name (e.g. "TV", "Chromecast")', type: 'string' });
    }, async (argv) => {
        if (!argv.query) {
            console.error('Please provide a series or movie name.');
            return;
        }

        console.log(`🔍 Searching for "${argv.query}"...`);
        const items = await jf.searchItem(argv.query);
        
        if (!items || items.length === 0) {
            console.log('❌ No results found.');
            return;
        }

        const target = items[0];
        console.log(`✅ Found: ${target.Name} (${target.ProductionYear || '?'}) [${target.Type}]`);

        let itemToPlay = target;

        if (target.Type === 'Series') {
            console.log('📺 It is a Series. Finding next episode...');
            const nextEp = await jf.getNextEpisode(target.Id);
            if (nextEp) {
                itemToPlay = nextEp;
                const progress = nextEp.UserData.PlaybackPositionTicks 
                    ? `Resuming at ${Math.floor(nextEp.UserData.PlaybackPositionTicks / 600000000)}m` 
                    : 'Starting from beginning';
                
                console.log(`▶️  Next Up: ${nextEp.SeriesName} - S${nextEp.ParentIndexNumber}E${nextEp.IndexNumber} - ${nextEp.Name}`);
                console.log(`   ${progress}`);
            } else {
                console.log('🎉 No unplayed episodes found!');
                return;
            }
        } else if (target.UserData && target.UserData.PlaybackPositionTicks > 0) {
             console.log(`⏯️ Resuming movie at ${Math.floor(target.UserData.PlaybackPositionTicks / 600000000)}m`);
        }

        console.log('📡 Scanning for active players...');
        const session = await jf.findSession(argv.device);
        
        if (!session) {
            console.log('❌ No controllable players found. Is the TV/App on?');
            return;
        }

        console.log(`📱 Target: ${session.DeviceName} (${session.Client})`);

        const startTicks = itemToPlay.UserData ? itemToPlay.UserData.PlaybackPositionTicks : 0;
        await jf.playItem(session.Id, itemToPlay.Id, startTicks);
        console.log('🚀 Command sent!');
    })

    // ── Search ──────────────────────────────────────────────────────────────
    .command('search [query]', 'Search content', (yargs) => {
        yargs.positional('query', { type: 'string' });
    }, async (argv) => {
        const items = await jf.searchItem(argv.query, 'Series,Movie,Episode');
        items.forEach(i => console.log(`- [${i.Type}] ${i.Name} (ID: ${i.Id})`));
    })

    // ── Remote Control ──────────────────────────────────────────────────────
    .command('control <action> [value]', 'Remote control (pause, play, stop, next, mute, vol <0-100>)', (yargs) => {
        yargs.positional('action', { describe: 'Action to perform', type: 'string', choices: ['play', 'pause', 'stop', 'next', 'prev', 'mute', 'unmute', 'volup', 'voldown', 'vol'] });
        yargs.positional('value', { describe: 'Value for volume (0-100)', type: 'number' });
        yargs.option('device', { alias: 'd', describe: 'Target device name', type: 'string' });
    }, async (argv) => {
        console.log('📡 Scanning for active players...');
        const session = await jf.findSession(argv.device);
        
        if (!session) {
            console.log('❌ No controllable players found.');
            return;
        }

        console.log(`📱 Target: ${session.DeviceName} -> Action: ${argv.action}`);
        await jf.controlSession(session.Id, argv.action, argv.value);
        console.log('🚀 Command sent!');
    })

    // ── TV Control ──────────────────────────────────────────────────────────
    .command('tv <action> [query]', 'TV power and app control', (yargs) => {
        yargs.positional('action', {
            describe: 'TV action',
            type: 'string',
            choices: ['on', 'off', 'launch', 'apps', 'play']
        });
        yargs.positional('query', {
            describe: 'For "play": series/movie name. For "launch": app ID (default: Jellyfin)',
            type: 'string'
        });
        yargs.option('device', { alias: 'd', describe: 'Target device for playback', type: 'string' });
        yargs.option('app', { describe: 'App ID to launch (default: org.jellyfin.webos)', type: 'string' });
    }, async (argv) => {
        const backend = tv.getBackend();
        console.log(`📺 TV Backend: ${backend}`);

        switch (argv.action) {
            case 'on':
                await tv.turnOn();
                break;

            case 'off':
                await tv.turnOff();
                break;

            case 'launch':
                await tv.launchApp(argv.query || argv.app);
                break;

            case 'apps':
                await tv.listApps();
                break;

            case 'play': {
                // ── Full automation: ON → Launch Jellyfin → Play content ──
                if (!argv.query) {
                    console.error('Usage: node cli.js tv play "Breaking Bad"');
                    console.error('This will turn on TV, launch Jellyfin, and play the content.');
                    return;
                }

                // Step 1: Prepare — find the content first (fail fast before turning on TV)
                console.log(`\n🔍 Pre-check: Searching for "${argv.query}"...`);
                const items = await jf.searchItem(argv.query);
                if (!items || items.length === 0) {
                    console.log('❌ No results found. Aborting — TV stays off.');
                    return;
                }

                const target = items[0];
                console.log(`✅ Found: ${target.Name} (${target.ProductionYear || '?'}) [${target.Type}]`);

                let itemToPlay = target;
                let startTicks = 0;

                if (target.Type === 'Series') {
                    const nextEp = await jf.getNextEpisode(target.Id);
                    if (nextEp) {
                        itemToPlay = nextEp;
                        startTicks = nextEp.UserData ? nextEp.UserData.PlaybackPositionTicks || 0 : 0;
                        console.log(`▶️  Will play: ${nextEp.SeriesName} - S${nextEp.ParentIndexNumber}E${nextEp.IndexNumber} - ${nextEp.Name}`);
                    } else {
                        console.log('🎉 No unplayed episodes. Nothing to play.');
                        return;
                    }
                } else {
                    startTicks = target.UserData ? target.UserData.PlaybackPositionTicks || 0 : 0;
                }

                // Step 2: Wake TV and launch Jellyfin
                console.log('\n--- TV Startup Sequence ---');
                await tv.wakeAndLaunch();

                // Step 3: Find session and play
                console.log('\n--- Playback ---');
                console.log('📡 Scanning for Jellyfin sessions...');

                // Retry session detection (TV may need a moment)
                let session = null;
                for (let attempt = 1; attempt <= 3; attempt++) {
                    session = await jf.findSession(argv.device);
                    if (session) break;
                    if (attempt < 3) {
                        console.log(`⏳ No session yet, retrying in 5s... (${attempt}/3)`);
                        await tv.sleep(5);
                    }
                }

                if (!session) {
                    console.log('❌ No controllable Jellyfin session found after TV startup.');
                    console.log('   The TV may need more time, or the Jellyfin app didn\'t start properly.');
                    console.log('   Try: node cli.js resume "' + argv.query + '"');
                    return;
                }

                console.log(`📱 Target: ${session.DeviceName} (${session.Client})`);
                await jf.playItem(session.Id, itemToPlay.Id, startTicks);
                console.log('🚀 Playing! Enjoy! 🍿');
                break;
            }
        }
    })

    // ── History ──────────────────────────────────────────────────────────────
    .command('history [user]', 'Get user activity history', (yargs) => {
        yargs.positional('user', { describe: 'Username to check', type: 'string' });
        yargs.option('days', { alias: 'd', describe: 'Days lookback', type: 'number', default: 7 });
    }, async (argv) => {
        const history = await jf.getUserHistory(argv.user, argv.days);
        if (!history || history.length === 0) {
            console.log(`📭 No activity found for ${argv.user || 'current user'} in the last ${argv.days} days.`);
            return;
        }

        console.log(`📜 Activity Log (${argv.days} days):\n`);
        history.forEach(e => {
            console.log(`[${e.shortDate}] ${e.name}`);
        });
    })

    // ── Stats ───────────────────────────────────────────────────────────────
    .command('stats', 'Show library statistics', () => {}, async (argv) => {
        const stats = await jf.getStats();
        console.log('📊 Jellyfin Library Stats:\n');
        console.log(`🎬 Movies:   ${stats.movies}`);
        console.log(`📺 Series:   ${stats.series}`);
        console.log(`🎞️ Episodes: ${stats.episodes}`);
        console.log(`🎵 Songs:    ${stats.songs}`);
    })

    // ── Scan ────────────────────────────────────────────────────────────────
    .command('scan', 'Trigger library scan', () => {}, async (argv) => {
        await jf.refreshLibrary();
        console.log('🔄 Library scan started!');
    })

    .demandCommand(1)
    .parse();
```

### jellyfin.js

```javascript
const axios = require('axios');

// Configuration — all variables declared in SKILL.md metadata
// Required: JF_URL, JF_API_KEY
// Optional: JF_USER, JF_USER_ID, JF_PASS
const CONFIG = {
    url: process.env.JF_URL || 'http://localhost:8096',
    apiKey: process.env.JF_API_KEY,
    user: process.env.JF_USER,           // Optional: username for user-specific features
    pass: process.env.JF_PASS,           // Optional: only if using user session auth
    userId: process.env.JF_USER_ID || null, // Optional: set directly to avoid /Users call
    deviceName: 'OpenClaw',
    deviceId: 'openclaw-skill-001',
    clientVersion: '1.3.0'
};

if (!CONFIG.apiKey && !CONFIG.pass) {
    console.error('Error: JF_API_KEY is required. Set it in openclaw.json under skills.entries.jellyfin-control.env');
    process.exit(1);
}

// Axios instance
const api = axios.create({
    baseURL: CONFIG.url,
    headers: {
        'X-Emby-Token': CONFIG.apiKey, // Default to API Key
        'X-Emby-Authorization': `MediaBrowser Client="${CONFIG.deviceName}", Device="${CONFIG.deviceName}", DeviceId="${CONFIG.deviceId}", Version="${CONFIG.clientVersion}"`,
        'Content-Type': 'application/json'
    }
});

const handleErr = (context, err) => {
    if (err.response) {
        console.error(`❌ [${context}] Error ${err.response.status}: ${err.response.statusText}`);
        if (err.response.data) console.error('Details:', JSON.stringify(err.response.data));
    } else {
        console.error(`❌ [${context}] Error: ${err.message}`);
    }
    process.exit(1);
};

// 0. Login (Upgrade to User Session)
let sessionToken = null;
async function login() {
    if (sessionToken) return sessionToken;
    if (!CONFIG.user || !CONFIG.pass) return CONFIG.apiKey;

    try {
        const res = await api.post('/Users/AuthenticateByName', {
            Username: CONFIG.user,
            Pw: CONFIG.pass
        });
        
        sessionToken = res.data.AccessToken;
        CONFIG.userId = res.data.User.Id;
        api.defaults.headers['X-Emby-Token'] = sessionToken; // Upgrade headers
        // console.log('🔑 Logged in via User/Pass');
        return sessionToken;
    } catch (e) {
        // console.warn('⚠️ Login failed, staying with API Key.');
        return CONFIG.apiKey;
    }
}

// 1. Get User ID — prefers JF_USER_ID env > /Users/Me > /Users (admin fallback)
async function getUserId(targetUsername) {
    // Ensure we have max privileges if password is available
    await login();

    // If searching for a DIFFERENT user (admin operation)
    if (targetUsername && targetUsername.toLowerCase() !== (CONFIG.user || '').toLowerCase()) {
        try {
            const res = await api.get('/Users');
            const u = res.data.find(u => u.Name.toLowerCase() === targetUsername.toLowerCase());
            if (u) return u.Id;
            console.error(`❌ User '${targetUsername}' not found. Note: listing users requires admin privileges.`);
            process.exit(1);
        } catch (e) {
            console.error('❌ Cannot list users — this requires admin privileges (admin API key or JF_PASS for an admin user).');
            process.exit(1);
        }
    }

    // Default: Current User — try without admin privileges first
    if (CONFIG.userId) return CONFIG.userId;

    // Prefer /Users/Me (works with any API key, no admin needed)
    try {
        const me = await api.get('/Users/Me');
        if (me.data && me.data.Id) {
            CONFIG.userId = me.data.Id;
            return me.data.Id;
        }
    } catch (e) {}

    // Fallback: search by username in /Users (needs admin)
    if (CONFIG.user) {
        try {
            const res = await api.get('/Users');
            const u = res.data.find(u => u.Name.toLowerCase() === CONFIG.user.toLowerCase());
            if (u) {
                CONFIG.userId = u.Id;
                return u.Id;
            }
        } catch (e) {}
    }

    console.error('❌ Could not determine User ID. Set JF_USER_ID in your openclaw.json to avoid this.');
    process.exit(1);
}

// 2. Search Item
async function searchItem(query, type = 'Series,Movie') {
    try {
        const userId = await getUserId();
        const res = await api.get('/Items', {
            params: {
                SearchTerm: query,
                IncludeItemTypes: type,
                Recursive: true,
                UserId: userId,
                Limit: 5
            }
        });
        return res.data.Items;
    } catch (e) { handleErr('searchItem', e); }
}

// 3. Get Next Episode
async function getNextEpisode(seriesId) {
    const userId = await getUserId();
    
    try {
        const nextUp = await api.get('/Shows/NextUp', {
            params: { SeriesId: seriesId, UserId: userId, Limit: 1 }
        });
        if (nextUp.data.Items.length > 0) return nextUp.data.Items[0];
    } catch (e) {}

    try {
        const unplayed = await api.get('/Items', {
            params: {
                ParentId: seriesId,
                Recursive: true,
                IncludeItemTypes: 'Episode',
                SortBy: 'SortName',
                SortOrder: 'Ascending',
                Filters: 'IsUnplayed',
                Limit: 1,
                UserId: userId
            }
        });
        if (unplayed.data.Items.length > 0) return unplayed.data.Items[0];
    } catch (e) { handleErr('getNextEpisode', e); }

    // Fallback: Last episode (Rewatch)
    try {
        const lastEp = await api.get('/Items', {
            params: {
                ParentId: seriesId,
                Recursive: true,
                IncludeItemTypes: 'Episode',
                SortBy: 'SortName', 
                SortOrder: 'Descending',
                Limit: 1,
                UserId: userId
            }
        });
        if (lastEp.data.Items.length > 0) return lastEp.data.Items[0];
    } catch (e) {}

    return null;
}

// 4. Find Session
async function findSession(targetDeviceName) {
    await login();
    try {
        const res = await api.get('/Sessions');
        const sessions = res.data;
        const controllable = sessions.filter(s => s.SupportsRemoteControl);

        if (controllable.length === 0) return null;

        if (targetDeviceName) {
            const match = controllable.find(s => 
                (s.DeviceName && s.DeviceName.toLowerCase().includes(targetDeviceName.toLowerCase())) ||
                (s.Client && s.Client.toLowerCase().includes(targetDeviceName.toLowerCase()))
            );
            return match || null;
        }

        return controllable.sort((a, b) => new Date(b.LastActivityDate) - new Date(a.LastActivityDate))[0];
    } catch (e) { handleErr('findSession', e); }
}

// 5. Play Item
async function playItem(sessionId, itemId, startTicks = 0) {
    await login();
    try {
        await api.post(`/Sessions/${sessionId}/Playing`, null, {
            params: {
                ItemIds: itemId,
                PlayCommand: 'PlayNow',
                StartPositionTicks: startTicks
            }
        });

        if (startTicks > 0) {
            await new Promise(r => setTimeout(r, 2000));
            await api.post(`/Sessions/${sessionId}/Playing/Seek`, null, {
                params: { SeekPositionTicks: startTicks }
            });
            console.log(`⏱️ Enforced seek to ${Math.floor(startTicks/10000000)}s`);
        }
        return true;
    } catch (e) { handleErr('playItem', e); }
}

// 6. Control Session
async function controlSession(sessionId, action, value) {
    await login();
    try {
        let endpoint = `/Sessions/${sessionId}/Playing`;
        let command = '';
        let params = {};

        switch (action.toLowerCase()) {
            case 'play':
            case 'unpause': command = 'Unpause'; break;
            case 'pause': command = 'Pause'; break;
            case 'playpause': command = 'PlayPause'; break;
            case 'stop': command = 'Stop'; break;
            case 'next': command = 'NextTrack'; break;
            case 'prev': command = 'PreviousTrack'; break;
            case 'mute': endpoint = `/Sessions/${sessionId}/Command`; command = 'Mute'; break;
            case 'unmute': endpoint = `/Sessions/${sessionId}/Command`; command = 'Unmute'; break;
            case 'volup': endpoint = `/Sessions/${sessionId}/Command`; command = 'VolumeUp'; break;
            case 'voldown': endpoint = `/Sessions/${sessionId}/Command`; command = 'VolumeDown'; break;
            case 'vol':
            case 'volume':
                endpoint = `/Sessions/${sessionId}/Command`;
                command = 'SetVolume';
                params = { Arguments: value };
                break;
            default: throw new Error(`Unknown action: ${action}`);
        }

        endpoint += `/${command}`;
        await api.post(endpoint, params);
        return true;
    } catch (e) { handleErr('controlSession', e); }
}

// 7. Get User History (⚠️ REQUIRES ADMIN PRIVILEGES)
// This endpoint accesses /System/ActivityLog/Entries which is admin-only.
// If using a non-admin API key, this will fail with HTTP 403.
async function getUserHistory(username, days = 7) {
    await login(); 
    
    try {
        const targetUserId = await getUserId(username);
        
        const dateLimit = new Date();
        dateLimit.setDate(dateLimit.getDate() - days);

        const log = await api.get('/System/ActivityLog/Entries', {
            params: {
                MinDate: dateLimit.toISOString(),
                Limit: 100
            }
        });

        // Filter by user ID
        const entries = log.data.Items.filter(e => e.UserId === targetUserId);

        return entries.map(e => ({
            date: e.Date,
            name: e.Name,
            type: e.Type,
            severity: e.Severity,
            shortDate: new Date(e.Date).toLocaleString()
        }));

    } catch (e) {
        if (e.response && e.response.status === 403) {
            console.error('❌ Access denied: the `history` command requires admin privileges.');
            console.error('   Use an admin-level API key or set JF_PASS for an admin user.');
            return [];
        }
        handleErr('getUserHistory', e);
    }
}

// 8. Get Statistics
async function getStats() {
    await login();
    try {
        const counts = await api.get('/Items/Counts');
        return {
            movies: counts.data.MovieCount,
            series: counts.data.SeriesCount,
            episodes: counts.data.EpisodeCount,
            songs: counts.data.SongCount
        };
    } catch (e) { handleErr('getStats', e); }
}

// 9. Refresh Library (⚠️ REQUIRES ADMIN PRIVILEGES)
async function refreshLibrary() {
    await login();
    try {
        await api.post('/Library/Refresh');
        return true;
    } catch (e) {
        if (e.response && e.response.status === 403) {
            console.error('❌ Access denied: the `scan` command requires admin privileges.');
            console.error('   Use an admin-level API key or set JF_PASS for an admin user.');
            return false;
        }
        handleErr('refreshLibrary', e);
    }
}

module.exports = {
    CONFIG,
    searchItem,
    getNextEpisode,
    findSession,
    playItem,
    controlSession,
    getUserHistory,
    getStats,
    refreshLibrary,
    getUserId
};
```

### lib/jellyfin.js

```javascript
const axios = require('axios');

// Configuration
const CONFIG = {
    url: process.env.JF_URL || 'http://localhost:8096',
    apiKey: process.env.JF_API_KEY,
    user: process.env.JF_USER,
    pass: process.env.JF_PASS, // New
    userId: process.env.JF_USER_ID || null,
    deviceName: 'OpenClaw',
    deviceId: 'openclaw-skill-001',
    clientVersion: '1.0.0'
};

if (!CONFIG.apiKey && !CONFIG.pass) {
    console.error('Error: JF_API_KEY or JF_USER+JF_PASS environment variables are required.');
    process.exit(1);
}

// Axios instance
const api = axios.create({
    baseURL: CONFIG.url,
    headers: {
        'X-Emby-Token': CONFIG.apiKey, // Default to API Key
        'X-Emby-Authorization': `MediaBrowser Client="${CONFIG.deviceName}", Device="${CONFIG.deviceName}", DeviceId="${CONFIG.deviceId}", Version="${CONFIG.clientVersion}"`,
        'Content-Type': 'application/json'
    }
});

const handleErr = (context, err) => {
    if (err.response) {
        console.error(`❌ [${context}] Error ${err.response.status}: ${err.response.statusText}`);
        if (err.response.data) console.error('Details:', JSON.stringify(err.response.data));
    } else {
        console.error(`❌ [${context}] Error: ${err.message}`);
    }
    process.exit(1);
};

// 0. Login (Upgrade to User Session)
let sessionToken = null;
async function login() {
    if (sessionToken) return sessionToken;
    if (!CONFIG.user || !CONFIG.pass) return CONFIG.apiKey;

    try {
        const res = await api.post('/Users/AuthenticateByName', {
            Username: CONFIG.user,
            Pw: CONFIG.pass
        });
        
        sessionToken = res.data.AccessToken;
        CONFIG.userId = res.data.User.Id;
        api.defaults.headers['X-Emby-Token'] = sessionToken; // Upgrade headers
        // console.log('🔑 Logged in via User/Pass');
        return sessionToken;
    } catch (e) {
        // console.warn('⚠️ Login failed, staying with API Key.');
        return CONFIG.apiKey;
    }
}

// 1. Get User ID
async function getUserId(targetUsername) {
    // Ensure we have max privileges
    await login();

    // If searching for someone else
    if (targetUsername) {
        try {
            const res = await api.get('/Users');
            const u = res.data.find(u => u.Name.toLowerCase() === targetUsername.toLowerCase());
            if (u) return u.Id;
            console.error(`❌ User '${targetUsername}' not found.`);
            process.exit(1);
        } catch (e) { handleErr('getUserId (search)', e); }
    }

    // Default: Current User
    if (CONFIG.userId) return CONFIG.userId;

    try {
        const me = await api.get('/Users/Me');
        if (me.data && me.data.Id) {
            CONFIG.userId = me.data.Id;
            return me.data.Id;
        }
    } catch (e) {}

    console.error('❌ Could not determine User ID.');
    process.exit(1);
}

// 2. Search Item
async function searchItem(query, type = 'Series,Movie') {
    try {
        const userId = await getUserId();
        const res = await api.get('/Items', {
            params: {
                SearchTerm: query,
                IncludeItemTypes: type,
                Recursive: true,
                UserId: userId,
                Limit: 5
            }
        });
        return res.data.Items;
    } catch (e) { handleErr('searchItem', e); }
}

// 3. Get Next Episode
async function getNextEpisode(seriesId) {
    const userId = await getUserId();
    
    try {
        const nextUp = await api.get('/Shows/NextUp', {
            params: { SeriesId: seriesId, UserId: userId, Limit: 1 }
        });
        if (nextUp.data.Items.length > 0) return nextUp.data.Items[0];
    } catch (e) {}

    try {
        const unplayed = await api.get('/Items', {
            params: {
                ParentId: seriesId,
                Recursive: true,
                IncludeItemTypes: 'Episode',
                SortBy: 'SortName',
                SortOrder: 'Ascending',
                Filters: 'IsUnplayed',
                Limit: 1,
                UserId: userId
            }
        });
        if (unplayed.data.Items.length > 0) return unplayed.data.Items[0];
    } catch (e) { handleErr('getNextEpisode', e); }

    // Fallback: Last episode (Rewatch)
    try {
        const lastEp = await api.get('/Items', {
            params: {
                ParentId: seriesId,
                Recursive: true,
                IncludeItemTypes: 'Episode',
                SortBy: 'SortName', 
                SortOrder: 'Descending',
                Limit: 1,
                UserId: userId
            }
        });
        if (lastEp.data.Items.length > 0) return lastEp.data.Items[0];
    } catch (e) {}

    return null;
}

// 4. Find Session
async function findSession(targetDeviceName) {
    await login();
    try {
        const res = await api.get('/Sessions');
        const sessions = res.data;
        const controllable = sessions.filter(s => s.SupportsRemoteControl);

        if (controllable.length === 0) return null;

        if (targetDeviceName) {
            const match = controllable.find(s => 
                (s.DeviceName && s.DeviceName.toLowerCase().includes(targetDeviceName.toLowerCase())) ||
                (s.Client && s.Client.toLowerCase().includes(targetDeviceName.toLowerCase()))
            );
            return match || null;
        }

        return controllable.sort((a, b) => new Date(b.LastActivityDate) - new Date(a.LastActivityDate))[0];
    } catch (e) { handleErr('findSession', e); }
}

// 5. Play Item
async function playItem(sessionId, itemId, startTicks = 0) {
    await login();
    try {
        await api.post(`/Sessions/${sessionId}/Playing`, null, {
            params: {
                ItemIds: itemId,
                PlayCommand: 'PlayNow',
                StartPositionTicks: startTicks
            }
        });

        if (startTicks > 0) {
            await new Promise(r => setTimeout(r, 2000));
            await api.post(`/Sessions/${sessionId}/Playing/Seek`, null, {
                params: { SeekPositionTicks: startTicks }
            });
            console.log(`⏱️ Enforced seek to ${Math.floor(startTicks/10000000)}s`);
        }
        return true;
    } catch (e) { handleErr('playItem', e); }
}

// 6. Control Session
async function controlSession(sessionId, action, value) {
    await login();
    try {
        let endpoint = `/Sessions/${sessionId}/Playing`;
        let command = '';
        let params = {};

        switch (action.toLowerCase()) {
            case 'play':
            case 'unpause': command = 'Unpause'; break;
            case 'pause': command = 'Pause'; break;
            case 'playpause': command = 'PlayPause'; break;
            case 'stop': command = 'Stop'; break;
            case 'next': command = 'NextTrack'; break;
            case 'prev': command = 'PreviousTrack'; break;
            case 'mute': endpoint = `/Sessions/${sessionId}/Command`; command = 'Mute'; break;
            case 'unmute': endpoint = `/Sessions/${sessionId}/Command`; command = 'Unmute'; break;
            case 'volup': endpoint = `/Sessions/${sessionId}/Command`; command = 'VolumeUp'; break;
            case 'voldown': endpoint = `/Sessions/${sessionId}/Command`; command = 'VolumeDown'; break;
            case 'vol':
            case 'volume':
                endpoint = `/Sessions/${sessionId}/Command`;
                command = 'SetVolume';
                params = { Arguments: value };
                break;
            default: throw new Error(`Unknown action: ${action}`);
        }

        endpoint += `/${command}`;
        await api.post(endpoint, params);
        return true;
    } catch (e) { handleErr('controlSession', e); }
}

// 7. Get User History
async function getUserHistory(username, days = 7) {
    // Need admin rights to search other users
    await login(); 
    
    try {
        const targetUserId = await getUserId(username);
        
        const dateLimit = new Date();
        dateLimit.setDate(dateLimit.getDate() - days);

        const log = await api.get('/System/ActivityLog/Entries', {
            params: {
                MinDate: dateLimit.toISOString(),
                Limit: 100
            }
        });

        // Filter by user ID
        const entries = log.data.Items.filter(e => e.UserId === targetUserId);

        return entries.map(e => ({
            date: e.Date,
            name: e.Name,
            type: e.Type,
            severity: e.Severity,
            shortDate: new Date(e.Date).toLocaleString()
        }));

    } catch (e) { handleErr('getUserHistory', e); }
}

// 8. Get Statistics
async function getStats() {
    await login();
    try {
        const counts = await api.get('/Items/Counts');
        return {
            movies: counts.data.MovieCount,
            series: counts.data.SeriesCount,
            episodes: counts.data.EpisodeCount,
            songs: counts.data.SongCount
        };
    } catch (e) { handleErr('getStats', e); }
}

// 9. Refresh Library
async function refreshLibrary() {
    await login();
    try {
        await api.post('/Library/Refresh');
        return true;
    } catch (e) { handleErr('refreshLibrary', e); }
}

module.exports = {
    CONFIG,
    searchItem,
    getNextEpisode,
    findSession,
    playItem,
    controlSession,
    getUserHistory,
    getStats,
    refreshLibrary,
    getUserId
};
```

### package.json

```json
{
  "name": "jellyfin-control",
  "version": "1.3.0",
  "description": "Jellyfin media server + TV control skill for OpenClaw",
  "main": "cli.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["jellyfin", "openclaw", "smart-tv", "webos", "home-assistant", "media"],
  "author": "Titunito",
  "license": "ISC",
  "dependencies": {
    "axios": "^1.13.5",
    "fuse.js": "^7.1.0",
    "yargs": "^18.0.0"
  },
  "optionalDependencies": {
    "ws": "^8.18.0"
  }
}
```

### tv.js

```javascript
/**
 * TV Control Module — Multi-backend, multi-platform support
 * 
 * Backends:
 *   "homeassistant" — Uses HA REST API (supports WebOS + Android TV entities)
 *   "webos"         — Direct WebOS SSAP protocol via WebSocket (LG TVs, no HA)
 *   "androidtv"     — Direct ADB connection (Android TV / Fire TV / Chromecast, no HA)
 * 
 * Wake-on-LAN works with all backends (Node dgram, zero dependencies).
 */

const http = require('http');
const https = require('https');
const dgram = require('dgram');
const { URL } = require('url');
const { execSync } = require('child_process');

// ── Configuration ──────────────────────────────────────────────────────────
const TV_CONFIG = {
    backend: (process.env.TV_BACKEND || 'auto').toLowerCase(),
    platform: (process.env.TV_PLATFORM || 'auto').toLowerCase(), // webos | androidtv | auto
    // Home Assistant
    haUrl: process.env.HA_URL || '',
    haToken: process.env.HA_TOKEN || '',
    haEntity: process.env.HA_TV_ENTITY || '',
    // Direct WebOS
    tvIp: process.env.TV_IP || '',
    // Direct ADB (Android TV)
    adbDevice: process.env.ADB_DEVICE || '', // e.g. "192.168.1.100:5555"
    // Universal
    tvMac: process.env.TV_MAC || '',
    jellyfinApp: process.env.TV_JELLYFIN_APP || '',  // auto-detected per platform
    // Timing
    bootDelay: parseInt(process.env.TV_BOOT_DELAY || '10', 10),
    appDelay: parseInt(process.env.TV_APP_DELAY || '8', 10),
};

// Default Jellyfin app IDs per platform
const JELLYFIN_APPS = {
    webos: 'org.jellyfin.webos',
    androidtv: 'org.jellyfin.androidtv',
};

function getPlatform() {
    if (TV_CONFIG.platform !== 'auto') return TV_CONFIG.platform;
    if (TV_CONFIG.adbDevice) return 'androidtv';
    if (TV_CONFIG.haEntity.includes('fire_tv') || TV_CONFIG.haEntity.includes('android')) return 'androidtv';
    if (TV_CONFIG.haEntity.includes('webos') || TV_CONFIG.haEntity.includes('lg')) return 'webos';
    if (TV_CONFIG.tvIp && !TV_CONFIG.adbDevice) return 'webos';
    return 'androidtv'; // safer default for generic smart TVs
}

function getJellyfinApp() {
    if (TV_CONFIG.jellyfinApp) return TV_CONFIG.jellyfinApp;
    const platform = getPlatform();
    return JELLYFIN_APPS[platform] || JELLYFIN_APPS.androidtv;
}

function getBackend() {
    if (TV_CONFIG.backend !== 'auto') return TV_CONFIG.backend;
    if (TV_CONFIG.haUrl && TV_CONFIG.haToken && TV_CONFIG.haEntity) return 'homeassistant';
    if (TV_CONFIG.adbDevice) return 'androidtv';
    if (TV_CONFIG.tvIp) return 'webos';
    return 'none';
}

// ── Wake-on-LAN (universal, zero deps) ─────────────────────────────────────
function wakeOnLan(mac) {
    return new Promise((resolve, reject) => {
        if (!mac) return reject(new Error('TV_MAC not configured. Set it to your TV\'s MAC address (e.g. AA:BB:CC:DD:EE:FF).'));
        
        const cleanMac = mac.replace(/[:\-]/g, '');
        if (cleanMac.length !== 12) return reject(new Error(`Invalid MAC address: ${mac}`));
        
        const macBytes = Buffer.from(cleanMac, 'hex');
        const magic = Buffer.alloc(102);
        magic.fill(0xFF, 0, 6);
        for (let i = 0; i < 16; i++) {
            macBytes.copy(magic, 6 + i * 6);
        }

        const socket = dgram.createSocket('udp4');
        socket.once('error', (err) => { socket.close(); reject(err); });
        
        socket.bind(() => {
            socket.setBroadcast(true);
            socket.send(magic, 0, magic.length, 9, '255.255.255.255', (err) => {
                socket.close();
                if (err) reject(err);
                else resolve(true);
            });
        });
    });
}

// ── Home Assistant Backend ─────────────────────────────────────────────────
function haRequest(service, domain, data) {
    return new Promise((resolve, reject) => {
        const url = new URL(`/api/services/${domain}/${service}`, TV_CONFIG.haUrl);
        const isHttps = url.protocol === 'https:';
        const lib = isHttps ? https : http;

        const body = JSON.stringify(data);
        const options = {
            method: 'POST',
            hostname: url.hostname,
            port: url.port || (isHttps ? 443 : 80),
            path: url.pathname,
            headers: {
                'Authorization': `Bearer ${TV_CONFIG.haToken}`,
                'Content-Type': 'application/json',
                'Content-Length': Buffer.byteLength(body)
            }
        };

        const req = lib.request(options, (res) => {
            let chunks = [];
            res.on('data', c => chunks.push(c));
            res.on('end', () => {
                const text = Buffer.concat(chunks).toString();
                if (res.statusCode >= 200 && res.statusCode < 300) {
                    try { resolve(JSON.parse(text)); } catch { resolve(text); }
                } else {
                    reject(new Error(`HA API ${res.statusCode}: ${text}`));
                }
            });
        });
        req.on('error', reject);
        req.write(body);
        req.end();
    });
}

const ha = {
    async turnOn() {
        if (TV_CONFIG.tvMac) {
            await wakeOnLan(TV_CONFIG.tvMac);
            console.log('📡 Wake-on-LAN packet sent');
        }
        await haRequest('turn_on', 'media_player', { entity_id: TV_CONFIG.haEntity });
        console.log('✅ TV turn_on sent via Home Assistant');
    },

    async turnOff() {
        await haRequest('turn_off', 'media_player', { entity_id: TV_CONFIG.haEntity });
        console.log('✅ TV turned off via Home Assistant');
    },

    async launchApp(appId) {
        const platform = getPlatform();
        
        if (platform === 'webos') {
            // WebOS via HA: webostv.command
            await haRequest('command', 'webostv', {
                entity_id: TV_CONFIG.haEntity,
                command: 'system.launcher/launch',
                payload: { id: appId }
            });
        } else {
            // Android TV via HA: androidtv.adb_command
            const launchCmd = `monkey -p ${appId} -c android.intent.category.LAUNCHER 1`;
            try {
                await haRequest('adb_command', 'androidtv', {
                    entity_id: TV_CONFIG.haEntity,
                    command: launchCmd
                });
            } catch (e) {
                // Fallback: media_player.select_source
                console.log('⚠️  androidtv.adb_command failed, trying select_source...');
                await haRequest('select_source', 'media_player', {
                    entity_id: TV_CONFIG.haEntity,
                    source: 'Jellyfin'
                });
            }
        }
        console.log(`✅ Launched app: ${appId}`);
    },

    async listApps() {
        const platform = getPlatform();
        
        if (platform === 'webos') {
            await haRequest('command', 'webostv', {
                entity_id: TV_CONFIG.haEntity,
                command: 'com.webos.applicationManager/listLaunchPoints',
                payload: {}
            });
            console.log('✅ App list requested — check Home Assistant logs/events for the response.');
        } else {
            try {
                await haRequest('adb_command', 'androidtv', {
                    entity_id: TV_CONFIG.haEntity,
                    command: 'pm list packages -3'
                });
                console.log('✅ Package list requested — check HA entity attributes or logcat.');
            } catch (e) {
                console.log('⚠️  Could not list apps. Check HA → Developer Tools → States → your entity.');
            }
        }
    }
};

// ── Android TV Direct Backend (ADB) ────────────────────────────────────────
// Uses `adb` CLI via child_process. No npm packages needed.
// Requires: adb installed on the system.

function adbExec(command, throwOnError = true) {
    const device = TV_CONFIG.adbDevice;
    const prefix = device ? `adb -s ${device}` : 'adb';
    const fullCmd = `${prefix} ${command}`;
    
    try {
        return execSync(fullCmd, { 
            encoding: 'utf8', 
            timeout: 10000,
            stdio: ['pipe', 'pipe', 'pipe']
        }).trim();
    } catch (e) {
        if (throwOnError) {
            throw new Error(`ADB failed: ${fullCmd}\n${e.stderr || e.message}`);
        }
        return '';
    }
}

function adbCheckInstalled() {
    try {
        execSync('adb version', { encoding: 'utf8', stdio: ['pipe', 'pipe', 'pipe'] });
    } catch (e) {
        throw new Error(
            'adb is not installed or not in PATH.\n' +
            'Install it:\n' +
            '  • Debian/Ubuntu: sudo apt install adb\n' +
            '  • macOS:         brew install android-platform-tools\n' +
            '  • Or use TV_BACKEND=homeassistant instead'
        );
    }
}

function adbConnect() {
    const device = TV_CONFIG.adbDevice;
    if (!device) {
        throw new Error('ADB_DEVICE not configured. Set it to "TV_IP:5555" (e.g. "192.168.1.100:5555").');
    }
    
    const devices = adbExec('devices', false);
    if (devices.includes(device) && !devices.includes('offline')) return;

    const result = adbExec(`connect ${device}`);
    if (result.includes('connected') || result.includes('already')) {
        console.log(`🔌 ADB connected to ${device}`);
    } else {
        throw new Error(
            `Cannot connect to ${device}.\n` +
            'Make sure:\n' +
            '  1. TV is on and on the same network\n' +
            '  2. Developer Options enabled (Settings → About → tap Build Number 7x)\n' +
            '  3. Network debugging / USB debugging enabled\n' +
            '  4. You accepted the "Allow debugging?" prompt on the TV'
        );
    }
}

const androidtv = {
    async turnOn() {
        if (TV_CONFIG.tvMac) {
            await wakeOnLan(TV_CONFIG.tvMac);
            console.log('📡 Wake-on-LAN packet sent');
        } else {
            // ADB wakeup works if TV is in standby (not fully off)
            adbCheckInstalled();
            try {
                adbConnect();
                adbExec('shell input keyevent KEYCODE_WAKEUP');
                console.log('✅ ADB WAKEUP sent');
                return;
            } catch (e) {
                throw new Error(
                    'Cannot wake TV. Set TV_MAC for Wake-on-LAN, or keep TV in standby mode.'
                );
            }
        }
    },

    async turnOff() {
        adbCheckInstalled();
        adbConnect();
        adbExec('shell input keyevent KEYCODE_SLEEP');
        console.log('✅ TV sent to sleep via ADB');
    },

    async launchApp(appId) {
        adbCheckInstalled();
        adbConnect();
        
        // monkey is the most reliable universal launcher
        const result = adbExec(`shell monkey -p ${appId} -c android.intent.category.LAUNCHER 1`, false);
        
        if (result.includes('No activities found')) {
            // Fallback: leanback launcher intent (Android TV specific)
            adbExec(
                `shell am start -a android.intent.action.MAIN -c android.intent.category.LEANBACK_LAUNCHER ${appId}`,
                false
            );
        }
        
        console.log(`✅ Launched app: ${appId}`);
    },

    async listApps() {
        adbCheckInstalled();
        adbConnect();
        
        const raw = adbExec('shell pm list packages -3');
        const packages = raw.split('\n')
            .map(line => line.replace('package:', '').trim())
            .filter(Boolean)
            .sort();
        
        console.log('\n📱 Installed Apps (third-party):\n');
        packages.forEach(pkg => console.log(`  ${pkg}`));
        console.log(`\n  Total: ${packages.length} apps`);
        
        const jfApp = getJellyfinApp();
        if (packages.includes(jfApp)) {
            console.log(`  ✅ Jellyfin found: ${jfApp}`);
        } else {
            const found = packages.filter(p => p.includes('jellyfin'));
            if (found.length) {
                console.log(`  ⚠️  Expected ${jfApp}, found: ${found.join(', ')}`);
                console.log(`     Set TV_JELLYFIN_APP to the correct package.`);
            } else {
                console.log(`  ❌ Jellyfin not found! Install from Play Store / Amazon Appstore.`);
            }
        }
        
        return packages;
    }
};

// ── WebOS Direct Backend (SSAP over WebSocket) ─────────────────────────────

function webosConnect(tvIp, timeoutMs = 8000) {
    return new Promise((resolve, reject) => {
        let WebSocket;
        try {
            WebSocket = require('ws');
        } catch (e) {
            reject(new Error(
                'WebOS direct backend requires "ws" package.\n' +
                'Install: npm install ws\n' +
                'Or use TV_BACKEND=homeassistant or TV_BACKEND=androidtv'
            ));
            return;
        }

        const ws = new WebSocket(`ws://${tvIp}:3000`);
        const timer = setTimeout(() => {
            ws.close();
            reject(new Error(`Timeout connecting to TV at ${tvIp}:3000. Is the TV on?`));
        }, timeoutMs);

        ws.on('open', () => { clearTimeout(timer); resolve(ws); });
        ws.on('error', (err) => { clearTimeout(timer); reject(new Error(`TV at ${tvIp}:3000 — ${err.message}`)); });
    });
}

function webosSend(ws, uri, payload = {}) {
    return new Promise((resolve, reject) => {
        const id = `req_${Date.now()}`;
        const timer = setTimeout(() => reject(new Error(`Timeout: ${uri}`)), 5000);

        const handler = (raw) => {
            try {
                const data = JSON.parse(raw);
                if (data.id === id) {
                    clearTimeout(timer);
                    ws.removeListener('message', handler);
                    if (data.type === 'error') reject(new Error(data.error || 'WebOS error'));
                    else resolve(data.payload || data);
                }
            } catch (e) { /* ignore */ }
        };
        ws.on('message', handler);
        ws.send(JSON.stringify({ id, type: 'request', uri: `ssap://${uri}`, payload }));
    });
}

function webosRegister(ws) {
    return new Promise((resolve, reject) => {
        const id = 'register_0';
        let prompted = false;
        const timer = setTimeout(() => {
            ws.removeListener('message', handler);
            reject(new Error('Timeout waiting for TV pairing. Accept the prompt on your TV.'));
        }, 30000);

        const handler = (raw) => {
            try {
                const data = JSON.parse(raw);
                if (data.id !== id) return;
                if (data.type === 'registered') {
                    clearTimeout(timer);
                    ws.removeListener('message', handler);
                    const key = data.payload && data.payload['client-key'];
                    if (key && !process.env.TV_CLIENT_KEY) {
                        console.log(`\n🔑 SAVE THIS! Add to env: "TV_CLIENT_KEY": "${key}"\n`);
                    }
                    resolve(key);
                } else if (data.type === 'response' && !prompted) {
                    prompted = true;
                    console.log('📺 Accept the pairing prompt on your TV!');
                }
            } catch (e) { /* ignore */ }
        };
        ws.on('message', handler);
        ws.send(JSON.stringify({
            id, type: 'register',
            payload: { pairingType: 'PROMPT', 'client-key': process.env.TV_CLIENT_KEY || undefined }
        }));
    });
}

const webos = {
    async turnOn() {
        if (!TV_CONFIG.tvMac) {
            throw new Error('TV_MAC is required to turn on the TV (Wake-on-LAN).');
        }
        await wakeOnLan(TV_CONFIG.tvMac);
        console.log('📡 Wake-on-LAN packet sent');
    },

    async turnOff() {
        const ws = await webosConnect(TV_CONFIG.tvIp);
        await webosRegister(ws);
        await webosSend(ws, 'system/turnOff');
        ws.close();
        console.log('✅ TV turned off');
    },

    async launchApp(appId) {
        const ws = await webosConnect(TV_CONFIG.tvIp);
        await webosRegister(ws);
        await webosSend(ws, 'system.launcher/launch', { id: appId });
        ws.close();
        console.log(`✅ Launched app: ${appId}`);
    },

    async listApps() {
        const ws = await webosConnect(TV_CONFIG.tvIp);
        await webosRegister(ws);
        const result = await webosSend(ws, 'com.webos.applicationManager/listLaunchPoints');
        ws.close();

        if (result.launchPoints) {
            console.log('\n📱 Installed Apps:\n');
            result.launchPoints
                .sort((a, b) => a.title.localeCompare(b.title))
                .forEach(app => console.log(`  ${app.title.padEnd(30)} → ${app.id}`));
            console.log(`\n  Total: ${result.launchPoints.length} apps`);
        }
        return result.launchPoints || [];
    }
};

// ── Public API ──────────────────────────────────────────────────────────────
function getDriver() {
    const backend = getBackend();
    switch (backend) {
        case 'homeassistant': return ha;
        case 'webos': return webos;
        case 'androidtv': return androidtv;
        case 'none':
            throw new Error(
                'No TV backend configured. Set one of:\n' +
                '  • Home Assistant:  HA_URL + HA_TOKEN + HA_TV_ENTITY (any TV brand)\n' +
                '  • Direct WebOS:    TV_IP (LG TVs only)\n' +
                '  • Direct ADB:      ADB_DEVICE (Android TV / Fire TV / Chromecast w/ Google TV)\n' +
                'See SKILL.md for details.'
            );
        default:
            throw new Error(`Unknown TV_BACKEND: "${backend}". Use "homeassistant", "webos", "androidtv", or "auto".`);
    }
}

function sleep(seconds) {
    return new Promise(r => setTimeout(r, seconds * 1000));
}

module.exports = {
    TV_CONFIG,
    getBackend,
    getPlatform,
    getJellyfinApp,

    async turnOn() { await getDriver().turnOn(); },
    async turnOff() { await getDriver().turnOff(); },
    async launchApp(appId) { await getDriver().launchApp(appId || getJellyfinApp()); },
    async listApps() { return getDriver().listApps(); },

    /** Full automation: ON → wait → Launch Jellyfin → wait */
    async wakeAndLaunch() {
        const driver = getDriver();
        const jellyfinApp = getJellyfinApp();

        console.log(`📺 Step 1/3: Turning on TV... [${getBackend()}/${getPlatform()}]`);
        await driver.turnOn();

        console.log(`⏳ Step 2/3: Waiting ${TV_CONFIG.bootDelay}s for boot...`);
        await sleep(TV_CONFIG.bootDelay);

        console.log(`🚀 Step 3/3: Launching Jellyfin (${jellyfinApp})...`);
        await driver.launchApp(jellyfinApp);

        console.log(`⏳ Waiting ${TV_CONFIG.appDelay}s for session...`);
        await sleep(TV_CONFIG.appDelay);

        console.log('✅ TV ready for playback!');
    },

    wakeOnLan,
    sleep
};
```

