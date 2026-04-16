---
name: fellow-aiden
description: Control your Fellow Aiden smart coffee brewer via AI assistant. Manage brew profiles, view brewer status, create and tweak recipes, add shared brew links, and manage brewing schedules.
version: 1.0.0
metadata:
  openclaw:
    emoji: "☕"
    homepage: https://github.com/9b/fellow-aiden
    requires:
      env:
        - FELLOW_EMAIL
        - FELLOW_PASSWORD
      bins:
        - python3
    primaryEnv: FELLOW_EMAIL
    install:
      - id: pip-fellow-aiden
        kind: shell
        label: Install fellow-aiden Python library
        formula: pip3 install fellow-aiden --quiet
---

# Fellow Aiden ☕

Control your [Fellow Aiden](https://fellowproducts.com/products/aiden) smart coffee brewer via chat.

## Setup

Set your Fellow account credentials as environment variables:

```
FELLOW_EMAIL=your@email.com
FELLOW_PASSWORD=yourpassword
```

The skill will handle authentication automatically.

---

## What You Can Do

### Brewer Info

Ask things like:
- "What's my brewer called?"
- "Show me my Aiden's status"
- "What firmware is my brewer on?"

```bash
python3 {baseDir}/fellow.py info
```

---

### Profiles

Brew profiles control every parameter of your brew: water temperature, bloom, pulse intervals, and more.

**List all profiles:**
```bash
python3 {baseDir}/fellow.py profiles list
```

**Get a specific profile (by title, fuzzy match supported):**
```bash
python3 {baseDir}/fellow.py profiles get --title "Light Roast"
python3 {baseDir}/fellow.py profiles get --title "light" --fuzzy
python3 {baseDir}/fellow.py profiles get --id p3
```

**Create a new profile:**
```bash
python3 {baseDir}/fellow.py profiles create \
  --title "My Morning Brew" \
  --ratio 15 \
  --bloom \
  --bloom-ratio 2 \
  --bloom-duration 30 \
  --bloom-temp 96 \
  --ss-pulses 3 \
  --ss-interval 20 \
  --ss-temps "96,97,98" \
  --batch-pulses 2 \
  --batch-interval 30 \
  --batch-temps "96,97"
```

**Delete a profile:**
```bash
python3 {baseDir}/fellow.py profiles delete --id p3
python3 {baseDir}/fellow.py profiles delete --title "Old Recipe" --fuzzy
```

**Import a profile from a brew.link share URL:**
```bash
python3 {baseDir}/fellow.py profiles import --url "https://brew.link/p/ws98"
```

**Share a profile (generates a brew.link URL):**
```bash
python3 {baseDir}/fellow.py profiles share --id p2
python3 {baseDir}/fellow.py profiles share --title "My Favorite"
```

---

### Schedules

Schedules let the Aiden brew automatically on a weekly timer.

**List all schedules:**
```bash
python3 {baseDir}/fellow.py schedules list
```

**Create a schedule:**

Days are specified as a comma-separated list: `sun,mon,tue,wed,thu,fri,sat`

Time is specified as `HH:MM` in 24-hour format (local time is converted to seconds-from-midnight automatically).

```bash
# Brew every weekday at 7:30am, 950ml, using profile p2
python3 {baseDir}/fellow.py schedules create \
  --days "mon,tue,wed,thu,fri" \
  --time "07:30" \
  --water 950 \
  --profile-id p2

# Brew Mon/Wed/Fri at 8:00am
python3 {baseDir}/fellow.py schedules create \
  --days "mon,wed,fri" \
  --time "08:00" \
  --water 750 \
  --profile-id p0
```

**Delete a schedule:**
```bash
python3 {baseDir}/fellow.py schedules delete --id s0
```

---

## Usage Guidance for the Agent

- When the user asks to "brew" or mentions coffee, check their profiles first and suggest relevant ones.
- Profile titles support fuzzy matching — you don't need an exact match.
- Water amount is in millilitres (150–1500ml).
- Temperatures are in Celsius.
- Profile IDs look like `p0`, `p1`, etc. Schedule IDs look like `s0`, `s1`, etc.
- When creating a profile from natural language (e.g. "make me a light roast profile"), use sensible defaults:
  - ratio: 15–17 for lighter roasts, 14–15 for darker
  - bloom: enabled, bloomRatio 2, bloomDuration 30s
  - temperatures: 90–93°C for light, 93–96°C for medium, 96–98°C for dark
- Always confirm with the user before deleting profiles or schedules.
- When sharing a profile, present the brew.link URL clearly so the user can copy it.
- The `--fuzzy` flag on `profiles get` and `profiles delete` enables approximate title matching — use it when the user gives an informal name.

## [Additional Markdown]

### README.md

# fellow-aiden ☕

An [OpenClaw](https://github.com/openclaw/openclaw) skill to control your [Fellow Aiden](https://fellowproducts.com/products/aiden) smart coffee brewer via AI assistant.

Chat naturally with your AI assistant to manage brew profiles, set up schedules, share recipes, and more — no app required.

---

## Features

- **Brewer info** — check your brewer's display name and details
- **Profiles** — list, create, edit, delete, import, and share brew profiles
- **Brew Links** — import profiles from `brew.link` URLs or generate shareable links for your own
- **Schedules** — create and manage weekly automated brew schedules
- **Fuzzy matching** — find profiles by approximate title, no exact name needed

---

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) installed and running
- Python 3 with the `fellow-aiden` library (`pip3 install fellow-aiden`)
- A Fellow account (the same login you use in the Fellow app)

---

## Installation

Drop the `fellow-aiden/` folder into your OpenClaw workspace's `skills/` directory:

```bash
cp -r fellow-aiden ~/.openclaw/skills/fellow-aiden
```

Then set your Fellow account credentials as environment variables (add these to your shell profile or OpenClaw config):

```bash
export FELLOW_EMAIL="your@email.com"
export FELLOW_PASSWORD="yourpassword"
```

OpenClaw will detect and load the skill automatically.

---

## Usage Examples

Once installed, just talk to your assistant:

> *"Show me all my brew profiles"*
> *"Create a light roast profile with a 30 second bloom at 92°C"*
> *"Schedule a brew every weekday at 7:30am, 950ml, using my Morning profile"*
> *"Import this brew link: https://brew.link/p/ws98"*
> *"Share my Weekend Espresso profile"*
> *"Delete the old Debug profile"*

---

## Credits

Huge thanks to **[9b (Brandon Dixon)](https://github.com/9b)** for building and maintaining the [`fellow-aiden`](https://github.com/9b/fellow-aiden) Python library that makes this skill possible. All the heavy lifting — authentication, API communication, and profile/schedule management — is handled by his library. Go give it a ⭐ on GitHub!

---

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mogglemoss",
  "slug": "fellow-aiden",
  "displayName": "Fellow Aiden Precision Coffee Maker",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771781845553,
    "commit": "https://github.com/openclaw/skills/commit/ff003883f3f4ab1260f1c5505153f7813335c80a"
  },
  "history": []
}
```

### fellow.py

```python
#!/usr/bin/env python3
"""
Fellow Aiden OpenClaw Skill - Direct API implementation
Works around library issues with current Fellow API
"""

