---
name: desktop-guardian
description: "macOS GUI automation and desktop control for OpenClaw, powered by Hammerspoon. Gives your agent full access to interact with the Mac desktop — query windows, manage apps, close browser tabs, click dialog buttons, dismiss popups, and send keypresses. Includes an always-on desktop guardian that actively monitors for system dialogs, permission prompts, error popups, and unauthorized apps, taking action automatically or alerting you when human input is needed. Use when: (1) your agent needs to interact with the macOS GUI, (2) monitoring and responding to desktop popups/dialogs/alerts, (3) managing open apps, browser windows, and tabs, (4) enforcing desktop cleanliness policies, (5) any macOS Accessibility automation from OpenClaw."
---

# Desktop Guardian

Full macOS GUI access and desktop automation for OpenClaw, powered by **Hammerspoon**.

## What It Does

### 🖥️ GUI Access
- **Query** all open windows, apps, and dialogs with full detail (titles, buttons, states)
- **Close** specific windows or tabs — not just kill entire apps
- **Click buttons** in system dialogs and popups (with safety guardrails)
- **Send keypresses** to any app
- **Quit or force-quit** apps programmatically
- **Chrome DevTools Protocol** integration for tab-level browser control

### 🛡️ Active Desktop Monitoring
- **Watches** for system dialogs, permission prompts, error popups, and alerts in real-time
- **Auto-dismisses** known-safe dialogs (e.g., "app downloaded from internet")
- **Alerts you** via Telegram/chat when human input is needed (e.g., security prompts)
- **Detects and closes** unauthorized apps and excess browser windows/tabs
- **Enforces** configurable desktop policies via YAML rules
- **Logs** every action for full audit trail

## Requirements

- macOS (Tahoe or later)
- Hammerspoon (installed automatically) + Accessibility permission
- Python 3 + PyYAML (installed automatically)
- Optional: Chrome with `--remote-debugging-port=9222` for tab-level control

## Installation

```bash
bash scripts/install.sh
```

This will:
1. Install Hammerspoon if needed
2. Install the DesktopGuardian Spoon
3. Guide you through Accessibility permission
4. Compile the Swift fallback for degraded mode
5. Set up config, logs, and LaunchAgent

## Configuration

Config file: `~/.openclaw/skills/desktop-guardian/policy.yaml`

See `assets/config.example.yaml` for all options. Key settings:

- **cleanup.enabled**: Master switch for auto-cleanup (default: true)
- **cleanup.apps.whitelist**: Apps allowed to run; others get closed
- **browsers.chrome.max_windows/max_tabs**: Limits before auto-close
- **dialogs.auto_dismiss**: Apps whose dialogs are safe to dismiss
- **dialogs.ignore**: Apps whose dialogs should be silently ignored
- **alerts.notify_on_actions**: Send notification for every auto-action

## Chrome Tab Monitoring

For tab-level granularity, Chrome must run with CDP enabled:

```bash
open -a "Google Chrome" --args --remote-debugging-port=9222
```

Without CDP, only window counts are available.

## Kill Switch

Instantly disable all actions:
```bash
touch ~/.openclaw/skills/desktop-guardian/KILL_SWITCH
```

Remove to re-enable:
```bash
rm ~/.openclaw/skills/desktop-guardian/KILL_SWITCH
```

## Graceful Degradation

Without Hammerspoon, the skill runs in **monitor-only mode** using a Swift fallback binary. It can detect violations but cannot auto-close or dismiss anything.

## helpers.py Subcommands

```
parse_config          — Output config as key=value pairs
validate_config       — Validate config (exit 0/1)
check_quiet           — Exit 0 if NOT in quiet hours
evaluate_snapshot     — Apply policy to snapshot JSON → violations + actions
parse_query           — Convert snapshot to key=value pairs
safe_hs_command       — Generate safe hs -c command string
update_state          — Update alert cooldown state
log_violation         — Append to violation log
daily_summary         — Generate daily summary
list_apps             — List apps from last snapshot
check_cooldown        — Check if alert cooldown has expired
```

## Security

- **Never** interpolates shell variables into `hs -c` commands
- Hardcoded button blacklist: won't click Allow, Delete, Install, etc.
- Hardcoded app blacklist: won't dismiss SecurityAgent, Keychain Access, etc.
- All app names validated against `^[a-zA-Z0-9 ._-]+$`
- Config file mode 600, state uses atomic writes
- Full audit log of every action taken

## Uninstall

```bash
bash scripts/uninstall.sh
```

Removes LaunchAgent, Spoon, and init.lua entries. Preserves config/logs unless you choose to remove them. Does NOT uninstall Hammerspoon.

## [Additional Markdown]

### references/hammerspoon-setup.md

# Hammerspoon Setup Guide

## What is Hammerspoon?

Hammerspoon is an open-source macOS automation tool that bridges Lua scripting with native macOS APIs. It's the engine behind Desktop Guardian's window management and dialog dismissal.

## Installation

### Via Homebrew (recommended)
```bash
brew install --cask hammerspoon
```

### Manual
Download from https://www.hammerspoon.org/

## First-Time Setup

### 1. Launch Hammerspoon
```bash
open -a Hammerspoon
```
A menubar icon (🔨) appears.

### 2. Grant Accessibility
Hammerspoon will prompt for Accessibility access on first launch. If it doesn't:
1. System Settings → Privacy & Security → Accessibility
2. Click + and add `/Applications/Hammerspoon.app`
3. Toggle ON

### 3. Enable IPC (for `hs` CLI)
Open Hammerspoon Console (click menubar icon → Console) and run:
```lua
hs.ipc.cliInstall()
```

Or add to `~/.hammerspoon/init.lua`:
```lua
require("hs.ipc")
```

### 4. Verify
```bash
hs -c '"hello"'
# Should print: hello
```

## Desktop Guardian Spoon

The DesktopGuardian Spoon is installed to `~/.hammerspoon/Spoons/DesktopGuardian.spoon/`.

### Verify it's loaded
```bash
hs -c 'spoon.DesktopGuardian.version()'
# Returns: {"version":"2.0.0","name":"DesktopGuardian"}
```

### Test queries
```bash
hs -c 'spoon.DesktopGuardian.queryAll()'
hs -c 'spoon.DesktopGuardian.listApps()'
hs -c 'spoon.DesktopGuardian.listDialogs()'
```

## Troubleshooting

### `hs: command not found`
Run in Hammerspoon Console: `hs.ipc.cliInstall()`
Or check `/opt/homebrew/bin/hs` or `/usr/local/bin/hs`.

### Accessibility denied
- Check System Settings → Privacy & Security → Accessibility
- Try removing and re-adding Hammerspoon
- Restart Hammerspoon after granting

### Spoon not loading
- Check `~/.hammerspoon/init.lua` contains `hs.loadSpoon("DesktopGuardian")`
- Click menubar icon → Reload Config
- Check Console for errors

### references/macos-permissions.md

# macOS Permissions for Desktop Guardian

## Accessibility (Required for Full Mode)

Hammerspoon needs Accessibility permission to:
- Enumerate windows and their properties
- Detect dialog buttons via AXUIElement
- Click buttons to dismiss dialogs
- Close windows programmatically

