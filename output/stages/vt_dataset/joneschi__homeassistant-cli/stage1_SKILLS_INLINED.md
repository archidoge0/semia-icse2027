---
name: homeassistant-cli
description: Advanced Home Assistant control using the official hass-cli tool. Features auto-completion, event monitoring, history queries, and rich output formatting. Alternative to the curl-based homeassistant skill - choose this if you want a more interactive CLI experience with better discovery and formatting.
homepage: https://github.com/home-assistant-ecosystem/home-assistant-cli
metadata:
  {
    "openclaw":
      {
        "emoji": "🏡",
        "requires": { "bins": ["hass-cli"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "pip",
              "package": "homeassistant-cli",
              "bins": ["hass-cli"],
              "label": "Install Home Assistant CLI (pip)",
            },
            {
              "id": "brew",
              "kind": "brew",
              "formula": "homeassistant-cli",
              "bins": ["hass-cli"],
              "label": "Install Home Assistant CLI (brew)",
            },
          ],
      },
  }
---

# Home Assistant CLI

Control your Home Assistant smart home devices using the **official hass-cli tool** — a feature-rich command-line interface with auto-completion, event monitoring, and flexible output formatting.

## Why This Skill vs. `homeassistant` (curl-based)?

**Choose `homeassistant-cli` if you want:**
- ✅ **Auto-completion** for entity IDs and services (bash/zsh/fish)
- ✅ **Event monitoring** in real-time (`hass-cli event watch`)
- ✅ **History queries** (`hass-cli state history`)
- ✅ **Better output formatting** (table/YAML/JSON with one flag)
- ✅ **Interactive exploration** (easier to discover entities and services)
- ✅ **Comprehensive documentation** with examples and troubleshooting

**Choose `homeassistant` (curl) if you want:**
- ✅ Zero dependencies (curl + jq are pre-installed)
- ✅ Lightweight and fast
- ✅ Better for scripting and automation
- ✅ No Python requirements

Both work great — this skill is for users who interact frequently with Home Assistant and want a richer CLI experience.

## Setup

Before using hass-cli, configure authentication:

1. Generate a long-lived access token in Home Assistant:
   - Navigate to your profile: `https://your-homeassistant:8123/profile`
   - Scroll to "Long-Lived Access Tokens"
   - Create a new token

2. Set environment variables (add to shell config for persistence):
   ```bash
   export HASS_SERVER=https://homeassistant.local:8123
   export HASS_TOKEN=<your-token>
   ```

3. Test connection:
   ```bash
   hass-cli info
   ```

## Common Commands

### List Entities

```bash
# List all entities
hass-cli state list

# Filter by domain
hass-cli state list light
hass-cli state list switch
hass-cli state list sensor

# Get specific entity state
hass-cli state get light.living_room
```

### Control Devices

```bash
# Turn on/off lights
hass-cli service call light.turn_on --arguments entity_id=light.living_room
hass-cli service call light.turn_off --arguments entity_id=light.living_room

# Set brightness (0-255)
hass-cli service call light.turn_on --arguments entity_id=light.bedroom,brightness=128

# Turn on/off switches
hass-cli service call switch.turn_on --arguments entity_id=switch.fan
hass-cli service call switch.turn_off --arguments entity_id=switch.fan

# Toggle any device
hass-cli service call homeassistant.toggle --arguments entity_id=light.kitchen
```

### List and Call Services

```bash
# List all services
hass-cli service list

# Filter services
hass-cli service list light
hass-cli service list 'home.*toggle'

# Get service details (YAML output)
hass-cli -o yaml service list homeassistant.toggle
```

### Work with Scenes

```bash
# List scenes
hass-cli state list scene

# Activate a scene
hass-cli service call scene.turn_on --arguments entity_id=scene.movie_time
```

### Monitor Events

```bash
# Watch all events
hass-cli event watch

# Watch specific event type
hass-cli event watch state_changed
hass-cli event watch automation_triggered
```

### History

```bash
# Get state history (last 50 minutes)
hass-cli state history --since 50m light.living_room

# Multiple entities
hass-cli state history --since 1h light.living_room switch.fan
```

