---
name: chromecast-with-google-tv
description: Cast YouTube videos, Tubi TV show episodes, and TV show episodes from other video streaming apps via ADB to Chromecast with Android TV (Chromecast 4K supported, Google TV Streamer support is unknown)
metadata: {"openclaw":{"os":["darwin","linux"],"requires":{"bins":["adb","scrcpy","uv","yt-api"]},"install":[{"id":"brew-adb","kind":"brew","cask":"android-platform-tools","bins":["adb"],"label":"Install adb (android-platform-tools)"},{"id":"brew-scrcpy","kind":"brew","formula":"scrcpy","bins":["scrcpy"],"label":"Install scrcpy"},{"id":"brew-uv","kind":"brew","formula":"uv","bins":["uv"],"label":"Install uv"},{"id":"go-yt-api","kind":"go","module":"github.com/nerveband/youtube-api-cli/cmd/yt-api@latest","bins":["yt-api"],"label":"Install yt-api (go)"}]}}
---

# Chromecast with Google TV control

Use this skill when I ask to cast YouTube or Tubi video content, play or pause Chromecast media playback, check if the Chromecast is online, launch episodic content in another streaming app via global search fallback, or pair with a Chromecast device for the first time.

## Setup

This skill runs with `uv`, `adb`, `yt-api`, and `scrcpy` in the PATH. No venv required.

- Ensure `uv`, `adb`, `yt-api`, and `scrcpy` are available in the PATH.
- Use `./run` as a convenience wrapper around `uv run google_tv_skill.py`.

### First-time pairing

Before using this skill, you must pair your Chromecast with ADB wireless debugging:

1. Enable Developer Options on the Chromecast (Settings > System > About > tap "Android TV OS build" 7 times)
2. Enable USB debugging and Wireless debugging in Developer options
3. Use the `pair` command to pair with the pairing code shown on screen:
   - `./run pair --show-instructions` - Display detailed pairing instructions
   - `./run pair --pairing-ip <IP> --pairing-port <PORT> --pairing-code <CODE>` - Perform pairing

After pairing once, you can use the connection port shown on the Wireless debugging screen for all other commands.

## Capabilities

This skill provides a small CLI wrapper around ADB to control a Google TV device. It exposes the following subcommands:

- pair: pair with Chromecast using wireless debugging (first-time setup)
- status: show adb devices output
- play <query_or_id_or_url>: play content via YouTube, Tubi, or global-search fallback.
- pause: send media pause
- resume: send media play

### Usage examples

`./run pair --show-instructions`

`./run pair --pairing-ip 192.168.1.100 --pairing-port 12345 --pairing-code 123456`

`./run status --device 192.168.4.64 --port 5555`

`./run play "7m714Ls29ZA" --device 192.168.4.64 --port 5555`

`./run play "family guy" --app hulu --season 3 --episode 4 --device 192.168.4.64 --port 5555`

`./run pause --device 192.168.4.64 --port 5555`

### Device selection and env overrides

- You can pass --device (IP) and --port on the CLI.
- Alternatively, set CHROMECAST_HOST and CHROMECAST_PORT environment variables to override defaults.
- If you provide only --device or only --port, the script will use the cached counterpart when available; otherwise it will error.
- The script caches the last successful IP:PORT to `.last_device.json` in the skill folder and will use that cache if no explicit device is provided.
- If no explicit device is provided and no cache exists, the script will attempt ADB mDNS service discovery and use the first IP:PORT it finds.
- IMPORTANT: This skill does NOT perform any port probing or scanning. It will only attempt an adb connect to the explicit port provided or the cached port.

### YouTube handling

- If you provide a YouTube video ID or URL, the skill will launch the YouTube app directly via an ADB intent restricted to the YouTube package.
- The skill attempts to resolve titles/queries to a YouTube video ID using the `yt-api` CLI (in the PATH). If ID resolution fails, the skill will report failure.
- You can override the package name with `YOUTUBE_PACKAGE` (default `com.google.android.youtube.tv`).

### Tubi handling

- If you provide a Tubi https URL, the skill will send a VIEW intent with that URL (restricted to the Tubi package).
- If the canonical Tubi https URL is needed, the skill can look it up via web_search and supply it to this skill.
- You can override the package name with `TUBI_PACKAGE` (default `com.tubitv`).

### Global-search fallback for non-YouTube/Tubi

- If YouTube/Tubi resolution does not apply and you pass `--app` with another provider (for example `hulu`, `max`, `disney+`), the skill uses a Google TV global-search fallback.
- For this fallback, pass all three: `--app`, `--season`, and `--episode`.
- `scrcpy` must be installed and available in the PATH for this flow.
- The fallback starts `android.search.action.GLOBAL_SEARCH`, waits for the Series Overview UI, opens Seasons, picks season/episode, then confirms `Open in <app>` when available.
- Hulu profile-selection logic is intentionally not handled here.

### Pause / Resume

`./run pause`
`./run resume`

### Dependencies

- The script uses only the Python standard library (no pip packages required).
- The scripts run through `uv` to avoid PEP 668/system package constraints.
- The script expects `adb`, `scrcpy`, `uv`, and `yt-api` to be installed and available in the PATH.

### Caching and non-destructive defaults

- The script stores the last successful device (ip and port) in `.last_device.json` in the skill folder.
- It will not attempt port scanning; this keeps behavior predictable and avoids conflicts with Google's ADB port rotation.

### Troubleshooting

- If adb connect fails, run `adb connect IP:PORT` manually from your host to verify the current port.
- If adb connect is refused and you're running interactively, the script will prompt you for a new port and update `.last_device.json` on success.
- **Connection refused after pairing**: If connection is refused:
  - Verify Wireless debugging is still enabled on the Chromecast
  - The device may need to be re-paired if it was restarted or Wireless debugging was toggled off
  - The interactive prompt will offer options to retry with a different port or re-pair
  - Use `./run pair --show-instructions` for detailed setup steps

## Implementation notes

- The skill CLI code lives in `google_tv_skill.py` in this folder. It uses subprocess calls to `adb`, `scrcpy`, and `yt-api`, plus an internal global-search helper for fallback playback.
- For Tubi URL discovery, the assistant uses web_search to find canonical Tubi pages and pass the https URL to the skill.

## [Additional Markdown]

### AGENTS.md

# Repository Guidelines

## Project Structure & Module Organization
- `google_tv_skill.py`: primary CLI entrypoint for ADB connection management, content routing, and media controls.
- `play_show_via_global_search.py`: helper for Google TV UI automation after a device is already connected.
- `test_google_tv_skill.py`: unit tests for parsing, routing helpers, cache handling, and package/env behavior.
- `run`: wrapper script that validates `uv` and `adb`, then runs the CLI.
- `README.md`, `SKILL.md`, `CHANGELOG.md`: usage, skill behavior, and change history.
- `.last_device.json`: local device cache (`ip` + `port`); runtime artifact, not source.

## Build, Test, and Development Commands
- `./run status --device <ip> --port <port>`: verify ADB connectivity and visible devices.
- `./run play "<query_or_id_or_url>" --device <ip> --port <port>`: route playback to YouTube, Tubi, or fallback flow.
- `./run pause --device <ip> --port <port>` / `./run resume ...`: media transport controls.
- `uv run test_google_tv_skill.py`: run full unit suite.
- `uv run test_google_tv_skill.py -v`: verbose test output.
- `uv run test_google_tv_skill.py TestYouTubeIDExtraction`: run a focused test class.

## Coding Style & Naming Conventions
- Target Python 3.11+ and standard library-first implementation.
- Use 4-space indentation, snake_case for functions/variables, and UPPER_CASE for module constants.
- Keep CLI behavior in `google_tv_skill.py`; keep UI-keypress automation isolated in `play_show_via_global_search.py`.
- Prefer small, testable helpers (e.g., `extract_youtube_id`, `looks_like_tubi`) over inline logic.

## Testing Guidelines
- Framework: `unittest` (pytest-compatible execution is optional).
- Name tests with `test_` methods inside `Test...` classes.
- Add or update tests with every behavior change, especially parsing, fallback routing, and cache edge cases.
- Run the full suite locally before opening a PR.

## Commit & Pull Request Guidelines
- Follow existing conventional prefixes seen in history: `fix:`, `test:`, `docs:`.
- Keep commit subjects concise and imperative (example: `fix: handle subprocess timeout in global search helper`).
- PRs should include:
  - clear behavior summary,
  - test evidence (command + result),
  - any manual device validation performed for ADB/UI automation changes.

