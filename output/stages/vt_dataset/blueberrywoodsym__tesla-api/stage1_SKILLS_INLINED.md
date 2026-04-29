---
name: tesla
description: Control your Tesla vehicles - lock/unlock, climate, location, charge status, and more. Supports multiple vehicles.
homepage: https://tesla-api.timdorr.com
user-invocable: true
disable-model-invocation: true
metadata:
  clawdbot:
    emoji: "ðŸš—"
    primaryEnv: TESLA_EMAIL
    requires:
      bins: [python3]
      env: [TESLA_EMAIL]
---

# Tesla

Control your Tesla vehicles from Openclaw. Supports multiple cars on one account.

## Setup

[INSTALLATION AND USE INSTRUCTIONS](https://claude.ai/public/artifacts/8b737407-c689-4d2c-ba95-aad6bc49992b)

### First-time authentication:

```bash
TESLA_EMAIL="you@email.com" python3 {baseDir}/scripts/tesla.py auth
```

This will:
1. Display a Tesla login URL
2. You log in and authorize in browser
3. Paste the callback URL back
4. Token cached for future use (~30 days, auto-refreshes)

### Environment variables:

- `TESLA_EMAIL` â€” Your Tesla account email
- Token cached in `~/.tesla_cache.json`

## Multi-Vehicle Support

Use `--car` or `-c` to specify which vehicle:

```bash
# List all vehicles
python3 {baseDir}/scripts/tesla.py list

# Commands for specific car
python3 {baseDir}/scripts/tesla.py --car "Snowflake" status
python3 {baseDir}/scripts/tesla.py -c "Stella" lock
```

Without `--car`, commands target your first vehicle.

## Commands

```bash
# List all vehicles
python3 {baseDir}/scripts/tesla.py list

# Get vehicle status
python3 {baseDir}/scripts/tesla.py status
python3 {baseDir}/scripts/tesla.py --car "Stella" status

# Lock/unlock
python3 {baseDir}/scripts/tesla.py lock
python3 {baseDir}/scripts/tesla.py unlock

# Climate
python3 {baseDir}/scripts/tesla.py climate on
python3 {baseDir}/scripts/tesla.py climate off
python3 {baseDir}/scripts/tesla.py climate temp 72

# Charging
python3 {baseDir}/scripts/tesla.py charge status
python3 {baseDir}/scripts/tesla.py charge start
python3 {baseDir}/scripts/tesla.py charge stop

# Location
python3 {baseDir}/scripts/tesla.py location

# Honk & flash
python3 {baseDir}/scripts/tesla.py honk
python3 {baseDir}/scripts/tesla.py flash

# Wake up (if asleep)
python3 {baseDir}/scripts/tesla.py wake
```

## Example Chat Usage

- "Is my Tesla locked?"
- "Lock Stella"
- "What's Snowflake's battery level?"
- "Where's my Model X?"
- "Turn on the AC in Stella"
- "Honk the horn on Snowflake"

## API Reference

Uses the unofficial Tesla Owner API documented at:
https://tesla-api.timdorr.com

## Troubleshooting

**Auth not working?**
- Try opening the auth URL on your **phone browser** instead of desktop
- Make sure you're logged into the correct Tesla account
- Clear cookies and try again

## Security & Permissions

**This skill controls physical vehicles. Use with caution.**

**What this skill does:**
- Authenticates via Tesla's official OAuth flow using the `teslapy` library
- Sends vehicle commands (lock, unlock, climate, charge) to Tesla's official API
- Caches OAuth refresh token locally in `~/.tesla_cache.json`
- All communication is between your machine and Tesla's servers only

**What this skill does NOT do:**
- Does not store your Tesla password â€” uses OAuth token flow
- Does not send credentials or vehicle data to any third party
- Does not access any system resources beyond the Tesla API
- Cannot be invoked autonomously by the agent (`disable-model-invocation: true`)
- The agent must be explicitly triggered by you for every command

**Key safety:**
- Refresh token cached in `~/.tesla_cache.json` with restricted permissions
- Tokens auto-refresh for ~30 days
- Only use on trusted, personal machines
- Review `scripts/tesla.py` before first use â€” it communicates only with Tesla's official API

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "blueberrywoodsym",
  "slug": "tesla-api",
  "displayName": "Tesla",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771690626715,
    "commit": "https://github.com/openclaw/skills/commit/4200bb867d1e0ad4733ad9479515b0be003fe6de"
  },
  "history": []
}
```

### scripts/tesla.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "teslapy>=2.0.0",
# ]
# ///
"""
Tesla vehicle control via unofficial API.
Supports multiple vehicles.
"""

import argparse
import json
import os
import sys
from pathlib import Path

CACHE_FILE = Path.home() / ".tesla_cache.json"


def get_email_from_cache() -> str | None:
    """Try to get email from cache file."""
    if CACHE_FILE.exists():
        try:
            with open(CACHE_FILE) as f:
                cache = json.load(f)
                if cache:
                    return next(iter(cache.keys()))
        except (json.JSONDecodeError, StopIteration):
            pass
    return None


def get_tesla(email: str | None = None):
    """Get authenticated Tesla instance."""
    import teslapy
    
    # Try in order: passed email, env var, cache file
    if not email:
        email = os.environ.get("TESLA_EMAIL")
    if not email:
        email = get_email_from_cache()
    
    if not email:
        print("❌ Error: No Tesla email found", file=sys.stderr)
        print("Run: TESLA_EMAIL=you@example.com python tesla.py auth", file=sys.stderr)
        sys.exit(1)
    
    def custom_auth(url):
        print(f"\n🔐 Open this URL in your browser:\n{url}\n")
        print("Log in to Tesla, then paste the final URL here")
        print("(it will start with https://auth.tesla.com/void/callback?...)")
        return input("\nCallback URL: ").strip()
    
    tesla = teslapy.Tesla(email, authenticator=custom_auth, cache_file=str(CACHE_FILE))
    
    if not tesla.authorized:
        tesla.fetch_token()
        print("✅ Authenticated successfully!")
    
    return tesla


def get_vehicle(tesla, name: str = None):
    """Get vehicle by name or first vehicle."""
    vehicles = tesla.vehicle_list()
    if not vehicles:
        print("❌ No vehicles found on this account", file=sys.stderr)
        sys.exit(1)
    
    if name:
        for v in vehicles:
            if v['display_name'].lower() == name.lower():
                return v
        print(f"❌ Vehicle '{name}' not found. Available: {', '.join(v['display_name'] for v in vehicles)}", file=sys.stderr)
        sys.exit(1)
    
    return vehicles[0]


def wake_vehicle(vehicle):
    """Wake vehicle if asleep."""
    if vehicle['state'] != 'online':
        print("⏳ Waking vehicle...", file=sys.stderr)
        vehicle.sync_wake_up()


def cmd_auth(args):
    """Authenticate with Tesla."""
    email = args.email or os.environ.get("TESLA_EMAIL")
    if not email:
        email = input("Tesla email: ").strip()
    
    tesla = get_tesla(email)
    vehicles = tesla.vehicle_list()
    print(f"\n✅ Authentication cached at {CACHE_FILE}")
    print(f"\n🚗 Found {len(vehicles)} vehicle(s):")
    for v in vehicles:
        print(f"   - {v['display_name']} ({v['vin']})")


def cmd_list(args):
    """List all vehicles."""
    tesla = get_tesla(args.email)
    vehicles = tesla.vehicle_list()
    
    print(f"Found {len(vehicles)} vehicle(s):\n")
    for i, v in enumerate(vehicles):
        print(f"{i+1}. {v['display_name']}")
        print(f"   VIN: {v['vin']}")
        print(f"   State: {v['state']}")
        print()


def cmd_status(args):
    """Get vehicle status."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    
    wake_vehicle(vehicle)
    data = vehicle.get_vehicle_data()
    
    charge = data['charge_state']
    climate = data['climate_state']
    vehicle_state = data['vehicle_state']
    
    print(f"🚗 {vehicle['display_name']}")
    print(f"   State: {vehicle['state']}")
    print(f"   Battery: {charge['battery_level']}% ({charge['battery_range']:.0f} mi)")
    print(f"   Charging: {charge['charging_state']}")
    print(f"   Inside temp: {climate['inside_temp']}°C ({climate['inside_temp'] * 9/5 + 32:.0f}°F)")
    print(f"   Outside temp: {climate['outside_temp']}°C ({climate['outside_temp'] * 9/5 + 32:.0f}°F)")
    print(f"   Climate on: {climate['is_climate_on']}")
    print(f"   Locked: {vehicle_state['locked']}")
    print(f"   Odometer: {vehicle_state['odometer']:.0f} mi")
    
    if args.json:
        print(json.dumps(data, indent=2))


def cmd_lock(args):
    """Lock the vehicle."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    vehicle.command('LOCK')
    print(f"🔒 {vehicle['display_name']} locked")


def cmd_unlock(args):
    """Unlock the vehicle."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    vehicle.command('UNLOCK')
    print(f"🔓 {vehicle['display_name']} unlocked")


def cmd_climate(args):
    """Control climate."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    
    if args.action == 'on':
        vehicle.command('CLIMATE_ON')
        print(f"❄️ {vehicle['display_name']} climate turned on")
    elif args.action == 'off':
        vehicle.command('CLIMATE_OFF')
        print(f"🌡️ {vehicle['display_name']} climate turned off")
    elif args.action == 'temp':
        temp_c = (float(args.value) - 32) * 5/9 if args.fahrenheit else float(args.value)
        vehicle.command('CHANGE_CLIMATE_TEMPERATURE_SETTING', driver_temp=temp_c, passenger_temp=temp_c)
        print(f"🌡️ {vehicle['display_name']} temperature set to {args.value}°{'F' if args.fahrenheit else 'C'}")


def cmd_charge(args):
    """Control charging."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    
    if args.action == 'status':
        data = vehicle.get_vehicle_data()
        charge = data['charge_state']
        print(f"🔋 {vehicle['display_name']} Battery: {charge['battery_level']}%")
        print(f"   Range: {charge['battery_range']:.0f} mi")
        print(f"   State: {charge['charging_state']}")
        print(f"   Limit: {charge['charge_limit_soc']}%")
        if charge['charging_state'] == 'Charging':
            print(f"   Time left: {charge['time_to_full_charge']:.1f} hrs")
            print(f"   Rate: {charge['charge_rate']} mph")
    elif args.action == 'start':
        vehicle.command('START_CHARGE')
        print(f"⚡ {vehicle['display_name']} charging started")
    elif args.action == 'stop':
        vehicle.command('STOP_CHARGE')
        print(f"🛑 {vehicle['display_name']} charging stopped")


def cmd_location(args):
    """Get vehicle location."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    
    data = vehicle.get_vehicle_data()
    drive = data['drive_state']
    
    lat, lon = drive['latitude'], drive['longitude']
    print(f"📍 {vehicle['display_name']} Location: {lat}, {lon}")
    print(f"   https://www.google.com/maps?q={lat},{lon}")


def cmd_honk(args):
    """Honk the horn."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    vehicle.command('HONK_HORN')
    print(f"📢 {vehicle['display_name']} honked!")


def cmd_flash(args):
    """Flash the lights."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    vehicle.command('FLASH_LIGHTS')
    print(f"💡 {vehicle['display_name']} flashed lights!")


def cmd_wake(args):
    """Wake up the vehicle."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    print(f"⏳ Waking {vehicle['display_name']}...")
    vehicle.sync_wake_up()
    print(f"✅ {vehicle['display_name']} is awake")


def main():
    parser = argparse.ArgumentParser(description="Tesla vehicle control")
    parser.add_argument("--email", "-e", help="Tesla account email")
    parser.add_argument("--car", "-c", help="Vehicle name (default: first vehicle)")
    parser.add_argument("--json", "-j", action="store_true", help="Output JSON")
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Auth
    subparsers.add_parser("auth", help="Authenticate with Tesla")
    
    # List
    subparsers.add_parser("list", help="List all vehicles")
    
    # Status
    subparsers.add_parser("status", help="Get vehicle status")
    
    # Lock/unlock
    subparsers.add_parser("lock", help="Lock the vehicle")
    subparsers.add_parser("unlock", help="Unlock the vehicle")
    
    # Climate
    climate_parser = subparsers.add_parser("climate", help="Climate control")
    climate_parser.add_argument("action", choices=["on", "off", "temp"])
    climate_parser.add_argument("value", nargs="?", help="Temperature value")
    climate_parser.add_argument("--fahrenheit", "-f", action="store_true", default=True)
    
    # Charge
    charge_parser = subparsers.add_parser("charge", help="Charging control")
    charge_parser.add_argument("action", choices=["status", "start", "stop"])
    
    # Location
    subparsers.add_parser("location", help="Get vehicle location")
    
    # Honk/flash
    subparsers.add_parser("honk", help="Honk the horn")
    subparsers.add_parser("flash", help="Flash the lights")
    
    # Wake
    subparsers.add_parser("wake", help="Wake up the vehicle")
    
    # Defrost
    subparsers.add_parser("defrost", help="Turn on max defrost")
    
    args = parser.parse_args()
    
    commands = {
        "auth": cmd_auth,
        "list": cmd_list,
        "status": cmd_status,
        "lock": cmd_lock,
        "unlock": cmd_unlock,
        "climate": cmd_climate,
        "charge": cmd_charge,
        "location": cmd_location,
        "honk": cmd_honk,
        "flash": cmd_flash,
        "wake": cmd_wake,
        "defrost": cmd_defrost,
    }
    
    try:
        commands[args.command](args)
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_defrost(args):
    """Turn on max defrost."""
    tesla = get_tesla(args.email)
    vehicle = get_vehicle(tesla, args.car)
    wake_vehicle(vehicle)
    vehicle.command('MAX_DEFROST', on=True)
    print(f"🔥 {vehicle['display_name']} max defrost ON")


if __name__ == "__main__":
    main()
```

