---
name: tesla-fleet-api
description: Use when integrating with Tesla's official Fleet API to read vehicle/energy device data or issue remote commands (e.g. start HVAC preconditioning, wake vehicle, charge controls). Covers onboarding (developer app registration, regions/base URLs), OAuth token flows (third-party + partner tokens, refresh rotation), required domain/public-key hosting, and using Tesla's official vehicle-command/tesla-http-proxy for signed vehicle commands.
version: 1.5.0
homepage: https://github.com/odrobnik/tesla-fleet-api-skill
metadata:
  openclaw:
    emoji: "🚗"
    requires:
      bins: ["python3", "openssl"]
      env: ["TESLA_CLIENT_ID", "TESLA_CLIENT_SECRET"]
      optionalEnv: ["TESLA_AUDIENCE", "TESLA_REDIRECT_URI", "TESLA_DOMAIN", "TESLA_BASE_URL", "TESLA_CA_CERT", "TESLA_ACCESS_TOKEN", "TESLA_REFRESH_TOKEN", "TESLA_SCOPE"]

---

# Tesla Fleet API

Control Tesla vehicles via the official Fleet API.

## Scripts Overview

| Script | Purpose |
|--------|---------|
| `command.py` | Vehicle commands (climate, charging, locks, etc.) |
| `vehicle_data.py` | Read vehicle data (battery, climate, location, etc.) |
| `vehicles.py` | List vehicles + refresh cache |
| `auth.py` | Authentication and configuration |
| `tesla_oauth_local.py` | OAuth helper with local callback server |
| `start_proxy.sh` | Start the signing proxy (for vehicle commands) |
| `stop_proxy.sh` | Stop the signing proxy |

---

## Setup / Configuration

Setup is documented in **`SETUP.md`**:

- [SETUP.md](SETUP.md)

State directory: `{workspace}/tesla-fleet-api/`
- `config.json` (provider creds + non-token config)
- `auth.json` (tokens)
- `vehicles.json` (cached vehicle list)
- `places.json` (named locations)
- `proxy/` (TLS material for signing proxy)

No `.env` file loading — credentials in `config.json` or environment variables.

---

## command.py - Vehicle Commands

Execute commands on your Tesla. Vehicle is auto-selected if you only have one.

### Usage

```bash
command.py [VEHICLE] <command> [options]
```

- `VEHICLE` - Vehicle name or VIN (optional if single vehicle)
- Commands can be run without specifying vehicle: `command.py honk`
- Or with vehicle name: `command.py flash honk` (vehicle "flash", command "honk")

---

### Climate Control

#### Start/Stop Climate
```bash
command.py climate start
command.py climate stop
command.py flash climate start          # specific vehicle
```

#### Set Temperature
```bash
command.py climate temps <driver_temp> [passenger_temp]
command.py climate temps 21             # both seats 21°C
command.py climate temps 22 20          # driver 22°C, passenger 20°C
```

#### Climate Keeper Mode
```bash
command.py climate keeper <mode>
```
Modes: `off`, `keep`, `dog`, `camp`

---

### Seat Heater

```bash
command.py seat-heater --level <level> [--position <position>]
command.py seat-heater -l <level> [-p <position>]
```

**Levels:**
| Value | Name |
|-------|------|
| 0 | off |
| 1 | low |
| 2 | medium |
| 3 | high |

**Positions:**
| Value | Names |
|-------|-------|
| 0 | `driver`, `front_left`, `fl` |
| 1 | `passenger`, `front_right`, `fr` |
| 2 | `rear_left`, `rl` |
| 3 | `rear_left_back` |
| 4 | `rear_center`, `rc` |
| 5 | `rear_right`, `rr` |
| 6 | `rear_right_back` |
| 7 | `third_left` |
| 8 | `third_right` |

**Examples:**
```bash
command.py seat-heater -l high                    # driver (default)
command.py seat-heater -l medium -p passenger
command.py seat-heater --level low --position rear_left
command.py seat-heater -l 2 -p 4                  # medium, rear center
command.py seat-heater -l off -p driver           # turn off
```

---

### Seat Cooler (Ventilation)

```bash
command.py seat-cooler --level <level> [--position <position>]
command.py seat-cooler -l <level> [-p <position>]
```

Same levels and positions as seat heater.

**Examples:**
```bash
command.py seat-cooler -l medium -p driver
command.py seat-cooler -l high -p passenger
```

---

### Seat Auto Climate

```bash
command.py seat-climate [--position <position>] <mode>
command.py seat-climate [-p <position>] <mode>
```

Modes: `auto`, `on`, `off`

**Examples:**
```bash
command.py seat-climate auto                      # driver auto
command.py seat-climate -p passenger auto
command.py seat-climate -p driver off             # disable auto
```

---

### Steering Wheel Heater

```bash
command.py steering-heater <on|off>
```

**Examples:**
```bash
command.py steering-heater on
command.py steering-heater off
```

---

### Precondition Schedules

Modern API for scheduling departure preconditioning (replaces deprecated `set_scheduled_departure`).

#### Add Schedule
```bash
command.py precondition add --time <HH:MM> [--days <days>] [--id <id>] [--one-time] [--disabled]
command.py precondition add -t <HH:MM> [-d <days>] [--id <id>]
```

**Days options:**
| Value | Description |
|-------|-------------|
| `all` | Every day (default) |
| `weekdays` | Monday through Friday |
| `weekends` | Saturday and Sunday |
| `mon,tue,wed,...` | Specific days (comma-separated) |

Day names: `sun`, `mon`, `tue`, `wed`, `thu`, `fri`, `sat` (or full names)

**Examples:**
```bash
command.py precondition add -t 08:00              # every day at 8am
command.py precondition add -t 08:00 -d weekdays  # Mon-Fri
command.py precondition add -t 07:30 -d mon,wed,fri
command.py precondition add -t 09:00 --one-time   # one-time only
command.py precondition add -t 08:30 --id 123     # modify existing schedule
command.py precondition add -t 08:00 --disabled   # create but disabled
```

#### Remove Schedule
```bash
command.py precondition remove --id <id>
```

**Examples:**
```bash
command.py precondition remove --id 123
command.py precondition remove --id 1
```

---

### Charging Control

#### Start/Stop Charging
```bash
command.py charge start
command.py charge stop
```

#### Set Charge Limit
```bash
command.py charge limit <percent>
```

Percent must be 50-100.

**Examples:**
```bash
command.py charge limit 80
command.py charge limit 90
command.py flash charge limit 70                  # specific vehicle
```

---

### Doors & Security

```bash
command.py lock                   # lock all doors
command.py unlock                 # unlock all doors
command.py honk                   # honk the horn
command.py flash                  # flash the lights
command.py wake                   # wake vehicle from sleep
```

**With vehicle name:**
```bash
command.py flash wake             # wake vehicle named "flash"
command.py flash flash            # flash lights on vehicle "flash"
```

---

## vehicle_data.py - Read Vehicle Data

Fetch vehicle data with human-readable output by default.

### Usage

```bash
vehicle_data.py [VEHICLE] [flags] [--json]
```

- `VEHICLE` - Vehicle name or VIN (optional if single vehicle)
- No flags = all data
- `--json` = raw JSON output

### Flags

| Flag | Long | Data |
|------|------|------|
| `-c` | `--charge` | Battery level, charge limit, charging status |
| `-t` | `--climate` | Interior/exterior temp, HVAC status |
| `-d` | `--drive` | Gear, speed, power, heading |
| `-l` | `--location` | GPS coordinates |
| `-s` | `--state` | Locks, doors, windows, odometer, software |
| `-g` | `--gui` | GUI settings (units, 24h time) |
| | `--config-data` | Vehicle config (model, color, wheels) |

### Examples

```bash
# All data
vehicle_data.py
vehicle_data.py flash

# Specific data
vehicle_data.py -c                        # charge only
vehicle_data.py -c -t                     # charge + climate
vehicle_data.py flash -c -l               # charge + location

# Raw JSON
vehicle_data.py --json
vehicle_data.py -c --json
```

### Sample Output

```
🚗 My Tesla (online)
   VIN: 5YJ... (redacted)

⚡ Charge State
────────────────────────────────────────
  Battery:    [███████████████░░░░░] 78%
  Limit:      80%
  State:      Charging
  Power:      11 kW (16A × 234V × 3φ)
  Added:      37.2 kWh
  Remaining:  10m
  Range:      438 km (272 mi)
  Cable:      IEC

🌡️  Climate State
────────────────────────────────────────
  Inside:     11.9°C
  Outside:    6.0°C
  Set to:     20.5°C
  Climate:    Off
```

---

## auth.py - Authentication

Manage OAuth tokens and configuration.

### Usage

```bash
auth.py <command> [options]
```

### Commands

#### Login (OAuth Flow)
```bash
auth.py login
```
Interactive: generates auth URL, prompts for code, exchanges for tokens.

#### Exchange Code
```bash
auth.py exchange <code>
```
Exchange authorization code for tokens (non-interactive).

#### Refresh Tokens
```bash
auth.py refresh
```
Refresh access token. Note: refresh tokens rotate - the new one is saved automatically.

#### Register Domain
```bash
auth.py register --domain <domain>
```
Register your app domain with Tesla (required for signed commands).

After registration, enroll your virtual key:
```
https://tesla.com/_ak/<domain>
```

#### Show Config
```bash
auth.py config
```
Display current configuration (secrets redacted).

#### Set Config
```bash
auth.py config set [options]
```

Options:
- `--client-id <id>`
- `--client-secret <secret>`
- `--redirect-uri <uri>`
- `--audience <url>`
- `--base-url <url>`
- `--ca-cert <path>`
- `--domain <domain>`

**Examples:**
```bash
# Initial setup
auth.py config set \
  --client-id "abc123" \
  --client-secret "secret" \
  --redirect-uri "http://localhost:18080/callback"

# Configure proxy
auth.py config set \
  --base-url "https://localhost:4443" \
  --ca-cert "/path/to/tls-cert.pem"
```

---

## tesla_fleet.py - List Vehicles

List vehicles with human-readable output.

```bash
python3 scripts/tesla_fleet.py vehicles
python3 scripts/tesla_fleet.py vehicles --json
```

### Sample Output

```
🚗 Name:   My Tesla
🔖 VIN:    5YJ... (redacted)
🟢 Status: Online
👤 Access: Owner
```

---

## Configuration / Proxy / File layout

All setup + configuration is documented in **[SETUP.md](SETUP.md)**.

---

## Regional Base URLs

| Region | Audience URL |
|--------|--------------|
| Europe | `https://fleet-api.prd.eu.vn.cloud.tesla.com` |
| North America | `https://fleet-api.prd.na.vn.cloud.tesla.com` |
| China | `https://fleet-api.prd.cn.vn.cloud.tesla.cn` |

OAuth token endpoint (all regions):
```
https://fleet-auth.prd.vn.cloud.tesla.com/oauth2/v3/token
```

---

## Troubleshooting

### "vehicle unavailable: vehicle is offline or asleep"
Wake the vehicle first:
```bash
command.py wake
```

### "command not signed" / "vehicle rejected"
Ensure the signing proxy is running and configured. See [SETUP.md](SETUP.md) § Proxy Setup.

### Token expired
```bash
auth.py refresh
```

### Multiple vehicles
Specify vehicle by name or VIN:
```bash
command.py flash climate start
command.py 5YJ... honk
```

---

## Complete Command Reference

### command.py

```
climate start|stop
climate temps <driver> [passenger]
climate keeper off|keep|dog|camp

seat-heater -l <level> [-p <position>]
seat-cooler -l <level> [-p <position>]
seat-climate [-p <position>] auto|on|off

steering-heater on|off

precondition add -t <HH:MM> [-d <days>] [--id <id>] [--one-time]
precondition remove --id <id>

charge start|stop
charge limit <percent>

lock
unlock
honk
flash
wake
```

### vehicle_data.py

```
[VEHICLE] [-c] [-t] [-d] [-l] [-s] [-g] [--config-data] [--json]
```

### auth.py

```
login
exchange <code>
refresh
register --domain <domain>
config
config set [--client-id] [--client-secret] [--redirect-uri] [--audience] [--base-url] [--ca-cert] [--domain]
```

## [Additional Markdown]

### SETUP.md

# Tesla Fleet API Skill — Setup Guide

This guide covers **setup + configuration** for the Tesla Fleet API skill.

If you just want the CLI command reference, see `SKILL.md`.

---

## Prerequisites

- Tesla Developer Account + an app created
- A domain you control (for public key hosting + virtual key enrollment)
- `python3`
- `openssl` (for key generation + TLS certs)
- macOS (scripts tested on macOS)
- For proxy setup: `go` (on macOS: `brew install go`) — only needed once to compile the proxy binary

