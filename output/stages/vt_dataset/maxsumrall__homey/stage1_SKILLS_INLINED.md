---
name: homey
description: Control Athom Homey smart home devices via local (LAN/VPN) or cloud APIs. List/control devices, trigger flows, query zones. Works with Homey Pro, Cloud, and Bridge.
metadata: {"clawdbot":{"requires":{"bins":["homeycli"]},"install":[{"id":"homey-npm","kind":"node","package":".","bins":["homeycli"],"label":"Install Homey CLI"}]}}
---

# Homey Smart Home Control

Control Athom Homey devices via local (LAN/VPN) or cloud APIs using token authentication.

## Setup

Requires Node.js >= 18.

1. **Decide local vs cloud**

   - **Local (LAN/VPN):** use a local API key from the Homey Web App + Homey IP address
   - **Cloud (remote/headless):** use a cloud token from Developer Tools

2. **Configure**

   **Local (recommended when the agent runs on your home network):**

   ```bash
   homeycli auth discover-local --save --pick 1
   echo "<LOCAL_API_KEY>" | homeycli auth set-local --stdin
   # or interactive (hidden input): homeycli auth set-local --prompt
   ```

   **Cloud (recommended for VPS/headless hosting):**

   ```bash
   echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin
   # or interactive (hidden input): homeycli auth set-token --prompt
   ```

   Check status:

   ```bash
   homeycli auth status
   ```

3. **Test connection**

   ```bash
   homeycli status
   ```

## Commands

### Snapshot (recommended for agents)
```bash
homeycli snapshot --json
homeycli snapshot --json --include-flows
```

### List Devices
```bash
homeycli devices              # Pretty table output
homeycli devices --json       # JSON output for AI parsing (includes latest values)

# Filter by name (returns multiple matches)
homeycli devices --match "kitchen" --json
```

### Control Devices
Turn devices on/off:
```bash
homeycli device "Living Room Light" on
homeycli device "Bedroom Lamp" off
```

Set specific capabilities:
```bash
homeycli device "Dimmer" set dim 0.5                    # 50% brightness
homeycli device "Thermostat" set target_temperature 21  # Set temperature
homeycli device "RGB Light" set light_hue 0.5           # Hue (0-1)
homeycli device "Lock" set locked true                  # Lock device
```

Get capability values:
```bash
homeycli device "Thermostat" get measure_temperature
homeycli device "Motion Sensor" get alarm_motion

# Get all values for a device (multi-sensors)
homeycli device "Living Room Air" values
homeycli device "Living Room Air" get
```

### Flows (Automations)
```bash
homeycli flows                        # List all flows
homeycli flows --json                 # JSON output
homeycli flows --match "good" --json  # Filter flows by name
homeycli flow trigger "Good Night"    # Trigger by name
homeycli flow trigger <flow-id>       # Trigger by ID
```

### Zones (Rooms)
```bash
homeycli zones           # List all zones/rooms
homeycli zones --json    # JSON output
```

### Status
```bash
homeycli status    # Show Homey connection info
```

## Common Capabilities

| Capability | Type | Description | Example |
|------------|------|-------------|---------|
| `onoff` | boolean | Power on/off | `true`, `false` |
| `dim` | number | Brightness (0-1) | `0.5` (50%) |
| `light_hue` | number | Color hue (0-1) | `0.33` (green) |
| `light_saturation` | number | Color saturation (0-1) | `1.0` (full) |
| `light_temperature` | number | Color temp (0-1) | `0.5` (neutral) |
| `target_temperature` | number | Thermostat target (°C) | `21` |
| `measure_temperature` | number | Current temp (read-only) | - |
| `locked` | boolean | Lock state | `true`, `false` |
| `alarm_motion` | boolean | Motion detected (read-only) | - |
| `alarm_contact` | boolean | Contact sensor (read-only) | - |
| `volume_set` | number | Volume (0-1) | `0.5` |

Use `homeycli devices` to see what capabilities each device supports.

## Fuzzy Matching

Device and flow names support fuzzy matching:
- **Exact match:** "Living Room Light" → finds "Living Room Light"
- **Substring:** "living light" → finds "Living Room Light"  
- **Levenshtein distance:** "livng light" → finds "Living Room Light" (typo-tolerant)

## JSON Mode

Add `--json` to any command for machine-readable output:
```bash
homeycli devices --json | jq '.[] | select(.class == "light")'
homeycli status --json
```

## Examples

**Morning routine:**
```bash
homeycli device "Bedroom Light" on
homeycli device "Bedroom Light" set dim 0.3
homeycli device "Thermostat" set target_temperature 20
```

**Check temperature:**
```bash
homeycli device "Living Room" get measure_temperature
```

**Trigger scene:**
```bash
homeycli flow trigger "Movie Time"
```

**List all lights:**
```bash
homeycli devices --json | jq '.[] | select(.class == "light") | .name'
```

## Troubleshooting

**"No auth configured"**

Local (LAN/VPN):
- Save local config: `echo "<LOCAL_API_KEY>" | homeycli auth set-local --address http://<homey-ip> --stdin`

Cloud (remote/headless):
- Save cloud token: `echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin`
- Cloud tokens can be created in Homey Developer Tools: https://tools.developer.homey.app/api/clients

**"Device not found" / ambiguous match**
- List devices with `homeycli devices --json` (or `homeycli devices --match <query> --json`) to find the right `id`
- If a query matches more than one device, the CLI returns candidate IDs and asks you to specify the device by ID

**"Capability not supported"**
- Check available capabilities: `homeycli devices` shows what each device supports
- Common issue: trying to turn on a sensor (use `get` instead of `set`)

## API Reference

The CLI uses the official `homey-api` npm package (v3.15.0).

**Auth/connection modes:**

- **Local mode:** `HomeyAPI.createLocalAPI({ address, token })` using the Homey Web App local API key.
- **Cloud mode:** `AthomCloudAPI` using a cloud bearer token (PAT) to create a session and access devices/flows/zones.


## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 1.1.2

- Add `homeycli` wrapper entrypoint to reduce "permission denied" issues and automatically install npm deps if missing.
- Add `homeycli device <name> capabilities` to list settable capabilities.
- Local onboarding smoothing: `auth set-local` attempts mDNS discovery if address is missing.

## 1.1.1

- Auth hardening: reject wrong token types early (local triple-part key vs cloud token) and validate token characters to avoid invalid HTTP header errors.

## 1.1.0

- Add **local + cloud** connection modes with `HOMEY_MODE=auto|local|cloud`.
- Add local onboarding:
  - `homeycli auth discover-local` (mDNS)
  - `homeycli auth discover-local --save --pick <n>` / `--homey-id <id>`
  - `homeycli auth set-local` (stores local API key)
- Improve cloud/headless setup (`auth set-token --stdin/--prompt`) and clearer `auth status` output.
- Refactor name/id resolution to be deterministic and shared across devices/flows.
- Docs: updated setup instructions + stable JSON output contract (`docs/output.md`).

## 1.0.1

- LLM-friendly output improvements: IDs always included, multi-sensor friendly `values` map.
- Added `snapshot` command (status + zones + devices; optional flows).
- Added `--match` filtering for `devices` and `flows`.
- Added `auth set-token` and `auth status` helper commands.
- Improved ambiguous name handling (returns candidates, asks for ID).

### EXAMPLES.md

# Homey CLI Examples

Real-world usage examples for `homeycli`.

## Setup

Pick **local** (LAN/VPN) or **cloud** (remote/headless).

```bash
# Local mode (LAN/VPN)
homeycli auth discover-local --json
homeycli auth discover-local --save --pick 1

echo "LOCAL_API_KEY" | homeycli auth set-local --stdin
# or interactive (hidden input): homeycli auth set-local --prompt

# Cloud mode (remote/headless)
echo "CLOUD_TOKEN" | homeycli auth set-token --stdin
# or interactive (hidden input): homeycli auth set-token --prompt

# Check what will be used
homeycli auth status

# Test connection
homeycli status
```

## Basic Commands

### Check Status
```bash
homeycli status
```

Output:
```
🏠 Homey Status:

  Name: Home
  Connection: local (http://192.168.1.50)
  Platform: local 2
  Hostname: homey-abc123
  Homey ID: 5f9a1234567890abcdef
  Status: ✓ Connected
```

### List All Devices
```bash
homeycli devices
```

### List Devices (JSON)
```bash
homeycli devices --json | jq '.[] | select(.class == "light")'
```

## Controlling Lights

### Basic On/Off
```bash
# Turn on
homeycli device "Living Room Light" on

# Turn off
homeycli device "Bedroom Lamp" off
```

### Dimming
```bash
# 50% brightness
homeycli device "Kitchen Light" set dim 0.5

# 100% brightness
homeycli device "Kitchen Light" set dim 1.0

# 10% brightness (night mode)
homeycli device "Bedroom Light" set dim 0.1
```

### Color Control
```bash
# Set hue (0-1 scale)
homeycli device "RGB Strip" set light_hue 0.0    # Red
homeycli device "RGB Strip" set light_hue 0.33   # Green
homeycli device "RGB Strip" set light_hue 0.66   # Blue

# Set saturation
homeycli device "RGB Strip" set light_saturation 1.0   # Full color
homeycli device "RGB Strip" set light_saturation 0.5   # Pastel

# Set temperature (warm to cool)
homeycli device "White Light" set light_temperature 0.0   # Warm
homeycli device "White Light" set light_temperature 1.0   # Cool
```

## Climate Control

### Thermostat
```bash
# Set target temperature (Celsius)
homeycli device "Living Room Thermostat" set target_temperature 21

# Get current temperature
homeycli device "Living Room Thermostat" get measure_temperature

# Check heating status
homeycli device "Living Room Thermostat" get thermostat_state
```

## Media Control

### Volume
```bash
# Set volume (0-1 scale)
homeycli device "Sonos Living Room" set volume_set 0.5

# Mute
homeycli device "Sonos Living Room" set volume_mute true

# Unmute
homeycli device "Sonos Living Room" set volume_mute false
```

## Security

### Locks
```bash
# Lock
homeycli device "Front Door" set locked true

# Unlock
homeycli device "Front Door" set locked false

# Check status
homeycli device "Front Door" get locked
```

### Sensors
```bash
# Check motion
homeycli device "Hallway Motion" get alarm_motion

# Check door/window contact
homeycli device "Front Door Sensor" get alarm_contact

# Check battery level
homeycli device "Motion Sensor" get measure_battery
```

## Flows (Automations)

### List Flows
```bash
homeycli flows
```

### Trigger Flows
```bash
# By name
homeycli flow trigger "Good Morning"
homeycli flow trigger "Good Night"
homeycli flow trigger "Movie Time"

# By ID (if you know it)
homeycli flow trigger "5f9a1234567890abcdef"
```

## Zones

### List All Zones
```bash
homeycli zones
```

## Complex Workflows

### Morning Routine
```bash
#!/bin/bash
# Turn on bedroom light at low brightness
homeycli device "Bedroom Light" on
homeycli device "Bedroom Light" set dim 0.2

# Set comfortable temperature
homeycli device "Bedroom Thermostat" set target_temperature 20

# Trigger morning flow
homeycli flow trigger "Good Morning"
```

### Movie Mode
```bash
#!/bin/bash
# Dim living room lights
homeycli device "Living Room Main" set dim 0.1
homeycli device "TV Backlight" on
homeycli device "TV Backlight" set dim 0.3

# Or just trigger a flow
homeycli flow trigger "Movie Time"
```

### Night Routine
```bash
#!/bin/bash
# Turn off all main lights
homeycli device "Living Room" off
homeycli device "Kitchen" off
homeycli device "Hallway" off

# Night light in bedroom
homeycli device "Bedroom Light" on
homeycli device "Bedroom Light" set dim 0.05

# Lock doors
homeycli device "Front Door" set locked true

# Trigger night flow
homeycli flow trigger "Good Night"
```

### Check All Sensors
```bash
#!/bin/bash
# Get all sensor readings as JSON
homeycli devices --json | jq '.[] | select(.class == "sensor") | {
  name: .name,
  temperature: .capabilitiesObj.measure_temperature.value,
  humidity: .capabilitiesObj.measure_humidity.value,
  battery: .capabilitiesObj.measure_battery.value
}'
```

## Integration with AI (Clawdbot)

When using with Clawdbot, the AI can:

```bash
# Natural language → command translation
User: "Turn on the living room lights"
Clawd: homeycli device "Living Room" on

User: "Set bedroom temperature to 21"
Clawd: homeycli device "Bedroom Thermostat" set target_temperature 21

User: "Dim the kitchen lights to 50%"
Clawd: homeycli device "Kitchen" set dim 0.5

User: "What's the temperature in the living room?"
Clawd: homeycli device "Living Room Sensor" get measure_temperature
```

## Fuzzy Matching Examples

The CLI is forgiving with device names:

```bash
# All of these work for "Living Room - Main Light":
homeycli device "Living Room - Main Light" on     # Exact match
homeycli device "Living Room Main Light" on       # Close match
homeycli device "living room light" on            # Case insensitive
homeycli device "living light" on                 # Substring match
homeycli device "livng light" on                  # Typo tolerance
```

## JSON Processing

### Extract Specific Info
```bash
# All lights that are on
homeycli devices --json | jq '.[] | select(.class == "light" and .capabilitiesObj.onoff.value == true)'

# All devices in "Living Room" zone
homeycli devices --json | jq '.[] | select(.zone == "Living Room")'

# All sensors with low battery
homeycli devices --json | jq '.[] | select(.capabilitiesObj.measure_battery.value < 20)'

# Temperature readings
homeycli devices --json | jq '.[] | select(.capabilitiesObj.measure_temperature) | {name, temp: .capabilitiesObj.measure_temperature.value}'
```

## Error Handling

### Device Not Found
```bash
# If device doesn't exist, you'll see suggestions
homeycli device "Living Ight" on
# Error: Device not found: Living Ight
# Did you mean: Living Room - Main Light?
```

### Invalid Capability
```bash
homeycli device "Motion Sensor" set onoff true
# Error: Device "Motion Sensor" does not support capability: onoff
# Available: alarm_motion, measure_battery, measure_temperature
```

## Tips

1. **Use `--json` for scripting** - Parse output with `jq`, `grep`, etc.
2. **Fuzzy matching** - Don't worry about exact device names
3. **Check capabilities first** - Use `homeycli devices` to see what each device supports
4. **Group commands in flows** - Complex automations are easier as Homey flows

## Getting Help

```bash
homeycli --help                  # General help
homeycli device --help           # Device command help
homeycli flow --help             # Flow command help
```