### Granting Accessibility
1. System Settings → Privacy & Security → Accessibility
2. Click the lock to make changes
3. Add Hammerspoon.app (usually in /Applications/)
4. Toggle ON

### Verification
```bash
hs -c "hs.accessibilityState()"
# Returns: true
```

## Chrome DevTools Protocol (Optional)

For tab-level monitoring, Chrome needs `--remote-debugging-port=9222`:

### Method 1: Launch alias
```bash
alias chrome='open -a "Google Chrome" --args --remote-debugging-port=9222'
```

### Method 2: LaunchAgent wrapper
Create `~/Library/LaunchAgents/com.chrome.cdp.plist` to always launch Chrome with the flag.

### Method 3: Terminal launch
```bash
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222
```

### Security Note
CDP exposes Chrome's internals on localhost:9222. Only local processes (same user) can connect. This is the same trust boundary as Hammerspoon's Accessibility access.

## No Other Permissions Needed

- **Screen Recording**: NOT required (Hammerspoon uses AX APIs, not screen capture)
- **Full Disk Access**: NOT required
- **Automation (AppleScript)**: NOT required (replaced by Hammerspoon)

## Degraded Mode (No Permissions)

Without Hammerspoon/Accessibility, the Swift fallback uses:
- `CGWindowListCopyWindowInfo` — no permission needed, lists windows
- `NSWorkspace` — no permission needed, lists apps

Limitations: no window titles, no dialog buttons, no auto-actions.

### references/policies.md

# Desktop Guardian — Policy Configuration Guide

## Cleanup Policies

### App Whitelist (default)
Only apps in the whitelist are allowed. Everything else gets closed:
```yaml
cleanup:
  apps:
    mode: whitelist
    whitelist: [Finder, Google Chrome, Safari, Terminal]
    action: close  # close | force_close | ask
```

### Browser Window Limits
```yaml
browsers:
  chrome:
    max_windows: 3
cleanup:
  browser_windows:
    chrome:
      action: close_oldest  # close_oldest | close_newest | ask
```

### Chrome Tab Limits (requires CDP)
```yaml
browsers:
  chrome:
    max_tabs: 20
    cdp_port: 9222
cleanup:
  browser_tabs:
    chrome:
      action: close_oldest
      protect_pinned: true
```

## Dialog Policies

### Auto-dismiss known safe dialogs
```yaml
dialogs:
  auto_dismiss:
    - UserNotificationCenter    # notification banners
    - CoreServicesUIAgent       # "downloaded from internet"
  dismiss_strategy: click_default
```

### Ask user about security dialogs
```yaml
dialogs:
  ask_before_dismiss:
    - SecurityAgent
```

### Ignore noisy dialogs
```yaml
dialogs:
  ignore:
    - SomeNoisyApp
```

## Safety Guarantees

These are **hardcoded** in the Spoon and cannot be changed via config:

**Button blacklist** — never auto-clicked:
Allow, Delete, Remove, Erase, Format, Grant, Always Allow, Install, Authenticate, Permit, Trust

**App blacklist** — never auto-dismissed:
SecurityAgent, Keychain Access, System Settings, Disk Utility

**Protected apps** — never closed:
Finder, loginwindow, WindowServer, SystemUIServer, Dock, Spotlight, Hammerspoon


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "s3rous",
  "slug": "desktop-guardian",
  "displayName": "Desktop Guardian",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771789120587,
    "commit": "https://github.com/openclaw/skills/commit/2bd3930e050370b5c31af37566d79cba9d879ee4"
  },
  "history": []
}
```

### assets/config.example.yaml

```yaml
version: 2

monitor:
  interval: 60
  osascript_timeout: 10

browsers:
  chrome:
    enabled: true
    max_windows: 3
    max_tabs: 20
    cdp_port: 9222
  safari:
    enabled: true
    max_windows: 3
    max_tabs: 10
    webcontent_baseline: 1

cleanup:
  enabled: true
  apps:
    mode: whitelist
    whitelist:
      - Finder
      - Google Chrome
      - Safari
      - Terminal
      - TextEdit
      - System Settings
    action: close
  browser_windows:
    chrome:
      action: close_oldest
    safari:
      action: close_oldest
  browser_tabs:
    chrome:
      action: close_oldest
      protect_pinned: true

dialogs:
  enabled: true
  auto_dismiss:
    - UserNotificationCenter
    - CoreServicesUIAgent
  ask_before_dismiss:
    - SecurityAgent
  ignore: []
  dismiss_strategy: click_default

alerts:
  cooldown: 1800
  methods:
    - openclaw_wake
    - osascript
  notify_on_actions: true

quiet_hours:
  enabled: false
  start: "23:00"
  end: "07:00"

reporting:
  enabled: true
  daily_summary: true
  summary_time: "09:00"
  log_file: ~/.openclaw/skills/desktop-guardian/violations.log
  max_log_size_mb: 10
```

### scripts/desktop-query.swift

```swift
import Foundation
import CoreGraphics
import AppKit

// Desktop Guardian v2 — Swift CLI fallback for degraded mode (no Hammerspoon)
// Zero permissions needed: CGWindowList + NSWorkspace
// Compile: swiftc -O desktop-query.swift -o desktop-query

func main() -> Never {
    let dialogOwners: Set<String> = [
        "UserNotificationCenter", "CoreServicesUIAgent", "SecurityAgent",
        "SystemUIServer", "universalAccessAuthWarn", "AXVisualSupportAgent",
        "coreauthd"
    ]

    var windowsByApp: [String: [[String: Any]]] = [:]
    var dialogList: [[String: Any]] = []

    // CGWindowList: on-screen windows
    if let windowList = CGWindowListCopyWindowInfo([.optionOnScreenOnly], kCGNullWindowID) as? [[String: Any]] {
        for win in windowList {
            guard let ownerName = win[kCGWindowOwnerName as String] as? String else { continue }
            let layer = win[kCGWindowLayer as String] as? Int ?? 0
            let title = win[kCGWindowName as String] as? String ?? ""
            let wid = win[kCGWindowNumber as String] as? Int ?? 0

            if layer == 0 {
                let winInfo: [String: Any] = ["id": wid, "title": title, "minimized": false, "fullscreen": false]
                windowsByApp[ownerName, default: []].append(winInfo)
            } else if dialogOwners.contains(ownerName) {
                dialogList.append([
                    "app": ownerName,
                    "bundleId": "",
                    "title": title,
                    "buttons": [] as [String],  // Can't detect buttons without Accessibility
                    "defaultButton": NSNull(),
                    "windowId": wid
                ])
            }
        }
    }

    // NSWorkspace: running GUI apps
    var apps: [[String: Any]] = []
    var summary: [String: Any] = ["totalWindows": 0, "windowsByApp": [:] as [String: Int], "dialogCount": dialogList.count]
    var totalWindows = 0
    var windowCounts: [String: Int] = [:]

    for app in NSWorkspace.shared.runningApplications {
        guard app.activationPolicy == .regular else { continue }
        let name = app.localizedName ?? "Unknown"
        let wins = windowsByApp[name] ?? []
        apps.append([
            "name": name,
            "bundleId": app.bundleIdentifier ?? "",
            "pid": app.processIdentifier,
            "windowCount": wins.count,
            "windows": wins,
            "hidden": app.isHidden
        ])
        totalWindows += wins.count
        windowCounts[name] = wins.count
    }

    summary["totalWindows"] = totalWindows
    summary["windowsByApp"] = windowCounts

    let formatter = ISO8601DateFormatter()
    formatter.formatOptions = [.withInternetDateTime]
    formatter.timeZone = TimeZone.current

    let front = NSWorkspace.shared.frontmostApplication?.localizedName ?? ""

    let output: [String: Any] = [
        "timestamp": formatter.string(from: Date()),
        "frontmostApp": front,
        "apps": apps,
        "dialogs": dialogList,
        "chromeTabs": ["count": -1, "tabs": [] as [Any], "cdpAvailable": false] as [String: Any],
        "summary": summary
    ]

    do {
        let data = try JSONSerialization.data(withJSONObject: output, options: [.prettyPrinted, .sortedKeys])
        if let json = String(data: data, encoding: .utf8) {
            print(json)
        }
    } catch {
        print("{\"error\":\"json serialization failed\"}")
    }

    exit(0)
}

