---
name: windows-control
description: Full Windows desktop control. Mouse, keyboard, screenshots - interact with any Windows application like a human.
---

# Windows Control Skill

Full desktop automation for Windows. Control mouse, keyboard, and screen like a human user.

## Quick Start

All scripts are in `skills/windows-control/scripts/`

### Screenshot
```bash
py screenshot.py > output.b64
```
Returns base64 PNG of entire screen.

### Click
```bash
py click.py 500 300              # Left click at (500, 300)
py click.py 500 300 right        # Right click
py click.py 500 300 left 2       # Double click
```

### Type Text
```bash
py type_text.py "Hello World"
```
Types text at current cursor position (10ms between keys).

### Press Keys
```bash
py key_press.py "enter"
py key_press.py "ctrl+s"
py key_press.py "alt+tab"
py key_press.py "ctrl+shift+esc"
```

### Move Mouse
```bash
py mouse_move.py 500 300
```
Moves mouse to coordinates (smooth 0.2s animation).

### Scroll
```bash
py scroll.py up 5      # Scroll up 5 notches
py scroll.py down 10   # Scroll down 10 notches
```

### Window Management (NEW!)
```bash
py focus_window.py "Chrome"           # Bring window to front
py minimize_window.py "Notepad"       # Minimize window
py maximize_window.py "VS Code"       # Maximize window
py close_window.py "Calculator"       # Close window
py get_active_window.py               # Get title of active window
```

### Advanced Actions (NEW!)
```bash
# Click by text (No coordinates needed!)
py click_text.py "Save"               # Click "Save" button anywhere
py click_text.py "Submit" "Chrome"    # Click "Submit" in Chrome only

# Drag and Drop
py drag.py 100 100 500 300            # Drag from (100,100) to (500,300)

# Robust Automation (Wait/Find)
py wait_for_text.py "Ready" "App" 30  # Wait up to 30s for text
py wait_for_window.py "Notepad" 10    # Wait for window to appear
py find_text.py "Login" "Chrome"      # Get coordinates of text
py list_windows.py                    # List all open windows
```

### Read Window Text
```bash
py read_window.py "Notepad"           # Read all text from Notepad
py read_window.py "Visual Studio"     # Read text from VS Code
py read_window.py "Chrome"            # Read text from browser
```
Uses Windows UI Automation to extract actual text (not OCR). Much faster and more accurate than screenshots!

### Read UI Elements (NEW!)
```bash
py read_ui_elements.py "Chrome"               # All interactive elements
py read_ui_elements.py "Chrome" --buttons-only  # Just buttons
py read_ui_elements.py "Chrome" --links-only    # Just links
py read_ui_elements.py "Chrome" --json          # JSON output
```
Returns buttons, links, tabs, checkboxes, dropdowns with coordinates for clicking.

### Read Webpage Content (NEW!)
```bash
py read_webpage.py                     # Read active browser
py read_webpage.py "Chrome"            # Target Chrome specifically
py read_webpage.py "Chrome" --buttons  # Include buttons
py read_webpage.py "Chrome" --links    # Include links with coords
py read_webpage.py "Chrome" --full     # All elements (inputs, images)
py read_webpage.py "Chrome" --json     # JSON output
```
Enhanced browser content extraction with headings, text, buttons, and links.

### Handle Dialogs (NEW!)
```bash
# List all open dialogs
py handle_dialog.py list

# Read current dialog content
py handle_dialog.py read
py handle_dialog.py read --json

# Click button in dialog
py handle_dialog.py click "OK"
py handle_dialog.py click "Save"
py handle_dialog.py click "Yes"

# Type into dialog text field
py handle_dialog.py type "myfile.txt"
py handle_dialog.py type "C:\path\to\file" --field 0

# Dismiss dialog (auto-finds OK/Close/Cancel)
py handle_dialog.py dismiss

# Wait for dialog to appear
py handle_dialog.py wait --timeout 10
py handle_dialog.py wait "Save As" --timeout 5
```
Handles Save/Open dialogs, message boxes, alerts, confirmations, etc.

### Click Element by Name (NEW!)
```bash
py click_element.py "Save"                    # Click "Save" anywhere
py click_element.py "OK" --window "Notepad"   # In specific window
py click_element.py "Submit" --type Button    # Only buttons
py click_element.py "File" --type MenuItem    # Menu items
py click_element.py --list                    # List clickable elements
py click_element.py --list --window "Chrome"  # List in specific window
```
Click buttons, links, menu items by name without needing coordinates.

### Read Screen Region (OCR - Optional)
```bash
py read_region.py 100 100 500 300     # Read text from coordinates
```
Note: Requires Tesseract OCR installation. Use read_window.py instead for better results.

## Workflow Pattern

1. **Read window** - Extract text from specific window (fast, accurate)
2. **Read UI elements** - Get buttons, links with coordinates
3. **Screenshot** (if needed) - See visual layout
4. **Act** - Click element by name or coordinates
5. **Handle dialogs** - Interact with popups/save dialogs
6. **Read window** - Verify changes

## Screen Coordinates

- Origin (0, 0) is top-left corner
- Your screen: 2560x1440 (check with screenshot)
- Use coordinates from screenshot analysis

## Examples

### Open Notepad and type
```bash
# Press Windows key
py key_press.py "win"

# Type "notepad"
py type_text.py "notepad"

# Press Enter
py key_press.py "enter"

# Wait a moment, then type
py type_text.py "Hello from AI!"

# Save
py key_press.py "ctrl+s"
```

### Click in VS Code
```bash
# Read current VS Code content
py read_window.py "Visual Studio Code"

# Click at specific location (e.g., file explorer)
py click.py 50 100

# Type filename
py type_text.py "test.js"

# Press Enter
py key_press.py "enter"

# Verify new file opened
py read_window.py "Visual Studio Code"
```

### Monitor Notepad changes
```bash
# Read current content
py read_window.py "Notepad"

# User types something...

# Read updated content (no screenshot needed!)
py read_window.py "Notepad"
```

## Text Reading Methods

**Method 1: Windows UI Automation (BEST)**
- Use `read_window.py` for any window
- Use `read_ui_elements.py` for buttons/links with coordinates
- Use `read_webpage.py` for browser content with structure
- Gets actual text data (not image-based)