## Troubleshooting

**No auth configured:**
```bash
# Shows mode + whether local/cloud credentials are present (never prints full tokens)
homeycli auth status
```

**Connection timeout:**
```bash
# Check Homey is online
homeycli status

homeycli status
```

**API rate limits:**
- Cloud mode may be rate-limited by Athom/Homey
- If you hit limits, wait a minute and retry
- Batch operations when possible

### README.md

# homeycli

Docs: https://maxsumrall.github.io/homeycli/

Agent integration contract (stable JSON fields/errors): `docs/output.md`

Control Athom Homey smart home devices from the command line via local (LAN/VPN) or cloud APIs.

## Features

- ✅ List and control all Homey devices
- ✅ Trigger flows (automations)
- ✅ Query zones/rooms
- ✅ Fuzzy name matching (typo-tolerant)
- ✅ JSON output for AI/script parsing
- ✅ Pretty terminal tables

## Quick Start

### 1. Install Dependencies

Requires Node.js >= 18.

```bash
cd path/to/homeycli
npm install
```

### 2. Choose connection mode

This CLI supports **local** and **cloud** connections.

#### Local mode (LAN/VPN)

Use this when the machine running `homeycli` can reach your Homey on the local network (or via VPN).

1. In the **Homey Web App**, generate a **local API key**.
2. Find your Homey local address (e.g. `http://192.168.1.50`).

#### Cloud mode (remote/headless)

Use this when you run the agent on a VPS / outside your home network.

- Create a cloud token in Homey Developer Tools:
  https://tools.developer.homey.app/api/clients

Important:
- The **colon-separated triple-part key** from the Homey Web App is a **local** API key.
  It will not work as a cloud token.

(Advanced: you can also set up an OAuth client + flow in Developer Tools; the CLI currently supports token-based auth best.)

### 3. Configure

Default is `HOMEY_MODE=auto`:
- if a local address is configured, it uses **local**
- otherwise it uses **cloud**

#### Configure local

```bash
# 1) discover local address (mDNS, best effort)
homeycli auth discover-local --json
homeycli auth discover-local --save --pick 1

# 2) save local API key (address is reused if already stored)
echo "LOCAL_API_KEY" | homeycli auth set-local --stdin
# or interactive (hidden input): homeycli auth set-local --prompt

# (or set address explicitly)
echo "LOCAL_API_KEY" | homeycli auth set-local --address http://<homey-ip> --stdin
```

#### Configure cloud

```bash
echo "CLOUD_TOKEN" | homeycli auth set-token --stdin
# or interactive (hidden input): homeycli auth set-token --prompt
```

#### Force a mode (optional)

```bash
homeycli auth set-mode auto
homeycli auth set-mode local
homeycli auth set-mode cloud
```

#### Env vars (override config)

```bash
export HOMEY_MODE=auto|local|cloud
export HOMEY_ADDRESS="http://192.168.1.50"      # local
export HOMEY_LOCAL_TOKEN="..."                  # local
export HOMEY_TOKEN="..."                        # cloud
```

Manual config file (not recommended; use `homeycli auth ...` instead):

```bash
mkdir -p ~/.homey
cat > ~/.homey/config.json <<'JSON'
{
  "mode": "auto",
  "local": { "address": "http://192.168.1.50", "token": "LOCAL_API_KEY" },
  "cloud": { "token": "CLOUD_TOKEN" }
}
JSON
```

Legacy config is still supported for cloud token only:

```json
{ "token": "CLOUD_TOKEN" }
```

### 4. Test

```bash
./bin/homeycli.js status
```

Or install globally:
```bash
npm link
homeycli status
```

## Usage Examples

### Snapshot (recommended for agents)
```bash
# One call: status + zones + all devices with latest values
homeycli snapshot --json

# If you also want flows
homeycli snapshot --json --include-flows
```

### List Devices
```bash
# All devices (includes latest capability values)
homeycli devices
homeycli devices --json

# Filter devices by name (returns multiple matches)
homeycli devices --match "kitchen" --json
```

### Control Devices
```bash
# Turn on/off
homeycli device "Living Room Light" on
homeycli device "Bedroom" off

# Set capabilities
homeycli device "Dimmer" set dim 0.5
homeycli device "Thermostat" set target_temperature 21
homeycli device "RGB Light" set light_hue 0.33

# Get capability values
homeycli device "Sensor" get measure_temperature

# Get all capability values for a device (useful for multi-sensors)
homeycli device "Living Room Air" values
homeycli device "Living Room Air" get
```

### Flows
```bash
# List flows
homeycli flows
homeycli flows --json

# Filter flows by name
homeycli flows --match "good" --json

# Trigger flow
homeycli flow trigger "Good Night"
homeycli flow trigger <flow-id>
```

### Zones
```bash
homeycli zones
```

## Integration with Clawdbot

This skill is designed for ClawdHub. Once installed via Clawdbot, the AI can:

- List devices and their current state
- Turn lights/switches on/off
- Adjust brightness, temperature, colors
- Trigger automation flows
- Query sensor values
- Organize actions by room/zone

Example AI commands:
- "Turn on the living room lights"
- "Set bedroom temperature to 21 degrees"
- "Trigger the Good Night flow"
- "What's the temperature in the kitchen?"

## Architecture

```
homeycli/
├── bin/
│   └── homeycli.js         # Main CLI executable
├── lib/
│   ├── client.js           # Homey API wrapper
│   ├── commands.js         # Command implementations
│   ├── fuzzy.js            # Fuzzy name matching
│   └── config.js           # Token/session management
├── package.json
├── SKILL.md                # Clawdbot skill definition
└── README.md               # This file
```

## Dependencies

- `homey-api` (v3.15.0) - Official Athom Homey API client
- `commander` (v12) - CLI framework
- `chalk` (v4) - Terminal colors
- `cli-table3` (v0.6) - Pretty tables

## Authentication / connection modes

This CLI supports **local** and **cloud** connections:

- **Local (LAN/VPN)**: connect directly to your Homey using a local API key generated in the Homey Web App.
  - Requires: `HOMEY_ADDRESS` + local token (`HOMEY_LOCAL_TOKEN` or `homeycli auth set-local ...`)
- **Cloud (remote/headless)**: connect via Athom/Homey cloud using a cloud token (PAT) created in Developer Tools.
  - Requires: `HOMEY_TOKEN` (or `homeycli auth set-token ...`)

Default `HOMEY_MODE=auto` prefers local when an address is configured.

## Common Capabilities

- `onoff` - Power (boolean)
- `dim` - Brightness (0-1)
- `target_temperature` - Thermostat target (number)
- `measure_temperature` - Current temp (read-only)
- `light_hue` - Color hue (0-1)
- `light_saturation` - Color saturation (0-1)
- `locked` - Lock state (boolean)
- `volume_set` - Volume (0-1)

See `homeycli devices` for device-specific capabilities.

## CI publish to ClawdHub

This repo includes a GitHub Actions workflow to publish to ClawdHub using the official `clawdhub` CLI:

- Workflow: `.github/workflows/publish-clawdhub.yml`
- Trigger: manual (`workflow_dispatch`) or tag push (`v*`)

To enable it, add this GitHub repo secret:

- `CLAWDHUB_API_KEY` – ClawdHub API token (used by `clawdhub login --token ...`)

Notes:
- The workflow installs `clawdhub` pinned (see `CLAWDHUB_CLI_VERSION` in `.github/workflows/publish-clawdhub.yml`).
- The publish step is implemented in `scripts/publish-clawdhub.sh`.
- The default publish slug is taken from `SKILL.md` frontmatter (`name:`). You can override it via workflow inputs.

### Releasing (version bumps)

Tag pushes (`v*`) are treated as releases. The publish script enforces that the git tag version matches `package.json`.

Recommended:

```bash
npm run release:patch   # or release:minor / release:major

# pushes the release commit + tag (vX.Y.Z)
git push origin HEAD --follow-tags
```

This triggers the `publish-clawdhub` workflow.

## Security (prevent secrets in git)

This repo is set up to catch accidental secret commits in GitHub (no local hook installs required):

1. **Enable GitHub Secret Scanning + Push Protection**
   - Repo → **Settings** → **Code security and analysis**
   - Turn on:
     - **Secret scanning**
     - **Push protection** (blocks pushes containing recognized secrets)

2. **CI secret scan**
   - GitHub Actions runs **gitleaks** on pull requests and on pushes to `main`.
   - Workflow: `.github/workflows/secret-scan.yml`

If you ever accidentally publish a token anyway, assume it’s compromised: revoke it in the Homey developer tools and rotate.

## Troubleshooting

**No auth configured:**

Local (LAN/VPN):
- `echo "<LOCAL_API_KEY>" | homeycli auth set-local --address http://<homey-ip> --stdin`

Cloud (remote/headless):
- `echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin`
- Cloud tokens can be created in Developer Tools: https://tools.developer.homey.app/api/clients

**Device not found / ambiguous:**
- Use `homeycli devices --json` (or `--match <query>`) to find the exact device `id`
- If a name matches multiple devices, the CLI returns an error with candidate IDs (use the ID to disambiguate)

**Connection errors:**

- Local mode:
  - ensure `HOMEY_ADDRESS` is reachable from where you run `homeycli` (LAN/VPN)
  - ensure the local API key is valid
- Cloud mode:
  - check internet connection
  - verify the cloud token is valid
  - ensure Homey is online in the cloud

## License

MIT

## Author

Max Sumrall (@maxsumrall)

Built for Clawdbot/ClawdHub 🦞

### TESTING.md

# Testing Guide

How to test the Homey CLI skill.

## Prerequisites

1. **Homey Device** - You need access to a physical Homey Pro, Homey Cloud, or Homey Bridge
2. **Auth** - Either:
   - **Local API key** from the Homey Web App (LAN/VPN), or
   - **Cloud token (PAT)** from https://tools.developer.homey.app/api/clients
3. **Dependencies Installed** - Run `npm install` in this directory

## Setup

```bash
# Navigate to skill directory
cd path/to/homeycli

# Install dependencies (if not already done)
npm install

# Make CLI executable (if not already done)
chmod +x bin/homeycli.js

# Configure local mode (LAN/VPN)
./bin/homeycli.js auth discover-local --json
./bin/homeycli.js auth discover-local --save --pick 1

echo "LOCAL_API_KEY" | ./bin/homeycli.js auth set-local --stdin
# or interactive: ./bin/homeycli.js auth set-local --prompt

# OR configure cloud mode (remote/headless)
echo "CLOUD_TOKEN" | ./bin/homeycli.js auth set-token --stdin
```

## Basic Tests

### 1. Test Help System
```bash
# Should show general help
./bin/homeycli.js --help

# Should show device command help
./bin/homeycli.js device --help

# Should show flow command help
./bin/homeycli.js flow --help
```

Expected: Help text displays correctly with all commands listed.

### 2. Test Connection
```bash
# Should connect and show Homey info
./bin/homeycli.js status

# JSON output
./bin/homeycli.js status --json
```

Expected: Connection succeeds, shows Homey name, platform, version.

### 3. Test Device Listing
```bash
# Should list all devices in a table
./bin/homeycli.js devices

# Should output JSON
./bin/homeycli.js devices --json
```

Expected: Devices displayed with name, zone, class, capabilities, state.

### 4. Test Device Control
```bash
# Replace "Device Name" with an actual device from your Homey

# Turn on
./bin/homeycli.js device "Living Room Light" on

# Turn off
./bin/homeycli.js device "Living Room Light" off

# Set capability (adjust based on your device)
./bin/homeycli.js device "Dimmer" set dim 0.5

# Get capability
./bin/homeycli.js device "Sensor" get measure_temperature
```

Expected: Commands execute successfully, devices respond.

### 5. Test Fuzzy Matching
```bash
# Use partial/misspelled device name
./bin/homeycli.js device "living light" on
```

Expected: Should find closest match and control it.

### 6. Test Flows
```bash
# List flows
./bin/homeycli.js flows

# Trigger a flow (use actual flow name)
./bin/homeycli.js flow trigger "Good Morning"
```

Expected: Flows listed, trigger executes successfully.

### 7. Test Zones
```bash
# List zones
./bin/homeycli.js zones

# JSON output
./bin/homeycli.js zones --json
```

Expected: All rooms/zones displayed.

## Error Cases to Test

### 1. Missing Auth
```bash
# Temporarily remove env overrides
unset HOMEY_TOKEN
unset HOMEY_LOCAL_TOKEN
unset HOMEY_ADDRESS
unset HOMEY_MODE

# Clear stored config (optional; restores are manual)
./bin/homeycli.js auth clear-token
./bin/homeycli.js auth clear-local

# Should show helpful error
./bin/homeycli.js status
```

Expected: Clear error message with instructions for both local and cloud setup.

### 2. Invalid Device Name
```bash
# Try non-existent device
./bin/homeycli.js device "NonExistentDevice" on
```

Expected: "Device not found" error, possibly with suggestions.

### 3. Invalid Capability
```bash
# Try to set capability that device doesn't support
./bin/homeycli.js device "Motion Sensor" set onoff true
```

Expected: Error showing device doesn't support that capability, list available ones.

### 4. Invalid Flow Name
```bash
# Try non-existent flow
./bin/homeycli.js flow trigger "NonExistentFlow"
```

Expected: "Flow not found" error.

## Integration Tests

### 1. JSON Output Parsing
```bash
# Should produce valid JSON that can be parsed
./bin/homeycli.js devices --json | jq '.[0].name'
./bin/homeycli.js status --json | jq '.name'
```

Expected: Valid JSON that jq can parse successfully.

### 2. Chained Commands
```bash
# Run multiple commands in sequence
./bin/homeycli.js device "Light" on && \
./bin/homeycli.js device "Light" set dim 0.5 && \
./bin/homeycli.js device "Light" off
```

Expected: All commands execute in order.


## Manual Testing Checklist

- [ ] Help displays correctly for all commands
- [ ] Connection to Homey succeeds
- [ ] Device listing shows all devices
- [ ] Device control (on/off) works
- [ ] Capability get/set works
- [ ] Fuzzy matching finds devices
- [ ] Flow listing works
- [ ] Flow triggering works
- [ ] Zone listing works
- [ ] JSON output is valid
- [ ] Error messages are helpful
- [ ] Missing token shows clear error
- [ ] Invalid device shows helpful error
- [ ] Invalid capability shows available ones

## Automated Tests (Optional)

You can create automated tests if you have a test Homey:

