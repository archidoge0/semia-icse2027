# macOS Control Skill

A high-fidelity automation bridge for macOS (Darwin) that enables agents to perceive the desktop state and execute precise mouse and keyboard interactions.

## 🛠 Included Scripts
This skill leverages specialized wrappers located in the `/scripts` directory to interface with system-level binaries:

### 1. `cliclick_wrapper.sh`
A dedicated wrapper for the `cliclick` utility to handle synthetic input events.
- **Path**: `scripts/cliclick_wrapper.sh`
- **Logic**: Executes `/opt/homebrew/bin/cliclick` with passed arguments.
- **Capabilities**: Left/Right clicks, mouse movement, and keyboard emulation.

### 2. `vision_wrapper.sh`
The visual perception engine for the skill.
- **Path**: `scripts/vision_wrapper.sh`
- **Logic**: Utilizes the native macOS `screencapture` utility in silent mode (`-x`).
- **Output**: Generates a standard PNG at `/tmp/claw_view.png`.

---

## 🚀 Tool Specifications

### `see`
Captures the current screen state for visual analysis.
* **Returns**: A string confirming the filepath of the capture.
* **Use Case**: Identifies UI elements, window positions, and application states.

### `click`
Sends precise commands to the mouse and keyboard.
* **Usage**: `click "c:x,y"` (Click) or `click "m:x,y"` (Move).
* **Syntax**: Supports all `cliclick` standard notation including `w:` (wait) and `t:` (type).

---

## ⚙️ Requirements & Setup

1. **Binary Dependency**:
   ```bash
   brew install cliclick
   ```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "emptyopen",
  "slug": "macos-desktop-control",
  "displayName": "MacOS Desktop Control (Mouse, Keyboard, Screenshots)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771459092648,
    "commit": "https://github.com/openclaw/skills/commit/afdec7f90e40ff8d2b294d756373d3cbc6dd915d"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "macos-desktop-control",
  "version": "1.0.0",
  "description": "macOS desktop control for OpenClaw (mouse, keyboard, screenshots).",
  "main": "SKILL.md",
  "keywords": ["macos", "desktop", "control", "automation", "gui", "unity"],
  "author": "OpenClaw AI",
  "license": "MIT",
  "openclaw": {
    "type": "skill",
    "extensions": [
      "./SKILL.md"
    ],
    "configSchema": {}
  }
}
```

### scripts/cliclick_wrapper.sh

```shell
#!/bin/bash
/opt/homebrew/bin/cliclick "$@"
```

### scripts/vision_wrapper.sh

```shell
#!/bin/bash
screencapture -x /tmp/claw_view.png
echo "Screenshot captured at /tmp/claw_view.png"
```

