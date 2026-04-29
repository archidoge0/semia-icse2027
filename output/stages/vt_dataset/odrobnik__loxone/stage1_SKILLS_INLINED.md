---
name: loxone
version: 1.3.3
homepage: https://github.com/odrobnik/loxone-skill
metadata:
  openclaw:
    emoji: "🏠"
    requires:
      bins: ["python3"]
      python: ["requests", "websockets"]
description: Control and monitor a Loxone Miniserver (smart home) via HTTP API and real-time WebSocket. Use for querying room/device status (temperatures, lights), watching live events, and sending safe control commands.
---

# Loxone (Smart Home)

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Commands
- `python3 scripts/loxone.py rooms`
- `python3 scripts/loxone.py map`
- `python3 scripts/loxone.py status "<Room>"`
- `python3 scripts/loxone.py control "<Room>" "<Control>" on|off`
- `python3 scripts/loxone_watch.py --room "<Room>" [--changes-only] [--duration <sec>]`

## Notes
- Treat as **read-only by default**; only use control commands when explicitly requested.
- WebSocket auth can be finicky; if WS fails, fall back to HTTP status queries.

## [Additional Markdown]

### SETUP.md

# Loxone - Setup Instructions

## Prerequisites

### Required Software

- **Python 3** — For running the Loxone control scripts

No additional Python packages required. Uses only Python standard library (WebSocket, HTTP).

### Loxone Miniserver

- **Loxone Miniserver** — Must be accessible on your network or via Loxone Cloud DNS
- **User credentials** — Username and password for API access

## Configuration

### Config File

Create `~/Developer/Skills/loxone/config.json` (gitignored):

Start from the example:
```bash
cp ~/Developer/Skills/loxone/config.json.example \
   ~/Developer/Skills/loxone/config.json
```

Edit `config.json`:
```json
{
  "host": "192.168.0.222",
  "username": "your-username",
  "password": "your-password",
  "use_https": false
}
```

### Host Configuration

The `host` value can be configured in multiple ways:

#### 1. Local IP/Hostname (LAN)
```json
{
  "host": "192.168.0.222",
  "use_https": false
}
```

Good for local network access. No SSL required.

#### 2. Custom Hostname with SSL
```json
{
  "host": "loxone.example.com",
  "use_https": true
}
```

Requires valid SSL certificate for the hostname.

#### 3. Loxone Cloud DNS (Recommended for Remote Access)
```json
{
  "host": "dns.loxonecloud.com/504F94A22C29",
  "use_https": true
}
```

Or shorthand:
```json
{
  "host": "504F94A22C29",
  "use_https": true
}
```

The skill resolves the serial number via Loxone Cloud DNS at runtime and uses the appropriate `*.dyndns.loxonecloud.com` hostname with SSL certificate verification.

### Security

- **HTTPS + certificate verification** is enabled by default when `use_https: true`
- For LAN access without SSL, set `"use_https": false`
- When `use_https` is true, SSL certificates are **always verified**
  - Install a proper certificate on your Miniserver, or
  - Use the Loxone Cloud DNS tunnel (recommended)

### File Permissions

Config file should be readable only by you:
```bash
chmod 600 ~/Developer/Skills/loxone/config.json
```

## Loxone Cloud DNS Setup

To use Cloud DNS (`dns.loxonecloud.com/<SERIAL>`):

1. Find your Miniserver serial number:
   - Loxone Config → Miniserver → Properties → Serial Number
   - Example: `504F94A22C29`

2. Enable Cloud DNS in Loxone Config:
   - Miniserver → Network → Cloud DNS → Enable

3. Use in config:
   ```json
   {
     "host": "504F94A22C29",
     "use_https": true
   }
   ```

The skill automatically:
- Queries `https://dns.loxonecloud.com/?getip&snr=<SERIAL>&json=true`
- Resolves to current IP + port
- Uses certificate-matching `*.dyndns.loxonecloud.com` hostname
- Connects with SSL verification

## Verification

Test your configuration:

```bash
# List all rooms
python3 ~/Developer/Skills/loxone/scripts/loxone.py rooms

# Get structure map
python3 ~/Developer/Skills/loxone/scripts/loxone.py map

# Check room status
python3 ~/Developer/Skills/loxone/scripts/loxone.py status "Living Room"
```

If WebSocket fails, the skill falls back to HTTP for status queries.

## WebSocket vs HTTP

- **WebSocket** — Real-time event monitoring, live updates
- **HTTP** — Status queries, control commands

The skill uses both protocols:
- `loxone.py` — HTTP API for queries and control
- `loxone_watch.py` — WebSocket for real-time monitoring

WebSocket authentication can be finicky. If WebSocket fails, HTTP queries still work.

## Safety Note

**Treat as read-only by default.** Only use control commands when explicitly requested by the user. Smart home automation can have real-world consequences.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "loxone",
  "displayName": "Loxone",
  "latest": {
    "version": "1.3.3",
    "publishedAt": 1770974527502,
    "commit": "https://github.com/openclaw/skills/commit/d25890e8720b30f65ae856fdbbaa69f39597cdc3"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770897381356,
      "commit": "https://github.com/openclaw/skills/commit/49038ecde7e2e00e10865ebd289e07adbb753aba"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770874929723,
      "commit": "https://github.com/openclaw/skills/commit/ee80be42ee71fff2e20dc168aa42a8e334ce12ac"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770821604087,
      "commit": "https://github.com/openclaw/skills/commit/022855ef21fbedb49033df0cdbf7a7d7180850c9"
    }
  ]
}
```

### scripts/loxone.py

```python
#!/usr/bin/env python3
"""
Loxone CLI - Command-line interface for Loxone Miniserver
"""

import sys
import json
import argparse
from pathlib import Path
from loxone_client import LoxoneClient
from loxone_config import load_config_file


# Safe rooms for testing control commands
SAFE_ROOMS = ['guest room', 'kids room', 'kids', 'gästezimmer', 'kinderzimmer', '1.5 guest room', '3.4 kids']


def is_safe_room(room_name: str) -> bool:
    """Check if a room is safe for testing control commands"""
    return room_name.lower() in SAFE_ROOMS


def load_config():
    """Load configuration from config.json.

    Supports Cloud DNS shorthand hosts like:
      - dns.loxonecloud.com/<SERIAL>
      - <SERIAL>

    These are resolved at runtime to the certificate-matching dyndns hostname.
    """
    config_path = Path(__file__).parent.parent / "config.json"

    if not config_path.exists():
        print(f"Error: Configuration file not found: {config_path}")
        print("\nCreate a config.json file with the following structure:")
        print(json.dumps({
            "host": "192.168.0.222",
            "username": "your_username",
            "password": "your_password",
            "use_https": True
        }, indent=2))
        print("\nOr use the Cloud DNS tunnel without hard-coding an IP:")
        print(json.dumps({
            "host": "dns.loxonecloud.com/<SERIAL>",
            "username": "your_username",
            "password": "your_password",
            "use_https": True
        }, indent=2))
        sys.exit(1)

    try:
        return load_config_file(str(config_path))
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in config file: {config_path}")
        sys.exit(1)