main()
```

### scripts/helpers.py

```python
#!/usr/bin/env python3
"""Desktop Guardian v2 — helpers.py
Config parsing, snapshot evaluation, safe hs command generation, state management.
"""

import json
import os
import re
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

# Try to import yaml; if missing, provide a clear error
try:
    import yaml
except ImportError:
    if len(sys.argv) > 1 and sys.argv[1] != "install_pyyaml":
        print("ERROR: PyYAML not installed. Run: pip3 install pyyaml", file=sys.stderr)
        sys.exit(1)

# --- Constants ---
CONFIG_DIR = Path.home() / ".openclaw" / "skills" / "desktop-guardian"
CONFIG_FILE = CONFIG_DIR / "policy.yaml"
STATE_FILE = CONFIG_DIR / "state.json"
LOG_DIR = Path.home() / "Library" / "Logs" / "desktop-guardian"
KILL_SWITCH = CONFIG_DIR / "KILL_SWITCH"

APP_NAME_PATTERN = re.compile(r'^[a-zA-Z0-9 ._-]{1,100}$')
VALID_ACTIONS = {"close", "force_close", "close_oldest", "close_newest", "ask"}
VALID_MODES = {"whitelist", "blacklist", "off"}
VALID_STRATEGIES = {"click_default", "escape", "ask"}

# Apps that must never be auto-closed (hardcoded safety)
PROTECTED_APPS = frozenset([
    "Finder", "loginwindow", "WindowServer", "SystemUIServer",
    "Dock", "Spotlight", "Hammerspoon",
])

DEFAULT_CONFIG = {
    "version": 2,
    "monitor": {"interval": 60, "osascript_timeout": 10},
    "browsers": {
        "chrome": {"enabled": True, "max_windows": 3, "max_tabs": 20, "cdp_port": 9222},
        "safari": {"enabled": True, "max_windows": 3, "max_tabs": 10, "webcontent_baseline": 1},
    },
    "cleanup": {
        "enabled": True,
        "apps": {
            "mode": "whitelist",
            "whitelist": ["Finder", "Google Chrome", "Safari", "Terminal", "TextEdit", "System Settings"],
            "action": "close",
        },
        "browser_windows": {
            "chrome": {"action": "close_oldest"},
            "safari": {"action": "close_oldest"},
        },
        "browser_tabs": {
            "chrome": {"action": "close_oldest", "protect_pinned": True},
        },
    },
    "dialogs": {
        "enabled": True,
        "auto_dismiss": ["UserNotificationCenter", "CoreServicesUIAgent"],
        "ask_before_dismiss": ["SecurityAgent"],
        "ignore": [],
        "dismiss_strategy": "click_default",
    },
    "alerts": {
        "cooldown": 1800,
        "methods": ["openclaw_wake", "osascript"],
        "notify_on_actions": True,
    },
    "quiet_hours": {"enabled": False, "start": "23:00", "end": "07:00"},
    "reporting": {
        "enabled": True,
        "daily_summary": True,
        "summary_time": "09:00",
        "log_file": str(CONFIG_DIR / "violations.log"),
        "max_log_size_mb": 10,
    },
}


def load_config():
    """Load and validate config, returning merged with defaults."""
    if not CONFIG_FILE.exists():
        return DEFAULT_CONFIG

    # Check permissions
    stat = CONFIG_FILE.stat()
    mode = oct(stat.st_mode)[-3:]
    if mode not in ("600", "640", "644"):
        print(f"WARNING: config file has mode {mode}, expected 600", file=sys.stderr)

    with open(CONFIG_FILE) as f:
        cfg = yaml.safe_load(f) or {}

    if cfg.get("version") != 2:
        print("WARNING: config version is not 2. Merging with v2 defaults. "
              "Please update your policy.yaml to version 2 — see assets/config.example.yaml", file=sys.stderr)
        # Treat as partial config — merge user values on top of v2 defaults
        # but force version to 2 so the merged result is valid
        cfg["version"] = 2

    # Deep merge with defaults (user overrides win, missing keys get defaults)
    return _deep_merge(DEFAULT_CONFIG, cfg)


def _deep_merge(base, override):
    result = base.copy()
    for k, v in override.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            result[k] = _deep_merge(result[k], v)
        else:
            result[k] = v
    return result


def validate_app_name(name):
    return bool(APP_NAME_PATTERN.match(name))


# --- Subcommands ---

def cmd_parse_config():
    """Output config as flat key=value pairs for bash."""
    cfg = load_config()

    def flatten(d, prefix=""):
        for k, v in d.items():
            key = f"{prefix}{k}" if not prefix else f"{prefix}_{k}"
            if isinstance(v, dict):
                flatten(v, key)
            elif isinstance(v, list):
                print(f'{key}="{"|".join(str(x) for x in v)}"')
            elif isinstance(v, bool):
                print(f'{key}={"true" if v else "false"}')
            else:
                print(f'{key}="{v}"')

    flatten(cfg)


