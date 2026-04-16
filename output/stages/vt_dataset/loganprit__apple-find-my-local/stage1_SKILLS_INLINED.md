---
name: find-my
version: 1.0.1
description: Control Apple Find My app via Peekaboo to locate people, devices, and items (AirTags). Use when asked to find keys, wallet, AirTags, locate family members and friends, play sound on lost items, or check device locations. Native app control - no third-party APIs or credential sharing required.
metadata:
  os: [darwin]
  requires:
    bins: [peekaboo, jq]
    env:
      PEEKABOO_BRIDGE_SOCKET: "Path to OpenClaw.app Peekaboo bridge socket (default: ~/Library/Application Support/OpenClaw/bridge.sock)"
    env_optional:
      FM_OUTPUT_DIR: "Directory for screenshot output (default: /tmp)"
  contains_scripts: true
  privacy:
    screenshots: true
    location_data: true
    ui_automation: true
---

# Find My

Control the native Find My app via Peekaboo. No sketchy APIs or credential sharing.

**Run scripts from:** `cd {skillDir}`

## Requirements

| Requirement | Details |
|-------------|---------|
| **OS** | macOS only |
| **Apps** | Find My.app (must be open), OpenClaw.app (provides Peekaboo bridge) |
| **Permissions** | OpenClaw.app needs Screen Recording + Accessibility permissions |
| **Peekaboo** | CLI must be installed and configured |

## Privacy & Security

**What this skill accesses:**
- Location data for people, devices, and items in your Find My app
- Screenshots of the Find My window (stored locally in `/tmp/`)

**What this skill does NOT do:**
- No network requests to third-party services
- No credential storage or Apple ID access
- No data exfiltration — all operations are local UI automation

**Data scope:** The skill can see/interact with anything visible in your Find My app, including:
- Shared locations of family/friends
- Device locations (yours and Family Sharing members)
- AirTag/item locations

**User awareness:** This skill uses mouse clicks and UI automation. You will see the actions happening on screen.

## Known Limitations

1. **`--app "Find My"` hangs** in Peekaboo - use `--window-id` instead
2. **Sidebar items not accessible** - Find My doesn't expose item names via accessibility APIs
3. **Position-based selection** - Select items by position (1st, 2nd, 3rd...) not by name
4. **macOS only** - Requires Peekaboo + OpenClaw.app bridge
5. **Exclusive control** - User cannot interact with the Mac while skill is running (mouse/clicks conflict)

## Quick Reference

| Script | Purpose |
|--------|---------|
| `fm-window.sh` | Get window ID and bounds (JSON) |
| `fm-screenshot.sh [path]` | Capture Find My window |
| `fm-tab.sh <tab>` | Switch tab: `people`, `devices`, `items` |
| `fm-list.sh [tab]` | Screenshot + show sidebar positions |
| `fm-select-item.sh <pos> [tab]` | Select item by position (1, 2, 3...) |
| `fm-locate.sh <pos> [tab]` | Select item and screenshot location |
| `fm-info.sh [path]` | Open info panel, screenshot |
| `fm-play-sound.sh <pos>` | Attempt to play sound on item |
| `fm-click.sh <x> <y>` | Click at relative window coords |

## Workflow Examples

### List available items

```bash
./scripts/fm-list.sh items
# Screenshots the Items tab - view image to see your AirTags/items
```

### Find your keys (if keys are 2nd item in list)

```bash
./scripts/fm-locate.sh 2 items
# Shows location on map, outputs screenshot path
```

### Play sound on keys

```bash
./scripts/fm-play-sound.sh 2
# Selects 2nd item, attempts to click Play Sound
# May require manual click if button not found
```

### Check on a family member

```bash
./scripts/fm-list.sh people
# View screenshot to see who's listed

./scripts/fm-locate.sh 1 people
# Shows first person's location
```

## UI Layout Reference

### Tab Bar (y ≈ 68 from window top)
| Tab | X Position |
|-----|------------|
| People | ~63 |
| Devices | ~154 |
| Items | ~243 |