## Security & Configuration Tips
- Never commit real network details from `.last_device.json`.
- Use env vars (`CHROMECAST_HOST`, `CHROMECAST_PORT`, `YOUTUBE_PACKAGE`, `TUBI_PACKAGE`) instead of hardcoding local values.

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog (https://keepachangelog.com/en/1.1.0/)
and this project adheres to Semantic Versioning (https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-02-12

### Added

- `pair` command for ADB wireless pairing with Chromecast devices.
- `--show-instructions` flag for `pair` command to display detailed pairing setup guide.
- Interactive pairing flow when connection is refused with options to retry, pair, or view instructions.
- `adb_pair()` function to handle ADB wireless pairing.
- `print_pairing_instructions()` function to display step-by-step pairing guide.
- `prompt_for_pairing()` function to interactively guide users through pairing or port retry.
- Unit tests for ADB pairing functionality.

### Changed

- Updated `ensure_connected()` to offer pairing option when connection is refused in interactive mode.
- Enhanced `try_prompt_new_port()` to use new interactive pairing flow.
- Updated documentation in README.md and SKILL.md to include pairing prerequisites and instructions.
- Updated module docstring to document new pairing command.

## [1.0.1] - 2026-02-08

### Documentation

- Updated runtime requirements in `README.md` to require `adb`, `scrcpy`, `yt-api`, and `uv`.
- Updated `SKILL.md` metadata and setup/dependency notes to include `yt-api` installation and PATH requirements.
- Clarified fallback behavior notes in `SKILL.md`.

## [1.0.0] - 2026-02-07

### Fixed

- Improved ADB command execution and error handling in global search.
- Handled subprocess timeout in the global search helper.

### Documentation

- Updated `SKILL.md` description.
- Added `scrcpy` requirement and install helper metadata.

## [0.1.0] - 2026-02-06

- Initial release.

### README.md

# Chromecast with Google TV Skill

CLI tooling for controlling a Chromecast with Google TV over ADB. It plays YouTube or Tubi directly, and falls back to Google TV global search for other streaming apps.

## Requirements

- macOS/Linux host with `adb`, `scrcpy`, `yt-api`, and `uv` in your PATH
- Python 3.11+
- Chromecast with Google TV with Developer Options enabled and Wireless Debugging paired

## Setup

Before you can use this skill, you need to pair your Chromecast with ADB wireless debugging:

### First-time setup: Enable Wireless Debugging and Pair

1. **Enable Developer Options** on your Chromecast:
   - Navigate to Settings > System > About
   - Scroll down to "Android TV OS build"
   - Press SELECT on the build number 7 times
   - You'll see "You are now a developer!" message

2. **Enable USB Debugging and Wireless Debugging**:
   - Go back to Settings > System > Developer options
   - Turn ON "USB debugging"
   - Turn ON "Wireless debugging"

3. **Pair with pairing code**:
   - In Wireless debugging menu, select "Pair device with pairing code"
   - A dialog will show IP address, port, and a 6-digit pairing code
   - Use the `pair` command with these values:
   ```bash
   ./run pair --pairing-ip 192.168.1.100 --pairing-port 12345 --pairing-code 123456
   ```

4. **Get the connection port**:
   - After successful pairing, press BACK on the Chromecast remote
   - You'll see the Wireless debugging screen with IP address and port
   - Use these values for all other commands

**Note**: Pairing only needs to be done once. After pairing, you can connect directly using the device IP and connection port.

## Quick start

```bash
# Show pairing instructions
./run pair --show-instructions

# Pair with device (first time only)
./run pair --pairing-ip 192.168.1.100 --pairing-port 12345 --pairing-code 123456

# Once paired, use other commands
./run status --device 192.168.4.64 --port 5555
./run play "7m714Ls29ZA" --device 192.168.4.64 --port 5555
./run play "family guy" --app hulu --season 3 --episode 4 --device 192.168.4.64 --port 5555
./run pause --device 192.168.4.64 --port 5555
./run resume --device 192.168.4.64 --port 5555
```

## Commands

- `pair`: pair with Chromecast using wireless debugging (first-time setup)
- `status`: show `adb devices` output
- `play <query_or_id_or_url>`: play via YouTube, Tubi, or global-search fallback
- `pause`: send media pause
- `resume`: send media play

## Device selection

The CLI accepts `--device` (IP) and `--port` (ADB port).

- If only one of `--device` or `--port` is provided, the other is pulled from cache when available.
- If neither is provided, the tool uses the last successful device from `.last_device.json`.
- If no cache exists, it attempts ADB mDNS discovery and uses the first result.
- No port scanning is performed. Only explicit, cached, or mDNS-provided ports are tried.

## Content routing

1. If `play` looks like a YouTube ID or URL, it launches YouTube directly.
2. If it looks like a Tubi URL, it launches Tubi directly.
3. Otherwise it tries to resolve the query to a YouTube ID with `yt-api`.
4. If that fails and `--app`, `--season`, and `--episode` are provided, it uses global search.

## Global search fallback

Global search is implemented in [play_show_via_global_search.py](play_show_via_global_search.py). It expects the device to already be connected by the main CLI and only runs UI automation.

Use it by providing `--app`, `--season`, and `--episode` to `play`:

```bash
./run play "family guy" --app hulu --season 3 --episode 4 --device 192.168.4.64 --port 5555
```

## Environment variables

- `CHROMECAST_HOST`: default device IP
- `CHROMECAST_PORT`: default ADB port
- `YOUTUBE_PACKAGE`: YouTube app package override (default `com.google.android.youtube.tv`)
- `TUBI_PACKAGE`: Tubi app package override (default `com.tubitv`)

## Caching

The last successful device is stored in `.last_device.json` in this folder:

```json
{"ip": "192.168.4.64", "port": 5555}
```

## Tests

```bash
uv run test_google_tv_skill.py
uv run test_google_tv_skill.py -v
uv run test_google_tv_skill.py TestYouTubeIDExtraction
```

## Troubleshooting

- If `adb connect` fails, verify the current port: `adb connect IP:PORT`.
- If connection is refused while running interactively, the CLI will prompt for a new port and update the cache on success.
- **Connection refused after pairing**: If you get "connection refused" errors:
  - Verify Wireless debugging is still enabled on the Chromecast
  - The Chromecast may need to be re-paired if it was restarted or Wireless debugging was toggled off
  - Run the interactive prompt which will offer options to retry with a different port or re-pair
  - Alternatively, use `./run pair --show-instructions` to see detailed setup steps



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "antgly",
  "slug": "chromecast-with-google-tv",
  "displayName": "Chromecast With Google Tv",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770965672275,
    "commit": "https://github.com/openclaw/skills/commit/5c66424a8fbfe8919cc563fa8c86806bc82eff06"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770584583627,
      "commit": "https://github.com/openclaw/skills/commit/e4d98bb383411d811200c58d9874ee915164838d"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770510363131,
      "commit": "https://github.com/openclaw/skills/commit/23cea7dbbf1b9042ccb713382a91f767ee63ae46"
    }
  ]
}
```

### google_tv_skill.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

"""
google_tv_skill.py

Control Chromecast with Google TV and cast to it via ADB.

Usage:
  ./google_tv_skill.py status [--device IP] [--port PORT]
  ./google_tv_skill.py pair [--pairing-ip IP] [--pairing-port PORT] [--pairing-code CODE] [--save-to-cache] [--show-instructions]
  ./google_tv_skill.py play <query_or_id_or_url> [--device IP] [--port PORT]
  ./google_tv_skill.py pause [--device IP] [--port PORT]
  ./google_tv_skill.py resume [--device IP] [--port PORT]

Notes:
- Requires uv and adb on PATH; no venv required.
- Caches last successful IP:PORT to .last_device.json in the skill folder.
- Does NOT perform port scanning. It will attempt the explicit port passed or cached one.
- Pairing: Use `pair` command to perform ADB wireless pairing with your Chromecast. This is a prerequisite before connecting.
  - Use --show-instructions to display detailed setup guide.
  - After pairing, use the connection port shown on the Wireless debugging screen for other commands.
  - If connection is refused, the script will offer to retry or pair interactively (when running in a tty).
- YouTube: prefers resolving to a video ID using the yt-api CLI (calls `yt-api` on PATH). If an ID is obtained, it launches the YouTube app via ADB intent restricted to the YouTube package.
- Tubi: expects an https URL. The script will attempt a VIEW https intent restricted to the Tubi package.

Architecture:
- All ADB connection management and device discovery happens here.
- The global-search fallback (play_show_via_global_search.py) is a helper that receives an already-connected device address.
- The fallback only orchestrates UI automation via pre-established ADB connection.

Exit codes:
  0 success
  2 adb connect/connection error
  3 resolution (YouTube ID) failure
  4 adb command failure

"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterable, Optional, Sequence, Tuple
from urllib.parse import parse_qs, urlparse

SKILL_DIR = Path(__file__).resolve().parent
CACHE_FILE = SKILL_DIR / '.last_device.json'
ADB_TIMEOUT_SECONDS = 10
ADB_CONNECT_ATTEMPTS = 3
DEFAULT_YOUTUBE_PACKAGE = 'com.google.android.youtube.tv'
DEFAULT_TUBI_PACKAGE = 'com.tubitv'

YOUTUBE_ID_RE = re.compile(r'^[A-Za-z0-9_-]{6,}$')
YOUTUBE_HOSTS = {'youtube.com', 'www.youtube.com', 'm.youtube.com', 'music.youtube.com'}
YOUTUBE_SHORT_HOSTS = {'youtu.be', 'www.youtu.be'}

KEYCODE_MEDIA_PLAY = 126
KEYCODE_MEDIA_PAUSE = 127

def print_pairing_instructions():
    """Display instructions for enabling wireless debugging and pairing with Chromecast."""
    print("""
=== ADB Wireless Debugging & Pairing Instructions ===

To pair with your Chromecast with Google TV:

1. Enable Developer Options on your Chromecast:
   - Navigate to Settings > System > About
   - Scroll down to "Android TV OS build"
   - Press SELECT on the build number 7 times
   - You'll see "You are now a developer!" message

2. Enable USB Debugging and Wireless Debugging:
   - Go back to Settings > System > Developer options
   - Turn ON "USB debugging"
   - Turn ON "Wireless debugging"

3. Pair with pairing code:
   - In Wireless debugging menu, select "Pair device with pairing code"
   - A dialog will show:
     * IP address and port (e.g., 192.168.1.100:12345)
     * 6-digit pairing code
   - Use these values with the `pair` command:
     ./run pair --pairing-ip <IP> --pairing-port <PORT> --pairing-code <CODE>
   - Example:
     ./run pair --pairing-ip 192.168.1.100 --pairing-port 12345 --pairing-code 123456

4. Get the connection port:
   - After successful pairing, press BACK on the Chromecast remote
   - You'll see the Wireless debugging screen with IP address and port
   - This port is what you'll use for --port in other commands
   - Example: ./run status --device 192.168.1.100 --port <CONNECTION_PORT>

Note: Pairing only needs to be done once. After pairing, you can connect
directly using the device IP and connection port shown on the Wireless debugging screen.

If connection is refused, you may need to re-pair or verify that Wireless
debugging is still enabled on the Chromecast.
""")

def adb_pair(ip: str, port: int, code: str, timeout: int = ADB_TIMEOUT_SECONDS) -> Tuple[bool, str]:
    """
    Pair with a device using ADB wireless pairing.
    Returns (success, output_message).
    """
    addr = f"{ip}:{port}"
    cmd = ['adb', 'pair', addr, code]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = (p.stdout or '') + (p.stderr or '')
        # Treat adb's return code as the primary success indicator. The output may contain
        # phrases like "Successfully paired" or "paired to", but that is not required.
        success = p.returncode == 0
        return success, out
    except FileNotFoundError:
        return False, 'adb not found on PATH'
    except subprocess.TimeoutExpired:
        return False, f'adb pair timed out after {timeout} seconds'
    except Exception as e:
        return False, str(e)

def ensure_python3() -> bool:
    if sys.version_info[0] < 3:
        print('python3 is required. Please run with python3.')
        return False
    return True

def load_cache() -> Optional[dict]:
    if not CACHE_FILE.exists():
        return None
    try:
        data = json.loads(CACHE_FILE.read_text())
    except Exception:
        return None
    if not isinstance(data, dict):
        return None
    ip = data.get('ip')
    port = data.get('port')
    if not ip or port is None:
        return None
    try:
        port_int = int(port)
    except Exception:
        return None
    return {'ip': str(ip), 'port': port_int}

def save_cache(ip: str, port: int):
    try:
        CACHE_FILE.write_text(json.dumps({'ip': ip, 'port': int(port)}))
    except Exception as e:
        print(f'Failed to write cache: {e}')

def adb_available() -> bool:
    return bool(shutil.which('adb'))

def uv_available() -> bool:
    return bool(shutil.which('uv'))

def is_youtube_id(value: str) -> bool:
    return bool(YOUTUBE_ID_RE.fullmatch(value or ''))

def extract_youtube_id(value: str) -> Optional[str]:
    """
    Extract a YouTube video ID from an ID string or a YouTube URL.
    """
    if not value:
        return None
    value = value.strip()
    if is_youtube_id(value):
        return value

    try:
        parsed = urlparse(value)
    except Exception:
        return None

    if not parsed.scheme or not parsed.netloc:
        return None

    host = parsed.netloc.lower()
    if host in YOUTUBE_SHORT_HOSTS:
        candidate = parsed.path.lstrip('/').split('/')[0]
        return candidate if is_youtube_id(candidate) else None

    if host in YOUTUBE_HOSTS:
        if parsed.path in ('/watch', '/watch/'):
            qs = parse_qs(parsed.query or '')
            candidate = (qs.get('v') or [None])[0]
            if candidate and is_youtube_id(candidate):
                return candidate
        for prefix in ('/shorts/', '/embed/', '/live/'):
            if parsed.path.startswith(prefix):
                candidate = parsed.path[len(prefix):].split('/')[0]
                return candidate if is_youtube_id(candidate) else None
        if parsed.fragment:
            frag = parsed.fragment
            if frag.startswith('watch?'):
                qs = parse_qs(frag[len('watch?'):])
                candidate = (qs.get('v') or [None])[0]
                if candidate and is_youtube_id(candidate):
                    return candidate
    return None

def find_video_id(data) -> Optional[str]:
    """
    Walk a JSON-like structure and return the first plausible YouTube video id.
    """
    if isinstance(data, dict):
        for key in ('videoId', 'video_id', 'id'):
            val = data.get(key)
            if isinstance(val, str) and is_youtube_id(val):
                return val
            if isinstance(val, dict):
                nested = find_video_id(val)
                if nested:
                    return nested
        for val in data.values():
            nested = find_video_id(val)
            if nested:
                return nested
    elif isinstance(data, list):
        for item in data:
            nested = find_video_id(item)
            if nested:
                return nested
    return None

def yt_api_candidates() -> Iterable[str]:
    seen = set()
    path = shutil.which('yt-api')
    if path:
        seen.add(path)
        yield path

def run_adb(args: Sequence[str], device: Optional[str] = None, timeout: int = ADB_TIMEOUT_SECONDS) -> Tuple[int, str]:
    cmd = ['adb']
    if device:
        cmd += ['-s', device]
    cmd += list(args)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = (p.stdout or '') + (p.stderr or '')
        return p.returncode, out
    except FileNotFoundError:
        return 127, 'adb not found on PATH'
    except Exception as e:
        return 1, str(e)


def adb_shell(args: Sequence[str], device: Optional[str], timeout: int = ADB_TIMEOUT_SECONDS) -> Tuple[int, str]:
    return run_adb(['shell', *args], device, timeout=timeout)

def adb_intent_view(device: str, url: str, package: Optional[str] = None) -> Tuple[bool, str]:
    cmd = ['am', 'start', '-a', 'android.intent.action.VIEW', '-d', url]
    if package and package.strip():
        cmd += ['-p', package]
    code, out = adb_shell(cmd, device)
    return code == 0, out

def youtube_package() -> str:
    return (os.environ.get('YOUTUBE_PACKAGE') or DEFAULT_YOUTUBE_PACKAGE).strip()

def tubi_package() -> str:
    return (os.environ.get('TUBI_PACKAGE') or DEFAULT_TUBI_PACKAGE).strip()

def launch_global_search_show(
    show: str,
    season: int,
    episode: int,
    app_name: str,
    device: str,
) -> Tuple[bool, str]:
    """Launch global-search fallback with pre-verified device connection.
    
    Passes the already-connected device address to the fallback helper.
    The helper only orchestrates UI automation; all ADB connection logic
    remains in google_tv_skill.py.
    """
    script_path = SKILL_DIR / 'play_show_via_global_search.py'
    cmd = [
        'uv',
        'run',
        str(script_path),
        show,
        str(season),
        str(episode),
        '--device',
        device,
        '--app',
        app_name,
    ]
    try:
        p = subprocess.run(cmd, timeout=180)
    except subprocess.TimeoutExpired:
        return False, 'Global search helper timed out after 180 seconds'
    except Exception as e:
        return False, str(e)
    return p.returncode == 0, ''

def adb_connect(
    ip: str,
    port: int,
    timeout: int = ADB_TIMEOUT_SECONDS,
    attempts: int = ADB_CONNECT_ATTEMPTS,
) -> Tuple[bool, str]:
    """
    Attempt to adb connect with a small retry/backoff strategy.
    Returns (ok, output).
    """
    addr = f"{ip}:{port}"
    last_out = ''
    for attempt in range(1, attempts + 1):
        code, out = run_adb(['connect', addr], None, timeout=timeout)
        last_out = out
        if code == 127:
            return False, out
        ok = code == 0 and ('connected to' in out.lower() or 'already connected' in out.lower())
        if ok:
            return True, out
        # short exponential backoff (0.5s, 1s, 2s)
        if attempt < attempts:
            backoff = 0.5 * (2 ** (attempt - 1))
            try:
                time.sleep(backoff)
            except Exception:
                pass
    return False, last_out

def discover_mdns_device() -> Optional[dict]:
    code, out = run_adb(['mdns', 'services'])
    if code != 0:
        return None
    match = re.search(r'(\d+\.\d+\.\d+\.\d+):(\d+)', out)
    if not match:
        return None
    try:
        return {'ip': match.group(1), 'port': int(match.group(2))}
    except Exception:
        return None

def connection_refused(message: str) -> bool:
    if not message:
        return False
    lowered = message.lower()
    return (
        'connection refused' in lowered
        or 'refused' in lowered
        or 'failed to connect' in lowered
        or 'cannot connect' in lowered
    )

def prompt_for_port(ip: str) -> Optional[int]:
    if not sys.stdin.isatty():
        return None
    prompt = f'Enter new ADB port for {ip} (blank to cancel): '
    while True:
        try:
            value = input(prompt).strip()
        except EOFError:
            return None
        if not value:
            return None
        if value.isdigit():
            port = int(value)
            if 0 < port < 65536:
                return port
        print('Invalid port. Enter a number between 1 and 65535.')

def prompt_for_pairing(ip: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Prompt user to pair with the device when connection is refused.
    Returns (device_spec, error_message).
    """
    if not sys.stdin.isatty():
        return None, None

    print(f"\nConnection to {ip} refused. This may mean the device needs to be paired.")
    print("Options:")
    print("  1. Retry with a different port")
    print("  2. Pair with the device")
    print("  3. Show pairing instructions")
    print("  4. Cancel")

    while True:
        try:
            choice = input("Enter choice (1-4): ").strip()
        except EOFError:
            return None, None

        if choice == '1':
            # Retry with different port
            new_port = prompt_for_port(ip)
            if not new_port:
                return None, None
            ok, out = adb_connect(ip, new_port)
            if ok:
                save_cache(ip, new_port)
                return f"{ip}:{new_port}", None
            return None, f'adb connect failed (new port): {out.strip()}'

        elif choice == '2':
            # Pair with device
            print("\nEnter pairing details from Chromecast 'Pair device with pairing code' screen:")
            try:
                pairing_ip = input(f"Pairing IP address (default: {ip}): ").strip() or ip
                pairing_port_str = input("Pairing port: ").strip()
                if not pairing_port_str:
                    print("Pairing port is required.")
                    continue
                pairing_port = int(pairing_port_str)
                if not (1 <= pairing_port <= 65535):
                    print("Pairing port must be between 1 and 65535.")
                    continue
                pairing_code = input("6-digit pairing code: ").strip()
                if not pairing_code:
                    print("Pairing code is required.")
                    continue
            except (ValueError, EOFError):
                print("Invalid input.")
                continue

            print(f"Pairing with {pairing_ip}:{pairing_port}...")
            ok, out = adb_pair(pairing_ip, pairing_port, pairing_code)
            if ok:
                print("Successfully paired!")
                print("\nNow enter the connection port from the Wireless debugging screen")
                print("(press BACK on the Chromecast remote to see it):")
                try:
                    connect_port_str = input(f"Connection port: ").strip()
                    if not connect_port_str:
                        print("Connection port is required.")
                        continue
                    connect_port = int(connect_port_str)
                    if not (1 <= connect_port <= 65535):
                        print("Connection port must be between 1 and 65535.")
                        continue
                except ValueError:
                    print("Invalid port value.")
                    continue
                except EOFError:
                    print("Input cancelled.")
                    continue

                ok_connect, out_connect = adb_connect(pairing_ip, connect_port)
                if ok_connect:
                    save_cache(pairing_ip, connect_port)
                    return f"{pairing_ip}:{connect_port}", None
                print(f"Pairing succeeded but connection failed: {out_connect.strip()}")
                print("You can try a different connection port or select another option.")
                continue
            else:
                print(f"Pairing failed: {out.strip()}")
                print("Please verify the pairing code and try again.")
                continue

        elif choice == '3':
            # Show instructions
            print_pairing_instructions()
            continue

        elif choice == '4':
            # Cancel
            return None, None

        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")

def try_prompt_new_port(ip: str, message: str) -> Tuple[Optional[str], Optional[str]]:
    if not connection_refused(message):
        return None, None
    return prompt_for_pairing(ip)

def ensure_connected(ip: Optional[str], port: Optional[int]) -> Tuple[Optional[str], Optional[str]]:
    # Returns (device_spec, error_message)
    cache = load_cache()

    if ip and not port:
        if cache and cache['ip'] == ip:
            port = cache['port']
        else:
            return None, f'port required for device {ip} (no cached port available)'

    if port and not ip:
        if cache:
            ip = cache['ip']
        else:
            return None, 'device IP required when port is provided without cache'

    if not ip and not port:
        if cache:
            ip = cache['ip']
            port = cache['port']
        else:
            mdns_device = discover_mdns_device()
            if mdns_device:
                ip = mdns_device['ip']
                port = mdns_device['port']
            else:
                return None, 'no device specified and no cached device found'

    ok, out = adb_connect(ip, port)
    if ok:
        save_cache(ip, port)
        return f"{ip}:{port}", None

    # If connection failed and looks like a refused/timeout error, try mDNS rediscovery
    # before prompting the user. This handles cases where the device moved to a new IP
    # (e.g., after router restart or network change).
    if connection_refused(out):
        mdns_device = discover_mdns_device()
        if mdns_device:
            mdns_ip = mdns_device['ip']
            mdns_port = mdns_device['port']
            ok_mdns, out_mdns = adb_connect(mdns_ip, mdns_port)
            if ok_mdns:
                save_cache(mdns_ip, mdns_port)
                return f"{mdns_ip}:{mdns_port}", None

    prompted_device, prompt_err = try_prompt_new_port(ip, out)
    if prompted_device:
        return prompted_device, None
    if prompt_err:
        return None, prompt_err

    if cache and (cache['ip'], cache['port']) != (ip, port):
        ok2, out2 = adb_connect(cache['ip'], cache['port'])
        if ok2:
            return f"{cache['ip']}:{cache['port']}", None

        # For cached fallback, also try mDNS rediscovery if connection refused
        if connection_refused(out2):
            mdns_device = discover_mdns_device()
            if mdns_device:
                mdns_ip = mdns_device['ip']
                mdns_port = mdns_device['port']
                ok_mdns, out_mdns = adb_connect(mdns_ip, mdns_port)
                if ok_mdns:
                    save_cache(mdns_ip, mdns_port)
                    return f"{mdns_ip}:{mdns_port}", None

        prompted_device, prompt_err = try_prompt_new_port(cache['ip'], out2)
        if prompted_device:
            return prompted_device, None
        if prompt_err:
            return None, prompt_err

        return None, f'adb connect failed (explicit): {out.strip()} ; cached attempt: {out2.strip()}'

    return None, f'adb connect failed: {out.strip()}'

def status_cmd(args) -> int:
    device, err = ensure_connected(args.ip, args.port)
    if not device:
        if err:
            print(err)
        code, out = run_adb(['devices'])
        print(out.strip())
        return 2
    code, out = run_adb(['devices'])
    print(out.strip())
    return 0 if code == 0 else 4

def pair_cmd(args) -> int:
    """Handle the pair command to pair with a Chromecast device."""
    if args.show_instructions:
        print_pairing_instructions()
        return 0

    if not args.pairing_ip or not args.pairing_port or not args.pairing_code:
        print("Error: --pairing-ip, --pairing-port, and --pairing-code are required for pairing.")
        print("\nTo see pairing instructions, run: ./run pair --show-instructions")
        return 1

    print(f"Pairing with {args.pairing_ip}:{args.pairing_port}...")
    ok, out = adb_pair(args.pairing_ip, args.pairing_port, args.pairing_code)

    if ok:
        print("Successfully paired!")
        print("\nNext steps:")
        print("1. Press BACK on the Chromecast remote to return to Wireless debugging screen")
        print("2. Note the IP address and port shown on that screen")
        print("3. Use these values to connect:")
        print(f"   ./run status --device {args.pairing_ip} --port <CONNECTION_PORT>")

        # If cache should be updated with pairing IP and a chosen connection port
        if args.save_to_cache:
            if sys.stdin.isatty():
                try:
                    port_input = input("\nEnter connection port to save: ").strip()
                except EOFError:
                    port_input = ""

                if not port_input:
                    print("Connection port is required; cache was not updated.")
                    port = None
                else:
                    try:
                        port = int(port_input)
                        if not (1 <= port <= 65535):
                            print("Connection port must be between 1 and 65535; cache was not updated.")
                            port = None
                    except ValueError:
                        print("Invalid port value entered; cache was not updated.")
                        port = None

                if port is not None:
                    save_cache(args.pairing_ip, port)
                    print(f"\nSaved {args.pairing_ip}:{port} to cache.")
            else:
                print(
                    "\nNon-interactive session detected; skipping cache update. "
                    "Use --device and --port explicitly on future commands."
                )
        return 0
    else:
        print(f"Pairing failed: {out.strip()}")
        print("\nTroubleshooting:")
        print("- Verify the pairing code is correct (6 digits)")
        print("- Make sure you're using the pairing port, not the connection port")
        print("- Ensure Wireless debugging is enabled on the Chromecast")
        print("\nFor detailed instructions, run: ./run pair --show-instructions")
        return 2

def pause_cmd(args) -> int:
    device, err = ensure_connected(args.ip, args.port)
    if not device:
        print(err)
        return 2
    # Send media keycode: KEYCODE_MEDIA_PAUSE (127)
    code, out = adb_shell(['input', 'keyevent', str(KEYCODE_MEDIA_PAUSE)], device)
    if code != 0:
        print('adb command failed:', out)
        return 4
    print('paused')
    return 0

def resume_cmd(args) -> int:
    device, err = ensure_connected(args.ip, args.port)
    if not device:
        print(err)
        return 2
    code, out = adb_shell(['input', 'keyevent', str(KEYCODE_MEDIA_PLAY)], device)
    if code != 0:
        print('adb command failed:', out)
        return 4
    print('resumed')
    return 0

def resolve_youtube_id_with_yt_api(query: str) -> Optional[str]:
    """
    Try to resolve a YouTube ID using an available yt-api CLI on PATH.
    Expects a simple invocation that returns JSON or plain ID when asked.
    """
    for bin_path in yt_api_candidates():
        try:
            p = subprocess.run([bin_path, 'search', query], capture_output=True, text=True, timeout=15)
            out = (p.stdout or '').strip()
            if p.returncode != 0:
                continue
            if not out:
                continue

            try:
                data = json.loads(out)
                found = find_video_id(data)
                if found:
                    return found
            except Exception:
                pass

            for line in out.splitlines():
                candidate = extract_youtube_id(line.strip())
                if candidate:
                    return candidate

            m = re.search(r'v=([A-Za-z0-9_-]{6,})', out)
            if m:
                return m.group(1)
            if is_youtube_id(out):
                return out
        except FileNotFoundError:
            continue
        except Exception as e:
            continue
    return None

def launch_youtube_intent(device: str, video_id: str) -> Tuple[bool, str]:
    url = f'https://www.youtube.com/watch?v={video_id}'
    return adb_intent_view(device, url, youtube_package())

def looks_like_tubi(term: str) -> bool:
    if not term:
        return False
    value = term.strip().lower()
    return (
        value.startswith('https://www.tubitv.com/')
        or value.startswith('https://tubitv.com/')
        or value.startswith('www.tubitv.com/')
        or value.startswith('tubitv.com/')
        or 'tubitv.com' in value
    )

def handle_tubi(device: str, term: str) -> Tuple[bool, str]:
    if term.startswith('https://'):
        return adb_intent_view(device, term, tubi_package())

    if term.startswith('tubitv.com') or term.startswith('www.tubitv.com'):
        return adb_intent_view(device, f'https://{term}', tubi_package())

    return False, 'Tubi term must be an https Tubi URL.'


def play_cmd(args) -> int:
    device, err = ensure_connected(args.ip, args.port)
    if not device:
        print(err)
        return 2
    query = args.query.strip()
    app_raw = (args.app or '').strip()
    app_hint = app_raw.lower()

    if app_hint == 'tubi':
        ok, out = handle_tubi(device, query)
        if ok:
            print('launched tubi')
            return 0
        print('tubi launch failed:', out)
        return 4

    if app_hint == 'youtube':
        video_id = extract_youtube_id(query) or resolve_youtube_id_with_yt_api(query)
        if not video_id:
            print('failed to resolve YouTube ID for query')
            return 3
        ok, out = launch_youtube_intent(device, video_id)
        if ok:
            print('launched youtube video', video_id)
            return 0
        print('adb intent failed:', out)
        return 4

    video_id = extract_youtube_id(query)
    if video_id:
        ok, out = launch_youtube_intent(device, video_id)
        if ok:
            print('launched youtube video', video_id)
            return 0
        print('adb intent failed:', out)
        return 4

    if looks_like_tubi(query):
        ok, out = handle_tubi(device, query)
        if ok:
            print('launched tubi')
            return 0

    # Otherwise attempt to resolve a YouTube ID using yt-api CLI as requested
    video_id = resolve_youtube_id_with_yt_api(query)
    if video_id:
        ok, out = launch_youtube_intent(device, video_id)
        if ok:
            print('launched youtube video', video_id)
            return 0
        print('adb intent failed:', out)
        return 4

    if app_raw and app_hint not in {'youtube', 'tubi'}:
        if args.season is None or args.episode is None:
            print('for non-youtube/tubi fallback, pass --season and --episode')
            return 1
        ok, out = launch_global_search_show(query, args.season, args.episode, app_raw, device)
        if ok:
            print('launched global-search fallback')
            return 0
        print('global-search fallback failed:', out)
        return 4

    print('failed to resolve YouTube ID for query')
    print('for non-youtube/tubi content, pass --app "<streaming app>" --season N --episode N')
    return 3

def build_parser():
    p = argparse.ArgumentParser(prog='google_tv_skill.py')
    sub = p.add_subparsers(dest='cmd')

    sp_status = sub.add_parser('status')
    sp_status.add_argument('--device', dest='ip', help='Chromecast IP address')
    sp_status.add_argument('--port', type=int, dest='port', help='ADB port')
    sp_status.set_defaults(func=status_cmd)

    sp_pair = sub.add_parser('pair', help='Pair with Chromecast using wireless debugging')
    sp_pair.add_argument('--pairing-ip', dest='pairing_ip', help='IP address from pairing screen')
    sp_pair.add_argument('--pairing-port', type=int, dest='pairing_port', help='Port from pairing screen')
    sp_pair.add_argument('--pairing-code', dest='pairing_code', help='6-digit pairing code')
    sp_pair.add_argument('--save-to-cache', action='store_true', help='Save paired device to cache')
    sp_pair.add_argument('--show-instructions', action='store_true', help='Display pairing instructions')
    sp_pair.set_defaults(func=pair_cmd)

    sp_play = sub.add_parser('play')
    sp_play.add_argument('query', help='Query, YouTube id, or provider-specific id/url')
    sp_play.add_argument('--device', dest='ip', help='Chromecast IP address')
    sp_play.add_argument('--port', type=int, dest='port', help='ADB port')
    sp_play.add_argument('--app', dest='app', help='App hint (youtube, tubi, or streaming app for fallback)')
    sp_play.add_argument('--season', type=int, help='Season number for non-youtube/tubi fallback')
    sp_play.add_argument('--episode', type=int, help='Episode number for non-youtube/tubi fallback')
    sp_play.set_defaults(func=play_cmd)

    sp_pause = sub.add_parser('pause')
    sp_pause.add_argument('--device', dest='ip', help='Chromecast IP address')
    sp_pause.add_argument('--port', type=int, dest='port', help='ADB port')
    sp_pause.set_defaults(func=pause_cmd)

    sp_resume = sub.add_parser('resume')
    sp_resume.add_argument('--device', dest='ip', help='Chromecast IP address')
    sp_resume.add_argument('--port', type=int, dest='port', help='ADB port')
    sp_resume.set_defaults(func=resume_cmd)

    return p

def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if not ensure_python3():
        return 2
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.cmd:
        parser.print_help()
        return 1

    # Apply env overrides
    if hasattr(args, 'ip') and not args.ip:
        args.ip = os.environ.get('CHROMECAST_HOST')
    if hasattr(args, 'port') and not args.port:
        p = os.environ.get('CHROMECAST_PORT')
        if p:
            try:
                args.port = int(p)
            except Exception:
                pass

    if not uv_available():
        print('uv not found on PATH. Install uv and run again.')
        return 2
    if not adb_available():
        print('adb not found on PATH. Install Android platform-tools and ensure adb is available.')
        return 2

    # Run the command
    try:
        rc = args.func(args)
    except Exception as e:
        print('error:', e)
        return 1
    return rc

if __name__ == '__main__':
    raise SystemExit(main())
```