def cmd_validate_config():
    """Validate config file, exit 0 if valid."""
    try:
        cfg = load_config()
        errors = []
        interval = cfg.get("monitor", {}).get("interval", 60)
        if interval < 30:
            errors.append(f"monitor.interval must be >= 30, got {interval}")

        cleanup = cfg.get("cleanup", {})
        apps_cfg = cleanup.get("apps", {})
        mode = apps_cfg.get("mode", "whitelist")
        if mode not in VALID_MODES:
            errors.append(f"cleanup.apps.mode must be one of {VALID_MODES}, got {mode}")

        action = apps_cfg.get("action", "close")
        if action not in VALID_ACTIONS:
            errors.append(f"cleanup.apps.action must be one of {VALID_ACTIONS}, got {action}")

        strategy = cfg.get("dialogs", {}).get("dismiss_strategy", "click_default")
        if strategy not in VALID_STRATEGIES:
            errors.append(f"dialogs.dismiss_strategy must be one of {VALID_STRATEGIES}, got {strategy}")

        # Upper bounds on numeric values
        for browser_key in ("chrome", "safari"):
            bcfg = cfg.get("browsers", {}).get(browser_key, {})
            mw = bcfg.get("max_windows", 3)
            if mw > 100:
                errors.append(f"browsers.{browser_key}.max_windows must be <= 100, got {mw}")
            mt = bcfg.get("max_tabs", 20)
            if mt > 500:
                errors.append(f"browsers.{browser_key}.max_tabs must be <= 500, got {mt}")

        if interval > 3600:
            errors.append(f"monitor.interval must be <= 3600, got {interval}")

        cooldown = cfg.get("alerts", {}).get("cooldown", 1800)
        if cooldown < 60:
            errors.append(f"alerts.cooldown must be >= 60, got {cooldown}")
        if cooldown > 86400:
            errors.append(f"alerts.cooldown must be <= 86400, got {cooldown}")

        whitelist = apps_cfg.get("whitelist", [])
        if len(whitelist) > 50:
            errors.append(f"cleanup.apps.whitelist must have <= 50 entries, got {len(whitelist)}")

        # Validate app names in whitelist
        for app in whitelist:
            if not validate_app_name(app):
                errors.append(f"invalid app name in whitelist: {app}")

        if errors:
            for e in errors:
                print(f"ERROR: {e}", file=sys.stderr)
            sys.exit(1)
        print("OK")
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_check_quiet():
    """Exit 0 if NOT in quiet hours (ok to run). Exit 1 if in quiet hours."""
    cfg = load_config()
    qh = cfg.get("quiet_hours", {})
    if not qh.get("enabled", False):
        sys.exit(0)

    now = datetime.now()
    current = now.hour * 60 + now.minute
    start_parts = qh.get("start", "23:00").split(":")
    end_parts = qh.get("end", "07:00").split(":")
    start = int(start_parts[0]) * 60 + int(start_parts[1])
    end_ = int(end_parts[0]) * 60 + int(end_parts[1])

    if start > end_:  # crosses midnight
        if current >= start or current < end_:
            sys.exit(1)
    else:
        if start <= current < end_:
            sys.exit(1)
    sys.exit(0)


def cmd_evaluate_snapshot(json_str):
    """Evaluate a DG.queryAll() snapshot against policy. Output JSON with violations and actions."""
    cfg = load_config()
    snapshot = json.loads(json_str)

    violations = []
    actions = []

    cleanup = cfg.get("cleanup", {})
    cleanup_enabled = cleanup.get("enabled", True)
    browsers_cfg = cfg.get("browsers", {})
    apps_cfg = cleanup.get("apps", {})
    dialogs_cfg = cfg.get("dialogs", {})

    # --- Check browser windows ---
    browser_map = {
        "Google Chrome": "chrome",
        "Safari": "safari",
    }

    apps_in_snapshot = {a["name"]: a for a in snapshot.get("apps", [])}

    for app_name, browser_key in browser_map.items():
        bcfg = browsers_cfg.get(browser_key, {})
        if not bcfg.get("enabled", True):
            continue
        max_win = bcfg.get("max_windows", 3)
        app_data = apps_in_snapshot.get(app_name)
        if app_data and app_data["windowCount"] > max_win:
            excess = app_data["windowCount"] - max_win
            violations.append({
                "type": "excess_browser_windows",
                "app": app_name,
                "count": app_data["windowCount"],
                "max": max_win,
                "excess": excess,
            })
            if cleanup_enabled:
                bw_cfg = cleanup.get("browser_windows", {}).get(browser_key, {})
                act = bw_cfg.get("action", "close_oldest")
                if act == "close_oldest":
                    # Close windows from the end (oldest = highest index)
                    windows = sorted(app_data.get("windows", []), key=lambda w: w.get("index", 0), reverse=True)
                    for w in windows[:excess]:
                        idx = w.get("index", 1)
                        actions.append({
                            "type": "close_window",
                            "app": app_name,
                            "windowIndex": idx,
                            "title": w.get("title", ""),
                            "hs_command": _safe_hs_close_window(app_name, idx),
                        })
                elif act == "ask":
                    actions.append({"type": "ask_user", "message": f"{app_name} has {app_data['windowCount']} windows (max {max_win})"})

    # --- Check Chrome tabs via CDP ---
    chrome_cfg = browsers_cfg.get("chrome", {})
    max_tabs = chrome_cfg.get("max_tabs", 20)
    chrome_tabs = snapshot.get("chromeTabs", {})
    if chrome_tabs and chrome_tabs.get("cdpAvailable") and chrome_tabs.get("count", 0) > max_tabs:
        excess = chrome_tabs["count"] - max_tabs
        violations.append({
            "type": "excess_chrome_tabs",
            "count": chrome_tabs["count"],
            "max": max_tabs,
            "excess": excess,
        })
        if cleanup_enabled:
            tab_cfg = cleanup.get("browser_tabs", {}).get("chrome", {})
            tab_action = tab_cfg.get("action", "close_oldest")
            if tab_action in ("close_oldest", "close_newest"):
                tabs = chrome_tabs.get("tabs", [])
                if tab_action == "close_oldest":
                    tabs_to_close = tabs[:excess]
                else:
                    tabs_to_close = tabs[-excess:]
                for t in tabs_to_close:
                    tid = t.get("id", "")
                    if re.match(r'^[a-zA-Z0-9-]+$', tid):
                        actions.append({
                            "type": "close_tab",
                            "tabId": tid,
                            "title": t.get("title", ""),
                            "hs_command": _safe_hs_close_tab(tid),
                        })
            elif tab_action == "ask":
                actions.append({"type": "ask_user", "message": f"Chrome has {chrome_tabs['count']} tabs (max {max_tabs})"})

    # --- Check unexpected apps ---
    if apps_cfg.get("mode") == "whitelist":
        whitelist = set(apps_cfg.get("whitelist", []))
        # Always allow protected apps and Hammerspoon
        whitelist.update(PROTECTED_APPS)
        whitelist.add("Hammerspoon")

        for app_data in snapshot.get("apps", []):
            name = app_data["name"]
            if name not in whitelist and name not in PROTECTED_APPS:
                violations.append({
                    "type": "unexpected_app",
                    "app": name,
                    "windowCount": app_data["windowCount"],
                })
                if cleanup_enabled:
                    action = apps_cfg.get("action", "close")
                    if action == "close":
                        actions.append({
                            "type": "close_app",
                            "app": name,
                            "hs_command": _safe_hs_close_app(name),
                        })
                    elif action == "force_close":
                        actions.append({
                            "type": "force_close_app",
                            "app": name,
                            "hs_command": _safe_hs_force_close_app(name),
                        })
                    elif action == "ask":
                        actions.append({"type": "ask_user", "message": f"Unexpected app: {name}"})

    # --- Check dialogs ---
    if dialogs_cfg.get("enabled", True):
        auto_dismiss = set(dialogs_cfg.get("auto_dismiss", []))
        ask_before = set(dialogs_cfg.get("ask_before_dismiss", []))
        ignore_list = set(dialogs_cfg.get("ignore", []))
        strategy = dialogs_cfg.get("dismiss_strategy", "click_default")

        for dialog in snapshot.get("dialogs", []):
            dapp = dialog.get("app", "")
            if dapp in ignore_list:
                continue

            violations.append({
                "type": "dialog",
                "app": dapp,
                "title": dialog.get("title", ""),
                "buttons": dialog.get("buttons", []),
            })

            if dapp in auto_dismiss and cleanup_enabled:
                if strategy == "click_default":
                    btn = dialog.get("defaultButton") or "OK"
                    actions.append({
                        "type": "dismiss_dialog",
                        "app": dapp,
                        "button": btn,
                        "hs_command": _safe_hs_dismiss_dialog(dapp, "DEFAULT"),
                    })
                elif strategy == "escape":
                    actions.append({
                        "type": "dismiss_dialog_escape",
                        "app": dapp,
                        "hs_command": 'hs -c \'spoon.DesktopGuardian.sendKeystroke("escape", nil)\'',
                    })
            elif dapp in ask_before or "*" in ask_before:
                actions.append({
                    "type": "ask_user",
                    "message": f"Dialog from {dapp}: {dialog.get('title', '')} — Buttons: {dialog.get('buttons', [])}",
                })

    output = {"violations": violations, "actions": actions}
    print(json.dumps(output))


