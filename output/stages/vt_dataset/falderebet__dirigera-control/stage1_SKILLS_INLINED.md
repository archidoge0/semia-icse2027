---
name: dirigera-control
description: Control IKEA Dirigera smart home devices (lights, outlets, scenes, controllers). Use when the user asks to control smart home devices, check device status, turn lights on/off, adjust brightness/color, control outlets, trigger scenes, check battery levels, or work with IKEA smart home automation. Also use when the user needs help finding the Dirigera hub IP address or generating an API token. Accessible via Cloudflare tunnel on VPS.
---

# IKEA Dirigera Smart Home Control

Control lights, outlets, scenes, and other IKEA smart home devices through the Dirigera hub.

## Prerequisites

```python
pip install dirigera
```

## Hub Setup

### Find Hub IP

Check the router/DHCP client list for "Dirigera" and note its IP address.

If the agent is on the same LAN, try the IP discovery script. It can:
1. Scan the subnet for likely candidates (no token required).
2. Verify the exact hub IP if a token is available.
3. As a last resort, try `generate-token` against candidates (interactive).

```bash
python scripts/find_dirigera_ip.py
# or
python scripts/find_dirigera_ip.py --subnet 192.168.1.0/24
# verify with token (if you have it)
python scripts/find_dirigera_ip.py --token <dirigera-token>
# last resort: try generate-token against candidates
python scripts/find_dirigera_ip.py --try-generate-token
```

### Generate Token

**IMPORTANT**: Token generation REQUIRES PHYSICAL USER ACTION. Follow this workflow:

#### Step 1: Start Token Generation Script
Run the wrapper script in the background. It will automatically wait for the button press:

```bash
python scripts/generate_token_wrapper.py <dirigera-ip-address> &
```

The token will be saved to `dirigera_token.txt` by default. To specify a custom location:

```bash
python scripts/generate_token_wrapper.py <dirigera-ip-address> --output /path/to/token.txt &
```

#### Step 2: **END YOUR TURN AND INFORM THE USER**
**CRITICAL**: After starting the script, you MUST:
1. **End your turn immediately** - do not wait or continue processing
2. Tell the user: "I've started the token generation process. Please press the ACTION BUTTON on the bottom of your Dirigera hub now. Let me know when you've pressed it."

#### Step 3: Wait for User Confirmation
The user will:
1. Physically press the button on their Dirigera hub
2. Reply to you confirming they pressed it (e.g., "Done" or "Pressed")

The script will automatically detect the button press and save the token to the file.

#### Step 4: Retrieve the Saved Token
After the user confirms, read the token from the file:

```python
from pathlib import Path
token = Path("dirigera_token.txt").read_text().strip()
```

Or from a custom location:

```bash
TOKEN=$(cat /path/to/token.txt)
```

Then use the token to connect:

```python
import dirigera
hub = dirigera.Hub(token=token, ip_address="<dirigera-ip>")
```

#### Alternative: Manual Command
For manual use (not recommended for agents):

```bash
generate-token <dirigera-ip-address>
```

This requires interactive terminal access and doesn't save output automatically.

### Troubleshooting

If you cannot find the hub IP address:

1. Check the router/DHCP list and look for "Dirigera".
2. If the name is missing, match the hub's MAC address label to a new device entry.
3. Ensure the hub and client are on the same network.
4. If you have candidate IPs, run `generate-token` against them until one succeeds.
5. If you already have a token, run `python scripts/find_dirigera_ip.py --token <dirigera-token>`.
6. If everything else fails, run `python scripts/find_dirigera_ip.py --try-generate-token` and follow the prompt.

## Hub Connection

```python
import dirigera

hub = dirigera.Hub(
    token="token",
    ip_address="ip_address"
)
```

## CRITICAL: Attribute Access

**Device state is in `.attributes`, not top-level.**

```python
# CORRECT
light.attributes.is_on
light.attributes.light_level

# WRONG - raises AttributeError
light.is_on
light.light_level
```

Top-level: `device.id`, `device.is_reachable`, `device.room`
State: `device.attributes.is_on`, `device.attributes.light_level`

## Quick Commands

### Discovery
```python
lights = hub.get_lights()
outlets = hub.get_outlets()
controllers = hub.get_controllers()
scenes = hub.get_scenes()
```

### Light Control
```python
light = hub.get_light_by_name(lamp_name="bedroom light")

# Check reachability first
if light.is_reachable:
    light.set_light(lamp_on=True)
    light.set_light_level(light_level=75)
    light.set_color_temperature(color_temp=2700)  # Warm white

# Reload after changes
light.reload()
```

### Outlet Control
```python
outlet = hub.get_outlet_by_name(outlet_name="living room")
outlet.set_on(outlet_on=True)
outlet.reload()
```

### Scene Triggering
```python
scene = hub.get_scene_by_name(scene_name="Sove tid")
scene.trigger()
```

### Check Capabilities
```python
# Verify device supports feature before using
if 'colorTemperature' in light.capabilities.can_receive:
    light.set_color_temperature(color_temp=3000)
```