### Sidebar Items (x ≈ 150)
| Position | Y Coordinate |
|----------|--------------|
| 1st item | ~120 |
| 2nd item | ~174 |
| 3rd item | ~228 |
| 4th item | ~282 |
| (spacing) | +54px each |

## Manual Coordinate Clicks

When automation fails, calculate coordinates manually:

```bash
# Get window position
./scripts/fm-window.sh
# Output: {"x": 824, "y": 62, "width": 1024, "height": 768, "window_id": 2248}

# Click at relative position within window
./scripts/fm-click.sh 150 174   # 2nd sidebar item
./scripts/fm-click.sh 243 68    # Items tab
```

## Info Panel Actions

After selecting an item, click the ⓘ button on the map popup to open the info panel:

| Action | Description |
|--------|-------------|
| **Play Sound** | Make AirTag chirp (items only) |
| **Directions** | Open Maps with directions |
| **Share** | Share location with others |
| **Lost Mode** | Enable contact info sharing |
| **Notifications** | Configure alerts |

## Troubleshooting

**"Find My window not found"**
- Ensure Find My.app is open
- Check OpenClaw.app is running (provides Peekaboo bridge)

**Clicks not registering**
- Window may have moved - re-run `fm-window.sh` for fresh coordinates
- Ensure Find My is frontmost before clicking

**Can't find Play Sound button**
- Open info panel manually (click ⓘ on map popup)
- Then re-run play-sound script

## Future Improvements

When Peekaboo fixes `--app "Find My"`:
- Direct element targeting without coordinate calculation
- Reliable accessibility tree for sidebar items
- Simpler automation flows

## [Additional Markdown]

### README.md

# Find My Skill for OpenClaw

Control Apple's Find My app via Peekaboo UI automation. Locate people, devices, and AirTags without third-party APIs or credential sharing.

## Why This Exists

Most Find My integrations require handing your Apple credentials to sketchy third-party services. This skill controls the native macOS app directly via UI automation - your data never leaves your machine.

## Requirements

- **macOS** (darwin only)
- **Find My.app** must be open
- **OpenClaw.app** with Peekaboo bridge (Screen Recording + Accessibility permissions)
- **peekaboo** CLI installed
- **jq** for JSON parsing

## Installation

Install via [ClawHub](https://clawhub.ai/loganprit/apple-find-my-local) or clone this repo into your skills directory.

## Privacy & Security

**What this skill accesses:**
- Location data for people, devices, and items in your Find My app
- Screenshots of the Find My window (stored locally in `/tmp/`)

**What this skill does NOT do:**
- No network requests to third-party services
- No credential storage or Apple ID access
- No data exfiltration - all operations are local UI automation

## Scripts

| Script | Purpose |
|--------|---------|
| `fm-window.sh` | Get window ID and bounds |
| `fm-screenshot.sh` | Capture Find My window |
| `fm-tab.sh` | Switch tabs (people/devices/items) |
| `fm-list.sh` | List items in a tab |
| `fm-select-item.sh` | Select item by position |
| `fm-locate.sh` | Show item location |
| `fm-info.sh` | Open info panel |
| `fm-play-sound.sh` | Play sound on AirTag |
| `fm-click.sh` | Click at coordinates |

## Known Limitations

1. `--app "Find My"` hangs in Peekaboo - uses `--window-id` workaround
2. Sidebar items not accessible via accessibility APIs - uses position-based selection
3. Cannot use computer while skill is running (mouse/click conflicts)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "loganprit",
  "slug": "apple-find-my-local",
  "displayName": "Find My",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771276043505,
    "commit": "https://github.com/openclaw/skills/commit/50836329e34d25ec66af167b995c2cf0e936b334"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771266482597,
      "commit": "https://github.com/openclaw/skills/commit/f3ad0b90498f94e45ce021a994f5e7712b238fb5"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1771276043751,
      "commit": "https://github.com/openclaw/skills/commit/0874fd4f3173f7c178fb0b9ecd4510f2fc8c03e1"
    }
  ]
}
```

### scripts/fm-click.sh

```shell
#!/bin/bash
# Click at relative coordinates within Find My window
# Usage: fm-click.sh <rel_x> <rel_y>