def _lua_escape(s):
    """Escape a string for safe embedding in a Lua string literal."""
    # Use Lua long string if possible, otherwise escape
    s = s.replace("\\", "\\\\").replace('"', '\\"').replace("'", "\\'")
    return s


def _safe_hs_close_window(app_name, index):
    if not validate_app_name(app_name):
        return None
    return f'hs -c \'spoon.DesktopGuardian.closeWindow("{_lua_escape(app_name)}", {int(index)})\''


def _safe_hs_close_app(app_name):
    if not validate_app_name(app_name):
        return None
    return f'hs -c \'spoon.DesktopGuardian.closeApp("{_lua_escape(app_name)}")\''


def _safe_hs_force_close_app(app_name):
    if not validate_app_name(app_name):
        return None
    return f'hs -c \'spoon.DesktopGuardian.forceCloseApp("{_lua_escape(app_name)}")\''


def _safe_hs_close_tab(tab_id):
    if not re.match(r'^[a-zA-Z0-9-]+$', tab_id):
        return None
    return f'hs -c \'spoon.DesktopGuardian.closeTab("{tab_id}")\''


def _safe_hs_dismiss_dialog(app_name, button_text):
    if not validate_app_name(app_name):
        return None
    return f'hs -c \'spoon.DesktopGuardian.dismissDialog("{_lua_escape(app_name)}", "{_lua_escape(button_text)}")\''


def cmd_safe_hs_command(action, *args):
    """Generate a safe hs -c command string."""
    generators = {
        "close_window": lambda: _safe_hs_close_window(args[0], int(args[1])) if len(args) >= 2 else None,
        "close_app": lambda: _safe_hs_close_app(args[0]) if len(args) >= 1 else None,
        "force_close_app": lambda: _safe_hs_force_close_app(args[0]) if len(args) >= 1 else None,
        "close_tab": lambda: _safe_hs_close_tab(args[0]) if len(args) >= 1 else None,
        "dismiss_dialog": lambda: _safe_hs_dismiss_dialog(args[0], args[1]) if len(args) >= 2 else None,
    }
    gen = generators.get(action)
    if not gen:
        print(f"ERROR: unknown action: {action}", file=sys.stderr)
        sys.exit(1)
    result = gen()
    if result is None:
        print("ERROR: invalid arguments", file=sys.stderr)
        sys.exit(1)
    print(result)


def cmd_update_state(alert_type, timestamp=None):
    """Update cooldown state for an alert type."""
    ts = int(timestamp) if timestamp else int(time.time())
    state = _load_state()
    state.setdefault("last_alerts", {})[alert_type] = ts
    _save_state(state)


def cmd_log_violation(vtype, detail):
    """Append a violation to the log file."""
    cfg = load_config()
    log_file = Path(cfg.get("reporting", {}).get("log_file", str(CONFIG_DIR / "violations.log")))
    log_file = Path(str(log_file).replace("~", str(Path.home())))
    log_file.parent.mkdir(parents=True, exist_ok=True, mode=0o700)

    # Rotate if too large
    max_mb = cfg.get("reporting", {}).get("max_log_size_mb", 10)
    if log_file.exists() and log_file.stat().st_size > max_mb * 1024 * 1024:
        rotated = log_file.with_suffix(".log.1")
        if rotated.exists():
            rotated.unlink()
        log_file.rename(rotated)

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{ts}] {vtype}: {detail}\n")


def cmd_daily_summary():
    """Generate daily summary from state."""
    state = _load_state()
    summary = state.get("daily_summary", {})
    print(json.dumps(summary, indent=2))


def cmd_check_cooldown(alert_type):
    """Exit 0 if alert can be sent (cooldown expired), exit 1 if still cooling down."""
    cfg = load_config()
    cooldown = cfg.get("alerts", {}).get("cooldown", 1800)
    state = _load_state()
    last = state.get("last_alerts", {}).get(alert_type, 0)
    if time.time() - last >= cooldown:
        sys.exit(0)
    else:
        remaining = int(cooldown - (time.time() - last))
        print(f"cooldown: {remaining}s remaining", file=sys.stderr)
        sys.exit(1)


def cmd_list_apps():
    """List apps from the most recent snapshot in state (for reference)."""
    state = _load_state()
    apps = state.get("last_snapshot_apps", [])
    for app in apps:
        print(app)


def _default_state():
    return {"version": 2, "last_alerts": {}, "daily_summary": {"date": "", "violations": [], "actions_taken": []}, "stats": {"checks_today": 0, "alerts_today": 0}}

def _load_state():
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE) as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError("state is not a dict")
            return data
        except (json.JSONDecodeError, ValueError) as e:
            print(f"WARNING: corrupt state.json, resetting to defaults: {e}", file=sys.stderr)
            default = _default_state()
            _save_state(default)
            return default
    return _default_state()


def _save_state(state):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    tmp = STATE_FILE.with_suffix(".tmp")
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(str(tmp), str(STATE_FILE))
    os.chmod(str(STATE_FILE), 0o600)


def cmd_parse_query(json_str):
    """Convert snapshot JSON to key=value pairs."""
    data = json.loads(json_str)
    summary = data.get("summary", {})
    print(f'total_windows={summary.get("totalWindows", 0)}')
    print(f'dialog_count={summary.get("dialogCount", 0)}')
    print(f'frontmost_app="{data.get("frontmostApp", "")}"')
    wba = summary.get("windowsByApp", {})
    for app, count in wba.items():
        safe = app.replace(" ", "_").replace(".", "_")
        print(f'windows_{safe}={count}')
    ct = data.get("chromeTabs", {})
    if ct:
        print(f'chrome_tabs_cdp={ct.get("cdpAvailable", False)}')
        print(f'chrome_tabs_count={ct.get("count", -1)}')


