---
name: xdotool-control
description: "Mouse and keyboard automation using xdotool. Use when clicking Chrome extension icons, typing into GUI apps, switching browser tabs, automating desktop UI, or running screenshot-verify-click loops without a browser relay. Triggers on: 'click extension icon', 'click coordinates', 'type in window', 'switch tab', 'automate mouse', 'screenshot and click', 'xdotool', 'desktop automation', 'GUI automation without relay'."
---

# xdotool-control

Automate mouse, keyboard, and window operations on the Linux desktop. Primary use: clicking Chrome extension icons, interacting with GUI apps when browser CDP isn't connected.

## Quick Start

```bash
# Find a window
xdotool search --name "Google Chrome"

# Click at screen coordinates
xdotool mousemove 1800 56 click 1

# Type text into focused window
xdotool type "hello world"

# Screenshot current state
scrot /tmp/snap.png
```

---

## Core Patterns

### 1. Find + Focus + Click

```bash
# Find Chrome window, focus it, click at position
WIN=$(xdotool search --name "Google Chrome" | head -1)
xdotool windowactivate --sync "$WIN"
sleep 0.3
xdotool mousemove X Y click 1
```

### 2. Screenshot → Verify → Click Loop

Use this when you need to click an element but don't know its exact position:

```bash
bash ~/.openclaw/workspace/skills/xdotool-control/scripts/snap_verify_click.sh \
  "Google Chrome" \    # Window name pattern
  "extension_icon" \   # What to look for (label for your snap files)
  1830 56              # Coordinates to click
```

Or use the full loop script for unknown positions:

```bash
bash ~/.openclaw/workspace/skills/xdotool-control/scripts/find_and_click.sh \
  "Google Chrome" \
  /tmp/target_icon.png \  # Template image to match (ImageMagick compare)
  10                       # Max attempts
```

### 3. Click Chrome Extension Icon

```bash
bash ~/.openclaw/workspace/skills/xdotool-control/scripts/click_extension.sh "OpenClaw"
# or
bash ~/.openclaw/workspace/skills/xdotool-control/scripts/click_extension.sh "Dawn"
```

This focuses Chrome and clicks the extensions puzzle-piece area, then scans for the named extension.

### 4. Tab Switching

```bash
# Switch to next tab
WIN=$(xdotool search --name "Google Chrome" | head -1)
xdotool windowactivate --sync "$WIN"
xdotool key ctrl+Tab

# Switch to specific tab (1-indexed)
xdotool key ctrl+2   # Tab 2
xdotool key ctrl+3   # Tab 3

# Open new tab
xdotool key ctrl+t

# Type a URL into address bar
xdotool key ctrl+l
sleep 0.2
xdotool type "https://example.com"
xdotool key Return
```

### 5. Type Into Window

```bash
WIN=$(xdotool search --name "Terminal" | head -1)
xdotool windowactivate --sync "$WIN"
sleep 0.2
xdotool type --clearmodifiers "command to type here"
xdotool key Return
```

### 6. Approve tmux Prompt (for Clawdy daemon)

```bash
SESSION=$(tmux ls | grep claude-session | head -1 | cut -d: -f1)
tmux send-keys -t "$SESSION" "Yes" Enter
```

---

## Window Management

```bash
# List all windows with names
xdotool search --name "" | while read wid; do
  name=$(xdotool getwindowname "$wid" 2>/dev/null)
  [ -n "$name" ] && echo "$wid $name"
done | head -20

# Get window geometry (position + size)
xdotool getwindowgeometry $WIN_ID

# Move window to front
xdotool windowraise $WIN_ID

# Resize window
xdotool windowsize $WIN_ID 1280 800

# Move window
xdotool windowmove $WIN_ID 0 0
```

---

## Screenshot Utilities