def cmd_map(args):
    """Display complete installation map"""
    config = load_config()
    client = LoxoneClient(**config)
    
    # Load or fetch structure
    structure_path = Path(__file__).parent.parent / "installation_map.json"
    
    if args.refresh or not structure_path.exists():
        print("Fetching structure from Miniserver...")
        client.fetch_structure(str(structure_path))
    else:
        print("Loading cached structure...")
        with open(structure_path) as f:
            client.structure = json.load(f)
        client._parse_structure()
    
    # Display map
    print("\n" + "="*60)
    print("LOXONE INSTALLATION MAP")
    print("="*60)
    
    print(f"\nTotal Rooms: {len(client.rooms)}")
    print(f"Total Controls: {len(client.controls)}\n")
    
    for room in sorted(client.get_rooms(), key=lambda x: x['name']):
        print(f"\n📍 {room['name']} ({room['control_count']} controls)")
        print("   " + "-"*50)
        
        controls = client.get_room_controls(room['name'])
        for control in sorted(controls, key=lambda x: x['name']):
            print(f"   • {control['name']} [{control['type']}]")
            print(f"     UUID: {control['uuid']}")


def cmd_rooms(args):
    """List all rooms"""
    config = load_config()
    client = LoxoneClient(**config)
    
    # Load structure
    structure_path = Path(__file__).parent.parent / "installation_map.json"
    
    if args.refresh or not structure_path.exists():
        print("Fetching structure from Miniserver...")
        client.fetch_structure(str(structure_path))
    else:
        with open(structure_path) as f:
            client.structure = json.load(f)
        client._parse_structure()
    
    # Display rooms
    print("\nROOMS:")
    print("-" * 60)
    
    for room in sorted(client.get_rooms(), key=lambda x: x['name']):
        safe_marker = "✅" if is_safe_room(room['name']) else "  "
        print(f"{safe_marker} {room['name']:<30} {room['control_count']:>3} controls")
    
    print("\n✅ = Safe for testing control commands")


def cmd_status(args):
    """Get status for a room or device"""
    config = load_config()
    client = LoxoneClient(**config)
    
    # Load structure
    structure_path = Path(__file__).parent.parent / "installation_map.json"
    
    if not structure_path.exists():
        print("Structure file not found. Run 'loxone map' first.")
        sys.exit(1)
    
    with open(structure_path) as f:
        client.structure = json.load(f)
    client._parse_structure()
    
    room_name = args.room
    
    try:
        status = client.get_room_status(room_name)
        
        print(f"\n📍 {status['room']}")
        print("=" * 60)
        
        # Temperature
        if status['temperature'] is not None:
            print(f"🌡️  Temperature: {status['temperature']}°C")
        
        # Humidity
        if status['humidity'] is not None:
            print(f"💧 Humidity: {status['humidity']}%")
        
        # Lights
        if status['lights']:
            print(f"\n💡 Lights:")
            
            # Separate standard lights from LightControllerV2
            room_controls = {c['uuid']: client.controls[c['uuid']] for c in client.get_room_controls(room_name)}
            standard_lights = []
            light_controllers = []
            
            for light in status['lights']:
                control = room_controls.get(light['uuid'])
                if control and control.get('type') == 'LightControllerV2':
                    light_controllers.append(control)
                else:
                    standard_lights.append(light)
            
            for light in standard_lights:
                state = "ON" if light['state'] == 1 or light['state'] == '1' else "OFF"
                print(f"   • {light['name']}: {state}")
            
            for controller in light_controllers:
                print(f"   • {controller['name']} [LightControllerV2]:")
                sub_controls = controller.get('subControls', {})
                for sub_uuid, sub_control in sub_controls.items():
                    uuid_action = sub_control.get('uuidAction', sub_uuid)
                    if 'AI' not in uuid_action:
                        continue
                    try:
                        value = client.get_status(uuid_action)
                    except Exception:
                        value = None
                    
                    if value is None:
                        state = "UNKNOWN"
                    elif value == 0 or value == '0':
                        state = f"OFF ({value})"
                    else:
                        state = f"ON ({value})"
                    print(f"     - {sub_control.get('name', uuid_action)}: {state}")
        
        # Switches
        if status['switches']:
            print(f"\n🔌 Switches:")
            for switch in status['switches']:
                state = "ON" if switch['state'] == 1 or switch['state'] == '1' else "OFF"
                print(f"   • {switch['name']}: {state}")
        
        print()
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def cmd_control(args):
    """Control a device"""
    config = load_config()
    client = LoxoneClient(**config)
    
    # Load structure
    structure_path = Path(__file__).parent.parent / "installation_map.json"
    
    if not structure_path.exists():
        print("Structure file not found. Run 'loxone map' first.")
        sys.exit(1)
    
    with open(structure_path) as f:
        client.structure = json.load(f)
    client._parse_structure()
    
    device_name = args.device
    action = args.action.lower()
    room_name = args.room
    
    # Sanitize action value — must be a simple value (on/off/number/pulse)
    # Block path traversal, command injection, URL manipulation
    import re as _re
    if not _re.match(r'^[a-zA-Z0-9._-]+$', action):
        print(f"❌ Invalid action value: '{action}'")
        print("Actions must be alphanumeric (e.g., on, off, pulse, 0-100)")
        sys.exit(1)
    
    # Safety check: Only allow control commands in safe rooms
    if room_name and not is_safe_room(room_name):
        print(f"⚠️  WARNING: Control commands are only allowed in safe rooms!")
        print(f"Safe rooms: {', '.join(SAFE_ROOMS)}")
        print(f"Room '{room_name}' is NOT safe for testing.")
        sys.exit(1)
    
    try:
        # Find the device
        control = client.get_control_by_name(device_name, room_name)
        
        if not control:
            print(f"Error: Device '{device_name}' not found")
            if room_name:
                print(f"in room '{room_name}'")
            sys.exit(1)
        
        # Double-check room safety
        control_room_uuid = control.get('room')
        if control_room_uuid and control_room_uuid in client.rooms:
            control_room_name = client.rooms[control_room_uuid]['name']
            if not is_safe_room(control_room_name):
                print(f"⚠️  WARNING: Device '{device_name}' is in room '{control_room_name}'")
                print(f"which is NOT a safe room for testing!")
                print(f"Safe rooms: {', '.join(SAFE_ROOMS)}")
                sys.exit(1)
        
        # Execute action
        if action == 'on':
            success = client.turn_on(device_name, room_name)
        elif action == 'off':
            success = client.turn_off(device_name, room_name)
        else:
            # Try sending the value directly
            success = client.send_command(control['uuid'], args.action)
        
        if success:
            print(f"✅ Command sent: {device_name} → {action}")
        else:
            print(f"❌ Command failed: {device_name} → {action}")
            sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