---

## State / Files

All runtime state lives in your workspace:

`{workspace}/tesla-fleet-api/`

Files:
- `config.json` — provider creds (client id/secret), non-token config (audience, base_url, ca_cert, redirect_uri, domain)
- `auth.json` — tokens (access/refresh)
- `vehicles.json` — cached vehicle list
- `places.json` — named locations (`{"home": {"lat": ..., "lon": ...}}`)
- `proxy/` — TLS material for the signing proxy
- `private-key.pem` — your Tesla EC private key (fixed name)

Credentials come from `config.json` or environment variables (`TESLA_CLIENT_ID`, `TESLA_CLIENT_SECRET`). No `.env` file loading.

---

## 1) Create & host your EC keypair

```bash
# Generate P-256 keypair
openssl ecparam -name prime256v1 -genkey -noout -out private-key.pem
openssl ec -in private-key.pem -pubout -out public-key.pem

# Host public key at:
# https://YOUR_DOMAIN/.well-known/appspecific/com.tesla.3p.public-key.pem
```

Store your private key in the workspace with a fixed name:
`{workspace}/tesla-fleet-api/private-key.pem`

---

## 2) Configure provider credentials

```bash
python3 scripts/auth.py config set \
  --client-id "YOUR_CLIENT_ID" \
  --client-secret "YOUR_CLIENT_SECRET" \
  --redirect-uri "http://localhost:18080/callback" \
  --audience "https://fleet-api.prd.eu.vn.cloud.tesla.com"
```

This writes to `{workspace}/tesla-fleet-api/config.json`.

---

## 3) OAuth login (creates auth.json)

Interactive login (manual code paste):

```bash
python3 scripts/auth.py login
```

Automatic login via local callback server:

```bash
python3 scripts/tesla_oauth_local.py --prompt-missing-scopes
```

---

## 4) Register domain + enroll virtual key

```bash
python3 scripts/auth.py register --domain YOUR_DOMAIN.com
```

Then, on your phone (Tesla app installed):

`https://tesla.com/_ak/YOUR_DOMAIN.com`

---

## 5) Proxy Setup (for signed commands only)

> **Note:** The proxy is only needed for **sending signed commands** to the vehicle (climate, locks, charging, honk, etc.). Reading vehicle data (battery, location, temperatures) works without the proxy — those requests go directly to the Tesla Fleet API.

### Install tesla-http-proxy

Requires Go (`brew install go` on macOS).

```bash
# Pin to a specific version for supply-chain safety
go install github.com/teslamotors/vehicle-command/cmd/tesla-http-proxy@v0.4.1
```

This installs `tesla-http-proxy` to `~/go/bin/`.

### Generate TLS certificates

```bash
mkdir -p {workspace}/tesla-fleet-api/proxy
cd {workspace}/tesla-fleet-api/proxy

openssl req -x509 -newkey rsa:4096 \
  -keyout tls-key.pem -out tls-cert.pem \
  -days 365 -nodes -subj "/CN=localhost"

chmod 600 tls-key.pem
```

### Configure scripts to use the proxy

```bash
python3 scripts/auth.py config set \
  --base-url "https://localhost:4443" \
  --ca-cert "proxy/tls-cert.pem"
```

The `ca_cert` path is stored relative to the config directory and resolved at runtime.

### Start / stop the proxy

Use the convenience scripts:

```bash
# Start (uses {workspace}/tesla-fleet-api/private-key.pem)
./scripts/start_proxy.sh

# Stop
./scripts/stop_proxy.sh
```

The proxy runs in the background on `https://localhost:4443`. Logs go to `{workspace}/tesla-fleet-api/proxy/proxy.log`.

---

## 6) Test

```bash
# Data (no proxy needed)
python3 scripts/vehicles.py
python3 scripts/vehicle_data.py -c

# Commands (proxy required)
python3 scripts/command.py honk
```

---

## Places (named lat/lon)

```bash
# list
python3 scripts/command.py places list

# set explicit coords
python3 scripts/command.py places set home --lat 48.10033 --lon 17.04217

# set from current vehicle location
python3 scripts/command.py places set school --here

# use in precondition
python3 scripts/command.py precondition add -t 08:00 -d weekdays --place home
```

---

## Regional Base URLs

| Region | Audience URL |
|--------|--------------|
| Europe | `https://fleet-api.prd.eu.vn.cloud.tesla.com` |
| North America | `https://fleet-api.prd.na.vn.cloud.tesla.com` |
| China | `https://fleet-api.prd.cn.vn.cloud.tesla.cn` |

OAuth token endpoint (all regions):
```
https://fleet-auth.prd.vn.cloud.tesla.com/oauth2/v3/token
```

---

## Troubleshooting

- **Token expired (401):**
  ```bash
  python3 scripts/auth.py refresh
  ```

- **Vehicle asleep / unavailable:**
  ```bash
  python3 scripts/command.py wake
  ```

- **Command not signed / rejected:**
  Ensure the proxy is running and `base_url` + `ca_cert` are configured (step 5).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "tesla-fleet-api",
  "displayName": "Tesla Fleet Api",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1771003588072,
    "commit": "https://github.com/openclaw/skills/commit/23623e6cb7b3de7ef7caa29e878cc41ce7b80b42"
  },
  "history": [
    {
      "version": "1.4.2",
      "publishedAt": 1770920505162,
      "commit": "https://github.com/openclaw/skills/commit/9d9b9bdd35fef88ee307ec8849cf2bac3752774a"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770881528391,
      "commit": "https://github.com/openclaw/skills/commit/cbbab7e695e6f7d12cec297c9a712992bba5f5c3"
    },
    {
      "version": "1.1.7",
      "publishedAt": 1770825419565,
      "commit": "https://github.com/openclaw/skills/commit/33f3ef4241db25c63fd98596bf88575e64477dc6"
    },
    {
      "version": "1.1.3",
      "publishedAt": 1769411374686,
      "commit": "https://github.com/clawdbot/skills/commit/b127b69dccd5475aa5e6e7a4d8322740de3960aa"
    }
  ]
}
```

### scripts/auth.py

```python
#!/usr/bin/env python3
"""Tesla Fleet API authentication and configuration.

State layout (default dir: {workspace}/tesla-fleet-api):
  - config.json   provider creds (client_id, client_secret) + config
  - config.json   non-token configuration
  - auth.json     OAuth tokens

Usage:
  auth.py config
  auth.py config set --audience ... --redirect-uri ...
  auth.py login
  auth.py refresh
  auth.py register --domain example.com
"""

from __future__ import annotations

import argparse
import json
import secrets
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict, Optional

from store import env as _env

import os


def _resolve_ca_cert(path: Optional[str], dir_path: str) -> Optional[str]:
    """Resolve ca_cert: if relative, make it relative to dir_path."""
    if not path:
        return None
    if not os.path.isabs(path):
        return os.path.join(dir_path, path)
    return path
from store import get_auth, get_config, load_env_file, save_auth, save_config, default_dir

FLEET_AUTH_TOKEN_URL = "https://fleet-auth.prd.vn.cloud.tesla.com/oauth2/v3/token"
TESLA_AUTHORIZE_URL = "https://auth.tesla.com/oauth2/v3/authorize"

DEFAULT_AUDIENCE_EU = "https://fleet-api.prd.eu.vn.cloud.tesla.com"
DEFAULT_REDIRECT_URI = "http://localhost:18080/callback"


@dataclass
class TeslaRuntime:
    # Provider creds (prefer env vars, fallback to config.json)
    client_id: Optional[str]
    client_secret: Optional[str]

    # Config
    redirect_uri: str
    audience: str
    base_url: str
    ca_cert: Optional[str]
    domain: Optional[str]

    # Tokens
    access_token: Optional[str]
    refresh_token: Optional[str]


def form_post(url: str, fields: Dict[str, str]) -> Any:
    body = urllib.parse.urlencode(fields).encode("utf-8")
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept": "application/json",
    }
    req = urllib.request.Request(url=url, method="POST", data=body, headers=headers)
    ctx = ssl.create_default_context()

    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace")
        try:
            payload = json.loads(text)
        except json.JSONDecodeError:
            payload = text
        raise RuntimeError(f"HTTP {e.code}: {payload}")


def http_json(method: str, url: str, token: str, json_body: Optional[Dict[str, Any]] = None, ca_cert: Optional[str] = None) -> Any:
    headers = {"Accept": "application/json", "Authorization": f"Bearer {token}"}
    body = None
    if json_body is not None:
        body = json.dumps(json_body).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url=url, method=method, data=body, headers=headers)
    ctx = ssl.create_default_context(cafile=ca_cert) if ca_cert else ssl.create_default_context()

    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {text}")


def load_runtime(dir_path: str, *, args: argparse.Namespace) -> TeslaRuntime:
    load_env_file(dir_path)

    cfg = get_config(dir_path)
    auth = get_auth(dir_path)

    audience = (args.audience or cfg.get("audience") or _env("TESLA_AUDIENCE") or DEFAULT_AUDIENCE_EU).strip()
    redirect_uri = (args.redirect_uri or cfg.get("redirect_uri") or _env("TESLA_REDIRECT_URI") or DEFAULT_REDIRECT_URI).strip()
    base_url = (args.base_url or cfg.get("base_url") or _env("TESLA_BASE_URL") or audience).strip()

    return TeslaRuntime(
        client_id=args.client_id or _env("TESLA_CLIENT_ID") or cfg.get("client_id"),
        client_secret=args.client_secret or _env("TESLA_CLIENT_SECRET") or cfg.get("client_secret"),
        redirect_uri=redirect_uri,
        audience=audience,
        base_url=base_url,
        ca_cert=_resolve_ca_cert(args.ca_cert or cfg.get("ca_cert") or _env("TESLA_CA_CERT"), dir_path),
        domain=args.domain or cfg.get("domain") or _env("TESLA_DOMAIN"),
        access_token=_env("TESLA_ACCESS_TOKEN") or auth.get("access_token"),
        refresh_token=_env("TESLA_REFRESH_TOKEN") or auth.get("refresh_token"),
    )


def cmd_login(rt: TeslaRuntime, dir_path: str) -> int:
    if not rt.client_id:
        print("Missing client_id (set TESLA_CLIENT_ID in environment or config.json)", file=sys.stderr)
        return 1

    scope = "openid offline_access vehicle_device_data vehicle_cmds vehicle_location"
    state = secrets.token_hex(16)

    params = {
        "response_type": "code",
        "client_id": rt.client_id,
        "redirect_uri": rt.redirect_uri,
        "scope": scope,
        "state": state,
        "locale": "en-US",
        "prompt": "login",
    }

    url = TESLA_AUTHORIZE_URL + "?" + urllib.parse.urlencode(params)

    print("Open this URL to authorize:\n")
    print(url)
    print("\nState:", state)
    print()

    code = input("Paste the 'code' from the callback URL: ").strip()
    if not code:
        print("No code provided.", file=sys.stderr)
        return 1

    return cmd_exchange(rt, dir_path, code)


def cmd_exchange(rt: TeslaRuntime, dir_path: str, code: str) -> int:
    if not rt.client_id or not rt.client_secret:
        print("Missing client_id/client_secret (set TESLA_CLIENT_ID and TESLA_CLIENT_SECRET in environment or config.json)", file=sys.stderr)
        return 1

    fields = {
        "grant_type": "authorization_code",
        "client_id": rt.client_id,
        "client_secret": rt.client_secret,
        "code": code,
        "audience": rt.audience,
        "redirect_uri": rt.redirect_uri,
    }

    try:
        payload = form_post(FLEET_AUTH_TOKEN_URL, fields)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    auth = get_auth(dir_path)
    auth["access_token"] = payload.get("access_token")
    auth["refresh_token"] = payload.get("refresh_token")
    save_auth(dir_path, {k: v for k, v in auth.items() if v is not None})

    print("✅ Tokens saved (auth.json)")
    return 0


def cmd_refresh(rt: TeslaRuntime, dir_path: str) -> int:
    if not rt.client_id or not rt.refresh_token:
        print("Missing client_id or refresh_token.", file=sys.stderr)
        return 1

    fields = {
        "grant_type": "refresh_token",
        "client_id": rt.client_id,
        "refresh_token": rt.refresh_token,
    }

    try:
        payload = form_post(FLEET_AUTH_TOKEN_URL, fields)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    auth = get_auth(dir_path)
    auth["access_token"] = payload.get("access_token")
    if payload.get("refresh_token"):
        auth["refresh_token"] = payload.get("refresh_token")
    save_auth(dir_path, {k: v for k, v in auth.items() if v is not None})

    print("✅ Token refreshed")
    return 0


