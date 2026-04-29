---
name: lifx
description: "Control LIFX smart lights via natural language. Toggle, set colors/brightness, activate scenes, create gradients on multi-zone devices."
homepage: https://github.com/Stillstellung/via-clara-claw
metadata:
  openclaw:
    emoji: "💡"
    requires:
      env: ["LIFX_TOKEN"]
---

# LIFX Light Control

Control LIFX smart lights via the LIFX HTTP API through natural language.

## References

- `lifx-api.sh` — Bash wrapper for all LIFX API calls
- `scene-status.py` — Scene matching and active detection
- `setup.sh` — Device discovery and skill configuration

## Configuration

Set your LIFX API token (get one at https://cloud.lifx.com/settings):

```bash
bash setup.sh <your-token>
```

This discovers your lights, groups, and scenes, then generates a personalized `SKILL.md` with your device context.

## Device Context

> **Run `bash setup.sh <your-token>` to populate this section with your lights, rooms, and scenes.**
> The setup script queries the LIFX API and rewrites this file with your personal device context.

Location: *(not configured)*

### Rooms and Lights

*(populated by setup.sh)*

### Scenes

*(populated by setup.sh)*

### Multi-zone Devices

*(populated by setup.sh)*

## How to Control Lights

### Discover lights

```bash
bash lifx-api.sh discover
```

Shows all lights organized by room with power state, color, and brightness.

### Toggle lights on/off

```bash
bash lifx-api.sh toggle <selector>
```

Selectors:
- Individual light: `id:<light_id>`
- Group/room: `group_id:<group_id>`
- All lights: `all`

### Set light state (color, brightness, power)

```bash
bash lifx-api.sh state <selector> '{"power":"on","color":"blue","brightness":0.75,"duration":1.0}'
```

Color formats:
- Named: `red`, `blue`, `green`, `white`, `warm white`, `purple`, `orange`
- Hex: `#ff6b35`
- Kelvin: `kelvin:2700` (warm) to `kelvin:6500` (cool daylight)
- HSB: `hue:240 saturation:1.0`

**Always include `"power":"on"` and a brightness value when setting colors**, or lights with brightness 0 will stay invisible.

### Activate a scene

```bash
bash lifx-api.sh scene <scene_uuid>
```

### Toggle a room

```bash
bash lifx-api.sh group-toggle <group_id>
```

### Multi-zone gradients (Beam / Strip devices)

Multi-zone devices support individually addressable zones. Create gradients by setting different zone ranges:

```bash
bash lifx-api.sh state 'id:<light_id>|0-4' '{"power":"on","color":"purple","brightness":1.0,"duration":1.0}'
bash lifx-api.sh state 'id:<light_id>|5-9' '{"power":"on","color":"red","brightness":1.0,"duration":1.0}'
```

The pipe character in zone selectors is automatically URL-encoded by the script.

### Check scene status

```bash
python3 scene-status.py all    # Show all active scenes
python3 scene-status.py check <uuid>  # Check specific scene
```

### List current light states

```bash
bash lifx-api.sh list    # Full JSON
bash lifx-api.sh groups  # Summary by room
```

## Behavior Guidelines

- When user says a room name, match it to the group IDs in the device context above.
- Default brightness to 1.0 (100%) when setting colors unless user specifies otherwise.
- Default duration to 1.0 seconds for smooth transitions.
- For "turn off" commands, use `{"power":"off"}` — don't toggle (toggling is ambiguous).
- For "turn on" commands, use `{"power":"on","brightness":1.0}` to ensure visibility.
- When asked about what's on/what scene is active, use the scene-status tool or discover command.
- Be conversational about results: "Done, bedroom is now blue at 75%" not "API returned 207".

## [Additional Markdown]

### README.md

# Via Clara Claw 💡

An [OpenClaw](https://github.com/openclaw/openclaw) skill for controlling [LIFX](https://www.lifx.com/) smart lights through natural language.

Born from [Via Clara](https://github.com/Stillstellung/via-clara) — this is the agent-native version. Instead of a web dashboard with an LLM intermediary, your AI agent talks directly to the LIFX API. The agent *is* the language model, so no extra API calls needed for natural language understanding.

## What It Does

- **Natural language light control** — "turn the bedroom lights blue at 50%"
- **Room/group control** — "turn off the living room"
- **Scene activation** — "activate House Stardust"
- **Scene detection** — "what scenes are currently active?"
- **Multi-zone gradients** — "make the Beam a purple-to-red gradient"
- **Device discovery** — "what lights do I have?"

Works from any OpenClaw channel: Telegram, Discord, Signal, WhatsApp, IRC, etc.

## Setup

### 1. Get your LIFX token

Go to [cloud.lifx.com/settings](https://cloud.lifx.com/settings) and generate a personal access token.

### 2. Run setup

```bash
git clone https://github.com/Stillstellung/via-clara-claw.git
cd via-clara-claw
bash setup.sh <your-lifx-token>
```

This discovers all your lights, groups, and scenes, then generates a personalized `SKILL.md` with your device context baked in. The agent uses this context to map room names to group IDs and scene names to UUIDs.

### 3. Install as an OpenClaw skill

Copy the directory into your OpenClaw workspace:

```bash
cp -r . /path/to/openclaw/workspace/skills/lifx
```

Or symlink it:

```bash
ln -s "$(pwd)" /path/to/openclaw/workspace/skills/lifx
```

### 4. Use it

Just talk to your agent:

> "Turn off the reading room lights"
> "Make the office warm white"
> "Set the bedroom to red at 75%"
> "Activate Basement Movie"
> "What's on right now?"

## Files

| File | Purpose |
|------|---------|
| `SKILL.md.template` | Generic skill definition — `setup.sh` generates `SKILL.md` from this |
| `SKILL.md` | Generated — your personalized skill with device context (gitignored) |
| `lifx-api.sh` | Bash wrapper for LIFX HTTP API |
| `scene-status.py` | Scene matching with tolerance-based detection |
| `setup.sh` | Device discovery and SKILL.md generator |
| `.lifx-token` | Your LIFX API token (gitignored) |

## LIFX API Reference

The skill wraps the [LIFX HTTP API](https://api.lifx.com/docs/):

```bash
# Discover lights (human-readable)
bash lifx-api.sh discover

# List all lights (JSON)
bash lifx-api.sh list

# List rooms
bash lifx-api.sh groups

# Toggle a light or group
bash lifx-api.sh toggle <selector>
bash lifx-api.sh group-toggle <group_id>

# Set state (color, brightness, power)
bash lifx-api.sh state <selector> '{"power":"on","color":"blue","brightness":0.75}'

# Activate a scene
bash lifx-api.sh scene <scene_uuid>

# Check active scenes
python3 scene-status.py all
python3 scene-status.py check <scene_uuid>
```

### Selectors

- Individual light: `id:<light_id>`
- Group/room: `group_id:<group_id>`
- All lights: `all`
- Multi-zone: `id:<light_id>|0-4` (pipe auto-encoded)

### Color formats

- Named: `red`, `blue`, `purple`, `warm white`
- Hex: `#ff6b35`
- Kelvin: `kelvin:2700` (warm) → `kelvin:6500` (daylight)
- HSB: `hue:240 saturation:1.0`

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) (any channel)
- LIFX lights + API token
- `curl`, `jq`, `python3` with `requests`

## License

GPL-3.0 — see [LICENSE](LICENSE).

## See Also

- [Via Clara](https://github.com/Stillstellung/via-clara) — the web dashboard version
- [OpenClaw](https://github.com/openclaw/openclaw) — the agent platform
- [LIFX HTTP API](https://api.lifx.com/docs/) — official API docs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "stillstellung",
  "slug": "lifx",
  "displayName": "Openclaw Lifx",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771709255553,
    "commit": "https://github.com/openclaw/skills/commit/b924815e76378e6bc28ff7574b3bc974e3f85965"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771207950835,
      "commit": "https://github.com/openclaw/skills/commit/95a21d8bd393ba48e39cf97a71b9179fc48abf75"
    }
  ]
}
```

### lifx-api.sh

```shell
#!/bin/bash
set -euo pipefail

API="https://api.lifx.com/v1"
TOKEN="${LIFX_TOKEN:-}"

# Load token from skill directory if not set
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
if [[ -z "$TOKEN" && -f "$SKILL_DIR/.lifx-token" ]]; then
  TOKEN="$(cat "$SKILL_DIR/.lifx-token")"
fi

usage() {
  cat <<EOF
Usage: lifx-api.sh [--token TOKEN] <command> [args...]

Commands:
  discover                    Show lights by room with status
  list                        List all lights (JSON)
  groups                      List unique groups with IDs
  scenes                      List all scenes (JSON)
  toggle <selector>           Toggle light(s)
  state <selector> [json]     Set state (JSON body)
  scene <uuid>                Activate a scene
  group-toggle <group_id>     Toggle all lights in a group

Options:
  --token TOKEN               LIFX API token (or set LIFX_TOKEN env)
EOF
  exit 1
}

# Parse --token flag
while [[ $# -gt 0 ]]; do
  case "$1" in
    --token) TOKEN="$2"; shift 2 ;;
    --help|-h) usage ;;
    *) break ;;
  esac
done

[[ -z "$TOKEN" ]] && { echo "Error: LIFX_TOKEN not set and --token not provided" >&2; exit 1; }
[[ $# -lt 1 ]] && usage

CMD="$1"; shift

encode_selector() {
  echo "$1" | sed 's/|/%7C/g'
}

api() {
  local method="$1" endpoint="$2"; shift 2
  local url="${API}${endpoint}"
  local http_code
  local tmpfile
  tmpfile=$(mktemp)
  
  http_code=$(curl -s -o "$tmpfile" -w "%{http_code}" \
    -X "$method" \
    -H "Authorization: Bearer ${TOKEN}" \
    -H "Content-Type: application/json" \
    "$@" \
    "$url")
  
  local body
  body=$(<"$tmpfile")
  rm -f "$tmpfile"
  
  if [[ "$http_code" -ge 200 && "$http_code" -lt 300 ]]; then
    echo "$body"
    return 0
  else
    echo "HTTP $http_code: $body" >&2
    return 1
  fi
}

case "$CMD" in
  discover)
    api GET /lights/all | python3 -c "
import json, sys
lights = json.load(sys.stdin)
groups = {}
for l in lights:
    g = l['group']['name']
    if g not in groups: groups[g] = []
    groups[g].append(l)
for name in sorted(groups):
    print(f'📍 {name}')
    for l in groups[name]:
        power = '🟢' if l['power'] == 'on' else '⚫'
        bri = int(l.get('brightness', 0) * 100)
        c = l.get('color', {})
        if c.get('saturation', 0) < 0.1:
            color = f\"kelvin:{c.get('kelvin', 3500)}\"
        else:
            color = f\"hue:{int(c.get('hue', 0))} sat:{c.get('saturation', 0):.1f}\"
        mz = ' [multizone]' if l['product']['capabilities'].get('has_multizone') else ''
        print(f\"  {power} {l['label']} — {bri}% {color}{mz}\")
    print()
"
    ;;
  list)
    api GET /lights/all
    ;;
  groups)
    api GET /lights/all | jq -r '[.[] | {name: .group.name, id: .group.id}] | unique_by(.id) | .[] | "\(.id)\t\(.name)"'
    ;;
  scenes)
    api GET /scenes
    ;;
  toggle)
    [[ $# -lt 1 ]] && { echo "Usage: toggle <selector>" >&2; exit 1; }
    sel=$(encode_selector "$1")
    api POST "/lights/${sel}/toggle"
    ;;
  state)
    [[ $# -lt 1 ]] && { echo "Usage: state <selector> [json_body]" >&2; exit 1; }
    sel=$(encode_selector "$1"); shift
    body="${1:-{\}}"
    api PUT "/lights/${sel}/state" -d "$body"
    ;;
  scene)
    [[ $# -lt 1 ]] && { echo "Usage: scene <uuid>" >&2; exit 1; }
    api PUT "/scenes/scene_id:${1}/activate"
    ;;
  group-toggle)
    [[ $# -lt 1 ]] && { echo "Usage: group-toggle <group_id>" >&2; exit 1; }
    api POST "/lights/group_id:${1}/toggle"
    ;;
  *)
    echo "Unknown command: $CMD" >&2
    usage
    ;;
esac
```

### scene-status.py

```python
#!/storage/venv/bin/python3
"""LIFX Scene Status Detector — checks if scenes are currently active."""

import json
import os
import sys
from typing import Any

import requests

LIFX_API = "https://api.lifx.com/v1"

# Tolerances
BRIGHTNESS_TOL = 0.05
SATURATION_TOL = 0.10
HUE_TOL = 10.0
KELVIN_TOL = 200
MATCH_THRESHOLD = 0.70


def api(token: str, path: str) -> Any:
    r = requests.get(f"{LIFX_API}{path}", headers={"Authorization": f"Bearer {token}"}, timeout=15)
    r.raise_for_status()
    return r.json()


def hue_match(a: float, b: float) -> bool:
    diff = abs(a - b) % 360
    return min(diff, 360 - diff) <= HUE_TOL


def color_match(light_color: dict, scene_color: dict, light_power: str, scene_power: str | None) -> bool:
    # Power check: if scene specifies power off, light must be off
    if scene_power is not None:
        if scene_power == "off" and light_power != "off":
            return False
        if scene_power == "on" and light_power != "on":
            return False

    # If light is off and scene wants it off, that's a match
    if scene_power == "off" and light_power == "off":
        return True

    if not hue_match(light_color.get("hue", 0), scene_color.get("hue", 0)):
        return False
    if abs(light_color.get("saturation", 0) - scene_color.get("saturation", 0)) > SATURATION_TOL:
        return False
    if abs(light_color.get("brightness", 0) - scene_color.get("brightness", 0)) > BRIGHTNESS_TOL:
        return False
    if abs(light_color.get("kelvin", 3500) - scene_color.get("kelvin", 3500)) > KELVIN_TOL:
        return False
    return True


def check_scene(token: str, scene: dict, lights_by_id: dict) -> dict:
    states = scene.get("states", [])
    if not states:
        return {"uuid": scene["uuid"], "name": scene.get("name", ""), "active": False, "matched": 0, "total": 0}

    matched = 0
    total = 0
    details = []

    for state in states:
        selector = state.get("selector", "")
        # Extract light id from selector (format: "id:d073d5xxxxxx")
        light_id = selector.replace("id:", "") if selector.startswith("id:") else selector

        light = lights_by_id.get(light_id)
        if light is None:
            # Try matching by label
            for l in lights_by_id.values():
                if l.get("label", "").lower() == light_id.lower():
                    light = l
                    break

        if light is None:
            continue

        total += 1
        scene_color = {
            "hue": state.get("hue", state.get("color", {}).get("hue", 0) if isinstance(state.get("color"), dict) else 0),
            "saturation": state.get("saturation", state.get("color", {}).get("saturation", 0) if isinstance(state.get("color"), dict) else 0),
            "brightness": state.get("brightness", state.get("color", {}).get("brightness", 0) if isinstance(state.get("color"), dict) else 0),
            "kelvin": state.get("kelvin", state.get("color", {}).get("kelvin", 3500) if isinstance(state.get("color"), dict) else 3500),
        }
        # Parse color string if present (e.g. "hue:120 saturation:1.0 brightness:1.0 kelvin:3500")
        color_str = state.get("color")
        if isinstance(color_str, str):
            for part in color_str.split():
                if ":" in part:
                    k, v = part.split(":", 1)
                    try:
                        scene_color[k] = float(v)
                    except ValueError:
                        pass

        light_color = light.get("color", {})
        scene_power = state.get("power")
        light_power = light.get("power", "on")

        is_match = color_match(light_color, scene_color, light_power, scene_power)
        if is_match:
            matched += 1
        details.append({
            "selector": selector,
            "label": light.get("label", ""),
            "match": is_match,
        })

    active = total > 0 and (matched / total) >= MATCH_THRESHOLD

    return {
        "uuid": scene["uuid"],
        "name": scene.get("name", ""),
        "active": active,
        "matched": matched,
        "total": total,
        "ratio": round(matched / total, 2) if total > 0 else 0,
        "details": details,
    }


def get_lights_by_id(token: str) -> dict:
    lights = api(token, "/lights/all")
    by_id = {}
    for l in lights:
        lid = l.get("id", "")
        by_id[lid] = l
    return by_id


def cmd_check(token: str, scene_uuid: str):
    scenes = api(token, "/scenes")
    lights_by_id = get_lights_by_id(token)

    target = None
    for s in scenes:
        if s["uuid"] == scene_uuid:
            target = s
            break

    if target is None:
        print(json.dumps({"error": f"Scene {scene_uuid} not found"}))
        sys.exit(1)

    result = check_scene(token, target, lights_by_id)
    print(json.dumps(result, indent=2))


def cmd_all(token: str):
    scenes = api(token, "/scenes")
    lights_by_id = get_lights_by_id(token)

    results = []
    for s in scenes:
        r = check_scene(token, s, lights_by_id)
        results.append(r)

    active = [r for r in results if r["active"]]
    output = {
        "total_scenes": len(results),
        "active_count": len(active),
        "active": active,
        "all": results,
    }
    print(json.dumps(output, indent=2))


def main():
    token = os.environ.get("LIFX_TOKEN")
    if not token:
        # Try loading from .lifx-token in script directory
        token_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".lifx-token")
        if os.path.exists(token_file):
            with open(token_file) as f:
                token = f.read().strip()
    if not token:
        print(json.dumps({"error": "LIFX_TOKEN env var required"}))
        sys.exit(1)

    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <check <scene_uuid> | all>", file=sys.stderr)
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "check":
        if len(sys.argv) < 3:
            print(f"Usage: {sys.argv[0]} check <scene_uuid>", file=sys.stderr)
            sys.exit(1)
        cmd_check(token, sys.argv[2])
    elif cmd == "all":
        cmd_all(token)
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### setup.sh

```shell
#!/bin/bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"
API="https://api.lifx.com/v1"

usage() {
  echo "Usage: setup.sh <LIFX_TOKEN>"
  echo ""
  echo "Discovers your LIFX lights, groups, and scenes, then generates"
  echo "a personalized SKILL.md with your device context."
  echo ""
  echo "Get your token at: https://cloud.lifx.com/settings"
  exit 1
}

[[ $# -lt 1 ]] && usage
TOKEN="$1"

echo "🔍 Discovering lights..."
LIGHTS=$(curl -sf -H "Authorization: Bearer $TOKEN" "$API/lights/all") || {
  echo "❌ Failed to connect to LIFX API. Check your token." >&2
  exit 1
}

echo "🔍 Discovering scenes..."
SCENES=$(curl -sf -H "Authorization: Bearer $TOKEN" "$API/scenes") || {
  echo "❌ Failed to fetch scenes." >&2
  exit 1
}

# Save token
echo "$TOKEN" > "$SKILL_DIR/.lifx-token"
chmod 600 "$SKILL_DIR/.lifx-token"
echo "🔑 Token saved to .lifx-token"

# Generate device context
CONTEXT=$(python3 -c "
import json, sys

lights = json.loads(sys.argv[1])
scenes = json.loads(sys.argv[2])

location = lights[0]['location']['name'] if lights else 'Unknown'

# Gather groups
groups = {}
for l in lights:
    g = l['group']
    if g['id'] not in groups:
        groups[g['id']] = {'name': g['name'], 'lights': []}
    mz = l['product']['capabilities'].get('has_multizone', False)
    groups[g['id']]['lights'].append({
        'label': l['label'],
        'id': l['id'],
        'multizone': mz,
        'product': l['product']['name']
    })

total = len(lights)
num_groups = len(groups)
num_scenes = len(scenes)
has_multizone = any(l['multizone'] for g in groups.values() for l in g['lights'])

lines = []
if has_multizone:
    mz_lights = [l for g in groups.values() for l in g['lights'] if l['multizone']]
    lines.append(f'Location: **{location}** — {total} lights, {num_groups} rooms, {num_scenes} scenes, {len(mz_lights)} multi-zone device(s).')
else:
    lines.append(f'Location: **{location}** — {total} lights, {num_groups} rooms, {num_scenes} scenes.')

lines.append('')
lines.append('### Rooms and Lights')
lines.append('')
lines.append('| Room | Group ID | Lights |')
lines.append('|------|----------|--------|')
for gid, g in sorted(groups.items(), key=lambda x: x[1]['name']):
    light_list = ', '.join(
        f\"{l['label']}{'  ⚡multizone' if l['multizone'] else ''}\"
        for l in g['lights']
    )
    lines.append(f\"| {g['name']} | \`{gid}\` | {light_list} |\")

lines.append('')
lines.append('### Scenes')
lines.append('')
lines.append('| Scene | UUID |')
lines.append('|-------|------|')
for s in sorted(scenes, key=lambda x: x.get('name', '')):
    lines.append(f\"| {s['name']} | \`{s['uuid']}\` |\")

if has_multizone:
    lines.append('')
    lines.append('### Multi-zone Devices')
    lines.append('')
    for l in mz_lights:
        lines.append(f\"- **{l['label']}** (\`id:{l['id']}\`) — supports zone-based gradients\")

print('\n'.join(lines))
" "$LIGHTS" "$SCENES")

# Generate SKILL.md from template
TEMPLATE=$(cat "$SKILL_DIR/SKILL.md.template")
echo "${TEMPLATE/\{\{DEVICE_CONTEXT\}\}/$CONTEXT}" > "$SKILL_DIR/SKILL.md"

# Count what we found
NUM_LIGHTS=$(echo "$LIGHTS" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")
NUM_SCENES=$(echo "$SCENES" | python3 -c "import json,sys; print(len(json.load(sys.stdin)))")

echo ""
echo "✅ Setup complete!"
echo "   📍 $(echo "$LIGHTS" | python3 -c "import json,sys; print(json.load(sys.stdin)[0]['location']['name'])")"
echo "   💡 $NUM_LIGHTS lights discovered"
echo "   🎨 $NUM_SCENES scenes found"
echo "   📄 SKILL.md generated with your device context"
echo ""
echo "Install the skill by copying this directory into your OpenClaw skills folder:"
echo "   cp -r $SKILL_DIR /path/to/openclaw/workspace/skills/lifx"
```