```javascript
// test/integration.test.js (example)
const { exec } = require('child_process');
const { promisify } = require('util');
const execAsync = promisify(exec);

describe('Homey CLI', () => {
  it('should show status', async () => {
    const { stdout } = await execAsync('./bin/homeycli.js status');
    expect(stdout).toContain('Connected');
  });

  it('should list devices', async () => {
    const { stdout } = await execAsync('./bin/homeycli.js devices --json');
    const devices = JSON.parse(stdout);
    expect(Array.isArray(devices)).toBe(true);
  });
});
```

## Troubleshooting Tests

If tests fail:

1. **Check auth config** - `./bin/homeycli.js auth status --json`
2. **Local mode:** ensure `HOMEY_ADDRESS` is reachable from this machine
3. **Cloud mode:** check Homey online - https://my.homey.app
4. **Check dependencies** - `npm list`
5. **Check Node version** - `node --version` (should be >= 18)

## Performance Benchmarks

Expected performance on M-series Mac:

- First command (cold start): ~2-3 seconds
- Device listing: ~1-2 seconds
- Device control: ~0.5-1 seconds
- Flow trigger: ~0.5-1 seconds

## Ready for Production?

Before publishing to ClawdHub:

- [ ] All manual tests pass
- [ ] Error handling is graceful
- [ ] Documentation is complete
- [ ] Examples work as shown
- [ ] JSON output is valid
- [ ] Performance is acceptable
- [ ] Code is clean and commented
- [ ] README is clear and helpful

## Next Steps

Once tested:

1. Test installation via Clawdbot: Install from skill directory
2. Test AI integration: Ask Clawdbot to control Homey devices
3. Gather feedback: Use for a few days, note issues
4. Publish to ClawdHub: Submit for community use

## Support

If you encounter issues:

1. Check Homey API status: https://status.athom.com
2. Verify token validity: https://tools.developer.homey.app/api/clients
3. Check Homey logs: https://my.homey.app → Settings → System → Logs
4. Review homey-api docs: https://athombv.github.io/node-homey-api/

### docs/commands.md

# Command reference

## snapshot

```bash
homeycli snapshot --json
homeycli snapshot --json --include-flows
```

Returns a point-in-time snapshot:
- status
- zones
- devices (including `values` and `capabilitiesObj`)
- flows (optional)

## devices

```bash
homeycli devices --json
homeycli devices --match "kitchen" --json
```

## device

```bash
homeycli device <nameOrId> values --json
homeycli device <nameOrId> inspect --json
homeycli device <nameOrId> capabilities --json
homeycli device <nameOrId> get <capability> --json
homeycli device <nameOrId> set <capability> <value> --json
homeycli device <nameOrId> on --json
homeycli device <nameOrId> off --json
```

Resolution order for `<nameOrId>` is deterministic:

1. direct id match
2. exact name match (case-insensitive)
3. substring match (case-insensitive)
4. fuzzy match (Levenshtein) if the best match is unique and within `--threshold` (default: 5)

If `<nameOrId>` matches more than one device at any step, the command fails with `AMBIGUOUS` and returns candidate IDs.

## flows

```bash
homeycli flows --json
homeycli flows --match "good" --json
```

## flow

```bash
homeycli flow trigger <nameOrId> --json
```

`<nameOrId>` resolution uses the same deterministic rules as devices (id → exact → substring → fuzzy within `--threshold`).

## zones

```bash
homeycli zones --json
```

## auth

Show current auth/config status:

```bash
homeycli auth status --json
```

### Local mode (LAN/VPN)

Save local Homey settings (recommended when the agent runs on your home network):

```bash
# 1) discover local address (best effort via mDNS)
homeycli auth discover-local --json

# save it (if multiple candidates, pick one)
homeycli auth discover-local --save --pick 1
# or: homeycli auth discover-local --save --homey-id <id>

# 2) store local API key (address is reused from config if already discovered)
echo "LOCAL_API_KEY" | homeycli auth set-local --stdin
# or interactive (hidden input): homeycli auth set-local --prompt

# (or set address explicitly)
echo "LOCAL_API_KEY" | homeycli auth set-local --address http://<homey-ip> --stdin
```

### Cloud mode (remote/headless)

Save cloud token (recommended for VPS/headless hosting):

```bash
echo "CLOUD_TOKEN" | homeycli auth set-token --stdin
# or interactive (hidden input): homeycli auth set-token --prompt
```

Note: the colon-separated triple-part key from the Homey Web App is for **local mode** only.

### Mode selection

By default, the CLI runs in `auto` mode (prefers local if an address is configured).
You can force a mode:

```bash
homeycli auth set-mode auto
homeycli auth set-mode local
homeycli auth set-mode cloud
```

### Clear

```bash
homeycli auth clear-local
homeycli auth clear-token
```

### Env vars (override config)

- `HOMEY_MODE=auto|local|cloud`
- `HOMEY_ADDRESS=http://...` (local)
- `HOMEY_LOCAL_TOKEN=...` (local)
- `HOMEY_TOKEN=...` (cloud)

### docs/errors.md

# Errors and exit codes

When `--json` is set, errors are printed as JSON to stdout:

```json
{ "error": { "code": "AMBIGUOUS", "message": "...", "details": { "candidates": [ ... ] } } }
```

When `--json` is not set, errors go to stderr in a Unix-style format (including the error `code` when available).

## Exit codes

- `0` success
- `2` configuration/auth error (e.g. no token)
- `3` not found
- `4` ambiguous match (use an ID)
- `5` invalid value / capability not supported
- `1` generic/unexpected

### docs/index.md

# homeycli

Control Athom Homey devices from the command line via local (LAN/VPN) or cloud APIs.

This tool is designed to be called by an LLM/agent (ClawdHub skill), so it prioritizes:

- machine-readable JSON (`--json`)
- returning full device state (multi-sensor friendly)
- safe disambiguation (if a query matches >1 device, it errors and returns candidate IDs)

## Install

```bash
npm install
chmod +x bin/homeycli.js
```

## Auth

Local mode (LAN/VPN):

```bash
homeycli auth discover-local --save --pick 1

echo "LOCAL_API_KEY" | homeycli auth set-local --stdin
# or interactive (hidden input): homeycli auth set-local --prompt
```

Cloud mode (remote/headless):

```bash
echo "CLOUD_TOKEN" | homeycli auth set-token --stdin
# or interactive (hidden input): homeycli auth set-token --prompt
```

Note: the colon-separated triple-part key from the Homey Web App is for **local mode** only.

Check status:

```bash
homeycli auth status --json
```

## Recommended: snapshot

```bash
homeycli snapshot --json
homeycli snapshot --json --include-flows
```

## Devices

```bash
homeycli devices --json
homeycli devices --match "kitchen" --json

homeycli device "Kitchen Light" values --json
homeycli device <device-id> set dim 0.7 --json
```

## Flows

```bash
homeycli flows --json
homeycli flow trigger "Good Night" --json
```

See the README for more.

For agent integrations, also see: `docs/output.md` (stable JSON contract).

### docs/output.md

# Output contract (JSON)

This CLI is designed to be called by agents. When `--json` is set:

- **Success** outputs JSON to **stdout**.
- **Errors** output JSON to **stdout** in a stable shape (see below).
- Text output (without `--json`) is intended for humans and may change.

## Error JSON (stable)

All errors use this envelope:

```json
{
  "error": {
    "code": "AMBIGUOUS",
    "message": "...",
    "details": {
      "candidates": [{"id": "...", "name": "..."}]
    }
  }
}
```

Notes:
- `details` is optional.
- When present, `details.candidates` is an array of `{ id, name }` objects.

Exit codes are documented in `docs/errors.md`.

## Success JSON (stable fields)

### `homeycli auth status --json`

```json
{
  "modeWanted": "auto",
  "modeWantedSource": "config",
  "modeSelected": "local",
  "path": "/Users/.../.homey/config.json",
  "local": {
    "addressPresent": true,
    "tokenPresent": true,
    "address": "http://192.168.1.50",
    "addressSource": "config",
    "tokenSource": "config"
  },
  "cloud": {
    "tokenPresent": true,
    "tokenSource": "config"
  }
}
```

### `homeycli auth set-token ... --json` (cloud)

```json
{
  "saved": true,
  "kind": "cloud",
  "source": "config",
  "path": "/Users/.../.homey/config.json"
}
```

### `homeycli auth discover-local ... --json`

```json
{
  "discovered": true,
  "candidates": [{ "index": 1, "address": "http://192.168.1.50", "homeyId": "...", "host": "192.168.1.50", "port": 80 }]
}
```

### `homeycli auth set-local ... --json` (local)

```json
{
  "saved": true,
  "kind": "local",
  "address": "http://192.168.1.50",
  "path": "/Users/.../.homey/config.json"
}
```

### `homeycli status --json`

```json
{
  "name": "Homey",
  "platform": "local|cloud|...",
  "platformVersion": 2,
  "hostname": "...",
  "cloudId": "...",
  "homeyId": "...",
  "connected": true,
  "connectionMode": "local|cloud",
  "address": "http://192.168.1.50" 
}
```

Notes:
- `address` is only present in `local` mode.
- `cloudId` is kept for backwards compatibility; prefer `homeyId`.

### `homeycli zones --json`

Array of zones:

- `id` (string)
- `name` (string)
- `parent` (string|null)
- `icon` (string|null)

### `homeycli devices --json` / `homeycli device <id> ... --json`

Array of devices (or a single device depending on command). Stable fields per device:

- `id` (string)
- `name` (string)
- `zoneId` (string|null)
- `zoneName` (string|null)
- `zone` (string|null) – convenience display field
- `class` (string)
- `capabilities` (string[])
- `capabilitiesObj` (object) – Homey capability metadata + latest values
- `values` (object) – `{ [capabilityId]: value }`
- `available` (boolean)
- `ready` (boolean)

### `homeycli flows --json`

Array of flows:

- `id` (string)
- `name` (string)
- `enabled` (boolean)
- `folder` (string|null)

### `homeycli flow trigger <idOrName> --json`

Returns the triggered flow object (same shape as flows above).

### `homeycli snapshot --json`

```json
{
  "status": { /* same as status */ },
  "zones": [ /* same as zones */ ],
  "devices": [ /* same as devices */ ],
  "flows": [ /* optional; same as flows */ ]
}
```

## `--raw` (intentionally unstable)

When `--raw` is set, responses may include a `raw` field containing the underlying Homey API object.

- `raw` is **very verbose** and may change at any time.
- Agents should not depend on `raw` fields for core behavior.


## [Inlined Source Files]

### INSTALL.sh

```shell
#!/bin/bash
# Quick install script for Homey CLI skill

set -e

LINK=0
for arg in "$@"; do
  case "$arg" in
    --link)
      LINK=1
      ;;
    --no-link)
      LINK=0
      ;;
  esac
done

echo "🦞 Installing Homey CLI Skill..."
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
  echo "❌ Error: package.json not found. Run this from the homey skill directory."
  exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
npm install

# Make CLI executable (best-effort)
echo "🔧 Making CLI executable..."
chmod +x bin/homeycli.js bin/homeycli 2>/dev/null || true

# Check for auth
if [ -z "$HOMEY_TOKEN" ] && [ -z "$HOMEY_LOCAL_TOKEN" ] && [ ! -f "$HOME/.homey/config.json" ]; then
  echo ""
  echo "⚠️  No Homey auth found (env vars or ~/.homey/config.json)."
  echo ""
  echo "Local mode (LAN/VPN):"
  echo "  # discover local address (best effort via mDNS)"
  echo "  ./bin/homeycli.js auth discover-local --json"
  echo "  ./bin/homeycli.js auth discover-local --save --pick 1"
  echo "  # generate a local API key in the Homey Web App"
  echo "  ./bin/homeycli.js auth set-local --prompt"
  echo ""
  echo "Cloud mode (remote/headless):"
  echo "  # create a cloud token in Developer Tools: https://tools.developer.homey.app/api/clients"
  echo "  ./bin/homeycli.js auth set-token --prompt"
  echo ""
  echo "Env vars (optional):"
  echo "  export HOMEY_MODE=auto|local|cloud"
  echo "  export HOMEY_ADDRESS=\"http://192.168.1.50\""
  echo "  export HOMEY_LOCAL_TOKEN=\"...\""
  echo "  export HOMEY_TOKEN=\"...\""
  echo ""
else
  echo "✅ Auth appears to be configured (env var or config file present)"
fi

# Test CLI
echo ""
echo "🧪 Testing CLI..."
if ./bin/homeycli.js --help > /dev/null 2>&1; then
  echo "✅ CLI works!"
else
  echo "❌ CLI test failed"
  exit 1
fi

# Link globally (optional, non-interactive)
if [ "$LINK" -eq 1 ]; then
  echo ""
  echo "🔗 Linking globally with npm link..."
  npm link
  echo "✅ Installed globally as 'homeycli'"
else
  echo ""
  echo "Skipped global install. Use ./bin/homeycli.js to run, or pass --link."
fi

echo ""
echo "🎉 Installation complete!"
echo ""
echo "Next steps:"
echo "  1. Check config: ./bin/homeycli.js auth status"
echo "  2. Test: ./bin/homeycli.js status"
echo "  3. List devices: ./bin/homeycli.js devices --json"
echo ""
```

### _meta.json

```json
{
  "owner": "maxsumrall",
  "slug": "homey",
  "displayName": "Homey",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1768170409474,
    "commit": "https://github.com/clawdbot/skills/commit/6e895b734e9afa8d616a49c59060d34c03073470"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1768164348307,
      "commit": "https://github.com/clawdbot/skills/commit/c3c5d55a8cae493f82c12871f617496591ac4c5e"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1768152660254,
      "commit": "https://github.com/clawdbot/skills/commit/de16013e95e4120535a0870bb51d28cb08c4942f"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1768133427978,
      "commit": "https://github.com/clawdbot/skills/commit/f9f3f7f1296da35318dad26c8ebc682baa856405"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1768055614758,
      "commit": "https://github.com/clawdbot/skills/commit/9ae01abc6c59ceddaac5e0278813b03fe8a56186"
    }
  ]
}
```

### bin/homeycli.js