def cmd_register(rt: TeslaRuntime, dir_path: str) -> int:
    if not rt.domain:
        print("Specify --domain or set TESLA_DOMAIN / config.json:domain", file=sys.stderr)
        return 1
    if not rt.client_id or not rt.client_secret:
        print("Missing client_id/client_secret (set in environment or config.json)", file=sys.stderr)
        return 1

    # Partner token via client_credentials
    fields = {
        "grant_type": "client_credentials",
        "client_id": rt.client_id,
        "client_secret": rt.client_secret,
        "audience": rt.audience,
    }

    try:
        token_resp = form_post(FLEET_AUTH_TOKEN_URL, fields)
        partner_token = token_resp.get("access_token")
    except RuntimeError as e:
        print(f"Error getting partner token: {e}", file=sys.stderr)
        return 1

    base = rt.base_url.rstrip("/")
    url = f"{base}/api/1/partner_accounts"

    try:
        _ = http_json("POST", url, partner_token, {"domain": rt.domain}, rt.ca_cert)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    cfg = get_config(dir_path)
    cfg["domain"] = rt.domain
    save_config(dir_path, cfg)

    print(f"✅ Domain registered: {rt.domain}")
    print("Next step: Enroll your key on the vehicle:")
    print(f"  https://tesla.com/_ak/{rt.domain}")
    return 0


def cmd_config_show(rt: TeslaRuntime, dir_path: str) -> int:
    print(f"📁 Config dir: {dir_path}")
    print(f"   - config.json : {dir_path}/config.json")
    print(f"   - auth.json   : {dir_path}/auth.json")
    print()

    print(f"🔑 Client ID:     {'(from env)' if _env('TESLA_CLIENT_ID') else '(not set)'}")
    print(f"🔒 Client Secret: {'(from env)' if _env('TESLA_CLIENT_SECRET') else '(not set)'}")
    print(f"🔗 Redirect URI:  {rt.redirect_uri}")
    print(f"🌍 Audience:      {rt.audience}")
    print(f"🖥️  Base URL:      {rt.base_url}")
    print(f"📜 CA Cert:       {rt.ca_cert or '(not set)'}")
    print(f"🏠 Domain:        {rt.domain or '(not set)'}")
    print()
    print(f"🎫 Access Token:  {'(set)' if rt.access_token else '(not set)'}")
    print(f"🔄 Refresh Token: {'(set)' if rt.refresh_token else '(not set)'}")
    return 0


def cmd_config_set(args: argparse.Namespace, dir_path: str) -> int:
    load_env_file(dir_path)

    cfg = get_config(dir_path)
    changed = []

    for key, val in (
        ("redirect_uri", args.redirect_uri),
        ("audience", args.audience),
        ("base_url", args.base_url),
        ("ca_cert", args.ca_cert),
        ("domain", args.domain),
    ):
        if val is not None:
            cfg[key] = val
            changed.append(key)

    if args.clear:
        for k in args.clear:
            if k in cfg:
                cfg.pop(k, None)
                changed.append(f"clear:{k}")

    if not changed:
        print("No changes specified.", file=sys.stderr)
        return 1

    save_config(dir_path, cfg)
    print("✅ Updated:", ", ".join(changed))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="auth.py", description="Tesla Fleet API auth/config")
    p.add_argument("--dir", default=default_dir(), help="Config directory (default: ~/.openclaw/tesla-fleet-api)")

    # optional runtime overrides
    p.add_argument("--client-id")
    p.add_argument("--client-secret")
    p.add_argument("--redirect-uri")
    p.add_argument("--audience")
    p.add_argument("--base-url")
    p.add_argument("--ca-cert")
    p.add_argument("--domain")

    sp = p.add_subparsers(dest="command", required=True)

    sp.add_parser("login", help="OAuth login flow (interactive)")

    p_ex = sp.add_parser("exchange", help="Exchange auth code for tokens")
    p_ex.add_argument("code", help="Authorization code")

    sp.add_parser("refresh", help="Refresh access token")

    p_reg = sp.add_parser("register", help="Register app domain")
    p_reg.add_argument("--domain")

    p_cfg = sp.add_parser("config", help="Show or set config")
    cfg_sp = p_cfg.add_subparsers(dest="config_action")

    cfg_sp.add_parser("show", help="Show config")

    p_set = cfg_sp.add_parser("set", help="Set config values")
    p_set.add_argument("--redirect-uri")
    p_set.add_argument("--audience")
    p_set.add_argument("--base-url")
    p_set.add_argument("--ca-cert")
    p_set.add_argument("--domain")
    p_set.add_argument("--clear", action="append", help="Remove a key from config.json (repeatable)")

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "config" and args.config_action == "set":
        return cmd_config_set(args, args.dir)

    rt = load_runtime(args.dir, args=args)

    if args.command == "login":
        return cmd_login(rt, args.dir)
    if args.command == "exchange":
        return cmd_exchange(rt, args.dir, args.code)
    if args.command == "refresh":
        return cmd_refresh(rt, args.dir)
    if args.command == "register":
        # domain can come from args --domain for this command, override runtime
        if args.domain:
            rt.domain = args.domain
        return cmd_register(rt, args.dir)
    if args.command == "config":
        return cmd_config_show(rt, args.dir)

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/command.py