### play_show_via_global_search.py

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

"""
play_show_via_global_search.py

Helper module for Google TV global search fallback. Orchestrates UI automation
for launching shows via Google TV's global search feature.

This module is called only by google_tv_skill.py. It assumes:
- The device is already connected via ADB (by caller)
- adb is available on PATH (verified by caller)
- The device address is passed as --device argument

All ADB connection management is handled by google_tv_skill.py.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

# Force unbuffered stdout so prints appear immediately when piped
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(line_buffering=True)

# Constants
ADB_TIMEOUT_SECONDS = 10
ADB_DUMP_RETRIES = 3
ADB_DUMP_RETRY_SLEEP = 1.0
KEYCODE_DOWN = "20"
KEYCODE_LEFT = "21"
KEYCODE_RIGHT = "22"
KEYCODE_ENTER = "66"
BATCH_KEYPRESS_SIZE = 10
KEYPRESS_INTERVAL = 0.1
VIEW_TRANSITION_WAIT = 3
PANE_SELECT_WAIT = 1.0
FOCUS_WAIT = 0.5
POPUP_WAIT = 2.0
SERIES_OVERVIEW_TIMEOUT = 60

def find_binary(name):
    """Find scrcpy binary in common locations."""
    result = shutil.which(name)
    if result:
        return result
    candidates = [
        f"/opt/homebrew/bin/{name}",
        f"/usr/local/bin/{name}",
        os.path.expanduser(f"~/Library/Android/sdk/platform-tools/{name}")
    ]
    for path in candidates:
        if os.path.exists(path) and os.access(path, os.X_OK):
            return path
    return None

SCRCPY_PATH = find_binary("scrcpy")

def run_adb(args, device=None, timeout=ADB_TIMEOUT_SECONDS):
    """Execute adb command. Returns output string; returns error string on failure instead of exiting."""
    cmd = ['adb']
    if device:
        cmd += ['-s', device]
    cmd += list(args)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = ((p.stdout or '') + (p.stderr or '')).strip()
        if p.returncode != 0:
            return f"[ADB ERR rc={p.returncode}] {out}"
        return out
    except subprocess.TimeoutExpired:
        return "[ADB TIMEOUT]"
    except Exception as e:
        return f"[ADB EXC] {str(e)}"

def launch_scrcpy(device):
    if not SCRCPY_PATH:
        return None
    return subprocess.Popen(
        [SCRCPY_PATH, "-s", device, "--max-size", "1024", "--always-on-top"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )

def dump_screen(device):
    local_path = "/tmp/os_dump.xml"
    if os.path.exists(local_path):
        os.remove(local_path)
    for attempt in range(1, ADB_DUMP_RETRIES + 1):
        # Kill any stale uiautomator processes that may block new dumps
        run_adb(["shell", "killall", "uiautomator"], device, timeout=3)
        print(f"  [DEBUG] uiautomator dump attempt {attempt}/{ADB_DUMP_RETRIES}...")
        # Use device-side timeout to prevent uiautomator from hanging
        out1 = run_adb(["shell", "timeout", "5", "uiautomator", "dump", "/sdcard/window_dump.xml"], device, timeout=8)
        print(f"  [DEBUG] dump result: {out1}")
        if "[ADB TIMEOUT]" in out1 or "[ADB ERR" in out1:
            print(f"  [DEBUG] dump failed, retrying...")
            time.sleep(ADB_DUMP_RETRY_SLEEP)
            continue
        out2 = run_adb(["pull", "/sdcard/window_dump.xml", local_path], device)
        if os.path.exists(local_path):
            return local_path
        time.sleep(ADB_DUMP_RETRY_SLEEP)
    print(f"  [!] Failed to dump screen after {ADB_DUMP_RETRIES} attempts.")
    return None

def parse_screen_nodes(device):
    """Parse UI hierarchy and yield node information."""
    xml_path = dump_screen(device)
    if not xml_path:
        return

    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        for node in root.iter():
            text = (node.get("text") or "").strip()
            desc = (node.get("content-desc") or "").strip()
            content = text or desc
            yield {
                "text": text,
                "content": content,
                "bounds": node.get("bounds") or "",
            }
    except ET.ParseError:
        pass

def find_text_coords(device, text_target, strict=False):
    nodes = parse_screen_nodes(device)
    if not nodes:
        return None
    for node in nodes:
        content = node["content"]
        if strict:
            matched = content.lower() == text_target.lower()
        else:
            matched = text_target.lower() in content.lower()
        if not matched:
            continue
        coords = re.findall(r"\d+", node["bounds"])
        if len(coords) != 4:
            continue
        x1, y1, x2, y2 = map(int, coords)
        return ((x1 + x2) // 2, (y1 + y2) // 2)
    return None

def click_text(device, text_target, strict=False):
    """Find text coordinate and tap it."""
    print(f"[*] Looking for: '{text_target}'...")
    found_coords = find_text_coords(device, text_target, strict=strict)
    if found_coords:
        print(f"  [+] Found at {found_coords}. Clicking...")
        run_adb(["shell", "input", "tap", str(found_coords[0]), str(found_coords[1])], device)
        return True
    return False

def wait_for_any_text(device, targets, timeout=45):
    print(f"[*] Waiting for series overview: {', '.join(targets)}")
    start = time.time()
    while time.time() - start < timeout:
        nodes = parse_screen_nodes(device)
        if nodes:
            for node in nodes:
                content = (node["content"] or "").lower()
                for target in targets:
                    if target.lower() in content:
                        print(f"  [+] Detected '{target}' on screen.")
                        return True
        time.sleep(1.0)
    return False

def navigate_pane(device, target_val, pane_name="Season"):
    """Navigate to target item in a pane using DOWN arrow keys."""
    steps = max(0, target_val - 1)
    print(f"  [#] {pane_name} {target_val}: Pressing DOWN {steps} times...")

    if steps > 0:
        current = 0
        while current < steps:
            batch = min(BATCH_KEYPRESS_SIZE, steps - current)
            keys = [KEYCODE_DOWN] * batch
            run_adb(["shell", "input", "keyevent", *keys], device)
            current += batch
            time.sleep(KEYPRESS_INTERVAL)

    time.sleep(FOCUS_WAIT)

    print(f"  [X] Selecting {pane_name} {target_val}...")
    run_adb(["shell", "input", "keyevent", KEYCODE_ENTER], device)
    time.sleep(PANE_SELECT_WAIT) 

def parse_args(argv):
    """Parse command-line arguments. Device must be pre-connected by caller."""
    parser = argparse.ArgumentParser(
        prog="play_show_via_global_search.py",
        description="Launch a TV show from Google TV global search and pick season/episode.",
    )
    parser.add_argument("show", help="Show title to search (example: Family Guy)")
    parser.add_argument("season", type=int, help="Season number (1-based)")
    parser.add_argument("episode", type=int, help="Episode number (1-based)")
    parser.add_argument("--device", dest="device", required=True, help="Device address (IP:PORT, must be already connected by caller)")
    parser.add_argument(
        "--app",
        dest="app_name",
        help="Streaming app name for final confirmation (example: Hulu, Max)",
    )
    return parser.parse_args(argv)

def main():
    args = parse_args(sys.argv[1:])
    if args.season < 1 or args.episode < 1:
        print("[!] Season and episode must be 1 or higher.")
        sys.exit(1)

    device = args.device

    # Capture the process so we can close it later
    scrcpy_proc = launch_scrcpy(device)

    try:
        # 1. Global Search — open text search UI, type query, select result
        print("[Step 1] Global Search...")
        # KEYCODE_SEARCH opens Google TV's text-based search (not voice assistant)
        run_adb(["shell", "input", "keyevent", "KEYCODE_SEARCH"], device)
        time.sleep(2)
        # Type the show name into the search field (%s = space in ADB input text)
        safe_text = args.show.replace(" ", "%s")
        run_adb(["shell", "input", "text", safe_text], device)
        time.sleep(1)
        # Press Enter to submit the search
        run_adb(["shell", "input", "keyevent", KEYCODE_ENTER], device)
        # Give the search results time to load
        time.sleep(VIEW_TRANSITION_WAIT)

        print(f">>> SELECT '{args.show}' IN SCRCPY IF NEEDED. "
              "Waiting for Series Overview... <<<")
        if not wait_for_any_text(
            device,
            ["Seasons", "Episodes", "Series overview"],
            timeout=SERIES_OVERVIEW_TIMEOUT
        ):
            print("  [!] Timed out waiting for Series Overview page.")
            sys.exit(1)

        # 2. Click Seasons Button
        print("[Step 2] Clicking 'Seasons'...")
        if not click_text(device, "Seasons"):
            print("  [!] Button not found via scan. Trying blind Enter...")
            run_adb(["shell", "input", "keyevent", KEYCODE_ENTER], device)

        # Wait for split view to load
        print("  [*] Waiting for view transition...")
        time.sleep(VIEW_TRANSITION_WAIT)

        # 3. Navigate Left Pane (Seasons)
        print("[Step 3] Entering Season List (Left Pane)...")

        # Focus navigation sequence
        run_adb(["shell", "input", "keyevent", KEYCODE_DOWN], device)
        time.sleep(0.2)
        run_adb(["shell", "input", "keyevent", KEYCODE_LEFT, KEYCODE_LEFT], device)
        time.sleep(FOCUS_WAIT)

        navigate_pane(device, args.season, pane_name="Season")

        # 4. Navigate Right Pane (Episodes)
        print("[Step 4] Navigating Episodes (Right Pane)...")

        run_adb(["shell", "input", "keyevent", KEYCODE_RIGHT], device)
        time.sleep(PANE_SELECT_WAIT)

        navigate_pane(device, args.episode, pane_name="Episode")

        # 5. Final Confirmation (Open in app)
        print("[Step 5] Confirming provider launch...")
        print("  [*] Waiting for popup...")
        time.sleep(POPUP_WAIT)

        if args.app_name:
            if click_text(device, f"Open in {args.app_name}", strict=False):
                print(f"  [SUCCESS] Clicked 'Open in {args.app_name}'.")
            else:
                print(f"  [!] 'Open in {args.app_name}' not found.")
                print("  [>] Pressing Enter to confirm provider...")
                run_adb(["shell", "input", "keyevent", KEYCODE_ENTER], device)
        else:
            print("  [>] Pressing Enter to confirm provider...")
            run_adb(["shell", "input", "keyevent", KEYCODE_ENTER], device)

        print("\n[DONE] Enjoy the show!")

    finally:
        # CLEANUP: Kill the scrcpy window
        if scrcpy_proc:
            print("[Cleanup] Closing scrcpy window...")
            scrcpy_proc.terminate()
            scrcpy_proc.wait()

if __name__ == "__main__":
    main()
```

### test_google_tv_skill.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

"""
Unit tests for google_tv_skill.py