## Common Patterns

See [references/patterns.md](references/patterns.md) for room-based control, batch operations, status reports, and battery monitoring.

## Helper Scripts

Use `scripts/helpers.py` for common operations: get lights by room, check battery levels, find unreachable devices.

## Complete Reference

See [references/api.md](references/api.md) for:
- Complete attribute reference
- All control methods
- Device capabilities
- Color temperature/hue values
- Troubleshooting

## Best Practices

1. Always check `device.is_reachable` before control
2. Call `device.reload()` after control commands
3. Use `.attributes` for all state access
4. Add 0.5s delays between rapid commands
5. Check capabilities before using features

## [Additional Markdown]

### references/api.md

# Dirigera API Complete Reference

## Table of Contents
- Device Attribute Structure
- Light Control Methods
- Outlet Control Methods
- Scene Methods
- Discovery Methods
- Device Capabilities
- Color Reference
- Troubleshooting

## Device Attribute Structure

### Top-Level Attributes (Direct Access)
```python
device.id                  # Unique identifier
device.is_reachable       # Online status (bool)
device.last_seen          # Last communication timestamp
device.room               # Room object (.name, .color, .icon)
device.capabilities       # Capabilities object
device.device_set         # List of groups device belongs to
device.remote_links       # List of controller IDs
device.device_type        # Device type string
```

### State Attributes (via .attributes)
```python
device.attributes.custom_name        # Device name
device.attributes.is_on             # On/off state
device.attributes.light_level       # Brightness 1-100 (lights)
device.attributes.color_temperature # Kelvin (lights)
device.attributes.color_hue         # 0-360 (color lights)
device.attributes.color_saturation  # 0.0-1.0 (color lights)
device.attributes.battery_percentage # Battery level (controllers)
device.attributes.model             # Device model
device.attributes.firmware_version  # Firmware version
device.attributes.startup_on_off    # Startup behavior
```

## Light Control Methods

```python
light.set_light(lamp_on=True/False)
light.set_light_level(light_level=1-100)
light.set_color_temperature(color_temp=2200-6500)
light.set_light_color(hue=0-360, saturation=0.0-1.0)
light.set_name(name="new name")
light.reload()  # Refresh state from hub
```

## Outlet Control Methods

```python
outlet.set_on(outlet_on=True/False)
outlet.set_name(name="new name")
outlet.reload()  # Refresh state from hub
```

## Scene Methods

```python
scene.trigger()  # Activate scene

# Scene attributes
scene.id
scene.info.name
scene.info.icon
scene.last_triggered
scene.actions  # List of device actions
```

## Discovery Methods

```python
# Get all devices
hub.get_all_devices()
hub.get_lights()
hub.get_outlets()
hub.get_controllers()
hub.get_blinds()
hub.get_environment_sensors()
hub.get_motion_sensors()
hub.get_open_close_sensors()
hub.get_scenes()

# Get specific device
hub.get_light_by_name(lamp_name="kitchen")
hub.get_light_by_id(id_="device-id")
hub.get_outlet_by_name(outlet_name="bedroom")
hub.get_outlet_by_id(id_="device-id")
hub.get_controller_by_name(controller_name="remote")
hub.get_controller_by_id(id_="device-id")
hub.get_scene_by_name(scene_name="Sleep time")
hub.get_scene_by_id(scene_id="scene-id")
```

## Device Capabilities

Check what a device supports:

```python
light.capabilities.can_receive
# Example: ['customName', 'isOn', 'lightLevel', 'colorTemperature']

controller.capabilities.can_send
# Example: ['isOn', 'lightLevel']

# Check before using feature
if 'colorTemperature' in light.capabilities.can_receive:
    light.set_color_temperature(color_temp=3000)
```

## Color Reference

### Color Temperatures (Kelvin)
- 2700K - Warm white (cozy, evening)
- 3000K - Soft white
- 4000K - Neutral white (task lighting)
- 6500K - Cool white (daylight)

Note: Some IKEA bulbs have inverted min/max ranges (e.g., min=4000, max=2202). This is normal.

### Hue Values (0-360)
- 0 - Red
- 30 - Orange
- 60 - Yellow
- 120 - Green
- 180 - Cyan
- 240 - Blue
- 300 - Magenta

## Troubleshooting

### AttributeError: 'Light' object has no attribute 'is_on'
Use `light.attributes.is_on` instead of `light.is_on`. All state is in `.attributes`.

### Device doesn't respond
Check `device.is_reachable` first. If False, device is offline.

### State doesn't update after control
Call `device.reload()` to refresh cached state from hub. Add `time.sleep(1)` before reload.

### Power monitoring returns None
Basic TRADFRI outlets don't support power measurement. Only certain models have `current_active_power`, `total_energy_consumed` attributes.

### Commands are slow or fail
Add delays between rapid commands:
```python
import time
light.set_light(lamp_on=True)
time.sleep(0.5)
light.set_light_level(light_level=50)
```

