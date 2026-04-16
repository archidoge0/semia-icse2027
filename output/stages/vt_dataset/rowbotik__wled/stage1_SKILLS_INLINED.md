---
name: wled
description: Control WLED LED controllers via HTTP API. Use when a user asks to control WLED lights, LED strips, or ESP-based LED controllers. Supports power on/off, brightness, colors (RGB), effects, palettes, presets, and device status.
---

# WLED Control

Control WLED LED strips and matrices via the HTTP JSON API.

## Requirements

- WLED device on the same network
- Device IP address or hostname
- Python 3 (no external dependencies)

## Usage

All commands require `--host` (or `-H`) with the WLED device IP/hostname.

### Power Control

```bash
python3 scripts/wled.py -H <ip> power          # Get power state
python3 scripts/wled.py -H <ip> power on       # Turn on
python3 scripts/wled.py -H <ip> power off      # Turn off
```

### Brightness

```bash
python3 scripts/wled.py -H <ip> brightness          # Get current brightness
python3 scripts/wled.py -H <ip> brightness 255      # Max brightness
python3 scripts/wled.py -H <ip> brightness 128      # 50% brightness
```

### Colors

```bash
python3 scripts/wled.py -H <ip> color 255 0 0       # Red
python3 scripts/wled.py -H <ip> color 0 255 0       # Green
python3 scripts/wled.py -H <ip> color 0 0 255       # Blue
python3 scripts/wled.py -H <ip> color 255 255 255   # White
```

### Effects

```bash
python3 scripts/wled.py -H <ip> effects             # List all effects with IDs
python3 scripts/wled.py -H <ip> effect 0            # Solid color
python3 scripts/wled.py -H <ip> effect 9            # Rainbow
python3 scripts/wled.py -H <ip> effect 9 -s 200     # Rainbow, fast speed
python3 scripts/wled.py -H <ip> effect 9 -i 128     # Rainbow, medium intensity
```

### Palettes

```bash
python3 scripts/wled.py -H <ip> palettes            # List all palettes with IDs
python3 scripts/wled.py -H <ip> palette 6           # Set Party palette
```

### Presets

```bash
python3 scripts/wled.py -H <ip> presets             # List saved presets
python3 scripts/wled.py -H <ip> preset 1            # Load preset #1
```

### Status

```bash
python3 scripts/wled.py -H <ip> status              # Full device status
```

## Reference

See [references/api.md](references/api.md) for complete API documentation.

## Configuration

Avoid passing `--host` every time by creating a config file at `~/.wled/config.json`:

```json
{
  "bedroom": "192.168.1.100",
  "kitchen": "192.168.1.101",
  "living_room": "wled-abc123.local"
}
```

Then use aliases:
```bash
python3 scripts/wled.py -H bedroom brightness 255
python3 scripts/wled.py -H kitchen color 255 0 0
```

Or set the `WLED_HOST` environment variable:
```bash
export WLED_HOST=192.168.1.100
python3 scripts/wled.py brightness 255
```

## Finding Your WLED Device

WLED devices can typically be found via:
- Router admin panel (look for ESP device)
- mDNS/Bonjour: `wled-<mac>.local`
- WLED app discovery

## Static IP Recommendation

IP addresses change over time. To avoid updating your config, **set a static IP** on your WLED device:

**Option 1: Router-based (easiest)**
1. Open your router admin panel
2. Find the WLED device by MAC address
3. Reserve/assign a static IP

**Option 2: On-device**
1. Access WLED web UI at `http://<current-ip>`
2. Go to Settings → WiFi Settings
3. Set static IP manually
4. Save and reboot

Using mDNS hostnames (e.g., `wled-abc123.local`) also avoids IP tracking—routers resolve these automatically.

## [Additional Markdown]

### README.md

# WLED Skill

Control WLED LED strips and matrices via HTTP API.

## Installation

```bash
clawdhub install rowbotik/wled
```

## Usage

All commands require `--host` (or `-H`) with the WLED device IP/hostname.

### Power Control

```bash
python3 scripts/wled.py -H <ip> power          # Get power state
python3 scripts/wled.py -H <ip> power on       # Turn on
python3 scripts/wled.py -H <ip> power off      # Turn off
```

### Brightness

```bash
python3 scripts/wled.py -H <ip> brightness          # Get current brightness
python3 scripts/wled.py -H <ip> brightness 255      # Max brightness
python3 scripts/wled.py -H <ip> brightness 128      # 50% brightness
```