def cmd_test(args):
    """Test connection to Miniserver"""
    config = load_config()
    
    print(f"Testing connection to Miniserver at {config['host']}...")
    
    try:
        client = LoxoneClient(**config)
        client.fetch_structure()
        
        print(f"✅ Connection successful!")
        print(f"   Rooms: {len(client.rooms)}")
        print(f"   Controls: {len(client.controls)}")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Loxone Miniserver CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  loxone map                           # Show complete installation map
  loxone rooms                         # List all rooms
  loxone status "Office"               # Show office status
  loxone control "Ceiling Light" on --room "Guest room"  # Turn on light (safe room only)
  loxone test                          # Test connection

Safe rooms for control commands: Guest room, Kids room
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Map command
    map_parser = subparsers.add_parser('map', help='Display complete installation map')
    map_parser.add_argument('--refresh', action='store_true', help='Refresh structure from Miniserver')
    map_parser.set_defaults(func=cmd_map)
    
    # Rooms command
    rooms_parser = subparsers.add_parser('rooms', help='List all rooms')
    rooms_parser.add_argument('--refresh', action='store_true', help='Refresh structure from Miniserver')
    rooms_parser.set_defaults(func=cmd_rooms)
    
    # Status command
    status_parser = subparsers.add_parser('status', help='Get room status')
    status_parser.add_argument('room', help='Room name')
    status_parser.set_defaults(func=cmd_status)
    
    # Control command
    control_parser = subparsers.add_parser('control', help='Control a device')
    control_parser.add_argument('device', help='Device name')
    control_parser.add_argument('action', help='Action (on/off/value)')
    control_parser.add_argument('--room', help='Room name (for disambiguation)')
    control_parser.set_defaults(func=cmd_control)
    
    # Test command
    test_parser = subparsers.add_parser('test', help='Test connection to Miniserver')
    test_parser.set_defaults(func=cmd_test)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
```

### scripts/loxone_auth.py

```python
#!/usr/bin/env python3
"""
Loxone Token Authentication
Implements the token-based authentication flow as per the official API documentation
"""

import hmac
import hashlib
import json
import urllib.parse
import os
from typing import Dict, Tuple
import requests
import uuid