### Color temperature doesn't work
Not all lights support color temperature. Check capabilities first:
```python
if 'colorTemperature' in light.capabilities.can_receive:
    light.set_color_temperature(color_temp=3000)
```

## Controller (Remote) Specifics

```python
controllers = hub.get_controllers()

for ctrl in controllers:
    name = ctrl.attributes.custom_name
    battery = ctrl.attributes.battery_percentage
    model = ctrl.attributes.model

    # Find devices this controller controls
    all_lights = hub.get_lights()
    linked = [l for l in all_lights if ctrl.id in l.remote_links]
```

## Device Groups/Sets

```python
light = hub.get_light_by_name(lamp_name="kitchen")

# Check if light is in any groups
if light.device_set:
    for group in light.device_set:
        print(f"Group: {group['name']}")
        print(f"Icon: {group['icon']}")
```

Device groups are used in scenes for batch control.

## State Reload Pattern

Always reload after control commands if you need to verify state:

```python
light.set_light(lamp_on=True)
time.sleep(1)  # Wait for hub to process
light.reload()  # Fetch fresh state

# Now state is current
print(f"Light is: {'ON' if light.attributes.is_on else 'OFF'}")
```

## Error Handling Pattern

```python
try:
    light = hub.get_light_by_name(lamp_name="bedroom")

    if not light.is_reachable:
        print("Device is offline")
    else:
        light.set_light(lamp_on=True)
        light.reload()

except Exception as e:
    print(f"Error: {e}")
```

### references/patterns.md

# Common Usage Patterns

## Room-Based Control

```python
# Turn off all lights in a room
for light in hub.get_lights():
    if light.room and light.room.name == "bedroom":
        if light.is_reachable and light.attributes.is_on:
            light.set_light(lamp_on=False)
```

```python
# Set kitchen lights to 80% warm white
import time

for light in hub.get_lights():
    if light.room and light.room.name == "Køkken" and light.is_reachable:
        light.set_light(lamp_on=True)
        time.sleep(0.3)

        if 'lightLevel' in light.capabilities.can_receive:
            light.set_light_level(light_level=80)
            time.sleep(0.3)

        if 'colorTemperature' in light.capabilities.can_receive:
            light.set_color_temperature(color_temp=2700)
            time.sleep(0.3)
```

## Batch Operations

```python
# Turn off ALL lights
for light in hub.get_lights():
    if light.is_reachable and light.attributes.is_on:
        light.set_light(lamp_on=False)
        time.sleep(0.2)  # Small delay between commands
```

```python
# Turn off all outlets
for outlet in hub.get_outlets():
    if outlet.is_reachable and outlet.attributes.is_on:
        outlet.set_on(outlet_on=False)
        time.sleep(0.2)
```

```python
# Set all lights to specific brightness
target_level = 50

for light in hub.get_lights():
    if light.is_reachable and light.attributes.is_on:
        if 'lightLevel' in light.capabilities.can_receive:
            light.set_light_level(light_level=target_level)
            time.sleep(0.2)
```

## Status Reports

```python
# Complete home status
all_lights = hub.get_lights()
all_outlets = hub.get_outlets()
all_devices = hub.get_all_devices()

lights_on = [l for l in all_lights if l.attributes.is_on]
outlets_on = [o for o in all_outlets if o.attributes.is_on]
unreachable = [d for d in all_devices if not d.is_reachable]

print(f"Lights: {len(all_lights)} total, {len(lights_on)} ON")
print(f"Outlets: {len(all_outlets)} total, {len(outlets_on)} ON")

if unreachable:
    print(f"\nUnreachable devices:")
    for d in unreachable:
        print(f"  - {d.attributes.custom_name} ({d.device_type})")
```

```python
# Battery status report
controllers = hub.get_controllers()

for ctrl in controllers:
    battery = ctrl.attributes.battery_percentage
    name = ctrl.attributes.custom_name

    status = "LOW" if battery < 20 else "OK"
    print(f"{name}: {battery}% - {status}")
```

```python
# Room-by-room status
rooms = {}
for light in hub.get_lights():
    if light.room:
        room_name = light.room.name
        if room_name not in rooms:
            rooms[room_name] = {'total': 0, 'on': 0}

        rooms[room_name]['total'] += 1
        if light.attributes.is_on:
            rooms[room_name]['on'] += 1

for room, stats in rooms.items():
    print(f"{room}: {stats['on']}/{stats['total']} lights ON")
```

## Conditional Control

```python
# Turn on only lights that are off
for light in hub.get_lights():
    if light.is_reachable and not light.attributes.is_on:
        light.set_light(lamp_on=True)
        light.set_light_level(light_level=50)
        time.sleep(0.3)
```

```python
# Dim all lights above 80%
for light in hub.get_lights():
    if light.is_reachable and light.attributes.light_level:
        if light.attributes.light_level > 80:
            light.set_light_level(light_level=50)
            time.sleep(0.2)
```

## Scene-Based Automation