### Colors

```bash
python3 scripts/wled.py -H <ip> color 255 0 0       # Red
python3 scripts/wled.py -H <ip> color 0 255 0       # Green
python3 scripts/wled.py -H <ip> color 0 0 255       # Blue
python3 scripts/wled.py -H <ip> color 255 255 255   # White
```

### Effects

```bash
python3 scripts/wled.py -H <ip> effects             # List all effects with IDs
python3 scripts/wled.py -H <ip> effect 0            # Solid color
python3 scripts/wled.py -H <ip> effect 9            # Rainbow
python3 scripts/wled.py -H <ip> effect 9 -s 200     # Rainbow, fast speed
python3 scripts/wled.py -H <ip> effect 9 -i 128     # Rainbow, medium intensity
```

### Palettes

```bash
python3 scripts/wled.py -H <ip> palettes            # List all palettes with IDs
python3 scripts/wled.py -H <ip> palette 6           # Set Party palette
```

### Presets

```bash
python3 scripts/wled.py -H <ip> presets             # List saved presets
python3 scripts/wled.py -H <ip> preset 1            # Load preset #1
```

### Status

```bash
python3 scripts/wled.py -H <ip> status              # Full device status
```

## Configuration

Avoid passing `--host` every time by creating a config file at `~/.wled/config.json`:

```json
{
  "bedroom": "192.168.1.100",
  "kitchen": "192.168.1.101",
  "living_room": "wled-abc123.local"
}
```

Then use aliases:
```bash
python3 scripts/wled.py -H bedroom brightness 255
python3 scripts/wled.py -H kitchen color 255 0 0
```

Or set the `WLED_HOST` environment variable:
```bash
export WLED_HOST=192.168.1.100
python3 scripts/wled.py brightness 255
```

Config file locations (checked in order):
- `~/.wled/config.json`
- `~/.config/wled/config.json`
- `./.wled-config.json`

## Finding Your WLED Device

WLED devices can typically be found via:
- Router admin panel (look for ESP device)
- mDNS/Bonjour: `wled-<mac>.local`
- WLED app discovery

## Static IP Recommendation

IP addresses change over time. To avoid updating your config, **set a static IP** on your WLED device:

**Option 1: Router-based (easiest)**
1. Open your router admin panel
2. Find the WLED device by MAC address
3. Reserve/assign a static IP

**Option 2: On-device**
1. Access WLED web UI at `http://<current-ip>`
2. Go to Settings → WiFi Settings
3. Set static IP manually
4. Save and reboot

**Option 3: mDNS (no static IP needed)**
Use `wled-<mac>.local` in your config instead of IP—routers resolve these automatically and never change.

## Features

- **Power control** — Turn on/off
- **Brightness** — 0-255 scale
- **Colors** — Full RGB control
- **Effects** — 40+ built-in effects with speed/intensity
- **Palettes** — Color palette selection
- **Presets** — Save and load configurations
- **Status** — Real-time device information

## API Reference

See `references/api.md` for complete WLED HTTP API documentation.

## Requirements

- WLED device on the same network
- Python 3 (no external dependencies)

## License

MIT

### references/api.md

# WLED HTTP API Reference

WLED exposes a JSON API for controlling LED strips and matrices.

## Base URL
```
http://<device-ip>/
```

## Endpoints

### GET /json
Returns complete device state, info, effects, palettes, and presets.

### GET /json/state
Returns current state only (on/off, brightness, segments, etc.)

### POST /json/state
Update state. Common fields:

| Field | Type | Description |
|-------|------|-------------|
| `on` | bool | Power state |
| `bri` | int | Brightness 0-255 |
| `seg` | array | Segment settings |
| `ps` | int | Load preset by ID |

### Segment Fields (seg[n])
| Field | Type | Description |
|-------|------|-------------|
| `col` | array | RGB colors [[r,g,b]] |
| `fx` | int | Effect ID |
| `sx` | int | Effect speed 0-255 |
| `ix` | int | Effect intensity 0-255 |
| `pal` | int | Palette ID |

## Common Effect IDs
- 0: Solid
- 1: Blink
- 2: Breathe
- 3: Wipe
- 4: Wipe Random
- 5: Random Colors
- 6: Sweep
- 7: Dynamic
- 8: Colorloop
- 9: Rainbow