```javascript
#!/usr/bin/env node

const { program } = require('commander');
const readline = require('readline');

const commands = require('../lib/commands');
const { cliError } = require('../lib/errors');

const pkg = require('../package.json');

program
  .name('homeycli')
  .description('Control Athom Homey smart home devices via local (LAN/VPN) or cloud APIs')
  .version(pkg.version);

// Global options
program
  .option('--json', 'Output JSON (stdout) instead of formatted text')
  .option('--raw', 'Include raw Homey API objects in JSON output (very verbose)')
  .option('--threshold <n>', 'Fuzzy match threshold', (v) => parseInt(v, 10), 5);

function exitCodeForError(err) {
  switch (err?.code) {
    case 'NO_TOKEN':
      return 2;
    case 'NOT_FOUND':
      return 3;
    case 'AMBIGUOUS':
      return 4;
    case 'CAPABILITY_NOT_SUPPORTED':
    case 'INVALID_VALUE':
      return 5;
    default:
      return 1;
  }
}

function printError(err, opts) {
  const message = err?.message || String(err);
  const code = err?.code || 'ERROR';
  const details = err?.details;

  if (opts?.json) {
    const payload = { error: { code, message } };
    if (details !== undefined) payload.error.details = details;
    console.log(JSON.stringify(payload, null, 2));
    return;
  }

  console.error(`error[${code}]: ${message}`);

  if (details?.help) {
    console.error(`help: ${details.help}`);
  }

  const candidates = details?.candidates;
  if (Array.isArray(candidates) && candidates.length) {
    console.error('candidates:');
    for (const c of candidates) {
      if (c.id && c.name) {
        console.error(`  ${c.id}  ${c.name}`);
      } else if (c.name) {
        console.error(`  ${c.name}`);
      } else {
        console.error(`  ${JSON.stringify(c)}`);
      }
    }
  }
}

async function runOrExit(fn) {
  const opts = program.opts();
  try {
    await fn(opts);
  } catch (err) {
    printError(err, opts);
    process.exit(exitCodeForError(err));
  }
}

function commandOpts(maybeCommandOrOpts) {
  if (maybeCommandOrOpts && typeof maybeCommandOrOpts.opts === 'function') {
    return maybeCommandOrOpts.opts();
  }
  // Commander may pass plain options object in some cases.
  if (maybeCommandOrOpts && typeof maybeCommandOrOpts === 'object') {
    return maybeCommandOrOpts;
  }
  return {};
}

async function readAllStdin() {
  return await new Promise((resolve, reject) => {
    let data = '';
    process.stdin.setEncoding('utf8');
    process.stdin.on('data', (chunk) => {
      data += chunk;
    });
    process.stdin.on('end', () => resolve(data));
    process.stdin.on('error', reject);
  });
}

async function promptHidden(question) {
  if (!process.stdin.isTTY) {
    throw cliError('INVALID_VALUE', 'cannot prompt for token (stdin is not a TTY). Use --stdin instead.');
  }

  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stderr,
    terminal: true,
  });

  // Print the prompt, then hide typed characters (print nothing while user types).
  rl.output.write(question);
  rl._writeToOutput = function _writeToOutput() {};

  return await new Promise((resolve) => {
    rl.question('', (answer) => {
      rl.close();
      rl.output.write('\n');
      resolve(answer);
    });
  });
}

// Devices command
program
  .command('devices')
  .description('List devices (latest state)')
  .option('--match <query>', 'Filter devices by name (returns multiple matches)')
  .action((maybeCmd) => runOrExit((opts) => commands.listDevices({ ...opts, ...commandOpts(maybeCmd) })));

// Device operations
program
  .command('device <nameOrId> <action> [capability] [value]')
  .description('Device operations (on/off/set/get/values/inspect/capabilities)')
  .action((nameOrId, action, capability, value) =>
    runOrExit((opts) => {
      if (action === 'on') return commands.controlDevice(nameOrId, 'on', opts);
      if (action === 'off') return commands.controlDevice(nameOrId, 'off', opts);
      if (action === 'set') {
        if (!capability || value === undefined) {
          throw cliError('INVALID_VALUE', 'usage: homeycli device <nameOrId> set <capability> <value>');
        }
        return commands.setCapability(nameOrId, capability, value, opts);
      }
      if (action === 'get') {
        if (!capability) return commands.getDeviceValues(nameOrId, opts);
        return commands.getCapability(nameOrId, capability, opts);
      }
      if (action === 'values') return commands.getDeviceValues(nameOrId, opts);
      if (action === 'inspect') return commands.inspectDevice(nameOrId, opts);
      if (action === 'capabilities') return commands.getDeviceCapabilities(nameOrId, opts);

      throw cliError(
        'INVALID_VALUE',
        'invalid device action. Use: on, off, set <capability> <value>, get [capability], values, inspect, capabilities'
      );
    })
  );

// Flows command
program
  .command('flows')
  .description('List flows')
  .option('--match <query>', 'Filter flows by name (returns multiple matches)')
  .action((maybeCmd) => runOrExit((opts) => commands.listFlows({ ...opts, ...commandOpts(maybeCmd) })));

program
  .command('flow <action> <nameOrId>')
  .description('Flow operations (trigger)')
  .action((action, nameOrId) =>
    runOrExit((opts) => {
      if (action === 'trigger') return commands.triggerFlow(nameOrId, opts);
      throw cliError('INVALID_VALUE', 'invalid flow action. Use: trigger');
    })
  );

// Snapshot command
program
  .command('snapshot')
  .description('Get a point-in-time snapshot (status + zones + devices)')
  .option('--include-flows', 'Also include flows (can be large)')
  .action((maybeCmd) => runOrExit((opts) => commands.snapshot({ ...opts, ...commandOpts(maybeCmd) })));

// Zones command
program
  .command('zones')
  .description('List all zones/rooms')
  .action(() => runOrExit((opts) => commands.listZones(opts)));

// Status command
program
  .command('status')
  .description('Show Homey connection status and info')
  .action(() => runOrExit((opts) => commands.showStatus(opts)));

// Auth helper commands
program
  .command('auth <action> [value]')
  .description('Authentication helpers (local + cloud)')
  .option('--stdin', 'Read token from stdin (recommended; avoids shell history)')
  .option('--prompt', 'Prompt for token (hidden input)')
  .option('--address <url>', 'Homey local address (e.g. http://192.168.1.50)')
  .option('--save', 'Save discovered local address to config (discover-local)')
  .option('--pick <n>', 'Pick candidate by index (discover-local --save)', (v) => parseInt(v, 10))
  .option('--homey-id <id>', 'Pick candidate by Homey id (discover-local --save)')
  .option('--timeout <ms>', 'Discovery timeout in ms (discover-local)', (v) => parseInt(v, 10))
  .action((action, value, maybeCmd) =>
    runOrExit(async (opts) => {
      const merged = { ...opts, ...commandOpts(maybeCmd) };

      if (merged.stdin && merged.prompt) {
        throw cliError('INVALID_VALUE', 'use either --stdin or --prompt (not both)');
      }

      async function readToken(kindLabel) {
        if (merged.stdin) return (await readAllStdin()).trim();
        if (merged.prompt) return String(await promptHidden(`${kindLabel} token: `)).trim();
        return value;
      }

      if (action === 'discover-local') {
        return commands.authDiscoverLocal(merged);
      }

      if (action === 'set-token') {
        const t = await readToken('Homey cloud');
        return commands.authSetToken(t, merged);
      }

      if (action === 'set-local') {
        const t = await readToken('Homey local');
        return commands.authSetLocal(t, merged);
      }

      if (action === 'set-mode') {
        // value = auto|local|cloud
        return commands.authSetMode(value, merged);
      }

      if (action === 'clear-token') {
        return commands.authClearCloud(merged);
      }

      if (action === 'clear-local') {
        return commands.authClearLocal(merged);
      }

      if (action === 'status') return commands.authStatus(merged);

      throw cliError(
        'INVALID_VALUE',
        'invalid auth action. Use: status, discover-local [--save] [--pick <n>|--homey-id <id>] [--timeout <ms>], set-local [--address <url>] [--stdin|--prompt|<token>], set-token [--stdin|--prompt|<token>], set-mode <auto|local|cloud>, clear-local, clear-token'
      );
    })
  );

program.parse();
```

### docs/_config.yml

```yaml
title: homeycli
description: Homey CLI (LLM/agent-friendly)
theme: jekyll-theme-cayman
```

### lib/client.js

```javascript
const { AthomCloudAPI, HomeyAPI } = require('homey-api');
const fuzzy = require('./fuzzy');
const { cliError } = require('./errors');
const { resolveByIdOrName } = require('./resolve');

/**
 * Homey API client wrapper
 */
class HomeyClient {
  /**
   * @param {{mode?: 'local'|'cloud', token?: string, address?: string}} opts
   */
  constructor(opts = {}) {
    this.mode = opts.mode || 'cloud';

    if (this.mode === 'local') {
      this.localAddress = opts.address || null;
      this.localToken = opts.token || null;
      this.cloudToken = null;
    } else {
      this.cloudToken = opts.token || null;
      this.localAddress = null;
      this.localToken = null;
    }

    this.api = null;
    this.homeyApi = null;
    this.homey = null;
  }

  /**
   * Connect to Homey (local or cloud)
   */
  async connect() {
    if (this.mode === 'local') {
      if (!this.localAddress) {
        throw cliError('NO_TOKEN', 'HOMEY_ADDRESS is required for local mode');
      }
      if (!this.localToken) {
        throw cliError('NO_TOKEN', 'HOMEY_LOCAL_TOKEN is required for local mode');
      }

      this.homeyApi = await HomeyAPI.createLocalAPI({
        address: this.localAddress,
        token: this.localToken,
      });

      // Local API does not have a "cloud homey" wrapper.
      this.homey = {
        id: this.homeyApi.id,
        name: this.homeyApi.name,
      };

      return this.homeyApi;
    }

    // Cloud mode
    if (!this.cloudToken) {
      throw cliError('NO_TOKEN', 'HOMEY_TOKEN is required for cloud mode');
    }

    // Wrap the user-provided token as an OAuth bearer token.
    const token = new AthomCloudAPI.Token({
      token_type: 'bearer',
      access_token: this.cloudToken,
      refresh_token: null,
      expires_in: 0,
      grant_type: 'personal_access_token',
    });

    this.api = new AthomCloudAPI({
      token,
      // PATs can't be refreshed by the SDK.
      autoRefreshTokens: false,
    });

    const user = await this.api.getAuthenticatedUser();
    this.homey = await user.getFirstHomey();
    this.homeyApi = await this.homey.authenticate();

    return this.homeyApi;
  }

  async _ensureConnected() {
    if (!this.homeyApi) await this.connect();
  }

  _pickDevice(id, device, options = {}) {
    const capabilitiesObj = device.capabilitiesObj || {};
    const values = Object.fromEntries(
      Object.entries(capabilitiesObj).map(([capabilityId, cap]) => [capabilityId, cap?.value])
    );

    const picked = {
      id,
      name: device.name,
      // Both are useful: zoneId for lookups, zoneName for display
      zoneId: device.zone || null,
      zoneName: device.zoneName || null,
      zone: device.zoneName || device.zone || null,
      class: device.class,
      driverId: device.driverId || null,
      uri: device.uri || null,
      capabilities: device.capabilities || [],
      capabilitiesObj,
      values,
      available: device.available,
      ready: device.ready,
    };

    if (options.raw) {
      picked.raw = device;
    }

    return picked;
  }

  _pickFlow(id, flow, options = {}) {
    const picked = {
      id,
      name: flow.name,
      enabled: flow.enabled,
      folder: flow.folder || null,
    };

    if (options.raw) {
      picked.raw = flow;
    }

    return picked;
  }

  /**
   * Get all devices
   * @returns {Promise<Array>} Array of devices
   */
  async getDevices(options = {}) {
    await this._ensureConnected();

    const devicesObj = await this.homeyApi.devices.getDevices();
    return Object.entries(devicesObj).map(([id, device]) => this._pickDevice(id, device, options));
  }

  /**
   * Get device by ID or name (fuzzy)
   * @param {string} nameOrId Device name or ID
   * @returns {Promise<object>} Device object
   */
  async getDevice(nameOrId, options = {}) {
    await this._ensureConnected();

    const devicesObj = await this.homeyApi.devices.getDevices();

    const resolved = resolveByIdOrName(nameOrId, devicesObj, {
      typeLabel: 'device',
      threshold: options.threshold,
      getName: (d) => d.name,
    });

    return this._pickDevice(resolved.id, resolved.value, options);
  }

  /**
   * Set device capability value
   * @param {string} deviceId Device ID
   * @param {string} capability Capability ID
   * @param {any} value Value to set
   */
  async setCapability(deviceId, capability, value) {
    await this._ensureConnected();

    const device = await this.homeyApi.devices.getDevice({ id: deviceId });
    await device.setCapabilityValue({
      capabilityId: capability,
      value,
    });
  }

  /**
   * Get device capability value
   * @param {string} deviceId Device ID
   * @param {string} capability Capability ID
   * @returns {Promise<any>} Capability value
   */
  async getCapability(deviceId, capability) {
    await this._ensureConnected();

    const device = await this.homeyApi.devices.getDevice({ id: deviceId });
    return device.capabilitiesObj[capability]?.value;
  }

  /**
   * Get all flows
   * @returns {Promise<Array>} Array of flows
   */
  async getFlows(options = {}) {
    await this._ensureConnected();

    const flowsObj = await this.homeyApi.flow.getFlows();
    return Object.entries(flowsObj).map(([id, flow]) => this._pickFlow(id, flow, options));
  }

  /**
   * Search devices by query (returns multiple matches)
   */
  async searchDevices(query, options = {}) {
    await this._ensureConnected();

    const devicesObj = await this.homeyApi.devices.getDevices();
    const entries = Object.entries(devicesObj).map(([id, device]) => ({
      id,
      name: device.name,
      device,
    }));

    const q = String(query || '').trim();
    if (!q) {
      return Object.entries(devicesObj).map(([id, device]) => this._pickDevice(id, device, options));
    }

    const matches = fuzzy.fuzzySearch(q, entries, options.limit ?? 50);
    return matches.map(m => this._pickDevice(m.id, m.device, options));
  }

  /**
   * Search flows by query (returns multiple matches)
   */
  async searchFlows(query, options = {}) {
    await this._ensureConnected();

    const flowsObj = await this.homeyApi.flow.getFlows();
    const entries = Object.entries(flowsObj).map(([id, flow]) => ({
      id,
      name: flow.name,
      flow,
    }));

    const q = String(query || '').trim();
    if (!q) {
      return Object.entries(flowsObj).map(([id, flow]) => this._pickFlow(id, flow, options));
    }

    const matches = fuzzy.fuzzySearch(q, entries, options.limit ?? 50);
    return matches.map(m => this._pickFlow(m.id, m.flow, options));
  }

  /**
   * Trigger a flow by ID or name
   * @param {string} nameOrId Flow name or ID
   */
  async triggerFlow(nameOrId, options = {}) {
    await this._ensureConnected();

    const flowsObj = await this.homeyApi.flow.getFlows();

    const resolved = resolveByIdOrName(nameOrId, flowsObj, {
      typeLabel: 'flow',
      threshold: options.threshold,
      getName: (f) => f.name,
    });

    await resolved.value.trigger();
    return this._pickFlow(resolved.id, resolved.value, options);
  }

  /**
   * Get all zones
   * @returns {Promise<Array>} Array of zones
   */
  async getZones(options = {}) {
    await this._ensureConnected();

    const zonesObj = await this.homeyApi.zones.getZones();
    return Object.entries(zonesObj).map(([id, zone]) => {
      const picked = {
        id,
        name: zone.name,
        parent: zone.parent,
        icon: zone.icon,
      };
      if (options.raw) picked.raw = zone;
      return picked;
    });
  }

  /**
   * Get Homey status/info
   * @returns {Promise<object>} Homey info
   */
  async getStatus() {
    await this._ensureConnected();

    const system = await this.homeyApi.system.getInfo();

    const name = this.homey?.name || this.homeyApi?.name || system?.name || system?.hostname || 'Homey';
    const homeyId = this.homey?.id || this.homeyApi?.id || null;

    let addressHost = null;
    if (this.mode === 'local' && this.localAddress) {
      try {
        addressHost = new URL(this.localAddress).hostname;
      } catch {
        addressHost = null;
      }
    }

    return {
      name,
      platform: system?.platform || (this.mode === 'local' ? 'local' : 'cloud'),
      platformVersion: system?.platformVersion || (this.mode === 'local' ? 2 : null),
      hostname: system?.hostname || addressHost,
      // Backwards compatible field name (also set for local mode).
      cloudId: homeyId,
      // Preferred generic name.
      homeyId,
      connected: true,
      connectionMode: this.mode,
      ...(this.mode === 'local' ? { address: this.localAddress } : {}),
    };
  }
}

module.exports = HomeyClient;
```