```python
#!/usr/bin/env python3
"""Tesla vehicle commands.

Usage:
    command.py climate start
    command.py flash climate stop           # vehicle by name
    command.py charge limit 80
    command.py seat-heater -l high -p driver
    command.py precondition add -t 08:00 -d weekdays
    command.py precondition remove --id 123
"""

from __future__ import annotations

import argparse
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Tuple

from store import (
    default_dir,
    get_auth,
    get_config,
    get_places,
    get_vehicles,
    load_env_file,
    save_places,
    save_vehicles,
)

DEFAULT_DIR = default_dir()
VEHICLE_CACHE_MAX_AGE = 86400  # 24 hours


# ─────────────────────────────────────────────────────────────────────────────
# HTTP helpers
# ─────────────────────────────────────────────────────────────────────────────

def http_json(
    method: str,
    url: str,
    token: str,
    json_body: Optional[Dict[str, Any]] = None,
    ca_cert: Optional[str] = None,
) -> Any:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    }
    
    body = None
    if json_body is not None:
        body = json.dumps(json_body).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url=url, method=method, data=body, headers=headers)

    ctx = None
    if url.startswith("https://"):
        ctx = ssl.create_default_context(cafile=ca_cert) if ca_cert else ssl.create_default_context()

    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace") if hasattr(e, "read") else ""
        try:
            err = json.loads(text)
            raise RuntimeError(f"HTTP {e.code}: {err}")
        except json.JSONDecodeError:
            raise RuntimeError(f"HTTP {e.code}: {text}")


# ─────────────────────────────────────────────────────────────────────────────
# Vehicle resolution (VIN/name/auto-select)
# ─────────────────────────────────────────────────────────────────────────────

def fetch_vehicles(base_url: str, token: str, ca_cert: Optional[str] = None) -> List[Dict[str, Any]]:
    url = f"{base_url.rstrip('/')}/api/1/vehicles"
    data = http_json("GET", url, token, ca_cert=ca_cert)
    return data.get("response", [])


def get_vehicles_cached(
    dir_path: str,
    base_url: str,
    token: str,
    ca_cert: Optional[str] = None,
) -> List[Dict[str, Any]]:
    store = get_vehicles(dir_path)
    cache = store.get("vehicles_cache", store)
    cached_at = cache.get("cached_at", 0)
    vehicles = cache.get("vehicles", [])

    if vehicles and (time.time() - cached_at) < VEHICLE_CACHE_MAX_AGE:
        return vehicles

    vehicles = fetch_vehicles(base_url, token, ca_cert)
    cache = {
        "cached_at": int(time.time()),
        "vehicles": [{"vin": v.get("vin"), "display_name": v.get("display_name")} for v in vehicles],
    }
    save_vehicles(dir_path, cache)
    return cache["vehicles"]


def resolve_vehicle(
    identifier: Optional[str],
    dir_path: str,
    base_url: str,
    token: str,
    ca_cert: Optional[str] = None,
) -> Tuple[str, str]:
    """Resolve vehicle identifier to (vin, display_name)."""
    vehicles = get_vehicles_cached(dir_path, base_url, token, ca_cert)
    
    if not vehicles:
        print("No vehicles found.", file=sys.stderr)
        sys.exit(1)
    
    if not identifier:
        if len(vehicles) == 1:
            v = vehicles[0]
            return v.get("vin"), v.get("display_name", "Tesla")
        print("Multiple vehicles. Specify name or VIN:", file=sys.stderr)
        for v in vehicles:
            print(f"  - {v.get('display_name')} ({v.get('vin')})", file=sys.stderr)
        sys.exit(1)
    
    # VIN (17 alphanumeric)
    if len(identifier) == 17 and identifier.isalnum():
        for v in vehicles:
            if v.get("vin", "").upper() == identifier.upper():
                return v.get("vin"), v.get("display_name", "Tesla")
        return identifier.upper(), "Tesla"
    
    # Name match (case-insensitive)
    id_lower = identifier.lower()
    matches = [v for v in vehicles if (v.get("display_name") or "").lower() == id_lower]
    if len(matches) == 1:
        return matches[0].get("vin"), matches[0].get("display_name")
    
    if not matches:
        print(f"No vehicle matching '{identifier}'.", file=sys.stderr)
        sys.exit(1)
    
    print(f"Multiple vehicles match '{identifier}'.", file=sys.stderr)
    sys.exit(1)


# ─────────────────────────────────────────────────────────────────────────────
# Command execution
# ─────────────────────────────────────────────────────────────────────────────

def api_url(base_url: str, vin: str, path: str) -> str:
    return f"{base_url.rstrip('/')}/api/1/vehicles/{urllib.parse.quote(vin)}/{path}"


def send_command(
    base_url: str,
    token: str,
    vin: str,
    endpoint: str,
    body: Optional[Dict[str, Any]] = None,
    ca_cert: Optional[str] = None,
) -> Dict[str, Any]:
    url = api_url(base_url, vin, f"command/{endpoint}")
    return http_json("POST", url, token, json_body=body or {}, ca_cert=ca_cert)


def format_result(result: Dict[str, Any], action: str, vehicle_name: str) -> str:
    response = result.get("response", {})
    success = response.get("result", False)
    reason = response.get("reason", "")
    
    if success:
        return f"✅ {action} — {vehicle_name}"
    else:
        return f"❌ {action} failed — {reason or 'unknown error'}"


def parse_time(time_str: str) -> int:
    """Parse HH:MM to minutes since midnight."""
    match = re.match(r"^(\d{1,2}):(\d{2})$", time_str)
    if not match:
        raise ValueError(f"Invalid time format: {time_str} (use HH:MM)")
    hours, mins = int(match.group(1)), int(match.group(2))
    if hours > 23 or mins > 59:
        raise ValueError(f"Invalid time: {time_str}")
    return hours * 60 + mins


# ─────────────────────────────────────────────────────────────────────────────
# Command handlers
# ─────────────────────────────────────────────────────────────────────────────

def cmd_climate(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    action = args.climate_action
    
    if action == "start":
        result = send_command(base_url, token, vin, "auto_conditioning_start", ca_cert=ca_cert)
        print(format_result(result, "Climate started", name))
    elif action == "stop":
        result = send_command(base_url, token, vin, "auto_conditioning_stop", ca_cert=ca_cert)
        print(format_result(result, "Climate stopped", name))
    elif action == "temps":
        driver = args.driver_temp
        passenger = args.passenger_temp if args.passenger_temp is not None else driver
        body = {"driver_temp": driver, "passenger_temp": passenger}
        result = send_command(base_url, token, vin, "set_temps", body, ca_cert)
        print(format_result(result, f"Temperature set to {driver}°C", name))
    elif action == "keeper":
        modes = {"off": 0, "keep": 1, "dog": 2, "camp": 3}
        mode = modes.get(args.mode.lower())
        if mode is None:
            print(f"Invalid mode: {args.mode}. Use: off, keep, dog, camp", file=sys.stderr)
            return 1
        result = send_command(base_url, token, vin, "set_climate_keeper_mode", {"climate_keeper_mode": mode}, ca_cert)
        print(format_result(result, f"Climate keeper: {args.mode}", name))
    else:
        print(f"Unknown climate action: {action}", file=sys.stderr)
        return 1
    return 0


def parse_days(days_str: str) -> str:
    """Convert days string to Tesla API format. Returns 'All', 'Weekdays', or 'Thursday,Saturday' etc."""
    days_str = days_str.lower().strip()
    
    if days_str == "all":
        return "All"
    
    if days_str == "weekdays":
        return "Weekdays"
    
    if days_str == "weekends":
        return "Saturday,Sunday"
    
    # Map short names to full capitalized names
    day_map = {
        "sun": "Sunday", "sunday": "Sunday",
        "mon": "Monday", "monday": "Monday",
        "tue": "Tuesday", "tuesday": "Tuesday",
        "wed": "Wednesday", "wednesday": "Wednesday",
        "thu": "Thursday", "thursday": "Thursday",
        "fri": "Friday", "friday": "Friday",
        "sat": "Saturday", "saturday": "Saturday",
    }
    
    days = []
    for part in days_str.split(","):
        part = part.strip().lower()
        if part in day_map:
            days.append(day_map[part])
        else:
            raise ValueError(f"Invalid day: {part}. Use: sun,mon,tue,wed,thu,fri,sat or all/weekdays/weekends")
    
    return ",".join(days)


def get_vehicle_location(base_url: str, token: str, vin: str, ca_cert: Optional[str]) -> Optional[Tuple[float, float]]:
    """Fetch current vehicle location. Returns (lat, lon) or None."""
    url = f"{base_url.rstrip('/')}/api/1/vehicles/{urllib.parse.quote(vin)}/vehicle_data?endpoints=location_data"
    try:
        data = http_json("GET", url, token, ca_cert=ca_cert)
        drive_state = data.get("response", {}).get("drive_state", {})
        lat = drive_state.get("latitude")
        lon = drive_state.get("longitude")
        if lat and lon:
            return (float(lat), float(lon))
    except Exception:
        pass
    return None


def cmd_places_list(dir_path: str) -> int:
    places = get_places(dir_path)
    if not places:
        print("(no places)")
        return 0
    for k in sorted(places.keys()):
        v = places.get(k) or {}
        lat = v.get("lat")
        lon = v.get("lon")
        print(f"{k}: {lat}, {lon}")
    return 0


def cmd_places_set(args, dir_path: str, base_url: str, token: Optional[str], vin: Optional[str], ca_cert: Optional[str]) -> int:
    places = get_places(dir_path)

    lat = args.lat
    lon = args.lon

    if args.here:
        if not token or not vin:
            print("--here requires an authenticated vehicle context (run auth first).", file=sys.stderr)
            return 1
        loc = get_vehicle_location(base_url, token, vin, ca_cert)
        if not loc:
            print("Could not fetch vehicle location. Wake vehicle or provide --lat/--lon.", file=sys.stderr)
            return 1
        lat, lon = loc

    if lat is None or lon is None:
        print("Specify --lat and --lon (or --here).", file=sys.stderr)
        return 1

    places[args.name] = {"lat": float(lat), "lon": float(lon)}
    save_places(dir_path, places)
    print(f"✅ Saved place '{args.name}': {float(lat)}, {float(lon)}")
    return 0


def cmd_places_remove(args, dir_path: str) -> int:
    places = get_places(dir_path)
    if args.name not in places:
        print(f"No such place: {args.name}", file=sys.stderr)
        return 1
    places.pop(args.name, None)
    save_places(dir_path, places)
    print(f"✅ Removed place '{args.name}'")
    return 0


def cmd_precondition_add(args, dir_path: str, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    try:
        minutes = parse_time(args.time)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    
    try:
        days_str = parse_days(args.days)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    
    # Location priority:
    # 1) explicit --lat/--lon
    # 2) --place <name> (from places.json)
    # 3) fetch current vehicle location
    lat = args.lat
    lon = args.lon

    if (not lat or not lon) and getattr(args, "place", None):
        places = get_places(dir_path)
        p = places.get(args.place)
        if not isinstance(p, dict):
            print(
                f"Unknown place '{args.place}'. Add it via: command.py places set {args.place} --lat X --lon Y",
                file=sys.stderr,
            )
            return 1
        lat = p.get("lat")
        lon = p.get("lon")
        print(f"Using place '{args.place}': {lat}, {lon}", file=sys.stderr)

    if not lat or not lon:
        print("Fetching vehicle location...", file=sys.stderr)
        loc = get_vehicle_location(base_url, token, vin, ca_cert)
        if loc:
            lat, lon = loc
            print(f"Using current location: {lat}, {lon}", file=sys.stderr)
        else:
            print("Could not get vehicle location. Use --lat/--lon, set a --place, or wake vehicle first.", file=sys.stderr)
            return 1
    
    body = {
        "days_of_week": days_str,
        "precondition_time": minutes,
        "enabled": not args.disabled,
        "lat": float(lat),
        "lon": float(lon),
    }
    
    if args.id:
        body["id"] = int(args.id)
        action_desc = f"Precondition schedule {args.id} updated"
    else:
        action_desc = f"Precondition schedule added"
    
    if args.one_time:
        body["one_time"] = True
    
    result = send_command(base_url, token, vin, "add_precondition_schedule", body, ca_cert)
    print(format_result(result, f"{action_desc}: {args.time} ({args.days})", name))
    return 0


def cmd_precondition_remove(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    if not args.id:
        print("Specify --id to remove", file=sys.stderr)
        return 1
    
    body = {"id": int(args.id)}
    result = send_command(base_url, token, vin, "remove_precondition_schedule", body, ca_cert)
    print(format_result(result, f"Precondition schedule {args.id} removed", name))
    return 0


def cmd_precondition_list(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    url = f"{base_url.rstrip('/')}/api/1/vehicles/{urllib.parse.quote(vin)}/vehicle_data?endpoints=preconditioning_schedule_data"
    
    try:
        data = http_json("GET", url, token, ca_cert=ca_cert)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    
    sched_data = data.get("response", {}).get("preconditioning_schedule_data", {})
    schedules = sched_data.get("precondition_schedules", [])
    
    if getattr(args, "raw_json", False):
        print(json.dumps(sched_data, indent=2))
        return 0
    
    print(f"🚗 {name} — Precondition Schedules")
    print("─" * 40)
    
    if not schedules:
        print("  (no schedules)")
        return 0
    
    for s in schedules:
        sched_id = s.get("id", "?")
        time_mins = s.get("precondition_time", 0)
        hours, mins = divmod(time_mins, 60)
        time_str = f"{hours:02d}:{mins:02d}"
        
        enabled = "✓" if s.get("enabled") else "✗"
        one_time = "one-time" if s.get("one_time") else "repeating"
        
        days = s.get("days_of_week", 0)
        if days == 127:
            days_str = "all"
        elif days == 62:
            days_str = "weekdays"
        elif days == 65:
            days_str = "weekends"
        else:
            # Decode bitmask
            day_names = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
            days_str = ",".join(day_names[i] for i in range(7) if days & (1 << i))
        
        print(f"  [{enabled}] {time_str} — {days_str} ({one_time})")
        print(f"      ID: {sched_id}")
    
    return 0


SEAT_POSITIONS = {
    "driver": 0, "front_left": 0, "front-left": 0, "fl": 0,
    "passenger": 1, "front_right": 1, "front-right": 1, "fr": 1,
    "rear_left": 2, "rear-left": 2, "rl": 2,
    "rear_left_back": 3, "rear-left-back": 3,
    "rear_center": 4, "rear-center": 4, "rc": 4,
    "rear_right": 5, "rear-right": 5, "rr": 5,
    "rear_right_back": 6, "rear-right-back": 6,
    "third_left": 7, "third-left": 7,
    "third_right": 8, "third-right": 8,
}

HEAT_LEVELS = {"off": 0, "low": 1, "medium": 2, "med": 2, "high": 3}


def parse_seat_position(value: str) -> int:
    """Parse seat position from name or number."""
    if value.isdigit():
        return int(value)
    pos = SEAT_POSITIONS.get(value.lower())
    if pos is None:
        raise ValueError(f"Invalid position: {value}. Use: driver, passenger, rear_left, rear_center, rear_right (or 0-8)")
    return pos


def parse_heat_level(value: str) -> int:
    """Parse heat level from name or number."""
    if value.isdigit():
        level = int(value)
        if 0 <= level <= 3:
            return level
        raise ValueError(f"Invalid level: {value}. Must be 0-3")
    level = HEAT_LEVELS.get(value.lower())
    if level is None:
        raise ValueError(f"Invalid level: {value}. Use: off, low, medium, high (or 0-3)")
    return level


def cmd_seat_heater(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    try:
        position = parse_seat_position(args.position)
        level = parse_heat_level(args.level)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    
    body = {"heater": position, "level": level}
    result = send_command(base_url, token, vin, "remote_seat_heater_request", body, ca_cert)
    pos_name = args.position
    level_name = args.level
    print(format_result(result, f"Seat heater {pos_name}: {level_name}", name))
    return 0


def cmd_seat_cooler(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    try:
        position = parse_seat_position(args.position)
        level = parse_heat_level(args.level)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    
    body = {"seat_position": position, "seat_cooler_level": level}
    result = send_command(base_url, token, vin, "remote_seat_cooler_request", body, ca_cert)
    print(format_result(result, f"Seat cooler {args.position}: {args.level}", name))
    return 0


def cmd_seat_climate(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    try:
        position = parse_seat_position(args.position)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1
    
    auto_on = args.mode.lower() in ("auto", "on", "1", "true")
    body = {"auto_seat_position": position, "auto_climate_on": auto_on}
    result = send_command(base_url, token, vin, "remote_auto_seat_climate_request", body, ca_cert)
    state = "auto" if auto_on else "off"
    print(format_result(result, f"Seat climate {args.position}: {state}", name))
    return 0


def cmd_steering_heater(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    on = args.state.lower() in ("on", "1", "true")
    body = {"on": on}
    result = send_command(base_url, token, vin, "remote_steering_wheel_heater_request", body, ca_cert)
    state = "on" if on else "off"
    print(format_result(result, f"Steering wheel heater {state}", name))
    return 0


def cmd_charge(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    action = args.charge_action
    
    if action == "start":
        result = send_command(base_url, token, vin, "charge_start", ca_cert=ca_cert)
        print(format_result(result, "Charging started", name))
    elif action == "stop":
        result = send_command(base_url, token, vin, "charge_stop", ca_cert=ca_cert)
        print(format_result(result, "Charging stopped", name))
    elif action == "limit":
        percent = args.percent
        if percent < 50 or percent > 100:
            print("Charge limit must be 50-100%", file=sys.stderr)
            return 1
        body = {"percent": percent}
        result = send_command(base_url, token, vin, "set_charge_limit", body, ca_cert)
        print(format_result(result, f"Charge limit set to {percent}%", name))
    else:
        print(f"Unknown charge action: {action}", file=sys.stderr)
        return 1
    return 0


def cmd_simple(args, base_url: str, token: str, vin: str, name: str, ca_cert: Optional[str]) -> int:
    """Handle simple commands: honk, flash, lock, unlock, wake"""
    cmd = args.command
    
    endpoints = {
        "honk": ("honk_horn", "Horn honked"),
        "flash": ("flash_lights", "Lights flashed"),
        "lock": ("door_lock", "Doors locked"),
        "unlock": ("door_unlock", "Doors unlocked"),
    }
    
    if cmd == "wake":
        url = api_url(base_url, vin, "wake_up")
        result = http_json("POST", url, token, json_body={}, ca_cert=ca_cert)
        state = result.get("response", {}).get("state", "unknown")
        print(f"✅ Wake — {name} ({state})")
        return 0
    
    if cmd in endpoints:
        endpoint, action = endpoints[cmd]
        result = send_command(base_url, token, vin, endpoint, ca_cert=ca_cert)
        print(format_result(result, action, name))
        return 0
    
    print(f"Unknown command: {cmd}", file=sys.stderr)
    return 1


# ─────────────────────────────────────────────────────────────────────────────
# Argument parsing
# ─────────────────────────────────────────────────────────────────────────────

KNOWN_COMMANDS = {"climate", "precondition", "places", "seat-heater", "seat-cooler", "seat-climate", "steering-heater", "charge", "honk", "flash", "lock", "unlock", "wake"}


def build_parser(vehicle: Optional[str] = None) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="command.py",
        description="Tesla vehicle commands",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  command.py climate start
  command.py flash climate stop              # vehicle by name
  command.py charge limit 80
  command.py seat-heater -l high             # driver (default)
  command.py seat-heater -l medium -p passenger
  command.py seat-climate -p driver auto
  command.py steering-heater on
  command.py precondition add -t 08:00       # all days
  command.py precondition add -t 08:00 -d weekdays
  command.py precondition add -t 08:00 --id 1  # modify existing
  command.py precondition remove --id 1
"""
    )
    
    parser.add_argument("--dir", default=DEFAULT_DIR, help="Config directory (default: ~/.openclaw/tesla-fleet-api)")
    parser.add_argument("--json", action="store_true", dest="raw_json", help="Output raw JSON")
    parser.set_defaults(vehicle=vehicle)
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # climate start|stop|temps|keeper
    p_climate = subparsers.add_parser("climate", help="Climate control")
    climate_sub = p_climate.add_subparsers(dest="climate_action", required=True)
    climate_sub.add_parser("start", help="Start climate")
    climate_sub.add_parser("stop", help="Stop climate")
    p_temps = climate_sub.add_parser("temps", help="Set temperature")
    p_temps.add_argument("driver_temp", type=float, help="Driver temperature (°C)")
    p_temps.add_argument("passenger_temp", type=float, nargs="?", help="Passenger temp (default: same as driver)")
    p_keeper = climate_sub.add_parser("keeper", help="Climate keeper mode")
    p_keeper.add_argument("mode", choices=["off", "keep", "dog", "camp"], help="Mode")
    
    # precondition add|remove
    p_precond = subparsers.add_parser("precondition", help="Precondition schedules")
    precond_sub = p_precond.add_subparsers(dest="precondition_action", required=True)
    
    p_precond_add = precond_sub.add_parser("add", help="Add or modify precondition schedule")
    p_precond_add.add_argument("--time", "-t", required=True, help="Departure time (HH:MM)")
    p_precond_add.add_argument("--days", "-d", default="all", help="Days: all, weekdays, weekends, or mon,tue,wed...")
    p_precond_add.add_argument("--place", help="Named place from places.json")
    p_precond_add.add_argument("--lat", help="Latitude (optional)")
    p_precond_add.add_argument("--lon", help="Longitude (optional)")
    p_precond_add.add_argument("--id", help="Schedule ID (to modify existing)")
    p_precond_add.add_argument("--one-time", action="store_true", help="One-time schedule")
    p_precond_add.add_argument("--disabled", action="store_true", help="Create disabled schedule")
    
    p_precond_remove = precond_sub.add_parser("remove", help="Remove precondition schedule")
    p_precond_remove.add_argument("--id", required=True, help="Schedule ID to remove")
    
    p_precond_list = precond_sub.add_parser("list", help="List precondition schedules")
    p_precond_list.add_argument("--json", action="store_true", dest="raw_json", help="Output raw JSON")
    
    # places
    p_places = subparsers.add_parser("places", help="Manage named places (lat/lon)")
    places_sub = p_places.add_subparsers(dest="places_action", required=True)

    places_sub.add_parser("list", help="List places")

    p_place_set = places_sub.add_parser("set", help="Set a place")
    p_place_set.add_argument("name", help="Place name")
    p_place_set.add_argument("--lat", help="Latitude")
    p_place_set.add_argument("--lon", help="Longitude")
    p_place_set.add_argument("--here", action="store_true", help="Use current vehicle location")

    p_place_rm = places_sub.add_parser("remove", help="Remove a place")
    p_place_rm.add_argument("name", help="Place name")

    # seat-heater --level X --position Y
    p_seat_heater = subparsers.add_parser("seat-heater", help="Seat heater")
    p_seat_heater.add_argument("-l", "--level", required=True, help="Level: off, low, medium, high (or 0-3)")
    p_seat_heater.add_argument("-p", "--position", default="driver", help="Position: driver, passenger, rear_left, etc. (default: driver)")
    
    # seat-cooler --level X --position Y
    p_seat_cooler = subparsers.add_parser("seat-cooler", help="Seat cooler (ventilation)")
    p_seat_cooler.add_argument("-l", "--level", required=True, help="Level: off, low, medium, high (or 0-3)")
    p_seat_cooler.add_argument("-p", "--position", default="driver", help="Position: driver, passenger, etc. (default: driver)")
    
    # seat-climate --position Y auto|off
    p_seat_climate = subparsers.add_parser("seat-climate", help="Seat auto climate")
    p_seat_climate.add_argument("-p", "--position", default="driver", help="Position (default: driver)")
    p_seat_climate.add_argument("mode", choices=["auto", "on", "off"], help="Auto climate mode")
    
    # steering-heater on|off
    p_steering = subparsers.add_parser("steering-heater", help="Steering wheel heater")
    p_steering.add_argument("state", choices=["on", "off"], help="On or off")
    
    # charge start|stop|limit
    p_charge = subparsers.add_parser("charge", help="Charging control")
    charge_sub = p_charge.add_subparsers(dest="charge_action", required=True)
    charge_sub.add_parser("start", help="Start charging")
    charge_sub.add_parser("stop", help="Stop charging")
    p_limit = charge_sub.add_parser("limit", help="Set charge limit")
    p_limit.add_argument("percent", type=int, help="Charge limit (50-100)")
    
    # Simple commands
    subparsers.add_parser("honk", help="Honk the horn")
    subparsers.add_parser("flash", help="Flash the lights")
    subparsers.add_parser("lock", help="Lock the doors")
    subparsers.add_parser("unlock", help="Unlock the doors")
    subparsers.add_parser("wake", help="Wake the vehicle")
    
    return parser


def main() -> int:
    # Check if first arg is a vehicle name (not a known command)
    # Handle case where vehicle name matches a command (e.g., "flash flash" = vehicle "flash" + command "flash")
    argv = sys.argv[1:]
    vehicle = None
    
    # Skip any leading flags
    idx = 0
    while idx < len(argv) and argv[idx].startswith("-"):
        if argv[idx] in ("--dir",):
            idx += 2  # skip flag and value
        else:
            idx += 1  # skip flag
    
    non_flag_args = argv[idx:]
    
    # If first non-flag arg is not a command, or if it IS a command but the second arg is also a command,
    # then the first is a vehicle name
    if len(non_flag_args) >= 1:
        first = non_flag_args[0]
        second = non_flag_args[1] if len(non_flag_args) > 1 else None
        
        # First is a vehicle if: it's not a command, OR (it could be a command but second is also a command)
        if first not in KNOWN_COMMANDS or (second and second in KNOWN_COMMANDS):
            vehicle = first
            # Remove vehicle from sys.argv
            for i, arg in enumerate(sys.argv):
                if arg == vehicle and i > 0:
                    sys.argv = sys.argv[:i] + sys.argv[i+1:]
                    break
    
    parser = build_parser(vehicle)
    args = parser.parse_args()
    
    # Load state
    dir_path = args.dir
    load_env_file(dir_path)

    cfg = get_config(dir_path)
    auth = get_auth(dir_path)

    token = auth.get("access_token")
    audience = cfg.get("audience") or "https://fleet-api.prd.eu.vn.cloud.tesla.com"
    base_url = cfg.get("base_url") or audience
    ca_cert = cfg.get("ca_cert")
    if ca_cert and not os.path.isabs(ca_cert):
        ca_cert = os.path.join(dir_path, ca_cert)

    # Dispatch command
    cmd = args.command

    # Places commands can be used without auth (unless --here)
    if cmd == "places":
        try:
            if args.places_action == "list":
                return cmd_places_list(dir_path)
            if args.places_action == "remove":
                return cmd_places_remove(args, dir_path)
            if args.places_action == "set":
                vin = None
                if args.here:
                    if not token:
                        print("No access token. Run auth.py to authenticate.", file=sys.stderr)
                        return 1
                    vin, _ = resolve_vehicle(args.vehicle, dir_path, base_url, token, ca_cert)
                return cmd_places_set(args, dir_path, base_url, token, vin, ca_cert)
            print("Unknown places action", file=sys.stderr)
            return 1
        except RuntimeError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    if not token:
        print("No access token. Run auth.py to authenticate.", file=sys.stderr)
        return 1

    # Resolve vehicle for all other commands
    vin, name = resolve_vehicle(args.vehicle, dir_path, base_url, token, ca_cert)
    
    try:
        if cmd == "climate":
            return cmd_climate(args, base_url, token, vin, name, ca_cert)
        elif cmd == "precondition":
            if args.precondition_action == "add":
                return cmd_precondition_add(args, dir_path, base_url, token, vin, name, ca_cert)
            elif args.precondition_action == "remove":
                return cmd_precondition_remove(args, base_url, token, vin, name, ca_cert)
            elif args.precondition_action == "list":
                return cmd_precondition_list(args, base_url, token, vin, name, ca_cert)
        elif cmd == "seat-heater":
            return cmd_seat_heater(args, base_url, token, vin, name, ca_cert)
        elif cmd == "seat-cooler":
            return cmd_seat_cooler(args, base_url, token, vin, name, ca_cert)
        elif cmd == "seat-climate":
            return cmd_seat_climate(args, base_url, token, vin, name, ca_cert)
        elif cmd == "steering-heater":
            return cmd_steering_heater(args, base_url, token, vin, name, ca_cert)
        elif cmd == "charge":
            return cmd_charge(args, base_url, token, vin, name, ca_cert)
        elif cmd in ("honk", "flash", "lock", "unlock", "wake"):
            return cmd_simple(args, base_url, token, vin, name, ca_cert)
        else:
            print(f"Unknown command: {cmd}", file=sys.stderr)
            return 1
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/start_proxy.sh

```shell
#!/usr/bin/env bash
set -e