```python
# Nighttime mode
for light in hub.get_lights():
    if light.is_reachable and light.attributes.is_on:
        # Dim to 20%
        if 'lightLevel' in light.capabilities.can_receive:
            light.set_light_level(light_level=20)

        # Warm white
        if 'colorTemperature' in light.capabilities.can_receive:
            light.set_color_temperature(color_temp=2700)

        time.sleep(0.3)
```

```python
# Energy saving mode - turn off non-essential devices
essential_rooms = ["refrigerator room", "security room"]

for outlet in hub.get_outlets():
    if outlet.room and outlet.room.name not in essential_rooms:
        if outlet.is_reachable and outlet.attributes.is_on:
            outlet.set_on(outlet_on=False)
            time.sleep(0.2)

# Turn off all lights
for light in hub.get_lights():
    if light.is_reachable and light.attributes.is_on:
        light.set_light(lamp_on=False)
        time.sleep(0.2)
```

## Helper Functions

```python
def get_lights_by_room(hub, room_name):
    """Get all lights in a specific room"""
    return [l for l in hub.get_lights()
            if l.room and l.room.name == room_name]

def get_devices_by_state(hub, device_type='lights', on=True):
    """Get all lights/outlets that are ON or OFF"""
    if device_type == 'lights':
        devices = hub.get_lights()
    else:
        devices = hub.get_outlets()

    return [d for d in devices if d.attributes.is_on == on]

def get_low_battery_controllers(hub, threshold=20):
    """Get controllers with battery below threshold"""
    return [c for c in hub.get_controllers()
            if c.attributes.battery_percentage < threshold]

def get_unreachable_devices(hub):
    """Get all offline devices"""
    return [d for d in hub.get_all_devices()
            if not d.is_reachable]
```

Usage:
```python
kitchen_lights = get_lights_by_room(hub, "Køkken")
lights_on = get_devices_by_state(hub, 'lights', on=True)
low_battery = get_low_battery_controllers(hub, threshold=20)
offline = get_unreachable_devices(hub)
```

## Safe Control Pattern

```python
import time

def safe_light_control(hub, light_name, turn_on, brightness=None, color_temp=None):
    """Safely control a light with error handling"""
    try:
        light = hub.get_light_by_name(lamp_name=light_name)

        if not light.is_reachable:
            return f"Error: {light_name} is offline"

        # Turn on/off
        light.set_light(lamp_on=turn_on)
        time.sleep(0.5)

        # Set brightness if specified
        if brightness and 'lightLevel' in light.capabilities.can_receive:
            light.set_light_level(light_level=brightness)
            time.sleep(0.5)

        # Set color temperature if specified
        if color_temp and 'colorTemperature' in light.capabilities.can_receive:
            light.set_color_temperature(color_temp=color_temp)
            time.sleep(0.5)

        # Verify
        light.reload()
        state = "ON" if light.attributes.is_on else "OFF"
        level = light.attributes.light_level or "N/A"

        return f"Success: {light_name} is {state} at {level}%"

    except Exception as e:
        return f"Error: {e}"
```

Usage:
```python
result = safe_light_control(hub, "bedroom light", turn_on=True, brightness=50, color_temp=2700)
print(result)
```

## Finding Controller Links

```python
# Show which devices a controller operates
controller = hub.get_controller_by_name(controller_name="bedroom remote")

all_lights = hub.get_lights()
linked_lights = [l for l in all_lights if controller.id in l.remote_links]

print(f"{controller.attributes.custom_name} controls:")
for light in linked_lights:
    print(f"  - {light.attributes.custom_name}")
```

## Working with Device Groups

```python
# Find all lights in a device group
group_name = "Køkken lamper"
group_lights = []

for light in hub.get_lights():
    if light.device_set:
        for group in light.device_set:
            if group['name'] == group_name:
                group_lights.append(light)

print(f"Lights in '{group_name}':")
for light in group_lights:
    print(f"  - {light.attributes.custom_name}")
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "falderebet",
  "slug": "dirigera-control",
  "displayName": "Dirigera Control (IKEA smart home)",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770194772710,
    "commit": "https://github.com/clawdbot/skills/commit/c8a6427750811f563141926cafd4ef57900b0431"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770127663999,
      "commit": "https://github.com/clawdbot/skills/commit/a3b4927a1de8d3280932ce7ecd75108eb4fbd73e"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769902053687,
      "commit": "https://github.com/clawdbot/skills/commit/47a678b7da6250f80f4be5737fba54dfeffe2cf8"
    }
  ]
}
```

### scripts/example_usage.py