**Method 2: Click by Name (NEW)**
- Use `click_element.py` to click buttons/links by name
- No coordinates needed - finds elements automatically
- Works across all windows or target specific window

**Method 3: Dialog Handling (NEW)**
- Use `handle_dialog.py` for popups, save dialogs, alerts
- Read dialog content, click buttons, type text
- Auto-dismiss with common buttons (OK, Cancel, etc.)

**Method 4: Screenshot + Vision (Fallback)**
- Take full screenshot
- AI reads text visually
- Slower but works for any content

**Method 5: OCR (Optional)**
- Use `read_region.py` with Tesseract
- Requires additional installation
- Good for images/PDFs with text

## Safety Features

- `pyautogui.FAILSAFE = True` (move mouse to top-left to abort)
- Small delays between actions
- Smooth mouse movements (not instant jumps)

## Requirements

- Python 3.11+
- pyautogui (installed ✅)
- pillow (installed ✅)

## Tips

- Always screenshot first to see current state
- Coordinates are absolute (not relative to windows)
- Wait briefly after clicks for UI to update
- Use `ctrl+z` friendly actions when possible

---

**Status:** ✅ READY FOR USE (v2.0 - Dialog & UI Elements)
**Created:** 2026-02-01
**Updated:** 2026-02-02

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spliff7777",
  "slug": "windows-control",
  "displayName": "Windows Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769988173399,
    "commit": "https://github.com/clawdbot/skills/commit/aca5437841ff166cdb1474e1879191c34a2b8d06"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "windows-control",
  "version": "1.0.0",
  "description": "Full Windows desktop control. Mouse, keyboard, screenshots - interact with any Windows application like a human.",
  "main": "SKILL.md",
  "keywords": [
    "windows",
    "automation",
    "desktop",
    "control",
    "gui",
    "mouse",
    "keyboard",
    "openclaw"
  ],
  "author": "Spliff7AI",
  "license": "MIT",
  "files": [
    "SKILL.md",
    "scripts/"
  ]
}
```

### scripts/click.py

```python
#!/usr/bin/env python3
"""
Click - Click at coordinates (x, y, button, clicks)
Usage: py click.py 500 300 left 1
"""
import pyautogui
import sys

if len(sys.argv) < 3:
    print("Usage: py click.py X Y [button] [clicks]")
    sys.exit(1)

x = int(sys.argv[1])
y = int(sys.argv[2])
button = sys.argv[3] if len(sys.argv) > 3 else "left"
clicks = int(sys.argv[4]) if len(sys.argv) > 4 else 1

try:
    pyautogui.click(x, y, clicks=clicks, button=button)
    print(f"Clicked {button} button at ({x}, {y}) {clicks} time(s)")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/click_element.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Click UI Element - Click a button or UI element by its name/text
Usage: py click_element.py "Save"                    # Click "Save" button anywhere
       py click_element.py "OK" --window "Notepad"   # Click OK in specific window
       py click_element.py "Submit" --type Button    # Click only buttons named Submit
       py click_element.py "File" --type MenuItem    # Click menu items

Supports: Button, Hyperlink, MenuItem, TabItem, ListItem, CheckBox, RadioButton
"""
import sys
import io
import argparse
from pywinauto import Desktop
import time

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

CLICKABLE_TYPES = ['Button', 'Hyperlink', 'MenuItem', 'TabItem', 'ListItem', 
                   'CheckBox', 'RadioButton', 'TreeItem', 'DataItem']


def find_and_click(desktop, element_name, window_title=None, control_type=None, exact=False):
    """Find and click a UI element by name."""
    
    # Determine which windows to search
    if window_title:
        windows = []
        for w in desktop.windows():
            if window_title.lower() in w.window_text().lower():
                windows.append(w)
        if not windows:
            return False, f"Window '{window_title}' not found"
    else:
        # Search all visible windows
        windows = desktop.windows()
    
    element_name_lower = element_name.lower()
    candidates = []
    
    for window in windows:
        try:
            for ctrl in window.descendants():
                try:
                    ctrl_type = ctrl.element_info.control_type
                    name = ctrl.window_text().strip() if ctrl.window_text() else ""
                    
                    # Skip if control type filter doesn't match
                    if control_type and ctrl_type != control_type:
                        continue
                    
                    # Check if clickable
                    if ctrl_type not in CLICKABLE_TYPES:
                        continue
                    
                    # Match name
                    if exact:
                        name_match = name == element_name
                    else:
                        name_match = element_name_lower in name.lower()
                    
                    if name_match and ctrl.is_enabled():
                        rect = ctrl.rectangle()
                        candidates.append({
                            'control': ctrl,
                            'name': name,
                            'type': ctrl_type,
                            'window': window.window_text(),
                            'center': ((rect.left + rect.right) // 2, (rect.top + rect.bottom) // 2)
                        })
                except:
                    continue
        except:
            continue
    
    if not candidates:
        return False, f"Element '{element_name}' not found"
    
    # If multiple matches, prefer exact matches
    exact_matches = [c for c in candidates if c['name'].lower() == element_name_lower]
    if exact_matches:
        candidates = exact_matches
    
    # Click the first matching element
    target = candidates[0]
    try:
        target['control'].click()
        return True, f"Clicked [{target['type']}] '{target['name']}' in {target['window']} @ {target['center']}"
    except Exception as e:
        return False, f"Click failed: {e}"


def list_clickable(desktop, window_title=None):
    """List all clickable elements."""
    if window_title:
        windows = []
        for w in desktop.windows():
            if window_title.lower() in w.window_text().lower():
                windows.append(w)
    else:
        windows = desktop.windows()[:5]  # Limit to first 5 windows
    
    elements = []
    for window in windows:
        try:
            win_title = window.window_text()
            for ctrl in window.descendants():
                try:
                    ctrl_type = ctrl.element_info.control_type
                    name = ctrl.window_text().strip() if ctrl.window_text() else ""
                    
                    if ctrl_type in CLICKABLE_TYPES and name and ctrl.is_enabled():
                        rect = ctrl.rectangle()
                        elements.append({
                            'name': name,
                            'type': ctrl_type,
                            'window': win_title,
                            'center': ((rect.left + rect.right) // 2, (rect.top + rect.bottom) // 2)
                        })
                except:
                    continue
        except:
            continue
    
    return elements


def main():
    parser = argparse.ArgumentParser(description='Click UI element by name')
    parser.add_argument('element', nargs='?', help='Element name/text to click')
    parser.add_argument('--window', '-w', help='Target specific window')
    parser.add_argument('--type', '-t', dest='control_type', help='Control type filter (Button, Hyperlink, etc.)')
    parser.add_argument('--exact', '-e', action='store_true', help='Exact name match only')
    parser.add_argument('--list', '-l', action='store_true', help='List clickable elements')
    parser.add_argument('--delay', '-d', type=float, default=0, help='Delay before clicking (seconds)')
    
    args = parser.parse_args()
    desktop = Desktop(backend="uia")
    
    if args.list:
        elements = list_clickable(desktop, args.window)
        if not elements:
            print("No clickable elements found")
        else:
            print(f"Found {len(elements)} clickable elements:\n")
            current_window = None
            for elem in elements:
                if elem['window'] != current_window:
                    current_window = elem['window']
                    print(f"\n=== {current_window} ===")
                print(f"  [{elem['type']}] {elem['name']} @ {elem['center']}")
        return
    
    if not args.element:
        print("Error: Element name required (or use --list)")
        sys.exit(1)
    
    if args.delay > 0:
        time.sleep(args.delay)
    
    success, msg = find_and_click(
        desktop, 
        args.element, 
        window_title=args.window,
        control_type=args.control_type,
        exact=args.exact
    )
    
    print(msg)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### scripts/click_text.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Click Text - Find and click element by text content
Usage: py click_text.py "Button Text" ["Window Name"]
       py click_text.py "Save"
       py click_text.py "Submit" "Chrome"
"""
import sys
import io
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError
import pyautogui

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py click_text.py \"text\" [\"window\"]")
    sys.exit(1)