# --- Main ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: helpers.py <command> [args...]", file=sys.stderr)
        print("Commands: parse_config, validate_config, check_quiet, evaluate_snapshot,", file=sys.stderr)
        print("          parse_query, safe_hs_command, update_state, log_violation,", file=sys.stderr)
        print("          daily_summary, list_apps, check_cooldown", file=sys.stderr)
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "parse_config":
        cmd_parse_config()
    elif cmd == "validate_config":
        cmd_validate_config()
    elif cmd == "check_quiet":
        cmd_check_quiet()
    elif cmd == "evaluate_snapshot":
        if len(sys.argv) < 3:
            print("Usage: helpers.py evaluate_snapshot <json>", file=sys.stderr)
            sys.exit(1)
        cmd_evaluate_snapshot(sys.argv[2])
    elif cmd == "parse_query":
        if len(sys.argv) < 3:
            print("Usage: helpers.py parse_query <json>", file=sys.stderr)
            sys.exit(1)
        cmd_parse_query(sys.argv[2])
    elif cmd == "safe_hs_command":
        if len(sys.argv) < 3:
            print("Usage: helpers.py safe_hs_command <action> <args...>", file=sys.stderr)
            sys.exit(1)
        cmd_safe_hs_command(sys.argv[2], *sys.argv[3:])
    elif cmd == "update_state":
        if len(sys.argv) < 3:
            print("Usage: helpers.py update_state <type> [timestamp]", file=sys.stderr)
            sys.exit(1)
        cmd_update_state(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    elif cmd == "log_violation":
        if len(sys.argv) < 4:
            print("Usage: helpers.py log_violation <type> <detail>", file=sys.stderr)
            sys.exit(1)
        cmd_log_violation(sys.argv[2], sys.argv[3])
    elif cmd == "daily_summary":
        cmd_daily_summary()
    elif cmd == "list_apps":
        cmd_list_apps()
    elif cmd == "check_cooldown":
        if len(sys.argv) < 3:
            print("Usage: helpers.py check_cooldown <type>", file=sys.stderr)
            sys.exit(1)
        cmd_check_cooldown(sys.argv[2])
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)
```

### scripts/install.sh

```shell
#!/usr/bin/env bash
# Desktop Guardian v2 — Installation Script
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
CONFIG_DIR="$HOME/.openclaw/skills/desktop-guardian"
LOG_DIR="$HOME/Library/Logs/desktop-guardian"
LAUNCH_AGENT_LABEL="com.openclaw.desktop-guardian"
LAUNCH_AGENT_PLIST="$HOME/Library/LaunchAgents/${LAUNCH_AGENT_LABEL}.plist"
OLD_AGENT_LABEL="com.roy.desktop-monitor"
OLD_AGENT_PLIST="$HOME/Library/LaunchAgents/${OLD_AGENT_LABEL}.plist"
HS_SPOON_DIR="$HOME/.hammerspoon/Spoons"

info()  { echo "✅ $*"; }
warn()  { echo "⚠️  $*"; }
err()   { echo "❌ $*"; exit 1; }
step()  { echo ""; echo "▶ $*"; }

# --- Pre-checks ---
step "Checking prerequisites"
[[ "$(uname -s)" == "Darwin" ]] || err "macOS required"
command -v python3 &>/dev/null || err "python3 not found"
command -v brew &>/dev/null || err "Homebrew not found"
info "macOS + python3 + Homebrew OK"

# --- PyYAML ---
step "Checking PyYAML"
if python3 -c "import yaml" 2>/dev/null; then
    info "PyYAML already installed"
else
    echo "Installing PyYAML..."
    pip3 install --user pyyaml
    info "PyYAML installed"
fi

# --- Hammerspoon ---
step "Checking Hammerspoon"
if brew list --cask hammerspoon &>/dev/null 2>&1; then
    info "Hammerspoon already installed"
else
    echo "Installing Hammerspoon..."
    brew install --cask hammerspoon
    info "Hammerspoon installed"
fi

# Start Hammerspoon if not running
if ! pgrep -x "Hammerspoon" &>/dev/null; then
    echo "Starting Hammerspoon..."
    open -a Hammerspoon
    sleep 3
fi

# Ensure ~/.hammerspoon exists
mkdir -p "$HOME/.hammerspoon"

# --- IPC CLI ---
step "Checking hs CLI (IPC)"
# Ensure hs.ipc is loaded
INIT_LUA="$HOME/.hammerspoon/init.lua"
touch "$INIT_LUA"

if ! grep -q 'require.*hs.ipc' "$INIT_LUA" 2>/dev/null; then
    echo 'require("hs.ipc")' >> "$INIT_LUA"
    info "Added hs.ipc to init.lua"
fi

# Install the CLI tool
if command -v hs &>/dev/null; then
    info "hs CLI already available"
else
    # Try installing via Hammerspoon
    echo "Installing hs CLI..."
    # Reload to pick up hs.ipc
    if command -v hs &>/dev/null; then
        hs -c "hs.ipc.cliInstall()" 2>/dev/null || true
    else
        warn "hs CLI not found. After granting Accessibility, run: hs -c 'hs.ipc.cliInstall()'"
    fi
fi

# --- Install Spoon ---
step "Installing DesktopGuardian Spoon"
mkdir -p "$HS_SPOON_DIR"
cp -r "$PROJECT_DIR/Spoons/DesktopGuardian.spoon" "$HS_SPOON_DIR/"
info "Spoon copied to $HS_SPOON_DIR/DesktopGuardian.spoon"

# Add Spoon load to init.lua
if ! grep -q 'DesktopGuardian' "$INIT_LUA" 2>/dev/null; then
    cat >> "$INIT_LUA" << 'EOF'

-- BEGIN desktop-guardian (managed by OpenClaw)
hs.loadSpoon("DesktopGuardian")
-- END desktop-guardian
EOF
    info "Added DesktopGuardian Spoon load to init.lua"
else
    info "DesktopGuardian already in init.lua"
fi

# Reload Hammerspoon
if command -v hs &>/dev/null; then
    hs -c "hs.reload()" 2>/dev/null || true
    sleep 2
    info "Hammerspoon config reloaded"
fi

# --- Accessibility check ---
step "Checking Accessibility permission"
if command -v hs &>/dev/null; then
    ACC=$(hs -c "hs.accessibilityState()" 2>/dev/null || echo "false")
    if [[ "$ACC" == "true" ]]; then
        info "Accessibility permission granted"
    else
        warn "Hammerspoon needs Accessibility permission"
        echo "Opening System Settings → Privacy & Security → Accessibility..."
        open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility" 2>/dev/null || \
            open "/System/Library/PreferencePanes/Security.prefPane" 2>/dev/null || true
        echo ""
        echo "Please add Hammerspoon.app to the Accessibility list, then press Enter..."
        
        # Poll for up to 60s
        TIMEOUT=60
        ELAPSED=0
        while [[ $ELAPSED -lt $TIMEOUT ]]; do
            ACC=$(hs -c "hs.accessibilityState()" 2>/dev/null || echo "false")
            if [[ "$ACC" == "true" ]]; then
                info "Accessibility permission granted!"
                break
            fi
            sleep 5
            ELAPSED=$((ELAPSED + 5))
        done
        
        if [[ "$ACC" != "true" ]]; then
            warn "Accessibility not granted. Running in degraded (monitor-only) mode."
        fi
    fi
else
    warn "hs CLI not available yet. Accessibility check skipped."
fi

# --- Compile Swift fallback ---
step "Compiling Swift fallback"
if swiftc -O "$SCRIPT_DIR/desktop-query.swift" -o "$SCRIPT_DIR/desktop-query" 2>/dev/null; then
    info "Swift fallback compiled"
else
    warn "Swift compilation failed. Degraded mode fallback won't be available."