# Start tesla-http-proxy in background.
# If the binary isn't installed, directs the user to SETUP.md.

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

# --- Resolve workspace ---
WORKSPACE="$(cd "$SCRIPT_DIR" && while [ "$PWD" != "/" ]; do
    [ -d skills ] && echo "$PWD" && break; cd ..; done)"
[ -z "$WORKSPACE" ] && WORKSPACE="$HOME/clawd"

DATA_DIR="${WORKSPACE}/tesla-fleet-api"
PROXY_DIR="${DATA_DIR}/proxy"
GO_BIN="${GOPATH:-$HOME/go}/bin"
PROXY_BIN="${GO_BIN}/tesla-http-proxy"
PID_FILE="${PROXY_DIR}/proxy.pid"
LOG_FILE="${PROXY_DIR}/proxy.log"
PRIVATE_KEY="${DATA_DIR}/private-key.pem"

# --- Check binary exists ---
if [ ! -f "${PROXY_BIN}" ]; then
    echo "Error: tesla-http-proxy not found at ${PROXY_BIN}" >&2
    echo "" >&2
    echo "See the Proxy Setup section in:" >&2
    echo "  ${SKILL_DIR}/SETUP.md" >&2
    exit 1
fi

# --- Check private key exists ---
if [ ! -f "${PRIVATE_KEY}" ]; then
    echo "Error: Tesla private key not found at ${PRIVATE_KEY}" >&2
    echo "" >&2
    echo "Place your EC private key at:" >&2
    echo "  ${PRIVATE_KEY}" >&2
    echo "" >&2
    echo "See SETUP.md for key generation instructions." >&2
    exit 1
fi

# --- Generate TLS certs if missing ---
mkdir -p "${PROXY_DIR}"
if [ ! -f "${PROXY_DIR}/tls-cert.pem" ] || [ ! -f "${PROXY_DIR}/tls-key.pem" ]; then
    echo "Generating self-signed TLS certificate for localhost..."
    openssl req -x509 -newkey rsa:4096 \
        -keyout "${PROXY_DIR}/tls-key.pem" \
        -out "${PROXY_DIR}/tls-cert.pem" \
        -days 365 -nodes -subj "/CN=localhost" > /dev/null 2>&1
    chmod 600 "${PROXY_DIR}/tls-key.pem"
    echo "✓ Generated TLS certificates in ${PROXY_DIR}"
fi

# --- Check if already running ---
if [ -f "${PID_FILE}" ]; then
    OLD_PID=$(cat "${PID_FILE}")
    if ps -p "${OLD_PID}" > /dev/null 2>&1; then
        echo "Proxy is already running (PID: ${OLD_PID})"
        exit 0
    else
        rm -f "${PID_FILE}"
    fi
fi

# --- Start ---
echo "Starting tesla-http-proxy..."

nohup "${PROXY_BIN}" \
    -key-file "${PRIVATE_KEY}" \
    -tls-key "${PROXY_DIR}/tls-key.pem" \
    -cert "${PROXY_DIR}/tls-cert.pem" \
    -host localhost \
    -port 4443 \
    >> "${LOG_FILE}" 2>&1 &

PROXY_PID=$!
echo "${PROXY_PID}" > "${PID_FILE}"

sleep 2
if ps -p "${PROXY_PID}" > /dev/null 2>&1; then
    echo "✓ Proxy started (PID: ${PROXY_PID})"
    echo "  Listening on: https://localhost:4443"
    echo "  Logs: ${LOG_FILE}"
else
    echo "Error: Proxy failed to start. Check logs: ${LOG_FILE}" >&2
    rm -f "${PID_FILE}"
    exit 1
fi
```

### scripts/stop_proxy.sh

```shell
#!/usr/bin/env bash
set -e

# Stop tesla-http-proxy.

# --- Resolve workspace ---
if [ -n "$OPENCLAW_WORKSPACE" ]; then
    WORKSPACE="$OPENCLAW_WORKSPACE"
