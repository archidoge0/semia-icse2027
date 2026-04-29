---
name: ha-ultimate
description: >
  Definitive Home Assistant skill for AI agents. Control 25+ entity domains via REST API
  with safety enforcement, webhooks, inventory generation, and a full CLI wrapper.
  Lights, climate, locks, presence, weather, calendars, notifications, TTS, scripts,
  automations, and more.
metadata: {"openclaw":{"emoji":"🏠","requires":{"env":["HA_URL","HA_TOKEN"],"bins":["curl","jq"]},"optionalBins":["node"],"primaryEnv":"HA_TOKEN","configPaths":["$HOME/.config/homeassistant/config.json",".env"]}}
---

# ha-ultimate — Definitive Home Assistant Skill

Control your smart home via the Home Assistant REST API with safety enforcement, inventory
awareness, and full domain coverage.

## Setup

### 1. Environment Variables

```bash
export HA_URL="http://your-ha-instance:8123"
export HA_TOKEN="your-long-lived-access-token"
```

Or create a `.env` file in the skill directory (auto-loaded by ha.sh):

```env
HA_URL=http://192.168.1.100:8123
HA_TOKEN=eyJ...your-token...
```

The CLI wrapper also checks `$HOME/.config/homeassistant/config.json` as a fallback
(JSON with `url` and `token` keys). Protect this file with restrictive permissions
(`chmod 600`) since it may contain your token.

### 2. Getting a Long-Lived Access Token

1. Open Home Assistant → Profile (bottom left)
2. Scroll to "Long-Lived Access Tokens"
3. Click "Create Token", name it (e.g., "OpenClaw")
4. Copy the token immediately (shown only once)

### 3. Test Connection

```bash
curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/" | jq
```

Or with the CLI wrapper:

```bash
scripts/ha.sh info
```

### 4. Generate Entity Inventory (Recommended, requires Node.js)

**Note:** Node.js is an **optional** dependency, only needed for `inventory.js`.
If Node.js is not available, `ha.sh inventory` falls back to a curl+jq listing.

```bash
node scripts/inventory.js
```

This generates `ENTITIES.md` with all entities organized by domain, including name, area,
and current state. **Read ENTITIES.md before acting on devices** to know what is available.

### 5. Docker / Container Networking

If running inside Docker:
- **Use IP address** (recommended): `http://192.168.1.100:8123`
- **Tailscale**: `http://homeassistant.ts.net:8123`
- **Avoid mDNS** in Docker: `homeassistant.local` often doesn't resolve
- **Nabu Casa**: `https://xxxxx.ui.nabu.casa` (requires subscription)

---

## Safety Rules

This skill implements a **layered safety system** to prevent accidental actions on
security-critical devices.

### Layer 1: Mandatory Confirmation (Agent Behavior)

**Always confirm with the user before performing these actions:**
- **Locks** — locking or unlocking any lock
- **Alarm panels** — arming or disarming
- **Garage doors** — opening or closing (`cover.*` with `device_class: garage`)
- **Security automations** — disabling automations related to security or safety
- **Covers** — opening or closing covers that control physical access (gates, barriers)

Never act on security-sensitive devices without explicit user confirmation.

### Layer 2: Critical Action Workflow

For critical domains (locks, alarm panels, garage doors, covers controlling physical
access), follow this workflow **before executing any command**:

1. **Identify the action as critical** — check if the entity domain is lock, alarm_control_panel, or cover with device_class garage/gate
2. **Inform the user and ask for confirmation** — "⚠️ Opening the garage door is a critical action. Do you want to proceed?"
3. **Wait for explicit confirmation** — "Yes", "OK", "Sure", "Do it", or any affirmative response
4. **Only then execute the command** — never execute first

**Important:** The agent (not the script) is responsible for enforcing this confirmation
flow. The CLI wrapper (`scripts/ha.sh`) checks `blocked_entities.json` as a hard block,
but interactive confirmation must be handled at the agent conversation level before
invoking any command on critical domains.

### Layer 3: Blocked Entities (Optional Configuration)

Users can permanently block entities by listing them in a `blocked_entities.json` file:

```json
{
  "blocked": ["switch.main_breaker", "lock.front_door"],
  "notes": "Main breaker should never be automated. Front door is manual-only."
}
```

**Blocked entities cannot be controlled under any circumstance**, even with user confirmation.
Check this file before executing any action if it exists.

---

## CLI Wrapper

The `scripts/ha.sh` CLI provides easy access to all HA functions:

```bash
# Test connection
scripts/ha.sh info

# List entities
scripts/ha.sh list all          # all entities
scripts/ha.sh list light        # just lights
scripts/ha.sh list switch       # just switches

# Search entities
scripts/ha.sh search kitchen    # find entities by name

# Get/set state
scripts/ha.sh state light.living_room
scripts/ha.sh full light.living_room    # full details with attributes
scripts/ha.sh on light.living_room
scripts/ha.sh on light.living_room 200  # with brightness (0-255)
scripts/ha.sh off light.living_room
scripts/ha.sh toggle switch.fan

# Scenes & scripts
scripts/ha.sh scene movie_night
scripts/ha.sh script goodnight

# Climate
scripts/ha.sh climate climate.thermostat 22

# Dashboard (quick status of everything)
scripts/ha.sh dashboard

# Call any service
scripts/ha.sh call light turn_on '{"entity_id":"light.room","brightness":200}'

# Areas
scripts/ha.sh areas
```

---

## Entity Discovery

### List all entities

```bash
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[].entity_id' | sort
```

### List entities by domain

```bash
# Lights
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("light.")) | "\(.entity_id): \(.state)"'

# Sensors (with units)
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("sensor.")) | "\(.entity_id): \(.state) \(.attributes.unit_of_measurement // "")"'
```

Replace the domain prefix (`switch.`, `light.`, `sensor.`, etc.) to discover entities
in any domain.

### Get single entity state

```bash
curl -s "$HA_URL/api/states/ENTITY_ID" -H "Authorization: Bearer $HA_TOKEN"
```

### Area & Floor Discovery

Use the template API to query areas, floors, and labels.

```bash
# List all areas
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ areas() }}"}'

# Entities in a specific area
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ area_entities(\"kitchen\") }}"}'

# Find which area an entity belongs to
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ area_name(\"light.kitchen\") }}"}'

# List all floors and their areas
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{% for floor in floors() %}{{ floor }}: {{ floor_areas(floor) }}\n{% endfor %}"}'
```

---

## Switches

```bash
# Turn on
curl -s -X POST "$HA_URL/api/services/switch/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "switch.office_lamp"}'

# Turn off
curl -s -X POST "$HA_URL/api/services/switch/turn_off" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "switch.office_lamp"}'

# Toggle
curl -s -X POST "$HA_URL/api/services/switch/toggle" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "switch.office_lamp"}'
```

## Lights

```bash
# Turn on with brightness (percentage)
curl -s -X POST "$HA_URL/api/services/light/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.living_room", "brightness_pct": 80}'

# Turn on with color (RGB)
curl -s -X POST "$HA_URL/api/services/light/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.living_room", "rgb_color": [255, 150, 50]}'

# Turn on with color temperature (mireds, 153-500)
curl -s -X POST "$HA_URL/api/services/light/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.living_room", "color_temp": 300}'

# Turn on with transition (seconds)
curl -s -X POST "$HA_URL/api/services/light/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.living_room", "brightness_pct": 100, "transition": 3}'

# Turn off
curl -s -X POST "$HA_URL/api/services/light/turn_off" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.living_room"}'
```

## Scenes

```bash
curl -s -X POST "$HA_URL/api/services/scene/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "scene.movie_time"}'
```

## Scripts

```bash
# List all scripts
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("script.")) | "\(.entity_id): \(.state)"'

# Run a script
curl -s -X POST "$HA_URL/api/services/script/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "script.bedtime_routine"}'

# Run a script with variables
curl -s -X POST "$HA_URL/api/services/script/bedtime_routine" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"variables": {"brightness": 20, "delay_minutes": 5}}'
```

## Automations

```bash
# List all automations
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("automation.")) | "\(.entity_id): \(.state)"'

# Trigger an automation
curl -s -X POST "$HA_URL/api/services/automation/trigger" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "automation.morning_routine"}'

# Enable / Disable automation
curl -s -X POST "$HA_URL/api/services/automation/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "automation.morning_routine"}'

curl -s -X POST "$HA_URL/api/services/automation/turn_off" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "automation.morning_routine"}'
```

## Climate Control