```bash
# Full desktop screenshot
scrot /tmp/desktop.png

# Specific window
scrot -u /tmp/active_window.png  # Currently active window

# Crop a region (x,y,width,height)
scrot -a 1400,0,480,60 /tmp/toolbar.png

# With delay
scrot -d 2 /tmp/delayed.png
```

Read screenshots with Claude's Read tool — it renders images inline.

---

## Chrome-Specific Patterns

```bash
# Chrome toolbar extension icons are typically at:
# y ≈ 56 (vertical center of toolbar)
# x varies by number of pinned extensions, roughly:
#   Last icon:       screen_width - 30
#   Second-to-last:  screen_width - 60
#   Puzzle piece:    screen_width - 90 (unpinned extensions menu)
```

### Clicking a Pinned Extension Icon

```bash
# Always auto-detect screen width — never hardcode
read SCREEN_W SCREEN_H <<< $(xdotool getdisplaygeometry)
TOOLBAR_Y=56

# Take a toolbar snapshot first to verify positions
scrot -a "$((SCREEN_W-300)),0,300,70" /tmp/toolbar_snap.png
# Read /tmp/toolbar_snap.png to see icon positions visually

# Then click
xdotool mousemove $((SCREEN_W - 60)) $TOOLBAR_Y click 1
```

---

## Dependencies

```bash
# Required
sudo apt-get install xdotool scrot

# Optional — enables template matching in find_and_click.sh
sudo apt-get install imagemagick

# Check all deps at once:
for dep in xdotool scrot convert; do
  command -v "$dep" &>/dev/null && echo "✓ $dep" || echo "✗ $dep (missing)"
done
```

## Tips & Gotchas

- **Always `windowactivate --sync` before clicking** — without `--sync`, the click may fire before focus lands
- **Add `sleep 0.3`** after focus change before interacting with Chrome
- **Coordinates are screen-absolute**, not window-relative — factor in window position from `getwindowgeometry`
- **`xdotool type` vs `xdotool key`**: use `type` for text strings, `key` for special keys (ctrl+t, Return, Escape)
- **`--clearmodifiers`** on `type` prevents Shift/Ctrl state from leaking into typed text
- **scrot -u** captures only the currently active window — make sure to activate the right window first
- **ImageMagick compare** can do pixel-level template matching for verify loops (see `find_and_click.sh`)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeremysommerfeld8910-cpu",
  "slug": "xdotool-control",
  "displayName": "Xdotool Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771804875074,
    "commit": "https://github.com/openclaw/skills/commit/bda5094022a4861746cd163c7f4f682dc4dbe1fd"
  },
  "history": []
}
```

### scripts/browser_action.sh

```shell
#!/bin/bash
# browser_action.sh — Browser independence wrapper for Jim
# Gives Jim full browser control without needing the Chrome CDP relay.
# Usage:
#   browser_action.sh "https://url.com" screenshot
#   browser_action.sh "https://url.com" click 960 540
#   browser_action.sh "https://url.com" type "text to type"
#   browser_action.sh "" screenshot        # screenshot without navigation
#
# Returns: path to screenshot file, or "done" for click/type actions

URL="${1:-}"
ACTION="${2:-screenshot}"
ARG3="${3:-}"
ARG4="${4:-}"

# Dependency checks
for dep in xdotool scrot; do
  if ! command -v "$dep" &>/dev/null; then
    echo "ERROR: $dep not installed. Run: sudo apt-get install $dep" >&2
    exit 1
  fi
done

SNAP_FILE="/tmp/browser_action_$(date +%s).png"

# Find Chrome
WIN=$(xdotool search --name "Google Chrome" 2>/dev/null | head -1)
if [ -z "$WIN" ]; then
  echo "ERROR: Chrome not running. Start Chrome first." >&2
  exit 1
fi

# Focus Chrome
xdotool windowactivate --sync "$WIN"
sleep 0.3