search_text = sys.argv[1]
window_filter = sys.argv[2] if len(sys.argv) > 2 else None

try:
    desktop = Desktop(backend="uia")
    
    # Get windows to search
    if window_filter:
        windows = [w for w in desktop.windows() if window_filter.lower() in w.window_text().lower()]
    else:
        windows = desktop.windows()
    
    found = False
    for window in windows:
        if not window.window_text():
            continue
            
        try:
            for ctrl in window.descendants():
                try:
                    text = ctrl.window_text()
                    if text and search_text.lower() in text.lower():
                        # Found it! Get coordinates and click
                        rect = ctrl.rectangle()
                        center_x = (rect.left + rect.right) // 2
                        center_y = (rect.top + rect.bottom) // 2
                        
                        pyautogui.click(center_x, center_y)
                        print(f"Clicked '{text}' at ({center_x}, {center_y})")
                        found = True
                        break
                except:
                    pass
            if found:
                break
        except:
            pass
    
    if not found:
        print(f"Error: Text '{search_text}' not found")
        sys.exit(1)
        
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/close_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Close Window
Usage: py close_window.py "Window Title"
"""
import sys
import io
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py close_window.py \"Window Title\"")
    sys.exit(1)

window_title = sys.argv[1]

try:
    desktop = Desktop(backend="uia")
    windows = desktop.windows()
    
    for window in windows:
        if window_title.lower() in window.window_text().lower():
            window.close()
            print(f"Closed: {window.window_text()}")
            sys.exit(0)
            
    print(f"Error: Window containing '{window_title}' not found")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/drag.py

```python
#!/usr/bin/env python3
"""
Drag - Drag from one point to another
Usage: py drag.py x1 y1 x2 y2 [duration]
       py drag.py 100 100 500 300
       py drag.py 100 100 500 300 1.0
"""
import sys
import pyautogui

if len(sys.argv) < 5:
    print("Usage: py drag.py x1 y1 x2 y2 [duration]")
    sys.exit(1)

x1 = int(sys.argv[1])
y1 = int(sys.argv[2])
x2 = int(sys.argv[3])
y2 = int(sys.argv[4])
duration = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5

try:
    pyautogui.moveTo(x1, y1)
    pyautogui.drag(x2 - x1, y2 - y1, duration=duration, button='left')
    print(f"Dragged from ({x1}, {y1}) to ({x2}, {y2})")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/find_text.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Find Text - Find text and return coordinates
Usage: py find_text.py "text" ["window"]
       py find_text.py "Submit"
       py find_text.py "Save" "Notepad"
"""
import sys
import io
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py find_text.py \"text\" [\"window\"]")
    sys.exit(1)

search_text = sys.argv[1]
window_filter = sys.argv[2] if len(sys.argv) > 2 else None

try:
    desktop = Desktop(backend="uia")
    
    if window_filter:
        windows = [w for w in desktop.windows() if window_filter.lower() in w.window_text().lower()]
    else:
        windows = desktop.windows()
    
    for window in windows:
        if not window.window_text():
            continue
            
        try:
            for ctrl in window.descendants():
                try:
                    text = ctrl.window_text()
                    if text and search_text.lower() in text.lower():
                        rect = ctrl.rectangle()
                        center_x = (rect.left + rect.right) // 2
                        center_y = (rect.top + rect.bottom) // 2
                        
                        print(f"Found: '{text}'")
                        print(f"Coordinates: x={center_x}, y={center_y}")
                        print(f"Bounds: left={rect.left}, top={rect.top}, right={rect.right}, bottom={rect.bottom}")
                        sys.exit(0)
                except:
                    pass
        except:
            pass
    
    print(f"Not found: '{search_text}'")
    sys.exit(1)
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/focus_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Focus Window - Bring window to front and focus it
Usage: py focus_window.py "Window Title"
       py focus_window.py "Chrome"
       py focus_window.py "Notepad"
"""
import sys
import io
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py focus_window.py \"Window Title\"")
    sys.exit(1)

window_title = sys.argv[1]

try:
    desktop = Desktop(backend="uia")
    windows = desktop.windows()
    
    for window in windows:
        title = window.window_text()
        if window_title.lower() in title.lower():
            # Restore if minimized
            if window.is_minimized():
                window.restore()
            
            # Set focus
            window.set_focus()
            print(f"Focused: {title}")
            sys.exit(0)
    
    print(f"Error: Window containing '{window_title}' not found")
    sys.exit(1)
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/get_active_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Get Active Window - Print title of currently focused window
Usage: py get_active_window.py
"""
import sys
import io
import pygetwindow as gw

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

try:
    active = gw.getActiveWindow()
    if active:
        print(active.title)
    else:
        print("No active window found")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/handle_dialog.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Handle Dialogs - Detect, read, and interact with Windows dialogs