## Output Formats

Control output with `-o` or `--output`:

```bash
# Table (default)
hass-cli state list

# YAML
hass-cli -o yaml state get light.living_room

# JSON
hass-cli -o json state list light

# No headers (for scripting)
hass-cli --no-headers state list
```

## Tips

- **Entity discovery**: Use `hass-cli state list` to find entity IDs
- **Service discovery**: Use `hass-cli service list` to find available services
- **Auto-completion**: See [references/autocomplete.md](references/autocomplete.md) for shell setup
- **Troubleshooting**: See [references/troubleshooting.md](references/troubleshooting.md)

## Examples

See [references/examples.md](references/examples.md) for common automation patterns and use cases.

## [Additional Markdown]

### README.md

# Home Assistant CLI Skill for OpenClaw

Advanced Home Assistant control using the official `hass-cli` tool.

## 🌟 Features

- **Auto-completion** for entity IDs and services (bash/zsh/fish)
- **Event monitoring** in real-time
- **History queries** for state changes
- **Rich output formatting** (table/YAML/JSON)
- **Interactive exploration** of entities and services
- **Comprehensive documentation** with examples and troubleshooting

## 🆚 Comparison with `homeassistant` (curl-based)

| Feature | homeassistant-cli (this) | homeassistant (curl) |
|---------|-------------------------|----------------------|
| Dependencies | hass-cli (Python) | curl + jq (built-in) |
| Auto-completion | ✅ Yes | ❌ No |
| Event monitoring | ✅ Yes | ❌ No |
| History queries | ✅ Yes | ❌ No |
| Output formats | Table/YAML/JSON | JSON only |
| Setup complexity | Medium | Simple |
| Best for | Interactive use | Scripting/automation |

**Both are great!** Choose based on your workflow:
- **Interactive control** → `homeassistant-cli`
- **Lightweight scripting** → `homeassistant` (curl)

## 📦 Installation

### 1. Install hass-cli

**Via pip:**
```bash
pip install homeassistant-cli
```

**Via Homebrew:**
```bash
brew install homeassistant-cli
```

### 2. Configure Connection

Set environment variables in your shell config (`~/.zshrc` or `~/.bashrc`):

```bash
export HASS_SERVER=http://your-homeassistant:8123
export HASS_TOKEN=<your-long-lived-token>
```

**Get your token:**
1. Open Home Assistant web interface
2. Click your profile (bottom left)
3. Scroll to "Long-Lived Access Tokens"
4. Click "CREATE TOKEN"
5. Copy the token (only shown once!)

### 3. Test Connection

```bash
hass-cli state list
```

## 🚀 Quick Start

### List Devices

```bash
# All entities
hass-cli state list

# Only lights
hass-cli state list light

# Only switches
hass-cli state list switch
```

### Control Devices

```bash
# Turn on light
hass-cli service call light.turn_on --arguments entity_id=light.living_room

# Turn off light
hass-cli service call light.turn_off --arguments entity_id=light.living_room

# Set brightness
hass-cli service call light.turn_on --arguments entity_id=light.bedroom,brightness=128
```

### Monitor Events

```bash
# Watch all events
hass-cli event watch

# Watch state changes only
hass-cli event watch state_changed
```

### Query History

```bash
# Last hour
hass-cli state history --since 1h light.living_room

# Last 30 minutes
hass-cli state history --since 30m switch.fan
```

## 📚 Documentation

Inside the skill package:

- **SKILL.md** — Main guide with common commands
- **references/examples.md** — Automation patterns and use cases
- **references/autocomplete.md** — Shell auto-completion setup
- **references/troubleshooting.md** — Common issues and solutions

## 🛠️ Requirements

- **Home Assistant** (any version with REST API)
- **Python 3.8+**
- **Long-lived access token**

## 📄 License

MIT

## 🙏 Credits