Run with: uv run test_google_tv_skill.py
or:       python3 -m pytest test_google_tv_skill.py (if pytest installed)
"""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock

# Import functions to test
import sys
sys.path.insert(0, str(Path(__file__).parent))
from google_tv_skill import (
    extract_youtube_id,
    is_youtube_id,
    looks_like_tubi,
    connection_refused,
    load_cache,
    save_cache,
    youtube_package,
    tubi_package,
    find_video_id,
    adb_pair,
)


class TestADBPairing(unittest.TestCase):
    """Test ADB pairing functionality."""

    @patch('google_tv_skill.subprocess.run')
    def test_adb_pair_success(self, mock_run):
        """Test successful ADB pairing."""
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "Successfully paired to 192.168.1.100:12345"
        mock_result.stderr = ""
        mock_run.return_value = mock_result

        success, output = adb_pair("192.168.1.100", 12345, "123456")

        self.assertTrue(success)
        self.assertIn("successfully paired", output.lower())
        mock_run.assert_called_once()
        args = mock_run.call_args[0][0]
        self.assertEqual(args[0], "adb")
        self.assertEqual(args[1], "pair")
        self.assertEqual(args[2], "192.168.1.100:12345")
        self.assertEqual(args[3], "123456")

    @patch('google_tv_skill.subprocess.run')
    def test_adb_pair_failure(self, mock_run):
        """Test failed ADB pairing."""
        mock_result = MagicMock()
        mock_result.returncode = 1
        mock_result.stdout = ""
        mock_result.stderr = "Failed to pair: invalid code"
        mock_run.return_value = mock_result

        success, output = adb_pair("192.168.1.100", 12345, "999999")

        self.assertFalse(success)
        self.assertIn("invalid code", output.lower())

    @patch('google_tv_skill.subprocess.run')
    def test_adb_pair_timeout(self, mock_run):
        """Test ADB pairing timeout."""
        mock_run.side_effect = subprocess.TimeoutExpired('adb', 10)

        success, output = adb_pair("192.168.1.100", 12345, "123456")

        self.assertFalse(success)
        self.assertIn("timed out", output.lower())

    @patch('google_tv_skill.subprocess.run')
    def test_adb_pair_adb_not_found(self, mock_run):
        """Test ADB pairing when adb binary not found."""
        mock_run.side_effect = FileNotFoundError()

        success, output = adb_pair("192.168.1.100", 12345, "123456")

        self.assertFalse(success)
        self.assertEqual(output, 'adb not found on PATH')


class TestYouTubeIDExtraction(unittest.TestCase):
    """Test YouTube ID and URL extraction logic."""

    def test_direct_youtube_id(self):
        """Test extraction of direct 11-char YouTube ID."""
        vid = "7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(vid), vid)

    def test_youtube_url_watch_format(self):
        """Test extraction from youtube.com/watch?v=ID format."""
        url = "https://www.youtube.com/watch?v=7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_short_url(self):
        """Test extraction from youtu.be short URL."""
        url = "https://youtu.be/7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_shorts_url(self):
        """Test extraction from /shorts/ path."""
        url = "https://www.youtube.com/shorts/7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_live_url(self):
        """Test extraction from /live/ path."""
        url = "https://www.youtube.com/live/7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_embed_url(self):
        """Test extraction from /embed/ path."""
        url = "https://www.youtube.com/embed/7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_fragment_url(self):
        """Test extraction from fragment-based URL (#watch?v=ID)."""
        url = "https://www.youtube.com#watch?v=7m714Ls29ZA"
        self.assertEqual(extract_youtube_id(url), "7m714Ls29ZA")

    def test_youtube_id_no_scheme(self):
        """Test that URL without scheme returns None."""
        url = "www.youtube.com/watch?v=7m714Ls29ZA"
        self.assertIsNone(extract_youtube_id(url))

    def test_invalid_youtube_url(self):
        """Test that invalid YouTube URLs return None."""
        self.assertIsNone(extract_youtube_id("https://www.youtube.com/blah"))
        self.assertIsNone(extract_youtube_id("not a url"))

    def test_empty_input(self):
        """Test that empty input returns None."""
        self.assertIsNone(extract_youtube_id(""))
        self.assertIsNone(extract_youtube_id(None))

    def test_short_id_too_short(self):
        """Test that IDs shorter than 6 chars are rejected."""
        self.assertFalse(is_youtube_id("abc12"))


class TestYouTubeIDValidation(unittest.TestCase):
    """Test YouTube ID validation logic."""

    def test_valid_id_11_chars(self):
        """Test valid 11-char ID."""
        self.assertTrue(is_youtube_id("7m714Ls29ZA"))

    def test_valid_id_6_chars(self):
        """Test valid 6-char ID (minimum)."""
        self.assertTrue(is_youtube_id("abc123"))

    def test_valid_id_with_underscore(self):
        """Test valid ID with underscore."""
        self.assertTrue(is_youtube_id("abc_123"))

    def test_valid_id_with_hyphen(self):
        """Test valid ID with hyphen."""
        self.assertTrue(is_youtube_id("abc-123"))

    def test_invalid_id_too_short(self):
        """Test that IDs < 6 chars are invalid."""
        self.assertFalse(is_youtube_id("abc12"))

    def test_invalid_id_special_chars(self):
        """Test that special characters make ID invalid."""
        self.assertFalse(is_youtube_id("abc!@#$"))

    def test_invalid_id_empty(self):
        """Test that empty string is invalid."""
        self.assertFalse(is_youtube_id(""))


class TestTubiDetection(unittest.TestCase):
    """Test Tubi URL detection logic."""

    def test_tubi_https_url(self):
        """Test detection of Tubi https URL."""
        self.assertTrue(looks_like_tubi("https://www.tubitv.com/movies/123"))
        self.assertTrue(looks_like_tubi("https://tubitv.com/movies/123"))

    def test_tubi_without_https(self):
        """Test detection of Tubi URL without https."""
        self.assertTrue(looks_like_tubi("www.tubitv.com/movies/123"))
        self.assertTrue(looks_like_tubi("tubitv.com/movies/123"))

    def test_tubi_partial_match(self):
        """Test that partial 'tubitv.com' in string is detected."""
        self.assertTrue(looks_like_tubi("watch on tubitv.com here"))

    def test_non_tubi_url(self):
        """Test that non-Tubi URLs are rejected."""
        self.assertFalse(looks_like_tubi("https://youtube.com"))
        self.assertFalse(looks_like_tubi("https://hulu.com"))

    def test_empty_tubi_input(self):
        """Test that empty input returns False."""
        self.assertFalse(looks_like_tubi(""))
        self.assertFalse(looks_like_tubi(None))

    def test_tubi_case_insensitive(self):
        """Test that Tubi detection is case-insensitive."""
        self.assertTrue(looks_like_tubi("HTTPS://WWW.TUBITV.COM/"))


class TestConnectionRefusedDetection(unittest.TestCase):
    """Test connection refused detection logic."""

    def test_connection_refused_exact(self):
        """Test detection of 'connection refused' message."""
        self.assertTrue(connection_refused("connection refused"))

    def test_refused_keyword(self):
        """Test detection of 'refused' keyword."""
        self.assertTrue(connection_refused("adb: unable to connect to 192.168.1.1:5555: refused"))

    def test_failed_to_connect(self):
        """Test detection of 'failed to connect' message."""
        self.assertTrue(connection_refused("failed to connect to device"))

    def test_cannot_connect(self):
        """Test detection of 'cannot connect' message."""
        self.assertTrue(connection_refused("cannot connect to device"))

    def test_case_insensitive(self):
        """Test that detection is case-insensitive."""
        self.assertTrue(connection_refused("CONNECTION REFUSED"))
        self.assertTrue(connection_refused("Failed To Connect"))

    def test_not_connection_refused(self):
        """Test that other errors are not detected as refused."""
        self.assertFalse(connection_refused("timeout"))
        self.assertFalse(connection_refused("device offline"))
        self.assertFalse(connection_refused(""))


class TestCacheOperations(unittest.TestCase):
    """Test cache file operations."""

    def setUp(self):
        """Create temporary directory for cache testing."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.cache_file = Path(self.temp_dir.name) / '.last_device.json'

    def tearDown(self):
        """Clean up temporary directory."""
        self.temp_dir.cleanup()

    def test_save_and_load_cache(self):
        """Test saving and loading cache."""
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            save_cache("192.168.4.64", 5555)
            cache = load_cache()
            self.assertIsNotNone(cache)
            self.assertEqual(cache['ip'], "192.168.4.64")
            self.assertEqual(cache['port'], 5555)

    def test_load_cache_nonexistent(self):
        """Test loading cache when file doesn't exist."""
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_invalid_json(self):
        """Test loading cache with invalid JSON."""
        self.cache_file.write_text("not json")
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_missing_fields(self):
        """Test loading cache with missing required fields."""
        self.cache_file.write_text(json.dumps({"ip": "192.168.4.64"}))
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_invalid_port(self):
        """Test loading cache with non-integer port."""
        self.cache_file.write_text(json.dumps({"ip": "192.168.4.64", "port": "not-a-number"}))
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)


