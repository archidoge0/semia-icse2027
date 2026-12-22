# android-agent — AI-Powered Android Phone Control

> Plug your old Android phone into your Mac/PC. Now your AI assistant can use it.

Got an old Android in a drawer? Connect it to any machine running OpenClaw — your gateway, a Mac Mini, a Raspberry Pi. Your AI can now open apps, tap buttons, type text, and complete tasks on a real phone. Book a cab, order food, check your bank app — anything you'd do with your thumbs.

## How It Works

Your AI agent sees the phone screen (via screenshots), decides what to tap/type/swipe, and executes actions via ADB. Under the hood it uses [DroidRun](https://github.com/droidrun/droidrun) with GPT-4o vision.

```
┌─────────────┐    screenshots    ┌──────────────┐    ADB commands    ┌─────────────┐
│  GPT-4o     │◄─────────────────│  DroidRun    │──────────────────►│  Android    │
│  Vision     │─────────────────►│  Agent       │◄──────────────────│  Phone      │
│             │   tap/type/swipe  │              │    screen state    │             │
└─────────────┘                   └──────────────┘                    └─────────────┘
```

## Works Two Ways

### Direct Mode
Phone plugged into your OpenClaw gateway machine via USB. Zero networking required.

```
[Gateway Machine] ──USB──► [Android Phone]
```

### Node Mode
Phone plugged into a Mac Mini, Raspberry Pi, or any OpenClaw node. The gateway controls it over the network.

```
[Gateway] ──network──► [Mac Mini / Pi node] ──USB──► [Android Phone]
```

For Node mode, connect ADB over TCP/WiFi so the node can forward commands.

## Quick Start (3 steps)

### 1. Enable USB Debugging
On your Android phone:
- Go to **Settings → About Phone**
- Tap **Build Number** 7 times to enable Developer Options
- Go to **Settings → Developer Options**
- Enable **USB Debugging**

### 2. Connect & Install
```bash
# Plug phone in via USB, then:
pip install -r requirements.txt
adb devices  # verify phone shows up — authorize on phone if prompted
```

### 3. Run Your First Task
```bash
export OPENAI_API_KEY="sk-..."
python scripts/run-task.py "Open Settings and turn on Dark Mode"
```

That's it. The script handles everything: waking the screen, unlocking, keeping the display on, and running your task.

## What Can It Do?

### 📱 Daily Life
```bash
python scripts/run-task.py "Order an Uber to the airport"
python scripts/run-task.py "Set an alarm for 6 AM tomorrow"
python scripts/run-task.py "Check my bank balance on PhonePe"
python scripts/run-task.py "Open Google Maps and navigate to the nearest coffee shop"
```

### 💬 Messaging
```bash
python scripts/run-task.py "Send a WhatsApp message to Mom saying I'll be late"
python scripts/run-task.py "Read my latest SMS messages"
python scripts/run-task.py "Open Telegram and check unread messages"
```

### 🛒 Shopping
```bash
python scripts/run-task.py "Open Amazon and search for wireless earbuds under 2000 rupees"
python scripts/run-task.py "Add milk and bread to my Instamart cart"
```

### 📅 Productivity
```bash
python scripts/run-task.py "Open Google Calendar and check my schedule for tomorrow"
python scripts/run-task.py "Create a new note in Google Keep: Buy groceries"
```

### 🎵 Entertainment
```bash
python scripts/run-task.py "Play my Discover Weekly playlist on Spotify"
python scripts/run-task.py "Open YouTube and search for lo-fi study music"
```

### ⚙️ Settings & Setup
```bash
python scripts/run-task.py "Turn on Dark Mode"
python scripts/run-task.py "Connect to my home WiFi network"
python scripts/run-task.py "Enable Do Not Disturb mode"
python scripts/run-task.py "Turn off Bluetooth"
```

### 📸 Utilities
```bash
python scripts/run-task.py "Take a screenshot"
python scripts/run-task.py "Open the camera and take a photo"
python scripts/run-task.py "Clear all notifications"
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | **Yes** | API key for GPT-4o vision |
| `ANDROID_SERIAL` | No | Device serial number. Auto-detected if only one device is connected |
| `ANDROID_PIN` | No | Phone PIN/password for auto-unlock. If not set, unlock is skipped |
| `DROIDRUN_TIMEOUT` | No | Task timeout in seconds (default: 120) |

## Setup Details

### Direct Mode (USB)

1. Install ADB:
   ```bash
   # macOS
   brew install android-platform-tools

   # Ubuntu/Debian
   sudo apt install android-tools-adb

   # Windows
   # Download from https://developer.android.com/tools/releases/platform-tools
   ```

2. Connect phone via USB and verify:
   ```bash
   ./scripts/connect.sh usb
   ```

3. Install DroidRun Portal APK on the phone:
   - Download from [DroidRun releases](https://github.com/droidrun/droidrun/releases)
   - Or sideload: `adb install droidrun-portal.apk`
   - Open the Portal app on the phone and grant accessibility permissions

4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Node Mode (Remote via WiFi/TCP)

1. On the node machine (Mac Mini, Pi, etc.), connect the phone via USB and enable WiFi ADB:
   ```bash
   adb tcpip 5555
   adb connect <phone-ip>:5555
   ```

2. From your gateway, connect to the node's ADB:
   ```bash
   # If using SSH tunnel:
   ssh -L 15555:<phone-ip>:5555 user@node-ip
   export ANDROID_SERIAL="127.0.0.1:15555"

   # Or direct WiFi (same network):
   ./scripts/connect.sh wifi <phone-ip>
   ```

3. Run tasks as normal — the script uses whatever `ANDROID_SERIAL` points to.

### DroidRun Portal Setup

The DroidRun Portal APK must be installed and running on the phone. It provides the accessibility service that allows DroidRun to read screen content and interact with UI elements.

1. Install the APK (download from DroidRun GitHub releases)
2. Open the Portal app
3. Grant **Accessibility Service** permission when prompted
4. Keep it running in the background

## Script Reference

### `scripts/run-task.py` — The Main Script

```bash
# Basic usage
python scripts/run-task.py "Your task description here"

# With options
python scripts/run-task.py --timeout 180 "Install Spotify from Play Store"
python scripts/run-task.py --model gpt-4o "Open Chrome and search for weather"
python scripts/run-task.py --no-unlock "Take a screenshot"
python scripts/run-task.py --serial 127.0.0.1:15555 "Check notifications"
python scripts/run-task.py --verbose "Open Settings"
```

**Options:**
| Flag | Description |
|------|-------------|
| `goal` | Task description (positional, required) |
| `--timeout` | Timeout in seconds (default: 120, or `DROIDRUN_TIMEOUT` env) |
| `--model` | LLM model to use (default: gpt-4o) |
| `--no-unlock` | Skip the auto-unlock step |
| `--serial` | Device serial (default: `ANDROID_SERIAL` env or auto-detect) |
| `--verbose` | Show detailed debug output |

### `scripts/connect.sh` — Setup & Verify Connection

```bash
./scripts/connect.sh          # Auto-detect USB device
./scripts/connect.sh usb      # USB mode (explicit)
./scripts/connect.sh wifi 192.168.1.100  # WiFi/TCP mode
```

### `scripts/screenshot.sh` — Screenshot (ADB `screencap`, reliable)

DroidRun’s internal screenshot sometimes fails on certain devices. Use this to bypass DroidRun and capture a PNG directly via ADB.

```bash
# Save to /tmp/android-screenshot.png
./scripts/screenshot.sh

# Explicit serial + output path
./scripts/screenshot.sh 127.0.0.1:15555 /tmp/a03.png
```

You can also do it from Python:

```bash
python scripts/run-task.py --screenshot --serial 127.0.0.1:15555 --screenshot-path /tmp/a03.png
```

### `scripts/status.sh` — Device Status

```bash
./scripts/status.sh
# Output:
# 📱 Device: Samsung Galaxy A03 (SM-A035F)
# 🤖 Android: 11 (API 30)
# 🔋 Battery: 87%
# 📺 Screen: ON (unlocked)
# 🔌 Connection: USB
# 📦 DroidRun Portal: installed (v0.5.5)
```

## Troubleshooting

### "no devices/emulators found"
- Check USB cable (use a data cable, not charge-only)
- Authorize the computer on your phone's USB debugging prompt
- Try `adb kill-server && adb start-server`

### "device unauthorized"
- Disconnect and reconnect USB
- Check the phone screen for an authorization dialog
- If no dialog appears, revoke USB debugging authorizations in Developer Options and reconnect

### Phone screen turns off during task
- The script sets keep-awake mode automatically, but some phones override this
- Manually: Settings → Developer Options → Stay Awake (while charging)

### Task fails with dialog/popup blocking
- The script tries to dismiss common dialogs automatically
- For persistent popups, dismiss them manually first, then retry
- Use `--verbose` to see what the agent is seeing

### WiFi ADB disconnects after reboot
- WiFi ADB mode resets on phone reboot — you need to re-enable it via USB
- Run `./scripts/connect.sh usb` first, then `./scripts/connect.sh wifi <ip>`

### DroidRun agent seems confused
- Make sure DroidRun Portal is running and accessibility service is enabled
- Close unnecessary apps to reduce screen complexity
- Try a simpler task first to verify the setup works

### PIN unlock fails
- PIN pad button coordinates vary by device and screen resolution
- To find your device's coordinates: `adb shell getevent -l` and tap each digit
- Or use `adb shell input text <PIN>` as a fallback on some devices
- Set `ANDROID_PIN` environment variable (never hardcode it)

## Security

- **ADB grants full device access** — only connect devices you trust and own
- **Screenshots are sent to your LLM provider** (OpenAI by default) — be mindful of sensitive content on screen (banking apps, private messages)
- **PIN is read from environment variable only** — never stored in files or logs
- **WiFi ADB is unencrypted** — use USB or an SSH tunnel on untrusted networks
- **DroidRun Portal requires accessibility permissions** — this is powerful access; understand what it enables

## Requirements

- Python 3.10+
- ADB (Android Debug Bridge)
- Android 8.0+ phone with Developer Options and USB Debugging enabled
- [DroidRun Portal](https://github.com/droidrun/droidrun) APK installed on phone
- OpenAI API key (GPT-4o for vision capabilities)
- USB data cable (not charge-only)

## ⚠️ Security Notes

**Use a dedicated test device, not your primary phone.**

- **Screenshots & screen text go to OpenAI.** Every screenshot the agent takes is sent to GPT-4o for vision processing. Don't run this on devices with sensitive data visible — banking apps, 2FA tokens, private messages, medical info. If it's on screen, it's sent to the cloud.
- **ANDROID_PIN is stored as an environment variable.** While it's never written to files or logs, anyone with access to the host's environment can read it. Use a disposable device PIN you don't use elsewhere, or accept the risk.
- **Only install DroidRun Portal from official sources.** Download the APK exclusively from [DroidRun GitHub releases](https://github.com/droidrun/droidrun/releases). Never sideload APKs from third-party sites.
- **ADB grants full device access.** Combined with accessibility permissions, this is effectively root-level control. Only connect devices you own and are comfortable exposing.
- **WiFi ADB is unencrypted.** If using TCP/WiFi mode on an untrusted network, wrap it in an SSH tunnel.

**Bottom line:** Treat the connected phone as a "work device for AI." Don't leave personal accounts logged in. Don't store secrets on it. If you wouldn't hand your unlocked phone to a stranger, don't point this skill at it.

## License

MIT — see [LICENSE](LICENSE)

## [Additional Markdown]

### examples/tasks.md

# Example Tasks

Real-world tasks you can run with `android-agent`. Copy-paste these directly!

## 📱 Daily Life

```bash
python scripts/run-task.py "Order an Uber to the airport"
python scripts/run-task.py "Set an alarm for 6 AM tomorrow"
python scripts/run-task.py "Check my bank balance on PhonePe"
python scripts/run-task.py "Open Google Maps and navigate to the nearest coffee shop"
python scripts/run-task.py "Call the last number in my recent calls"
```

## 💬 Messaging

```bash
python scripts/run-task.py "Send a WhatsApp message to Mom saying I'll be late for dinner"
python scripts/run-task.py "Read my latest 3 SMS messages"
python scripts/run-task.py "Open Telegram and check unread messages in my first chat"
python scripts/run-task.py "Reply to the last WhatsApp message with 'Sounds good!'"
```

## 🛒 Shopping

```bash
python scripts/run-task.py "Open Amazon and search for wireless earbuds under 2000 rupees"
python scripts/run-task.py "Open Swiggy and order from the first restaurant"
python scripts/run-task.py "Add milk, bread, and eggs to my Instamart cart"
```

## 📅 Productivity

```bash
python scripts/run-task.py "Open Google Calendar and check my schedule for tomorrow"
python scripts/run-task.py "Create a new note in Google Keep titled 'Grocery List' with items: milk, eggs, bread"
python scripts/run-task.py "Open Gmail and read the subject of my latest 3 emails"
```

## 🎵 Entertainment

```bash
python scripts/run-task.py "Play my Discover Weekly playlist on Spotify"
python scripts/run-task.py "Open YouTube and search for lo-fi study music, play the first result"
python scripts/run-task.py "Open Netflix and continue watching my last show"
```

## ⚙️ Settings & Configuration

```bash
python scripts/run-task.py "Turn on Dark Mode"
python scripts/run-task.py "Connect to my home WiFi network"
python scripts/run-task.py "Enable Do Not Disturb mode"
python scripts/run-task.py "Turn off Bluetooth"
python scripts/run-task.py "Increase screen brightness to maximum"
python scripts/run-task.py "Check how much storage is available"
```

## 📸 Utilities

```bash
python scripts/run-task.py "Take a screenshot and save it"
python scripts/run-task.py "Clear all notifications"
python scripts/run-task.py "Open the camera and switch to front-facing"
```

## 💡 Tips

- **Be specific**: "Open Chrome and search for 'best pizza near me'" works better than "find pizza"
- **Use --timeout for long tasks**: `--timeout 180` for app installs or multi-step flows
- **Chain naturally**: Describe the full flow — "Open WhatsApp, find the group 'Family', and send 'Happy birthday!'"
- **Start simple**: Test with "Open Settings" first to verify your setup works


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "harshilmathur",
  "slug": "android-agent",
  "displayName": "android-agent",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771225187864,
    "commit": "https://github.com/openclaw/skills/commit/4a856074bcdbd701cf54a2b686f7b411636c5e1d"
  },
  "history": []
}
```

### requirements.txt

```text
droidrun>=0.4.20
openai>=1.0.0
```

### scripts/connect.sh

```shell
#!/bin/bash
# connect.sh — Setup and verify Android device connection
#
# Usage:
#   ./connect.sh          # Auto-detect USB device
#   ./connect.sh usb      # USB mode (explicit)
#   ./connect.sh wifi <ip> [port]  # WiFi/TCP mode (default port: 5555)
set -euo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# Check ADB installed
if ! command -v adb &>/dev/null; then
    echo -e "${RED}❌ ADB not found.${NC}"
    echo "Install it:"
    echo "  macOS:  brew install android-platform-tools"
    echo "  Ubuntu: sudo apt install android-tools-adb"
    exit 1
fi

MODE="${1:-usb}"
WIFI_IP="${2:-}"
WIFI_PORT="${3:-5555}"

echo -e "${CYAN}📱 android-agent — Device Connection${NC}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$MODE" = "wifi" ]; then
    if [ -z "$WIFI_IP" ]; then
        echo -e "${RED}❌ WiFi mode requires an IP address.${NC}"
        echo "Usage: ./connect.sh wifi 192.168.1.100"
        exit 1
    fi
    echo -e "${YELLOW}📡 Connecting to ${WIFI_IP}:${WIFI_PORT}...${NC}"
    adb connect "${WIFI_IP}:${WIFI_PORT}"
    sleep 2
fi

# List devices
echo ""
echo -e "${CYAN}Connected devices:${NC}"
adb devices -l
echo ""

# Get first available device
SERIAL=$(adb devices | grep -E 'device$' | head -1 | awk '{print $1}')
if [ -z "$SERIAL" ]; then
    echo -e "${RED}❌ No authorized device found.${NC}"
    echo "• Check USB cable (must be data cable, not charge-only)"
    echo "• Authorize computer on phone's USB debugging prompt"
    echo "• Try: adb kill-server && adb start-server"
    exit 1
fi

echo -e "${GREEN}✅ Device connected: ${SERIAL}${NC}"
echo ""

# Device info
MODEL=$(adb -s "$SERIAL" shell getprop ro.product.model 2>/dev/null || echo "unknown")
ANDROID=$(adb -s "$SERIAL" shell getprop ro.build.version.release 2>/dev/null || echo "unknown")
API=$(adb -s "$SERIAL" shell getprop ro.build.version.sdk 2>/dev/null || echo "unknown")
BATTERY=$(adb -s "$SERIAL" shell dumpsys battery 2>/dev/null | grep level | awk '{print $2}' || echo "?")

echo -e "📱 Model:   ${MODEL}"
echo -e "🤖 Android: ${ANDROID} (API ${API})"
echo -e "🔋 Battery: ${BATTERY}%"

# Check DroidRun Portal
if adb -s "$SERIAL" shell pm list packages 2>/dev/null | grep -q "droidrun"; then
    PORTAL_VER=$(adb -s "$SERIAL" shell dumpsys package com.droidrun.portal 2>/dev/null | grep versionName | head -1 | awk -F= '{print $2}' || echo "?")
    echo -e "📦 Portal:  ${GREEN}installed${NC} (v${PORTAL_VER})"
else
    echo -e "📦 Portal:  ${YELLOW}not found${NC} — install DroidRun Portal APK"
fi

echo ""
echo -e "${CYAN}To use this device:${NC}"
echo "  export ANDROID_SERIAL=\"${SERIAL}\""
echo "  python scripts/run-task.py \"Your task here\""
```

### scripts/run-task.py

```python
#!/usr/bin/env python3
"""
AI-powered Android phone control via DroidRun.

Usage:
    python run-task.py "Open Chrome and search for weather in Bangalore"
    python run-task.py --timeout 180 "Install Spotify from Play Store"
    python run-task.py --no-unlock "Take a screenshot"

This script handles EVERYTHING automatically:
1. Detects connected device (or uses ANDROID_SERIAL)
2. Wakes screen if asleep
3. Unlocks phone if locked (using ANDROID_PIN)
4. Sets keep-awake mode
5. Dismisses common dialogs/popups
6. Runs your task via DroidRun AI agent
7. Reports results
"""

import argparse
import asyncio
import os
import subprocess
import sys
import time

# ---------------------------------------------------------------------------
# ADB helpers
# ---------------------------------------------------------------------------

def adb(serial: str, *args: str, check: bool = True) -> str:
    """Run an ADB command and return stdout."""
    cmd = ["adb"]
    if serial:
        cmd += ["-s", serial]
    cmd += list(args)
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if check and result.returncode != 0:
        raise RuntimeError(f"adb {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def detect_serial(explicit: str | None) -> str:
    """Return the device serial to use."""
    if explicit:
        return explicit
    env = os.environ.get("ANDROID_SERIAL")
    if env:
        return env
    # Auto-detect from adb devices
    output = adb("", "devices", check=False)
    lines = [l for l in output.splitlines()[1:] if l.strip() and "device" in l and "offline" not in l]
    if not lines:
        print("❌ No Android device found. Connect via USB or set ANDROID_SERIAL.")
        sys.exit(1)
    if len(lines) > 1:
        print("⚠️  Multiple devices found. Set ANDROID_SERIAL or use --serial:")
        for l in lines:
            print(f"   {l.split()[0]}")
        sys.exit(1)
    serial = lines[0].split()[0]
    print(f"📱 Auto-detected device: {serial}")
    return serial


# ---------------------------------------------------------------------------
# Phone preparation
# ---------------------------------------------------------------------------

def wake_screen(serial: str) -> None:
    """Wake the screen if it's off."""
    display_state = adb(serial, "shell", "dumpsys", "power", check=False)
    if any(x in display_state for x in ["mWakefulness=Asleep", "mWakefulness=Dozing", "getWakefulnessLocked()=Asleep", "getWakefulnessLocked()=Dozing", "Display Power: state=OFF"]):
        print("💡 Waking screen...")
        adb(serial, "shell", "input", "keyevent", "KEYCODE_WAKEUP")
        time.sleep(1)


def is_locked(serial: str) -> bool:
    """Check if the phone is locked."""
    output = adb(serial, "shell", "dumpsys", "window", check=False)
    # Different Android versions use different fields
    if "mDreamingLockscreen=true" in output:
        return True
    if "isStatusBarKeyguard=true" in output:
        return True
    if "showing=true" in output and "mOccluded=false" in output:
        return True
    return False


def unlock_phone(serial: str) -> None:
    """Unlock the phone using ANDROID_PIN env var."""
    if not is_locked(serial):
        print("🔓 Phone already unlocked")
        return

    pin = os.environ.get("ANDROID_PIN")
    if not pin:
        print("🔒 Phone is locked but ANDROID_PIN not set — skipping unlock")
        print("   Set ANDROID_PIN environment variable or unlock manually")
        return

    print("🔑 Unlocking phone...")
    # Swipe up to reveal PIN pad
    adb(serial, "shell", "input", "swipe", "540", "1800", "540", "800", "300")
    time.sleep(1)

    # Type the PIN — works on most devices
    adb(serial, "shell", "input", "text", pin)
    time.sleep(0.5)

    # Press Enter to confirm
    adb(serial, "shell", "input", "keyevent", "KEYCODE_ENTER")
    time.sleep(1)

    if is_locked(serial):
        print("⚠️  PIN entry via input text didn't work.")
        print("   Your device may need tap-based PIN entry.")
        print("   Find your PIN pad coordinates with: adb shell getevent -l")
        print("   Then tap each digit manually or unlock the phone by hand.")
    else:
        print("🔓 Phone unlocked!")


def set_keep_awake(serial: str) -> None:
    """Keep the screen on while charging."""
    adb(serial, "shell", "svc", "power", "stayon", "true", check=False)
    adb(serial, "shell", "settings", "put", "system", "screen_off_timeout", "1800000", check=False)


def restore_screen_timeout(serial: str) -> None:
    """Restore default screen timeout (30 seconds)."""
    adb(serial, "shell", "settings", "put", "system", "screen_off_timeout", "30000", check=False)
    adb(serial, "shell", "svc", "power", "stayon", "false", check=False)


def dismiss_dialogs(serial: str) -> None:
    """Try to dismiss common system dialogs that confuse the AI agent."""
    # Press Back to dismiss any floating dialog
    adb(serial, "shell", "input", "keyevent", "KEYCODE_BACK", check=False)
    time.sleep(0.5)
    # Press Home then recent to clear any overlay, then back to last app
    # (lightweight — just a back press is usually enough)


def take_screenshot(serial: str, out_path: str = "/tmp/android-screenshot.png") -> str:
    """Take a screenshot using ADB screencap (bypasses DroidRun's screenshot tooling)."""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # Use exec-out so bytes stream directly and avoid CRLF mangling.
    cmd = ["adb"]
    if serial:
        cmd += ["-s", serial]
    cmd += ["exec-out", "screencap", "-p"]
    with open(out_path, "wb") as f:
        result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, timeout=30)
    if result.returncode != 0:
        raise RuntimeError(f"screencap failed: {result.stderr.decode(errors='ignore').strip()}")
    size = os.path.getsize(out_path)
    if size < 1024:
        raise RuntimeError(f"screencap produced a tiny file ({size} bytes): {out_path}")
    print(f" Screenshot saved: {out_path} ({size} bytes)")
    return out_path


# ---------------------------------------------------------------------------
# DroidRun agent
# ---------------------------------------------------------------------------

async def run_droidrun(serial: str, goal: str, model: str, timeout: int, verbose: bool) -> str:
    """Run a DroidRun agent task."""
    try:
        from droidrun.tools import AdbTools
        from droidrun.agent.droid import DroidAgent
        from droidrun.agent.utils.llm_picker import load_llm
        from droidrun.config_manager.config_manager import DroidrunConfig, AgentConfig
    except ImportError:
        print("❌ DroidRun not installed. Run: pip install -r requirements.txt")
        sys.exit(1)

    if not os.environ.get("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not set. Export it first:")
        print('   export OPENAI_API_KEY="sk-..."')
        sys.exit(1)

    if verbose:
        print(f"🤖 Model: {model}")
        print(f"⏱️  Timeout: {timeout}s")
        print(f"🎯 Goal: {goal}")

    print("📡 Connecting to device...")
    tools = AdbTools(serial=serial)
    await tools.connect()

    print("🧠 Loading LLM...")
    llm = load_llm(provider_name="OpenAI", model=model, temperature=0.2)

    print(f"🚀 Running task: {goal}")
    print("   (this may take a minute — the AI is looking at the screen and deciding what to do)")
    print()

    config = DroidrunConfig(agent=AgentConfig(reasoning=True))

    agent = DroidAgent(
        goal=goal,
        llms=llm,
        tools=tools,
        config=config,
        timeout=timeout,
    )

    result = await agent.run()
    return result


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="AI-powered Android phone control via DroidRun",
        epilog="Examples:\n"
               '  python run-task.py "Open Settings and turn on Dark Mode"\n'
               '  python run-task.py --timeout 180 "Install Spotify from Play Store"\n'
               '  python run-task.py --no-unlock "Take a screenshot"',
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("goal", nargs="?", help="Task for the AI to perform on the phone")
    parser.add_argument("--screenshot", action="store_true", help="Take a screenshot via ADB screencap and exit")
    parser.add_argument("--screenshot-path", default="/tmp/android-screenshot.png", help="Where to save screenshot (default: /tmp/android-screenshot.png)")
    parser.add_argument("--timeout", type=int, default=None,
                        help=f"Timeout in seconds (default: {os.environ.get('DROIDRUN_TIMEOUT', '120')})")
    parser.add_argument("--model", default="gpt-4o", help="LLM model (default: gpt-4o)")
    parser.add_argument("--no-unlock", action="store_true", help="Skip auto-unlock step")
    parser.add_argument("--serial", default=None, help="Device serial (default: auto-detect)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed output")

    args = parser.parse_args()

    # Validate args
    if not args.screenshot and not args.goal:
        parser.error("goal is required unless --screenshot is used")

    timeout = args.timeout or int(os.environ.get("DROIDRUN_TIMEOUT", "120"))

    # Detect device
    serial = detect_serial(args.serial)

    # Prepare phone
    print()
    print("=" * 60)
    if args.screenshot:
        print("📸 Action: Take screenshot")
    else:
        print(f"🎯 Task: {args.goal}")
    print("=" * 60)
    print()

    try:
        wake_screen(serial)

        if not args.no_unlock:
            unlock_phone(serial)

        set_keep_awake(serial)
        dismiss_dialogs(serial)

        if args.screenshot:
            take_screenshot(serial, args.screenshot_path)
            return

        # Run the AI agent
        result = asyncio.run(run_droidrun(serial, args.goal, args.model, timeout, args.verbose))

        print()
        print("=" * 60)
        print("✅ Task completed!")
        print("=" * 60)
        if result:
            print(result)

    except KeyboardInterrupt:
        print("\n⏹️  Task cancelled by user")
        sys.exit(130)
    except Exception as e:
        print()
        print("=" * 60)
        print(f"❌ Task failed: {e}")
        print("=" * 60)
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)
    finally:
        # Restore screen timeout
        try:
            restore_screen_timeout(serial)
        except Exception:
            pass


if __name__ == "__main__":
    main()
```

### scripts/screenshot.sh

```shell
#!/bin/bash
# screenshot.sh — Take a screenshot via ADB screencap (bypasses DroidRun screenshot tooling)
#
# Usage:
#   ./screenshot.sh [serial] [output_path]
#
# Defaults:
#   serial: $ANDROID_SERIAL or auto-detected
#   output: /tmp/android-screenshot.png
set -euo pipefail

SERIAL="${1:-${ANDROID_SERIAL:-}}"
OUT_PATH="${2:-/tmp/android-screenshot.png}"

if ! command -v adb &>/dev/null; then
  echo "❌ adb not found in PATH"
  exit 1
fi

# Auto-detect serial if not provided
if [ -z "$SERIAL" ]; then
  SERIAL=$(adb devices | grep -E 'device$' | head -1 | awk '{print $1}')
fi

if [ -z "$SERIAL" ]; then
  echo "❌ No device found. Connect a phone or set ANDROID_SERIAL."
  exit 1
fi

mkdir -p "$(dirname "$OUT_PATH")"

echo "📸 Taking screenshot from $SERIAL -> $OUT_PATH"
# exec-out streams raw bytes; screencap -p outputs PNG
adb -s "$SERIAL" exec-out screencap -p > "$OUT_PATH"

SIZE=$(wc -c < "$OUT_PATH" | tr -d ' ')
if [ "$SIZE" -lt 1024 ]; then
  echo "❌ Screenshot file too small ($SIZE bytes): $OUT_PATH"
  exit 1
fi

echo "✅ Saved: $OUT_PATH ($SIZE bytes)"
```

### scripts/status.sh

```shell
#!/bin/bash
# status.sh — Show Android device status
#
# Usage: ./status.sh [serial]
set -euo pipefail

SERIAL="${1:-${ANDROID_SERIAL:-}}"

if ! command -v adb &>/dev/null; then
    echo "❌ ADB not found."
    exit 1
fi

# Auto-detect if no serial
if [ -z "$SERIAL" ]; then
    SERIAL=$(adb devices | grep -E 'device$' | head -1 | awk '{print $1}')
fi

if [ -z "$SERIAL" ]; then
    echo "❌ No device found. Connect a phone or set ANDROID_SERIAL."
    exit 1
fi

# Check device is reachable
if ! adb -s "$SERIAL" shell echo ok &>/dev/null; then
    echo "❌ Device ${SERIAL} not reachable."
    exit 1
fi

MODEL=$(adb -s "$SERIAL" shell getprop ro.product.model 2>/dev/null || echo "unknown")
BRAND=$(adb -s "$SERIAL" shell getprop ro.product.brand 2>/dev/null || echo "unknown")
ANDROID=$(adb -s "$SERIAL" shell getprop ro.build.version.release 2>/dev/null || echo "?")
API=$(adb -s "$SERIAL" shell getprop ro.build.version.sdk 2>/dev/null || echo "?")
BATTERY=$(adb -s "$SERIAL" shell dumpsys battery 2>/dev/null | grep level | awk '{print $2}' || echo "?")
CHARGING=$(adb -s "$SERIAL" shell dumpsys battery 2>/dev/null | grep "AC powered" | awk '{print $3}' || echo "?")

# Screen state
SCREEN_STATE="unknown"
POWER_STATE=$(adb -s "$SERIAL" shell dumpsys power 2>/dev/null)
if echo "$POWER_STATE" | grep -qE "mWakefulness=Awake|getWakefulnessLocked..=Awake"; then
    SCREEN_STATE="ON"
elif echo "$POWER_STATE" | grep -qE "mWakefulness=Asleep|mWakefulness=Dozing|getWakefulnessLocked..=Asleep|getWakefulnessLocked..=Dozing"; then
    SCREEN_STATE="OFF"
fi

# Lock state
LOCK_STATE="unknown"
WINDOW_STATE=$(adb -s "$SERIAL" shell dumpsys window 2>/dev/null)
if echo "$WINDOW_STATE" | grep -q "mDreamingLockscreen=true"; then
    LOCK_STATE="locked"
elif echo "$WINDOW_STATE" | grep -q "isStatusBarKeyguard=true"; then
    LOCK_STATE="locked"
else
    LOCK_STATE="unlocked"
fi

# Connection type
CONN_TYPE="USB"
if echo "$SERIAL" | grep -q ":"; then
    CONN_TYPE="TCP/WiFi"
fi

# DroidRun Portal
PORTAL="not installed"
if adb -s "$SERIAL" shell pm list packages 2>/dev/null | grep -q "droidrun"; then
    PORTAL_VER=$(adb -s "$SERIAL" shell dumpsys package com.droidrun.portal 2>/dev/null | grep versionName | head -1 | awk -F= '{print $2}' || echo "?")
    PORTAL="v${PORTAL_VER}"
fi

echo "📱 Device:     ${BRAND} ${MODEL}"
echo "🤖 Android:    ${ANDROID} (API ${API})"
echo "🔋 Battery:    ${BATTERY}% (AC: ${CHARGING})"
echo "📺 Screen:     ${SCREEN_STATE} (${LOCK_STATE})"
echo "🔌 Connection: ${CONN_TYPE} (${SERIAL})"
echo "📦 Portal:     ${PORTAL}"
```

### skill.json

```json
{
  "name": "android-agent",
  "version": "1.1.1",
  "description": "AI-powered Android phone control — plug in a phone, let your AI use it",
  "author": "Donna (@DPollson)",
  "license": "MIT",
  "keywords": ["android", "phone", "automation", "droidrun", "adb", "mobile", "ai-agent"],
  "homepage": "https://clawhub.ai/harshilmathur/android-agent",
  "source": "https://clawhub.ai/harshilmathur/android-agent",
  "requirements": {
    "bins": ["adb", "python3"],
    "python": ["droidrun>=0.4.26", "openai>=1.0.0"]
  },
  "requiredEnv": ["OPENAI_API_KEY"],
  "optionalEnv": ["ANDROID_PIN", "ANDROID_SERIAL", "DROIDRUN_TIMEOUT"]
}
```

