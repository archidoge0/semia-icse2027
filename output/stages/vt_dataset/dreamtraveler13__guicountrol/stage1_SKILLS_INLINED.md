---
name: linux-gui-control
description: "Control the Linux desktop GUI using xdotool, wmctrl, and dogtail. Use when you need to interact with non-browser applications, simulate mouse/keyboard input, manage windows, or inspect the UI hierarchy of applications on X11/GNOME. Supports: (1) Clicking/typing in apps, (2) Resizing/moving windows, (3) Extracting text-based UI trees from apps (A11y), (4) Taking screenshots for visual analysis."
---

# Linux GUI Control

This skill provides tools and procedures for automating interactions with the Linux desktop environment.

## Quick Start

### 1. Identify Target Window
Use `wmctrl` to find the exact name of the window you want to control.
```bash
wmctrl -l
```

### 2. Inspect UI Hierarchy
For apps supporting accessibility (GNOME apps, Electron apps with `--force-renderer-accessibility`), use the inspection script to find button names without taking screenshots.
```bash
python3 scripts/inspect_ui.py "<app_name>"
```

### 3. Perform Actions
Use `xdotool` via the helper script for common actions.
```bash
# Activate window
./scripts/gui_action.sh activate "<window_name>"

# Click coordinates
./scripts/gui_action.sh click 500 500

# Type text
./scripts/gui_action.sh type "Hello World"

# Press a key
./scripts/gui_action.sh key "Return"
```

## Workflows

### Operating an App via Text UI
1. List windows with `wmctrl -l`.
2. Activate the target window.
3. Run `scripts/inspect_ui.py` to get the list of buttons and inputs.
4. Use `xdotool key Tab` and `Return` to navigate, or `click` if coordinates are known.
5. If text-based inspection fails, fallback to taking a screenshot and using vision.

### Forcing Accessibility in Electron Apps
Many modern apps (VS Code, Discord, Cider, Chrome) need a flag to expose their UI tree:
```bash
pkill <app>
nohup <app> --force-renderer-accessibility > /dev/null 2>&1 &
```

## Tool Reference

- **wmctrl**: Window management (list, activate, move, resize).
- **xdotool**: Input simulation (click, type, key, mousemove).
- **dogtail**: UI tree extraction via AT-SPI (Accessibility bus).
- **scrot**: Lightweight screenshot tool.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dreamtraveler13",
  "slug": "guicountrol",
  "displayName": "Linux GUI  Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769949980822,
    "commit": "https://github.com/clawdbot/skills/commit/2898f44ecb8dbf37212e3800e0d0d5cdc7b8620d"
  },
  "history": []
}
```

### scripts/gui_action.sh

```shell
#!/bin/bash

# A simple wrapper for xdotool and wmctrl actions.
# Usage: ./gui_action.sh <action> <args...>

ACTION=$1
shift

case $ACTION in
    click)
        # click x y
        xdotool mousemove --sync "$1" "$2" click 1
        ;;
    type)
        # type "text"
        xdotool type "$1"
        ;;
    key)
        # key "Return"
        xdotool key "$1"
        ;;
    activate)
        # activate "Window Name"
        wmctrl -a "$1"
        ;;
    list-windows)
        wmctrl -l
        ;;
    screenshot)
        # screenshot filename
        scrot -z "$1"
        ;;
    *)
        echo "Unknown action: $ACTION"
        exit 1
        ;;
esac
```

### scripts/inspect_ui.py

```python
#!/usr/bin/env python3
import sys
import argparse
from dogtail.tree import root

def dump_node(node, depth=0, max_depth=10):
    if depth > max_depth:
        return
    try:
        name = node.name.strip()
        role = node.roleName
        # Only print if it has a name or is an interesting interactive element
        if name or role in ['push button', 'entry', 'menu item', 'toggle button', 'check box']:
            print('  ' * depth + f'<{role}> {name}')
        for child in node.children:
            dump_node(child, depth + 1, max_depth)
    except:
        pass

def main():
    parser = argparse.ArgumentParser(description="Inspect Linux GUI application UI tree.")
    parser.add_argument("app_name", help="Name of the application to inspect.")
    parser.add_argument("--max-depth", type=int, default=15, help="Maximum depth to traverse.")
    args = parser.parse_args()

    try:
        app = root.application(args.app_name)
        print(f"Dump for application: {args.app_name}")
        dump_node(app, max_depth=args.max_depth)
    except Exception as e:
        print(f"Error: Could not find or inspect application '{args.app_name}'. {e}")

if __name__ == "__main__":
    main()
```

