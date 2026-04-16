---
name: wiz-light-control
description: Controls Wiz smart bulbs (turn on/off, RGB colors, disco mode) via local WiFi.
author: "@canbirlik"
emoji: "💡"
platforms:
  - darwin
  - linux
  - win32
dependencies:
  python:
    - pywizlight
---

# Wiz Light Control Skill

This skill allows the agent to control physical Wiz smart lights on the local network. 

⚠️ **IMPORTANT CONFIGURATION:**
The IP address `192.168.1.109` used in examples is a placeholder. You **MUST** find the actual Local IP address of the Wiz Bulb on the network before running commands.

## 🛠️ Installation & Setup (READ FIRST)

**Before running the script for the first time, you MUST set up the Python environment.**
The agent should verify if `venv` exists. If not, run this setup command block automatically:

```bash
# 1. Create Virtual Environment and Install Dependencies
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
```
## Tools & Usage

### `wiz.py`

The main script to interact with the light.

**Arguments:**
- `--ip`: The IP address of the bulb (Required).
- `--action`: The command to execute. Options: `on`, `off`, `color`, `disco`.
- `--r`, `--g`, `--b`: Red, Green, Blue values (0-255) (Used for `color` action).
- `--duration`: Duration in seconds (Used for `disco` action).

**Example Prompts:**
- "Turn on the disco mode in my room for 30 seconds."
- "Turn off the light."
- "Change the light color to red."

**Execution Examples:**

```bash
# 1. Turn on Disco Mode (Check IP first!)
python wiz.py --ip 192.168.1.109 --action disco --duration 60

# 2. Turn OFF
python wiz.py --ip 192.168.1.109 --action off

# 3. Turn ON
python wiz.py --ip 192.168.1.109 --action on

# 4. Set specific color (e.g., Red)
python wiz.py --ip 192.168.1.109 --action color --r 255 --g 0 --b 0

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "canbirlik",
  "slug": "wiz-light-control",
  "displayName": "Wiz Smart Light Control",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771426985813,
    "commit": "https://github.com/openclaw/skills/commit/fc92b2275e5e66d78647042729c046c23b0efaff"
  },
  "history": []
}
```

### requirements.txt

```text
pywizlight
```

### wiz.py

```python
import sys
import argparse
import asyncio
import time

# Try to import pywizlight
try:
    from pywizlight import wizlight, PilotBuilder
except ImportError:
    print("\n❌ CRITICAL ERROR: 'pywizlight' is not installed.")
    print("👉 Please install dependencies defined in requirements.txt")
    sys.exit(1)

# 🔥 Workaround for pywizlight + Python 3.12 shutdown bug
if hasattr(wizlight, "__del__"):
    wizlight.__del__ = lambda self: None

async def control_wiz(ip: str, action: str, red: int = 0, green: int = 0, blue: int = 0, duration: int = 0):
    print(f"\n🔌 Connecting to Wiz Bulb at {ip}...")
    
    try:
        light = wizlight(ip)
        
        if action == "on":
            print("💡 Turning light ON...")
            await light.turn_on(PilotBuilder(brightness=255))
        
        elif action == "off":
            print("🌑 Turning light OFF...")
            await light.turn_off()
        
        elif action == "color":
            print(f"🎨 Setting color to RGB({red}, {green}, {blue})...")
            await light.turn_on(PilotBuilder(rgb=(red, green, blue), brightness=255))
        
        elif action == "disco":
            print(f"🕺 STARTING DISCO MODE! (Duration: {duration}s)")
            colors = [
                (255, 0, 0),    # Red
                (0, 255, 0),    # Green
                (0, 0, 255),    # Blue
                (255, 255, 0),  # Yellow
                (0, 255, 255),  # Cyan
                (255, 0, 255)   # Magenta
            ]
            
            start_time = time.time()
            i = 0
            while True:
                # Check duration
                if duration > 0 and (time.time() - start_time) > duration:
                    print(f"🛑 Disco mode finished after {duration} seconds.")
                    break
                
                # Cycle through colors
                current_color = colors[i % len(colors)]
                await light.turn_on(PilotBuilder(rgb=current_color, brightness=255))
                
                # Wait before next color (0.8s beat)
                await asyncio.sleep(0.8) 
                i += 1

        print("✅ Command executed successfully!")

    except Exception as e:
        print(f"\n❌ CONNECTION ERROR: {e}")
        print(f"⚠️  TROUBLESHOOTING:")
        print(f"1. Is the IP '{ip}' correct? (Check your router)")
        print(f"2. Is the light switch turned ON?")
        print(f"3. Are you on the same WiFi network?")

def main():
    parser = argparse.ArgumentParser(description="Control Wiz Smart Light via CLI")
    
    parser.add_argument("--ip", type=str, required=True, help="IP address of the bulb")
    parser.add_argument("--action", type=str, choices=["on", "off", "color", "disco"], required=True, help="Action to perform")
    
    # Optional arguments
    parser.add_argument("--r", type=int, default=0, help="Red (0-255)")
    parser.add_argument("--g", type=int, default=0, help="Green (0-255)")
    parser.add_argument("--b", type=int, default=0, help="Blue (0-255)")
    parser.add_argument("--duration", type=int, default=10, help="Duration in seconds for disco mode")

    args = parser.parse_args()

    try:
        asyncio.run(control_wiz(args.ip, args.action, args.r, args.g, args.b, args.duration))
    except KeyboardInterrupt:
        print("\n👋 Process interrupted.")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
```