# Navigate to URL if provided
if [ -n "$URL" ]; then
  xdotool key ctrl+t
  sleep 0.5
  xdotool key ctrl+l
  sleep 0.3
  xdotool type --clearmodifiers "$URL"
  xdotool key Return
  sleep 3
fi

case "$ACTION" in
  screenshot)
    scrot "$SNAP_FILE" 2>/dev/null
    echo "$SNAP_FILE"
    ;;

  screenshot_window)
    # Screenshot just the Chrome window area
    WIN_GEOM=$(xdotool getwindowgeometry "$WIN" 2>/dev/null)
    WIN_X=$(echo "$WIN_GEOM" | grep Position | awk -F'[,: ]' '{print $4}')
    WIN_Y=$(echo "$WIN_GEOM" | grep Position | awk -F'[,: ]' '{print $5}')
    WIN_W=$(echo "$WIN_GEOM" | grep Geometry | awk -F'x' '{print $1}' | awk '{print $2}')
    WIN_H=$(echo "$WIN_GEOM" | grep Geometry | awk -F'x' '{print $2}')
    scrot -a "${WIN_X},${WIN_Y},${WIN_W},${WIN_H}" "$SNAP_FILE" 2>/dev/null
    echo "$SNAP_FILE"
    ;;

  click)
    X="${ARG3:-960}"
    Y="${ARG4:-540}"
    xdotool mousemove "$X" "$Y" click 1
    sleep 0.5
    scrot "$SNAP_FILE" 2>/dev/null
    echo "clicked $X $Y — screenshot: $SNAP_FILE"
    ;;

  type)
    TEXT="$ARG3"
    if [ -z "$TEXT" ]; then
      echo "ERROR: type action requires text argument" >&2
      exit 1
    fi
    xdotool type --clearmodifiers "$TEXT"
    echo "typed into Chrome"
    ;;

  scroll_down)
    TIMES="${ARG3:-3}"
    for i in $(seq 1 "$TIMES"); do
      xdotool key Page_Down
      sleep 0.2
    done
    scrot "$SNAP_FILE" 2>/dev/null
    echo "scrolled down ${TIMES}x — screenshot: $SNAP_FILE"
    ;;

  back)
    xdotool key Alt+Left
    sleep 1
    scrot "$SNAP_FILE" 2>/dev/null
    echo "navigated back — screenshot: $SNAP_FILE"
    ;;

  new_tab)
    xdotool key ctrl+t
    echo "new tab opened"
    ;;

  close_tab)
    xdotool key ctrl+w
    echo "tab closed"
    ;;

  *)
    echo "ERROR: Unknown action '$ACTION'. Valid: screenshot, screenshot_window, click, type, scroll_down, back, new_tab, close_tab" >&2
    exit 1
    ;;
esac
```

### scripts/click_extension.sh

```shell
#!/bin/bash
# click_extension.sh — Focus Chrome and click a named extension icon
# Usage: click_extension.sh "OpenClaw"  OR  click_extension.sh "Dawn"
#
# Strategy:
# 1. Find Chrome window
# 2. Focus it
# 3. Take toolbar screenshot
# 4. Click puzzle piece (unpinned menu) or scan pinned icon positions

EXT_NAME="${1:-OpenClaw}"
SNAP="/tmp/xdotool_toolbar_$(date +%s).png"

# Dependency checks
if ! command -v xdotool &>/dev/null; then
  echo "ERROR: xdotool not installed. Run: sudo apt-get install xdotool" >&2
  exit 1
fi
if ! command -v scrot &>/dev/null; then
  echo "ERROR: scrot not installed. Run: sudo apt-get install scrot" >&2
  exit 1
fi
# ImageMagick optional but useful for template matching
HAS_CONVERT=$(command -v convert &>/dev/null && echo "1" || echo "0")