import argparse
import json
import os
import sys
import requests

BASE_URL = 'https://l8qtmnc692.execute-api.us-west-2.amazonaws.com/v1'
HEADERS = {'User-Agent': 'Fellow/5 CFNetwork/1568.300.101 Darwin/24.2.0'}

class FellowAidenDirect:
    """Direct API client that works with current Fellow API."""
    
    def __init__(self, email, password):
        self._email = email
        self._password = password
        self._token = None
        self._brewer_id = None
        self._device_config = None
        self._auth()
        self._fetch_device()
    
    def _auth(self):
        """Authenticate and get token."""
        auth = {"email": self._email, "password": self._password}
        session = requests.Session()
        session.headers.update(HEADERS)
        login_url = BASE_URL + '/auth/login'
        response = session.post(login_url, json=auth, headers=HEADERS)
        parsed = json.loads(response.content)
        
        if 'accessToken' not in parsed:
            raise Exception("Email or password incorrect.")
        
        self._token = parsed['accessToken']
        self._session = session
        self._session.headers.update({'Authorization': 'Bearer ' + self._token})
    
    def _fetch_device(self):
        """Fetch device info."""
        device_url = BASE_URL + '/devices'
        response = self._session.get(device_url, params={'dataType': 'real'})
        parsed = json.loads(response.content)
        
        if not parsed or len(parsed) == 0:
            raise Exception("No brewer found on this account.")
        
        self._device_config = parsed[0]
        self._brewer_id = self._device_config['id']
    
    def get_display_name(self):
        """Get brewer display name."""
        return self._device_config.get('displayName', 'Unknown')
    
    def get_device_details(self):
        """Get full device details."""
        return {
            'id': self._brewer_id,
            'display_name': self._device_config.get('displayName'),
            'serial_number': self._device_config.get('serialNumber'),
            'firmware_version': self._device_config.get('firmwareVersion'),
            'is_connected': self._device_config.get('isConnected'),
            'total_brews': self._device_config.get('totalBrewingCycles'),
            'total_water_l': self._device_config.get('totalWaterVolumeL'),
            'carafe_present': self._device_config.get('carafePresent'),
            'batch_brew_basket_present': self._device_config.get('batchBrewBasketPresent'),
            'single_brew_basket_present': self._device_config.get('singleBrewBasketPresent'),
            'current_profile_id': self._device_config.get('ibSelectedProfileId'),
            'brewing': self._device_config.get('brewing'),
        }
    
    def get_profiles(self):
        """Fetch profiles from separate endpoint."""
        url = BASE_URL + f'/devices/{self._brewer_id}/profiles'
        response = self._session.get(url)
        return json.loads(response.content)
    
    def get_schedules(self):
        """Fetch schedules from separate endpoint."""
        url = BASE_URL + f'/devices/{self._brewer_id}/schedules'
        response = self._session.get(url)
        return json.loads(response.content)


