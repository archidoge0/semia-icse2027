---
name: clawtv
description: AI-powered Apple TV remote control with vision — navigate any app autonomously.
homepage: https://github.com/akivasolutions/clawtv
metadata:
  {
    "openclaw":
      {
        "emoji": "📺",
        "requires": { "bins": ["python3"], "env": ["ANTHROPIC_API_KEY"] },
        "primaryEnv": "ANTHROPIC_API_KEY",
        "configPaths": ["~/.clawtv/config.json"],
      },
  }
---

# ClawTV

AI-powered Apple TV remote that can see the screen and navigate any app autonomously using vision + remote control.

## When to use (trigger phrases)

Use this skill immediately when the user asks:

- "play [movie/show] on Apple TV"
- "search for [content] on [Netflix/Plex/YouTube/etc]"
- "open [app] on the TV"
- "turn on subtitles" / "go to TV settings"
- "what's playing on Apple TV?"
- "take a screenshot of the TV"
- Any Apple TV navigation or control task

## Quick start

```bash
# AI agent mode — tell it what you want in plain English
python3 ~/Developer/clawtv/clawtv.py do "open Plex and play Fight Club"
python3 ~/Developer/clawtv/clawtv.py do "search for Stranger Things on Netflix"
python3 ~/Developer/clawtv/clawtv.py do "go to settings and turn on subtitles"

# Direct Plex control (instant, no vision loop)
python3 ~/Developer/clawtv/clawtv.py plex play "Fight Club"
python3 ~/Developer/clawtv/clawtv.py plex play "Westworld" -s 2 -e 6

# Manual remote commands
python3 ~/Developer/clawtv/clawtv.py cmd up down select
python3 ~/Developer/clawtv/clawtv.py type "breaking bad"
python3 ~/Developer/clawtv/clawtv.py launch com.plexapp.plex

# Screenshot
python3 ~/Developer/clawtv/clawtv.py screenshot

# Status
python3 ~/Developer/clawtv/clawtv.py playing
```

## Required Credentials

### ANTHROPIC_API_KEY (Required for AI/Vision Mode)

The `do` command (AI agent mode) requires an Anthropic API key to access Claude's vision API for screenshot analysis and navigation decisions.

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

Or add to your shell profile (~/.zshrc, ~/.bashrc).

**Note:** This is only required for the `do` command. Manual commands (`cmd`, `type`, `launch`) and `plex` direct control do not use the API.

### Plex Credentials (Optional)

For instant Plex playback without the vision loop, add these to `~/.clawtv/config.json`:

```json
{
  "plex_url": "http://192.168.1.100:32400",
  "plex_token": "your-plex-token",
  "plex_client": "Living Room"
}
```

- **plex_url**: Your Plex server address (local or remote)
- **plex_token**: Authentication token from your Plex account
- **plex_client**: Name of the Plex client on your Apple TV

Get your Plex token: https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/

## Privacy & Data

### What Data is Collected and Sent

**Screenshots:**
- ClawTV captures screenshots of your Apple TV screen using QuickTime Player or Xcode
- Screenshots are saved locally to `~/.clawtv/screenshots/` with timestamps
- When using the `do` command (AI agent mode), screenshots are sent to Anthropic's Claude API for vision analysis
- Screenshots may contain sensitive on-screen content including:
  - Content you're watching (movie/show titles, thumbnails)
  - Search queries
  - Account information visible in app UIs
  - Any other content displayed on your TV screen

**Anthropic API:**
- Only the `do` command sends data to Anthropic
- Data sent: screenshots (JPEG compressed) + your goal/instruction + conversation history
- Anthropic's data retention policy: https://support.anthropic.com/en/articles/7996885-how-long-do-you-store-personal-data
- Manual commands (`cmd`, `type`, `launch`) and Plex direct control do NOT send any data to external APIs

### Credential Storage

**Apple TV Pairing Credentials:**
- Stored unencrypted in `~/.clawtv/config.json` in your home directory
- Contains device identifiers and pairing tokens for remote control
- File permissions: readable only by your user account (standard Unix permissions)

**Plex Tokens (if configured):**
- Stored unencrypted in the same `~/.clawtv/config.json` file
- Grants full access to your Plex server and library
- Can be used to play, pause, search, and control any Plex client

**Anthropic API Key:**
- Stored in environment variables or your shell profile
- Grants access to your Anthropic account and incurs API usage charges

### Recommendations

1. **Use a budget-limited API key**: Set spending limits on your Anthropic account to prevent unexpected charges
2. **Review config file permissions**: Ensure `~/.clawtv/config.json` is only readable by your user
3. **Be aware of screenshot content**: Screenshots are sent to Anthropic's API and may contain sensitive information
4. **Monitor API usage**: The `do` command can make multiple API calls per task (5-20 steps typical)
5. **Use manual commands when possible**: `cmd`, `type`, and `launch` have zero API cost and send no data externally

## Security Considerations

### Plaintext Credential Storage

- **Apple TV pairing credentials** and **Plex tokens** are stored in plaintext in `~/.clawtv/config.json`
- The file is in your user home directory (`~/.clawtv/`) with standard Unix file permissions
- Any process running as your user can read these credentials
- If your Mac is compromised, these credentials are accessible
- Consider this when deciding whether to configure Plex integration

### Screenshot Privacy

- **Screenshots may contain sensitive content** visible on your TV screen
- Screenshots are saved locally to `~/.clawtv/screenshots/` and persist until manually deleted
- When using AI agent mode (`do`), screenshots are transmitted to Anthropic's servers
- DRM content (Netflix, Disney+, etc.) cannot be captured via QuickTime, but works with Xcode method
- Review screenshot history periodically and delete sensitive captures

### API Cost and Autonomous Behavior

- **The `do` command runs in a loop** (up to 20 steps) and makes Claude API calls automatically
- Each step = 1 API call with screenshot (~$0.01-0.02 per step depending on model)
- A stuck or confused agent could consume all 20 steps before giving up
- **Cost implications**: Complex tasks can cost $0.10-0.20; monitor your Anthropic usage dashboard
- **Recommendation**: Set spending limits on your Anthropic account

### Manual Commands are API-Free

- **`cmd`**, **`type`**, **`launch`**, and **`plex`** commands do not use the Claude API
- No screenshots are sent externally when using these commands
- Zero cost, zero external data transmission
- Use these for privacy-sensitive operations

### Network Exposure

- ClawTV communicates with your Apple TV over your local network using the Companion protocol
- Plex integration (if configured) communicates with your Plex server (local or remote)
- No external network access except:
  - Anthropic API (when using `do` command)
  - Plex server (if remote URL configured)

## Setup (first-time only)

### 1. Install dependencies

```bash
cd ~/Developer/clawtv
pip install -r requirements.txt
```

For QuickTime screenshot method (recommended):
```bash
pip install pyobjc-framework-Quartz
```

### 2. Pair with Apple TV (remote control)

```bash
python3 ~/Developer/clawtv/clawtv.py scan    # Find your Apple TV on network
python3 ~/Developer/clawtv/clawtv.py pair    # Enter 4-digit PIN shown on TV
```

Pairing credentials are saved to `~/.clawtv/config.json`.

### 3. Set up screenshots

**QuickTime (recommended):**
```bash
python3 ~/Developer/clawtv/clawtv.py screenshot --method quicktime
```

- QuickTime Player opens and selects your Apple TV as video source
- Accept the AirPlay pairing on your TV (one-time PIN)
- Subsequent runs reuse the existing mirror instantly (~0.6s per screenshot)

**Xcode (fallback for DRM apps):**
1. On Apple TV: **Settings > Privacy & Security** → enable "Share with App Devs"
2. Then **Settings > Remotes and Devices > Remote App and Devices**
3. On Mac: Open Xcode, press **Cmd+Shift+2** (Devices)
4. Click your Apple TV in sidebar, enter pairing code
5. Keep Xcode Devices window open while using ClawTV

### 4. Set API key

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

Or add to your shell profile (~/.zshrc, ~/.bashrc).

### 5. Optional: Plex direct control setup

For instant Plex playback without vision loop, add to `~/.clawtv/config.json`:

```json
{
  "plex_url": "http://192.168.1.100:32400",
  "plex_token": "your-plex-token",
  "plex_client": "Living Room"
}
```

