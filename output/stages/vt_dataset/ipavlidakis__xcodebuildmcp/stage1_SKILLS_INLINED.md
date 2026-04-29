---
name: xcodebuildmcp
description: Use when the user needs Xcode build/test/run workflows, simulator or device control, UI automation, screenshots/video, logs, or LLDB debugging through XcodeBuildMCP tools. Includes discovery of projects/schemes, session defaults, and common simulator/device workflows.
---

# Xcodebuildmcp

## Overview

Use the xcodebuildmcp toolset to build/run/test apps, manage simulators/devices, automate UI, and capture logs/screen media. Default to a safe, repeatable flow: discover → set defaults → execute → verify.

## Prereqs & MCP Setup

This skill assumes the XcodeBuildMCP server is installed and exposed to your MCP client so the tools appear (e.g., `mcp__xcodebuildmcp__build_run_sim`). If the tools are missing, follow the setup steps in:

- `references/mcp-setup.md` (requirements + MCP client config examples)

## Example Requests

- "Build and run the iOS app on the latest simulator and take a screenshot."
- "Run unit tests on the simulator and share the failing test logs."
- "Open the simulator, navigate to Settings, and toggle Dark Mode."
- "Install and launch the app on my connected iPhone."

## Quick Start (common flow)

1) Discover the project/workspace and schemes:
   - `mcp__xcodebuildmcp__discover_projs`
   - `mcp__xcodebuildmcp__list_schemes`

2) Set session defaults (so subsequent tools don’t need repeated params):
   - `mcp__xcodebuildmcp__session-set-defaults` (workspacePath/projectPath, scheme, simulatorId/deviceId)

3) Run the task:
   - Build/run: `mcp__xcodebuildmcp__build_run_sim` or `mcp__xcodebuildmcp__build_run_macos`
   - Tests: `mcp__xcodebuildmcp__test_sim` / `mcp__xcodebuildmcp__test_macos` / `mcp__xcodebuildmcp__test_device`

4) Verify and gather evidence:
   - `mcp__xcodebuildmcp__screenshot` (sim)
   - `mcp__xcodebuildmcp__start_sim_log_cap` → `mcp__xcodebuildmcp__stop_sim_log_cap`

## Task Index

- **Build/Run**: iOS simulator, macOS, device installs
- **Testing**: simulator/macOS/device
- **Simulator management**: list/boot/erase/appearance/location/gestures
- **UI automation**: describe UI → tap/type/swipe/gesture
- **Logs & debugging**: sim logs, device logs, LLDB attach/breakpoints
- **Media**: screenshots, screen recording

Load `references/workflows.md` for detailed step-by-step sequences and command patterns.

## Operating Rules

- Always call `mcp__xcodebuildmcp__describe_ui` before coordinate-based taps/swipes/long-press.
- Prefer `mcp__xcodebuildmcp__session-set-defaults` early to reduce parameter noise.
- If user didn’t specify target device/simulator, list options and ask (or pick a sensible default with `useLatestOS`).
- Avoid destructive actions (erase sims, clean) unless the user asked for them.

## [Additional Markdown]

### references/mcp-setup.md

# XcodeBuildMCP Setup (Prereqs + MCP Client Config)

## Requirements

XcodeBuildMCP requires:
- macOS 14.5 or newer
- Xcode 16.x
- Node.js 18.x or newer

These requirements come from the XcodeBuildMCP package info.

## MCP client configuration

Add the server to your MCP client config. The official docs show two common ways:

### Option A: Use npx (no global install)

```json
{
  "mcpServers": {
    "xcodebuildmcp": {
      "command": "npx",
      "args": ["-y", "xcodebuildmcp@latest"]
    }
  }
}
```

### Option B: Use a global install

```json
{
  "mcpServers": {
    "xcodebuildmcp": {
      "command": "xcodebuildmcp"
    }
  }
}
```

Source: XcodeBuildMCP documentation.

## Optional: Smithery install helper

Smithery provides a one-line install to add the server for MCP clients:

```
npx -y @smithery/cli install xcodebuildmcp --client <your-client>
```

Source: MCP Servers directory entry for XcodeBuildMCP.

## Optional: UI automation prerequisites