```python
#!/usr/bin/env python3
"""
Example usage of Dirigera control helpers

Run this script to see all helper functions in action
"""
import sys
from helpers import (
    init_hub,
    get_lights_by_room,
    get_lights_by_state,
    get_unreachable_devices,
    get_low_battery_controllers,
    safe_light_control,
    safe_outlet_control,
    turn_off_room_lights,
    status_report,
    battery_report
)

# Fix encoding for Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def main():
    hub = init_hub()

    print("="*80)
    print(" Dirigera Control - Example Usage")
    print("="*80)

    # Example 1: Get lights by room
    print("\n1. Get all kitchen lights:")
    kitchen_lights = get_lights_by_room(hub, "Køkken")
    for light in kitchen_lights:
        state = "ON" if light.attributes.is_on else "OFF"
        print(f"  - {light.attributes.custom_name}: {state}")

    # Example 2: Get lights by state
    print("\n2. Get all lights that are ON:")
    lights_on = get_lights_by_state(hub, on=True)
    print(f"  Found {len(lights_on)} lights ON")

    # Example 3: Get unreachable devices
    print("\n3. Check for offline devices:")
    unreachable = get_unreachable_devices(hub)
    if unreachable:
        print(f"  {len(unreachable)} devices offline:")
        for device in unreachable:
            print(f"    - {device.attributes.custom_name}")
    else:
        print("  All devices are online")

    # Example 4: Check battery levels
    print("\n4. Battery status:")
    batteries = battery_report(hub)
    for ctrl in batteries:
        print(f"  {ctrl['name']}: {ctrl['battery']}% - {ctrl['status']}")

    # Example 5: Low battery warning
    print("\n5. Low battery controllers:")
    low_battery = get_low_battery_controllers(hub, threshold=20)
    if low_battery:
        for ctrl in low_battery:
            print(f"  ⚠️  {ctrl.attributes.custom_name}: {ctrl.attributes.battery_percentage}%")
    else:
        print("  All controllers have sufficient battery")

    # Example 6: Complete status report
    print("\n6. Complete home status:")
    status = status_report(hub)
    print(f"  Lights: {status['lights']['on']}/{status['lights']['total']} ON")
    print(f"  Outlets: {status['outlets']['on']}/{status['outlets']['total']} ON")
    print(f"  Controllers: {status['controllers']['total']} total")
    print(f"  Offline devices: {status['unreachable_devices']}")

    # Example 7: Safe light control (commented to avoid changing state)
    print("\n7. Safe light control example (commented out):")
    print("  # result = safe_light_control(hub, 'bedroom light', turn_on=True, brightness=50)")
    print("  # print(result)")

    # Example 8: Safe outlet control (commented to avoid changing state)
    print("\n8. Safe outlet control example (commented out):")
    print("  # result = safe_outlet_control(hub, 'living room', turn_on=True)")
    print("  # print(result)")

    print("\n" + "="*80)
    print(" Examples complete!")
    print("="*80)


if __name__ == "__main__":
    main()
```

### scripts/find_dirigera_ip.py