def get_client():
    email = os.environ.get("FELLOW_EMAIL")
    password = os.environ.get("FELLOW_PASSWORD")

    if not email or not password:
        print(json.dumps({"error": "Missing credentials. Set FELLOW_EMAIL and FELLOW_PASSWORD environment variables."}))
        sys.exit(1)

    try:
        return FellowAidenDirect(email, password)
    except Exception as e:
        print(json.dumps({"error": f"Failed to connect: {str(e)}"}))
        sys.exit(1)


def output(data):
    print(json.dumps(data, indent=2, default=str))


# ─── COMMANDS ────────────────────────────────────────────────────────────────

def cmd_info(args):
    aiden = get_client()
    try:
        result = {
            "display_name": aiden.get_display_name(),
            "device": aiden.get_device_details()
        }
        output(result)
    except Exception as e:
        output({"error": str(e)})


def cmd_profiles_list(args):
    aiden = get_client()
    try:
        profiles = aiden.get_profiles()
        output({"profiles": profiles, "count": len(profiles)})
    except Exception as e:
        output({"error": str(e)})


def cmd_profiles_get(args):
    aiden = get_client()
    try:
        profiles = aiden.get_profiles()
        
        if args.id:
            match = next((p for p in profiles if p.get("id") == args.id), None)
            if match:
                output(match)
            else:
                output({"error": f"No profile found with id '{args.id}'"})
        elif args.title:
            # Simple fuzzy match
            matches = [p for p in profiles if args.title.lower() in p.get("title", "").lower()]
            if args.fuzzy and not matches:
                # Try partial word match
                matches = [p for p in profiles if any(word.lower().startswith(args.title.lower()) for word in p.get("title", "").split())]
            if matches:
                output(matches[0])
            else:
                output({"error": f"No profile found matching '{args.title}'"})
        else:
            output({"error": "Provide --id or --title"})
    except Exception as e:
        output({"error": str(e)})


def cmd_schedules_list(args):
    aiden = get_client()
    try:
        schedules = aiden.get_schedules()
        output({"schedules": schedules, "count": len(schedules)})
    except Exception as e:
        output({"error": str(e)})


def cmd_status(args):
    """Quick status check."""
    aiden = get_client()
    try:
        device = aiden.get_device_details()
        profiles = aiden.get_profiles()
        schedules = aiden.get_schedules()
        
        output({
            "brewer": aiden.get_display_name(),
            "online": device.get('is_connected'),
            "brewing": device.get('brewing'),
            "firmware": device.get('firmware_version'),
            "total_brews": device.get('total_brews'),
            "total_water_l": device.get('total_water_l'),
            "carafe_present": device.get('carafe_present'),
            "profiles_count": len(profiles),
            "schedules_count": len(schedules),
            "current_profile": device.get('current_profile_id')
        })
    except Exception as e:
        output({"error": str(e)})


# ─── MAIN ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Fellow Aiden OpenClaw Skill")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Info
    subparsers.add_parser("info", help="Get brewer info")
    subparsers.add_parser("status", help="Quick status overview")

    # Profiles
    profiles_parser = subparsers.add_parser("profiles", help="Profile commands")
    profiles_sub = profiles_parser.add_subparsers(dest="profiles_cmd")
    
    profiles_sub.add_parser("list", help="List all profiles")
    
    get_parser = profiles_sub.add_parser("get", help="Get a profile")
    get_parser.add_argument("--id", help="Profile ID")
    get_parser.add_argument("--title", help="Profile title")
    get_parser.add_argument("--fuzzy", action="store_true", help="Fuzzy match title")

    # Schedules
    schedules_parser = subparsers.add_parser("schedules", help="Schedule commands")
    schedules_sub = schedules_parser.add_subparsers(dest="schedules_cmd")
    
    schedules_sub.add_parser("list", help="List all schedules")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    if args.command == "info":
        cmd_info(args)
    elif args.command == "status":
        cmd_status(args)
    elif args.command == "profiles":
        if args.profiles_cmd == "list":
            cmd_profiles_list(args)
        elif args.profiles_cmd == "get":
            cmd_profiles_get(args)
        else:
            profiles_parser.print_help()
    elif args.command == "schedules":
        if args.schedules_cmd == "list":
            cmd_schedules_list(args)
        else:
            schedules_parser.print_help()


if __name__ == "__main__":
    main()
```

### requirements.txt

```text
fellow-aiden>=0.1.0
```