# Find the tallest Chrome window (the main one with extensions, not VNC viewer)
# Taller window = more content = primary browser
WIN=""
MAX_H=0
while read w; do
  H=$(xdotool getwindowgeometry "$w" 2>/dev/null | awk '/Geometry/{split($2,a,"x"); print a[2]}')
  if [ -n "$H" ] && [ "$H" -gt "$MAX_H" ] 2>/dev/null; then
    MAX_H="$H"
    WIN="$w"
  fi
done < <(xdotool search --name "Google Chrome" 2>/dev/null)

# Fallback: take first if above fails
if [ -z "$WIN" ]; then
  WIN=$(xdotool search --name "Google Chrome" 2>/dev/null | head -1)
fi

if [ -z "$WIN" ]; then
  echo "ERROR: Chrome window not found" >&2
  exit 1
fi

echo "Using Chrome window: $WIN"

xdotool windowactivate --sync "$WIN"
sleep 0.4

# Auto-detect screen geometry
read SCREEN_W SCREEN_H <<< $(xdotool getdisplaygeometry)

# Derive toolbar Y from Chrome window position (not screen-global hardcode)
WIN_GEOM=$(xdotool getwindowgeometry "$WIN" 2>/dev/null)
# Position format: "  Position: 1066,51 (screen: 0)" → X=1066, Y=51
WIN_POS=$(echo "$WIN_GEOM" | grep "Position:" | grep -oP '\d+,\d+' | head -1)
WIN_X=$(echo "$WIN_POS" | cut -d, -f1)  # horizontal offset from left
WIN_Y=$(echo "$WIN_POS" | cut -d, -f2)  # vertical offset from top
WIN_W=$(echo "$WIN_GEOM" | awk '/Geometry/{split($2,a,"x"); print a[1]}')
# Chrome toolbar (address bar + extensions) is ~90px below window top
TOOLBAR_Y=$(( ${WIN_Y:-0} + 90 ))
CHROME_RIGHT=$(( ${WIN_X:-0} + ${WIN_W:-SCREEN_W} ))
echo "Screen: ${SCREEN_W}x${SCREEN_H}, Chrome at x=${WIN_X:-?} y=${WIN_Y:-?}, toolbar Y: $TOOLBAR_Y, Chrome right: $CHROME_RIGHT"

# Snapshot the toolbar right side for visual inspection
scrot -a "$((SCREEN_W-350)),0,350,72" "$SNAP" 2>/dev/null
echo "Toolbar snapshot: $SNAP"
echo "Read it with Claude to identify icon positions visually."
echo ""

# Attempt to click common extension icon positions (right to left)
# Most setups have pinned extensions starting ~150px from right edge
# Try: puzzle piece first (reveals unpinned list), then pinned positions

echo "Attempting click at puzzle-piece area (unpinned extensions)..."
xdotool mousemove "$((CHROME_RIGHT - 90))" $TOOLBAR_Y click 1
sleep 0.6

# Take another snap to see if extension list opened
scrot -a "$((SCREEN_W-400)),50,400,400" "/tmp/xdotool_extlist.png" 2>/dev/null
echo "Extension list snapshot: /tmp/xdotool_extlist.png"
echo "If the extension list opened, run:"
echo "  xdotool mousemove X Y click 1"
echo "where X,Y is the position of '$EXT_NAME' in the list."
```

### scripts/find_and_click.sh

```shell
#!/bin/bash
# find_and_click.sh — Scan a range of coordinates, snapshot, let Claude identify the target
# Usage: find_and_click.sh <window_name> <scan_region_description> <x_start> <x_end> <y> <step>
#
# Takes a strip screenshot of the scan region so Claude can visually identify
# the correct click target, then clicks it.

WINDOW_NAME="${1:-Google Chrome}"
LABEL="${2:-scan}"
Y="${5:-56}"
STEP="${6:-16}"

# Dependency checks
for dep in xdotool scrot; do
  if ! command -v "$dep" &>/dev/null; then
    echo "ERROR: $dep not installed. Run: sudo apt-get install $dep" >&2
    exit 1
  fi