Usage: py handle_dialog.py list              # List all open dialogs
       py handle_dialog.py read              # Read current active dialog
       py handle_dialog.py click "OK"        # Click button in dialog
       py handle_dialog.py click "Save"      # Click Save button
       py handle_dialog.py type "filename"   # Type into dialog text field
       py handle_dialog.py dismiss           # Click OK/Close/Cancel

Handles: Save dialogs, Open dialogs, Message boxes, Alerts, Confirmations, etc.
"""
import sys
import io
import json
import argparse
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError
import time

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# Common dialog control types and window classes
DIALOG_CLASSES = [
    '#32770',  # Standard Windows dialog
    'Dialog',
    'MessageBox',
    'Alert',
    'Popup',
]

DIALOG_TYPES = [
    'Window',
    'Dialog',
    'Pane'
]

# Common button names for dismissing dialogs
DISMISS_BUTTONS = ['OK', 'Close', 'Cancel', 'Yes', 'No', 'Dismiss', 'Got it', 'Accept', 'Done']


def find_dialogs(desktop):
    """Find all open dialogs/popups."""
    dialogs = []
    
    for window in desktop.windows():
        try:
            title = window.window_text()
            ctrl_type = window.element_info.control_type
            class_name = window.element_info.class_name
            
            # Check if it's a dialog-like window
            is_dialog = (
                ctrl_type in DIALOG_TYPES or
                any(dc in class_name for dc in DIALOG_CLASSES) or
                'dialog' in title.lower() or
                'save' in title.lower() or
                'open' in title.lower() or
                'confirm' in title.lower() or
                'warning' in title.lower() or
                'error' in title.lower() or
                'alert' in title.lower()
            )
            
            if is_dialog and title:
                # Get dialog info
                rect = window.rectangle()
                dialogs.append({
                    'title': title,
                    'class': class_name,
                    'type': ctrl_type,
                    'rect': {
                        'left': rect.left,
                        'top': rect.top,
                        'right': rect.right,
                        'bottom': rect.bottom
                    },
                    'window': window
                })
        except:
            continue
    
    return dialogs


def read_dialog(window):
    """Read all content from a dialog."""
    content = {
        'title': window.window_text(),
        'message': [],
        'buttons': [],
        'text_fields': [],
        'checkboxes': [],
        'dropdowns': [],
        'list_items': []
    }
    
    try:
        for ctrl in window.descendants():
            try:
                ctrl_type = ctrl.element_info.control_type
                name = ctrl.window_text().strip() if ctrl.window_text() else ""
                
                elem = {
                    'name': name,
                    'type': ctrl_type,
                    'enabled': ctrl.is_enabled() if hasattr(ctrl, 'is_enabled') else True
                }
                
                # Get coordinates
                try:
                    rect = ctrl.rectangle()
                    elem['center'] = ((rect.left + rect.right) // 2, (rect.top + rect.bottom) // 2)
                except:
                    pass
                
                if ctrl_type == 'Button' and name:
                    content['buttons'].append(elem)
                elif ctrl_type in ['Text', 'Static'] and name:
                    content['message'].append(name)
                elif ctrl_type in ['Edit', 'ComboBox']:
                    try:
                        elem['value'] = ctrl.get_value() if hasattr(ctrl, 'get_value') else name
                    except:
                        elem['value'] = name
                    content['text_fields'].append(elem)
                elif ctrl_type == 'CheckBox':
                    try:
                        elem['checked'] = ctrl.get_toggle_state() == 1
                    except:
                        pass
                    content['checkboxes'].append(elem)
                elif ctrl_type == 'ListItem' and name:
                    content['list_items'].append(elem)
                    
            except:
                continue
                
    except Exception as e:
        print(f"Error reading dialog: {e}", file=sys.stderr)
    
    # Clean up empty fields
    return {k: v for k, v in content.items() if v}


def click_button(window, button_name):
    """Click a button in the dialog by name."""
    button_name_lower = button_name.lower()
    
    for ctrl in window.descendants():
        try:
            ctrl_type = ctrl.element_info.control_type
            name = ctrl.window_text().strip() if ctrl.window_text() else ""
            
            if ctrl_type == 'Button' and button_name_lower in name.lower():
                if ctrl.is_enabled():
                    ctrl.click()
                    return True, f"Clicked button: {name}"
                else:
                    return False, f"Button '{name}' is disabled"
        except:
            continue
    
    return False, f"Button '{button_name}' not found"


def type_in_field(window, text, field_index=0):
    """Type text into a text field in the dialog."""
    fields = []
    
    for ctrl in window.descendants():
        try:
            ctrl_type = ctrl.element_info.control_type
            if ctrl_type in ['Edit', 'ComboBox'] and ctrl.is_enabled():
                fields.append(ctrl)
        except:
            continue
    
    if not fields:
        return False, "No text fields found in dialog"
    
    if field_index >= len(fields):
        return False, f"Field index {field_index} out of range (found {len(fields)} fields)"
    
    try:
        field = fields[field_index]
        field.set_focus()
        time.sleep(0.1)
        field.type_keys(text, with_spaces=True)
        return True, f"Typed into field {field_index}"
    except Exception as e:
        return False, f"Failed to type: {e}"


def dismiss_dialog(window):
    """Try to dismiss a dialog by clicking common buttons."""
    for button_name in DISMISS_BUTTONS:
        success, msg = click_button(window, button_name)
        if success:
            return True, msg
    
    # Try pressing Escape as fallback
    try:
        window.type_keys('{ESC}')
        return True, "Sent Escape key to dialog"
    except:
        pass
    
    return False, "Could not find any dismiss button"


def main():
    parser = argparse.ArgumentParser(description='Handle Windows dialogs')
    parser.add_argument('action', choices=['list', 'read', 'click', 'type', 'dismiss', 'wait'],
                       help='Action to perform')
    parser.add_argument('value', nargs='?', default='', help='Button name or text to type')
    parser.add_argument('--window', '-w', help='Target specific window by title')
    parser.add_argument('--field', '-f', type=int, default=0, help='Field index for typing')
    parser.add_argument('--timeout', '-t', type=int, default=10, help='Timeout for wait action')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    desktop = Desktop(backend="uia")
    
    if args.action == 'list':
        dialogs = find_dialogs(desktop)
        if args.json:
            # Remove window objects for JSON serialization
            output = [{k: v for k, v in d.items() if k != 'window'} for d in dialogs]
            print(json.dumps(output, indent=2, ensure_ascii=False))
        else:
            if not dialogs:
                print("No dialogs found")
            else:
                print(f"Found {len(dialogs)} dialog(s):\n")
                for i, d in enumerate(dialogs):
                    print(f"{i+1}. {d['title']}")
                    print(f"   Class: {d['class']}, Type: {d['type']}")
                    print()
    
    elif args.action == 'read':
        dialogs = find_dialogs(desktop)
        
        if args.window:
            target = None
            for d in dialogs:
                if args.window.lower() in d['title'].lower():
                    target = d['window']
                    break
            if not target:
                print(f"Dialog '{args.window}' not found")
                sys.exit(1)
        elif dialogs:
            # Get the frontmost/most recent dialog
            target = dialogs[0]['window']
        else:
            print("No dialogs found")
            sys.exit(1)
        
        content = read_dialog(target)
        if args.json:
            # Convert tuples to lists for JSON
            for key in ['buttons', 'text_fields', 'checkboxes']:
                if key in content:
                    for item in content[key]:
                        if 'center' in item:
                            item['center'] = list(item['center'])
            print(json.dumps(content, indent=2, ensure_ascii=False))
        else:
            print(f"Dialog: {content.get('title', 'Unknown')}\n")
            if 'message' in content:
                print("Message:")
                for msg in content['message']:
                    print(f"  {msg}")
                print()
            if 'buttons' in content:
                print("Buttons:")
                for btn in content['buttons']:
                    enabled = "" if btn['enabled'] else " [DISABLED]"
                    coords = f" @ {btn['center']}" if 'center' in btn else ""
                    print(f"  [{btn['name']}]{coords}{enabled}")
                print()
            if 'text_fields' in content:
                print("Text Fields:")
                for i, field in enumerate(content['text_fields']):
                    print(f"  {i}: {field.get('value', '(empty)')}")
                print()
    
    elif args.action == 'click':
        if not args.value:
            print("Error: Button name required")
            sys.exit(1)
        
        dialogs = find_dialogs(desktop)
        if args.window:
            target = None
            for d in dialogs:
                if args.window.lower() in d['title'].lower():
                    target = d['window']
                    break
        elif dialogs:
            target = dialogs[0]['window']
        else:
            # Try finding button in active window
            target = desktop.window(active_only=True)
        
        if not target:
            print("No dialog found")
            sys.exit(1)
        
        success, msg = click_button(target, args.value)
        print(msg)
        sys.exit(0 if success else 1)
    
    elif args.action == 'type':
        if not args.value:
            print("Error: Text to type required")
            sys.exit(1)
        
        dialogs = find_dialogs(desktop)
        if args.window:
            target = None
            for d in dialogs:
                if args.window.lower() in d['title'].lower():
                    target = d['window']
                    break
        elif dialogs:
            target = dialogs[0]['window']
        else:
            target = desktop.window(active_only=True)
        
        if not target:
            print("No dialog found")
            sys.exit(1)
        
        success, msg = type_in_field(target, args.value, args.field)
        print(msg)
        sys.exit(0 if success else 1)
    
    elif args.action == 'dismiss':
        dialogs = find_dialogs(desktop)
        if not dialogs:
            print("No dialogs to dismiss")
            sys.exit(0)
        
        target = dialogs[0]['window']
        if args.window:
            for d in dialogs:
                if args.window.lower() in d['title'].lower():
                    target = d['window']
                    break
        
        success, msg = dismiss_dialog(target)
        print(msg)
        sys.exit(0 if success else 1)
    
    elif args.action == 'wait':
        """Wait for a dialog to appear."""
        start_time = time.time()
        dialog_title = args.value if args.value else None
        
        while time.time() - start_time < args.timeout:
            dialogs = find_dialogs(desktop)
            
            if dialog_title:
                for d in dialogs:
                    if dialog_title.lower() in d['title'].lower():
                        print(f"Dialog found: {d['title']}")
                        sys.exit(0)
            elif dialogs:
                print(f"Dialog found: {dialogs[0]['title']}")
                sys.exit(0)
            
            time.sleep(0.5)
        
        print(f"Timeout: No dialog found after {args.timeout}s")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/key_press.py

```python
#!/usr/bin/env python3
"""
Key Press - Press key combination
Usage: py key_press.py "ctrl+s"
       py key_press.py "enter"