set -euo pipefail

REL_X="${1:?Usage: fm-click.sh <rel_x> <rel_y>}"
REL_Y="${2:?Usage: fm-click.sh <rel_x> <rel_y>}"

# Validate inputs are positive integers (prevent arithmetic injection)
if ! [[ "$REL_X" =~ ^[0-9]+$ ]] || ! [[ "$REL_Y" =~ ^[0-9]+$ ]]; then
    echo "Error: Coordinates must be positive integers" >&2
    exit 1
fi

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Get window bounds
bounds=$(peekaboo window list --app "Find My" --json 2>/dev/null | jq -r '(.data.windows[0].bounds // .windows[0].bounds) // empty')

if [ -z "$bounds" ]; then
    echo "Error: Find My window not found. Is the app open?" >&2
    exit 1
fi

win_x=$(echo "$bounds" | jq -r '.x')
win_y=$(echo "$bounds" | jq -r '.y')

# Calculate absolute coordinates
abs_x=$((win_x + REL_X))
abs_y=$((win_y + REL_Y))

# Ensure Find My is focused and click
peekaboo app switch --to "Find My" >/dev/null 2>&1
sleep 0.1
peekaboo click --coords "${abs_x},${abs_y}" 2>&1
```

### scripts/fm-info.sh

```shell
#!/bin/bash
# Open info panel for currently selected item and capture screenshot
# Usage: fm-info.sh [output_path]
# Run after selecting an item with fm-select-item.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="${FM_OUTPUT_DIR:-/tmp}"
OUTPUT_PATH="${1:-$OUTPUT_DIR/findmy-info-$(date +%s).png}"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Get window info
window_info=$("$SCRIPT_DIR/fm-window.sh")
window_id=$(echo "$window_info" | jq -r '.window_id')

# Try to find the info button using peekaboo see
result=$(peekaboo see --window-id "$window_id" --json 2>/dev/null)