class LoxoneAuth:
    """Handles Loxone token-based authentication"""
    
    def __init__(self, host: str, username: str, password: str, use_https: bool = True):
        """
        Initialize Loxone authentication
        
        Args:
            host: IP address or hostname of Miniserver
            username: Loxone username
            password: Loxone password
            use_https: Use HTTPS instead of HTTP (default: True)
        """
        self.host = host
        self.username = username
        self.password = password
        self.use_https = use_https
        self.protocol = "https" if use_https else "http"
        self.base_url = f"{self.protocol}://{self.host}"
        
        # Token storage
        self.token = None
        self.token_hash = None
        self.key = None
        self.salt = None
        
    def _make_request(self, endpoint: str) -> requests.Response:
        """
        Make HTTP request to Miniserver
        
        Args:
            endpoint: API endpoint
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = requests.get(url, timeout=10, verify=self.use_https)
            response.raise_for_status()
            return response
        except Exception as e:
            raise Exception(f"Request failed: {e}")
    
    def get_key(self) -> Tuple[str, str, str]:
        """
        Step 1: Get authentication key, salt, and hash algorithm
        
        Returns:
            Tuple of (key, salt, hashAlg)
        """
        endpoint = f"/jdev/sys/getkey2/{urllib.parse.quote(self.username)}"
        print(f"Getting key from: {endpoint}")
        
        response = self._make_request(endpoint)
        data = response.json()
        
        if 'LL' in data and 'value' in data['LL']:
            # Extract key, salt, and hashAlg from response
            value = data['LL']['value']
            self.key = value.get('key')
            self.salt = value.get('salt')
            hash_alg = value.get('hashAlg', 'SHA1')  # Default to SHA1 if not specified
            
            print(f"✅ Got key, salt, and hashAlg ({hash_alg})")
            return self.key, self.salt, hash_alg
        else:
            raise Exception(f"Failed to get key: {data}")
    
    def hash_credentials(self, key: str, salt: str, hash_alg: str = "SHA1") -> str:
        """
        Step 2: Hash password with salt, then hash with username and key
        
        Per official docs (v10.2+):
        1. pwHash = HASH("{password}:{userSalt}") using hashAlg from getkey2
        2. hash = HMAC-HASH("{user}:{pwHash}", key) using SHA1 or SHA256
        
        Args:
            key: Authentication key from getkey2
            salt: User salt from getkey2
            hash_alg: Hashing algorithm from getkey2 (SHA1 or SHA256)
            
        Returns:
            Final hash for authentication
        """
        # Step 1: Hash password with user salt
        pwd_with_salt = f"{self.password}:{salt}"
        
        if hash_alg.upper() == "SHA256":
            pw_hash_obj = hashlib.sha256(pwd_with_salt.encode('utf-8'))
        else:
            pw_hash_obj = hashlib.sha1(pwd_with_salt.encode('utf-8'))
        
        pw_hash = pw_hash_obj.hexdigest().upper()
        print(f"✅ Step 1: Password+salt hashed ({hash_alg})")
        
        # Step 2: HMAC hash of "user:pwHash" with key
        user_pw_hash = f"{self.username}:{pw_hash}"
        key_bytes = bytes.fromhex(key)
        
        if hash_alg.upper() == "SHA256":
            final_hash = hmac.new(key_bytes, user_pw_hash.encode('utf-8'), hashlib.sha256).hexdigest()
        else:
            final_hash = hmac.new(key_bytes, user_pw_hash.encode('utf-8'), hashlib.sha1).hexdigest()
        
        # Do NOT convert to upper/lower case per docs
        print(f"✅ Step 2: user:pwHash hashed with key")
        return final_hash
    
    def get_jwt(self, auth_hash: str, permission: int = 4, client_uuid: str = None, client_info: str = "python-client") -> str:
        """
        Step 3: Request JSON Web Token (v10.2+)
        
        Args:
            auth_hash: Authentication hash from hash_credentials
            permission: Permission level (2=web, 4=app)
            client_uuid: Client UUID (generated if not provided)
            client_info: Client info string
            
        Returns:
            JWT token string
        """
        if not client_uuid:
            client_uuid = str(uuid.uuid4())
        
        # Use getjwt instead of gettoken (v10.2+)
        endpoint = f"/jdev/sys/getjwt/{auth_hash}/{urllib.parse.quote(self.username)}/{permission}/{client_uuid}/{urllib.parse.quote(client_info)}"
        print(f"Getting JWT from: {endpoint}")
        print(f"   (Note: Miniserver v11.2+ allows unencrypted getjwt)")
        
        response = self._make_request(endpoint)
        data = response.json()
        
        if 'LL' in data and 'value' in data['LL']:
            value = data['LL']['value']
            self.token = value.get('token')
            valid_until = value.get('validUntil')
            token_rights = value.get('tokenRights')
            unsecure_pass = value.get('unsecurePass', False)
            
            print(f"✅ Got JWT token")
            print(f"   Valid until: {valid_until}")
            print(f"   Token rights: {token_rights}")
            if unsecure_pass:
                print(f"   ⚠️  Weak password detected!")
            
            return self.token
        else:
            raise Exception(f"Failed to get JWT: {data}")
    
    def authenticate(self) -> str:
        """
        Full authentication flow: key -> hash -> JWT token
        
        Returns:
            JWT authentication token
        """
        # Step 1: Get key, salt, and hash algorithm
        key, salt, hash_alg = self.get_key()
        
        # Step 2: Hash credentials (password+salt, then user:pwHash with key)
        auth_hash = self.hash_credentials(key, salt, hash_alg)
        
        # Step 3: Get JWT token
        token = self.get_jwt(auth_hash)
        
        return token
    
    def get_ws_url(self) -> str:
        """
        Get WebSocket URL with token authentication
        
        Returns:
            WebSocket URL with token parameter
        """
        if not self.token:
            raise Exception("No token available. Run authenticate() first.")
        
        scheme = "wss" if self.protocol == "https" else "ws"
        return f"{scheme}://{self.host}/ws/rfc6455?token={self.token}"


def main():
    """Test authentication flow"""
    import sys
    from pathlib import Path
    
    # Load config
    from loxone_config import load_config_file

    config_path = Path(__file__).parent.parent / "config.json"
    config = load_config_file(str(config_path))
    
    # Create auth client
    auth = LoxoneAuth(
        host=config['host'],
        username=config['username'],
        password=config['password'],
        use_https=config.get('use_https', True),
    )
    
    # Authenticate
    try:
        token = auth.authenticate()
        print(f"\n✅ Authentication successful!")
        print(f"   Token: {token[:30]}...")
        print(f"\n   WebSocket URL:")
        print(f"   {auth.get_ws_url()}")
        
    except Exception as e:
        print(f"\n❌ Authentication failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/loxone_client.py

```python
#!/usr/bin/env python3
"""
Loxone Miniserver API Client
Supports HTTP Basic Authentication and structure file parsing
"""

import requests
import json
import base64
import os

from loxone_config import resolve_config
from typing import Dict, List, Optional, Any
from pathlib import Path


class LoxoneClient:
    """Client for interacting with Loxone Miniserver"""
    
    def __init__(self, host: str, username: str, password: str, use_https: bool = True):
        """
        Initialize Loxone client
        
        Args:
            host: IP address or hostname of Miniserver
            username: Loxone username
            password: Loxone password
            use_https: Use HTTPS instead of HTTP (default: True)
        """
        self.host = host
        self.username = username
        self.password = password
        self.use_https = use_https
        self.protocol = "https" if use_https else "http"
        self.base_url = f"{self.protocol}://{self.host}"
        self.structure = None
        self.rooms = {}
        self.controls = {}
        
        # Create auth header
        auth_str = f"{username}:{password}"
        auth_bytes = auth_str.encode('utf-8')
        self.auth_header = base64.b64encode(auth_bytes).decode('utf-8')
    
    def _make_request(self, endpoint: str, method: str = "GET") -> requests.Response:
        """
        Make HTTP request to Miniserver
        
        Args:
            endpoint: API endpoint (e.g., /data/LoxAPP3.json)
            method: HTTP method (default: GET)
            
        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        headers = {
            'Authorization': f'Basic {self.auth_header}'
        }
        
        try:
            response = requests.request(method, url, headers=headers, timeout=10, verify=self.use_https)
            response.raise_for_status()
            return response
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                raise Exception(f"Authentication failed: Invalid credentials")
            raise Exception(f"HTTP Error: {e}")
        except requests.exceptions.ConnectionError:
            raise Exception(f"Connection error: Cannot reach Miniserver at {self.host}")
        except requests.exceptions.Timeout:
            raise Exception(f"Timeout: Miniserver did not respond")
        except Exception as e:
            raise Exception(f"Request failed: {e}")
    
    def fetch_structure(self, cache_file: Optional[str] = None) -> Dict:
        """
        Fetch structure file from Miniserver
        
        Args:
            cache_file: Path to save structure file (optional)
            
        Returns:
            Structure data as dictionary
        """
        print(f"Fetching structure file from {self.host}...")
        response = self._make_request("/data/LoxAPP3.json")
        
        try:
            self.structure = response.json()
        except json.JSONDecodeError:
            raise Exception("Failed to parse structure file: Invalid JSON")
        
        # Cache to file if requested
        if cache_file:
            with open(cache_file, 'w') as f:
                json.dump(self.structure, f, indent=2)
            print(f"Structure file cached to {cache_file}")
        
        # Parse structure
        self._parse_structure()
        
        return self.structure
    
    def _parse_structure(self):
        """Parse structure file and build internal mappings"""
        if not self.structure:
            raise Exception("No structure loaded. Call fetch_structure() first.")
        
        # Extract rooms
        if 'rooms' in self.structure:
            for room_uuid, room_data in self.structure['rooms'].items():
                self.rooms[room_uuid] = {
                    'name': room_data.get('name', 'Unknown'),
                    'uuid': room_uuid,
                    'controls': []
                }
        
        # Extract controls
        if 'controls' in self.structure:
            for control_uuid, control_data in self.structure['controls'].items():
                control_info = {
                    'uuid': control_uuid,
                    'name': control_data.get('name', 'Unknown'),
                    'type': control_data.get('type', 'Unknown'),
                    'room': control_data.get('room', None),
                    'states': control_data.get('states', {}),
                    'subControls': control_data.get('subControls', {})
                }
                
                self.controls[control_uuid] = control_info
                
                # Add control to room
                room_uuid = control_info['room']
                if room_uuid and room_uuid in self.rooms:
                    self.rooms[room_uuid]['controls'].append(control_uuid)
        
        print(f"Parsed structure: {len(self.rooms)} rooms, {len(self.controls)} controls")
    
    def get_rooms(self) -> List[Dict]:
        """
        Get list of all rooms
        
        Returns:
            List of room dictionaries
        """
        if not self.rooms:
            raise Exception("No structure loaded. Call fetch_structure() first.")
        
        return [
            {
                'name': room['name'],
                'uuid': room['uuid'],
                'control_count': len(room['controls'])
            }
            for room in self.rooms.values()
        ]
    
    def get_room_by_name(self, room_name: str) -> Optional[Dict]:
        """
        Find room by name (case-insensitive)
        
        Args:
            room_name: Name of the room
            
        Returns:
            Room dictionary or None
        """
        room_name_lower = room_name.lower()
        for room in self.rooms.values():
            if room['name'].lower() == room_name_lower:
                return room
        return None
    
    def get_room_controls(self, room_name: str) -> List[Dict]:
        """
        Get all controls in a room
        
        Args:
            room_name: Name of the room
            
        Returns:
            List of control dictionaries
        """
        room = self.get_room_by_name(room_name)
        if not room:
            raise Exception(f"Room '{room_name}' not found")
        
        controls = []
        for control_uuid in room['controls']:
            if control_uuid in self.controls:
                controls.append(self.controls[control_uuid])
        
        return controls
    
    def get_control_by_name(self, control_name: str, room_name: Optional[str] = None) -> Optional[Dict]:
        """
        Find control by name
        
        Args:
            control_name: Name of the control
            room_name: Optional room name to narrow search
            
        Returns:
            Control dictionary or None
        """
        control_name_lower = control_name.lower()
        
        # If room specified, search only in that room
        if room_name:
            room_controls = self.get_room_controls(room_name)
            for control in room_controls:
                if control['name'].lower() == control_name_lower:
                    return control
            return None
        
        # Search all controls
        for control in self.controls.values():
            if control['name'].lower() == control_name_lower:
                return control
        
        return None
    
    def get_status(self, uuid: str) -> Any:
        """
        Get current status/value of a control
        
        Args:
            uuid: UUID of the control
            
        Returns:
            Current value
        """
        import re as _re
        if not _re.match(r'^[a-fA-F0-9-]+$', uuid):
            raise ValueError(f"Invalid UUID format: {uuid}")
        endpoint = f"/jdev/sps/io/{uuid}"
        response = self._make_request(endpoint)
        
        try:
            data = response.json()
            if 'LL' in data and 'value' in data['LL']:
                return data['LL']['value']
            return None
        except json.JSONDecodeError:
            return None
    
    def send_command(self, uuid: str, value: Any) -> bool:
        """
        Send control command to a device
        
        Args:
            uuid: UUID of the control
            value: Value to set (On/Off for switches, 0-100 for dimmers, etc.)
            
        Returns:
            True if successful
        """
        import re as _re
        # Sanitize inputs against path traversal / injection
        if not _re.match(r'^[a-fA-F0-9-]+$', uuid):
            raise ValueError(f"Invalid UUID format: {uuid}")
        val_str = str(value)
        if not _re.match(r'^[a-zA-Z0-9._-]+$', val_str):
            raise ValueError(f"Invalid command value: {val_str}")
        endpoint = f"/jdev/sps/io/{uuid}/{val_str}"
        response = self._make_request(endpoint)
        
        try:
            data = response.json()
            if 'LL' in data and 'Code' in data['LL']:
                return data['LL']['Code'] == '200'
            return False
        except json.JSONDecodeError:
            return False
    
    def get_room_status(self, room_name: str) -> Dict[str, Any]:
        """
        Get status for all sensors and devices in a room
        
        Args:
            room_name: Name of the room
            
        Returns:
            Dictionary with room status information
        """
        controls = self.get_room_controls(room_name)
        
        status = {
            'room': room_name,
            'temperature': None,
            'humidity': None,
            'lights': [],
            'switches': [],
            'other': []
        }
        
        for control in controls:
            control_type = control['type'].lower()
            
            # Temperature sensors
            if 'temp' in control_type or 'temperature' in control['name'].lower():
                try:
                    # Check if control has temperature state
                    if 'states' in control and 'temperature' in control['states']:
                        temp_uuid = control['states']['temperature']
                        status['temperature'] = self.get_status(temp_uuid)
                except:
                    pass
            
            # Humidity sensors
            if 'humidity' in control['name'].lower():
                try:
                    value = self.get_status(control['uuid'])
                    if value is not None:
                        status['humidity'] = value
                except:
                    pass
            
            # Lights
            if 'light' in control_type or 'light' in control['name'].lower():
                try:
                    value = self.get_status(control['uuid'])
                    status['lights'].append({
                        'name': control['name'],
                        'uuid': control['uuid'],
                        'state': value
                    })
                except:
                    pass
            
            # Switches
            elif 'switch' in control_type:
                try:
                    value = self.get_status(control['uuid'])
                    status['switches'].append({
                        'name': control['name'],
                        'uuid': control['uuid'],
                        'state': value
                    })
                except:
                    pass
        
        return status
    
    def turn_on(self, control_name: str, room_name: Optional[str] = None) -> bool:
        """
        Turn on a light or switch
        
        Args:
            control_name: Name of the control
            room_name: Optional room name
            
        Returns:
            True if successful
        """
        control = self.get_control_by_name(control_name, room_name)
        if not control:
            raise Exception(f"Control '{control_name}' not found")
        
        return self.send_command(control['uuid'], 'On')
    
    def turn_off(self, control_name: str, room_name: Optional[str] = None) -> bool:
        """
        Turn off a light or switch
        
        Args:
            control_name: Name of the control
            room_name: Optional room name
            
        Returns:
            True if successful
        """
        control = self.get_control_by_name(control_name, room_name)
        if not control:
            raise Exception(f"Control '{control_name}' not found")
        
        return self.send_command(control['uuid'], 'Off')
    
    @classmethod
    def from_config(cls, config_path: str = "config.json"):
        """
        Create client from configuration file
        
        Args:
            config_path: Path to config.json
            
        Returns:
            LoxoneClient instance
        """
        try:
            with open(config_path, 'r') as f:
                config = resolve_config(json.load(f))
            
            return cls(
                host=config['host'],
                username=config['username'],
                password=config['password'],
                use_https=config.get('use_https', True),
            )
        except FileNotFoundError:
            raise Exception(f"Config file not found: {config_path}")
        except KeyError as e:
            raise Exception(f"Missing required config field: {e}")