else
    SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
    WORKSPACE="$(cd "$SCRIPT_DIR" && while [ "$PWD" != "/" ]; do
        [ -d skills ] && echo "$PWD" && break; cd ..; done)"
    [ -z "$WORKSPACE" ] && WORKSPACE="$HOME/clawd"
fi

PID_FILE="${WORKSPACE}/tesla-fleet-api/proxy/proxy.pid"

if [ ! -f "${PID_FILE}" ]; then
    echo "Proxy is not running (no PID file)"
    exit 0
fi

PROXY_PID=$(cat "${PID_FILE}")

if ! ps -p "${PROXY_PID}" > /dev/null 2>&1; then
    echo "Proxy is not running (stale PID file)"
    rm -f "${PID_FILE}"
    exit 0
fi

echo "Stopping tesla-http-proxy (PID: ${PROXY_PID})..."
kill "${PROXY_PID}"

for i in $(seq 1 10); do
    if ! ps -p "${PROXY_PID}" > /dev/null 2>&1; then
        rm -f "${PID_FILE}"
        echo "✓ Proxy stopped"
        exit 0
    fi
    sleep 0.5
done

kill -9 "${PROXY_PID}" 2>/dev/null
rm -f "${PID_FILE}"
echo "✓ Proxy stopped (forced)"
```

### scripts/store.py

```python
#!/usr/bin/env python3
"""Shared storage helpers for the Tesla Fleet API skill.

State lives in the workspace: {workspace}/tesla-fleet-api/

Files:
  - config.json   (configuration + provider creds)
  - auth.json     (OAuth tokens)
  - vehicles.json (cached vehicle list)
  - places.json   (named lat/lon places)

Auth: set TESLA_CLIENT_ID / TESLA_CLIENT_SECRET in the environment,
or put them in config.json (keys: "client_id", "client_secret").

This module is stdlib-only and safe to import from any of the scripts.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, Optional


def _find_workspace_root() -> str:
    """Resolve the OpenClaw workspace root.

    Priority: OPENCLAW_WORKSPACE env → walk up from __file__ looking for
    SOUL.md / AGENTS.md → fallback to ~/.openclaw.
    """
    env_ws = os.environ.get("OPENCLAW_WORKSPACE")
    if env_ws and os.path.isdir(env_ws):
        return env_ws

    # Walk up from CWD
    cwd = os.getcwd()
    d = cwd
    for _ in range(10):
        if os.path.exists(os.path.join(d, "SOUL.md")) or os.path.exists(
            os.path.join(d, "AGENTS.md")
        ):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent

    # Walk up from this script's location (follows symlinks)
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(10):
        if os.path.exists(os.path.join(d, "SOUL.md")) or os.path.exists(
            os.path.join(d, "AGENTS.md")
        ):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent

    return os.path.expanduser("~/.openclaw")


def default_dir() -> str:
    """Default state directory: {workspace}/tesla-fleet-api/.

    Falls back to ~/.openclaw/tesla-fleet-api if workspace detection fails.
    """
    ws = _find_workspace_root()
    return os.path.join(ws, "tesla-fleet-api")


def config_path(dir_path: str) -> str:
    return os.path.join(dir_path, "config.json")


def auth_path(dir_path: str) -> str:
    return os.path.join(dir_path, "auth.json")


def vehicles_path(dir_path: str) -> str:
    return os.path.join(dir_path, "vehicles.json")


def places_path(dir_path: str) -> str:
    return os.path.join(dir_path, "places.json")


def _mkdirp(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def load_env_file(dir_path: str) -> None:
    """Load provider creds from config.json into os.environ.

    Maps config.json keys to environment variables:
      client_id       -> TESLA_CLIENT_ID
      client_secret   -> TESLA_CLIENT_SECRET
      audience        -> TESLA_AUDIENCE

    Existing env vars are NOT overwritten.
    """
    cfg = get_config(dir_path)
    _env_map = {
        "client_id": "TESLA_CLIENT_ID",
        "client_secret": "TESLA_CLIENT_SECRET",
        "audience": "TESLA_AUDIENCE",
    }
    for cfg_key, env_key in _env_map.items():
        val = cfg.get(cfg_key)
        if val and env_key not in os.environ:
            os.environ[env_key] = str(val)


def read_json(path: str) -> Dict[str, Any]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def write_json_private(path: str, obj: Dict[str, Any]) -> None:
    parent = os.path.dirname(path)
    if parent:
        _mkdirp(parent)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write("\n")
    try:
        os.chmod(tmp, 0o600)
    except Exception:
        pass
    os.replace(tmp, path)


def get_config(dir_path: str) -> Dict[str, Any]:
    return read_json(config_path(dir_path))


def save_config(dir_path: str, cfg: Dict[str, Any]) -> None:
    write_json_private(config_path(dir_path), cfg)


def get_auth(dir_path: str) -> Dict[str, Any]:
    return read_json(auth_path(dir_path))


def save_auth(dir_path: str, auth: Dict[str, Any]) -> None:
    write_json_private(auth_path(dir_path), auth)


def get_vehicles(dir_path: str) -> Dict[str, Any]:
    return read_json(vehicles_path(dir_path))


def save_vehicles(dir_path: str, data: Dict[str, Any]) -> None:
    write_json_private(vehicles_path(dir_path), data)


def get_places(dir_path: str) -> Dict[str, Any]:
    return read_json(places_path(dir_path))


def save_places(dir_path: str, data: Dict[str, Any]) -> None:
    write_json_private(places_path(dir_path), data)


def env(name: str) -> Optional[str]:
    v = os.environ.get(name)
    return v if v not in (None, "") else None
```

### scripts/tesla_fleet.py

```python
#!/usr/bin/env python3
"""Legacy compatibility wrapper.

This file used to be the monolithic Tesla Fleet API CLI. The skill has since
been split into focused scripts:

- auth.py            OAuth + config
- vehicles.py        list vehicles + refresh cache
- vehicle_data.py    read vehicle data
- command.py         issue vehicle commands (climate/locks/charging/etc)

This wrapper keeps a few common invocations working, but new usage should call
those scripts directly.
"""

from __future__ import annotations

import argparse
import os
import sys

from store import default_dir

HERE = os.path.dirname(os.path.abspath(__file__))


def _exec(script: str, argv: list[str]) -> None:
    target = os.path.join(HERE, script)
    os.execv(sys.executable, [sys.executable, target, *argv])


def main() -> int:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--dir", default=default_dir())
    ap.add_argument("-h", "--help", action="store_true")
    ap.add_argument("cmd", nargs="?")
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    args = ap.parse_args()

    if args.help or not args.cmd:
        print("Deprecated. Use scripts/auth.py, scripts/vehicles.py, scripts/vehicle_data.py, scripts/command.py")
        print()
        print("Compat commands:")
        print("  vehicles")
        print("  vehicle-data [VEHICLE]")
        print("  wake-up [VEHICLE]")
        print("  climate-start [VEHICLE]")
        print("  climate-stop [VEHICLE]")
        print("  door-lock [VEHICLE]")
        print("  door-unlock [VEHICLE]")
        print("  honk-horn [VEHICLE]")
        print("  flash-lights [VEHICLE]")
        print("  charge-start [VEHICLE]")
        print("  charge-stop [VEHICLE]")
        print()
        print("Notes:")
        print("  VEHICLE can be VIN or display name; omitted if you only have one vehicle.")
        return 0

    cmd = args.cmd
    rest = [r for r in args.rest if r != "--"]

    # Routes
    if cmd == "vehicles":
        _exec("vehicles.py", ["--dir", args.dir, *rest])

    if cmd in ("vehicle-data", "vehicle_data"):
        # vehicle_data.py takes VEHICLE as optional positional
        _exec("vehicle_data.py", ["--dir", args.dir, *rest])

    # Map old hyphenated commands to new command.py verbs
    mapping = {
        "wake-up": ["wake"],
        "climate-start": ["climate", "start"],
        "climate-stop": ["climate", "stop"],
        "door-lock": ["lock"],
        "door-unlock": ["unlock"],
        "honk-horn": ["honk"],
        "flash-lights": ["flash"],
        "charge-start": ["charge", "start"],
        "charge-stop": ["charge", "stop"],
    }

    if cmd in mapping:
        # If first arg doesn't look like an option, treat it as VEHICLE.
        vehicle = None
        remaining = rest
        if remaining and not remaining[0].startswith("-"):
            vehicle = remaining[0]
            remaining = remaining[1:]
        argv = ["--dir", args.dir]
        if vehicle:
            argv.append(vehicle)
        argv.extend(mapping[cmd])
        argv.extend(remaining)
        _exec("command.py", argv)

    print(f"Unknown legacy command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/tesla_oauth_local.py

```python
#!/usr/bin/env python3
"""Tesla Fleet API OAuth helper that runs a local callback server.

Stdlib-only.

State layout (default dir: ~/.openclaw/tesla-fleet-api; legacy: ~/.moltbot/tesla-fleet-api):
  - config.json   provider creds (client_id, client_secret) + config
  - config.json   non-token configuration
  - auth.json     OAuth tokens

Typical flow:
  1) set TESLA_CLIENT_ID / TESLA_CLIENT_SECRET in environment or config.json
  2) run this script; it prints an /authorize URL
  3) approve in browser; Tesla redirects to http://localhost:18080/callback?code=...
  4) the script exchanges the code for tokens and saves them to auth.json