"""
import pyautogui
import sys

if len(sys.argv) < 2:
    print("Usage: py key_press.py \"key_combo\"")
    sys.exit(1)

key_combo = sys.argv[1]

try:
    # Handle key combinations (e.g., "ctrl+s")
    if "+" in key_combo:
        keys = key_combo.split("+")
        pyautogui.hotkey(*keys)
    else:
        pyautogui.press(key_combo)
    
    print(f"Pressed: {key_combo}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/list_windows.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
List Windows - Show all open windows
Usage: py list_windows.py
"""
import sys
import io
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

try:
    desktop = Desktop(backend="uia")
    windows = desktop.windows()
    
    print("Open Windows:")
    print("-" * 60)
    
    for i, window in enumerate(windows, 1):
        try:
            title = window.window_text()
            if title:  # Only show windows with titles
                visible = "visible" if window.is_visible() else "hidden"
                minimized = "minimized" if window.is_minimized() else ""
                status = f"[{visible}]" + (f" [{minimized}]" if minimized else "")
                print(f"{i}. {title} {status}")
        except Exception:
            # Skip windows we can't query
            continue
    
except Exception as e:
    import traceback
    traceback.print_exc()
    sys.exit(1)
```

### scripts/maximize_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Maximize Window
Usage: py maximize_window.py "Window Title"
"""
import sys
import io
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py maximize_window.py \"Window Title\"")
    sys.exit(1)

window_title = sys.argv[1]

try:
    desktop = Desktop(backend="uia")
    windows = desktop.windows()
    
    for window in windows:
        if window_title.lower() in window.window_text().lower():
            if not window.is_maximized():
                window.maximize()
                print(f"Maximized: {window.window_text()}")
            else:
                print(f"Already maximized: {window.window_text()}")
            sys.exit(0)
            
    print(f"Error: Window containing '{window_title}' not found")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/minimize_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Minimize Window
Usage: py minimize_window.py "Window Title"
"""
import sys
import io
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py minimize_window.py \"Window Title\"")
    sys.exit(1)

window_title = sys.argv[1]

try:
    desktop = Desktop(backend="uia")
    windows = desktop.windows()
    
    for window in windows:
        if window_title.lower() in window.window_text().lower():
            if not window.is_minimized():
                window.minimize()
                print(f"Minimized: {window.window_text()}")
            else:
                print(f"Already minimized: {window.window_text()}")
            sys.exit(0)
            
    print(f"Error: Window containing '{window_title}' not found")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/mouse_move.py

```python
#!/usr/bin/env python3
"""
Mouse Move - Move mouse to coordinates
Usage: py mouse_move.py 500 300
"""
import pyautogui
import sys