- Built on [home-assistant-cli](https://github.com/home-assistant-ecosystem/home-assistant-cli)
- Created for the [OpenClaw](https://openclaw.ai) agent framework

### references/autocomplete.md

# Auto-completion Setup

Enable shell auto-completion for hass-cli commands and entity IDs.

## Bash

Add to `~/.bashrc`:

```bash
eval "$(_HASS_CLI_COMPLETE=bash_source hass-cli)"
```

Then reload:

```bash
source ~/.bashrc
```

## Zsh

Add to `~/.zshrc`:

```bash
eval "$(_HASS_CLI_COMPLETE=zsh_source hass-cli)"
```

Then reload:

```bash
source ~/.zshrc
```

## Fish

Run:

```bash
eval (env _HASS_CLI_COMPLETE=fish_source hass-cli)
```

## Usage

Once enabled, auto-completion works for:

- Commands: `hass-cli <TAB>`
- Entity IDs: `hass-cli state get light.<TAB>`
- Services: `hass-cli service call light.<TAB>`

## Requirements

Auto-completion requires environment variables to be set:

```bash
export HASS_SERVER=https://homeassistant.local:8123
export HASS_TOKEN=<your-token>
```

Without these, auto-completion for entity IDs won't work.

### references/examples.md

# Home Assistant CLI Examples

## Common Use Cases

### Morning Routine

```bash
# Turn on lights gradually
hass-cli service call light.turn_on --arguments entity_id=light.bedroom,brightness=50
sleep 30
hass-cli service call light.turn_on --arguments entity_id=light.bedroom,brightness=150

# Start coffee maker
hass-cli service call switch.turn_on --arguments entity_id=switch.coffee_maker

# Open blinds
hass-cli service call cover.open_cover --arguments entity_id=cover.bedroom_blinds
```

### Movie Mode

```bash
# Activate movie scene
hass-cli service call scene.turn_on --arguments entity_id=scene.movie_time

# Or manually:
hass-cli service call light.turn_off --arguments entity_id=light.living_room
hass-cli service call media_player.play_media --arguments entity_id=media_player.tv
```

### Check if Anyone is Home

```bash
# Check person entities
hass-cli state list person

# Get specific person
hass-cli state get person.jones
```

### Climate Control

```bash
# Set temperature
hass-cli service call climate.set_temperature --arguments entity_id=climate.living_room,temperature=22

# Set HVAC mode
hass-cli service call climate.set_hvac_mode --arguments entity_id=climate.living_room,hvac_mode=heat

# Turn off AC
hass-cli service call climate.turn_off --arguments entity_id=climate.bedroom
```

### Notifications

```bash
# Send notification
hass-cli service call notify.mobile_app --arguments message="Door is open"

# With title
hass-cli service call notify.mobile_app --arguments title="Alert",message="Motion detected"
```

### Automation Helpers

```bash
# Trigger automation
hass-cli service call automation.trigger --arguments entity_id=automation.morning_lights

# Turn automation on/off
hass-cli service call automation.turn_on --arguments entity_id=automation.security_mode
hass-cli service call automation.turn_off --arguments entity_id=automation.vacation_mode
```

## Scripting Patterns

### Loop Through Multiple Lights

```bash
#!/bin/bash
for light in light.living_room light.kitchen light.bedroom; do
  hass-cli service call light.turn_on --arguments entity_id=$light,brightness=200
done
```

### Conditional Actions Based on State

```bash
#!/bin/bash
STATE=$(hass-cli -o json state get person.jones | jq -r '.state')

if [ "$STATE" == "home" ]; then
  hass-cli service call light.turn_on --arguments entity_id=light.entrance
else
  hass-cli service call alarm_control_panel.alarm_arm_away --arguments entity_id=alarm_control_panel.home
fi
```

### Monitor and React to Events

```bash
# Watch for door opening
hass-cli event watch state_changed | grep 'binary_sensor.front_door' | while read line; do
  echo "Front door state changed!"
  hass-cli service call notify.mobile_app --arguments message="Front door opened"
done
```

## Advanced

### Using JSON for Complex Arguments

```bash
# Color temperature
hass-cli service call light.turn_on --arguments '{
  "entity_id": "light.living_room",
  "brightness": 200,
  "color_temp": 250
}'

# RGB color
hass-cli service call light.turn_on --arguments '{
  "entity_id": "light.bedroom",
  "rgb_color": [255, 0, 0]
}'
```

### Query Sensors

```bash
# Temperature sensor
hass-cli -o json state get sensor.temperature | jq -r '.state'

# Battery level
hass-cli -o json state get sensor.phone_battery | jq -r '.state'
```

### Areas and Zones

```bash
# List areas
hass-cli area list

# List devices in area
hass-cli device list | grep "Living Room"
```

### references/troubleshooting.md

# Troubleshooting

## Connection Issues

### Cannot connect to Home Assistant

**Symptoms:**
```
Error: Could not connect to Home Assistant
```

**Solutions:**

1. **Check server URL:**
   ```bash
   echo $HASS_SERVER
   # Should output something like: https://homeassistant.local:8123
   ```

2. **Verify Home Assistant is running:**
   ```bash
   curl $HASS_SERVER/api/
   # Should return: {"message": "API running."}
   ```

3. **Check token:**
   ```bash
   echo $HASS_TOKEN
   # Should output your long-lived token
   ```

4. **Test with explicit parameters:**
   ```bash
   hass-cli --server https://homeassistant.local:8123 --token YOUR_TOKEN info
   ```

### SSL Certificate Errors

**Symptoms:**
```
SSL: CERTIFICATE_VERIFY_FAILED
```

**Solutions:**

1. **For self-signed certificates:**
   ```bash
   hass-cli --insecure info
   ```

2. **Provide certificate:**
   ```bash
   hass-cli --cert /path/to/cert.pem info
   ```

## Authentication Issues

### Token Expired

**Symptoms:**
```
401 Unauthorized
```

**Solution:**
Generate a new long-lived token in Home Assistant profile and update `HASS_TOKEN`.

### Invalid Token Format

**Symptoms:**
```
Invalid authentication
```

**Solution:**
Ensure token is copied correctly without extra spaces or line breaks.

## Entity Not Found

**Symptoms:**
```
Entity not found: light.xyz
```

**Solutions:**

1. **List all entities to find correct ID:**
   ```bash
   hass-cli state list | grep light
   ```

2. **Check spelling and domain:**
   - Entity IDs use underscores: `light.living_room` not `light.living-room`
   - Format is: `domain.object_id`

## Service Call Fails

**Symptoms:**
```
Service not found
```

**Solutions:**

1. **List available services:**
   ```bash
   hass-cli service list
   ```

2. **Check service format:**
   - Correct: `light.turn_on`
   - Wrong: `turn_on.light`

3. **Verify arguments format:**
   ```bash
   # Correct
   hass-cli service call light.turn_on --arguments entity_id=light.room
   
   # Also correct (for complex args)
   hass-cli service call light.turn_on --arguments '{"entity_id": "light.room", "brightness": 200}'
   ```

## Timeout Issues

**Symptoms:**
```
Timeout waiting for response
```

**Solutions:**

1. **Increase timeout:**
   ```bash
   hass-cli --timeout 30 state list
   ```

2. **Check network latency:**
   ```bash
   ping homeassistant.local
   ```

## Output Format Issues

### JSON Parsing Fails

Use proper JSON tools:

```bash
# Good
hass-cli -o json state get light.room | jq '.state'

# Bad (may fail)
hass-cli state get light.room | grep state
```

## Getting Help

1. **Check command help:**
   ```bash
   hass-cli --help
   hass-cli state --help
   hass-cli service --help
   ```

2. **Enable debug mode:**
   ```bash
   hass-cli --debug state list
   ```

3. **Check Home Assistant logs:**
   Look for API errors in Home Assistant's system logs.

## Common Gotchas

- **Case sensitivity**: Entity IDs are case-sensitive
- **Underscores vs hyphens**: Entity IDs use underscores, not hyphens
- **Domain prefix required**: Always use `domain.entity` format
- **String vs number**: Brightness is a number (0-255), not a string


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "joneschi",
  "slug": "homeassistant-cli",
  "displayName": "Home Assistant CLI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769929870788,
    "commit": "https://github.com/clawdbot/skills/commit/ab663a6a26a0e47adc546b9d7bb1e54a3a8e85c1"
  },
  "history": []
}
```