```python
#!/usr/bin/env python3
"""
Find Dirigera hub IP address.

Modes:
- Without token: scan subnet for likely candidates (port 8443 open).
- With token: verify by authenticating against candidates.
- Optional: try generate-token against candidates (interactive).

Usage:
  python scripts/find_dirigera_ip.py
  python scripts/find_dirigera_ip.py --subnet 192.168.1.0/24
  python scripts/find_dirigera_ip.py --token <TOKEN>
  python scripts/find_dirigera_ip.py --token <TOKEN> --subnet 192.168.1.0/24
  python scripts/find_dirigera_ip.py --try-generate-token
"""
import argparse
import ipaddress
import socket
import subprocess
import sys
from typing import Iterable, List, Optional, Tuple

import dirigera


def _local_ip() -> Optional[str]:
    """Get local IP by opening a UDP socket."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return None


def _arp_ips() -> List[str]:
    """Best-effort ARP table parse."""
    try:
        result = subprocess.run(
            ["arp", "-a"],
            check=False,
            capture_output=True,
            text=True,
        )
    except Exception:
        return []

    ips: List[str] = []
    for line in result.stdout.splitlines():
        # Common formats: "? (192.168.1.10) at ..." or "192.168.1.10 ..."
        if "(" in line and ")" in line:
            start = line.find("(") + 1
            end = line.find(")")
            candidate = line[start:end].strip()
        else:
            candidate = line.split(" ")[0].strip()
        try:
            ipaddress.ip_address(candidate)
            ips.append(candidate)
        except ValueError:
            continue
    return ips


def _iter_subnet_ips(subnet: str) -> Iterable[str]:
    net = ipaddress.ip_network(subnet, strict=False)
    for ip in net.hosts():
        yield str(ip)


def _can_connect(hub: dirigera.Hub) -> bool:
    """Try to perform a lightweight call to verify connection."""
    try:
        if hasattr(hub, "get_hub_info"):
            hub.get_hub_info()
        else:
            # Fallback to a simple read
            hub.get_scenes()
        return True
    except Exception:
        return False


def _port_open(ip: str, port: int, timeout: float) -> bool:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except Exception:
        return False


def find_dirigera_ip(
    token: Optional[str],
    subnet: Optional[str],
    port: int,
    timeout: float,
) -> Tuple[Optional[str], List[str]]:
    local_ip = _local_ip()
    if subnet is None:
        if not local_ip:
            raise RuntimeError("Could not determine local IP. Provide --subnet.")
        subnet = f"{local_ip}/24"

    arp_list = _arp_ips()
    candidates = []

    # Prefer ARP entries first
    for ip in arp_list:
        if ip not in candidates:
            candidates.append(ip)

    # Then scan the subnet
    for ip in _iter_subnet_ips(subnet):
        if ip == local_ip:
            continue
        if ip not in candidates:
            candidates.append(ip)

    open_port_candidates: List[str] = []

    for ip in candidates:
        if _port_open(ip, port, timeout):
            open_port_candidates.append(ip)

    if not token:
        return None, open_port_candidates

    for ip in open_port_candidates:
        try:
            hub = dirigera.Hub(token=token, ip_address=ip)
            if _can_connect(hub):
                return ip, open_port_candidates
        except Exception:
            continue

    return None, open_port_candidates


def try_generate_token(candidates: List[str]) -> None:
    print(
        "\nNote: This will prompt you to press the hub button for each candidate IP."
    )
    for ip in candidates:
        print(f"\nTrying generate-token against {ip} ...")
        print("When prompted, press the action button on the Dirigera hub, then hit ENTER.")
        try:
            subprocess.run(
                ["generate-token", ip],
                check=False,
            )
        except FileNotFoundError:
            print("Error: generate-token not found. Install dirigera with pip.")
            return


def main() -> int:
    parser = argparse.ArgumentParser(description="Find Dirigera hub IP address.")
    parser.add_argument("--token", help="Dirigera API token (optional)")
    parser.add_argument(
        "--subnet",
        help="Subnet to scan in CIDR notation (default: auto-detect /24)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8443,
        help="Port to probe for Dirigera (default: 8443)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.35,
        help="TCP connect timeout in seconds (default: 0.35)",
    )
    parser.add_argument(
        "--try-generate-token",
        action="store_true",
        help="Attempt generate-token against candidate IPs (interactive)",
    )
    args = parser.parse_args()

    try:
        ip, candidates = find_dirigera_ip(
            token=args.token,
            subnet=args.subnet,
            port=args.port,
            timeout=args.timeout,
        )
    except RuntimeError as exc:
        print(f"Error: {exc}")
        return 2

    if ip:
        print(f"Found Dirigera hub at: {ip}")
        return 0

    if candidates:
        print("Possible Dirigera IP candidates (port open):")
        for candidate in candidates:
            print(f"  - {candidate}")
        if args.token:
            print("\nToken verification failed for candidates above.")
        else:
            print("\nRun generate-token against a candidate IP, or re-run with --token to verify.")
        if args.try_generate_token:
            try_generate_token(candidates)
        return 0

    print("No candidates found. Try specifying --subnet explicitly.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/generate_token_wrapper.py

```python
#!/usr/bin/env python3
"""
Wrapper for generate-token that automatically waits for button press and saves output.

This script starts the token generation process and automatically waits for the
button press on the Dirigera hub, then saves the token to a file.

Usage:
  python scripts/generate_token_wrapper.py <dirigera-ip-address>
  python scripts/generate_token_wrapper.py <dirigera-ip-address> --output /path/to/token.txt
"""
import argparse
import sys
import time
from pathlib import Path

try:
    import requests
    from requests.packages.urllib3.exceptions import InsecureRequestWarning
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
except ImportError:
    print("Error: requests library not found. Install with: pip install requests")
    sys.exit(1)