```bash
# Get thermostat state
curl -s "$HA_URL/api/states/climate.thermostat" -H "Authorization: Bearer $HA_TOKEN" \
  | jq '{state: .state, current_temp: .attributes.current_temperature, target_temp: .attributes.temperature}'

# Set temperature
curl -s -X POST "$HA_URL/api/services/climate/set_temperature" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "climate.thermostat", "temperature": 22}'

# Set HVAC mode (heat, cool, auto, off)
curl -s -X POST "$HA_URL/api/services/climate/set_hvac_mode" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "climate.thermostat", "hvac_mode": "auto"}'

# Set preset mode (away, home, sleep, etc.)
curl -s -X POST "$HA_URL/api/services/climate/set_preset_mode" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "climate.thermostat", "preset_mode": "away"}'
```

## Covers (Blinds, Garage Doors)

**Safety:** Confirm with the user before opening/closing garage doors or gates.

```bash
# Open
curl -s -X POST "$HA_URL/api/services/cover/open_cover" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "cover.garage_door"}'

# Close
curl -s -X POST "$HA_URL/api/services/cover/close_cover" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "cover.garage_door"}'

# Set position (0 = closed, 100 = open)
curl -s -X POST "$HA_URL/api/services/cover/set_cover_position" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "cover.blinds", "position": 50}'

# Stop
curl -s -X POST "$HA_URL/api/services/cover/stop_cover" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "cover.blinds"}'
```

## Locks

**Safety:** Always confirm with the user before locking/unlocking.

```bash
# Lock
curl -s -X POST "$HA_URL/api/services/lock/lock" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "lock.front_door"}'

# Unlock
curl -s -X POST "$HA_URL/api/services/lock/unlock" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "lock.front_door"}'
```

## Fans

```bash
# Turn on with speed percentage
curl -s -X POST "$HA_URL/api/services/fan/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "fan.bedroom", "percentage": 50}'

# Turn off
curl -s -X POST "$HA_URL/api/services/fan/turn_off" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "fan.bedroom"}'
```

## Media Players

```bash
# Play/pause
curl -s -X POST "$HA_URL/api/services/media_player/media_play_pause" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "media_player.living_room_tv"}'

# Set volume (0.0 to 1.0)
curl -s -X POST "$HA_URL/api/services/media_player/volume_set" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "media_player.living_room_tv", "volume_level": 0.5}'

# Play media
curl -s -X POST "$HA_URL/api/services/media_player/play_media" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "media_player.tv", "media_content_id": "https://example.com/stream", "media_content_type": "music"}'
```

## Vacuum

```bash
# Start cleaning
curl -s -X POST "$HA_URL/api/services/vacuum/start" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "vacuum.robot"}'

# Return to dock
curl -s -X POST "$HA_URL/api/services/vacuum/return_to_base" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "vacuum.robot"}'
```

## Alarm Control Panel

**Safety:** Always confirm with the user before arming/disarming.

```bash
# Arm (home mode)
curl -s -X POST "$HA_URL/api/services/alarm_control_panel/alarm_arm_home" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "alarm_control_panel.home"}'

# Arm (away mode)
curl -s -X POST "$HA_URL/api/services/alarm_control_panel/alarm_arm_away" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "alarm_control_panel.home"}'

# Disarm (requires code if configured)
curl -s -X POST "$HA_URL/api/services/alarm_control_panel/alarm_disarm" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "alarm_control_panel.home", "code": "1234"}'
```

## Notifications

```bash
# List available notification targets
curl -s "$HA_URL/api/services" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.domain == "notify") | .services | keys[]' | sort

# Send a notification to a mobile device
curl -s -X POST "$HA_URL/api/services/notify/mobile_app_phone" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Front door opened", "title": "Home Alert"}'

# Send to all devices (default notify service)
curl -s -X POST "$HA_URL/api/services/notify/notify" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "System alert", "title": "Home Assistant"}'
```

Replace `mobile_app_phone` with the actual service name from the list command.

## Person & Presence

```bash
# Who is home?
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("person.")) | "\(.attributes.friendly_name // .entity_id): \(.state)"'

# Device tracker locations
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("device_tracker.")) | "\(.entity_id): \(.state)"'
```

States: `home`, `not_home`, or a zone name.

## Weather

```bash
# Current weather
curl -s "$HA_URL/api/states/weather.home" -H "Authorization: Bearer $HA_TOKEN" \
  | jq '{state: .state, temperature: .attributes.temperature, humidity: .attributes.humidity, wind_speed: .attributes.wind_speed}'

# Get forecast (daily)
curl -s -X POST "$HA_URL/api/services/weather/get_forecasts" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "weather.home", "type": "daily"}'

# Get forecast (hourly)
curl -s -X POST "$HA_URL/api/services/weather/get_forecasts" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "weather.home", "type": "hourly"}'
```

## Input Helpers

```bash
# Toggle an input boolean
curl -s -X POST "$HA_URL/api/services/input_boolean/toggle" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "input_boolean.guest_mode"}'

# Set input number
curl -s -X POST "$HA_URL/api/services/input_number/set_value" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "input_number.target_temperature", "value": 72}'

# Set input select
curl -s -X POST "$HA_URL/api/services/input_select/select_option" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "input_select.house_mode", "option": "Away"}'

# Set input text
curl -s -X POST "$HA_URL/api/services/input_text/set_value" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "input_text.welcome_message", "value": "Welcome home!"}'

# Set input datetime
curl -s -X POST "$HA_URL/api/services/input_datetime/set_datetime" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "input_datetime.alarm_time", "time": "07:30:00"}'
```

## Calendar

```bash
# List all calendars
curl -s "$HA_URL/api/calendars" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[].entity_id'

# Get upcoming events (next 7 days)
START=$(date -u +%Y-%m-%dT%H:%M:%S.000Z)
END=$(date -u -d "+7 days" +%Y-%m-%dT%H:%M:%S.000Z 2>/dev/null || date -u -v+7d +%Y-%m-%dT%H:%M:%S.000Z)
curl -s "$HA_URL/api/calendars/calendar.personal?start=$START&end=$END" \
  -H "Authorization: Bearer $HA_TOKEN" \
  | jq '[.[] | {summary: .summary, start: .start.dateTime, end: .end.dateTime}]'
```

## Text-to-Speech

```bash
curl -s -X POST "$HA_URL/api/services/tts/speak" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "tts.google_en", "media_player_entity_id": "media_player.living_room_speaker", "message": "Dinner is ready"}'
```

Replace `tts.google_en` with your TTS entity and the media player with the target speaker.

---

## Call Any Service

The general pattern for any HA service:

```bash
curl -s -X POST "$HA_URL/api/services/{domain}/{service}" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "domain.entity_name", ...}'
```

### Batch operations

Control multiple entities in one call by passing an array of entity IDs:

```bash
curl -s -X POST "$HA_URL/api/services/light/turn_off" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": ["light.living_room", "light.kitchen", "light.bedroom"]}'
```

---

## Template Evaluation

The `/api/template` endpoint evaluates Jinja2 templates server-side. Useful for computed
queries that go beyond simple state reads.

```bash
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "TEMPLATE_STRING"}'
```

### Examples

```bash
# Count entities by domain
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ states.light | list | count }} lights"}'

# List all entities that are "on"
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ states | selectattr(\"state\", \"eq\", \"on\") | map(attribute=\"entity_id\") | list }}"}'

# Entities in an area filtered by domain
curl -s -X POST "$HA_URL/api/template" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"template": "{{ area_entities(\"kitchen\") | select(\"match\", \"light.\") | list }}"}'
```

Available template functions: `states()`, `is_state()`, `state_attr()`, `areas()`,
`area_entities()`, `area_name()`, `floors()`, `floor_areas()`, `labels()`,
`label_entities()`, `devices()`, `device_entities()`, `now()`, `relative_time()`.

---

## History & Logbook

### Entity state history

```bash
# Last 24 hours for a specific entity
curl -s "$HA_URL/api/history/period?filter_entity_id=sensor.temperature" \
  -H "Authorization: Bearer $HA_TOKEN" \
  | jq '.[0] | [.[] | {state: .state, last_changed: .last_changed}]'

# Specific time range (ISO 8601)
curl -s "$HA_URL/api/history/period/2025-01-15T00:00:00Z?end_time=2025-01-15T23:59:59Z&filter_entity_id=sensor.temperature" \
  -H "Authorization: Bearer $HA_TOKEN" \
  | jq '.[0]'
```

### Logbook

```bash
# Recent logbook entries
curl -s "$HA_URL/api/logbook" -H "Authorization: Bearer $HA_TOKEN" \
  | jq '.[:10]'

# Logbook for a specific entity
curl -s "$HA_URL/api/logbook?entity=light.living_room" \
  -H "Authorization: Bearer $HA_TOKEN" \
  | jq '.[:10] | [.[] | {name: .name, message: .message, when: .when}]'
```