def main():
    """Example usage"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python loxone_client.py <config.json>")
        sys.exit(1)
    
    config_path = sys.argv[1]
    
    try:
        # Create client
        client = LoxoneClient.from_config(config_path)
        
        # Fetch structure
        client.fetch_structure("installation_map.json")
        
        # List rooms
        print("\nRooms:")
        for room in client.get_rooms():
            print(f"  - {room['name']} ({room['control_count']} controls)")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/loxone_config.py

```python
#!/usr/bin/env python3
"""Shared config helpers for the Loxone skill.

Supports two connection modes:

1) Local LAN:
   host: "192.168.0.222" (or hostname)
   use_https: false

2) Cloud DNS tunnel (do NOT hard-code the IP):
   host: "dns.loxonecloud.com/<SERIAL>"  (or just the serial "<SERIAL>")
   use_https: true

When a Cloud DNS host is used, we resolve the current IP/port via:
  https://dns.loxonecloud.com/?getip&snr=<SERIAL>&json=true

and derive the certificate-matching hostname:
  <ip-with-dashes>.<SERIAL>.dyndns.<datacenter>[:port]

This keeps TLS verification working while avoiding hard-coded IPs in config.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any, Dict, Tuple

import requests


_CLOUD_DNS_RE = re.compile(r"(?i)(?:https?://)?dns\.loxonecloud\.com/(?P<snr>[0-9a-f]+)$")
_SNR_RE = re.compile(r"(?i)^[0-9a-f]{8,16}$")