fi

# --- Config directory ---
step "Setting up config directory"
mkdir -p "$CONFIG_DIR"
chmod 700 "$CONFIG_DIR"
if [[ ! -f "$CONFIG_DIR/policy.yaml" ]]; then
    cp "$PROJECT_DIR/assets/config.example.yaml" "$CONFIG_DIR/policy.yaml"
    chmod 600 "$CONFIG_DIR/policy.yaml"
    info "Default policy.yaml created"
else
    info "policy.yaml already exists (preserved)"
fi

# --- Log directory ---
mkdir -p "$LOG_DIR"
chmod 700 "$LOG_DIR"
info "Log directory: $LOG_DIR"

# --- Migrate old com.roy.desktop-monitor ---
step "Checking for legacy desktop-monitor"
if [[ -f "$OLD_AGENT_PLIST" ]]; then
    echo "Found legacy $OLD_AGENT_LABEL"
    echo "Unloading old LaunchAgent..."
    launchctl bootout "gui/$(id -u)" "$OLD_AGENT_PLIST" 2>/dev/null || \
        launchctl unload "$OLD_AGENT_PLIST" 2>/dev/null || true
    mv "$OLD_AGENT_PLIST" "$OLD_AGENT_PLIST.migrated"
    info "Old desktop-monitor disabled and marked as migrated"
fi

# --- Install LaunchAgent ---
step "Installing LaunchAgent"
cat > "$LAUNCH_AGENT_PLIST" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>${LAUNCH_AGENT_LABEL}</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/bash</string>
        <string>${SCRIPT_DIR}/monitor.sh</string>
    </array>
    <key>StartInterval</key>
    <integer>60</integer>
    <key>StandardOutPath</key>
    <string>${LOG_DIR}/monitor.log</string>
    <key>StandardErrorPath</key>
    <string>${LOG_DIR}/monitor.err.log</string>
    <key>EnvironmentVariables</key>
    <dict>
        <key>PATH</key>
        <string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string>
    </dict>
</dict>
</plist>
EOF
chmod 644 "$LAUNCH_AGENT_PLIST"

# Bootstrap
launchctl bootout "gui/$(id -u)/$LAUNCH_AGENT_LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$LAUNCH_AGENT_PLIST"
info "LaunchAgent installed and started"

# --- Make monitor.sh executable ---
chmod +x "$SCRIPT_DIR/monitor.sh"

# --- Done ---
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Desktop Guardian v2 installed!"
echo ""
echo "Config:     $CONFIG_DIR/policy.yaml"
echo "Logs:       $LOG_DIR/"
echo "Kill switch: touch $CONFIG_DIR/KILL_SWITCH"
echo ""
echo "━━━ Chrome Tab Monitoring (Optional) ━━━"
echo "To enable Chrome tab counting/closing via CDP:"
echo "  1. Quit Chrome"
echo "  2. Edit Chrome launch to include: --remote-debugging-port=9222"
echo "     macOS: Add to /Applications/Google Chrome.app wrapper or alias:"
echo "     open -a 'Google Chrome' --args --remote-debugging-port=9222"
echo "  3. Or create a LaunchAgent to set the flag permanently"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### scripts/monitor.sh

```shell
#!/usr/bin/env bash
# Desktop Guardian v2 — Monitor Script
# Called by LaunchAgent every 60 seconds.
# NEVER interpolates shell variables into hs -c strings.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
HELPERS="$SCRIPT_DIR/helpers.py"
CONFIG_DIR="$HOME/.openclaw/skills/desktop-guardian"
KILL_SWITCH="$CONFIG_DIR/KILL_SWITCH"
LOG_DIR="$HOME/Library/Logs/desktop-guardian"
SWIFT_FALLBACK="$SCRIPT_DIR/desktop-query"

# Ensure directories exist
mkdir -p "$CONFIG_DIR" && chmod 700 "$CONFIG_DIR" || true
mkdir -p "$LOG_DIR" && chmod 700 "$LOG_DIR" || true

# Always exit 0 — LaunchAgent should never see failures
trap 'exit 0' ERR

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*"
}

# 1. Kill switch check
if [[ -f "$KILL_SWITCH" ]]; then
    log "Kill switch active, aborting"
    exit 0
fi

# 2. Check quiet hours
if ! python3 "$HELPERS" check_quiet 2>/dev/null; then
    log "Quiet hours active, skipping"
    exit 0
fi

# 3. Determine mode: full (Hammerspoon) or degraded (Swift fallback)
MODE="degraded"
SNAPSHOT=""

if command -v hs &>/dev/null; then
    # Test if Hammerspoon is responsive
    ACC=$(hs -c 'spoon.DesktopGuardian.accessibilityState()' 2>/dev/null || echo '{"accessible":false}')
    if echo "$ACC" | python3 -c "import sys,json; d=json.load(sys.stdin); sys.exit(0 if d.get('accessible') else 1)" 2>/dev/null; then
        MODE="full"
    fi
fi

# 4. Query desktop state
if [[ "$MODE" == "full" ]]; then
    SNAPSHOT=$(hs -c 'spoon.DesktopGuardian.queryAll()' 2>/dev/null || echo '{}')
elif [[ -x "$SWIFT_FALLBACK" ]]; then
    SNAPSHOT=$("$SWIFT_FALLBACK" 2>/dev/null || echo '{}')
    log "WARNING: Running in degraded mode (no Hammerspoon). Cleanup disabled."
else
    log "ERROR: Neither Hammerspoon nor Swift fallback available"
    exit 0
fi

# 5. Validate snapshot
if [[ -z "$SNAPSHOT" || "$SNAPSHOT" == "{}" ]]; then
    log "ERROR: Empty snapshot"
    exit 0
fi

# 6. Evaluate snapshot against policy
EVAL_RESULT=$(python3 "$HELPERS" evaluate_snapshot "$SNAPSHOT" 2>/dev/null || echo '{"violations":[],"actions":[]}')

# Parse violations and actions
VIOLATION_COUNT=$(echo "$EVAL_RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d.get('violations',[])))" 2>/dev/null || echo "0")
ACTION_COUNT=$(echo "$EVAL_RESULT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(len(d.get('actions',[])))" 2>/dev/null || echo "0")

if [[ "$VIOLATION_COUNT" == "0" ]]; then
    exit 0
fi

log "Found $VIOLATION_COUNT violations, $ACTION_COUNT actions to take"

# 7. Execute actions (only in full mode)
ACTIONS_TAKEN=()
ASK_MESSAGES=()

if [[ "$MODE" == "full" && "$ACTION_COUNT" -gt "0" ]]; then
    # Extract and execute each action
    # Use Python to iterate actions safely — NO shell interpolation into hs -c
    while IFS= read -r action_line; do
        ACTION_TYPE=$(echo "$action_line" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('type',''))" 2>/dev/null)
        
        case "$ACTION_TYPE" in
            close_window|close_app|force_close_app|close_tab|dismiss_dialog|dismiss_dialog_escape)
                # Get the pre-built safe hs command from helpers.py
                HS_CMD=$(echo "$action_line" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('hs_command',''))" 2>/dev/null)
                if [[ -n "$HS_CMD" ]]; then
                    DESC=$(echo "$action_line" | python3 -c "
import sys,json
d=json.load(sys.stdin)
t=d.get('type','')
if t=='close_window': print(f\"Closed window {d.get('title','')} of {d.get('app','')}\")
elif t=='close_app': print(f\"Closed app {d.get('app','')}\")
elif t=='force_close_app': print(f\"Force closed app {d.get('app','')}\")
elif t=='close_tab': print(f\"Closed Chrome tab {d.get('title','')}\")
elif t.startswith('dismiss_dialog'): print(f\"Dismissed dialog from {d.get('app','')}\")
else: print(t)
" 2>/dev/null)
                    log "Executing: $DESC"
                    # Execute the pre-built command
                    eval "$HS_CMD" 2>/dev/null || log "WARNING: Action failed: $DESC"
                    ACTIONS_TAKEN+=("$DESC")
                    # Log the action
                    python3 "$HELPERS" log_violation "action_taken" "$DESC" 2>/dev/null || true
                fi
                ;;
            ask_user)
                MSG=$(echo "$action_line" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('message',''))" 2>/dev/null)
                ASK_MESSAGES+=("$MSG")
                ;;
        esac
    done < <(echo "$EVAL_RESULT" | python3 -c "
import sys, json
d = json.load(sys.stdin)
for a in d.get('actions', []):
    print(json.dumps(a))
" 2>/dev/null)
fi

# 8. Log violations
while IFS= read -r viol_line; do
    VTYPE=$(echo "$viol_line" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('type',''))" 2>/dev/null)
    VDETAIL=$(echo "$viol_line" | python3 -c "import sys,json; print(json.dumps(json.load(sys.stdin)))" 2>/dev/null)
    python3 "$HELPERS" log_violation "$VTYPE" "$VDETAIL" 2>/dev/null || true
done < <(echo "$EVAL_RESULT" | python3 -c "
import sys, json
d = json.load(sys.stdin)
for v in d.get('violations', []):
    print(json.dumps(v))
" 2>/dev/null)

# 9. Send notifications
NOTIFY_ON_ACTIONS=$(python3 -c "
import sys; sys.path.insert(0, '$SCRIPT_DIR')
from helpers import load_config
cfg = load_config()
print('true' if cfg.get('alerts',{}).get('notify_on_actions', True) else 'false')
" 2>/dev/null || echo "true")

# Build alert message
ALERT_MSG=""

# Notify about auto-actions taken
if [[ "$NOTIFY_ON_ACTIONS" == "true" && ${#ACTIONS_TAKEN[@]} -gt 0 ]]; then
    ALERT_MSG="🧹 Desktop Guardian auto-cleaned:\n"
    for act in "${ACTIONS_TAKEN[@]}"; do
        ALERT_MSG+="  • $act\n"
    done
fi

# Add items needing user attention
if [[ ${#ASK_MESSAGES[@]} -gt 0 ]]; then
    ALERT_MSG+="⚠️ Desktop Guardian — needs your input:\n"
    for msg in "${ASK_MESSAGES[@]}"; do
        ALERT_MSG+="  $msg\n"
    done
fi

# Add degraded mode note
if [[ "$MODE" == "degraded" && "$VIOLATION_COUNT" -gt "0" ]]; then
    ALERT_MSG+="ℹ️ Running in monitor-only mode (no Hammerspoon). Install Hammerspoon for auto-cleanup.\n"
fi

# Send alert if there's something to say
if [[ -n "$ALERT_MSG" ]]; then
    # Check cooldown
    if python3 "$HELPERS" check_cooldown "combined" 2>/dev/null; then
        # Try openclaw_wake first
        if command -v openclaw &>/dev/null; then
            echo -e "$ALERT_MSG" | openclaw wake --message "$(echo -e "$ALERT_MSG")" 2>/dev/null || true
        fi
        # Update cooldown state
        python3 "$HELPERS" update_state "combined" 2>/dev/null || true
    fi
fi

log "Monitor cycle complete. Violations: $VIOLATION_COUNT, Actions: ${#ACTIONS_TAKEN[@]}"
exit 0
```