## Common Palette IDs
- 0: Default
- 1: Random Cycle
- 2: Primary Color
- 3: Based on Primary
- 4: Set Colors
- 5: Based on Set
- 6: Party
- 7: Cloud
- 8: Lava
- 9: Ocean

## Examples

Turn on:
```json
{"on": true}
```

Set red color:
```json
{"seg": [{"col": [[255, 0, 0]]}]}
```

Set rainbow effect with speed:
```json
{"seg": [{"fx": 9, "sx": 128}]}
```

Load preset #1:
```json
{"ps": 1}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rowbotik",
  "slug": "wled",
  "displayName": "Wled",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769898485820,
    "commit": "https://github.com/clawdbot/skills/commit/861f4be59a281d8591c4d4bc9b881fe0e1f303a5"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769789122143,
      "commit": "https://github.com/clawdbot/skills/commit/4cecf98a6c095d2026f7572383a486fcad8eb45b"
    }
  ]
}
```

### scripts/wled.py

```python
#!/usr/bin/env python3
"""
WLED CLI controller - Control WLED devices via HTTP API
"""
import argparse
import json
import sys
import os
import urllib.request
import urllib.error
from typing import Optional, Dict, Any
from pathlib import Path


def wled_request(host: str, endpoint: str, method: str = "GET", data: Optional[Dict] = None) -> Any:
    """Make a request to the WLED device."""
    url = f"http://{host}/{endpoint}"
    headers = {"Content-Type": "application/json"}
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode() if data else None,
        headers=headers,
        method=method
    )
    
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            return json.loads(response.read().decode())
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Connection error: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_power(host: str, state: Optional[bool] = None) -> None:
    """Get or set power state."""
    if state is None:
        info = wled_request(host, "json/state")
        print("on" if info.get("on", False) else "off")
    else:
        wled_request(host, "json/state", "POST", {"on": state})
        print(f"Power {'on' if state else 'off'}")


def cmd_brightness(host: str, level: Optional[int] = None) -> None:
    """Get or set brightness (0-255)."""
    if level is None:
        info = wled_request(host, "json/state")
        print(info.get("bri", 128))
    else:
        wled_request(host, "json/state", "POST", {"bri": max(0, min(255, level))})
        print(f"Brightness set to {level}")


def cmd_color(host: str, r: int, g: int, b: int) -> None:
    """Set RGB color."""
    wled_request(host, "json/state", "POST", {
        "seg": [{"col": [[r, g, b]]}]
    })
    print(f"Color set to RGB({r}, {g}, {b})")


def cmd_effect(host: str, effect_id: Optional[int] = None, speed: Optional[int] = None, intensity: Optional[int] = None) -> None:
    """Get or set effect."""
    if effect_id is None:
        info = wled_request(host, "json/state")
        fx = info.get("seg", [{}])[0].get("fx", 0)
        print(fx)
    else:
        payload: Dict[str, Any] = {"seg": [{"fx": effect_id}]}
        if speed is not None:
            payload["seg"][0]["sx"] = max(0, min(255, speed))
        if intensity is not None:
            payload["seg"][0]["ix"] = max(0, min(255, intensity))
        wled_request(host, "json/state", "POST", payload)
        print(f"Effect set to ID {effect_id}")


def cmd_effects(host: str) -> None:
    """List available effects."""
    info = wled_request(host, "json")
    effects = info.get("effects", [])
    for i, name in enumerate(effects):
        print(f"{i}: {name}")


def cmd_palette(host: str, palette_id: Optional[int] = None) -> None:
    """Get or set color palette."""
    if palette_id is None:
        info = wled_request(host, "json/state")
        pal = info.get("seg", [{}])[0].get("pal", 0)
        print(pal)
    else:
        wled_request(host, "json/state", "POST", {"seg": [{"pal": palette_id}]})
        print(f"Palette set to ID {palette_id}")


def cmd_palettes(host: str) -> None:
    """List available palettes."""
    info = wled_request(host, "json")
    palettes = info.get("palettes", [])
    for i, name in enumerate(palettes):
        print(f"{i}: {name}")


def cmd_status(host: str) -> None:
    """Get full device status."""
    info = wled_request(host, "json")
    state = info.get("state", {})
    info_data = info.get("info", {})
    
    print(f"Device: {info_data.get('name', 'Unknown')}")
    print(f"Power: {'on' if state.get('on', False) else 'off'}")
    print(f"Brightness: {state.get('bri', 128)}")
    
    seg = state.get("seg", [{}])[0]
    print(f"Effect: {seg.get('fx', 0)} - {info.get('effects', [''])[seg.get('fx', 0)]}")
    print(f"Palette: {seg.get('pal', 0)} - {info.get('palettes', [''])[seg.get('pal', 0)]}")
    print(f"FPS: {info_data.get('fps', 'N/A')}")
    print(f"Uptime: {info_data.get('uptime', 'N/A')}s")


def cmd_presets(host: str) -> None:
    """List saved presets."""
    info = wled_request(host, "json")
    presets = info.get("presets", [])
    for preset in presets:
        pid = preset.get("id", "?")
        name = preset.get("n", f"Preset {pid}")
        print(f"{pid}: {name}")


def cmd_preset(host: str, preset_id: int) -> None:
    """Load a preset."""
    wled_request(host, "json/state", "POST", {"ps": preset_id})
    print(f"Loaded preset {preset_id}")


def load_config() -> Dict[str, str]:
    """Load device aliases from config file."""
    config_paths = [
        Path.home() / ".wled" / "config.json",
        Path.home() / ".config" / "wled" / "config.json",
        Path(".wled-config.json"),
    ]
    
    for path in config_paths:
        if path.exists():
            try:
                with open(path) as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                continue
    
    return {}


def main():
    config = load_config()
    
    parser = argparse.ArgumentParser(
        description="WLED Controller",
        epilog="Config: Set up ~/.wled/config.json with device aliases to avoid --host parameter.\n"
               "Example: {\"bedroom\": \"192.168.1.100\", \"kitchen\": \"192.168.1.101\"}"
    )
    parser.add_argument("--host", "-H", help="WLED device IP, hostname, or alias from config")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # power
    p_power = subparsers.add_parser("power", help="Control power")
    p_power.add_argument("state", nargs="?", choices=["on", "off"])
    
    # brightness
    p_bri = subparsers.add_parser("brightness", help="Control brightness")
    p_bri.add_argument("level", nargs="?", type=int)
    
    # color
    p_color = subparsers.add_parser("color", help="Set RGB color")
    p_color.add_argument("r", type=int)
    p_color.add_argument("g", type=int)
    p_color.add_argument("b", type=int)
    
    # effect
    p_effect = subparsers.add_parser("effect", help="Control effects")
    p_effect.add_argument("id", nargs="?", type=int)
    p_effect.add_argument("--speed", "-s", type=int, help="Effect speed (0-255)")
    p_effect.add_argument("--intensity", "-i", type=int, help="Effect intensity (0-255)")
    
    # effects
    subparsers.add_parser("effects", help="List effects")
    
    # palette
    p_palette = subparsers.add_parser("palette", help="Control palette")
    p_palette.add_argument("id", nargs="?", type=int)
    
    # palettes
    subparsers.add_parser("palettes", help="List palettes")
    
    # status
    subparsers.add_parser("status", help="Get device status")
    
    # presets
    subparsers.add_parser("presets", help="List presets")
    
    # preset
    p_preset = subparsers.add_parser("preset", help="Load preset")
    p_preset.add_argument("id", type=int)
    
    args = parser.parse_args()
    
    # Resolve host: alias from config, --host arg, or WLED_HOST env var
    host = None
    if args.host and args.host in config:
        host = config[args.host]
    elif args.host:
        host = args.host
    else:
        host = os.getenv("WLED_HOST")
    
    if not host:
        parser.error("--host required or set WLED_HOST env var or configure ~/.wled/config.json")
    
    if args.command == "power":
        state = {"on": True, "off": False}.get(args.state) if args.state else None
        cmd_power(host, state)
    elif args.command == "brightness":
        cmd_brightness(host, args.level)
    elif args.command == "color":
        cmd_color(host, args.r, args.g, args.b)
    elif args.command == "effect":
        cmd_effect(host, args.id, args.speed, args.intensity)
    elif args.command == "effects":
        cmd_effects(host)
    elif args.command == "palette":
        cmd_palette(host, args.id)
    elif args.command == "palettes":
        cmd_palettes(host)
    elif args.command == "status":
        cmd_status(host)
    elif args.command == "presets":
        cmd_presets(host)
    elif args.command == "preset":
        cmd_preset(host, args.id)


if __name__ == "__main__":
    main()
```