if len(sys.argv) < 3:
    print("Usage: py mouse_move.py X Y")
    sys.exit(1)

x = int(sys.argv[1])
y = int(sys.argv[2])

try:
    pyautogui.moveTo(x, y, duration=0.2)
    print(f"Moved mouse to ({x}, {y})")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/read_region.py

```python
#!/usr/bin/env python3
"""
Read Screen Region - Extract text from screen coordinates using OCR
Usage: py read_region.py x1 y1 x2 y2
       py read_region.py 100 100 500 300
Note: Requires pytesseract + Tesseract OCR installed
"""
import sys
import pyautogui
from PIL import Image
import io

# Note: This is a fallback method. For better accuracy, install:
# 1. Tesseract OCR: https://github.com/tesseract-ocr/tesseract
# 2. pip install pytesseract
# Then uncomment the pytesseract import

try:
    import pytesseract
    HAS_OCR = True
except ImportError:
    HAS_OCR = False

if len(sys.argv) < 5:
    print("Usage: py read_region.py x1 y1 x2 y2")
    print("Example: py read_region.py 100 100 500 300")
    sys.exit(1)

x1 = int(sys.argv[1])
y1 = int(sys.argv[2])
x2 = int(sys.argv[3])
y2 = int(sys.argv[4])

try:
    # Capture region
    width = x2 - x1
    height = y2 - y1
    
    if width <= 0 or height <= 0:
        print("Error: Invalid coordinates (x2 must be > x1, y2 must be > y1)")
        sys.exit(1)
    
    screenshot = pyautogui.screenshot(region=(x1, y1, width, height))
    
    if HAS_OCR:
        # Extract text using OCR
        text = pytesseract.image_to_string(screenshot)
        if text.strip():
            print(text.strip())
        else:
            print("No text detected in region")
    else:
        print("OCR not available. Install tesseract and pytesseract:")
        print("  1. Download Tesseract: https://github.com/tesseract-ocr/tesseract")
        print("  2. pip install pytesseract")
        print("\nFor now, use read_window.py for UI text extraction")
        sys.exit(1)
        
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/read_ui_elements.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read UI Elements - Extract buttons, links, and interactive elements from a window
Usage: py read_ui_elements.py "Window Title"
       py read_ui_elements.py "Chrome"
       py read_ui_elements.py "Chrome" --buttons-only
       py read_ui_elements.py "Chrome" --links-only

Returns structured list of interactive elements with their names and types.
"""
import sys
import io
import json
import argparse
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def get_ui_elements(window, buttons_only=False, links_only=False):
    """Extract interactive UI elements from a window."""
    elements = {
        'buttons': [],
        'links': [],
        'menu_items': [],
        'list_items': [],
        'tabs': [],
        'checkboxes': [],
        'radio_buttons': [],
        'text_fields': [],
        'dropdowns': [],
        'other': []
    }
    
    try:
        for ctrl in window.descendants():
            try:
                ctrl_type = ctrl.element_info.control_type
                name = ctrl.window_text().strip() if ctrl.window_text() else ""
                
                # Skip empty names for most types
                if not name and ctrl_type not in ['Edit', 'Document']:
                    continue
                
                elem_info = {
                    'name': name,
                    'type': ctrl_type,
                    'enabled': ctrl.is_enabled() if hasattr(ctrl, 'is_enabled') else True
                }
                
                # Try to get bounding rect for click coordinates
                try:
                    rect = ctrl.rectangle()
                    elem_info['rect'] = {
                        'left': rect.left,
                        'top': rect.top,
                        'right': rect.right,
                        'bottom': rect.bottom,
                        'center_x': (rect.left + rect.right) // 2,
                        'center_y': (rect.top + rect.bottom) // 2
                    }
                except:
                    pass
                
                # Categorize by control type
                if ctrl_type == 'Button':
                    elements['buttons'].append(elem_info)
                elif ctrl_type == 'Hyperlink':
                    elements['links'].append(elem_info)
                elif ctrl_type == 'MenuItem':
                    elements['menu_items'].append(elem_info)
                elif ctrl_type == 'ListItem':
                    elements['list_items'].append(elem_info)
                elif ctrl_type == 'TabItem':
                    elements['tabs'].append(elem_info)
                elif ctrl_type == 'CheckBox':
                    elements['checkboxes'].append(elem_info)
                elif ctrl_type == 'RadioButton':
                    elements['radio_buttons'].append(elem_info)
                elif ctrl_type in ['Edit', 'Document']:
                    elem_info['value'] = name[:100] if name else ""  # Truncate long text
                    elements['text_fields'].append(elem_info)
                elif ctrl_type == 'ComboBox':
                    elements['dropdowns'].append(elem_info)
                elif name:  # Other interactive elements with names
                    elements['other'].append(elem_info)
                    
            except Exception:
                continue
                
    except Exception as e:
        print(f"Error scanning elements: {e}", file=sys.stderr)
    
    # Filter if requested
    if buttons_only:
        return {'buttons': elements['buttons']}
    elif links_only:
        return {'links': elements['links']}
    
    # Remove empty categories
    return {k: v for k, v in elements.items() if v}


def main():
    parser = argparse.ArgumentParser(description='Read UI elements from a window')
    parser.add_argument('window_title', help='Window title to search for')
    parser.add_argument('--buttons-only', action='store_true', help='Only return buttons')
    parser.add_argument('--links-only', action='store_true', help='Only return links')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    
    args = parser.parse_args()
    
    try:
        desktop = Desktop(backend="uia")
        windows = desktop.windows()
        matching_window = None
        
        for window in windows:
            title = window.window_text()
            if args.window_title.lower() in title.lower():
                matching_window = window
                break
        
        if not matching_window:
            print(f"Error: Window containing '{args.window_title}' not found")
            print("\nAvailable windows:")
            for w in windows:
                if w.window_text():
                    print(f"  - {w.window_text()}")
            sys.exit(1)
        
        elements = get_ui_elements(
            matching_window, 
            buttons_only=args.buttons_only,
            links_only=args.links_only
        )
        
        if args.json:
            print(json.dumps(elements, indent=2, ensure_ascii=False))
        else:
            print(f"Window: {matching_window.window_text()}\n")
            for category, items in elements.items():
                if items:
                    print(f"=== {category.upper()} ({len(items)}) ===")
                    for item in items:
                        coords = ""
                        if 'rect' in item:
                            coords = f" @ ({item['rect']['center_x']}, {item['rect']['center_y']})"
                        enabled = "" if item.get('enabled', True) else " [DISABLED]"
                        print(f"  [{item['type']}] {item['name']}{coords}{enabled}")
                    print()
                    
    except ElementNotFoundError:
        print(f"Error: Window '{args.window_title}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/read_webpage.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read Webpage - Extract content from browser windows with enhanced element detection
Usage: py read_webpage.py                           # Read active browser window
       py read_webpage.py "Chrome"                  # Read Chrome specifically
       py read_webpage.py "Firefox" --buttons       # Include buttons
       py read_webpage.py "Edge" --links            # Include links with URLs
       py read_webpage.py "Chrome" --full           # Full extraction (all elements)

Returns structured content from browser webpages.
"""
import sys
import io
import json
import argparse
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

BROWSER_NAMES = ['chrome', 'firefox', 'edge', 'brave', 'opera', 'vivaldi', 'arc']


def is_browser_window(title):
    """Check if window title indicates a browser."""
    title_lower = title.lower()
    return any(browser in title_lower for browser in BROWSER_NAMES)


def find_browser_window(desktop, browser_hint=None):
    """Find a browser window."""
    windows = desktop.windows()
    
    for window in windows:
        try:
            title = window.window_text()
            if browser_hint:
                if browser_hint.lower() in title.lower():
                    return window, title
            elif is_browser_window(title):
                return window, title
        except:
            continue
    
    return None, None


def extract_webpage_content(window, include_buttons=False, include_links=False, full=False):
    """Extract content from a browser window."""
    content = {
        'title': window.window_text(),
        'text': [],
        'headings': [],
        'buttons': [],
        'links': [],
        'inputs': [],
        'images': []
    }
    
    try:
        for ctrl in window.descendants():
            try:
                ctrl_type = ctrl.element_info.control_type
                name = ctrl.window_text().strip() if ctrl.window_text() else ""
                
                if not name:
                    continue
                
                # Skip very long text (probably not useful)
                if len(name) > 1000:
                    name = name[:1000] + "..."
                
                elem = {'name': name, 'type': ctrl_type}
                
                # Get coordinates for clickable elements
                if ctrl_type in ['Button', 'Hyperlink', 'Link']:
                    try:
                        rect = ctrl.rectangle()
                        elem['center'] = ((rect.left + rect.right) // 2, (rect.top + rect.bottom) // 2)
                    except:
                        pass
                
                # Categorize content
                if ctrl_type in ['Text', 'Static']:
                    # Check if it looks like a heading
                    if len(name) < 100 and name.isupper() or name.endswith(':'):
                        content['headings'].append(name)
                    else:
                        content['text'].append(name)
                        
                elif ctrl_type == 'Button' and (include_buttons or full):
                    content['buttons'].append(elem)
                    
                elif ctrl_type in ['Hyperlink', 'Link'] and (include_links or full):
                    # Try to get the URL
                    try:
                        automation_id = ctrl.element_info.automation_id
                        if automation_id and automation_id.startswith('http'):
                            elem['url'] = automation_id
                    except:
                        pass
                    content['links'].append(elem)
                    
                elif ctrl_type in ['Edit', 'ComboBox'] and full:
                    try:
                        elem['value'] = ctrl.get_value() if hasattr(ctrl, 'get_value') else ""
                    except:
                        elem['value'] = ""
                    content['inputs'].append(elem)
                    
                elif ctrl_type == 'Image' and full:
                    content['images'].append(elem)
                    
            except:
                continue
                
    except Exception as e:
        content['error'] = str(e)
    
    # Remove duplicates from text
    seen = set()
    unique_text = []
    for t in content['text']:
        if t not in seen:
            seen.add(t)
            unique_text.append(t)
    content['text'] = unique_text
    
    # Clean up empty fields
    return {k: v for k, v in content.items() if v}


def main():
    parser = argparse.ArgumentParser(description='Read content from browser window')
    parser.add_argument('browser', nargs='?', help='Browser name to target')
    parser.add_argument('--buttons', '-b', action='store_true', help='Include buttons')
    parser.add_argument('--links', '-l', action='store_true', help='Include links')
    parser.add_argument('--full', '-f', action='store_true', help='Full extraction (all elements)')
    parser.add_argument('--json', '-j', action='store_true', help='Output as JSON')
    parser.add_argument('--max-text', type=int, default=50, help='Max text items to show')
    
    args = parser.parse_args()
    desktop = Desktop(backend="uia")
    
    window, title = find_browser_window(desktop, args.browser)
    
    if not window:
        print("No browser window found")
        print("\nAvailable windows:")
        for w in desktop.windows():
            t = w.window_text()
            if t:
                print(f"  - {t}")
        sys.exit(1)
    
    content = extract_webpage_content(
        window,
        include_buttons=args.buttons,
        include_links=args.links,
        full=args.full
    )
    
    if args.json:
        # Convert tuples to lists for JSON
        for key in ['buttons', 'links', 'inputs']:
            if key in content:
                for item in content[key]:
                    if 'center' in item:
                        item['center'] = list(item['center'])
        print(json.dumps(content, indent=2, ensure_ascii=False))
    else:
        print(f"Page: {content.get('title', 'Unknown')}\n")
        
        if 'headings' in content:
            print("=== HEADINGS ===")
            for h in content['headings'][:20]:
                print(f"  # {h}")
            print()
        
        if 'text' in content:
            print("=== TEXT CONTENT ===")
            for i, t in enumerate(content['text'][:args.max_text]):
                # Clean up text for display
                display = t.replace('\n', ' ').replace('\r', '')[:200]
                print(f"  {display}")
            if len(content['text']) > args.max_text:
                print(f"  ... and {len(content['text']) - args.max_text} more items")
            print()
        
        if 'buttons' in content:
            print("=== BUTTONS ===")
            for btn in content['buttons'][:20]:
                coords = f" @ {btn['center']}" if 'center' in btn else ""
                print(f"  [{btn['name']}]{coords}")
            print()
        
        if 'links' in content:
            print("=== LINKS ===")
            for link in content['links'][:30]:
                url = f" -> {link['url']}" if 'url' in link else ""
                coords = f" @ {link['center']}" if 'center' in link else ""
                print(f"  {link['name']}{url}{coords}")
            print()
        
        if 'inputs' in content:
            print("=== INPUT FIELDS ===")
            for inp in content['inputs'][:10]:
                print(f"  [{inp['name']}]: {inp.get('value', '')}")
            print()


if __name__ == "__main__":
    main()
```