def generate_token(ip_address: str, timeout: int = 120) -> str:
    """
    Generate a token by waiting for the button press on the Dirigera hub.

    This function will keep trying until the button is pressed or timeout is reached.
    Uses the correct OAuth PKCE flow with code challenge.
    """
    import hashlib
    import base64
    import string
    import random
    import socket

    # Generate a code verifier (128 chars as per dirigera library)
    alphabet = f"_-~.{string.ascii_letters}{string.digits}"
    code_verifier = "".join(random.choice(alphabet) for _ in range(128))

    # Create code challenge (SHA256 hash of verifier)
    sha256_hash = hashlib.sha256()
    sha256_hash.update(code_verifier.encode())
    digest = sha256_hash.digest()
    code_challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode("us-ascii")

    # Step 1: Get authorization code
    print(f"Connecting to Dirigera hub at {ip_address}...")
    auth_url = f"https://{ip_address}:8443/v1/oauth/authorize"
    params = {
        "audience": "homesmart.local",
        "response_type": "code",
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
    }

    try:
        response = requests.get(auth_url, params=params, verify=False, timeout=10)
        response.raise_for_status()
        auth_code = response.json()["code"]
        print(f"✓ Authorization code received")
    except Exception as e:
        print(f"✗ Failed to get authorization code: {e}")
        return None

    # Step 2: Wait for button press and get token
    print(f"\nWaiting for button press on Dirigera hub at {ip_address}...")
    print(f"Timeout: {timeout} seconds")
    print()

    token_url = f"https://{ip_address}:8443/v1/oauth/token"
    data = (
        f"code={auth_code}"
        f"&name={socket.gethostname()}"
        f"&grant_type=authorization_code"
        f"&code_verifier={code_verifier}"
    )
    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    start_time = time.time()
    attempt = 0

    while time.time() - start_time < timeout:
        attempt += 1
        try:
            response = requests.post(
                token_url,
                headers=headers,
                data=data,
                verify=False,
                timeout=5
            )

            if response.status_code == 200:
                token_data = response.json()
                if "access_token" in token_data:
                    print(f"\n✓ Token generated successfully after {attempt} attempts!")
                    return token_data["access_token"]

            # If we get a 4xx error, the button hasn't been pressed yet
            if response.status_code in [400, 401, 403]:
                elapsed = int(time.time() - start_time)
                remaining = timeout - elapsed
                print(f"\rWaiting... ({elapsed}s elapsed, {remaining}s remaining)", end="", flush=True)
                time.sleep(2)
                continue

            # Other errors
            print(f"\nUnexpected response: {response.status_code}")
            print(response.text)
            time.sleep(2)

        except requests.exceptions.Timeout:
            print(f"\rConnection timeout, retrying... ({int(time.time() - start_time)}s)", end="", flush=True)
            time.sleep(1)
        except requests.exceptions.ConnectionError as e:
            print(f"\nConnection error: {e}")
            print("Make sure the hub IP is correct and the hub is powered on.")
            return None
        except Exception as e:
            print(f"\nError: {e}")
            time.sleep(2)

    print(f"\n\nTimeout reached after {timeout} seconds.")
    print("The button was not pressed in time.")
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate Dirigera token and save to file (auto-waits for button press)"
    )
    parser.add_argument("ip_address", help="Dirigera hub IP address")
    parser.add_argument(
        "--output",
        default="dirigera_token.txt",
        help="Output file path (default: dirigera_token.txt in current directory)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=120,
        help="Timeout in seconds to wait for button press (default: 120)",
    )
    args = parser.parse_args()

    output_path = Path(args.output)

    print("=" * 60)
    print("DIRIGERA TOKEN GENERATION")
    print("=" * 60)
    print(f"\nHub IP: {args.ip_address}")
    print(f"Output file: {output_path.absolute()}")
    print("\n" + "=" * 60)
    print("NEXT STEP: Press the ACTION BUTTON on the bottom of your")
    print("Dirigera hub within the next 120 seconds.")
    print("=" * 60)
    print()

    token = generate_token(args.ip_address, timeout=args.timeout)

    if not token:
        print("\nFailed to generate token.")
        return 1

    # Save to file
    output_path.write_text(token + "\n")
    print(f"\n✓ Token saved to: {output_path.absolute()}")
    print(f"\nTo use this token:")
    print(f'  In Python: token = Path("{output_path}").read_text().strip()')

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/helpers.py