---

## Dashboard Overview

Quick status of all active devices:

```bash
# All lights that are on
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("light.")) | select(.state == "on") | .entity_id'

# All open doors/windows (binary sensors)
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("binary_sensor.")) | select(.state == "on") | select(.attributes.device_class == "door" or .attributes.device_class == "window") | .entity_id'

# Temperature sensors
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("sensor.")) | select(.attributes.device_class == "temperature") | "\(.attributes.friendly_name // .entity_id): \(.state)\(.attributes.unit_of_measurement // "")"'

# Climate summary
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("climate.")) | "\(.attributes.friendly_name // .entity_id): \(.state), current: \(.attributes.current_temperature)°, target: \(.attributes.temperature)°"'

# Lock status
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("lock.")) | "\(.attributes.friendly_name // .entity_id): \(.state)"'

# Who is home
curl -s "$HA_URL/api/states" -H "Authorization: Bearer $HA_TOKEN" \
  | jq -r '.[] | select(.entity_id | startswith("person.")) | "\(.attributes.friendly_name // .entity_id): \(.state)"'
```

---

## Inbound Webhooks (HA → Agent)

To receive events from Home Assistant automations:

### 1. Define REST Command in HA

```yaml
# configuration.yaml
rest_command:
  notify_agent:
    url: "https://your-agent-url/webhook/home-assistant"
    method: POST
    headers:
      Authorization: "Bearer {{ webhook_secret }}"
      Content-Type: "application/json"
    payload: '{"event": "{{ event }}", "area": "{{ area }}", "entity": "{{ entity }}"}'
```

### 2. Create HA Automation with Webhook Action

```yaml
# automations.yaml
- alias: "Notify agent on motion"
  trigger:
    - platform: state
      entity_id: binary_sensor.motion_hallway
      to: "on"
  action:
    - service: rest_command.notify_agent
      data:
        event: motion_detected
        area: hallway
        entity: binary_sensor.motion_hallway
```

### 3. Handle in Agent

The agent receives the webhook POST and can notify the user or take action based on
the event type and data.

For complete webhook setup, see [references/webhooks.md](references/webhooks.md).

---

## Error Handling

### Check API connectivity

```bash
curl -s -o /dev/null -w "%{http_code}" "$HA_URL/api/" \
  -H "Authorization: Bearer $HA_TOKEN"
# Expect: 200
```

### Verify entity exists before acting

```bash
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" \
  "$HA_URL/api/states/light.nonexistent" \
  -H "Authorization: Bearer $HA_TOKEN")
# 200 = exists, 404 = not found
```

### HTTP status codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad request (malformed JSON or invalid service data) |
| 401 | Unauthorized (bad or missing token) |
| 404 | Entity or endpoint not found |
| 405 | Method not allowed (wrong HTTP method) |
| 503 | Home Assistant is starting up or unavailable |

### Response Format

Service calls return an array of state objects for affected entities:

```json
[{"entity_id": "light.living_room", "state": "on", "attributes": {...}, "last_changed": "..."}]
```

- Successful call with no state change: returns `[]` (empty array)
- State read (`/api/states/...`): returns a single state object
- Errors: returns `{"message": "..."}` with an HTTP error code

For more troubleshooting, see [references/troubleshooting.md](references/troubleshooting.md).

---

## Entity Domains

| Domain | Examples |
|--------|----------|
| `switch.*` | Smart plugs, generic switches |
| `light.*` | Lights (Hue, LIFX, etc.) |
| `scene.*` | Pre-configured scenes |
| `script.*` | Reusable action sequences |
| `automation.*` | Automations |
| `climate.*` | Thermostats, AC units |
| `cover.*` | Blinds, garage doors, gates |
| `lock.*` | Smart locks |
| `fan.*` | Fans, ventilation |
| `media_player.*` | TVs, speakers, streaming devices |
| `vacuum.*` | Robot vacuums |
| `alarm_control_panel.*` | Security systems |
| `notify.*` | Notification targets |
| `person.*` | People / presence tracking |
| `device_tracker.*` | Device locations |
| `weather.*` | Weather conditions and forecasts |
| `calendar.*` | Calendar events |
| `tts.*` | Text-to-speech engines |
| `sensor.*` | Temperature, humidity, power, etc. |
| `binary_sensor.*` | Motion, door/window, presence |
| `input_boolean.*` | Virtual toggles |
| `input_number.*` | Numeric sliders |
| `input_select.*` | Dropdown selectors |
| `input_text.*` | Text inputs |
| `input_datetime.*` | Date/time inputs |

---

## Notes

- API returns JSON by default
- Long-lived tokens don't expire — store securely
- Test entity IDs with the list command first
- For locks, alarms, and garage doors — always confirm actions with the user
- Use `scripts/inventory.js` to generate a full entity map before first use
- Check `blocked_entities.json` if it exists before acting on any entity
- For complete API reference, see [references/api.md](references/api.md)

## [Additional Markdown]

### README.md

# 🏠 ha-ultimate — Definitive Home Assistant Skill

The most comprehensive Home Assistant skill for AI agents. Control 25+ entity domains
via REST API with safety enforcement, entity inventory generation, a CLI wrapper,
webhook support, and complete documentation.