### lib/commands.js

```javascript
const chalk = require('chalk');
const Table = require('cli-table3');
const HomeyClient = require('./client');
const config = require('./config');
const { discoverLocalHomeys, formatCandidates, requireDiscovered } = require('./discover-local');

/**
 * Create Homey client from config
 */
const { cliError } = require('./errors');

function createClient() {
  const conn = config.getConnectionInfo();

  if (conn.modeSelected === 'local') {
    const missing = [];
    if (!conn.local.address) missing.push('HOMEY_ADDRESS');
    if (!conn.local.token) missing.push('HOMEY_LOCAL_TOKEN');

    if (missing.length) {
      throw cliError(
        'NO_TOKEN',
        'local mode selected but local Homey address/token are not configured',
        {
          modeWanted: conn.modeWanted,
          modeSelected: conn.modeSelected,
          missing,
          path: conn.path,
          help:
            'Local mode (LAN/VPN):\n' +
            '  1) Discover + save address (mDNS):\n' +
            '     homeycli auth discover-local --json\n' +
            '     homeycli auth discover-local --save --pick 1\n' +
            '  2) Save local API key:\n' +
            '     homeycli auth set-local --prompt\n' +
            '     # or: echo "<LOCAL_API_KEY>" | homeycli auth set-local --stdin\n\n' +
            'Cloud mode (remote/headless):\n' +
            '  1) Create a token in Homey Developer Tools\n' +
            '  2) Configure token:\n' +
            '     export HOMEY_MODE=cloud\n' +
            '     homeycli auth set-token --prompt\n' +
            '     # or: echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin\n\n' +
            'OAuth (advanced): https://api.developer.homey.app/',
        }
      );
    }

    return new HomeyClient({
      mode: 'local',
      address: conn.local.address,
      token: conn.local.token,
    });
  }

  // Cloud mode
  if (!conn.cloud.token) {
    throw cliError(
      'NO_TOKEN',
      'cloud mode selected but no cloud token is configured',
      {
        modeWanted: conn.modeWanted,
        modeSelected: conn.modeSelected,
        missing: ['HOMEY_TOKEN'],
        path: conn.path,
        help:
          'Cloud mode (remote/headless):\n' +
          '  1) Create a token in Homey Developer Tools\n' +
          '  2) Configure token:\n' +
          '     export HOMEY_MODE=cloud\n' +
          '     echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin\n\n' +
          'Local mode (LAN/VPN):\n' +
          '  export HOMEY_MODE=local\n' +
          '  homeycli auth discover-local --save\n' +
          '  echo "<LOCAL_API_KEY>" | homeycli auth set-local --stdin\n\n' +
          'OAuth (advanced): https://api.developer.homey.app/',
      }
    );
  }

  return new HomeyClient({ mode: 'cloud', token: conn.cloud.token });
}

/**
 * Output data as JSON or pretty table
 */
function output(data, options = {}) {
  if (options.json) {
    console.log(JSON.stringify(data, null, 2));
  } else if (options.formatter) {
    options.formatter(data);
  } else {
    console.log(data);
  }
}

function parseBoolean(value) {
  const v = String(value).toLowerCase();
  if (['true', '1', 'on', 'yes', 'y'].includes(v)) return true;
  if (['false', '0', 'off', 'no', 'n'].includes(v)) return false;
  return null;
}

/**
 * List all devices
 */
async function listDevices(options) {
  const client = createClient();
  const devices = options.match
    ? await client.searchDevices(options.match, options)
    : await client.getDevices(options);

  if (options.json) {
    output(devices, options);
    return;
  }

  const table = new Table({
    head: [
      chalk.cyan('Name'),
      chalk.cyan('Zone'),
      chalk.cyan('Class'),
      chalk.cyan('Capabilities'),
      chalk.cyan('State'),
    ],
    colWidths: [25, 20, 15, 30, 15],
  });

  for (const device of devices) {
    const caps = (device.capabilities || []).slice(0, 3).join(', ');
    const capsDisplay = (device.capabilities || []).length > 3
      ? `${caps}... (+${device.capabilities.length - 3})`
      : caps;

    const state = device.available
      ? chalk.green('✓ Available')
      : chalk.red('✗ Unavailable');

    table.push([
      device.name,
      device.zoneName || device.zoneId || device.zone || '-',
      device.class,
      capsDisplay,
      state,
    ]);
  }

  console.log(chalk.bold(`\n📱 Found ${devices.length} devices:\n`));
  console.log(table.toString());
}

/**
 * Control a device (on/off)
 */
async function controlDevice(name, action, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  if (!(device.capabilities || []).includes('onoff')) {
    throw cliError('CAPABILITY_NOT_SUPPORTED', `device '${device.name}' does not support on/off`, {
      device: { id: device.id, name: device.name },
      capability: 'onoff',
      available: device.capabilities || [],
    });
  }

  const value = action === 'on';
  await client.setCapability(device.id, 'onoff', value);

  if (!options.json) {
    console.log(chalk.green(`✓ Turned ${device.name} ${action}`));
  } else {
    output({ success: true, device: device.name, action, value }, options);
  }
}

/**
 * Set device capability
 */
async function setCapability(name, capability, value, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  if (!(device.capabilities || []).includes(capability)) {
    throw cliError('CAPABILITY_NOT_SUPPORTED', `device '${device.name}' does not support capability '${capability}'`, {
      device: { id: device.id, name: device.name },
      capability,
      available: device.capabilities || [],
    });
  }

  const capObj = device.capabilitiesObj?.[capability];
  const declaredType = capObj?.type;
  const inferredType = capObj && 'value' in capObj ? typeof capObj.value : undefined;
  const type = declaredType || inferredType;

  let parsedValue = value;

  if (type === 'number') {
    parsedValue = parseFloat(value);
    if (Number.isNaN(parsedValue)) {
      throw cliError('INVALID_VALUE', `invalid number for '${capability}': '${value}'`, {
        device: { id: device.id, name: device.name },
        capability,
        value,
        expectedType: 'number',
      });
    }
  } else if (type === 'boolean') {
    const b = parseBoolean(value);
    if (b === null) {
      throw cliError('INVALID_VALUE', `invalid boolean for '${capability}': '${value}' (use true/false/on/off/1/0)`, {
        device: { id: device.id, name: device.name },
        capability,
        value,
        expectedType: 'boolean',
      });
    }
    parsedValue = b;
  }

  await client.setCapability(device.id, capability, parsedValue);

  if (!options.json) {
    console.log(chalk.green(`✓ Set ${device.name}.${capability} = ${parsedValue}`));
  } else {
    output({
      success: true,
      device: device.name,
      capability,
      value: parsedValue,
    }, options);
  }
}

/**
 * Get device capability value
 */
async function getCapability(name, capability, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  if (!(device.capabilities || []).includes(capability)) {
    throw cliError('CAPABILITY_NOT_SUPPORTED', `device '${device.name}' does not support capability '${capability}'`, {
      device: { id: device.id, name: device.name },
      capability,
      available: device.capabilities || [],
    });
  }

  const value = await client.getCapability(device.id, capability);

  if (!options.json) {
    console.log(chalk.blue(`${device.name}.${capability} = ${value}`));
  } else {
    output({ device: device.name, capability, value }, options);
  }
}

/**
 * Inspect a device (capabilities + metadata + current values)
 */
async function inspectDevice(name, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  if (options.json) {
    output(device, options);
    return;
  }

  console.log(chalk.bold(`\n🔎 Device: ${device.name}\n`));
  console.log(`  ${chalk.cyan('ID:')} ${device.id}`);
  console.log(`  ${chalk.cyan('Class:')} ${device.class}`);
  console.log(`  ${chalk.cyan('Zone:')} ${device.zoneName || device.zoneId || '-'}`);
  console.log(`  ${chalk.cyan('Available:')} ${device.available ? chalk.green('yes') : chalk.red('no')}`);
  console.log('');

  const table = new Table({
    head: [chalk.cyan('Capability'), chalk.cyan('Value'), chalk.cyan('Units'), chalk.cyan('Type')],
    colWidths: [30, 25, 15, 12],
  });

  for (const capId of device.capabilities || []) {
    const cap = device.capabilitiesObj?.[capId];
    table.push([
      capId,
      cap?.value === undefined ? '-' : String(cap.value),
      cap?.units || '-',
      cap?.type || (cap && 'value' in cap ? typeof cap.value : '-'),
    ]);
  }

  console.log(table.toString());
}

/**
 * List device capabilities (with a focus on what is settable).
 */
async function getDeviceCapabilities(name, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  const capsObj = device.capabilitiesObj || {};
  const all = Object.entries(capsObj).map(([id, cap]) => {
    const type = cap?.type || (cap && 'value' in cap ? typeof cap.value : null);
    const setable = Boolean(cap?.setable);
    const getable = cap?.getable !== undefined ? Boolean(cap?.getable) : true;

    return {
      id,
      type,
      setable,
      getable,
      units: cap?.units || null,
      min: cap?.min ?? null,
      max: cap?.max ?? null,
      step: cap?.step ?? null,
      decimals: cap?.decimals ?? null,
      title: cap?.title || null,
    };
  });

  const settable = all.filter((c) => c.setable).map((c) => c.id).sort();
  const readable = all.filter((c) => c.getable).map((c) => c.id).sort();

  const data = {
    device: { id: device.id, name: device.name },
    settable,
    readable,
    capabilities: all
      .sort((a, b) => {
        // Show settable first, then alphabetical.
        if (a.setable !== b.setable) return a.setable ? -1 : 1;
        return a.id.localeCompare(b.id);
      }),
  };

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.bold(`\n🧩 Capabilities: ${device.name}\n`));

  if (!settable.length) {
    console.log(chalk.yellow('No settable capabilities found (device may be read-only).'));
  } else {
    console.log(chalk.green(`Settable (${settable.length}):`));
    console.log(`  ${settable.join(', ')}`);
  }

  const table = new Table({
    head: [chalk.cyan('Capability'), chalk.cyan('Settable'), chalk.cyan('Type'), chalk.cyan('Units'), chalk.cyan('Range')],
    colWidths: [28, 10, 10, 10, 20],
  });

  for (const c of data.capabilities) {
    const range = (c.min !== null || c.max !== null)
      ? `${c.min ?? ''}..${c.max ?? ''}${c.step !== null ? ` step ${c.step}` : ''}`
      : '-';
    table.push([
      c.id,
      c.setable ? chalk.green('yes') : chalk.gray('no'),
      c.type || '-',
      c.units || '-',
      range,
    ]);
  }

  console.log('');
  console.log(table.toString());
}

/**
 * Get all current capability values for a device
 */
async function getDeviceValues(name, options) {
  const client = createClient();
  const device = await client.getDevice(name, options);

  const data = {
    id: device.id,
    name: device.name,
    zoneId: device.zoneId,
    zoneName: device.zoneName,
    class: device.class,
    available: device.available,
    ready: device.ready,
    values: device.values,
    capabilitiesObj: device.capabilitiesObj,
  };

  if (options.raw && device.raw) {
    data.raw = device.raw;
  }

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.bold(`\n📟 Values: ${device.name}\n`));

  const table = new Table({
    head: [chalk.cyan('Capability'), chalk.cyan('Value'), chalk.cyan('Units')],
    colWidths: [30, 30, 15],
  });

  for (const [capId, capValue] of Object.entries(device.values || {})) {
    const units = device.capabilitiesObj?.[capId]?.units || '-';
    table.push([capId, capValue === undefined ? '-' : String(capValue), units]);
  }

  console.log(table.toString());
}

/**
 * List all flows
 */
async function listFlows(options) {
  const client = createClient();
  const flows = options.match
    ? await client.searchFlows(options.match, options)
    : await client.getFlows(options);

  if (options.json) {
    output(flows, options);
    return;
  }

  const table = new Table({
    head: [
      chalk.cyan('Name'),
      chalk.cyan('ID'),
      chalk.cyan('Enabled'),
      chalk.cyan('Folder'),
    ],
    colWidths: [40, 30, 10, 20],
  });

  for (const flow of flows) {
    const enabled = flow.enabled ? chalk.green('✓') : chalk.red('✗');

    table.push([
      flow.name,
      flow.id ? flow.id.substring(0, 20) + '...' : '-',
      enabled,
      flow.folder || '-',
    ]);
  }

  console.log(chalk.bold(`\n⚡ Found ${flows.length} flows:\n`));
  console.log(table.toString());
}

/**
 * Trigger a flow
 */
async function triggerFlow(name, options) {
  const client = createClient();
  const flow = await client.triggerFlow(name, options);

  if (!options.json) {
    console.log(chalk.green(`✓ Triggered flow: ${flow.name}`));
  } else {
    output({ success: true, flow: flow.name, id: flow.id }, options);
  }
}

/**
 * List zones
 */
async function listZones(options) {
  const client = createClient();
  const zones = await client.getZones(options);

  if (options.json) {
    output(zones, options);
    return;
  }

  const table = new Table({
    head: [
      chalk.cyan('Name'),
      chalk.cyan('ID'),
      chalk.cyan('Icon'),
    ],
    colWidths: [30, 30, 20],
  });

  for (const zone of zones) {
    table.push([
      zone.name,
      zone.id ? zone.id.substring(0, 20) + '...' : '-',
      zone.icon || '-',
    ]);
  }

  console.log(chalk.bold(`\n🏠 Found ${zones.length} zones:\n`));
  console.log(table.toString());
}

/**
 * Show connection status
 */
async function showStatus(options) {
  const client = createClient();
  const status = await client.getStatus();

  if (options.json) {
    output(status, options);
    return;
  }

  console.log(chalk.bold('\n🏠 Homey Status:\n'));
  console.log(`  ${chalk.cyan('Name:')} ${status.name}`);
  console.log(`  ${chalk.cyan('Connection:')} ${status.connectionMode || '-'}${status.address ? ` (${status.address})` : ''}`);
  console.log(`  ${chalk.cyan('Platform:')} ${status.platform} ${status.platformVersion ?? ''}`);
  console.log(`  ${chalk.cyan('Hostname:')} ${status.hostname || '-'}`);
  console.log(`  ${chalk.cyan('Homey ID:')} ${status.homeyId || status.cloudId || '-'}`);
  console.log(`  ${chalk.cyan('Status:')} ${chalk.green('✓ Connected')}\n`);
}

/**
 * Save token to ~/.homey/config.json
 */
function validateTokenAsciiNoWhitespace(token, label) {
  const t = String(token || '');
  if (!t.trim()) throw cliError('INVALID_VALUE', `${label} token is required`);
  if (/\s/.test(t)) {
    throw cliError('INVALID_VALUE', `${label} token contains whitespace (did you paste the wrong thing?)`);
  }
  // Be conservative: HTTP Authorization headers must be ASCII-ish; reject obvious non-printable chars.
  if (!/^[\x21-\x7E]+$/.test(t)) {
    throw cliError('INVALID_VALUE', `${label} token contains non-ASCII / non-printable characters (paste again)`, {
      hint: 'use --stdin or --prompt and paste only the token value',
    });
  }
}

async function authSetToken(token, options) {
  const t = String(token || '').trim();
  if (!t) {
    throw cliError('INVALID_VALUE', 'token is required');
  }
  validateTokenAsciiNoWhitespace(t, 'cloud');

  // Homey Web App "local API key" is typically a colon-separated triple-part token.
  // That token is NOT a cloud bearer token; using it in cloud mode yields confusing server errors.
  const cloudParts = t.split(':');
  if (cloudParts.length >= 3) {
    throw cliError(
      'INVALID_VALUE',
      'this looks like a local Homey API key (colon-separated). Use: homeycli auth set-local (local/LAN) instead of set-token (cloud).'
    );
  }

  config.saveToken(t);

  const info = config.getTokenInfo();
  const data = { saved: true, kind: 'cloud', source: info.source, path: info.path };

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.green('✓ Cloud token saved'));
  console.log(`  ${chalk.cyan('Path:')} ${info.path}`);
}

/**
 * Save local Homey connection settings to config.
 */
async function authSetLocal(token, options) {
  let address = String(options.address || '').trim();
  if (!address) {
    address = String(config.getLocalAddressInfo().address || '').trim();
  }
  if (!address) {
    // Onboarding smoothing: try best-effort discovery.
    const discovered = await discoverLocalHomeys({ timeoutMs: 4000 });
    if (discovered.length === 1) {
      address = discovered[0].address;
      config.saveLocalAddress(address);
    } else if (discovered.length > 1) {
      throw cliError(
        'AMBIGUOUS',
        `found ${discovered.length} local Homey candidates; choose one and save it first`,
        {
          candidates: formatCandidates(discovered),
          help: 'Run: homeycli auth discover-local --save --pick <n> (or --homey-id <id>)',
        }
      );
    } else {
      throw cliError(
        'INVALID_VALUE',
        'address is required (use --address http://<homey-ip> or run: homeycli auth discover-local --save)'
      );
    }
  }

  const t = String(token || '').trim();
  if (!t) {
    throw cliError('INVALID_VALUE', 'token is required');
  }

  validateTokenAsciiNoWhitespace(t, 'local');

  // Local keys are typically triple-part values separated by ':'.
  const localParts = t.split(':');
  if (localParts.length < 3) {
    throw cliError(
      'INVALID_VALUE',
      'local token format looks wrong (expected a colon-separated API key from the Homey Web App). If you are hosting remotely, use: homeycli auth set-token (cloud) instead.'
    );
  }

  config.saveLocalConfig({ address, token: t });

  const info = config.getConnectionInfo();
  const data = {
    saved: true,
    kind: 'local',
    address,
    path: info.path,
  };

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.green('✓ Local Homey config saved'));
  console.log(`  ${chalk.cyan('Address:')} ${address}`);
  console.log(`  ${chalk.cyan('Path:')} ${info.path}`);
}

/**
 * Set the preferred connection mode in config (auto|local|cloud).
 * (Can be overridden by env HOMEY_MODE)
 */
async function authSetMode(mode, options) {
  const m = String(mode || '').trim().toLowerCase();
  if (!['auto', 'local', 'cloud'].includes(m)) {
    throw cliError('INVALID_VALUE', "mode must be one of: auto, local, cloud");
  }

  const path = config.saveMode(m);
  const data = { saved: true, mode: m, path };

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.green('✓ Mode saved'));
  console.log(`  ${chalk.cyan('Mode:')} ${m}`);
  console.log(`  ${chalk.cyan('Path:')} ${path}`);
}

/**
 * Discover local Homey address via mDNS and optionally save it.
 */
async function authDiscoverLocal(options) {
  const timeoutMs = Number.isFinite(options.timeout) ? options.timeout : undefined;
  const save = Boolean(options.save);
  const pick = Number.isFinite(options.pick) ? options.pick : null;
  const pickHomeyId = options.homeyId ? String(options.homeyId).trim() : null;

  const found = await discoverLocalHomeys({ timeoutMs });
  requireDiscovered(found);

  // Dedupe by homeyId if present (else by address).
  const byId = new Map();
  for (const c of found) {
    const key = c.homeyId || c.address;
    if (!byId.has(key)) byId.set(key, c);
  }
  const candidates = Array.from(byId.values()).sort((a, b) => {
    const aid = a.homeyId || '';
    const bid = b.homeyId || '';
    if (aid !== bid) return aid.localeCompare(bid);
    return String(a.address).localeCompare(String(b.address));
  });

  if (save) {
    let chosen = null;

    if (pickHomeyId) {
      const matches = candidates.filter((c) => c.homeyId === pickHomeyId);
      if (matches.length === 1) chosen = matches[0];
      else if (matches.length === 0) {
        throw cliError('NOT_FOUND', `no discovered local Homey matches homeyId '${pickHomeyId}'`, {
          candidates: formatCandidates(candidates),
        });
      } else {
        throw cliError('AMBIGUOUS', `multiple discovered candidates match homeyId '${pickHomeyId}'`, {
          candidates: formatCandidates(matches),
        });
      }
    } else if (pick !== null) {
      if (!Number.isInteger(pick) || pick < 1 || pick > candidates.length) {
        throw cliError('INVALID_VALUE', `pick must be an integer between 1 and ${candidates.length}`, {
          candidates: formatCandidates(candidates),
        });
      }
      chosen = candidates[pick - 1];
    } else if (candidates.length === 1) {
      chosen = candidates[0];
    } else {
      throw cliError(
        'AMBIGUOUS',
        `found ${candidates.length} local Homey candidates; choose one with --pick <n> or --homey-id <id> (or set --address manually)`,
        { candidates: formatCandidates(candidates) }
      );
    }

    const path = config.saveLocalAddress(chosen.address);

    const data = {
      discovered: true,
      saved: true,
      kind: 'local',
      address: chosen.address,
      homeyId: chosen.homeyId,
      path,
    };

    if (options.json) {
      output(data, options);
      return;
    }

    console.log(chalk.green('✓ Local Homey address discovered and saved'));
    console.log(`  ${chalk.cyan('Address:')} ${chosen.address}`);
    if (chosen.homeyId) console.log(`  ${chalk.cyan('Homey ID:')} ${chosen.homeyId}`);
    console.log(`  ${chalk.cyan('Path:')} ${path}`);
    return;
  }

  const data = { discovered: true, candidates: formatCandidates(candidates) };
  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.bold(`\n🔎 Discovered ${candidates.length} local Homey candidate(s):\n`));
  for (const c of formatCandidates(candidates)) {
    console.log(`  [${c.index}] ${c.address}${c.homeyId ? `  (id: ${c.homeyId})` : ''}`);
  }
  console.log('');
}

async function authClearCloud(options) {
  const path = config.clearCloudToken();
  const data = { cleared: true, kind: 'cloud', path };
  if (options.json) return output(data, options);
  console.log(chalk.green('✓ Cloud token cleared'));
  console.log(`  ${chalk.cyan('Path:')} ${path}`);
}

async function authClearLocal(options) {
  const path = config.clearLocalConfig();
  const data = { cleared: true, kind: 'local', path };
  if (options.json) return output(data, options);
  console.log(chalk.green('✓ Local config cleared'));
  console.log(`  ${chalk.cyan('Path:')} ${path}`);
}

/**
 * Show auth status for local + cloud (never prints full tokens).
 */
async function authStatus(options) {
  const modeInfo = config.getModeInfo();
  const conn = config.getConnectionInfo();
  const cloud = config.getCloudTokenInfo();
  const localToken = config.getLocalTokenInfo();
  const localAddress = config.getLocalAddressInfo();

  const data = {
    modeWanted: modeInfo.mode,
    modeWantedSource: modeInfo.source,
    modeSelected: conn.modeSelected,
    path: conn.path,
    local: {
      addressPresent: Boolean(localAddress.address),
      tokenPresent: Boolean(localToken.token),
      address: localAddress.address,
      addressSource: localAddress.source,
      tokenSource: localToken.source,
    },
    cloud: {
      tokenPresent: Boolean(cloud.token),
      tokenSource: cloud.source,
    },
  };

  if (options.json) {
    output(data, options);
    return;
  }

  const localLast4 = localToken.token ? localToken.token.slice(-4) : null;
  const cloudLast4 = cloud.token ? cloud.token.slice(-4) : null;

  console.log(chalk.bold('\n🔐 Auth Status:\n'));
  console.log(`  ${chalk.cyan('Mode (wanted):')} ${data.modeWanted} (${data.modeWantedSource})`);
  console.log(`  ${chalk.cyan('Mode (selected):')} ${data.modeSelected}`);
  console.log(`  ${chalk.cyan('Config path:')} ${data.path}`);

  console.log(chalk.bold('\n  Local (LAN/VPN):'));
  console.log(`    ${chalk.cyan('Address:')} ${data.local.address || '-'} (${data.local.addressSource || '-'})`);
  console.log(`    ${chalk.cyan('Token present:')} ${data.local.tokenPresent ? chalk.green('yes') : chalk.red('no')} (${data.local.tokenSource || '-'})`);
  if (localLast4) console.log(`    ${chalk.cyan('Token last4:')} ${localLast4}`);

  console.log(chalk.bold('\n  Cloud (remote):'));
  console.log(`    ${chalk.cyan('Token present:')} ${data.cloud.tokenPresent ? chalk.green('yes') : chalk.red('no')} (${data.cloud.tokenSource || '-'})`);
  if (cloudLast4) console.log(`    ${chalk.cyan('Token last4:')} ${cloudLast4}`);

  console.log('\n  Setup commands:');
  console.log('    Local:  echo "<LOCAL_API_KEY>" | homeycli auth set-local --address http://<homey-ip> --stdin');
  console.log('    Cloud:  echo "<CLOUD_TOKEN>" | homeycli auth set-token --stdin');
  console.log('');
}

/**
 * Snapshot of the world (status + zones + devices). Flows intentionally excluded by default.
 */
async function snapshot(options) {
  const client = createClient();

  // Parallelize the network calls to reduce latency.
  const [status, zones, devices] = await Promise.all([
    client.getStatus(),
    client.getZones(options),
    client.getDevices(options),
  ]);

  const data = { status, zones, devices };

  if (options.includeFlows) {
    data.flows = await client.getFlows(options);
  }

  if (options.json) {
    output(data, options);
    return;
  }

  console.log(chalk.bold('\n📸 Snapshot:\n'));
  console.log(`  ${chalk.cyan('Homey:')} ${status.name} (${status.platform} ${status.platformVersion})`);
  console.log(`  ${chalk.cyan('Devices:')} ${devices.length}`);
  console.log(`  ${chalk.cyan('Zones:')} ${zones.length}`);
  if (data.flows) console.log(`  ${chalk.cyan('Flows:')} ${data.flows.length}`);
  console.log('');
}

module.exports = {
  listDevices,
  controlDevice,
  setCapability,
  getCapability,
  getDeviceValues,
  getDeviceCapabilities,
  inspectDevice,
  listFlows,
  triggerFlow,
  listZones,
  showStatus,
  snapshot,

  authSetToken,
  authSetLocal,
  authDiscoverLocal,
  authSetMode,
  authClearCloud,
  authClearLocal,
  authStatus,
};
```