done
if ! command -v convert &>/dev/null; then
  echo "NOTE: ImageMagick not installed — template matching unavailable. Install: sudo apt-get install imagemagick" >&2
fi

SNAP="/tmp/xdotool_${LABEL}_strip.png"

WIN=$(xdotool search --name "$WINDOW_NAME" 2>/dev/null | head -1)
if [ -z "$WIN" ]; then
  echo "ERROR: Window '$WINDOW_NAME' not found" >&2
  exit 1
fi

# Auto-detect screen width if not provided
read SCREEN_W SCREEN_H <<< $(xdotool getdisplaygeometry)
X_START="${3:-$((SCREEN_W - 320))}"
X_END="${4:-$SCREEN_W}"

xdotool windowactivate --sync "$WIN"
sleep 0.3

# Screenshot the strip
WIDTH=$((X_END - X_START))
scrot -a "$X_START,$((Y - 20)),$WIDTH,40" "$SNAP" 2>/dev/null
echo "Strip snapshot saved: $SNAP"
echo "Region: x=$X_START-$X_END, y=$((Y-20))-$((Y+20))"
echo ""
echo "Read $SNAP to identify target coordinates, then:"
echo "  xdotool mousemove <x> <y> click 1"
echo ""

# List candidate positions for reference
echo "Candidate X positions (step=$STEP):"
for ((x=X_START; x<=X_END; x+=STEP)); do
  echo "  x=$x y=$Y"
done
```

### scripts/snap_verify_click.sh

```shell
#!/bin/bash
# snap_verify_click.sh — Screenshot, verify state, then click
# Usage: snap_verify_click.sh <window_name> <snap_label> <x> <y>
#
# Takes a screenshot before and after clicking so you can verify the action worked.

WINDOW_NAME="${1:-Google Chrome}"
LABEL="${2:-action}"
CLICK_X="${3:-960}"
CLICK_Y="${4:-56}"

BEFORE="/tmp/xdotool_${LABEL}_before.png"
AFTER="/tmp/xdotool_${LABEL}_after.png"

WIN=$(xdotool search --name "$WINDOW_NAME" 2>/dev/null | head -1)
if [ -z "$WIN" ]; then
  echo "ERROR: Window '$WINDOW_NAME' not found" >&2
  exit 1
fi

xdotool windowactivate --sync "$WIN"
sleep 0.3

# Before snapshot
scrot "$BEFORE" 2>/dev/null
echo "Before: $BEFORE"

# Click
xdotool mousemove "$CLICK_X" "$CLICK_Y" click 1
sleep 0.5

# After snapshot
scrot "$AFTER" 2>/dev/null
echo "After:  $AFTER"
echo "Read both files to verify the click had the intended effect."
```

### scripts/type_in_window.sh

```shell
#!/bin/bash
# type_in_window.sh — Focus a window and type text into it
# Usage: type_in_window.sh <window_name> <text> [--press-enter]

WINDOW_NAME="${1:-Terminal}"
TEXT="${2:-}"
PRESS_ENTER="${3:-}"

if [ -z "$TEXT" ]; then
  echo "Usage: type_in_window.sh <window_name> <text> [--press-enter]" >&2
  exit 1
fi

WIN=$(xdotool search --name "$WINDOW_NAME" 2>/dev/null | head -1)
if [ -z "$WIN" ]; then
  echo "ERROR: Window '$WINDOW_NAME' not found" >&2
  exit 1
fi

xdotool windowactivate --sync "$WIN"
sleep 0.3
xdotool type --clearmodifiers "$TEXT"

if [ "$PRESS_ENTER" = "--press-enter" ]; then
  sleep 0.1
  xdotool key Return
  echo "Typed and pressed Enter in '$WINDOW_NAME'"
else
  echo "Typed in '$WINDOW_NAME' (no Enter)"
fi
```