[![ClawHub](https://img.shields.io/badge/ClawHub-ha--ultimate-blue)](https://clawhub.ai/skills/ha-ultimate)

Works with [OpenClaw](https://github.com/openclaw/openclaw),
[Claude Code](https://docs.anthropic.com/en/docs/claude-code),
[Cursor](https://cursor.com), and any tool supporting the
[SKILL.md](https://agentskills.io) standard.

## Features

| Category | What you get |
|----------|-------------|
| **25+ domains** | Lights, switches, climate, locks, covers, fans, media, vacuum, alarm, notifications, presence, weather, calendar, TTS, input helpers, sensors, scenes, scripts, automations |
| **Safety system** | Layered: mandatory confirmation rules + blocked entities file |
| **CLI wrapper** | `scripts/ha.sh` — one-liner commands for everything |
| **Entity inventory** | `scripts/inventory.js` — generates full ENTITIES.md with areas |
| **Webhooks** | Bidirectional HA ↔ Agent communication |
| **Dashboard** | Quick status command for presence, lights, temps, locks, doors |
| **Templates** | Jinja2 template evaluation via /api/template |
| **History** | Entity state history and logbook queries |
| **Batch ops** | Control multiple entities in a single API call |
| **Error handling** | HTTP status codes, entity verification, troubleshooting guide |

## Quick Start

```bash
# 1. Set credentials
export HA_URL="http://192.168.1.100:8123"
export HA_TOKEN="your-long-lived-access-token"

# 2. Test connection
scripts/ha.sh info

# 3. Generate entity inventory
node scripts/inventory.js

# 4. Start controlling
scripts/ha.sh on light.living_room
scripts/ha.sh dashboard
```

## File Structure

```
homeassistant/
├── SKILL.md                     # Main skill (read by AI agents)
├── README.md                    # This file
├── _meta.json                   # Skill metadata
├── ENTITIES.md                  # Generated entity inventory (after running inventory.js)
├── blocked_entities.json        # Optional: entities to block from automation
├── .env                         # Optional: HA_URL and HA_TOKEN
├── scripts/
│   ├── ha.sh                    # CLI wrapper for all HA operations
│   └── inventory.js             # Entity inventory generator (Node.js)
└── references/
    ├── api.md                   # REST API reference
    ├── webhooks.md              # Webhook setup guide (HA → Agent)
    └── troubleshooting.md       # Common issues and solutions
```

## Credits & Acknowledgments

This skill was created by analyzing and combining the best features from **four
published ClawHub skills** plus a personal skill. Each brought unique strengths
that made the whole greater than the sum of its parts.

| Skill | Author | Version | Key Contributions |
|-------|--------|---------|-------------------|
| **[home-assistant](https://clawhub.ai)** | `kn739j7n05pt...` | 1.0.0 | CLI wrapper (ha.sh), webhook support (HA → Agent), config file pattern |
| **[homeassistant-cli](https://clawhub.ai)** | `kn76s8zyvh2p...` | 1.0.0 | Event monitoring concepts, output format flexibility, troubleshooting docs, auto-completion reference |
| **[homeassistant-skill](https://clawhub.ai)** | [anotb](https://github.com/anotb/homeassistant-skill) | 2.1.0 | **Primary base** — 25 entity domains, template API, history/logbook, area discovery, batch operations, dashboard overview, safety rules, error handling |
| **[moltbot-ha](https://clawhub.ai)** | [iamvaleriofantozzi](https://github.com/iamvaleriofantozzi/moltbot-ha) | 0.1.1 | Mechanical safety system (3 levels), blocked/allowed entities with wildcards, action logging concept, Docker networking docs |
| **mia personal** | Paco | custom | Entity inventory generator (inventory.js), .env configuration pattern |

### How this skill was built

A detailed feature-by-feature comparison of all five source skills was performed
to identify the strengths and gaps of each. The comparison table is included as
`ha-skills-comparison.html` in the project documentation. From that analysis:

- **S3 (homeassistant-skill by anotb)** was selected as the base due to its
  unmatched domain coverage (25 domains) and comprehensive API documentation
- **S4 (moltbot-ha)** inspired the safety architecture and blocked entities concept
- **S1 (home-assistant)** provided the CLI wrapper pattern and webhook documentation
- **S2 (homeassistant-cli)** contributed troubleshooting patterns and format flexibility
- **S5 (mia personal)** provided the inventory generator and .env configuration approach

## License

MIT — See individual source projects for their respective licenses.

## Links

- [Home Assistant REST API Docs](https://developers.home-assistant.io/docs/api/rest/)
- [OpenClaw](https://github.com/openclaw/openclaw)
- [ClawHub](https://clawhub.ai)
- [SKILL.md Standard](https://agentskills.io)

### references/api.md

# Home Assistant REST API Reference

## Authentication

All requests require the `Authorization` header:

```
Authorization: Bearer <long-lived-access-token>
```

## Base Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/` | GET | API status and HA version |
| `/api/config` | GET | Current configuration |
| `/api/states` | GET | All entity states |
| `/api/states/<entity_id>` | GET | Single entity state |
| `/api/states/<entity_id>` | POST | Set entity state |
| `/api/services` | GET | Available services |
| `/api/services/<domain>/<service>` | POST | Call a service |
| `/api/events` | GET | Available events |
| `/api/events/<event_type>` | POST | Fire an event |
| `/api/history/period/<timestamp>` | GET | State history |
| `/api/logbook/<timestamp>` | GET | Logbook entries |
| `/api/template` | POST | Evaluate Jinja2 template |
| `/api/calendars` | GET | List calendars |
| `/api/calendars/<entity_id>` | GET | Calendar events (with start/end params) |

## Service Call Pattern

```bash
curl -s -X POST "$HA_URL/api/services/{domain}/{service}" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "domain.entity_name", ...additional_params}'
```

## Common Services

### Lights

```bash
# Turn on with all options
POST /api/services/light/turn_on
{
  "entity_id": "light.living_room",
  "brightness": 255,           # 0-255 (absolute)
  "brightness_pct": 100,       # 0-100 (percentage)
  "color_temp": 370,           # Mireds (153=cold, 500=warm)
  "rgb_color": [255, 0, 0],   # RGB array
  "transition": 2              # Seconds for gradual change
}
```

### Climate

```bash
POST /api/services/climate/set_temperature
{
  "entity_id": "climate.thermostat",
  "temperature": 22,
  "hvac_mode": "heat"  # heat, cool, auto, off
}

POST /api/services/climate/set_preset_mode
{
  "entity_id": "climate.thermostat",
  "preset_mode": "away"  # away, home, sleep
}
```

### Media Player

```bash
POST /api/services/media_player/volume_set
{"entity_id": "media_player.tv", "volume_level": 0.5}

POST /api/services/media_player/play_media
{
  "entity_id": "media_player.tv",
  "media_content_id": "https://example.com/stream",
  "media_content_type": "music"
}
```

### Covers

```bash
POST /api/services/cover/set_cover_position
{"entity_id": "cover.blinds", "position": 50}  # 0=closed, 100=open
```

## Template API

The template endpoint evaluates Jinja2 templates server-side:

```bash
POST /api/template
{"template": "{{ states('light.living_room') }}"}
```

### Available Template Functions

| Function | Description |
|----------|-------------|
| `states()` | Get entity state |
| `is_state(entity, value)` | Check if entity is in state |
| `state_attr(entity, attr)` | Get entity attribute |
| `areas()` | List all area IDs |
| `area_entities(area)` | Entities in an area |
| `area_name(entity)` | Area name for an entity |
| `floors()` | List all floor IDs |
| `floor_areas(floor)` | Areas on a floor |
| `labels()` | List all labels |
| `label_entities(label)` | Entities with a label |
| `devices()` | List all device IDs |
| `device_entities(device)` | Entities for a device |
| `now()` | Current datetime |
| `relative_time(timestamp)` | Human-readable relative time |

## Batch Operations

Control multiple entities in one call:

```json
{"entity_id": ["light.room1", "light.room2", "light.room3"]}
```

## State Object Structure

```json
{
  "entity_id": "light.living_room",
  "state": "on",
  "attributes": {
    "friendly_name": "Living Room Light",
    "brightness": 254,
    "color_temp": 370,
    "supported_features": 44
  },
  "last_changed": "2025-01-15T10:30:00.000Z",
  "last_updated": "2025-01-15T10:30:00.000Z"
}
```

### references/troubleshooting.md

# Troubleshooting

## Connection Issues

### Cannot connect to Home Assistant

**Symptoms:**
```
curl: (7) Failed to connect to homeassistant.local port 8123
```

**Solutions:**

1. **Verify HA is running:**
   ```bash
   curl -s "$HA_URL/api/" -H "Authorization: Bearer $HA_TOKEN"
   # Should return: {"message": "API running."}
   ```

2. **Check URL format:**
   ```bash
   echo $HA_URL
   # Must include protocol: http://192.168.1.100:8123
   # NOT just: 192.168.1.100:8123
   ```

3. **Use IP instead of hostname** (especially in Docker):
   ```bash
   # Instead of: http://homeassistant.local:8123
   # Use:        http://192.168.1.100:8123
   ```

4. **Check firewall:**
   ```bash
   # Port 8123 must be accessible
   nc -zv 192.168.1.100 8123
   ```

### SSL Certificate Errors

**Symptoms:**
```
SSL: CERTIFICATE_VERIFY_FAILED
```

**Solutions:**

1. **Skip verification (self-signed certs):**
   ```bash
   curl -sk "$HA_URL/api/" -H "Authorization: Bearer $HA_TOKEN"
   ```

2. **Provide certificate:**
   ```bash
   curl --cacert /path/to/cert.pem "$HA_URL/api/" -H "Authorization: Bearer $HA_TOKEN"
   ```

### Docker / Container Networking

If running inside Docker and can't reach Home Assistant:

- **Use IP address** (recommended): `http://192.168.1.100:8123`
- **Tailscale**: `http://homeassistant.ts.net:8123`
- **mDNS doesn't work in Docker**: `homeassistant.local` won't resolve
- **Host network mode**: Add `--network host` to Docker run command
- **Nabu Casa**: `https://xxxxx.ui.nabu.casa` (cloud access)

## Authentication Issues

### 401 Unauthorized

**Symptoms:**
```json
{"message": "Invalid access token or no access token supplied"}
```

**Solutions:**

1. **Check token is set:**
   ```bash
   echo ${HA_TOKEN:0:20}...
   # Should show first 20 chars of your token
   ```

2. **Verify it's a Long-Lived Access Token** (not a session token):
   - Go to HA → Profile → Long-Lived Access Tokens
   - Create a new one if needed

3. **Check for extra whitespace or newlines:**
   ```bash
   echo -n "$HA_TOKEN" | wc -c
   # Should be consistent length, no extra chars
   ```

4. **Token may have been revoked:**
   - Check HA → Profile → Long-Lived Access Tokens
   - Regenerate if not listed

5. **Test with explicit token:**
   ```bash
   curl -s "$HA_URL/api/" -H "Authorization: Bearer YOUR_TOKEN_HERE"
   ```

## Entity Issues

### Entity Not Found (404)

**Symptoms:**
```json
{"message": "Entity not found"}
```

**Solutions:**

1. **List all entities to find correct ID:**
   ```bash
   scripts/ha.sh list all | grep -i kitchen
   ```

2. **Entity naming rules:**
   - Always lowercase: `light.living_room` not `Light.Living_Room`
   - Underscores, not hyphens: `light.living_room` not `light.living-room`
   - Format: `domain.object_id`

3. **Entity may have been renamed or removed:**
   ```bash
   # Regenerate inventory to see current entities
   node scripts/inventory.js
   ```

### Service Not Found

**Symptoms:**
```json
{"message": "Service not found"}
```

**Solutions:**

1. **Check service format** — domain first, then service:
   - Correct: `light/turn_on`
   - Wrong: `turn_on/light`

2. **List available services:**
   ```bash
   curl -s "$HA_URL/api/services" -H "Authorization: Bearer $HA_TOKEN" \
     | jq -r '.[] | "\(.domain): \(.services | keys | join(", "))"'
   ```

3. **Verify service data format:**
   ```bash
   # entity_id must be a string or array of strings
   # Additional params depend on the service
   ```

## Timeout Issues

**Symptoms:**
```
curl: (28) Operation timed out
```

**Solutions:**

1. **Increase curl timeout:**
   ```bash
   curl -s --connect-timeout 10 --max-time 30 "$HA_URL/api/states" \
     -H "Authorization: Bearer $HA_TOKEN"
   ```

2. **Check network latency:**
   ```bash
   ping -c 3 192.168.1.100
   ```

3. **HA may be overloaded** — check HA system logs

## Common Gotchas

- **Case sensitivity**: Entity IDs are case-sensitive
- **Underscores vs hyphens**: Entity IDs use underscores, not hyphens
- **Domain prefix required**: Always use `domain.entity` format
- **brightness vs brightness_pct**: Raw value (0-255) vs percentage (0-100)
- **color_temp in mireds**: Lower = cooler (153), higher = warmer (500)
- **volume_level**: Float 0.0 to 1.0, not percentage
- **Batch entity_id**: Use JSON array `["light.a", "light.b"]`, not comma-separated string
- **Template API**: Returns plain text, not JSON (unless template outputs JSON)
- **History API**: Returns array of arrays — first index is always 0 for single entity

### references/webhooks.md

# Webhooks — HA → Agent Communication

This guide covers setting up bidirectional communication where Home Assistant sends
events to your AI agent via webhooks.

## Overview

While the REST API enables **Agent → HA** communication (controlling devices), webhooks
enable **HA → Agent** communication (reacting to events). This allows your agent to:

- Receive motion alerts and respond
- Get notified when doors/windows open
- React to automation triggers
- Process sensor threshold alerts

## Setup

### 1. Define REST Commands in HA

Add to your `configuration.yaml`:

```yaml
rest_command:
  notify_agent:
    url: "https://your-agent-url/webhook/home-assistant"
    method: POST
    headers:
      Authorization: "Bearer YOUR_WEBHOOK_SECRET"
      Content-Type: "application/json"
    payload: >-
      {
        "event": "{{ event }}",
        "entity": "{{ entity }}",
        "area": "{{ area }}",
        "state": "{{ state }}",
        "timestamp": "{{ now().isoformat() }}"
      }
```

### 2. Create Automations That Trigger Webhooks

```yaml
# Motion detected
- alias: "Agent: Motion Alert"
  trigger:
    - platform: state
      entity_id: binary_sensor.motion_hallway
      to: "on"
  action:
    - service: rest_command.notify_agent
      data:
        event: motion_detected
        entity: binary_sensor.motion_hallway
        area: hallway
        state: "on"

# Door opened
- alias: "Agent: Door Alert"
  trigger:
    - platform: state
      entity_id: binary_sensor.front_door
      to: "on"
  action:
    - service: rest_command.notify_agent
      data:
        event: door_opened
        entity: binary_sensor.front_door
        area: entrance
        state: "open"

# Temperature threshold
- alias: "Agent: Temperature Alert"
  trigger:
    - platform: numeric_state
      entity_id: sensor.living_room_temperature
      above: 30
  action:
    - service: rest_command.notify_agent
      data:
        event: temperature_high
        entity: sensor.living_room_temperature
        area: living_room
        state: "{{ states('sensor.living_room_temperature') }}"
```

### 3. Webhook Payload Format

The agent receives a JSON payload like:

```json
{
  "event": "motion_detected",
  "entity": "binary_sensor.motion_hallway",
  "area": "hallway",
  "state": "on",
  "timestamp": "2025-01-15T10:30:00+00:00"
}
```

## Security

- Use HTTPS for the webhook URL
- Include an Authorization header with a secret token
- Validate the token on the agent side before processing
- Consider IP whitelisting if your HA instance has a static IP

## Troubleshooting

- **Webhook not firing**: Check HA automations log for errors
- **Connection refused**: Ensure the agent URL is reachable from HA's network
- **Timeout**: HA has a 10-second timeout for REST commands by default
- **SSL errors**: Add `verify_ssl: false` to rest_command if using self-signed certs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "titunito",
  "slug": "ha-ultimate",
  "displayName": "Home Assistant",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771245425172,
    "commit": "https://github.com/openclaw/skills/commit/134f128e1cbfbf07b33b528ebe1a7644423b3be9"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771242550527,
      "commit": "https://github.com/openclaw/skills/commit/c838995a1c67e4c8b109601adb6f59c17327deab"
    }
  ]
}
```

### ha-skills-comparison-v2.html

```html
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Comparativa Skills Home Assistant — con skill definitiva</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #0f1117; color: #e0e0e0; padding: 24px; }
  h1 { color: #fff; margin-bottom: 8px; font-size: 1.6rem; }
  .subtitle { color: #888; margin-bottom: 24px; font-size: 0.95rem; }
  .legend { display: flex; gap: 20px; margin-bottom: 20px; flex-wrap: wrap; }
  .legend span { display: flex; align-items: center; gap: 6px; font-size: 0.85rem; color: #aaa; }
  .legend .dot { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
  .dot.yes { background: #22c55e; }
  .dot.partial { background: #f59e0b; }
  .dot.no { background: #ef4444; }
  .dot.unique { background: #8b5cf6; }
  .dot.new { background: #06b6d4; }

  .table-wrap { overflow-x: auto; border-radius: 12px; border: 1px solid #2a2d35; }
  table { width: 100%; border-collapse: collapse; min-width: 1100px; }
  th, td { padding: 10px 12px; text-align: left; border-bottom: 1px solid #1e2028; font-size: 0.82rem; }
  th { background: #1a1d26; color: #94a3b8; font-weight: 600; position: sticky; top: 0; z-index: 2; }
  th:first-child { min-width: 200px; }
  td:first-child { font-weight: 500; color: #c8d0db; white-space: nowrap; }
  tr:hover td { background: #1a1d26; }

  .y { color: #22c55e; font-weight: 600; }
  .n { color: #555; }
  .p { color: #f59e0b; }
  .u { color: #8b5cf6; font-weight: 600; }

  /* New skill column highlight */
  .col-new { background: #0c1a2a !important; min-width: 140px; }
  th.col-new { background: #0f2340 !important; color: #38bdf8; }
  .new-y { color: #22c55e; font-weight: 700; }

  .section-header td { background: #12141c; font-weight: 700; color: #60a5fa; font-size: 0.9rem; letter-spacing: 0.5px; border-top: 2px solid #2a3a5a; }

  .winner-badge { display: inline-block; background: linear-gradient(135deg, #06b6d422, #06b6d411); border: 1px solid #06b6d444; border-radius: 6px; padding: 4px 12px; color: #38bdf8; font-size: 0.85rem; font-weight: 600; }
  .source-badge { display: inline-block; background: #1e1e2e; border: 1px solid #333; border-radius: 4px; padding: 2px 8px; color: #888; font-size: 0.75rem; margin: 1px 2px; }

  .summary { background: #1a1d26; border: 1px solid #2a2d35; border-radius: 12px; padding: 20px; margin-top: 24px; line-height: 1.7; }
  .summary h3 { color: #60a5fa; margin-bottom: 8px; }
  .summary p { color: #bbb; margin-bottom: 12px; }
  .summary strong { color: #e0e0e0; }
  ul { padding-left: 20px; margin: 8px 0; }
  li { color: #bbb; margin: 4px 0; }

  .credit-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 12px; margin: 16px 0; }
  .credit-card { background: #12141c; border: 1px solid #2a2d35; border-radius: 8px; padding: 14px; }
  .credit-card h4 { color: #94a3b8; font-size: 0.85rem; margin-bottom: 6px; }
  .credit-card .contrib { color: #22c55e; font-size: 0.82rem; }
</style>
</head>
<body>

<h1>🏠 Comparativa Skills Home Assistant — Edición Definitiva</h1>
<p class="subtitle">4 skills de ClawHub + 1 personal + <span class="winner-badge">🆕 homeassistant v1.0.0</span> — Febrero 2026</p>

<div class="legend">
  <span><span class="dot yes"></span> Soportado</span>
  <span><span class="dot partial"></span> Parcial</span>
  <span><span class="dot no"></span> No soportado</span>
  <span><span class="dot unique"></span> Único en esa skill</span>
  <span><span class="dot new"></span> Columna skill definitiva</span>
</div>

<div class="table-wrap">
<table>
<thead>
<tr>
  <th>Funcionalidad</th>
  <th>S1: home-assistant<br><small>v1.0.0</small></th>
  <th>S2: homeassistant-cli<br><small>v1.0.0</small></th>
  <th>S3: homeassistant-skill<br><small>v2.1.0 (anotb)</small></th>
  <th>S4: moltbot-ha<br><small>v0.1.1</small></th>
  <th>S5: mia personal<br><small>(fork S3)</small></th>
  <th class="col-new">🆕 homeassistant<br><small>v1.0.0 DEFINITIVA</small></th>
</tr>
</thead>
<tbody>

<!-- GENERAL -->
<tr class="section-header"><td colspan="7">⚙️ ARQUITECTURA Y DEPENDENCIAS</td></tr>
<tr>
  <td>Enfoque</td>
  <td>curl + jq + bash</td>
  <td>hass-cli (Python)</td>
  <td>curl + jq (raw API)</td>
  <td>moltbot-ha (Python)</td>
  <td>curl + jq + Node.js</td>
  <td class="col-new">curl + jq + bash + Node.js</td>
</tr>
<tr>
  <td>Dependencias mínimas</td>
  <td class="y">✅</td>
  <td class="p">pip/brew</td>
  <td class="y">✅</td>
  <td class="p">uv/pip</td>
  <td class="p">+ Node.js</td>
  <td class="col-new new-y">✅ curl+jq (Node opcional)</td>
</tr>
<tr>
  <td>CLI wrapper</td>
  <td class="y">✅ ha.sh</td>
  <td class="y">✅ hass-cli</td>
  <td class="n">❌</td>
  <td class="y">✅ moltbot-ha</td>
  <td class="n">❌</td>
  <td class="col-new new-y">✅ ha.sh mejorado</td>
</tr>
<tr>
  <td>Configuración</td>
  <td>JSON + env</td>
  <td>Env vars</td>
  <td>Env vars</td>
  <td>TOML + env</td>
  <td>Env + .env</td>
  <td class="col-new new-y">✅ .env + JSON + env</td>
</tr>

<!-- DOMINIOS -->
<tr class="section-header"><td colspan="7">💡 DOMINIOS DE ENTIDAD</td></tr>
<tr>
  <td>Lights (on/off/brightness)</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Lights — color RGB + temp + transition</td>
  <td class="n">❌</td><td class="p">parcial</td><td class="y">✅ (sin transition)</td><td class="p">parcial</td><td class="y">✅</td>
  <td class="col-new new-y">✅ RGB + temp + transition</td>
</tr>
<tr>
  <td>Switches</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Scenes</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Scripts (+ con variables)</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅ + vars</td><td class="y">✅ + JSON</td><td class="y">✅ + vars</td>
  <td class="col-new new-y">✅ + variables</td>
</tr>
<tr>
  <td>Automations (trigger/on/off)</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Climate (temp + HVAC + preset)</td>
  <td class="p">solo temp</td><td class="y">✅</td><td class="y">✅ temp+HVAC</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅ temp + HVAC + preset</td>
</tr>
<tr>
  <td>Covers (+ set position + stop)</td>
  <td class="y">✅</td><td class="p">genérico</td><td class="y">✅ + position</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + position + stop</td>
</tr>
<tr>
  <td>Locks</td>
  <td class="n">❌</td><td class="p">genérico</td><td class="y">✅</td><td class="p">vía call</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Fans (+ velocidad %)</td>
  <td class="n">❌</td><td class="p">genérico</td><td class="y">✅</td><td class="p">vía call</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Media players (+ play_media)</td>
  <td class="y">✅</td><td class="p">genérico</td><td class="y">✅</td><td class="p">vía call</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + play_media</td>
</tr>
<tr>
  <td>Vacuum</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Alarm (+ arm_away + code)</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="p">crítico</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + arm_away</td>
</tr>
<tr>
  <td>Notifications</td>
  <td class="n">❌</td><td class="y">✅</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + ha.sh notify</td>
</tr>
<tr>
  <td>Person / Presence</td>
  <td class="n">❌</td><td class="y">✅</td><td class="y">✅</td><td class="p">vía state</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Weather / Forecasts</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Calendar</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Input helpers (5 tipos)</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Text-to-Speech</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Sensors / Binary sensors</td>
  <td class="p">listar</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td><strong>Total dominios</strong></td>
  <td>~8</td><td>~10</td><td><strong>25</strong></td><td>~8</td><td><strong>25</strong></td>
  <td class="col-new" style="color:#38bdf8;font-weight:700">25+ ✨</td>
</tr>

<!-- FUNCIONES AVANZADAS -->
<tr class="section-header"><td colspan="7">🔧 FUNCIONES AVANZADAS</td></tr>
<tr>
  <td>Area & Floor discovery</td>
  <td class="n">❌</td><td class="p">parcial</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + ha.sh areas</td>
</tr>
<tr>
  <td>Template evaluation (Jinja2)</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>History & Logbook</td>
  <td class="n">❌</td><td class="y">✅</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Batch operations</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Dashboard overview</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + ha.sh dashboard</td>
</tr>
<tr>
  <td>Webhooks (HA → Agent)</td>
  <td class="u">✅</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td>
  <td class="col-new new-y">✅ + docs completos</td>
</tr>
<tr>
  <td>Call any service</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Entity search</td>
  <td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Error handling documentado</td>
  <td class="p">básico</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td><td class="y">✅</td>
  <td class="col-new new-y">✅ + troubleshooting.md</td>
</tr>
<tr>
  <td>API reference doc</td>
  <td class="y">✅</td><td class="p">parcial</td><td class="y">✅</td><td class="n">❌</td><td class="y">✅</td>
  <td class="col-new new-y">✅ references/api.md</td>
</tr>

<!-- SEGURIDAD -->
<tr class="section-header"><td colspan="7">🛡️ SEGURIDAD</td></tr>
<tr>
  <td>Safety rules documentadas</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="u">✅ 3 niveles</td><td class="y">✅</td>
  <td class="col-new new-y">✅ Sistema por capas</td>
</tr>
<tr>
  <td>Confirmación usuario</td>
  <td class="n">❌</td><td class="n">❌</td><td class="y">✅ texto</td><td class="u">✅ --force</td><td class="y">✅ texto</td>
  <td class="col-new new-y">✅ Workflow definido</td>
</tr>
<tr>
  <td>Blocked entities</td>
  <td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="u">✅ TOML</td><td class="n">❌</td>
  <td class="col-new new-y">✅ JSON + ha.sh check</td>
</tr>

<!-- EXTRAS -->
<tr class="section-header"><td colspan="7">🌟 EXTRAS</td></tr>
<tr>
  <td>Inventory generator → ENTITIES.md</td>
  <td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="u">✅</td>
  <td class="col-new new-y">✅ mejorado + fallback</td>
</tr>
<tr>
  <td>Docker networking docs</td>
  <td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="y">✅</td><td class="n">❌</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Notify command directo</td>
  <td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td>
  <td class="col-new new-y">✅ ha.sh notify</td>
</tr>
<tr>
  <td>.env file</td>
  <td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="u">✅</td>
  <td class="col-new new-y">✅</td>
</tr>
<tr>
  <td>Webhook docs completos</td>
  <td class="p">básico</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td><td class="n">❌</td>
  <td class="col-new new-y">✅ references/webhooks.md</td>
</tr>

</tbody>
</table>
</div>

<!-- CREDITS -->
<div class="summary">
  <h3>🏆 Resultado</h3>
  <p>La skill <span style="color:#38bdf8;font-weight:600">homeassistant v1.0.0</span> combina lo mejor de las 5 fuentes en una sola skill unificada. Todas las funcionalidades que antes estaban dispersas ahora están en un solo lugar, con documentación consistente y estructura limpia.</p>

  <h3>📦 Origen de cada funcionalidad</h3>
  <div class="credit-grid">
    <div class="credit-card">
      <h4>S3: homeassistant-skill (anotb) — BASE</h4>
      <div class="contrib">25 dominios, templates, history, areas, batch ops, dashboard, safety rules, error handling, API reference</div>
    </div>
    <div class="credit-card">
      <h4>S1: home-assistant — WEBHOOKS + CLI</h4>
      <div class="contrib">CLI wrapper (ha.sh), webhooks HA→Agent, config file pattern</div>
    </div>
    <div class="credit-card">
      <h4>S4: moltbot-ha — SAFETY</h4>
      <div class="contrib">Blocked entities, safety workflow, Docker networking docs</div>
    </div>
    <div class="credit-card">
      <h4>S2: homeassistant-cli — DOCS</h4>
      <div class="contrib">Troubleshooting patterns, SSL/timeout docs</div>
    </div>
    <div class="credit-card">
      <h4>S5: mia personal (Paco) — INVENTORY</h4>
      <div class="contrib">inventory.js generator, .env configuration pattern</div>
    </div>
    <div class="credit-card">
      <h4>🆕 Nuevas mejoras</h4>
      <div class="contrib">ha.sh notify, ha.sh dashboard, ha.sh areas, ha.sh inventory (con fallback), light transition, cover stop, climate preset, alarm arm_away, .env auto-load en ha.sh</div>
    </div>
  </div>
</div>

</body>
</html>
```

### scripts/ha.sh

```shell
#!/usr/bin/env bash
# Home Assistant CLI wrapper — Definitive Skill
# Usage: ha.sh <command> [args...]
#
# Based on home-assistant skill by its original author, enhanced with
# dashboard, areas, inventory, and safety features.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Load .env if present
if [[ -f "$SKILL_DIR/.env" ]]; then
  set -a
  source "$SKILL_DIR/.env"
  set +a
fi

# Load config file if present
CONFIG_FILE="${HA_CONFIG:-$HOME/.config/homeassistant/config.json}"
if [[ -f "$CONFIG_FILE" ]]; then
  HA_URL="${HA_URL:-$(jq -r '.url // empty' "$CONFIG_FILE" 2>/dev/null || true)}"
  HA_TOKEN="${HA_TOKEN:-$(jq -r '.token // empty' "$CONFIG_FILE" 2>/dev/null || true)}"
fi

: "${HA_URL:?Set HA_URL environment variable or configure $CONFIG_FILE}"
: "${HA_TOKEN:?Set HA_TOKEN environment variable or configure $CONFIG_FILE}"

# Blocked entities file
BLOCKED_FILE="$SKILL_DIR/blocked_entities.json"

cmd="${1:-help}"
shift || true

# --- Helpers ---

api() {
  curl -s -H "Authorization: Bearer $HA_TOKEN" -H "Content-Type: application/json" "$@"
}

check_blocked() {
  local entity="$1"
  if [[ -f "$BLOCKED_FILE" ]]; then
    local is_blocked
    is_blocked=$(jq -r --arg e "$entity" '.blocked // [] | map(select(. == $e)) | length' "$BLOCKED_FILE" 2>/dev/null || echo "0")
    if [[ "$is_blocked" -gt 0 ]]; then
      echo "❌ BLOCKED: $entity is in blocked_entities.json and cannot be controlled."
      exit 1
    fi
  fi
}

CRITICAL_DOMAINS="lock alarm_control_panel"

warn_critical() {
  local entity="$1"
  local domain="${entity%%.*}"
  local is_cover_garage=false

  # Check if it's a cover with garage device_class
  if [[ "$domain" == "cover" ]]; then
    local dc
    dc=$(api "$HA_URL/api/states/$entity" 2>/dev/null | jq -r '.attributes.device_class // ""')
    [[ "$dc" == "garage" || "$dc" == "gate" ]] && is_cover_garage=true
  fi

  for cd in $CRITICAL_DOMAINS; do
    if [[ "$domain" == "$cd" ]] || $is_cover_garage; then
      echo "⚠️  CRITICAL: $entity is a security-sensitive device ($domain)."
      echo "   The agent MUST confirm with the user before executing this action."
      echo "   If running interactively, type YES to proceed or anything else to cancel."
      read -r -p "   Confirm? " response 2>/dev/null || return 0
      if [[ "${response,,}" != "yes" && "${response,,}" != "y" ]]; then
        echo "❌ Cancelled."
        exit 1
      fi
      return 0
    fi
  done
}

# --- Commands ---

case "$cmd" in

  # --- State ---

  state|get)
    entity="${1:?Usage: ha.sh state <entity_id>}"
    api "$HA_URL/api/states/$entity" | jq -r '.state // "unknown"'
    ;;

  full|states)
    entity="${1:?Usage: ha.sh full <entity_id>}"
    api "$HA_URL/api/states/$entity" | jq
    ;;

  # --- Control ---

  on|turn_on)
    entity="${1:?Usage: ha.sh on <entity_id> [brightness]}"
    check_blocked "$entity"
    warn_critical "$entity"
    domain="${entity%%.*}"
    brightness="${2:-}"
    if [[ -n "$brightness" ]]; then
      api -X POST "$HA_URL/api/services/$domain/turn_on" \
        -d "{\"entity_id\": \"$entity\", \"brightness\": $brightness}" >/dev/null
    else
      api -X POST "$HA_URL/api/services/$domain/turn_on" \
        -d "{\"entity_id\": \"$entity\"}" >/dev/null
    fi
    echo "✓ $entity turned on"
    ;;

  off|turn_off)
    entity="${1:?Usage: ha.sh off <entity_id>}"
    check_blocked "$entity"
    warn_critical "$entity"
    domain="${entity%%.*}"
    api -X POST "$HA_URL/api/services/$domain/turn_off" \
      -d "{\"entity_id\": \"$entity\"}" >/dev/null
    echo "✓ $entity turned off"
    ;;

  toggle)
    entity="${1:?Usage: ha.sh toggle <entity_id>}"
    check_blocked "$entity"
    warn_critical "$entity"
    domain="${entity%%.*}"
    api -X POST "$HA_URL/api/services/$domain/toggle" \
      -d "{\"entity_id\": \"$entity\"}" >/dev/null
    echo "✓ $entity toggled"
    ;;

  # --- Scenes & Scripts ---

  scene)
    scene="${1:?Usage: ha.sh scene <scene_name>}"
    [[ "$scene" == scene.* ]] || scene="scene.$scene"
    api -X POST "$HA_URL/api/services/scene/turn_on" \
      -d "{\"entity_id\": \"$scene\"}" >/dev/null
    echo "✓ Scene $scene activated"
    ;;

  script)
    script="${1:?Usage: ha.sh script <script_name>}"
    [[ "$script" == script.* ]] || script="script.$script"
    api -X POST "$HA_URL/api/services/script/turn_on" \
      -d "{\"entity_id\": \"$script\"}" >/dev/null
    echo "✓ Script $script executed"
    ;;

  automation|trigger)
    auto="${1:?Usage: ha.sh automation <automation_name>}"
    [[ "$auto" == automation.* ]] || auto="automation.$auto"
    api -X POST "$HA_URL/api/services/automation/trigger" \
      -d "{\"entity_id\": \"$auto\"}" >/dev/null
    echo "✓ Automation $auto triggered"
    ;;

  # --- Climate ---

  climate|temp)
    entity="${1:?Usage: ha.sh climate <entity_id> <temperature>}"
    temp="${2:?Usage: ha.sh climate <entity_id> <temperature>}"
    check_blocked "$entity"
    api -X POST "$HA_URL/api/services/climate/set_temperature" \
      -d "{\"entity_id\": \"$entity\", \"temperature\": $temp}" >/dev/null
    echo "✓ $entity set to ${temp}°"
    ;;

  # --- Discovery ---

  list)
    filter="${1:-all}"
    if [[ "$filter" == "all" ]]; then
      api "$HA_URL/api/states" | jq -r '.[].entity_id' | sort
    else
      # Normalize: "lights" -> "light", "switches" -> "switch"
      filter="${filter%s}"
      api "$HA_URL/api/states" | jq -r --arg d "$filter" \
        '.[] | select(.entity_id | startswith($d + ".")) | "\(.entity_id): \(.state)"' | sort
    fi
    ;;

  search)
    pattern="${1:?Usage: ha.sh search <pattern>}"
    api "$HA_URL/api/states" | jq -r --arg p "$pattern" \
      '.[] | select(.entity_id | test($p; "i")) | "\(.entity_id): \(.state)"'
    ;;

  areas)
    api -X POST "$HA_URL/api/template" \
      -d '{"template": "{% for area in areas() %}{{ area }}\n{% endfor %}"}' 2>/dev/null \
      || echo "Template API not available. List areas from HA UI."
    ;;

  # --- Dashboard ---

  dashboard|status)
    echo "=== 🏠 Home Assistant Dashboard ==="
    echo ""

    echo "👥 Presence:"
    api "$HA_URL/api/states" | jq -r '.[] | select(.entity_id | startswith("person.")) | "  \(.attributes.friendly_name // .entity_id): \(.state)"'
    echo ""

    echo "💡 Lights ON:"
    LIGHTS=$(api "$HA_URL/api/states" | jq -r '.[] | select(.entity_id | startswith("light.")) | select(.state == "on") | "  \(.attributes.friendly_name // .entity_id)"')
    if [[ -z "$LIGHTS" ]]; then echo "  (none)"; else echo "$LIGHTS"; fi
    echo ""

    echo "🌡️ Temperature:"
    api "$HA_URL/api/states" | jq -r '.[] | select(.entity_id | startswith("sensor.")) | select(.attributes.device_class == "temperature") | "  \(.attributes.friendly_name // .entity_id): \(.state)\(.attributes.unit_of_measurement // "")"'
    echo ""

    echo "🔒 Locks:"
    LOCKS=$(api "$HA_URL/api/states" | jq -r '.[] | select(.entity_id | startswith("lock.")) | "  \(.attributes.friendly_name // .entity_id): \(.state)"')
    if [[ -z "$LOCKS" ]]; then echo "  (none configured)"; else echo "$LOCKS"; fi
    echo ""

    echo "🚪 Open doors/windows:"
    DOORS=$(api "$HA_URL/api/states" | jq -r '.[] | select(.entity_id | startswith("binary_sensor.")) | select(.state == "on") | select(.attributes.device_class == "door" or .attributes.device_class == "window") | "  \(.attributes.friendly_name // .entity_id)"')
    if [[ -z "$DOORS" ]]; then echo "  (all closed)"; else echo "$DOORS"; fi
    ;;

  # --- Generic ---

  call)
    domain="${1:?Usage: ha.sh call <domain> <service> [json_data]}"
    service="${2:?Usage: ha.sh call <domain> <service> [json_data]}"
    data="${3:-{}}"
    api -X POST "$HA_URL/api/services/$domain/$service" -d "$data"
    ;;

  notify)
    message="${1:?Usage: ha.sh notify <message> [title] [service]}"
    title="${2:-Home Assistant}"
    service="${3:-notify}"
    api -X POST "$HA_URL/api/services/notify/$service" \
      -d "{\"message\": \"$message\", \"title\": \"$title\"}" >/dev/null
    echo "✓ Notification sent: $message"
    ;;

  info)
    api "$HA_URL/api/" | jq
    ;;

  # --- Inventory ---

  inventory)
    if command -v node &>/dev/null; then
      node "$SCRIPT_DIR/inventory.js"
    else
      echo "Node.js not found. Install it or run: curl + jq entity listing instead."
      echo "Falling back to basic entity list..."
      api "$HA_URL/api/states" | jq -r 'group_by(.entity_id | split(".")[0]) | .[] | "## \(.[0].entity_id | split(".")[0] | ascii_upcase)\n\([ .[] | "  \(.entity_id): \(.state)"] | join("\n"))\n"'
    fi
    ;;

  # --- Help ---

  help|*)
    cat <<EOF
🏠 Home Assistant CLI — Definitive Skill

Usage: ha.sh <command> [args...]

State:
  state <entity>              Get entity state value
  full <entity>               Get full state with attributes
  dashboard                   Quick status of everything

Control:
  on <entity> [brightness]    Turn on (optional brightness 0-255)
  off <entity>                Turn off
  toggle <entity>             Toggle on/off
  scene <name>                Activate scene
  script <name>               Run script
  automation <name>           Trigger automation
  climate <entity> <temp>     Set temperature
  notify <msg> [title] [svc]  Send notification

Discovery:
  list [domain]               List entities (light, switch, all)
  search <pattern>            Search entities by name
  areas                       List all areas
  inventory                   Generate full entity inventory

Generic:
  call <domain> <svc> [json]  Call any service
  info                        Get HA instance info

Examples:
  ha.sh on light.living_room 200
  ha.sh scene movie_night
  ha.sh list light
  ha.sh search kitchen
  ha.sh dashboard
  ha.sh notify "Door open" "Alert"
EOF
    ;;
esac
```

### scripts/inventory.js

```javascript
#!/usr/bin/env node
/**
 * Home Assistant Entity Inventory Generator
 *
 * Generates ENTITIES.md with all HA entities organized by domain,
 * including name, area, and current state. Run this before first use
 * so the agent knows what devices are available.
 *
 * Based on the inventory script by Paco (mia personal skill).
 *
 * Usage: node scripts/inventory.js [output_path]
 * Env:   HA_URL, HA_TOKEN
 */

const fs = require('fs');
const path = require('path');

// Load .env if present
const envPath = path.resolve(__dirname, '..', '.env');
if (fs.existsSync(envPath)) {
  fs.readFileSync(envPath, 'utf8').split('\n').forEach(line => {
    const match = line.match(/^([^#=]+)=(.*)$/);
    if (match && !process.env[match[1].trim()]) {
      process.env[match[1].trim()] = match[2].trim();
    }
  });
}

const HA_URL = process.env.HA_URL || 'http://homeassistant.local:8123';
const HA_TOKEN = process.env.HA_TOKEN;

if (!HA_TOKEN) {
  console.error('Error: HA_TOKEN not found in environment or .env file.');
  console.error('Set it with: export HA_TOKEN="your-long-lived-access-token"');
  process.exit(1);
}

const outputArg = process.argv[2];
const outputPath = outputArg
  ? path.resolve(outputArg)
  : path.resolve(__dirname, '..', 'ENTITIES.md');

// Jinja2 template to get all entities with area info
const template = `{"entities": [{% for state in states %}{"id": "{{ state.entity_id }}", "name": "{{ state.name | default('Unknown') | replace('"', '\\\\"') }}", "area": "{{ area_name(state.entity_id) | default('No Area') | replace('"', '\\\\"') }}", "domain": "{{ state.domain }}", "state": "{{ state.state | replace('"', '\\\\"') }}"}{{ "," if not loop.last }}{% endfor %}]}`;

async function fetchInventory() {
  try {
    console.log(`Fetching inventory from ${HA_URL}...`);

    const response = await fetch(`${HA_URL}/api/template`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${HA_TOKEN}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ template }),
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`HTTP ${response.status}: ${errorText}`);
    }

    const result = await response.text();
    let data;
    try {
      data = JSON.parse(result);
    } catch (e) {
      console.error('Failed to parse response. Raw output (first 500 chars):');
      console.error(result.substring(0, 500));
      throw new Error('Template response is not valid JSON');
    }

    if (!data || !data.entities) {
      throw new Error('Invalid response structure — missing entities array');
    }

    // Group by domain
    const byDomain = {};
    data.entities.forEach(entity => {
      if (!byDomain[entity.domain]) byDomain[entity.domain] = [];
      byDomain[entity.domain].push(entity);
    });

    // Priority order for domains
    const priority = [
      'light', 'switch', 'sensor', 'binary_sensor', 'climate', 'cover',
      'lock', 'fan', 'media_player', 'vacuum', 'alarm_control_panel',
      'person', 'zone', 'scene', 'script', 'automation', 'calendar',
      'weather', 'notify', 'input_boolean', 'input_number', 'input_select',
      'input_text', 'input_datetime', 'tts',
    ];

    const domains = Object.keys(byDomain).sort((a, b) => {
      const idxA = priority.indexOf(a);
      const idxB = priority.indexOf(b);
      if (idxA !== -1 && idxB !== -1) return idxA - idxB;
      if (idxA !== -1) return -1;
      if (idxB !== -1) return 1;
      return a.localeCompare(b);
    });

    // Build markdown
    const now = new Date().toISOString();
    let md = `# Home Assistant Entities\n\n`;
    md += `> Auto-generated on ${now}\n`;
    md += `> Source: ${HA_URL}\n`;
    md += `> Total: ${data.entities.length} entities across ${domains.length} domains\n\n`;

    // Summary table
    md += `## Summary\n\n| Domain | Count |\n|--------|-------|\n`;
    for (const domain of domains) {
      md += `| ${domain} | ${byDomain[domain].length} |\n`;
    }
    md += '\n';

    // Detail tables
    for (const domain of domains) {
      md += `## ${domain.toUpperCase()}\n\n`;
      md += `| Entity ID | Name | Area | State |\n|---|---|---|---|\n`;
      byDomain[domain]
        .sort((a, b) => a.id.localeCompare(b.id))
        .forEach(e => {
          const name = (e.name || '').replace(/\|/g, '-');
          const area = (e.area || '').replace(/\|/g, '-');
          const state = (e.state || '').replace(/\|/g, '-');
          md += `| \`${e.id}\` | ${name} | ${area} | ${state} |\n`;
        });
      md += '\n';
    }

    fs.writeFileSync(outputPath, md);
    console.log(`✅ Inventory saved to ${outputPath}`);
    console.log(`   ${data.entities.length} entities across ${domains.length} domains`);

  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

fetchInventory();
```