### scripts/uninstall.sh

```shell
#!/usr/bin/env bash
# Desktop Guardian v2 — Uninstall Script
set -euo pipefail

LAUNCH_AGENT_LABEL="com.openclaw.desktop-guardian"
LAUNCH_AGENT_PLIST="$HOME/Library/LaunchAgents/${LAUNCH_AGENT_LABEL}.plist"
CONFIG_DIR="$HOME/.openclaw/skills/desktop-guardian"
LOG_DIR="$HOME/Library/Logs/desktop-guardian"
HS_SPOON="$HOME/.hammerspoon/Spoons/DesktopGuardian.spoon"
INIT_LUA="$HOME/.hammerspoon/init.lua"

info() { echo "✅ $*"; }
warn() { echo "⚠️  $*"; }

echo "Desktop Guardian v2 — Uninstall"
echo ""

# 1. Remove LaunchAgent
if [[ -f "$LAUNCH_AGENT_PLIST" ]]; then
    launchctl bootout "gui/$(id -u)/$LAUNCH_AGENT_LABEL" 2>/dev/null || \
        launchctl bootout "gui/$(id -u)" "$LAUNCH_AGENT_PLIST" 2>/dev/null || true
    rm -f "$LAUNCH_AGENT_PLIST"
    info "LaunchAgent removed"
else
    info "LaunchAgent not found (already removed)"
fi

# 2. Remove Spoon
if [[ -d "$HS_SPOON" ]]; then
    rm -rf "$HS_SPOON"
    info "Spoon removed from ~/.hammerspoon/Spoons/"
fi

# 3. Remove Spoon load from init.lua
if [[ -f "$INIT_LUA" ]]; then
    if grep -q 'desktop-guardian' "$INIT_LUA"; then
        # Remove the marked block
        sed -i '' '/-- BEGIN desktop-guardian/,/-- END desktop-guardian/d' "$INIT_LUA"
        # Also remove standalone loadSpoon line if present
        sed -i '' '/hs\.loadSpoon.*DesktopGuardian/d' "$INIT_LUA"
        info "Removed DesktopGuardian from init.lua"
    fi
fi

# 4. Reload Hammerspoon
if command -v hs &>/dev/null && pgrep -x "Hammerspoon" &>/dev/null; then
    hs -c "hs.reload()" 2>/dev/null || true
    info "Hammerspoon config reloaded"
fi

# 5. Config preservation
echo ""
read -rp "Remove config directory ($CONFIG_DIR)? [y/N] " REMOVE_CONFIG
if [[ "${REMOVE_CONFIG,,}" == "y" ]]; then
    rm -rf "$CONFIG_DIR"
    info "Config removed"
else
    info "Config preserved at $CONFIG_DIR"
fi

# 6. Log preservation
read -rp "Remove log directory ($LOG_DIR)? [y/N] " REMOVE_LOGS
if [[ "${REMOVE_LOGS,,}" == "y" ]]; then
    rm -rf "$LOG_DIR"
    info "Logs removed"
else
    info "Logs preserved at $LOG_DIR"
fi

echo ""
echo "✅ Desktop Guardian v2 uninstalled"
echo "Note: Hammerspoon itself was NOT removed (you may use it for other things)"
```