### scripts/read_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Read Window - Extract text from a specific window
Usage: py read_window.py "Window Title"
       py read_window.py "Notepad"
       py read_window.py "Visual Studio Code"
"""
import sys
import io
from pywinauto import Desktop
from pywinauto.findwindows import ElementNotFoundError

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py read_window.py \"Window Title\"")
    sys.exit(1)

window_title = sys.argv[1]

try:
    # Get all windows
    desktop = Desktop(backend="uia")
    
    # Find window by partial title match
    windows = desktop.windows()
    matching_window = None
    
    for window in windows:
        title = window.window_text()
        if window_title.lower() in title.lower():
            matching_window = window
            break
    
    if not matching_window:
        print(f"Error: Window containing '{window_title}' not found")
        print("\nAvailable windows:")
        for w in windows:
            if w.window_text():  # Only show windows with titles
                print(f"  - {w.window_text()}")
        sys.exit(1)
    
    # Get all text from the window
    texts = []
    try:
        # Try to get all child controls with text
        for ctrl in matching_window.descendants():
            try:
                text = ctrl.window_text()
                if text and text.strip():
                    texts.append(text.strip())
            except:
                pass
    except:
        pass
    
    if texts:
        # Remove duplicates while preserving order
        seen = set()
        unique_texts = []
        for t in texts:
            if t not in seen:
                seen.add(t)
                unique_texts.append(t)
        
        print("\n".join(unique_texts))
    else:
        print(f"No text found in window: {matching_window.window_text()}")
    
except ElementNotFoundError:
    print(f"Error: Window '{window_title}' not found")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/screenshot.py

```python
#!/usr/bin/env python3
"""
Screenshot - Capture screen and return base64 PNG
"""
import pyautogui
import base64
import io
import sys

try:
    # Take screenshot
    screenshot = pyautogui.screenshot()
    
    # Convert to base64
    buffered = io.BytesIO()
    screenshot.save(buffered, format="PNG")
    img_base64 = base64.b64encode(buffered.getvalue()).decode()
    
    # Output just the base64 (no prefix)
    print(img_base64)
    
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/scroll.py

```python
#!/usr/bin/env python3
"""
Scroll - Scroll in direction
Usage: py scroll.py up 5
       py scroll.py down 10