@dataclass
class ResolvedHost:
    host: str
    use_https: bool


def _extract_snr(host_value: str) -> str | None:
    s = (host_value or "").strip()
    m = _CLOUD_DNS_RE.match(s)
    if m:
        return m.group("snr").upper()
    if _SNR_RE.match(s):
        return s.upper()
    return None


def resolve_cloud_dns_host(*, snr: str, timeout: float = 5.0) -> ResolvedHost:
    url = f"https://dns.loxonecloud.com/?getip&snr={snr}&json=true"
    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    data: Dict[str, Any] = r.json()

    code = int(data.get("Code", 0) or 0)
    if code != 200:
        raise RuntimeError(f"Loxone Cloud DNS returned Code={code} for snr={snr}")

    datacenter = (data.get("DataCenter") or "loxonecloud.com").strip()

    if data.get("PortOpenHTTPS") and data.get("IPHTTPS"):
        ip_https = str(data.get("IPHTTPS"))
        ip, port = (ip_https.split(":", 1) + ["443"])[:2]
        use_https = True
    elif data.get("PortOpen") and data.get("IP"):
        ip_plain = str(data.get("IP"))
        ip, port = (ip_plain.split(":", 1) + ["80"])[:2]
        use_https = False
    else:
        raise RuntimeError(f"Loxone Cloud DNS returned no open port for snr={snr}")

    ip_dash = ip.replace(".", "-")
    host = f"{ip_dash}.{snr}.dyndns.{datacenter}:{port}"
    return ResolvedHost(host=host, use_https=use_https)


def resolve_config(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Resolve a config dict.

    If `host` is a Cloud DNS shorthand, replace it with the derived dyndns hostname.
    If raw doesn't specify use_https, adopt the resolved recommendation.
    """

    cfg = dict(raw or {})
    host_value = str(cfg.get("host") or "").strip()
    snr = _extract_snr(host_value)
    if not snr:
        return cfg

    resolved = resolve_cloud_dns_host(snr=snr)
    cfg["host"] = resolved.host

    # If config did not specify, set to the resolved scheme. If the user explicitly
    # sets use_https, keep it (they may want to force LAN HTTP while keeping snr around).
    if "use_https" not in cfg:
        cfg["use_https"] = resolved.use_https

    return cfg


def load_config_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return resolve_config(raw)
```

### scripts/loxone_watch.py

```python
#!/usr/bin/env python3
"""
Loxone State Watcher

Monitor real-time state changes from the Loxone Miniserver via WebSocket.
Outputs human-readable change events, optionally filtered by room or control.

Usage:
    # Watch everything (all rooms, all controls)
    python3 loxone_watch.py

    # Watch a specific room
    python3 loxone_watch.py --room "Office"

    # Watch a specific control
    python3 loxone_watch.py --control "Light in Office"

    # Watch multiple rooms
    python3 loxone_watch.py --room "Office" --room "Kids Room"

    # Limit duration (seconds, default=0=forever)
    python3 loxone_watch.py --room "Office" --duration 300

    # JSON output (for piping/processing)
    python3 loxone_watch.py --room "Office" --json

    # Filter by state key (e.g., only temperature changes)
    python3 loxone_watch.py --state-key "tempActual"

    # Quiet mode: only show changes, no initial state dump
    python3 loxone_watch.py --room "Office" --changes-only

Examples:
    # "Notify me when someone changes the office lights"
    python3 loxone_watch.py --control "Light in Office" --changes-only

    # "Monitor temperatures in the whole house"
    python3 loxone_watch.py --state-key "tempActual"

    # "Watch motion in the kids room"
    python3 loxone_watch.py --room "Kids Room" --state-key "active"

    # "Track all activity in Guest Room and Office"
    python3 loxone_watch.py --room "Guest Room" --room "Office"
"""

import argparse
import asyncio
import json
import sys
import time
from datetime import datetime
from pathlib import Path
import base64

from loxone_client import LoxoneClient

# Add scripts dir to path
sys.path.insert(0, str(Path(__file__).parent))
from loxone_ws import LoxoneWS
from loxone_config import load_config_file


def load_config():
    """Load Loxone connection config (supports Cloud DNS shorthand)."""
    config_path = Path(__file__).parent.parent / "config.json"
    return load_config_file(str(config_path))


def download_structure(host: str, username: str, password: str, *, use_https: bool) -> str:
    """Download LoxAPP3.json from Miniserver, return path.

    Uses the same transport settings as the client (HTTPS by default).
    """
    cache = Path(__file__).parent.parent / ".cache"
    cache.mkdir(exist_ok=True)
    out = cache / "LoxAPP3.json"

    # Re-download if older than 1 hour
    if out.exists() and (time.time() - out.stat().st_mtime) < 3600:
        return str(out)

    client = LoxoneClient(host, username, password, use_https=use_https)
    client.fetch_structure(cache_file=str(out))
    return str(out)


# ── Mood name resolver ─────────────────────────────────────────

KNOWN_MOODS = {778: "Off"}


def resolve_mood(value, control_uuid: str, structure_path: str) -> str:
    """Try to resolve a mood ID to a name from the structure file."""
    mid = int(value)
    if mid in KNOWN_MOODS:
        return KNOWN_MOODS[mid]

    # Mood names aren't in LoxAPP3.json sadly, but IDs are sequential
    # For now return the numeric ID
    return str(mid)


# ── Output formatters ──────────────────────────────────────────

class HumanFormatter:
    def __init__(self, changes_only: bool = False):
        self.changes_only = changes_only

    def initial(self, uuid, name, value):
        if self.changes_only:
            return
        ts = datetime.now().strftime("%H:%M:%S")
        print(f"📍 {ts} {name}: {value}")

    def changed(self, uuid, name, old, new):
        ts = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"⚡ {ts} {name}: {old} → {new}")


class JsonFormatter:
    def __init__(self, changes_only: bool = False):
        self.changes_only = changes_only

    def initial(self, uuid, name, value):
        if self.changes_only:
            return
        print(json.dumps({
            "event": "initial",
            "ts": datetime.now().isoformat(),
            "uuid": uuid,
            "name": name,
            "value": value,
        }))

    def changed(self, uuid, name, old, new):
        print(json.dumps({
            "event": "change",
            "ts": datetime.now().isoformat(),
            "uuid": uuid,
            "name": name,
            "old": old,
            "new": new,
        }))


# ── State key filter wrapper ───────────────────────────────────

class StateKeyFilter:
    """Wraps a formatter and only passes through matching state keys."""

    def __init__(self, formatter, ws: LoxoneWS, state_keys: list):
        self.formatter = formatter
        self.ws = ws
        self.state_keys = [k.lower() for k in state_keys]

    def _matches(self, uuid):
        meta = self.ws.uuid_meta.get(uuid, {})
        sk = meta.get("state_key", "").lower()
        return any(k in sk for k in self.state_keys)

    def initial(self, uuid, name, value):
        if self._matches(uuid):
            self.formatter.initial(uuid, name, value)

    def changed(self, uuid, name, old, new):
        if self._matches(uuid):
            self.formatter.changed(uuid, name, old, new)


# ── Main ───────────────────────────────────────────────────────

async def run(args):
    sys.stdout.reconfigure(line_buffering=True)

    config = load_config()
    host = config["host"]
    user = config["username"]
    passwd = config["password"]

    use_https = bool(config.get("use_https", True))

    # Download/cache structure
    structure_path = download_structure(host, user, passwd, use_https=use_https)

    # Create WebSocket client
    ws = LoxoneWS(host, user, passwd, use_https=use_https)
    ws.load_structure(structure_path)

    # Apply filters
    if args.room:
        for room in args.room:
            ws.watch_room(room)
    if args.control:
        for ctrl in args.control:
            ws.watch_control(ctrl)

    # Setup formatter
    if args.json:
        fmt = JsonFormatter(changes_only=args.changes_only)
    else:
        fmt = HumanFormatter(changes_only=args.changes_only)

    # Wrap with state key filter if needed
    if args.state_key:
        fmt = StateKeyFilter(fmt, ws, args.state_key)

    # Wire callbacks
    ws.on_initial_state = lambda uuid, name, value: fmt.initial(uuid, name, value)
    ws.on_state_change = lambda uuid, name, old, new: fmt.changed(uuid, name, old, new)

    # Summary
    if not args.json:
        filters = []
        if args.room:
            filters.append(f"rooms: {', '.join(args.room)}")
        if args.control:
            filters.append(f"controls: {', '.join(args.control)}")
        if args.state_key:
            filters.append(f"states: {', '.join(args.state_key)}")
        filter_str = f" ({'; '.join(filters)})" if filters else " (all)"
        dur = f" for {args.duration}s" if args.duration else ""
        print(f"👁️ Watching Loxone{filter_str}{dur}")
        if ws._watch_uuids:
            print(f"   Monitoring {len(ws._watch_uuids)} state UUIDs")
        print()

    # Connect and listen
    await ws.connect()
    if not args.json:
        print("🔌 Connected\n")

    try:
        await ws.listen(duration=args.duration)
    except KeyboardInterrupt:
        pass
    finally:
        await ws.disconnect()
        if not args.json:
            print("\n🔌 Done")


def main():
    parser = argparse.ArgumentParser(
        description="Watch real-time Loxone state changes via WebSocket",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --room "Office"                    Watch all Office changes
  %(prog)s --control "Light in Office"        Watch office light only
  %(prog)s --state-key tempActual             All temperature changes
  %(prog)s --room "Office" --changes-only     Only show changes, skip initial
  %(prog)s --room "Office" --json             JSON output for processing
  %(prog)s --duration 60                      Watch for 60 seconds
        """,
    )
    parser.add_argument("--room", action="append", help="Filter by room name (repeatable)")
    parser.add_argument("--control", action="append", help="Filter by control name (repeatable)")
    parser.add_argument("--state-key", action="append", help="Filter by state key (repeatable)")
    parser.add_argument("--duration", type=float, default=0, help="Watch duration in seconds (0=forever)")
    parser.add_argument("--json", action="store_true", help="JSON output (one object per line)")
    parser.add_argument("--changes-only", action="store_true", help="Skip initial state dump")
    args = parser.parse_args()

    asyncio.run(run(args))