### lib/config.js

```javascript
const fs = require('fs');
const path = require('path');
const os = require('os');

function getConfigPath() {
  // Backwards compatible path (existing installs).
  return path.join(os.homedir(), '.homey', 'config.json');
}

function _readConfigFile() {
  const configPath = getConfigPath();
  try {
    if (!fs.existsSync(configPath)) return { cfg: {}, path: configPath };
    const raw = fs.readFileSync(configPath, 'utf8');
    const parsed = JSON.parse(raw);
    return { cfg: parsed && typeof parsed === 'object' ? parsed : {}, path: configPath };
  } catch {
    return { cfg: {}, path: configPath };
  }
}

function _ensureConfigDirPrivate() {
  const configPath = getConfigPath();
  const configDir = path.dirname(configPath);

  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true, mode: 0o700 });
  }

  // Best-effort: keep the directory private too (umask might be permissive).
  try {
    fs.chmodSync(configDir, 0o700);
  } catch {
    // ignore
  }

  return { configPath, configDir };
}

function _writeConfigFile(nextCfg) {
  const { configPath } = _ensureConfigDirPrivate();

  fs.writeFileSync(configPath, JSON.stringify(nextCfg, null, 2) + '\n', {
    encoding: 'utf8',
    mode: 0o600,
  });

  // Best-effort: enforce private permissions even if file already existed.
  try {
    fs.chmodSync(configPath, 0o600);
  } catch {
    // ignore
  }

  return configPath;
}

function _normalizeMode(value) {
  const v = String(value || '').trim().toLowerCase();
  if (!v) return null;
  if (v === 'auto' || v === 'local' || v === 'cloud') return v;
  return null;
}

/**
 * Backwards compatible getter for a cloud token.
 *
 * Sources (in precedence order):
 * - env: HOMEY_TOKEN
 * - config: { cloud: { token } }
 * - legacy config: { token }
 */
function getCloudTokenInfo() {
  const { cfg, path: configPath } = _readConfigFile();

  if (process.env.HOMEY_TOKEN) {
    return { token: process.env.HOMEY_TOKEN, source: 'env', path: configPath };
  }

  const token = cfg?.cloud?.token || cfg?.token || null;
  return { token, source: token ? 'config' : null, path: configPath };
}

function getLocalTokenInfo() {
  const { cfg, path: configPath } = _readConfigFile();

  if (process.env.HOMEY_LOCAL_TOKEN) {
    return { token: process.env.HOMEY_LOCAL_TOKEN, source: 'env', path: configPath };
  }

  const token = cfg?.local?.token || null;
  return { token, source: token ? 'config' : null, path: configPath };
}

function getLocalAddressInfo() {
  const { cfg, path: configPath } = _readConfigFile();

  if (process.env.HOMEY_ADDRESS) {
    return { address: process.env.HOMEY_ADDRESS, source: 'env', path: configPath };
  }

  const address = cfg?.local?.address || null;
  return { address, source: address ? 'config' : null, path: configPath };
}

function getModeInfo() {
  const { cfg, path: configPath } = _readConfigFile();

  const envMode = _normalizeMode(process.env.HOMEY_MODE);
  if (envMode) {
    return { mode: envMode, source: 'env', path: configPath };
  }

  const cfgMode = _normalizeMode(cfg?.mode);
  if (cfgMode) {
    return { mode: cfgMode, source: 'config', path: configPath };
  }

  return { mode: 'auto', source: 'default', path: configPath };
}

/**
 * Resolve the effective connection settings.
 *
 * Selection rules:
 * - If HOMEY_MODE/config.mode is 'local' -> use local
 * - If 'cloud' -> use cloud
 * - If 'auto' -> prefer local when a local address is set, otherwise cloud
 */
function getConnectionInfo() {
  const modeInfo = getModeInfo();
  const cloud = getCloudTokenInfo();
  const localToken = getLocalTokenInfo();
  const localAddress = getLocalAddressInfo();

  const wanted = modeInfo.mode;

  let selected;
  if (wanted === 'local') selected = 'local';
  else if (wanted === 'cloud') selected = 'cloud';
  else {
    // auto
    selected = localAddress.address ? 'local' : 'cloud';
  }

  return {
    path: modeInfo.path,
    modeWanted: wanted,
    modeWantedSource: modeInfo.source,
    modeSelected: selected,
    local: {
      address: localAddress.address,
      addressSource: localAddress.source,
      token: localToken.token,
      tokenSource: localToken.source,
    },
    cloud: {
      token: cloud.token,
      tokenSource: cloud.source,
    },
  };
}

function saveCloudToken(token) {
  const t = String(token || '').trim();
  const { cfg } = _readConfigFile();

  const next = { ...(cfg || {}) };
  // Migrate legacy shape to structured shape.
  delete next.token;
  next.cloud = { ...(next.cloud || {}), token: t };

  return _writeConfigFile(next);
}

function saveLocalConfig({ address, token }) {
  const a = address !== undefined ? String(address || '').trim() : undefined;
  const t = token !== undefined ? String(token || '').trim() : undefined;
  const { cfg } = _readConfigFile();

  const next = { ...(cfg || {}) };
  const local = { ...(next.local || {}) };
  if (a !== undefined && a) local.address = a;
  if (t !== undefined && t) local.token = t;
  next.local = local;

  return _writeConfigFile(next);
}

function saveLocalAddress(address) {
  return saveLocalConfig({ address, token: undefined });
}

function saveMode(mode) {
  const m = _normalizeMode(mode);
  const { cfg } = _readConfigFile();
  const next = { ...(cfg || {}) };

  if (!m) {
    delete next.mode;
  } else {
    next.mode = m;
  }

  return _writeConfigFile(next);
}

function clearCloudToken() {
  const { cfg } = _readConfigFile();
  const next = { ...(cfg || {}) };
  if (next.cloud && typeof next.cloud === 'object') {
    delete next.cloud.token;
  }
  delete next.token; // legacy
  return _writeConfigFile(next);
}

function clearLocalConfig() {
  const { cfg } = _readConfigFile();
  const next = { ...(cfg || {}) };
  if (next.local && typeof next.local === 'object') {
    delete next.local.token;
    delete next.local.address;
  }
  return _writeConfigFile(next);
}

// Backwards compatible exports (cloud token)
function getTokenInfo() {
  return getCloudTokenInfo();
}

function getToken() {
  return getCloudTokenInfo().token;
}

function saveToken(token) {
  return saveCloudToken(token);
}

module.exports = {
  getConfigPath,

  // New API
  getModeInfo,
  getCloudTokenInfo,
  getLocalTokenInfo,
  getLocalAddressInfo,
  getConnectionInfo,

  saveCloudToken,
  saveLocalConfig,
  saveLocalAddress,
  saveMode,
  clearCloudToken,
  clearLocalConfig,

  // Legacy API
  getTokenInfo,
  getToken,
  saveToken,
};
```