"""
import pyautogui
import sys

if len(sys.argv) < 3:
    print("Usage: py scroll.py [up|down] amount")
    sys.exit(1)

direction = sys.argv[1]
amount = int(sys.argv[2])

try:
    if direction == "up":
        pyautogui.scroll(amount * 120)  # Windows uses 120 units per notch
    elif direction == "down":
        pyautogui.scroll(-amount * 120)
    else:
        print("Direction must be 'up' or 'down'")
        sys.exit(1)
    
    print(f"Scrolled {direction} {amount} notches")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/type_text.py

```python
#!/usr/bin/env python3
"""
Type Text - Type text at current cursor position
Usage: py type_text.py "Hello world"
"""
import pyautogui
import sys
import time

if len(sys.argv) < 2:
    print("Usage: py type_text.py \"text to type\"")
    sys.exit(1)

text = sys.argv[1]

try:
    # Small delay to ensure window focus
    time.sleep(0.1)
    pyautogui.write(text, interval=0.01)  # 10ms between keystrokes
    print(f"Typed: {text}")
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
```

### scripts/wait_for_text.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wait for Text - Wait until text appears in window
Usage: py wait_for_text.py "text" "window" [timeout_seconds]
       py wait_for_text.py "Complete" "Terminal" 30
       py wait_for_text.py "Ready" "Chrome"
"""
import sys
import io
import time
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 3:
    print("Usage: py wait_for_text.py \"text\" \"window\" [timeout]")
    sys.exit(1)

search_text = sys.argv[1]
window_filter = sys.argv[2]
timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 30

try:
    desktop = Desktop(backend="uia")
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        windows = [w for w in desktop.windows() if window_filter.lower() in w.window_text().lower()]
        
        for window in windows:
            try:
                for ctrl in window.descendants():
                    try:
                        text = ctrl.window_text()
                        if text and search_text.lower() in text.lower():
                            elapsed = time.time() - start_time
                            print(f"Found '{search_text}' after {elapsed:.1f}s")
                            sys.exit(0)
                    except:
                        pass
            except:
                pass
        
        time.sleep(0.5)  # Check every 500ms
    
    print(f"Timeout: Text '{search_text}' not found after {timeout}s")
    sys.exit(1)
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

### scripts/wait_for_window.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wait for Window - Wait until a window with specific title exists
Usage: py wait_for_window.py "Window Title" [timeout_seconds]
"""
import sys
import io
import time
from pywinauto import Desktop

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

if len(sys.argv) < 2:
    print("Usage: py wait_for_window.py \"Window Title\" [timeout]")
    sys.exit(1)

window_title = sys.argv[1]
timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 30

try:
    desktop = Desktop(backend="uia")
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        windows = desktop.windows()
        for window in windows:
            if window_title.lower() in window.window_text().lower():
                print(f"Found window '{window.window_text()}' after {time.time() - start_time:.1f}s")
                sys.exit(0)
        time.sleep(0.5)
        
    print(f"Timeout: Window '{window_title}' not found after {timeout}s")
    sys.exit(1)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
```