Get your Plex token: https://support.plex.tv/articles/204059436-finding-an-authentication-token-x-plex-token/

## Commands

### AI Agent Mode (`do`)

Tell ClawTV what you want and it figures out the rest using vision + reasoning.

```bash
python3 ~/Developer/clawtv/clawtv.py do "<goal>"
```

**How it works:**
1. Takes screenshot of Apple TV
2. Sends to Claude vision API to analyze UI
3. Decides what to do (navigate, select, type, launch app)
4. Sends remote commands
5. Takes another screenshot to verify
6. Repeats until goal is accomplished (max 20 steps)

**Examples:**
```bash
python3 ~/Developer/clawtv/clawtv.py do "open Plex and play Fight Club"
python3 ~/Developer/clawtv/clawtv.py do "search for Stranger Things on Netflix"
python3 ~/Developer/clawtv/clawtv.py do "open YouTube and find lo-fi beats"
python3 ~/Developer/clawtv/clawtv.py do "go to settings and turn on subtitles"
python3 ~/Developer/clawtv/clawtv.py do "open Spotify and play my liked songs"
```

**Token optimizations (automatic):**
- Plex goals bypass vision entirely via direct API (instant, pennies)
- Sliding window: only last 2 screenshots kept in context (~70% token reduction)
- Images compressed to JPEG 800px q50 (~40% fewer image tokens)
- System prompt cached via `cache_control` (90% savings on steps 2+)
- Haiku 4.5 for routine steps, auto-escalates to Sonnet 4.5 when stuck

**Playback pattern:** Navigate → start playback → verify playing → skip intro if visible → `disconnect` → report done

### Remote Commands (`cmd`)

Send direct remote control commands without AI.

```bash
python3 ~/Developer/clawtv/clawtv.py cmd <commands...>
```

**Available commands:**
`up`, `down`, `left`, `right`, `select`, `menu`, `home`, `play`, `pause`, `play_pause`, `next`, `previous`, `volume_up`, `volume_down`, `top_menu`

**Examples:**
```bash
python3 ~/Developer/clawtv/clawtv.py cmd up
python3 ~/Developer/clawtv/clawtv.py cmd down down right select
python3 ~/Developer/clawtv/clawtv.py cmd select sleep:1.5 down    # with timing
```

**Timing:** Insert `sleep:X` between commands to add delays (in seconds).

### Type Text (`type`)

Type text into a focused search/text field on the TV.

```bash
python3 ~/Developer/clawtv/clawtv.py type "<text>"
```

**Example:**
```bash
python3 ~/Developer/clawtv/clawtv.py type "breaking bad"
```

**Note:** The text field must already be focused. Use `cmd` to navigate to search first, or use `do` for full automation.

### Launch App (`launch`)

Launch an app by bundle ID.

```bash
python3 ~/Developer/clawtv/clawtv.py launch <bundle_id>
```

**Example:**
```bash
python3 ~/Developer/clawtv/clawtv.py launch com.plexapp.plex
```

**Common bundle IDs:**

| App | Bundle ID |
|-----|-----------|
| Plex | `com.plexapp.plex` |
| YouTube | `com.google.ios.youtube` |
| HBO Max | `com.wbd.stream` |
| Prime Video | `com.amazon.aiv.AIVApp` |
| Apple TV | `com.apple.TVWatchList` |
| Spotify | `com.spotify.client` |
| ESPN | `com.espn.ScoreCenter` |
| Twitch | `tv.twitch` |
| Pluto TV | `tv.pluto.ios` |
| NFL | `com.nfl.gamecenter` |
| Disney+ | `com.disney.disneyplus` |
| Hulu | `com.hulu.plus` |
| Netflix | `com.netflix.Netflix` |

Use `python3 ~/Developer/clawtv/clawtv.py apps` for the full list on your device.

### Plex Direct Control (`plex`)

Bypass the entire vision loop using Plex API directly. Searches your library and tells the Plex client on Apple TV to play. **Instant playback, zero vision cost.**

```bash
# Play a movie
python3 ~/Developer/clawtv/clawtv.py plex play "Fight Club"

# Play a specific episode
python3 ~/Developer/clawtv/clawtv.py plex play "Westworld" -s 2 -e 6

# Search your library
python3 ~/Developer/clawtv/clawtv.py plex search "matrix"

# List Plex clients
python3 ~/Developer/clawtv/clawtv.py plex clients

# List libraries
python3 ~/Developer/clawtv/clawtv.py plex libraries
```

**Requirements:**
- `plex_url`, `plex_token`, and `plex_client` in `~/.clawtv/config.json`
- Plex server running and accessible from Mac
- Plex client running on Apple TV

**Auto-detection:** The `do` command automatically detects Plex goals (e.g., "play Fight Club on Plex") and routes through this path without any vision API calls.

### Screenshot (`screenshot`)

Take a screenshot of the Apple TV and save to `~/.clawtv/screenshots/`.

```bash
python3 ~/Developer/clawtv/clawtv.py screenshot [--method auto|quicktime|lookout|xcode]
```

**Screenshot methods:**