class TestPackageNames(unittest.TestCase):
    """Test package name resolution from environment."""

    def test_youtube_package_default(self):
        """Test default YouTube package."""
        with patch.dict(os.environ, {}, clear=True):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.google.android.youtube.tv")

    def test_youtube_package_override(self):
        """Test YouTube package from YOUTUBE_PACKAGE env."""
        with patch.dict(os.environ, {"YOUTUBE_PACKAGE": "com.custom.youtube"}):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.custom.youtube")

    def test_youtube_package_strips_whitespace(self):
        """Test that package name whitespace is stripped."""
        with patch.dict(os.environ, {"YOUTUBE_PACKAGE": "  com.custom.youtube  "}):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.custom.youtube")

    def test_tubi_package_default(self):
        """Test default Tubi package."""
        with patch.dict(os.environ, {}, clear=True):
            pkg = tubi_package()
            self.assertEqual(pkg, "com.tubitv")

    def test_tubi_package_override(self):
        """Test Tubi package from TUBI_PACKAGE env."""
        with patch.dict(os.environ, {"TUBI_PACKAGE": "com.custom.tubi"}):
            pkg = tubi_package()
            self.assertEqual(pkg, "com.custom.tubi")


class TestVideoIDFinding(unittest.TestCase):
    """Test recursive video ID extraction from JSON-like structures."""

    def test_find_video_id_direct_key(self):
        """Test finding videoId in dict."""
        data = {"videoId": "7m714Ls29ZA", "title": "example"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_underscore_key(self):
        """Test finding video_id in dict."""
        data = {"video_id": "7m714Ls29ZA"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_nested_dict(self):
        """Test finding videoId in nested dict."""
        data = {"data": {"videoId": "7m714Ls29ZA"}}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_in_list(self):
        """Test finding videoId in list of dicts."""
        data = [{"title": "a"}, {"videoId": "7m714Ls29ZA"}]
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_not_found(self):
        """Test that None is returned when no videoId found."""
        data = {"title": "example", "url": "https://example.com"}
        self.assertIsNone(find_video_id(data))

    def test_find_video_id_ignores_invalid_ids(self):
        """Test that invalid IDs are skipped."""
        data = {"videoId": "abc", "id": "7m714Ls29ZA"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_empty_structures(self):
        """Test with empty structures."""
        self.assertIsNone(find_video_id({}))
        self.assertIsNone(find_video_id([]))


if __name__ == '__main__':
    unittest.main()


class TestYouTubeIDValidation(unittest.TestCase):
    """Test YouTube ID validation logic."""

    def test_valid_id_11_chars(self):
        """Test valid 11-char ID."""
        self.assertTrue(is_youtube_id("7m714Ls29ZA"))

    def test_valid_id_6_chars(self):
        """Test valid 6-char ID (minimum)."""
        self.assertTrue(is_youtube_id("abc123"))

    def test_valid_id_with_underscore(self):
        """Test valid ID with underscore."""
        self.assertTrue(is_youtube_id("abc_123"))

    def test_valid_id_with_hyphen(self):
        """Test valid ID with hyphen."""
        self.assertTrue(is_youtube_id("abc-123"))

    def test_invalid_id_too_short(self):
        """Test that IDs < 6 chars are invalid."""
        self.assertFalse(is_youtube_id("abc12"))

    def test_invalid_id_special_chars(self):
        """Test that special characters make ID invalid."""
        self.assertFalse(is_youtube_id("abc!@#$"))

    def test_invalid_id_empty(self):
        """Test that empty string is invalid."""
        self.assertFalse(is_youtube_id(""))


class TestTubiDetection(unittest.TestCase):
    """Test Tubi URL detection logic."""

    def test_tubi_https_url(self):
        """Test detection of Tubi https URL."""
        self.assertTrue(looks_like_tubi("https://www.tubitv.com/movies/123"))
        self.assertTrue(looks_like_tubi("https://tubitv.com/movies/123"))

    def test_tubi_without_https(self):
        """Test detection of Tubi URL without https."""
        self.assertTrue(looks_like_tubi("www.tubitv.com/movies/123"))
        self.assertTrue(looks_like_tubi("tubitv.com/movies/123"))

    def test_tubi_partial_match(self):
        """Test that partial 'tubitv.com' in string is detected."""
        self.assertTrue(looks_like_tubi("watch on tubitv.com here"))

    def test_non_tubi_url(self):
        """Test that non-Tubi URLs are rejected."""
        self.assertFalse(looks_like_tubi("https://youtube.com"))
        self.assertFalse(looks_like_tubi("https://hulu.com"))

    def test_empty_tubi_input(self):
        """Test that empty input returns False."""
        self.assertFalse(looks_like_tubi(""))
        self.assertFalse(looks_like_tubi(None))

    def test_tubi_case_insensitive(self):
        """Test that Tubi detection is case-insensitive."""
        self.assertTrue(looks_like_tubi("HTTPS://WWW.TUBITV.COM/"))


class TestConnectionRefusedDetection(unittest.TestCase):
    """Test connection refused detection logic."""

    def test_connection_refused_exact(self):
        """Test detection of 'connection refused' message."""
        self.assertTrue(connection_refused("connection refused"))

    def test_refused_keyword(self):
        """Test detection of 'refused' keyword."""
        self.assertTrue(connection_refused("adb: unable to connect to 192.168.1.1:5555: refused"))

    def test_failed_to_connect(self):
        """Test detection of 'failed to connect' message."""
        self.assertTrue(connection_refused("failed to connect to device"))

    def test_cannot_connect(self):
        """Test detection of 'cannot connect' message."""
        self.assertTrue(connection_refused("cannot connect to device"))

    def test_case_insensitive(self):
        """Test that detection is case-insensitive."""
        self.assertTrue(connection_refused("CONNECTION REFUSED"))
        self.assertTrue(connection_refused("Failed To Connect"))

    def test_not_connection_refused(self):
        """Test that other errors are not detected as refused."""
        self.assertFalse(connection_refused("timeout"))
        self.assertFalse(connection_refused("device offline"))
        self.assertFalse(connection_refused(""))


class TestCacheOperations(unittest.TestCase):
    """Test cache file operations."""

    def setUp(self):
        """Create temporary directory for cache testing."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.cache_file = Path(self.temp_dir.name) / '.last_device.json'

    def tearDown(self):
        """Clean up temporary directory."""
        self.temp_dir.cleanup()

    def test_save_and_load_cache(self):
        """Test saving and loading cache."""
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            save_cache("192.168.4.64", 5555)
            cache = load_cache()
            self.assertIsNotNone(cache)
            self.assertEqual(cache['ip'], "192.168.4.64")
            self.assertEqual(cache['port'], 5555)

    def test_load_cache_nonexistent(self):
        """Test loading cache when file doesn't exist."""
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_invalid_json(self):
        """Test loading cache with invalid JSON."""
        self.cache_file.write_text("not json")
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_missing_fields(self):
        """Test loading cache with missing required fields."""
        self.cache_file.write_text(json.dumps({"ip": "192.168.4.64"}))
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)

    def test_load_cache_invalid_port(self):
        """Test loading cache with non-integer port."""
        self.cache_file.write_text(json.dumps({"ip": "192.168.4.64", "port": "not-a-number"}))
        with patch('google_tv_skill.CACHE_FILE', self.cache_file):
            cache = load_cache()
            self.assertIsNone(cache)


class TestPackageNames(unittest.TestCase):
    """Test package name resolution from environment."""

    def test_youtube_package_default(self):
        """Test default YouTube package."""
        with patch.dict(os.environ, {}, clear=True):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.google.android.youtube.tv")

    def test_youtube_package_override(self):
        """Test YouTube package from YOUTUBE_PACKAGE env."""
        with patch.dict(os.environ, {"YOUTUBE_PACKAGE": "com.custom.youtube"}):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.custom.youtube")

    def test_youtube_package_strips_whitespace(self):
        """Test that package name whitespace is stripped."""
        with patch.dict(os.environ, {"YOUTUBE_PACKAGE": "  com.custom.youtube  "}):
            pkg = youtube_package()
            self.assertEqual(pkg, "com.custom.youtube")

    def test_tubi_package_default(self):
        """Test default Tubi package."""
        with patch.dict(os.environ, {}, clear=True):
            pkg = tubi_package()
            self.assertEqual(pkg, "com.tubitv")

    def test_tubi_package_override(self):
        """Test Tubi package from TUBI_PACKAGE env."""
        with patch.dict(os.environ, {"TUBI_PACKAGE": "com.custom.tubi"}):
            pkg = tubi_package()
            self.assertEqual(pkg, "com.custom.tubi")


class TestVideoIDFinding(unittest.TestCase):
    """Test recursive video ID extraction from JSON-like structures."""

    def test_find_video_id_direct_key(self):
        """Test finding videoId in dict."""
        data = {"videoId": "7m714Ls29ZA", "title": "example"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_underscore_key(self):
        """Test finding video_id in dict."""
        data = {"video_id": "7m714Ls29ZA"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_nested_dict(self):
        """Test finding videoId in nested dict."""
        data = {"data": {"videoId": "7m714Ls29ZA"}}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_in_list(self):
        """Test finding videoId in list of dicts."""
        data = [{"title": "a"}, {"videoId": "7m714Ls29ZA"}]
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_not_found(self):
        """Test that None is returned when no videoId found."""
        data = {"title": "example", "url": "https://example.com"}
        self.assertIsNone(find_video_id(data))

    def test_find_video_id_ignores_invalid_ids(self):
        """Test that invalid IDs are skipped."""
        data = {"videoId": "abc", "id": "7m714Ls29ZA"}
        self.assertEqual(find_video_id(data), "7m714Ls29ZA")

    def test_find_video_id_empty_structures(self):
        """Test with empty structures."""
        self.assertIsNone(find_video_id({}))
        self.assertIsNone(find_video_id([]))


if __name__ == '__main__':
    unittest.main()
```