Security:
- Writes auth.json with mode 600.
- Avoid pasting secrets into chat; prefer config.json or environment variables.
"""

from __future__ import annotations

import argparse
import json
import secrets
import ssl
import sys
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, Optional, Tuple

from store import (
    default_dir,

    env as _env,
    get_auth,
    get_config,
    load_env_file,
    save_auth,
    save_config,
)

TESLA_AUTHORIZE_URL = "https://auth.tesla.com/oauth2/v3/authorize"
FLEET_AUTH_TOKEN_URL = "https://fleet-auth.prd.vn.cloud.tesla.com/oauth2/v3/token"

DEFAULT_AUDIENCE_EU = "https://fleet-api.prd.eu.vn.cloud.tesla.com"
DEFAULT_REDIRECT_URI = "http://localhost:18080/callback"


def form_post(url: str, fields: Dict[str, str]) -> Dict[str, Any]:
    body = urllib.parse.urlencode(fields).encode("utf-8")
    req = urllib.request.Request(
        url=url,
        method="POST",
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
        },
    )
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, context=ctx) as resp:
        data = resp.read().decode("utf-8", errors="replace")
        return json.loads(data) if data else {}


def parse_redirect_uri(uri: str) -> Tuple[str, int, str]:
    p = urllib.parse.urlparse(uri)
    if p.scheme not in ("http", "https"):
        raise ValueError("redirect_uri must be http(s)")
    host = p.hostname or "localhost"
    port = p.port
    if port is None:
        port = 443 if p.scheme == "https" else 80
    path = p.path or "/"
    return host, port, path


def build_authorize_url(*, client_id: str, redirect_uri: str, scope: str, state: str, locale: str, prompt_missing_scopes: bool = False) -> str:
    q = {
        "response_type": "code",
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "scope": scope,
        "state": state,
        "locale": locale,
        "prompt": "login",
    }
    if prompt_missing_scopes:
        q["prompt_missing_scopes"] = "true"
    return TESLA_AUTHORIZE_URL + "?" + urllib.parse.urlencode(q)


class _CallbackHandler(BaseHTTPRequestHandler):
    server_version = "tesla-oauth-local/1.0"

    def do_GET(self) -> None:  # noqa: N802
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)

        self.server._last_path = parsed.path  # type: ignore[attr-defined]
        self.server._last_qs = qs  # type: ignore[attr-defined]

        code = (qs.get("code") or [None])[0]
        err = (qs.get("error") or [None])[0]

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()

        if err:
            self.wfile.write(f"OAuth error: {err}\n".encode("utf-8"))
        elif code:
            self.wfile.write(b"OK. You can close this tab.\n")
        else:
            self.wfile.write(b"No code received.\n")

        self.server._done = True  # type: ignore[attr-defined]

    def log_message(self, fmt: str, *args: Any) -> None:
        return


def run_callback_server(host: str, port: int, expect_path: str, timeout_s: int) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    httpd = HTTPServer((host, port), _CallbackHandler)
    httpd._done = False  # type: ignore[attr-defined]
    httpd._last_path = None  # type: ignore[attr-defined]
    httpd._last_qs = None  # type: ignore[attr-defined]

    started = time.time()
    while True:
        httpd.handle_request()
        if getattr(httpd, "_done", False):
            qs = getattr(httpd, "_last_qs", {}) or {}
            path = getattr(httpd, "_last_path", "") or ""
            code = (qs.get("code") or [None])[0]
            state = (qs.get("state") or [None])[0]
            err = (qs.get("error") or [None])[0]
            if expect_path and path != expect_path:
                print(f"Warning: callback path was {path}, expected {expect_path}", file=sys.stderr)
            return code, state, err

        if time.time() - started > timeout_s:
            return None, None, "timeout"


def main() -> int:
    ap = argparse.ArgumentParser(description="Tesla OAuth local callback helper")
    ap.add_argument("--dir", default=default_dir(), help="Config directory (default: ~/.openclaw/tesla-fleet-api)")

    ap.add_argument("--client-id", help="Tesla app client_id")
    ap.add_argument("--client-secret", help="Tesla app client_secret")
    ap.add_argument("--redirect-uri", default=None)
    ap.add_argument("--audience", default=None)
    ap.add_argument("--scope", default=None)
    ap.add_argument("--locale", default="en-US")

    ap.add_argument("--timeout", type=int, default=300, help="Seconds to wait for callback")
    ap.add_argument("--no-exchange", action="store_true", help="Only capture code; do not exchange for tokens")
    ap.add_argument("--prompt-missing-scopes", action="store_true", help="Prompt user to grant any missing scopes")

    args = ap.parse_args()

    load_env_file(args.dir)

    cfg = get_config(args.dir)

    client_id = args.client_id or _env("TESLA_CLIENT_ID") or cfg.get("client_id")
    client_secret = args.client_secret or _env("TESLA_CLIENT_SECRET") or cfg.get("client_secret")

    redirect_uri = args.redirect_uri or cfg.get("redirect_uri") or _env("TESLA_REDIRECT_URI") or DEFAULT_REDIRECT_URI
    audience = args.audience or cfg.get("audience") or _env("TESLA_AUDIENCE") or DEFAULT_AUDIENCE_EU
    scope = args.scope or _env("TESLA_SCOPE") or cfg.get("scope") or "openid offline_access vehicle_device_data vehicle_cmds vehicle_location"

    if not client_id:
        print("Missing client_id (set TESLA_CLIENT_ID in environment/config.json or pass --client-id)", file=sys.stderr)
        return 2
    if not args.no_exchange and not client_secret:
        print("Missing client_secret (set TESLA_CLIENT_SECRET in environment/config.json or pass --client-secret), or use --no-exchange.", file=sys.stderr)
        return 2

    # Persist non-sensitive defaults.
    cfg["redirect_uri"] = redirect_uri
    cfg["audience"] = audience
    cfg["scope"] = scope
    save_config(args.dir, cfg)

    state = secrets.token_hex(16)
    url = build_authorize_url(
        client_id=client_id,
        redirect_uri=redirect_uri,
        scope=scope,
        state=state,
        locale=args.locale,
        prompt_missing_scopes=args.prompt_missing_scopes,
    )

    host, port, path = parse_redirect_uri(redirect_uri)

    print("Open this URL in your browser:")
    print(url)
    print("\nWaiting for redirect on:")
    print(f"  {host}:{port}{path}")

    code, got_state, err = run_callback_server(host, port, path, args.timeout)

    if err and err != "timeout":
        print(f"OAuth error: {err}", file=sys.stderr)
        return 3
    if err == "timeout":
        print("Timed out waiting for callback.", file=sys.stderr)
        return 4
    if not code:
        print("No code received.", file=sys.stderr)
        return 5
    if got_state != state:
        print("State mismatch (possible CSRF / wrong browser session). Aborting.", file=sys.stderr)
        return 6

    print("\nReceived authorization code.")

    if args.no_exchange:
        print(f"code={code}")
        return 0

    payload = form_post(
        FLEET_AUTH_TOKEN_URL,
        {
            "grant_type": "authorization_code",
            "client_id": client_id,
            "client_secret": client_secret,
            "code": code,
            "audience": audience,
            "redirect_uri": redirect_uri,
        },
    )

    auth = get_auth(args.dir)
    auth["access_token"] = payload.get("access_token")
    if payload.get("refresh_token"):
        auth["refresh_token"] = payload.get("refresh_token")
    save_auth(args.dir, {k: v for k, v in auth.items() if v is not None})

    print("✅ Tokens saved (auth.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/vehicle_data.py

```python
#!/usr/bin/env python3
"""Fetch Tesla vehicle data with human-readable output.

Usage:
    vehicle_data.py                  # single vehicle, all data
    vehicle_data.py flash            # by name (case-insensitive)
    vehicle_data.py XP7Y... -c       # by VIN, charge only
    vehicle_data.py -c -l            # charge + location
    vehicle_data.py --json           # raw JSON output