| Method | Speed | DRM Apps | Requires |
|--------|-------|----------|----------|
| **QuickTime** (default) | ~0.6s | ❌ Kills mirror (DRM) | QuickTime Player, pyobjc-framework-Quartz |
| **Lookout** | ~0.1s | ❌ Only captures Lookout app | [Lookout tvOS app](https://github.com/akivasolutions/lookout-tvos) running on Apple TV |
| **Xcode** (legacy) | ~2.5s | ✅ Works with all apps | Xcode Devices window open |

**DRM apps (YouTube, Netflix, Disney+, HBO Max)** enforce HDCP and terminate the QuickTime AirPlay mirror entirely. Use Xcode method for these apps, or use Lookout for its own UI.

**Configuration:** Set default method in `~/.clawtv/config.json`:
```json
{
  "screenshot_method": "auto"
}
```

Values: `auto` (tries quicktime → lookout → xcode), `quicktime`, `lookout`, `xcode`

### Disconnect QuickTime (`disconnect`)

Close the QuickTime mirror and auto-resume playback on the TV.

```bash
python3 ~/Developer/clawtv/clawtv.py disconnect
```

**Why:** QuickTime mirroring shows a red recording border on the TV and routes audio to the Mac. After starting playback, always `disconnect` to remove the border and restore audio to the TV.

**Auto-resume:** Sends `play` command twice to ensure playback resumes.

### Status Commands

```bash
# What's currently playing
python3 ~/Developer/clawtv/clawtv.py playing

# Find Apple TVs on network
python3 ~/Developer/clawtv/clawtv.py scan

# List installed apps with bundle IDs
python3 ~/Developer/clawtv/clawtv.py apps
```

## Important Notes

### DRM Limitations

**DRM apps (YouTube, Netflix, Disney+, HBO Max) terminate the QuickTime AirPlay mirror entirely.** When this happens:

- QuickTime method shows a black screen
- ClawTV auto-detects the disconnection in `auto` mode
- Falls back to Xcode method automatically
- Or manually use: `--method xcode`

**Apps that work with QuickTime:** Plex (local media), Settings, home screen, Apple TV+, most non-DRM apps.

### QuickTime Side Effects

When QuickTime mirror is active:
- Red recording border appears on TV
- Audio routes to Mac instead of TV speakers
- DRM apps may refuse to play

**Solution:** Always run `disconnect` after starting playback. The `do` command does this automatically.

### Cost

**Vision loop (AI agent mode):** Uses Claude API for every see-think-act step. Each step = 1 API call with screenshot.

- Typical task: 5-10 steps = few cents
- Complex navigation: up to 20 steps = ~$0.10-0.20
- Uses Haiku 4.5 (cheap) with auto-escalation to Sonnet 4.5 when stuck

**Plex direct control:** 2 API calls total (pennies) — no vision loop.

**Manual commands (`cmd`, `type`, `launch`):** Zero API cost.

### Config File

`~/.clawtv/config.json` stores:

```json
{
  "devices": {
    "Living Room": {
      "identifier": "...",
      "credentials": "..."
    }
  },
  "screenshot_method": "auto",
  "plex_url": "http://192.168.1.100:32400",
  "plex_token": "your-plex-token",
  "plex_client": "Living Room"
}
```

## Companion Project

[**Lookout**](https://github.com/akivasolutions/lookout-tvos) — tvOS app with built-in HTTP screenshot server at port 8080. Fastest possible screenshot method (~100ms) but only captures Lookout's own UI, not other apps.

## Requirements

- **macOS** (uses AppleScript for automation)
- **Apple TV 4K** (gen 2 or later, tvOS 16+) on same network as Mac
- **Python 3.9+**
- **Anthropic API key** for Claude vision
- **QuickTime Player** (built-in) or **Xcode** (free from App Store)

## Troubleshooting

**"No Apple TV found"**
- Run `python3 ~/Developer/clawtv/clawtv.py scan` to verify device is on network
- Check that Apple TV and Mac are on same WiFi/LAN
- Verify Apple TV is awake (not in sleep mode)

**"QuickTime mirror disconnected"**
- DRM app killed the mirror — use `--method xcode` instead
- Or use Plex direct control to bypass vision entirely

**"Screenshot failed"**
- QuickTime: Ensure AirPlay pairing is accepted on TV
- Xcode: Verify Devices window is open and Apple TV is connected
- Try `--method auto` to fall back automatically

**"API key not found"**
- Set `export ANTHROPIC_API_KEY=sk-ant-...` in your shell
- Or add to ~/.zshrc or ~/.bashrc

**"Plex not found"**
- Verify `plex_url`, `plex_token`, and `plex_client` in config
- Run `python3 ~/Developer/clawtv/clawtv.py plex clients` to verify client name
- Ensure Plex server is running and accessible

## Architecture

```
clawtv.py            — Single-file CLI: pairing, remote, screenshots, AI agent
~/.clawtv/
  config.json        — Device pairing credentials + settings
  screenshots/       — Screenshot history (timestamped PNGs)
```

**Stack:**
- [pyatv](https://github.com/postlund/pyatv) — Apple TV remote control (Companion protocol)
- [QuickTime Player](https://support.apple.com/guide/quicktime-player/) — AirPlay mirror for screenshots (primary)
- [Xcode](https://developer.apple.com/xcode/) — Developer device screenshots (fallback)
- [Claude](https://www.anthropic.com/) — Vision + reasoning for autonomous navigation
- [python-plexapi](https://github.com/pkkid/python-plexapi) — Plex direct control

## License

MIT — see [LICENSE](LICENSE)

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to ClawTV

Thanks for your interest in making ClawTV better! We welcome contributions of all kinds — bug fixes, new features, documentation improvements, and ideas.

## How to Contribute

1. **Fork the repo** — Click the "Fork" button on GitHub
2. **Clone your fork** — `git clone https://github.com/YOUR-USERNAME/clawtv.git`
3. **Create a branch** — `git checkout -b fix-screenshot-bug` (use a descriptive name)
4. **Make your changes** — Write code, fix bugs, update docs
5. **Test locally** — Make sure it works on your Apple TV setup
6. **Commit with sign-off** — `git commit -s -m "Fix screenshot timing issue"` (see DCO below)
7. **Push to your fork** — `git push origin fix-screenshot-bug`
8. **Open a Pull Request** — Go to the original repo and click "New Pull Request"

We'll review your PR and provide feedback. Don't worry if it's not perfect — we're happy to help refine it!

## Code Style

ClawTV is intentionally minimal — the entire project is a single Python file. Here's what we care about:

- **Keep it simple** — Avoid adding heavy dependencies unless absolutely necessary
- **Follow existing patterns** — Match the style of the surrounding code (4-space indents, descriptive variable names)
- **Comment complex logic** — If it's not obvious, explain why (not just what)
- **Docstrings for functions** — Brief description of what it does and any key parameters

**Example:**
```python
async def send_remote_command(atv, command):
    """Send a single remote control command to the Apple TV.
    
    Args:
        atv: Connected pyatv device instance
        command: String like 'up', 'down', 'select', 'menu'
    """
    # implementation...
```

## Developer Certificate of Origin (DCO)

By contributing to ClawTV, you certify that:

1. The contribution was created in whole or in part by you and you have the right to submit it under the MIT license.
2. You understand and agree that the contribution is public and that a record of it (including your sign-off) is maintained permanently.

This is the same [DCO](https://developercertificate.org/) used by the Linux kernel and many other projects.

**How to sign off:** Add the `-s` flag when committing:
```bash
git commit -s -m "Add support for volume control"
```

This appends a `Signed-off-by: Your Name <your.email@example.com>` line to your commit message, certifying you have the right to submit the code under the MIT license.

**All commits must be signed off.** If you forget, you can amend your last commit:
```bash
git commit --amend -s --no-edit
git push --force-with-lease
```

## Ideas for Contributions

Not sure where to start? Check the [README's Contributing section](README.md#contributing) for ideas:

- Alternative screenshot methods (eliminate Xcode dependency)
- Linux/Windows support
- Web UI with live screenshot feed
- Multi-TV support
- Voice control mode
- Screenshot caching / diff detection

Or browse the [Issues](https://github.com/akivasolutions/clawtv/issues) for bugs and feature requests.

## Questions?

Open an issue or start a discussion — we're happy to help!

### README.md

# ClawTV

**AI-powered Apple TV remote that can see your screen.**

Tell it what you want in plain English and it navigates any app autonomously using vision + remote control. No per-app APIs needed — it works with every app on your Apple TV.

```
python clawtv.py do "open Plex and play Fight Club"
```

ClawTV takes screenshots of your Apple TV, sends them to Claude's vision API to understand what's on screen, then sends remote commands to navigate — just like a person would. It repeats this see-think-act loop until it accomplishes your goal.

## Demo

```
$ python clawtv.py do "find Fight Club on Plex and play it"

--- Step 1 ---
  AI: {"action": "launch", "app": "com.plexapp.plex"}
  -> launched: com.plexapp.plex

--- Step 2 ---
  AI: {"action": "remote", "commands": ["up"]}
  -> up
  (sees Plex sidebar, Search is highlighted)

--- Step 3 ---
  AI: {"action": "remote", "commands": ["select"]}
  -> select
  (sees search screen with keyboard)

--- Step 4 ---
  AI: {"action": "type", "text": "fight club"}
  -> typed: fight club
  (sees search results)

--- Step 5 ---
  AI: {"action": "remote", "commands": ["down", "down"]}
  -> down -> down
  (Fight Club 1999 is highlighted)

--- Step 6 ---
  AI: {"action": "remote", "commands": ["select"]}
  -> select
  (sees movie details page — 1080p, 5.1, R rated)

--- Step 7 ---
  AI: {"action": "remote", "commands": ["select"]}
  -> select

  Done: Fight Club is now playing in 1080p
```

## How It Works

```
┌─────────────┐    screenshot    ┌─────────────┐    analyze     ┌─────────────┐
│  Apple TV    │ ──────────────> │   ClawTV     │ ────────────> │   Claude     │
│  (screen)    │ <────────────── │   (agent)    │ <──────────── │   (vision)   │
└─────────────┘  remote control  └─────────────┘   commands     └─────────────┘
```

1. **See** — Takes a screenshot of the Apple TV
2. **Think** — Sends the screenshot to Claude, which analyzes the UI and decides what to do
3. **Act** — Sends remote commands (navigate, select, type) via pyatv
4. **Repeat** — Takes another screenshot to verify, continues until the goal is met

## Screenshot Methods

ClawTV supports three screenshot capture methods:

| Method | Speed | Requirements | DRM Apps |
|--------|-------|-------------|----------|
| **QuickTime** (default) | ~0.6s | QuickTime Player, pyobjc-framework-Quartz | Black screen — DRM apps kill the mirror |
| **Lookout** | ~0.1s | [Lookout tvOS app](https://github.com/akivasolutions/lookout-tvos) on Apple TV | Only captures Lookout's own UI |
| **Xcode** (legacy) | ~2.5s | Xcode Devices window open | Works with all apps |

### QuickTime (recommended)

Uses QuickTime Player's wireless mirroring + `screencapture -l` to capture a specific window by CGWindowID. Fastest method, no Xcode needed.

**First-time setup:**
1. Run `python clawtv.py screenshot --method quicktime`
2. QuickTime opens and selects your Apple TV as video source
3. Accept the AirPlay pairing on your Apple TV (one-time PIN)
4. Subsequent runs reuse the existing mirror instantly

**DRM limitation:** Apps that enforce HDCP (YouTube, Netflix, Disney+, HBO Max) will terminate the AirPlay mirror entirely. When this happens, ClawTV auto-detects the disconnection and falls back to Xcode in `auto` mode. Plex (local media), Settings, and the home screen work fine.

### Lookout

Fetches screenshots over HTTP from the [Lookout tvOS app](https://github.com/akivasolutions/lookout-tvos) running on your Apple TV. Fastest possible method (~100ms) but only captures Lookout's own UI — not other apps.

### Xcode (legacy)

Automates the "Take Screenshot" button in Xcode's Devices window via AppleScript. Slower but works universally with all apps including DRM-protected ones.

### Configuration

Set a default method in `~/.clawtv/config.json`:

```json
{
  "screenshot_method": "auto"
}
```

Values: `auto` (default — tries quicktime → lookout → xcode), `quicktime`, `lookout`, `xcode`

Override per-command: `python clawtv.py screenshot --method xcode`

## Requirements

- **macOS** (uses AppleScript for automation)
- **Apple TV 4K** (gen 2 or later, tvOS 16+) on the same network as your Mac
- **Python 3.9+**
- **Anthropic API key** for Claude vision (`claude-sonnet-4-5-20250929`)

For QuickTime method: `pip install pyobjc-framework-Quartz`
For Xcode method: Xcode installed (free from Mac App Store)

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Pair with your Apple TV (remote control)

```bash
python clawtv.py pair
```

This scans your network, finds your Apple TV, and pairs over the Companion protocol. You'll enter a 4-digit PIN displayed on your TV. Credentials are saved to `~/.clawtv/config.json`.

### 3. Set up screenshots

**QuickTime (recommended):** Just run `python clawtv.py screenshot` — it sets up automatically. Accept the AirPlay pairing on your TV the first time.

**Xcode (fallback):** One-time setup:

1. On your Apple TV: **Settings > Privacy & Security** — enable "Share with App Devs"
2. Then go to **Settings > Remotes and Devices > Remote App and Devices**
3. On your Mac, open Xcode and press **Cmd+Shift+2** (Devices and Simulators)
4. Your Apple TV appears in the sidebar — click to pair, enter the code shown on TV
5. Keep the Xcode Devices window open while using ClawTV

### 4. Set your API key

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

## Usage

### AI Agent Mode

Tell ClawTV what you want and it figures out the rest:

```bash
python clawtv.py do "open Plex and play Fight Club"
python clawtv.py do "search for Stranger Things on Netflix"
python clawtv.py do "open YouTube and find lo-fi beats"
python clawtv.py do "go to settings and turn on subtitles"
python clawtv.py do "open Spotify and play my liked songs"
```

### Manual Commands

```bash
# Remote control — send one or more commands
python clawtv.py cmd up
python clawtv.py cmd down down right select
python clawtv.py cmd select sleep:1.5 down    # with timing

# Type into a focused search/text field
python clawtv.py type "breaking bad"

# Launch an app by bundle ID
python clawtv.py launch com.plexapp.plex

# Take a screenshot (auto-detect best method)
python clawtv.py screenshot
python clawtv.py screenshot --method quicktime
python clawtv.py screenshot --method xcode

# See what's currently playing
python clawtv.py playing

# List all installed apps with bundle IDs
python clawtv.py apps

# Scan for Apple TVs on your network
python clawtv.py scan
```

### Common App Bundle IDs

| App | Bundle ID |
|-----|-----------|
| Plex | `com.plexapp.plex` |
| YouTube | `com.google.ios.youtube` |
| HBO Max | `com.wbd.stream` |
| Prime Video | `com.amazon.aiv.AIVApp` |
| Apple TV | `com.apple.TVWatchList` |
| Spotify | `com.spotify.client` |
| ESPN | `com.espn.ScoreCenter` |
| Twitch | `tv.twitch` |
| Pluto TV | `tv.pluto.ios` |
| NFL | `com.nfl.gamecenter` |

Run `python clawtv.py apps` for the full list on your device.

## Why ClawTV?

**Every other smart TV solution requires per-app API integrations.** Plex has an API. Netflix doesn't. YouTube has one but it's limited. HomeKit can turn the TV on but can't navigate menus.

ClawTV doesn't care what app you're using. It looks at the screen and figures it out, just like you would with a remote in your hand. This means it works with:

- Plex, Netflix, Hulu, HBO Max, Disney+, Prime Video
- YouTube, Twitch, Spotify, Apple Music
- Apple TV+, Fitness+, Podcasts
- Settings, App Store — literally any app

## Architecture

```
clawtv.py            — Single-file CLI: pairing, remote, screenshots, AI agent
~/.clawtv/
  config.json        — Device pairing credentials + screenshot_method setting
  screenshots/       — Screenshot history (timestamped PNGs)
```

**Stack:**
- [pyatv](https://github.com/postlund/pyatv) — Apple TV remote control (Companion protocol)
- [QuickTime Player](https://support.apple.com/guide/quicktime-player/) — AirPlay mirror for screenshots (primary)
- [Xcode](https://developer.apple.com/xcode/) — Developer device screenshots via AppleScript (fallback)
- [Claude](https://www.anthropic.com/) — Vision + reasoning for autonomous UI navigation

**Companion project:** [Lookout](https://github.com/akivasolutions/lookout-tvos) — tvOS app with built-in screenshot server

## Limitations

- **macOS only** — Requires QuickTime or Xcode for screenshots
- **DRM apps blank QuickTime mirror** — YouTube, Netflix, Disney+, HBO Max enforce HDCP which kills the AirPlay session. Use Xcode method for these apps.
- **~0.6-2.5s per screenshot** — QuickTime is fast, Xcode is slower. Plus API round-trip time.
- **Screenshots, not video** — Works frame-by-frame, not real-time (sufficient for navigation)
- **First-time QuickTime pairing is manual** — You need to accept the AirPlay PIN on your TV once

## Cost Notice

ClawTV uses Claude's API for vision and reasoning — **every see-think-act loop costs money**. Each step sends a screenshot to the API, so a task that takes 10 steps = 10 API calls.

To prevent runaway costs, `MAX_STEPS` defaults to **20** per command. A typical task costs a few cents, but complex navigation can add up.

**Tip:** Use manual commands (`cmd`, `type`, `launch`) when you know exactly what to do — they skip the AI and cost nothing.

## Contributing

PRs welcome! Some ideas:

- [ ] Linux/Windows support via alternative screenshot tools
- [ ] Voice control mode (Whisper STT + ClawTV)
- [ ] Web UI with live screenshot feed
- [ ] Multi-TV support (manage multiple Apple TVs)
- [ ] App-specific fast paths (use Plex API for search, etc.)
- [ ] Screenshot caching / diff detection (skip redundant API calls)
- [ ] Smart DRM detection (auto-switch to Xcode when mirror drops)

## License

MIT — see [LICENSE](LICENSE)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akivasolutions",
  "slug": "clawtv",
  "displayName": "ClawTV",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771046600608,
    "commit": "https://github.com/openclaw/skills/commit/6bdcdc086c82249d363f425620a4009b3931903e"
  },
  "history": []
}
```

### clawtv.py

```python
#!/usr/bin/env python3
"""
ClawTV — AI-powered Apple TV remote that can see your screen.

Tell it what you want in plain English and it navigates any app autonomously
using vision + remote control. No per-app APIs needed.

Requirements:
    - macOS with pyatv installed (pip install pyatv)
    - Anthropic API key (ANTHROPIC_API_KEY env var)
    - One of: QuickTime Player, Lookout tvOS app, or Xcode for screenshots

Usage:
    python clawtv.py pair                          # Discover and pair with your Apple TV
    python clawtv.py screenshot                    # Take a screenshot (auto-detect method)
    python clawtv.py screenshot --method quicktime # Use QuickTime mirroring
    python clawtv.py screenshot --method lookout   # Use Lookout tvOS app
    python clawtv.py screenshot --method xcode     # Use Xcode Devices (legacy)
    python clawtv.py cmd <action>                  # Send a remote command
    python clawtv.py type <text>                   # Type text into a search field
    python clawtv.py disconnect                    # Stop QuickTime mirror (restore TV audio + remove red border)
    python clawtv.py do "<goal>"                   # AI agent mode

    python clawtv.py plex play "Movie"             # Play directly via Plex API (no vision needed)
    python clawtv.py plex play "Show" -s 2 -e 6    # Play specific episode
    python clawtv.py plex search "query"            # Search Plex library
    python clawtv.py plex clients                   # List Plex clients
    python clawtv.py plex libraries                 # List Plex libraries
"""

import asyncio
import glob
import json
import os
import subprocess
import sys
import time

import pyatv

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

CONFIG_PATH = os.path.expanduser("~/.clawtv/config.json")
SCREENSHOT_DIR = os.path.expanduser("~/.clawtv/screenshots")


def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH) as f:
            return json.load(f)
    return {}


def save_config(cfg):
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump(cfg, f, indent=2)


# ---------------------------------------------------------------------------
# Discovery & Pairing
# ---------------------------------------------------------------------------

async def discover():
    """Scan the local network for Apple TVs."""
    print("Scanning for Apple TVs...")
    atvs = await pyatv.scan(asyncio.get_event_loop())
    if not atvs:
        print("No Apple TVs found on the network.")
        return []
    for i, atv in enumerate(atvs):
        print(f"  [{i}] {atv.name}  ({atv.address})  {atv.device_info.model_str}")
    return atvs


async def pair_device(atv_conf):
    """Pair with an Apple TV using the Companion protocol."""
    pairing = await pyatv.pair(atv_conf, pyatv.Protocol.Companion, asyncio.get_event_loop())
    await pairing.begin()
    pin = input("Enter the PIN shown on your Apple TV: ").strip()
    pairing.pin(int(pin))
    await pairing.finish()
    if pairing.has_paired:
        print(f"Paired successfully with {atv_conf.name}!")
        return pairing.service.credentials
    else:
        print("Pairing failed.")
        return None


async def cmd_pair():
    """Interactive discovery and pairing flow."""
    atvs = await discover()
    if not atvs:
        return

    if len(atvs) == 1:
        idx = 0
    else:
        idx = int(input("Select a device [number]: "))

    atv = atvs[idx]
    credentials = await pair_device(atv)
    if credentials:
        cfg = load_config()
        cfg["device"] = {
            "name": atv.name,
            "identifier": atv.all_identifiers[0],
            "address": str(atv.address),
            "credentials": credentials,
        }
        save_config(cfg)
        print(f"Saved to {CONFIG_PATH}")


# ---------------------------------------------------------------------------
# Connection helper
# ---------------------------------------------------------------------------

async def connect():
    """Connect to the configured Apple TV. Returns (atv, config)."""
    cfg = load_config()
    device = cfg.get("device")
    if not device:
        print("No device configured. Run: clawtv pair")
        sys.exit(1)

    atvs = await pyatv.scan(asyncio.get_event_loop(), identifier=device["identifier"])
    if not atvs:
        print(f"Apple TV '{device['name']}' not found on the network.")
        sys.exit(1)

    atv_conf = atvs[0]
    atv_conf.set_credentials(pyatv.Protocol.Companion, device["credentials"])
    atv = await pyatv.connect(atv_conf, asyncio.get_event_loop())
    return atv


# ---------------------------------------------------------------------------
# Remote Control
# ---------------------------------------------------------------------------

REMOTE_COMMANDS = [
    "up", "down", "left", "right", "select", "menu", "home",
    "play", "pause", "play_pause", "next", "previous",
    "volume_up", "volume_down", "top_menu",
]


async def cmd_remote(commands):
    """Send one or more remote control commands."""
    atv = await connect()
    try:
        rc = atv.remote_control
        for cmd in commands:
            if cmd.startswith("sleep:"):
                await asyncio.sleep(float(cmd.split(":")[1]))
                continue
            action = getattr(rc, cmd, None)
            if action:
                await action()
                print(f"  -> {cmd}")
            else:
                print(f"  !! Unknown command: {cmd}")
            await asyncio.sleep(0.3)
    finally:
        atv.close()


async def cmd_type(text):
    """Type text using the Apple TV keyboard API."""
    atv = await connect()
    try:
        await atv.keyboard.text_set(text)
        print(f"  -> typed: {text}")
    finally:
        atv.close()


async def cmd_launch(app_id):
    """Launch an app by bundle ID."""
    atv = await connect()
    try:
        await atv.apps.launch_app(app_id)
        print(f"  -> launched: {app_id}")
    finally:
        atv.close()


async def cmd_app_list():
    """List installed apps."""
    atv = await connect()
    try:
        apps = await atv.apps.app_list()
        for app in sorted(apps, key=lambda a: a.name):
            print(f"  {app.name:40s}  {app.identifier}")
    finally:
        atv.close()


async def cmd_playing():
    """Show what's currently playing."""
    atv = await connect()
    try:
        playing = await atv.metadata.playing()
        print(f"  State:  {playing.device_state}")
        print(f"  Title:  {playing.title}")
        print(f"  Type:   {playing.media_type}")
        if playing.position:
            print(f"  Pos:    {playing.position}s / {playing.total_time}s")
    finally:
        atv.close()


# ---------------------------------------------------------------------------
# Plex Direct Control
# ---------------------------------------------------------------------------

def _plex_connect():
    """Connect to the Plex server using config credentials."""
    try:
        from plexapi.server import PlexServer
    except ImportError:
        print("Install plexapi: pip install plexapi")
        sys.exit(1)

    cfg = load_config()
    url = cfg.get("plex_url")
    token = cfg.get("plex_token")
    if not url or not token:
        print("Configure Plex in ~/.clawtv/config.json:")
        print('  "plex_url": "http://192.168.86.X:32400"')
        print('  "plex_token": "your-token"')
        sys.exit(1)

    return PlexServer(url, token)


def _plex_get_client(plex):
    """Get the configured Plex client. Tries local GDM first, then cloud resources."""
    cfg = load_config()
    client_name = cfg.get("plex_client", "Apple TV")
    # Try local GDM discovery first
    try:
        return plex.client(client_name)
    except Exception:
        pass

    # Fallback: find via MyPlex account resources (cloud discovery)
    try:
        account = plex.myPlexAccount()
        for res in account.resources():
            if "player" in res.provides and res.name == client_name:
                print(f"  Found '{client_name}' via cloud discovery")
                return res.connect()
    except Exception:
        pass

    # Last resort: list what's available
    clients = plex.clients()
    if clients:
        names = [c.title for c in clients]
        print(f"Client '{client_name}' not found. Available: {', '.join(names)}")
    else:
        # Check cloud too
        try:
            account = plex.myPlexAccount()
            players = [r for r in account.resources() if "player" in r.provides]
            if players:
                names = [r.name for r in players]
                print(f"Client '{client_name}' not found. Available (cloud): {', '.join(names)}")
            else:
                print(f"No Plex clients found. Is the Plex app open on '{client_name}'?")
        except Exception:
            print(f"No Plex clients found. Is the Plex app open on '{client_name}'?")
    sys.exit(1)


def cmd_plex_play(query, season=None, episode=None, media_type=None):
    """Play content directly via Plex API — zero screenshots needed."""
    plex = _plex_connect()
    client = _plex_get_client(plex)

    # Search across all libraries
    results = plex.search(query)
    if not results:
        print(f"No results found for: {query}")
        return False

    # Filter by type if specified
    if media_type == "movie":
        results = [r for r in results if r.type == "movie"] or results
    elif media_type in ("show", "episode"):
        results = [r for r in results if r.type == "show"] or results

    item = results[0]
    print(f"  Found: {item.title} ({item.type})")

    # Navigate to specific episode if requested
    if season is not None and hasattr(item, 'season'):
        try:
            ep = item.season(int(season)).episode(int(episode or 1))
            print(f"  -> S{season:02d}E{(episode or 1):02d}: {ep.title}")
            item = ep
        except Exception as e:
            print(f"  Could not find S{season}E{episode}: {e}")
            return False

    # Play it
    try:
        client.playMedia(item)
        print(f"  -> Playing on {client.title}")
        return True
    except Exception as e:
        print(f"  Playback failed: {e}")
        return False


def cmd_plex_search(query):
    """Search Plex library and display results."""
    plex = _plex_connect()
    results = plex.search(query)
    if not results:
        print(f"No results for: {query}")
        return []

    for r in results[:15]:
        extra = ""
        if r.type == "movie" and hasattr(r, 'year') and r.year:
            extra = f" ({r.year})"
        elif r.type == "show" and hasattr(r, 'childCount'):
            extra = f" ({r.childCount} seasons)"
        elif r.type == "episode":
            extra = f" — S{r.parentIndex}E{r.index}"
        print(f"  [{r.type:8s}] {r.title}{extra}")
    return results


def cmd_plex_clients():
    """List available Plex clients."""
    plex = _plex_connect()
    clients = plex.clients()
    if not clients:
        print("No active Plex clients found.")
        return
    for c in clients:
        print(f"  {c.title:30s}  {c.product}  ({c.platform})")


def cmd_plex_libraries():
    """List Plex libraries."""
    plex = _plex_connect()
    for section in plex.library.sections():
        print(f"  {section.title:30s}  [{section.type}]  {section.totalSize} items")


# ---------------------------------------------------------------------------
# Screenshot
# ---------------------------------------------------------------------------

def _get_quicktime_window_id():
    """
    Find the CGWindowID of a QuickTime Player window that's mirroring Apple TV.
    Uses CGWindowListCopyWindowInfo via Python's objc bridge.
    Returns the window ID (int) or None.
    """
    try:
        import Quartz
    except ImportError:
        print("QuickTime method requires pyobjc-framework-Quartz: pip install pyobjc-framework-Quartz")
        return None

    window_list = Quartz.CGWindowListCopyWindowInfo(
        Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements,
        Quartz.kCGNullWindowID,
    )
    for win in window_list:
        owner = win.get("kCGWindowOwnerName", "")
        name = win.get("kCGWindowName", "")
        if owner == "QuickTime Player" and name:
            return win.get("kCGWindowNumber")
    return None


def _ensure_quicktime_mirroring():
    """
    Start QuickTime mirroring of the Apple TV if not already running.
    Opens QuickTime → New Movie Recording → selects Apple TV as video source.
    Returns True if mirroring is active.
    """
    wid = _get_quicktime_window_id()
    if wid is not None:
        return True

    cfg = load_config()
    device = cfg.get("device", {})
    atv_name = device.get("name", "Apple TV")

    script = f'''
    tell application "QuickTime Player"
        activate
        delay 0.5
        set newDoc to new movie recording
        delay 1.5
    end tell

    -- Select Apple TV as camera source via accessibility
    tell application "System Events"
        tell process "QuickTime Player"
            set recordingWin to window "Movie Recording"
            -- Find the dropdown button by its description
            set allBtns to every button of recordingWin
            repeat with btn in allBtns
                if description of btn is "show capture device selection menu" then
                    click btn
                    delay 0.8
                    -- Look for the Apple TV in the popup menu
                    set menuItems to every menu item of menu 1 of btn
                    repeat with mi in menuItems
                        if name of mi contains "{atv_name}" then
                            click mi
                            delay 6
                            return true
                        end if
                    end repeat
                end if
            end repeat
        end tell
    end tell
    return false
    '''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"QuickTime setup failed: {result.stderr}")
        return False

    # Wait for the mirroring window to appear
    for _ in range(10):
        time.sleep(0.5)
        if _get_quicktime_window_id() is not None:
            return True

    print("QuickTime mirroring window did not appear.")
    return False


async def disconnect_quicktime():
    """
    Disconnect QuickTime mirroring and resume playback on the Apple TV.

    When QuickTime mirrors the Apple TV:
    - A red recording border appears on the TV screen
    - Audio is routed to the Mac instead of the TV

    Closing the recording document releases the AirPlay session. Playback pauses
    when the session drops, so we send play twice to resume it on the TV.
    """
    script = '''
        tell application "QuickTime Player"
            if (count of documents) > 0 then
                close every document saving no
            end if
        end tell
    '''
    result = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True, text=True,
    )
    if result.returncode == 0:
        print("  -> QuickTime mirror released, resuming playback...")
        # Playback pauses when AirPlay drops — double-play resumes it
        await asyncio.sleep(2)
        await cmd_remote(["play"])
        await asyncio.sleep(1)
        await cmd_remote(["play"])
        print("  -> Playback resumed on TV (audio + video restored)")
    else:
        print(f"  -> QuickTime disconnect failed: {result.stderr}")


def take_screenshot_quicktime():
    """
    Take a screenshot via QuickTime wireless mirroring + screencapture.

    How it works:
    1. QuickTime Player mirrors the Apple TV screen wirelessly
    2. screencapture -l <CGWindowID> captures that specific window instantly
    3. Works even if the window is behind other windows

    Requires:
        - QuickTime Player (comes with macOS)
        - Apple TV on the same WiFi network
        - pyobjc-framework-Quartz (pip install pyobjc-framework-Quartz)
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    # Ensure QuickTime is mirroring
    if not _ensure_quicktime_mirroring():
        print("Could not set up QuickTime mirroring.")
        return None

    # Get the window ID
    wid = _get_quicktime_window_id()
    if wid is None:
        print("QuickTime window not found.")
        return None

    # Capture the specific window
    ts = time.strftime("%Y%m%d_%H%M%S")
    dst = os.path.join(SCREENSHOT_DIR, f"atv_{ts}.png")
    result = subprocess.run(
        ["screencapture", "-l", str(wid), "-x", dst],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"screencapture failed: {result.stderr}")
        return None

    if not os.path.exists(dst):
        print("Screenshot file was not created.")
        return None

    # Validate: a real Apple TV mirror is at least 1280px wide.
    # If the QuickTime window is idle/disconnected (DRM killed the mirror),
    # the capture will be the small Movie Recording UI (~900px).
    try:
        result = subprocess.run(
            ["sips", "-g", "pixelWidth", dst],
            capture_output=True, text=True,
        )
        for line in result.stdout.splitlines():
            if "pixelWidth" in line:
                width = int(line.split(":")[-1].strip())
                if width < 1280:
                    print(f"QuickTime mirror disconnected (captured {width}px window, not Apple TV).")
                    print("A DRM-protected app (YouTube, Netflix, etc.) may have killed the mirror.")
                    os.remove(dst)
                    return None
    except Exception:
        pass  # sips check is best-effort

    return dst


def take_screenshot_xcode():
    """
    Take a screenshot of the paired Apple TV using Xcode's Devices window.

    Requires:
        - Xcode open with Devices and Simulators window (Cmd+Shift+2)
        - Apple TV paired as a developer device
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    # Record existing screenshots to detect the new one
    before = set(glob.glob(os.path.expanduser("~/Desktop/Screenshot*.png")))

    # Click the "Take Screenshot" button via AppleScript
    # First ensure Devices window is open and not minimized
    script = '''
    tell application "Xcode" to activate
    delay 0.3
    tell application "System Events"
        tell process "Xcode"
            -- Reopen Devices window if minimized or closed
            if not (exists window "Devices") then
                keystroke "2" using {command down, shift down}
                delay 1
            else if (value of attribute "AXMinimized" of window "Devices") is true then
                set value of attribute "AXMinimized" of window "Devices" to false
                delay 0.5
            end if
            click button "Take Screenshot" of scroll area 1 of splitter group 1 of splitter group 1 of window "Devices"
        end tell
    end tell
    '''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Screenshot failed: {result.stderr}")
        print("Make sure Xcode Devices window is open (Cmd+Shift+2) with the Apple TV selected.")
        return None

    # Wait for the new file to appear
    for _ in range(20):
        time.sleep(0.25)
        after = set(glob.glob(os.path.expanduser("~/Desktop/Screenshot*.png")))
        new_files = after - before
        if new_files:
            src = new_files.pop()
            # Move to our screenshot dir with a clean name
            ts = time.strftime("%Y%m%d_%H%M%S")
            dst = os.path.join(SCREENSHOT_DIR, f"atv_{ts}.png")
            os.rename(src, dst)
            return dst

    print("Timed out waiting for screenshot file.")
    return None


def take_screenshot_lookout():
    """
    Take a screenshot from a Lookout tvOS app running on the Apple TV.
    Uses the HTTP API: GET /screenshot on the Apple TV's IP.
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    cfg = load_config()
    device = cfg.get("device", {})
    address = device.get("address")
    if not address:
        print("No device configured. Run: clawtv pair")
        return None

    lookout_port = cfg.get("lookout_port", 8080)
    url = f"http://{address}:{lookout_port}/screenshot"

    try:
        import urllib.request
        ts = time.strftime("%Y%m%d_%H%M%S")
        dst = os.path.join(SCREENSHOT_DIR, f"atv_{ts}.png")
        urllib.request.urlretrieve(url, dst)
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            return dst
        print("Lookout returned empty screenshot.")
        return None
    except Exception as e:
        print(f"Lookout screenshot failed: {e}")
        return None


def take_screenshot(method=None):
    """
    Take a screenshot using the configured method.

    Methods:
        - quicktime: QuickTime wireless mirroring + screencapture (fastest, no Xcode)
        - lookout: HTTP fetch from Lookout tvOS app (no Mac needed after setup)
        - xcode: Xcode Devices window GUI automation (legacy fallback)
        - auto: try quicktime → lookout → xcode
    """
    if method is None:
        cfg = load_config()
        method = cfg.get("screenshot_method", "auto")

    if method == "quicktime":
        return take_screenshot_quicktime()
    elif method == "lookout":
        return take_screenshot_lookout()
    elif method == "xcode":
        return take_screenshot_xcode()
    elif method == "auto":
        # Try QuickTime first (fastest), then Lookout, then Xcode
        result = take_screenshot_quicktime()
        if result:
            return result
        result = take_screenshot_lookout()
        if result:
            return result
        return take_screenshot_xcode()
    else:
        print(f"Unknown screenshot method: {method}")
        return None


def cmd_screenshot(method=None):
    """Take a screenshot and print the path."""
    path = take_screenshot(method=method)
    if path:
        print(f"  -> saved: {path}")
    return path


# ---------------------------------------------------------------------------
# AI Agent Mode
# ---------------------------------------------------------------------------

def _compress_screenshot(path):
    """Always convert to JPEG at 800px wide, quality 50. Returns (bytes, media_type)."""
    jpeg_path = path.rsplit(".", 1)[0] + "_opt.jpg"
    subprocess.run(
        ["sips", "--resampleWidth", "800", "--setProperty", "format", "jpeg",
         "--setProperty", "formatOptions", "50", path, "--out", jpeg_path],
        capture_output=True,
    )
    if os.path.exists(jpeg_path):
        img_data = open(jpeg_path, "rb").read()
        os.remove(jpeg_path)
        return img_data, "image/jpeg"
    # Fallback: read original
    return open(path, "rb").read(), "image/png"


def _apply_sliding_window(messages, max_images=2):
    """Keep only the last N screenshots in messages; replace older ones with text summaries."""
    image_indices = []
    for i, msg in enumerate(messages):
        if isinstance(msg.get("content"), list):
            for block in msg["content"]:
                if block.get("type") == "image":
                    image_indices.append(i)
                    break

    # Remove images from older messages, keep text
    to_strip = image_indices[:-max_images] if len(image_indices) > max_images else []
    for i in to_strip:
        msg = messages[i]
        text_parts = [b.get("text", "") for b in msg["content"] if b.get("type") == "text"]
        messages[i] = {"role": "user", "content": " ".join(text_parts) + " [screenshot removed to save tokens]"}


async def cmd_do(goal):
    """
    AI agent mode: describe what you want and ClawTV figures it out.

    Uses Claude vision to analyze screenshots and decide which remote
    commands to send, repeating until the goal is accomplished.

    Optimizations:
    - Plex goals use direct API (zero vision calls)
    - Sliding window: only last 2 screenshots kept in context
    - All screenshots compressed to JPEG 800px q50
    - System prompt cached via cache_control
    - Haiku 4.5 for routine steps, Sonnet 4.5 when stuck
    - Skips redundant screenshots after sleep commands
    """
    # --- Plex smart routing: skip the entire vision loop ---
    goal_lower = goal.lower()
    plex_keywords = ["plex", "on plex", "in plex"]
    cfg = load_config()
    has_plex = cfg.get("plex_url") and cfg.get("plex_token")

    if has_plex and any(kw in goal_lower for kw in plex_keywords):
        print("  Plex goal detected — using direct API (no vision needed)")
        try:
            import anthropic
        except ImportError:
            print("Install the anthropic SDK: pip install anthropic")
            sys.exit(1)

        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print("Set ANTHROPIC_API_KEY environment variable.")
            sys.exit(1)

        client = anthropic.Anthropic(api_key=api_key)
        # One API call to parse the goal into structured Plex params
        parse_response = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=200,
            system="Extract Plex playback info from the user's request. Return JSON only.\n"
                   "Format: {\"query\": \"title\", \"type\": \"movie\"|\"episode\", \"season\": N|null, \"episode\": N|null}\n"
                   "Examples:\n"
                   "- \"play Fight Club on Plex\" -> {\"query\": \"Fight Club\", \"type\": \"movie\", \"season\": null, \"episode\": null}\n"
                   "- \"play Westworld S2E6\" -> {\"query\": \"Westworld\", \"type\": \"episode\", \"season\": 2, \"episode\": 6}\n"
                   "- \"play the office season 3 episode 10\" -> {\"query\": \"The Office\", \"type\": \"episode\", \"season\": 3, \"episode\": 10}",
            messages=[{"role": "user", "content": goal}],
        )
        try:
            import re
            raw = parse_response.content[0].text.strip()
            match = re.search(r'\{.*\}', raw, re.DOTALL)
            parsed = json.loads(match.group() if match else raw)
            print(f"  Parsed: {parsed}")
            success = cmd_plex_play(
                parsed["query"],
                season=parsed.get("season"),
                episode=parsed.get("episode"),
                media_type=parsed.get("type"),
            )
            if success:
                print("\n  Done: Playing via Plex direct API (2 API calls total)")
            else:
                print("\n  Plex direct play failed — falling back to vision loop")
                # Fall through to vision loop below
                has_plex = False
        except Exception as e:
            print(f"  Parse failed ({e}) — falling back to vision loop")
            has_plex = False

        if has_plex:
            return

    # --- Vision loop (for non-Plex apps or Plex fallback) ---
    try:
        import anthropic
        import base64
        import re
    except ImportError:
        print("Install the anthropic SDK: pip install anthropic")
        sys.exit(1)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Set ANTHROPIC_API_KEY environment variable.")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    SYSTEM = """You are ClawTV, an AI agent controlling an Apple TV via remote commands.
You can see the TV screen via screenshots and send commands to navigate.

Available actions (return as JSON):
- {"action": "remote", "commands": ["up"]}  — navigate (up/down/left/right/select/menu/home/play_pause)
- {"action": "type", "text": "search query"}  — type text when a search/text field is active
- {"action": "launch", "app": "com.plexapp.plex"}  — launch an app by bundle ID
- {"action": "plex_play", "query": "Fight Club", "type": "movie"}  — play via Plex API directly (instant, no navigation)
- {"action": "plex_play", "query": "Westworld", "type": "episode", "season": 2, "episode": 6}  — play specific episode
- {"action": "plex_search", "query": "matrix"}  — search Plex library (returns text results, no screenshot needed)
- {"action": "disconnect", "message": "reason"}  — disconnect QuickTime mirror (restores audio + removes red border on TV)
- {"action": "done", "message": "what was accomplished"}
- {"action": "fail", "message": "why it couldn't be completed"}

You can chain multiple remote commands: {"action": "remote", "commands": ["down", "down", "right", "select"]}
Use "sleep:N" between commands for timing: {"action": "remote", "commands": ["select", "sleep:1.5", "down"]}

IMPORTANT — Plex shortcuts:
- If the goal involves playing something on Plex, use "plex_play" immediately. It uses the Plex API to play
  content directly on the TV — no navigation, no screenshots, instant playback. Use this FIRST.
- Use "plex_search" to check what's available before playing.
- Only fall back to manual navigation if plex_play fails.

Navigation tips:
- GO SLOW. Send 1-2 commands at a time, then verify with the next screenshot.
- "menu" = back/cancel. "home" = Apple TV home screen. "select" = click/confirm.
- On screensavers, press "select" or "home" to wake up.
- Apple TV home screen: top row = "Continue Watching", middle = app dock, below = more apps.
- When on the Apple TV home screen, use "launch" to open apps directly instead of navigating.

Plex navigation (manual fallback only):
- Plex sidebar: Search > Home > Watchlist > Movies > TV Shows > Live TV > More > Settings
- From Plex home, go LEFT to enter sidebar, then UP/DOWN to pick a section, SELECT to enter.
- Search: navigate to Search in sidebar, select it, then navigate UP to the search input area.
  The keyboard API ("type" action) only works when the search text field is focused.
  You must be on the search screen AND have focus on the keyboard/input area.
- During playback, press DOWN to see chapter selection, playback settings, and technical details.
- "menu" during playback shows the movie details page. Another "menu" goes back to the previous screen.

General app patterns:
- Most streaming apps: search is in the top bar or sidebar
- Settings/options usually accessible via DOWN during playback
- Use "launch" with bundle IDs for fast app switching:
  Plex=com.plexapp.plex, YouTube=com.google.ios.youtube, Netflix (if installed),
  HBO=com.wbd.stream, Prime=com.amazon.aiv.AIVApp, Spotify=com.spotify.client

Handoff to human:
- When you start playing content for the user, use "disconnect" BEFORE "done".
  QuickTime mirroring causes a red border on the TV and steals audio to the Mac.
  Disconnecting releases the mirror and auto-resumes playback with audio on the TV.
- If you see a "Skip Intro" button on screen, click it (select) before disconnecting.
- Pattern: navigate → start playback → verify playing → skip intro if visible → disconnect → done

Rules:
- Analyze each screenshot carefully — identify what's highlighted/focused before acting
- Send minimal commands per step — it's better to take more steps than to overshoot
- After each action, you'll get a new screenshot to verify the result
- If something went wrong, use "menu" to back up and try again
- Always respond with a single JSON object, no markdown or explanation"""

    system_with_cache = [
        {"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}
    ]

    messages = [{"role": "user", "content": f"Goal: {goal}\n\nI'll show you the current screen."}]

    # Model routing: start with Haiku, escalate to Sonnet when stuck
    MODEL_HAIKU = "claude-haiku-4-5-20251001"
    MODEL_SONNET = "claude-sonnet-4-5-20250929"
    current_model = MODEL_HAIKU
    steps_without_progress = 0
    last_action_type = None

    MAX_STEPS = 20
    last_commands_had_sleep = False

    for step in range(MAX_STEPS):
        print(f"\n--- Step {step + 1} ({current_model.split('-')[1]}) ---")

        # Skip screenshot if last action was only a sleep command
        if last_commands_had_sleep and step > 0:
            print("  (reusing previous screenshot — last action was sleep)")
        else:
            # Take screenshot
            path = take_screenshot()
            if not path:
                print("Failed to take screenshot. Aborting.")
                return

            # Compress to JPEG 800px q50
            img_data, media_type = _compress_screenshot(path)
            img_b64 = base64.b64encode(img_data).decode()

            # Add screenshot to conversation
            messages.append({
                "role": "user",
                "content": [
                    {"type": "text", "text": f"Step {step + 1} screenshot:"},
                    {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": img_b64}},
                ]
            })

        # Apply sliding window — keep only last 2 screenshots
        _apply_sliding_window(messages, max_images=2)

        # Ask Claude what to do
        response = client.messages.create(
            model=current_model,
            max_tokens=500,
            system=system_with_cache,
            messages=messages,
        )

        reply = response.content[0].text.strip()
        print(f"  AI: {reply}")
        messages.append({"role": "assistant", "content": reply})

        # Parse action
        try:
            action = json.loads(reply)
        except json.JSONDecodeError:
            match = re.search(r'\{.*\}', reply, re.DOTALL)
            if match:
                action = json.loads(match.group())
            else:
                print("  !! Couldn't parse AI response")
                steps_without_progress += 1
                continue

        # Track progress for model escalation
        action_type = action.get("action")
        if action_type == last_action_type and action_type == "remote":
            steps_without_progress += 1
        else:
            steps_without_progress = 0
        last_action_type = action_type

        # Escalate to Sonnet if stuck (3+ steps without clear progress)
        if steps_without_progress >= 3 and current_model == MODEL_HAIKU:
            print("  ** Escalating to Sonnet (stuck detected)")
            current_model = MODEL_SONNET
            steps_without_progress = 0

        # Check if last remote commands were only sleep
        last_commands_had_sleep = False
        if action_type == "remote":
            cmds = action.get("commands", [])
            last_commands_had_sleep = all(c.startswith("sleep:") for c in cmds)

        # Execute
        if action["action"] == "done":
            print(f"\n  Done: {action['message']}")
            return
        elif action["action"] == "fail":
            print(f"\n  Failed: {action['message']}")
            return
        elif action["action"] == "disconnect":
            await disconnect_quicktime()
        elif action["action"] == "remote":
            await cmd_remote(action["commands"])
        elif action["action"] == "type":
            await cmd_type(action["text"])
        elif action["action"] == "launch":
            await cmd_launch(action["app"])
        elif action["action"] == "plex_play":
            success = cmd_plex_play(
                action["query"],
                season=action.get("season"),
                episode=action.get("episode"),
                media_type=action.get("type"),
            )
            if success:
                # Add result as text (no screenshot needed)
                messages.append({"role": "user", "content": "Plex playback started successfully."})
            else:
                messages.append({"role": "user", "content": "Plex direct play failed. Try manual navigation."})
        elif action["action"] == "plex_search":
            results = cmd_plex_search(action["query"])
            summary = "\n".join(f"  [{r.type}] {r.title}" for r in results[:10]) if results else "No results."
            messages.append({"role": "user", "content": f"Plex search results:\n{summary}"})
        else:
            print(f"  !! Unknown action: {action['action']}")

        # Brief pause before next screenshot
        await asyncio.sleep(1)

    print("\n  Reached max steps without completing goal.")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)

    cmd = sys.argv[1]

    if cmd == "pair":
        asyncio.run(cmd_pair())
    elif cmd == "scan":
        asyncio.run(discover())
    elif cmd == "screenshot":
        method = None
        if "--method" in sys.argv:
            idx = sys.argv.index("--method")
            if idx + 1 < len(sys.argv):
                method = sys.argv[idx + 1]
        cmd_screenshot(method=method)
    elif cmd == "cmd":
        if len(sys.argv) < 3:
            print(f"Available commands: {', '.join(REMOTE_COMMANDS)}")
            sys.exit(1)
        asyncio.run(cmd_remote(sys.argv[2:]))
    elif cmd == "type":
        if len(sys.argv) < 3:
            print("Usage: clawtv type <text>")
            sys.exit(1)
        asyncio.run(cmd_type(" ".join(sys.argv[2:])))
    elif cmd == "launch":
        if len(sys.argv) < 3:
            print("Usage: clawtv launch <bundle_id>")
            sys.exit(1)
        asyncio.run(cmd_launch(sys.argv[2]))
    elif cmd == "disconnect":
        asyncio.run(disconnect_quicktime())
    elif cmd == "apps":
        asyncio.run(cmd_app_list())
    elif cmd == "playing":
        asyncio.run(cmd_playing())
    elif cmd == "plex":
        if len(sys.argv) < 3:
            print("Usage: clawtv plex <play|search|clients|libraries> [args]")
            sys.exit(1)
        subcmd = sys.argv[2]
        if subcmd == "play":
            if len(sys.argv) < 4:
                print('Usage: clawtv plex play "Movie Name" [-s SEASON -e EPISODE]')
                sys.exit(1)
            query = sys.argv[3]
            season = episode = None
            args = sys.argv[4:]
            for i, a in enumerate(args):
                if a in ("-s", "--season") and i + 1 < len(args):
                    season = int(args[i + 1])
                elif a in ("-e", "--episode") and i + 1 < len(args):
                    episode = int(args[i + 1])
            cmd_plex_play(query, season=season, episode=episode)
        elif subcmd == "search":
            if len(sys.argv) < 4:
                print('Usage: clawtv plex search "query"')
                sys.exit(1)
            cmd_plex_search(sys.argv[3])
        elif subcmd == "clients":
            cmd_plex_clients()
        elif subcmd == "libraries":
            cmd_plex_libraries()
        else:
            print(f"Unknown plex command: {subcmd}")
            sys.exit(1)
    elif cmd == "do":
        if len(sys.argv) < 3:
            print('Usage: clawtv do "play Fury on Plex in 4K"')
            sys.exit(1)
        asyncio.run(cmd_do(" ".join(sys.argv[2:])))
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
pyatv>=0.15.0
anthropic>=0.40.0
plexapi>=4.15.0
pyobjc-framework-Quartz>=10.0  # optional: QuickTime screenshot method
```