# Look for info button (various possible labels)
info_btn=$(echo "$result" | jq -r '
  [.data.ui_elements // .ui_elements // [] | .[] |
   select(.is_actionable == true) |
   select(.description != null) |
   select(.description | test("info|detail|more"; "i"))] |
  first // empty')

if [ -n "$info_btn" ] && [ "$info_btn" != "null" ]; then
    info_id=$(echo "$info_btn" | jq -r '.id')
    echo "Found info button, clicking..." >&2
    peekaboo click --on "$info_id" --window-id "$window_id" >/dev/null 2>&1
    sleep 0.5
else
    echo "Note: Could not find info button via accessibility." >&2
    echo "If item was just selected, the info panel may already be visible," >&2
    echo "or you may need to click the (i) button manually on the map popup." >&2
fi

# Capture screenshot
"$SCRIPT_DIR/fm-screenshot.sh" "$OUTPUT_PATH" >/dev/null

echo "Screenshot: $OUTPUT_PATH"
echo ""
echo "Info panel actions (if visible):"
echo "  - Play Sound: Click on the play button"
echo "  - Directions: Opens Maps with directions"
echo "  - Lost Mode: Enable to share contact info"
```

### scripts/fm-list.sh

```shell
#!/bin/bash
# List items in a Find My tab
# Usage: fm-list.sh [people|devices|items]
# Note: Find My's accessibility tree doesn't expose item names reliably.
#       This script captures a screenshot for visual inspection.

set -euo pipefail

TAB="${1:-items}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="${FM_OUTPUT_DIR:-/tmp}"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Switch to the requested tab
"$SCRIPT_DIR/fm-tab.sh" "$TAB" >/dev/null 2>&1
sleep 0.3

# Capture screenshot
timestamp=$(date +%s)
output_path="$OUTPUT_DIR/findmy-${TAB}-list-${timestamp}.png"
"$SCRIPT_DIR/fm-screenshot.sh" "$output_path" >/dev/null

echo "Screenshot saved: $output_path"
echo ""
echo "Note: Find My's sidebar items aren't exposed via accessibility APIs."
echo "View the screenshot to see available ${TAB}."
echo ""
echo "Sidebar layout (approximate Y positions from window top):"
echo "  - First item:  y ≈ 120"
echo "  - Second item: y ≈ 174"
echo "  - Third item:  y ≈ 228"
echo "  - (spacing: ~54px per item)"
echo ""
echo "Use fm-click.sh 150 <y> to select an item."
```

### scripts/fm-locate.sh

```shell
#!/bin/bash
# Locate an item/person/device in Find My by position
# Usage: fm-locate.sh <position> [people|devices|items]
# Position: 1 = first item, 2 = second, etc.
# Returns: Screenshot showing the selected item's location

set -euo pipefail

POSITION="${1:?Usage: fm-locate.sh <position> [people|devices|items]}"
TAB="${2:-items}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="${FM_OUTPUT_DIR:-/tmp}"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Select the item
"$SCRIPT_DIR/fm-select-item.sh" "$POSITION" "$TAB" >/dev/null 2>&1
sleep 0.5

# Capture screenshot showing the location
timestamp=$(date +%s)
output_path="$OUTPUT_DIR/findmy-${TAB}-${POSITION}-${timestamp}.png"
"$SCRIPT_DIR/fm-screenshot.sh" "$output_path" >/dev/null

echo "Screenshot: $output_path"
echo ""
echo "The map should now show item #$POSITION from the $TAB tab."
echo "View the screenshot to see the location and address."
echo ""
echo "To see full info panel, run: fm-info.sh"
```

### scripts/fm-play-sound.sh

```shell
#!/bin/bash
# Play sound on a Find My item (AirTag)
# Usage: fm-play-sound.sh <position>
# Position: 1 = first item in Items tab, 2 = second, etc.
# Note: This is a best-effort automation - requires info panel to be open

set -euo pipefail

POSITION="${1:?Usage: fm-play-sound.sh <position>}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

echo "Attempting to play sound on item #$POSITION..." >&2

# Step 1: Select the item
"$SCRIPT_DIR/fm-select-item.sh" "$POSITION" items >/dev/null 2>&1
sleep 0.5

# Step 2: Get window info for coordinate calculation
window_info=$("$SCRIPT_DIR/fm-window.sh")
window_id=$(echo "$window_info" | jq -r '.window_id')

# Step 3: Try to find Play Sound button in UI
result=$(peekaboo see --window-id "$window_id" --json 2>/dev/null)

play_btn=$(echo "$result" | jq -r '
  [.data.ui_elements // .ui_elements // [] | .[] |
   select(.is_actionable == true) |
   select(.label != null or .description != null) |
   select((.label // .description // "") | test("play|sound"; "i"))] |
  first // empty')

if [ -n "$play_btn" ] && [ "$play_btn" != "null" ]; then
    play_id=$(echo "$play_btn" | jq -r '.id')
    echo "Found Play Sound button, clicking..." >&2
    peekaboo click --on "$play_id" --window-id "$window_id" 2>&1
    echo "Sound should now be playing!"
else
    echo ""
    echo "Could not automatically find 'Play Sound' button." >&2
    echo ""
    echo "Manual steps:" >&2
    echo "1. If not visible, click the (i) info button on the map popup" >&2
    echo "2. Then click 'Play Sound' in the info panel" >&2
    echo ""
    echo "Taking screenshot for reference..." >&2
    "$SCRIPT_DIR/fm-screenshot.sh" "/tmp/findmy-playsound.png" >/dev/null
    echo "Screenshot: /tmp/findmy-playsound.png"
fi
```

### scripts/fm-screenshot.sh

```shell
#!/bin/bash
# Capture Find My window screenshot
# Usage: fm-screenshot.sh [output_path]

set -euo pipefail

OUTPUT_PATH="${1:-/tmp/findmy.png}"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Get window ID (--app flag hangs, so we use --window-id)
window_id=$(peekaboo window list --app "Find My" --json 2>/dev/null | jq -r '(.data.windows[0].window_id // .windows[0].window_id) // empty')

if [ -z "$window_id" ]; then
    echo "Error: Find My window not found. Is the app open?" >&2
    exit 1
fi

# Capture using window ID
peekaboo image --window-id "$window_id" --path "$OUTPUT_PATH" 2>&1

echo "$OUTPUT_PATH"
```

### scripts/fm-select-item.sh

```shell
#!/bin/bash
# Select an item by position in Find My sidebar
# Usage: fm-select-item.sh <position> [people|devices|items]
# Position: 1 = first item, 2 = second, etc.

set -euo pipefail

POSITION="${1:?Usage: fm-select-item.sh <position> [people|devices|items]}"
TAB="${2:-items}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Validate position is a number
if ! [[ "$POSITION" =~ ^[0-9]+$ ]]; then
    echo "Error: Position must be a number (1, 2, 3, ...)" >&2
    exit 1
fi

# Switch to the requested tab
"$SCRIPT_DIR/fm-tab.sh" "$TAB" >/dev/null 2>&1
sleep 0.3

# Calculate Y coordinate based on position
# Sidebar items start around y=120, with ~54px spacing
SIDEBAR_X=150
FIRST_ITEM_Y=120
ITEM_SPACING=54

rel_y=$((FIRST_ITEM_Y + (POSITION - 1) * ITEM_SPACING))

# Click on the item
"$SCRIPT_DIR/fm-click.sh" "$SIDEBAR_X" "$rel_y"

echo "Selected item #$POSITION in $TAB tab"
```

### scripts/fm-tab.sh

```shell
#!/bin/bash
# Switch Find My to a specific tab
# Usage: fm-tab.sh <people|devices|items>

set -euo pipefail

TAB="${1:-items}"

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Tab X coordinates (relative to window)
case "$TAB" in
    people)  TAB_X=63 ;;
    devices) TAB_X=154 ;;
    items)   TAB_X=243 ;;
    *)
        echo "Error: Unknown tab '$TAB'. Use: people, devices, items" >&2
        exit 1
        ;;
esac

TAB_Y=68  # Tab bar Y coordinate

# Get window bounds
bounds=$(peekaboo window list --app "Find My" --json 2>/dev/null | jq -r '(.data.windows[0].bounds // .windows[0].bounds) // empty')

if [ -z "$bounds" ]; then
    echo "Error: Find My window not found. Is the app open?" >&2
    exit 1
fi

win_x=$(echo "$bounds" | jq -r '.x')
win_y=$(echo "$bounds" | jq -r '.y')

# Calculate absolute coordinates
abs_x=$((win_x + TAB_X))
abs_y=$((win_y + TAB_Y))

# Switch to Find My and click
peekaboo app switch --to "Find My" >/dev/null 2>&1
sleep 0.2
peekaboo click --coords "${abs_x},${abs_y}" 2>&1

echo "Switched to $TAB tab"
```

### scripts/fm-window.sh

```shell
#!/bin/bash
# Get Find My window info (id, bounds)
# Returns JSON with window_id, x, y, width, height

set -euo pipefail

# Set bridge socket path - expand $HOME if present in value
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET:-\$HOME/Library/Application Support/OpenClaw/bridge.sock}"
PEEKABOO_BRIDGE_SOCKET="${PEEKABOO_BRIDGE_SOCKET//\$HOME/$HOME}"
export PEEKABOO_BRIDGE_SOCKET

# Get window list for Find My
result=$(peekaboo window list --app "Find My" --json 2>/dev/null)

# Extract first window's info (handle both .data.windows and .windows paths)
window_id=$(echo "$result" | jq -r '(.data.windows[0].window_id // .windows[0].window_id) // empty')
bounds=$(echo "$result" | jq -r '(.data.windows[0].bounds // .windows[0].bounds) // empty')

if [ -z "$window_id" ] || [ "$window_id" = "null" ]; then
    echo "Error: Find My window not found. Is the app open?" >&2
    exit 1
fi

# Output combined JSON
echo "$bounds" | jq --argjson wid "$window_id" '. + {window_id: $wid}'
```