### lib/discover-local.js

```javascript
const mdns = require('multicast-dns');
const { cliError } = require('./errors');

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

function normalizeName(name) {
  if (!name) return null;
  return String(name).replace(/\.$/, '');
}

async function fetchWithTimeout(url, timeoutMs) {
  const controller = new AbortController();
  const t = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetch(url, { signal: controller.signal });
    return res;
  } finally {
    clearTimeout(t);
  }
}

/**
 * Discover local Homey candidates via mDNS and verify by hitting the local ping endpoint.
 *
 * This is best-effort and depends on the host network supporting multicast DNS.
 *
 * @param {object} [opts]
 * @param {number} [opts.timeoutMs=6000] total discovery time
 * @param {number} [opts.pingTimeoutMs=1500] per-candidate ping timeout
 * @returns {Promise<Array<{address: string, host: string, port: number, homeyId: string|null, serviceType: string|null, instance: string|null}>>}
 */
async function discoverLocalHomeys(opts = {}) {
  const timeoutMs = Number.isFinite(opts.timeoutMs) ? opts.timeoutMs : 6000;
  const pingTimeoutMs = Number.isFinite(opts.pingTimeoutMs) ? opts.pingTimeoutMs : 1500;

  // Data we collect from mDNS.
  const serviceTypes = new Set();
  const instancesByType = new Map(); // type -> Set(instance)
  const srvByInstance = new Map(); // instance -> { target, port, type }
  const ipsByHost = new Map(); // host -> Set(ip)

  const m = mdns();

  function addIps(host, ip) {
    const h = normalizeName(host);
    if (!h || !ip) return;
    const set = ipsByHost.get(h) || new Set();
    set.add(ip);
    ipsByHost.set(h, set);
  }

  function addInstance(type, instance) {
    const t = normalizeName(type);
    const i = normalizeName(instance);
    if (!t || !i) return;
    const set = instancesByType.get(t) || new Set();
    set.add(i);
    instancesByType.set(t, set);
  }

  function onRecord(rec) {
    if (!rec || !rec.type) return;

    if (rec.type === 'PTR') {
      const name = normalizeName(rec.name);
      const data = normalizeName(rec.data);

      // Services list.
      if (name === '_services._dns-sd._udp.local') {
        if (data) serviceTypes.add(data);
        return;
      }

      // Instance list for a service type.
      if (name && data && name.endsWith('.local')) {
        addInstance(name, data);
      }
    }

    if (rec.type === 'SRV') {
      const instance = normalizeName(rec.name);
      const target = normalizeName(rec.data?.target);
      const port = rec.data?.port;
      if (!instance || !target || !Number.isFinite(port)) return;

      // Try to infer service type from the instance name (after first label).
      const parts = instance.split('.');
      const inferredType = parts.slice(1).join('.') || null;
      srvByInstance.set(instance, { target, port, type: inferredType });
      return;
    }

    if (rec.type === 'A' || rec.type === 'AAAA') {
      addIps(rec.name, rec.data);
    }
  }

  m.on('response', (packet) => {
    for (const r of packet.answers || []) onRecord(r);
    for (const r of packet.additionals || []) onRecord(r);
  });

  // Kick off discovery.
  // 1) Ask for all service types.
  m.query({
    questions: [{ name: '_services._dns-sd._udp.local', type: 'PTR' }],
  });

  // 2) Also proactively query a few likely service types (in case services list is blocked).
  const likelyTypes = [
    '_homey._tcp.local',
    '_homey._udp.local',
    '_athom._tcp.local',
    '_http._tcp.local', // fallback: filter by instance name later
  ];
  for (const t of likelyTypes) {
    m.query({ questions: [{ name: t, type: 'PTR' }] });
  }

  // Wait a bit to collect service types.
  await sleep(Math.min(1200, Math.max(300, Math.floor(timeoutMs / 5))));

  // Query PTRs for candidate service types.
  const typesToQuery = new Set(likelyTypes);
  for (const t of serviceTypes) {
    const tl = String(t).toLowerCase();
    if (tl.includes('homey') || tl.includes('athom')) {
      typesToQuery.add(t);
    }
  }

  for (const t of typesToQuery) {
    m.query({ questions: [{ name: t, type: 'PTR' }] });
  }

  // Keep querying SRV for instances we learn about until timeout.
  const deadline = Date.now() + timeoutMs;
  const queriedSrv = new Set();

  while (Date.now() < deadline) {
    for (const [type, instances] of instancesByType.entries()) {
      for (const inst of instances) {
        if (queriedSrv.has(inst)) continue;

        // Filter noisy services: for _http._tcp only consider instance names that look like Homey.
        if (type === '_http._tcp.local') {
          const il = inst.toLowerCase();
          if (!il.includes('homey') && !il.includes('athom')) continue;
        }

        queriedSrv.add(inst);
        m.query({ questions: [{ name: inst, type: 'SRV' }, { name: inst, type: 'A' }, { name: inst, type: 'AAAA' }] });
      }
    }

    await sleep(250);
  }

  m.destroy();

  // Build candidate addresses.
  const candidates = [];
  for (const [instance, srv] of srvByInstance.entries()) {
    const host = srv.target;
    const port = srv.port;

    // Prefer IPs if we saw them via mDNS; fallback to hostname.
    const ips = Array.from(ipsByHost.get(host) || []);
    const hostsToTry = ips.length ? ips : [host];

    for (const h of hostsToTry) {
      // Construct a base URL. Most Homey local endpoints accept HTTP.
      const scheme = port === 443 ? 'https' : 'http';
      const address = `${scheme}://${h}${(scheme === 'http' && port === 80) || (scheme === 'https' && port === 443) ? '' : `:${port}`}`;
      candidates.push({
        address,
        host: h,
        port,
        homeyId: null,
        serviceType: srv.type,
        instance,
      });
    }
  }

  // Dedupe by address.
  const uniq = new Map();
  for (const c of candidates) {
    if (!uniq.has(c.address)) uniq.set(c.address, c);
  }

  // Verify candidates by ping.
  const verified = [];
  for (const c of uniq.values()) {
    // Always try HTTP ping first, even if SRV says 443.
    // Reason: HTTPS might be self-signed depending on address form.
    const urlsToTry = [];
    if (c.address.startsWith('https://')) {
      urlsToTry.push(c.address.replace(/^https:\/\//, 'http://'));
      urlsToTry.push(c.address);
    } else {
      urlsToTry.push(c.address);
      urlsToTry.push(c.address.replace(/^http:\/\//, 'https://'));
    }

    let ok = false;
    for (const base of urlsToTry) {
      try {
        const res = await fetchWithTimeout(`${base}/api/manager/system/ping`, pingTimeoutMs);
        const homeyId = res.headers.get('X-Homey-ID');
        if (res.ok && homeyId) {
          verified.push({ ...c, address: base, homeyId });
          ok = true;
          break;
        }
      } catch {
        // ignore
      }
    }
    if (ok) continue;
  }

  // If we got zero SRV candidates, we may still have a common mDNS host form:
  // homey-<id>.local (HomeyAPIV3's mDNS strategy). Without an id we can't construct it.
  // So verified may be empty.
  return verified;
}

function formatCandidates(cands) {
  return cands.map((c, i) => ({
    index: i + 1,
    address: c.address,
    homeyId: c.homeyId,
    host: c.host,
    port: c.port,
  }));
}

function requireDiscovered(cands) {
  if (!cands.length) {
    throw cliError(
      'NOT_FOUND',
      'no local Homey found via mDNS (are you on the same LAN/VPN?)',
      {
        help:
          'Try one of:\n' +
          '  - Run on the same network as Homey (LAN/VPN)\n' +
          '  - Provide the address manually: homeycli auth set-local --address http://<homey-ip> ...\n' +
          '  - Use cloud mode on remote hosts: homeycli auth set-token --stdin',
      }
    );
  }
}

module.exports = {
  discoverLocalHomeys,
  formatCandidates,
  requireDiscovered,
};
```

### lib/errors.js

```javascript
class CliError extends Error {
  /**
   * @param {string} code
   * @param {string} message
   * @param {object} [details]
   */
  constructor(code, message, details = undefined) {
    super(message);
    this.name = 'CliError';
    this.code = code;
    if (details !== undefined) this.details = details;
  }
}

/**
 * Convenience factory.
 * @param {string} code
 * @param {string} message
 * @param {object} [details]
 */
function cliError(code, message, details) {
  return new CliError(code, message, details);
}

module.exports = {
  CliError,
  cliError,
};
```

### lib/fuzzy.js

```javascript
/**
 * Calculate Levenshtein distance between two strings
 * @param {string} a First string
 * @param {string} b Second string
 * @returns {number} Edit distance
 */
function levenshteinDistance(a, b) {
  const matrix = [];

  for (let i = 0; i <= b.length; i++) {
    matrix[i] = [i];
  }

  for (let j = 0; j <= a.length; j++) {
    matrix[0][j] = j;
  }

  for (let i = 1; i <= b.length; i++) {
    for (let j = 1; j <= a.length; j++) {
      if (b.charAt(i - 1) === a.charAt(j - 1)) {
        matrix[i][j] = matrix[i - 1][j - 1];
      } else {
        matrix[i][j] = Math.min(
          matrix[i - 1][j - 1] + 1, // substitution
          matrix[i][j - 1] + 1,     // insertion
          matrix[i - 1][j] + 1      // deletion
        );
      }
    }
  }

  return matrix[b.length][a.length];
}

/**
 * Find best match for a query string in a list of items
 * @param {string} query Search query
 * @param {Array} items Array of items with 'name' property
 * @param {number} threshold Maximum distance threshold (default: 5)
 * @returns {object|null} Best matching item or null
 */
function fuzzyMatch(query, items, threshold = 5) {
  const queryLower = query.toLowerCase();
  
  // First try exact match
  const exactMatch = items.find(item => 
    item.name.toLowerCase() === queryLower
  );
  if (exactMatch) return exactMatch;

  // Then try substring match
  const substringMatch = items.find(item => 
    item.name.toLowerCase().includes(queryLower) || 
    queryLower.includes(item.name.toLowerCase())
  );
  if (substringMatch) return substringMatch;

  // Finally try Levenshtein distance
  let bestMatch = null;
  let bestDistance = Infinity;

  for (const item of items) {
    const distance = levenshteinDistance(queryLower, item.name.toLowerCase());
    if (distance < bestDistance && distance <= threshold) {
      bestDistance = distance;
      bestMatch = item;
    }
  }

  return bestMatch;
}

/**
 * Find all matches above a similarity threshold
 * @param {string} query Search query
 * @param {Array} items Array of items with 'name' property
 * @param {number} limit Maximum number of results
 * @returns {Array} Sorted array of matches
 */
function fuzzySearch(query, items, limit = 5) {
  const queryLower = query.toLowerCase();
  const results = [];

  for (const item of items) {
    const nameLower = item.name.toLowerCase();
    let score = 0;

    // Exact match
    if (nameLower === queryLower) {
      score = 1000;
    }
    // Starts with query
    else if (nameLower.startsWith(queryLower)) {
      score = 500;
    }
    // Contains query
    else if (nameLower.includes(queryLower)) {
      score = 250;
    }
    // Levenshtein distance
    else {
      const distance = levenshteinDistance(queryLower, nameLower);
      if (distance <= 5) {
        score = 100 - (distance * 10);
      }
    }

    if (score > 0) {
      results.push({ item, score });
    }
  }

  return results
    .sort((a, b) => b.score - a.score)
    .slice(0, limit)
    .map(r => r.item);
}

module.exports = {
  levenshteinDistance,
  fuzzyMatch,
  fuzzySearch
};
```

### lib/resolve.js

```javascript
const fuzzy = require('./fuzzy');
const { cliError } = require('./errors');

/**
 * Resolve an entry from an object map by id or (fuzzy) name.
 *
 * Matching precedence (deterministic):
 * 1) direct id match
 * 2) exact name match (case-insensitive) – must be unique
 * 3) substring match (case-insensitive) – must be unique
 * 4) levenshtein best match – must be uniquely best and <= threshold
 *
 * @template T
 * @param {string} nameOrId
 * @param {Record<string, T>} obj
 * @param {object} opts
 * @param {string} opts.typeLabel e.g. 'device' | 'flow'
 * @param {(value: T) => string} opts.getName
 * @param {number} [opts.threshold=5]
 * @param {number} [opts.candidateLimit=20]
 * @param {number} [opts.suggestionLimit=5]
 * @returns {{id: string, value: T, name: string}}
 */
function resolveByIdOrName(nameOrId, obj, opts) {
  const typeLabel = opts?.typeLabel || 'item';
  const getName = opts?.getName || ((v) => String(v?.name || ''));
  const threshold = Number.isFinite(opts?.threshold) ? opts.threshold : 5;
  const candidateLimit = Number.isFinite(opts?.candidateLimit) ? opts.candidateLimit : 20;
  const suggestionLimit = Number.isFinite(opts?.suggestionLimit) ? opts.suggestionLimit : 5;

  const direct = obj?.[nameOrId];
  if (direct) {
    return { id: nameOrId, value: direct, name: getName(direct) };
  }

  const query = String(nameOrId || '').trim();
  if (!query) {
    throw cliError('INVALID_VALUE', `${typeLabel} query is required`);
  }
  const queryLower = query.toLowerCase();

  const entries = Object.entries(obj || {}).map(([id, value]) => {
    const name = getName(value);
    return {
      id,
      name,
      nameLower: (name || '').toLowerCase(),
      value,
    };
  });

  // 1) Exact match(es)
  const exactMatches = entries.filter((e) => e.nameLower === queryLower);
  if (exactMatches.length === 1) {
    const m = exactMatches[0];
    return { id: m.id, value: m.value, name: m.name };
  }
  if (exactMatches.length > 1) {
    throw cliError(
      'AMBIGUOUS',
      `ambiguous ${typeLabel} query '${query}' (matched ${exactMatches.length} ${typeLabel}s). Use an id.`,
      { candidates: exactMatches.slice(0, candidateLimit).map((m) => ({ id: m.id, name: m.name })) }
    );
  }

  // 2) Substring match(es)
  const substringMatches = entries.filter(
    (e) => e.nameLower.includes(queryLower) || queryLower.includes(e.nameLower)
  );
  if (substringMatches.length === 1) {
    const m = substringMatches[0];
    return { id: m.id, value: m.value, name: m.name };
  }
  if (substringMatches.length > 1) {
    throw cliError(
      'AMBIGUOUS',
      `ambiguous ${typeLabel} query '${query}' (matched ${substringMatches.length} ${typeLabel}s). Use an id.`,
      { candidates: substringMatches.slice(0, candidateLimit).map((m) => ({ id: m.id, name: m.name })) }
    );
  }

  // 3) Levenshtein best match (only if uniquely best)
  const distances = entries
    .map((e) => ({ e, d: fuzzy.levenshteinDistance(queryLower, e.nameLower) }))
    .sort((a, b) => a.d - b.d);

  const best = distances[0];
  if (!best || best.d > threshold) {
    const suggestions = fuzzy
      .fuzzySearch(query, entries, suggestionLimit)
      .map((e) => ({ id: e.id, name: e.name }))
      .filter((e) => e.name);

    throw cliError(
      'NOT_FOUND',
      `${typeLabel} not found: '${query}'`,
      suggestions.length ? { candidates: suggestions } : undefined
    );
  }

  const bestTied = distances.filter((x) => x.d === best.d && x.d <= threshold);
  if (bestTied.length !== 1) {
    throw cliError(
      'AMBIGUOUS',
      `ambiguous ${typeLabel} query '${query}' (matched ${bestTied.length} ${typeLabel}s at distance ${best.d}). Use an id.`,
      { candidates: bestTied.slice(0, candidateLimit).map((x) => ({ id: x.e.id, name: x.e.name })) }
    );
  }

  return { id: best.e.id, value: best.e.value, name: best.e.name };
}

module.exports = {
  resolveByIdOrName,
};
```

### package.json

```json
{
  "name": "@clawdhub/homey",
  "version": "1.1.2",
  "description": "Control Athom Homey smart home devices via local (LAN/VPN) or cloud APIs",
  "main": "bin/homeycli.js",
  "bin": {
    "homeycli": "./bin/homeycli"
  },
  "scripts": {
    "test": "node bin/homeycli.js --help",
    "release:patch": "node scripts/release.js patch",
    "release:minor": "node scripts/release.js minor",
    "release:major": "node scripts/release.js major",
    "release:prerelease": "node scripts/release.js prerelease"
  },
  "keywords": [
    "homeycli",
    "homey-cli",
    "homey",
    "athom",
    "homey-api",
    "homey cloud api",
    "smart-home",
    "clawdbot",
    "clawdhub"
  ],
  "repository": {
    "type": "git",
    "url": "git+ssh://git@github.com/maxsumrall/homeycli.git"
  },
  "bugs": {
    "url": "https://github.com/maxsumrall/homeycli/issues"
  },
  "homepage": "https://maxsumrall.github.io/homeycli/",
  "author": "Max Sumrall",
  "license": "MIT",
  "dependencies": {
    "chalk": "^4.1.2",
    "cli-table3": "^0.6.3",
    "commander": "^12.0.0",
    "homey-api": "^3.15.0",
    "multicast-dns": "^7.2.5"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/publish-clawdhub.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Publishes this skill folder to ClawdHub using the official `clawdhub` CLI.
#
# Requirements (CI):
# - `clawdhub` must be installed and on PATH
# - CLAWDHUB_API_KEY must be set (GitHub secret)
#
# Optional env overrides:
# - CLAWDHUB_SLUG
# - CLAWDHUB_NAME
# - CLAWDHUB_TAGS (default: latest)
# - CLAWDHUB_CHANGELOG (default: empty)

if [ -z "${CLAWDHUB_API_KEY:-}" ]; then
  echo "error: CLAWDHUB_API_KEY is not set" >&2
  exit 2
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export ROOT_DIR

if ! command -v clawdhub >/dev/null 2>&1; then
  echo "error: clawdhub CLI not found on PATH (install with: npm i -g clawdhub)" >&2
  exit 2
fi

PACKAGE_VERSION="$(node -p "require('${ROOT_DIR}/package.json').version")"

# Prefer the git tag version (v1.2.3) in CI; fallback to package.json.
VERSION=""
if [ -n "${GITHUB_REF_NAME:-}" ] && [[ "${GITHUB_REF_NAME}" =~ ^v[0-9]+\.[0-9]+\.[0-9]+.*$ ]]; then
  VERSION="${GITHUB_REF_NAME#v}"
  if [ "$VERSION" != "$PACKAGE_VERSION" ]; then
    echo "error: tag version ($VERSION) does not match package.json version ($PACKAGE_VERSION)" >&2
    exit 2
  fi
else
  VERSION="$PACKAGE_VERSION"
fi

export VERSION

# Extract default slug from SKILL.md frontmatter (name: ...)
DEFAULT_SLUG="$(node -e "const fs=require('fs'); const s=fs.readFileSync('SKILL.md','utf8'); const m=s.match(/^name:\s*([^\n]+)$/m); process.stdout.write(m?m[1].trim():'');")"

SLUG="${CLAWDHUB_SLUG:-${DEFAULT_SLUG:-}}"
NAME="${CLAWDHUB_NAME:-Homey}"
TAGS="${CLAWDHUB_TAGS:-latest}"
CHANGELOG="${CLAWDHUB_CHANGELOG:-}"

# If no changelog is provided, try to extract it from CHANGELOG.md for this VERSION.
if [ -z "$CHANGELOG" ] && [ -f "${ROOT_DIR}/CHANGELOG.md" ]; then
  CHANGELOG="$(node - <<'NODE'
const fs = require('fs');
const path = require('path');

const root = process.env.ROOT_DIR;
const version = process.env.VERSION;
const p = path.join(root, 'CHANGELOG.md');
const s = fs.readFileSync(p, 'utf8');

// Extract section under "## <version>" until next "## ".
const re = new RegExp(`^##\\s+${version.replace(/[.*+?^${}()|[\\]\\]/g,'\\\\$&')}\\s*$`, 'm');
const m = s.match(re);
if (!m) process.exit(0);
const start = m.index + m[0].length;
const rest = s.slice(start);
const next = rest.search(/^##\s+/m);
const body = (next === -1 ? rest : rest.slice(0, next)).trim();
process.stdout.write(body);
NODE
)"
fi

if [ -z "$SLUG" ]; then
  echo "error: could not determine slug. Set CLAWDHUB_SLUG or add 'name:' to SKILL.md frontmatter." >&2
  exit 2
fi

echo "clawdhub publish: slug=${SLUG} version=${VERSION} tags=${TAGS}" >&2

# Non-interactive login using token.
clawdhub --no-input login --token "$CLAWDHUB_API_KEY" --no-browser >/dev/null

# Publish the skill folder (repo root contains SKILL.md)
clawdhub --no-input publish "$ROOT_DIR" \
  --slug "$SLUG" \
  --name "$NAME" \
  --version "$VERSION" \
  --changelog "$CHANGELOG" \
  --tags "$TAGS" >/dev/null

echo "ok: published ${SLUG}@${VERSION} (${TAGS})" >&2
```

### scripts/release.js

```javascript
#!/usr/bin/env node

const { execSync } = require('node:child_process');
const fs = require('node:fs');

function run(cmd, opts = {}) {
  return execSync(cmd, { stdio: 'pipe', encoding: 'utf8', ...opts }).trim();
}

function readPkgVersion() {
  const raw = fs.readFileSync('package.json', 'utf8');
  const pkg = JSON.parse(raw);
  return String(pkg.version || '').trim();
}

function runInherit(cmd) {
  execSync(cmd, { stdio: 'inherit' });
}

function fail(msg) {
  console.error(`error: ${msg}`);
  process.exit(1);
}

const bump = process.argv[2];
if (!bump) {
  fail('usage: node scripts/release.js <patch|minor|major|prerelease|x.y.z>');
}

const allowed = new Set(['patch', 'minor', 'major', 'prerelease']);
const isExplicit = /^\d+\.\d+\.\d+.*$/.test(bump);
if (!allowed.has(bump) && !isExplicit) {
  fail('bump must be patch|minor|major|prerelease or an explicit semver like 1.2.3');
}

// Ensure we’re on a branch and working tree is clean.
try {
  const status = run('git status --porcelain');
  if (status) {
    fail('working tree is not clean. Commit or stash changes first.');
  }
} catch (e) {
  fail(`git not available? ${e.message}`);
}

let current;
try {
  current = readPkgVersion();
} catch (e) {
  fail(`failed to read package.json version: ${e.message}`);
}

console.log(`Current version: ${current}`);

// npm version creates a commit + tag (unless --no-git-tag-version, which we do not use).
// It also updates package-lock.json.
try {
  runInherit(`npm version ${bump} -m "Release %s"`);
} catch (e) {
  fail(`npm version failed: ${e.message}`);
}

const next = readPkgVersion();
console.log(`\nVersion bumped: ${current} -> ${next}`);

console.log('\nNext steps:');
console.log('  1) Update CHANGELOG.md (optional but recommended)');
console.log('  2) Push commit + tag:');
console.log('     git push origin HEAD --follow-tags');
console.log('\nTag push triggers the publish-clawdhub workflow.');
```