if __name__ == "__main__":
    main()
```

### scripts/loxone_ws.py

```python
#!/usr/bin/env python3
"""
Loxone WebSocket Client Library

Real-time state monitoring via WebSocket with classic hash authentication.
Parses binary status updates (value + text states) and delivers them via callbacks.

Usage as library:
    from loxone_ws import LoxoneWS

    async def on_change(uuid, name, old_value, new_value):
        print(f"{name}: {old_value} → {new_value}")

    ws = LoxoneWS("192.168.0.222", "admin", "password")
    ws.on_state_change = on_change
    await ws.connect()
    await ws.listen()
"""

import asyncio
import hashlib
import hmac
import json
import struct
import os
import ssl
from datetime import datetime
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple


class LoxoneWS:
    """WebSocket client for real-time Loxone Miniserver state monitoring."""

    def __init__(self, host: str, username: str, password: str, use_https: bool = True):
        self.host = host
        self.username = username
        self.password = password
        self.use_https = use_https
        scheme = "wss" if use_https else "ws"
        self.ws_url = f"{scheme}://{host}/ws/rfc6455"

        # State cache: uuid → value (float or str)
        self.states: Dict[str, object] = {}

        # UUID metadata: uuid → {"name": ..., "room": ..., "control": ..., "state_key": ...}
        self.uuid_meta: Dict[str, dict] = {}

        # Callbacks
        self.on_state_change: Optional[Callable] = None  # (uuid, name, old, new)
        self.on_initial_state: Optional[Callable] = None  # (uuid, name, value)
        self.on_connected: Optional[Callable] = None      # ()

        # Filter: if set, only these UUIDs trigger callbacks
        self._watch_uuids: Optional[set] = None

        self._ws = None
        self._connected = False

    # ── Structure loading ──────────────────────────────────────────

    def load_structure(self, path: str):
        """Load LoxAPP3.json and build UUID→name mapping for all control states."""
        with open(path) as f:
            data = json.load(f)

        rooms = data.get("rooms", {})
        cats = data.get("cats", {})

        for ctrl_uuid, ctrl in data.get("controls", {}).items():
            room_name = rooms.get(ctrl.get("room"), {}).get("name", "?")
            ctrl_name = ctrl.get("name", "?")
            ctrl_type = ctrl.get("type", "?")

            # Register control's own states
            for state_key, state_uuid in ctrl.get("states", {}).items():
                norm = self._normalize_uuid(state_uuid)
                self.uuid_meta[norm] = {
                    "name": f"{ctrl_name}/{state_key}",
                    "room": room_name,
                    "control": ctrl_name,
                    "control_type": ctrl_type,
                    "state_key": state_key,
                    "control_uuid": ctrl_uuid,
                }

            # Register subControl states
            for sc_uuid, sc in ctrl.get("subControls", {}).items():
                sc_name = sc.get("name", "?")
                for state_key, state_uuid in sc.get("states", {}).items():
                    norm = self._normalize_uuid(state_uuid)
                    self.uuid_meta[norm] = {
                        "name": f"{ctrl_name}/{sc_name}/{state_key}",
                        "room": room_name,
                        "control": ctrl_name,
                        "control_type": ctrl_type,
                        "state_key": state_key,
                        "subcontrol": sc_name,
                        "control_uuid": ctrl_uuid,
                    }

    def watch_room(self, room_name: str):
        """Only report changes for controls in a specific room."""
        if self._watch_uuids is None:
            self._watch_uuids = set()
        for uuid, meta in self.uuid_meta.items():
            if meta["room"].lower() == room_name.lower():
                self._watch_uuids.add(uuid)

    def watch_control(self, control_name: str):
        """Only report changes for a specific control (by name substring)."""
        if self._watch_uuids is None:
            self._watch_uuids = set()
        for uuid, meta in self.uuid_meta.items():
            if control_name.lower() in meta["control"].lower():
                self._watch_uuids.add(uuid)

    def watch_uuids(self, uuids: List[str]):
        """Only report changes for specific UUIDs."""
        if self._watch_uuids is None:
            self._watch_uuids = set()
        for u in uuids:
            self._watch_uuids.add(self._normalize_uuid(u))

    def get_name(self, uuid: str) -> str:
        """Get human-readable name for a UUID."""
        meta = self.uuid_meta.get(uuid)
        if meta:
            return f"{meta['room']}/{meta['name']}"
        return uuid

    # ── Connection & auth ──────────────────────────────────────────

    async def connect(self):
        """Connect and authenticate via classic hash flow."""
        import websockets

        ssl_ctx = None
        if self.use_https:
            ssl_ctx = ssl.create_default_context()

        self._ws = await websockets.connect(
            self.ws_url,
            ping_interval=30,
            ping_timeout=10,
            ssl=ssl_ctx,
        )

        # Step 1: getkey2
        await self._ws.send(f"jdev/sys/getkey2/{self.username}")
        resp = json.loads(await self._recv_text())
        val = resp["LL"]["value"]
        key, salt = val["key"], val["salt"]
        alg = val.get("hashAlg", "SHA1")

        # Step 2: hash credentials
        pw_hash = hashlib.sha1(
            f"{self.password}:{salt}".encode()
        ).hexdigest().upper()
        key_bytes = bytes.fromhex(key)
        h = hashlib.sha256 if alg == "SHA256" else hashlib.sha1
        auth_hash = hmac.new(
            key_bytes, f"{self.username}:{pw_hash}".encode(), h
        ).hexdigest()

        # Step 3: authenticate
        await self._ws.send(f"authenticate/{auth_hash}")
        resp = json.loads(await self._recv_text())
        code = str(resp["LL"].get("Code", resp["LL"].get("code", "")))
        if code != "200":
            raise ConnectionError(f"Auth failed: {resp}")

        # Step 4: enable binary status updates
        await self._ws.send("jdev/sps/enablebinstatusupdate")
        await self._recv_text()

        self._connected = True
        if self.on_connected:
            await self._maybe_await(self.on_connected)

    async def listen(self, duration: float = 0):
        """
        Listen for state updates. Runs until connection closes or duration expires.
        duration=0 means forever.
        """
        import websockets

        start = asyncio.get_event_loop().time()

        while self._connected:
            if duration > 0 and (asyncio.get_event_loop().time() - start) > duration:
                break

            try:
                msg = await asyncio.wait_for(self._ws.recv(), timeout=5.0)
            except asyncio.TimeoutError:
                continue
            except websockets.exceptions.ConnectionClosed:
                self._connected = False
                break

            if not isinstance(msg, bytes):
                continue

            # Binary header (8 bytes): type marker
            if len(msg) == 8 and msg[0] == 0x03:
                msg_type = msg[1]
                try:
                    payload = await asyncio.wait_for(self._ws.recv(), timeout=2.0)
                except:
                    continue
                if not isinstance(payload, bytes):
                    continue

                if msg_type == 2:
                    self._handle_value_states(payload)
                elif msg_type == 3:
                    self._handle_text_states(payload)

        if self._ws:
            await self._ws.close()

    async def disconnect(self):
        """Close WebSocket connection."""
        self._connected = False
        if self._ws:
            await self._ws.close()

    # ── Binary parsing ─────────────────────────────────────────────

    def _handle_value_states(self, data: bytes):
        """Parse type-2 binary: UUID (16B) + double (8B) pairs."""
        offset = 0
        while offset + 24 <= len(data):
            uuid_str = self._uuid_from_bytes(data[offset:offset + 16])
            value = struct.unpack("<d", data[offset + 16:offset + 24])[0]
            offset += 24
            self._process_update(uuid_str, value)

    def _handle_text_states(self, data: bytes):
        """Parse type-3 binary: UUID (16B) + icon_UUID (16B) + len (4B) + text."""
        offset = 0
        while offset + 36 <= len(data):
            uuid_str = self._uuid_from_bytes(data[offset:offset + 16])
            offset += 32  # skip UUID + icon UUID
            text_len = struct.unpack("<I", data[offset:offset + 4])[0]
            offset += 4
            padded = text_len + (4 - text_len % 4) if text_len % 4 else text_len
            if offset + padded > len(data):
                break
            text = data[offset:offset + text_len].decode("utf-8", errors="replace").rstrip("\x00")
            offset += padded
            self._process_update(uuid_str, text)

    def _process_update(self, uuid: str, value):
        """Route a state update to callbacks."""
        if self._watch_uuids and uuid not in self._watch_uuids:
            return

        old = self.states.get(uuid)
        self.states[uuid] = value

        if old is None:
            if self.on_initial_state:
                name = self.get_name(uuid)
                asyncio.ensure_future(self._maybe_await(self.on_initial_state, uuid, name, value))
        elif old != value:
            if self.on_state_change:
                name = self.get_name(uuid)
                asyncio.ensure_future(self._maybe_await(self.on_state_change, uuid, name, old, value))

    # ── Helpers ────────────────────────────────────────────────────

    async def _recv_text(self, timeout: float = 5.0) -> str:
        """Receive next text message, skipping binary frames."""
        while True:
            msg = await asyncio.wait_for(self._ws.recv(), timeout=timeout)
            if isinstance(msg, str):
                return msg

    @staticmethod
    def _uuid_from_bytes(b: bytes) -> str:
        """Convert 16 binary bytes to standard UUID string (LE fields)."""
        d1 = struct.unpack("<I", b[0:4])[0]
        d2 = struct.unpack("<H", b[4:6])[0]
        d3 = struct.unpack("<H", b[6:8])[0]
        return f"{d1:08x}-{d2:04x}-{d3:04x}-{b[8:10].hex()}-{b[10:16].hex()}"

    @staticmethod
    def _normalize_uuid(u: str) -> str:
        """Convert Loxone UUID format (8-4-4-16) to standard (8-4-4-4-12)."""
        parts = u.split("-")
        if len(parts) == 4 and len(parts[3]) == 16:
            return f"{parts[0]}-{parts[1]}-{parts[2]}-{parts[3][:4]}-{parts[3][4:]}"
        return u

    @staticmethod
    async def _maybe_await(fn, *args):
        """Call fn with args; await if coroutine."""
        result = fn(*args)
        if asyncio.iscoroutine(result):
            await result
```