If you plan to use UI automation tools (tap/type/gesture), the MCP Servers listing notes the optional AXe (Accessibility eXtensions) helpers.

## OpenClaw note

Once the MCP server is configured, OpenClaw should expose tools prefixed with `mcp__xcodebuildmcp__*`. If you don’t see them, ensure the MCP server is running and the client config is loaded.

### references/workflows.md

# Xcodebuildmcp Workflows

Use these patterns when running Xcode builds/tests, simulator control, or UI automation.

## Discovery & Defaults

1) Find project/workspace:
   - `mcp__xcodebuildmcp__discover_projs` (scanPath + workspaceRoot)
2) List schemes:
   - `mcp__xcodebuildmcp__list_schemes`
3) Pick target sim/device:
   - `mcp__xcodebuildmcp__list_sims`
   - `mcp__xcodebuildmcp__list_devices`
4) Set defaults (do once per session):
   - `mcp__xcodebuildmcp__session-set-defaults`

## Build/Run (iOS Simulator)

1) Boot/open sim:
   - `mcp__xcodebuildmcp__open_sim`
   - `mcp__xcodebuildmcp__boot_sim`
2) Build + run:
   - `mcp__xcodebuildmcp__build_run_sim`
3) Screenshot for verification:
   - `mcp__xcodebuildmcp__screenshot`

## Build/Run (macOS)

1) Build:
   - `mcp__xcodebuildmcp__build_macos`
2) Run:
   - `mcp__xcodebuildmcp__build_run_macos`

## Build/Run (Device)

1) Build:
   - `mcp__xcodebuildmcp__build_device`
2) Install:
   - `mcp__xcodebuildmcp__install_app_device`
3) Launch:
   - `mcp__xcodebuildmcp__launch_app_device`

## Tests

- Simulator: `mcp__xcodebuildmcp__test_sim`
- macOS: `mcp__xcodebuildmcp__test_macos`
- Device: `mcp__xcodebuildmcp__test_device`

## UI Automation (Simulator)

1) Get coordinates:
   - `mcp__xcodebuildmcp__describe_ui`
2) Interact:
   - `mcp__xcodebuildmcp__tap`
   - `mcp__xcodebuildmcp__type_text`
   - `mcp__xcodebuildmcp__swipe`
   - `mcp__xcodebuildmcp__gesture`
   - `mcp__xcodebuildmcp__long_press`
3) Validate:
   - `mcp__xcodebuildmcp__screenshot`

## Logs & Debugging

- Start logs (sim): `mcp__xcodebuildmcp__start_sim_log_cap`
- Stop logs (sim): `mcp__xcodebuildmcp__stop_sim_log_cap`
- Attach LLDB (sim): `mcp__xcodebuildmcp__debug_attach_sim`
- Breakpoints: `mcp__xcodebuildmcp__debug_breakpoint_add` / `mcp__xcodebuildmcp__debug_breakpoint_remove`
- Continue/detach: `mcp__xcodebuildmcp__debug_continue` / `mcp__xcodebuildmcp__debug_detach`
- Run LLDB command: `mcp__xcodebuildmcp__debug_lldb_command`
- Stack/vars: `mcp__xcodebuildmcp__debug_stack` / `mcp__xcodebuildmcp__debug_variables`

## Simulator Controls

- Appearance: `mcp__xcodebuildmcp__set_sim_appearance`
- Location: `mcp__xcodebuildmcp__set_sim_location`
- Reset location: `mcp__xcodebuildmcp__reset_sim_location`
- Status bar: `mcp__xcodebuildmcp__sim_statusbar`
- Record video: `mcp__xcodebuildmcp__record_sim_video` (start/stop)

## Cleanup

- Stop sim app: `mcp__xcodebuildmcp__stop_app_sim`
- Stop device app: `mcp__xcodebuildmcp__stop_app_device`
- Stop macOS app: `mcp__xcodebuildmcp__stop_mac_app`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ipavlidakis",
  "slug": "xcodebuildmcp",
  "displayName": "xcodebuildmcp",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769854425506,
    "commit": "https://github.com/clawdbot/skills/commit/fd899dc64c7cdba5ce027a4516dc8657eed755c6"
  },
  "history": []
}
```