"""

from __future__ import annotations

import argparse
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from store import default_dir, get_auth, get_config, get_vehicles, load_env_file, save_vehicles

DEFAULT_DIR = default_dir()
VEHICLE_CACHE_MAX_AGE = 86400  # 24 hours


def fetch_vehicles(base_url: str, token: str, ca_cert: Optional[str] = None) -> List[Dict[str, Any]]:
    """Fetch vehicle list from API."""
    url = f"{base_url.rstrip('/')}/api/1/vehicles"
    data = http_json("GET", url, token, ca_cert)
    return data.get("response", [])


def get_vehicles_cached(
    dir_path: str,
    base_url: str,
    token: str,
    ca_cert: Optional[str] = None,
    force_refresh: bool = False,
) -> List[Dict[str, Any]]:
    """Get vehicles from cache (vehicles.json) or fetch if stale."""
    store = get_vehicles(dir_path)
    cache = store.get("vehicles_cache", store)
    cached_at = cache.get("cached_at", 0)
    vehicles = cache.get("vehicles", [])

    if not force_refresh and vehicles and (time.time() - cached_at) < VEHICLE_CACHE_MAX_AGE:
        return vehicles

    vehicles = fetch_vehicles(base_url, token, ca_cert)

    cache = {
        "cached_at": int(time.time()),
        "vehicles": [{"vin": v.get("vin"), "display_name": v.get("display_name")} for v in vehicles],
    }
    save_vehicles(dir_path, cache)

    return vehicles


def resolve_vehicle(
    identifier: Optional[str],
    dir_path: str,
    base_url: str,
    token: str,
    ca_cert: Optional[str] = None,
) -> Tuple[str, str]:
    """Resolve vehicle identifier to (vin, display_name).
    
    - If identifier is None and only one vehicle, use it
    - If identifier looks like a VIN (17 chars, alphanumeric), use directly
    - Otherwise, match by display_name (case-insensitive)
    
    Returns (vin, display_name) or exits with error.
    """
    vehicles = get_vehicles_cached(dir_path, base_url, token, ca_cert)
    
    if not vehicles:
        print("No vehicles found on this account.", file=sys.stderr)
        sys.exit(1)
    
    # No identifier provided
    if not identifier:
        if len(vehicles) == 1:
            v = vehicles[0]
            return v.get("vin"), v.get("display_name", "Tesla")
        else:
            print("Multiple vehicles found. Specify VIN or name:", file=sys.stderr)
            for v in vehicles:
                print(f"  - {v.get('display_name', 'Unknown')} ({v.get('vin')})", file=sys.stderr)
            sys.exit(1)
    
    # Check if it looks like a VIN (17 alphanumeric chars)
    if len(identifier) == 17 and identifier.isalnum():
        # Find display_name if cached
        for v in vehicles:
            if v.get("vin", "").upper() == identifier.upper():
                return v.get("vin"), v.get("display_name", "Tesla")
        # Not in cache, use as-is
        return identifier.upper(), "Tesla"
    
    # Match by name (case-insensitive)
    identifier_lower = identifier.lower()
    matches = [v for v in vehicles if (v.get("display_name") or "").lower() == identifier_lower]
    
    if len(matches) == 1:
        v = matches[0]
        return v.get("vin"), v.get("display_name", "Tesla")
    elif len(matches) > 1:
        print(f"Multiple vehicles match '{identifier}':", file=sys.stderr)
        for v in matches:
            print(f"  - {v.get('display_name')} ({v.get('vin')})", file=sys.stderr)
        sys.exit(1)
    else:
        # No match - maybe partial match?
        partial = [v for v in vehicles if identifier_lower in (v.get("display_name") or "").lower()]
        if partial:
            print(f"No exact match for '{identifier}'. Did you mean:", file=sys.stderr)
            for v in partial:
                print(f"  - {v.get('display_name')} ({v.get('vin')})", file=sys.stderr)
        else:
            print(f"No vehicle found matching '{identifier}'.", file=sys.stderr)
            print("Available vehicles:", file=sys.stderr)
            for v in vehicles:
                print(f"  - {v.get('display_name', 'Unknown')} ({v.get('vin')})", file=sys.stderr)
        sys.exit(1)


def http_json(
    method: str,
    url: str,
    token: str,
    ca_cert: Optional[str] = None,
) -> Any:
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    }

    req = urllib.request.Request(url=url, method=method, headers=headers)

    ctx = None
    if url.startswith("https://"):
        if ca_cert:
            ctx = ssl.create_default_context(cafile=ca_cert)
        else:
            ctx = ssl.create_default_context()

    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace") if hasattr(e, "read") else ""
        raise RuntimeError(f"HTTP {e.code}: {text}")


def format_charge_state(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("⚡ Charge State")
    lines.append("─" * 40)
    
    level = data.get("battery_level", "?")
    usable = data.get("usable_battery_level", level)
    limit = data.get("charge_limit_soc", "?")
    state = data.get("charging_state", "Unknown")
    
    # Battery bar
    bar_len = 20
    filled = int((level / 100) * bar_len) if isinstance(level, (int, float)) else 0
    bar = "█" * filled + "░" * (bar_len - filled)
    lines.append(f"  Battery:    [{bar}] {level}%")
    lines.append(f"  Limit:      {limit}%")
    lines.append(f"  State:      {state}")
    
    if state == "Charging":
        power = data.get("charger_power", 0)
        amps = data.get("charger_actual_current", 0)
        volts = data.get("charger_voltage", 0)
        mins = data.get("minutes_to_full_charge", 0)
        added = data.get("charge_energy_added", 0)
        
        # Calculate phases from power (more reliable than API field)
        if amps and volts and power:
            calculated_phases = round((power * 1000) / (amps * volts))
            calculated_phases = max(1, min(3, calculated_phases))  # Clamp to 1-3
        else:
            calculated_phases = data.get("charger_phases", 1)
        
        lines.append(f"  Power:      {power} kW ({amps}A × {volts}V × {calculated_phases}φ)")
        lines.append(f"  Added:      {added:.1f} kWh")
        if mins > 0:
            hrs = mins // 60
            m = mins % 60
            time_str = f"{hrs}h {m}m" if hrs else f"{m}m"
            lines.append(f"  Remaining:  {time_str}")
    
    range_mi = data.get("battery_range", 0)
    range_km = range_mi * 1.60934 if range_mi else 0
    lines.append(f"  Range:      {range_km:.0f} km ({range_mi:.0f} mi)")
    
    cable = data.get("conn_charge_cable", "")
    if cable and cable != "<invalid>":
        lines.append(f"  Cable:      {cable}")
    
    return "\n".join(lines)


def format_climate_state(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("🌡️  Climate State")
    lines.append("─" * 40)
    
    inside = data.get("inside_temp")
    outside = data.get("outside_temp")
    driver_set = data.get("driver_temp_setting")
    is_on = data.get("is_climate_on", False)
    is_precon = data.get("is_preconditioning", False)
    
    if inside is not None:
        lines.append(f"  Inside:     {inside:.1f}°C")
    if outside is not None:
        lines.append(f"  Outside:    {outside:.1f}°C")
    if driver_set is not None:
        lines.append(f"  Set to:     {driver_set:.1f}°C")
    
    status = "On" if is_on else "Off"
    if is_precon:
        status += " (preconditioning)"
    lines.append(f"  Climate:    {status}")
    
    # Seat heaters
    seats = []
    seat_names = ["Driver", "Passenger", "Rear L", "Rear C", "Rear R"]
    for i, name in enumerate(seat_names):
        key = f"seat_heater_{'left' if i == 0 else 'right' if i == 1 else 'rear_left' if i == 2 else 'rear_center' if i == 3 else 'rear_right'}"
        # Try alternate key format
        level = data.get(f"seat_heater_{['left', 'right', 'rear_left', 'rear_center', 'rear_right'][i]}", 
                        data.get(f"seat_heater_{'driver' if i == 0 else 'passenger' if i == 1 else 'rear_left' if i == 2 else 'rear_center' if i == 3 else 'rear_right'}"))
        if level and level > 0:
            seats.append(f"{name}:{level}")
    if seats:
        lines.append(f"  Seat heat:  {', '.join(seats)}")
    
    return "\n".join(lines)


def format_drive_state(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("🚗 Drive State")
    lines.append("─" * 40)
    
    shift = data.get("shift_state") or "P"
    speed = data.get("speed") or 0
    power = data.get("power", 0)
    
    lines.append(f"  Gear:       {shift}")
    if speed:
        speed_kmh = speed * 1.60934
        lines.append(f"  Speed:      {speed_kmh:.0f} km/h ({speed} mph)")
    lines.append(f"  Power:      {power} kW")
    
    heading = data.get("heading")
    if heading is not None:
        directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
        idx = int((heading + 22.5) / 45) % 8
        lines.append(f"  Heading:    {heading}° ({directions[idx]})")
    
    return "\n".join(lines)


def format_location(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("📍 Location")
    lines.append("─" * 40)
    
    lat = data.get("latitude")
    lon = data.get("longitude")
    
    if lat and lon:
        lines.append(f"  Coords:     {lat:.6f}, {lon:.6f}")
    else:
        lines.append("  (no location data)")
    
    return "\n".join(lines)


def format_vehicle_state(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("🔒 Vehicle State")
    lines.append("─" * 40)
    
    locked = data.get("locked", False)
    odometer = data.get("odometer", 0)
    odo_km = odometer * 1.60934
    
    lines.append(f"  Locked:     {'Yes' if locked else 'No'}")
    lines.append(f"  Odometer:   {odo_km:,.0f} km ({odometer:,.0f} mi)")
    
    # Doors
    doors = []
    if data.get("df"): doors.append("Driver front")
    if data.get("pf"): doors.append("Pass front")  
    if data.get("dr"): doors.append("Driver rear")
    if data.get("pr"): doors.append("Pass rear")
    if data.get("ft"): doors.append("Frunk")
    if data.get("rt"): doors.append("Trunk")
    if doors:
        lines.append(f"  Open:       {', '.join(doors)}")
    
    # Windows
    windows = []
    if data.get("fd_window"): windows.append("FD")
    if data.get("fp_window"): windows.append("FP")
    if data.get("rd_window"): windows.append("RD")
    if data.get("rp_window"): windows.append("RP")
    if windows:
        lines.append(f"  Windows:    {', '.join(windows)} open")
    
    sw_ver = data.get("car_version", "")
    if sw_ver:
        lines.append(f"  Software:   {sw_ver.split()[0]}")
    
    return "\n".join(lines)


def format_gui_settings(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("⚙️  GUI Settings")
    lines.append("─" * 40)
    
    lines.append(f"  Distance:   {data.get('gui_distance_units', '?')}")
    lines.append(f"  Temp:       {data.get('gui_temperature_units', '?')}")
    lines.append(f"  Charge:     {data.get('gui_charge_rate_units', '?')}")
    lines.append(f"  Range:      {data.get('gui_range_display', '?')}")
    lines.append(f"  24h time:   {data.get('gui_24_hour_time', '?')}")
    
    return "\n".join(lines)


def format_vehicle_config(data: Dict[str, Any]) -> str:
    lines = []
    lines.append("🚙 Vehicle Config")
    lines.append("─" * 40)
    
    lines.append(f"  Model:      {data.get('car_type', '?')}")
    lines.append(f"  Trim:       {data.get('trim_badging', '?')}")
    lines.append(f"  Color:      {data.get('exterior_color', '?')}")
    lines.append(f"  Wheels:     {data.get('wheel_type', '?')}")
    lines.append(f"  Seats:      {data.get('seat_type', '?')}")
    
    if data.get("has_air_suspension"):
        lines.append("  Suspension: Air")
    
    return "\n".join(lines)


def format_response(response: Dict[str, Any], requested: List[str]) -> str:
    sections = []
    
    # Header with vehicle name
    display_name = response.get("display_name")
    state = response.get("state", "unknown")
    vin = response.get("vin", "")
    sections.append(f"🚗 {display_name} ({state})")
    sections.append(f"   VIN: {vin}")
    sections.append("")
    
    show_all = "all" in requested
    
    # Format each requested endpoint
    if "charge_state" in response and (show_all or "charge_state" in requested):
        sections.append(format_charge_state(response["charge_state"]))
        sections.append("")
    
    if "climate_state" in response and (show_all or "climate_state" in requested):
        sections.append(format_climate_state(response["climate_state"]))
        sections.append("")
    
    if "drive_state" in response and (show_all or "drive_state" in requested):
        sections.append(format_drive_state(response["drive_state"]))
        sections.append("")
    
    # Location is separate from drive_state display
    if "drive_state" in response and (show_all or "location_data" in requested):
        sections.append(format_location(response["drive_state"]))
        sections.append("")
    
    if "vehicle_state" in response and (show_all or "vehicle_state" in requested):
        sections.append(format_vehicle_state(response["vehicle_state"]))
        sections.append("")
    
    if "gui_settings" in response and (show_all or "gui_settings" in requested):
        sections.append(format_gui_settings(response["gui_settings"]))
        sections.append("")
    
    if "vehicle_config" in response and (show_all or "vehicle_config" in requested):
        sections.append(format_vehicle_config(response["vehicle_config"]))
        sections.append("")
    
    return "\n".join(sections).rstrip()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch Tesla vehicle data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                  # single vehicle, all data
  %(prog)s flash            # by name (case-insensitive)
  %(prog)s XP7Y... -c       # by VIN, charge only
  %(prog)s -c -t            # charge + climate
  %(prog)s --json           # raw JSON output
"""
    )
    
    parser.add_argument("vehicle", metavar="VEHICLE", nargs="?", default=None,
                       help="Vehicle VIN or name (optional if only one vehicle)")
    parser.add_argument("--dir", default=DEFAULT_DIR, help="Config directory (default: ~/.openclaw/tesla-fleet-api)")
    parser.add_argument("--json", action="store_true", dest="raw_json", help="Output raw JSON")
    
    # Endpoint flags
    parser.add_argument("-c", "--charge", action="store_true", help="Charge state")
    parser.add_argument("-t", "--climate", action="store_true", help="Climate state")
    parser.add_argument("-d", "--drive", action="store_true", help="Drive state")
    parser.add_argument("-l", "--location", action="store_true", help="Location data")
    parser.add_argument("-s", "--state", action="store_true", dest="vehicle_state", help="Vehicle state (locks, doors, odometer)")
    parser.add_argument("-g", "--gui", action="store_true", help="GUI settings")
    parser.add_argument("--config-data", action="store_true", dest="vehicle_config", help="Vehicle config")
    
    args = parser.parse_args()
    
    # Load state
    dir_path = args.dir
    load_env_file(dir_path)

    cfg = get_config(dir_path)
    auth = get_auth(dir_path)

    token = auth.get("access_token")
    base_url = cfg.get("base_url") or cfg.get("audience") or "https://fleet-api.prd.eu.vn.cloud.tesla.com"
    ca_cert = cfg.get("ca_cert")
    if ca_cert and not os.path.isabs(ca_cert):
        ca_cert = os.path.join(dir_path, ca_cert)

    if not token:
        print("No access token found. Run auth.py to authenticate.", file=sys.stderr)
        return 1

    # Resolve vehicle (by VIN, name, or auto-select if single)
    vin, display_name = resolve_vehicle(args.vehicle, dir_path, base_url, token, ca_cert)
    
    # Build endpoints list
    selected = []
    if args.charge: selected.append("charge_state")
    if args.climate: selected.append("climate_state")
    if args.drive: selected.append("drive_state")
    if args.location: selected.append("location_data")
    if args.vehicle_state: selected.append("vehicle_state")
    if args.gui: selected.append("gui_settings")
    if args.vehicle_config: selected.append("vehicle_config")
    
    # Build URL
    vin_encoded = urllib.parse.quote(vin)
    url = f"{base_url.rstrip('/')}/api/1/vehicles/{vin_encoded}/vehicle_data"
    
    if selected:
        endpoints_param = "%3B".join(selected)  # URL-encoded semicolon
        url += f"?endpoints={endpoints_param}"
        requested = selected
    else:
        # Fetch all endpoints by default (including location_data)
        all_endpoints = ["charge_state", "climate_state", "drive_state", "location_data", 
                        "vehicle_state", "gui_settings", "vehicle_config"]
        endpoints_param = "%3B".join(all_endpoints)
        url += f"?endpoints={endpoints_param}"
        requested = ["all"]
    
    # Fetch data
    try:
        data = http_json("GET", url, token, ca_cert)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    
    response = data.get("response", data)
    
    # Inject display_name if we have it from cache
    if display_name and not response.get("display_name"):
        response["display_name"] = display_name
    
    # Output
    if args.raw_json:
        print(json.dumps(data, indent=2))
    else:
        print(format_response(response, requested))
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/vehicles.py

```python
#!/usr/bin/env python3
"""List Tesla vehicles and refresh local cache.

State layout (default dir: ~/.openclaw/tesla-fleet-api; legacy: ~/.moltbot/tesla-fleet-api):
  - config.json   non-token configuration
  - auth.json     OAuth tokens
  - vehicles.json cached vehicle list

Usage:
  vehicles.py [--dir DIR] [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

from store import default_dir, get_auth, get_config, load_env_file, save_auth, save_vehicles, env as _env

FLEET_AUTH_TOKEN_URL = "https://fleet-auth.prd.vn.cloud.tesla.com/oauth2/v3/token"


def _form_post(url: str, fields: Dict[str, str]) -> Dict[str, Any]:
    body = urllib.parse.urlencode(fields).encode("utf-8")
    req = urllib.request.Request(
        url=url,
        method="POST",
        data=body,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
        },
    )
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, context=ctx) as resp:
        data = resp.read().decode("utf-8", errors="replace")
        return json.loads(data) if data else {}


def _refresh_access_token(dir_path: str) -> bool:
    auth = get_auth(dir_path)
    refresh_token = auth.get("refresh_token")
    client_id = _env("TESLA_CLIENT_ID")
    if not client_id or not refresh_token:
        return False

    payload = _form_post(
        FLEET_AUTH_TOKEN_URL,
        {
            "grant_type": "refresh_token",
            "client_id": client_id,
            "refresh_token": refresh_token,
        },
    )

    if payload.get("access_token"):
        auth["access_token"] = payload.get("access_token")
    if payload.get("refresh_token"):
        auth["refresh_token"] = payload.get("refresh_token")
    save_auth(dir_path, {k: v for k, v in auth.items() if v is not None})
    return True


def http_json(method: str, url: str, token: str, ca_cert: Optional[str] = None) -> Any:
    headers = {"Accept": "application/json", "Authorization": f"Bearer {token}"}
    req = urllib.request.Request(url=url, method=method, headers=headers)

    ctx = ssl.create_default_context(cafile=ca_cert) if ca_cert else ssl.create_default_context()

    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace") if hasattr(e, "read") else ""
        raise RuntimeError(f"HTTP {e.code}: {text}")


def main() -> int:
    ap = argparse.ArgumentParser(description="List Tesla vehicles")
    ap.add_argument("--dir", default=default_dir(), help="Config directory (default: ~/.openclaw/tesla-fleet-api)")
    ap.add_argument("--json", action="store_true", dest="raw_json", help="Output raw JSON")
    args = ap.parse_args()

    load_env_file(args.dir)

    cfg = get_config(args.dir)
    auth = get_auth(args.dir)

    token = auth.get("access_token")
    if not token:
        print("No access token. Run auth.py to authenticate.", file=sys.stderr)
        return 1

    base_url = (cfg.get("base_url") or cfg.get("audience") or "https://fleet-api.prd.eu.vn.cloud.tesla.com").rstrip("/")
    ca_cert = cfg.get("ca_cert")
    if ca_cert and not os.path.isabs(ca_cert):
        ca_cert = os.path.join(args.dir, ca_cert)

    try:
        data = http_json("GET", f"{base_url}/api/1/vehicles", token, ca_cert=ca_cert)
    except RuntimeError as e:
        # common case: token expired
        if "401" in str(e) and _refresh_access_token(args.dir):
            auth = get_auth(args.dir)
            token = auth.get("access_token")
            data = http_json("GET", f"{base_url}/api/1/vehicles", token, ca_cert=ca_cert)
        else:
            raise

    if args.raw_json:
        print(json.dumps(data, indent=2))
    else:
        vehicles = data.get("response", [])
        if not vehicles:
            print("(no vehicles)")
        else:
            for v in vehicles:
                name = v.get("display_name") or "Tesla"
                vin = v.get("vin") or "?"
                state = v.get("state") or "unknown"
                print(f"{name} ({vin}) — {state}")

    # refresh cache
    cache = {
        "cached_at": int(time.time()),
        "vehicles": [{"vin": v.get("vin"), "display_name": v.get("display_name")} for v in data.get("response", [])],
    }
    save_vehicles(args.dir, cache)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