```python
#!/usr/bin/env python3
"""
Dirigera Helper Utilities
Reusable functions for common smart home operations
"""
import dirigera
import time
from typing import List, Optional


def init_hub() -> dirigera.Hub:
    """Initialize and return hub connection"""
    return dirigera.Hub(
        token="token_goes_here",
        ip_address="ip_address_goes_here"
    )


def get_lights_by_room(hub: dirigera.Hub, room_name: str) -> List:
    """Get all lights in a specific room"""
    return [light for light in hub.get_lights()
            if light.room and light.room.name == room_name]


def get_lights_by_state(hub: dirigera.Hub, on: bool = True) -> List:
    """Get all lights that are ON or OFF"""
    return [light for light in hub.get_lights()
            if light.attributes.is_on == on]


def get_outlets_by_state(hub: dirigera.Hub, on: bool = True) -> List:
    """Get all outlets that are ON or OFF"""
    return [outlet for outlet in hub.get_outlets()
            if outlet.attributes.is_on == on]


def get_unreachable_devices(hub: dirigera.Hub) -> List:
    """Get all offline/unreachable devices"""
    return [device for device in hub.get_all_devices()
            if not device.is_reachable]


def get_low_battery_controllers(hub: dirigera.Hub, threshold: int = 20) -> List:
    """Get controllers with battery below threshold percentage"""
    return [ctrl for ctrl in hub.get_controllers()
            if ctrl.attributes.battery_percentage < threshold]


def safe_light_control(hub: dirigera.Hub,
                      light_name: str,
                      turn_on: bool,
                      brightness: Optional[int] = None,
                      color_temp: Optional[int] = None) -> str:
    """
    Safely control a light with error handling

    Args:
        hub: Dirigera hub instance
        light_name: Name of the light
        turn_on: True to turn on, False to turn off
        brightness: Optional brightness level (1-100)
        color_temp: Optional color temperature in Kelvin

    Returns:
        Status message string
    """
    try:
        light = hub.get_light_by_name(lamp_name=light_name)

        if not light.is_reachable:
            return f"Error: {light_name} is offline"

        # Turn on/off
        light.set_light(lamp_on=turn_on)
        time.sleep(0.5)

        # Set brightness if specified and supported
        if brightness is not None and 'lightLevel' in light.capabilities.can_receive:
            light.set_light_level(light_level=brightness)
            time.sleep(0.5)

        # Set color temperature if specified and supported
        if color_temp is not None and 'colorTemperature' in light.capabilities.can_receive:
            light.set_color_temperature(color_temp=color_temp)
            time.sleep(0.5)

        # Verify state
        light.reload()
        state = "ON" if light.attributes.is_on else "OFF"
        level = light.attributes.light_level or "N/A"

        return f"Success: {light_name} is {state} at {level}%"

    except Exception as e:
        return f"Error controlling {light_name}: {e}"


def safe_outlet_control(hub: dirigera.Hub,
                       outlet_name: str,
                       turn_on: bool) -> str:
    """
    Safely control an outlet with error handling

    Args:
        hub: Dirigera hub instance
        outlet_name: Name of the outlet
        turn_on: True to turn on, False to turn off

    Returns:
        Status message string
    """
    try:
        outlet = hub.get_outlet_by_name(outlet_name=outlet_name)

        if not outlet.is_reachable:
            return f"Error: {outlet_name} is offline"

        outlet.set_on(outlet_on=turn_on)
        time.sleep(1)

        outlet.reload()
        state = "ON" if outlet.attributes.is_on else "OFF"

        return f"Success: {outlet_name} is {state}"

    except Exception as e:
        return f"Error controlling {outlet_name}: {e}"


def turn_off_room_lights(hub: dirigera.Hub, room_name: str) -> str:
    """Turn off all lights in a specific room"""
    lights = get_lights_by_room(hub, room_name)
    count = 0

    for light in lights:
        if light.is_reachable and light.attributes.is_on:
            light.set_light(lamp_on=False)
            count += 1
            time.sleep(0.2)

    return f"Turned off {count} lights in {room_name}"


def turn_off_all_lights(hub: dirigera.Hub) -> str:
    """Turn off all lights in the home"""
    count = 0

    for light in hub.get_lights():
        if light.is_reachable and light.attributes.is_on:
            light.set_light(lamp_on=False)
            count += 1
            time.sleep(0.2)

    return f"Turned off {count} lights"


def turn_off_all_outlets(hub: dirigera.Hub) -> str:
    """Turn off all outlets in the home"""
    count = 0

    for outlet in hub.get_outlets():
        if outlet.is_reachable and outlet.attributes.is_on:
            outlet.set_on(outlet_on=False)
            count += 1
            time.sleep(0.2)

    return f"Turned off {count} outlets"


def status_report(hub: dirigera.Hub) -> dict:
    """
    Generate complete home status report

    Returns:
        Dictionary with status information
    """
    all_lights = hub.get_lights()
    all_outlets = hub.get_outlets()
    all_controllers = hub.get_controllers()
    all_devices = hub.get_all_devices()

    lights_on = [l for l in all_lights if l.attributes.is_on]
    outlets_on = [o for o in all_outlets if o.attributes.is_on]
    unreachable = [d for d in all_devices if not d.is_reachable]
    low_battery = [c for c in all_controllers if c.attributes.battery_percentage < 20]

    return {
        'lights': {
            'total': len(all_lights),
            'on': len(lights_on),
            'off': len(all_lights) - len(lights_on)
        },
        'outlets': {
            'total': len(all_outlets),
            'on': len(outlets_on),
            'off': len(all_outlets) - len(outlets_on)
        },
        'controllers': {
            'total': len(all_controllers),
            'low_battery': len(low_battery)
        },
        'unreachable_devices': len(unreachable),
        'unreachable_list': [
            {'name': d.attributes.custom_name, 'type': d.device_type}
            for d in unreachable
        ],
        'low_battery_list': [
            {'name': c.attributes.custom_name, 'battery': c.attributes.battery_percentage}
            for c in low_battery
        ]
    }


def battery_report(hub: dirigera.Hub) -> List[dict]:
    """
    Get battery status for all controllers

    Returns:
        List of dictionaries with controller name and battery percentage
    """
    controllers = hub.get_controllers()

    return [
        {
            'name': ctrl.attributes.custom_name,
            'battery': ctrl.attributes.battery_percentage,
            'status': 'LOW' if ctrl.attributes.battery_percentage < 20 else 'OK'
        }
        for ctrl in controllers
    ]


if __name__ == "__main__":
    # Example usage
    hub = init_hub()

    print("=== Status Report ===")
    status = status_report(hub)
    print(f"Lights: {status['lights']['on']}/{status['lights']['total']} ON")
    print(f"Outlets: {status['outlets']['on']}/{status['outlets']['total']} ON")

    if status['unreachable_devices'] > 0:
        print(f"\nUnreachable devices: {status['unreachable_devices']}")
        for device in status['unreachable_list']:
            print(f"  - {device['name']} ({device['type']})")

    print("\n=== Battery Report ===")
    batteries = battery_report(hub)
    for ctrl in batteries:
        print(f"{ctrl['name']}: {ctrl['battery']}% - {ctrl['status']}")
```

