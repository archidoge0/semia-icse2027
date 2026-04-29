---
name: skill
title: CamoFox MCP for OpenClaw
version: 1.10.0
description: Anti-detection browser automation MCP skill for OpenClaw agents with 41 tools for navigation, interaction, extraction, downloads, profiles, sessions, and stealth web search.
author: redf0x1
tags:
  - mcp
  - openclaw
  - browser-automation
  - anti-detection
  - camofox
  - web-scraping
  - ai-agent
license: MIT
homepage: https://github.com/redf0x1/camofox-mcp#readme
metadata:
  title: CamoFox MCP for OpenClaw
  version: 1.10.0
  author: redf0x1
  tags:
    - mcp
    - openclaw
    - browser-automation
    - anti-detection
    - camofox
    - web-scraping
    - ai-agent
  homepage: https://github.com/redf0x1/camofox-mcp#readme
---

# CamoFox MCP Skill

CamoFox MCP gives OpenClaw agents a production-ready anti-detection browser automation toolkit over MCP HTTP transport. It connects OpenClaw to CamoFox Browser so agents can browse, click, type, extract content, manage cookies/sessions, run stealth search workflows, and download resources without the high block rates common with standard automation stacks.

## Why this skill exists

Most browser automation flows eventually hit CAPTCHAs, fingerprint checks, or bot detection. CamoFox is purpose-built for that reality:

- Anti-detection fingerprinting per tab/session
- Better resilience on sites that aggressively detect automation
- Token-efficient accessibility snapshots for agent reasoning
- Session persistence via cookie/profile tools
- Built-in search macros across 14 engines

## Setup

### 1) Start CamoFox Browser

CamoFox Browser must be running first (default `http://localhost:9377`).

### 2) Start CamoFox MCP in HTTP mode

CAMOFOX_TRANSPORT=http npx camofox-mcp@1.10.0

Optional examples:

CAMOFOX_TRANSPORT=http CAMOFOX_API_KEY=your-key npx camofox-mcp@1.10.0
CAMOFOX_TRANSPORT=http CAMOFOX_HTTP_PORT=8080 npx camofox-mcp@1.10.0

### 3) Configure OpenClaw

Add this MCP server:

{"mcpServers":{"camofox":{"url":"http://localhost:3000/mcp"}}}

Alternative skill-generation flow:

npx @filiksyos/mcptoskill http://localhost:3000/mcp

## Trigger phrases

Use this skill when the user asks for tasks like:

- Browse this site and extract the data
- Automate this login/search/form flow
- Use a stealth or anti-detection browser
- Take a snapshot and click/type through this workflow
- Collect all links/images/PDFs from this page section
- Persist session cookies and restore later
- Run web search in browser and summarize results
- Download files and return metadata/content

## Tool catalog (41 tools)

### Health (1)

- server_status: Check CamoFox server health and browser connection.

### Tabs (3)

- create_tab: Create a new browser tab with anti-detection fingerprinting.
- close_tab: Close a browser tab and release resources.
- list_tabs: List all open browser tabs with URLs and titles.

### Navigation (4)

- navigate: Navigate a tab to a URL.
- go_back: Navigate backward in browser history.
- go_forward: Navigate forward in browser history.
- refresh: Reload the current page.

### Interaction (8)

- click: Click an element by ref or CSS selector.
- type_text: Type text into an input field.
- scroll: Scroll page up or down by pixel amount.
- camofox_scroll_element: Scroll a specific container element.
- camofox_evaluate_js: Execute JavaScript in isolated page context.
- camofox_hover: Hover over an element.
- camofox_wait_for: Wait for page readiness.
- camofox_press_key: Press a keyboard key.

### Observation (4)

- snapshot: Get accessibility tree snapshot (PRIMARY way to read page content).
- screenshot: Take visual screenshot as base64 PNG.
- get_links: Get all hyperlinks on page.
- camofox_wait_for_text: Wait for specific text to appear.

### Downloads (3)

- list_downloads: List downloaded files with optional filtering.
- get_download: Get a downloaded file with optional inline content.
- delete_download: Delete a downloaded file from disk.

### Extraction (3)

- extract_resources: Extract images, links, media, documents from a DOM scope.
- batch_download: Extract and download scoped resources in one call.
- resolve_blobs: Resolve blob URLs to downloadable base64 data.

### Search (1)

- web_search: Search across 14 engines (Google, YouTube, Amazon, Reddit, etc.).

### Session (3)

- import_cookies: Import cookies for authenticated sessions.
- get_stats: Get session usage and performance statistics.
- camofox_close_session: Close all tabs for a user session.

### Batch workflows (6)

- fill_form: Fill multiple form fields in one operation.
- type_and_submit: Type text and press key in one step.
- navigate_and_snapshot: Navigate, wait, and snapshot in a single call.
- scroll_and_snapshot: Scroll then snapshot to reveal below-fold content.
- camofox_scroll_element_and_snapshot: Scroll container element and snapshot.
- batch_click: Click multiple elements sequentially.

### Profiles (4)

- save_profile: Save tab cookies to a named profile.
- load_profile: Load saved profile cookies into a tab.
- list_profiles: List saved profiles and metadata.
- delete_profile: Delete a saved profile.

### Presets (1)

- list_presets: List available geo presets.

## What makes CamoFox unique

- Stealth-first architecture for AI agents that need reliability on hostile sites
- Rich tool surface (41 tools) combining low-level controls + high-level workflows
- Snapshot-first design that reduces token burn while preserving actionable context
- Built-in profile/session controls for long-running authenticated automations
- Native HTTP MCP endpoint for OpenClaw and remote MCP-compatible clients

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this ClawHub skill package will be documented in this file.

## [1.10.0] - 2026-02-25

- Initial ClawHub skill package release.
- Added SKILL.md with setup guidance, trigger phrases, and complete 41-tool catalog.
- Added MCP manifest.yaml with HTTP server declaration and all tool metadata.
- Added setup.sh helper script for launching CamoFox MCP in HTTP mode.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "redf0x1",
  "slug": "camofox-mcp",
  "displayName": "CamoFox MCP",
  "latest": {
    "version": "1.10.0",
    "publishedAt": 1771994750797,
    "commit": "https://github.com/openclaw/skills/commit/10a0147ca14861dc271ee716121254f55862dc6d"
  },
  "history": []
}
```

### manifest.yaml

```yaml
name: camofox-mcp
version: 1.10.0
description: Anti-detection browser MCP server for AI agents
author: redf0x1
license: MIT
homepage: https://github.com/redf0x1/camofox-mcp#readme

tags:
  - mcp
  - openclaw
  - browser-automation
  - anti-detection
  - camofox
  - stealth
  - ai-agent

server:
  type: http
  url: http://localhost:3000/mcp
  transport: streamable-http

prerequisites:
  - name: CamoFox Browser
    required: true
    description: CamoFox Browser server must be running (default http://localhost:9377)
  - name: Start command
    required: true
    description: Start MCP server with CAMOFOX_TRANSPORT=http npx camofox-mcp@1.10.0

tools:
  - name: server_status
    description: Check CamoFox server health and browser connection.
  - name: create_tab
    description: Create a new anti-detection browser tab.
  - name: close_tab
    description: Close a browser tab and release resources.
  - name: list_tabs
    description: List all open browser tabs.
  - name: navigate
    description: Navigate a tab to a URL.
  - name: go_back
    description: Navigate backward in browser history.
  - name: go_forward
    description: Navigate forward in browser history.
  - name: refresh
    description: Reload the current page.
  - name: click
    description: Click an element by ref or CSS selector.
  - name: type_text
    description: Type text into an input.
  - name: scroll
    description: Scroll page up or down.
  - name: camofox_scroll_element
    description: Scroll a specific container element.
  - name: camofox_evaluate_js
    description: Execute JavaScript in isolated page context.
  - name: camofox_hover
    description: Hover on an element.
  - name: camofox_wait_for
    description: Wait for page readiness.
  - name: camofox_press_key
    description: Press a keyboard key.
  - name: snapshot
    description: Capture accessibility tree snapshot with element refs.
  - name: screenshot
    description: Capture visual screenshot as base64 PNG.
  - name: get_links
    description: Extract hyperlinks from page.
  - name: camofox_wait_for_text
    description: Wait until text appears on page.
  - name: list_downloads
    description: List downloads with filters.
  - name: get_download
    description: Retrieve download metadata and content.
  - name: delete_download
    description: Delete downloaded file.
  - name: extract_resources
    description: Extract resources from a DOM scope.
  - name: batch_download
    description: Extract and download resources in one call.
  - name: resolve_blobs
    description: Convert blob URLs to data URIs.
  - name: web_search
    description: Search across 14 engines.
  - name: import_cookies
    description: Import cookies for auth sessions.
  - name: get_stats
    description: Return session statistics.
  - name: camofox_close_session
    description: Close all tabs for a user session.
  - name: fill_form
    description: Fill multiple fields in one operation.
  - name: type_and_submit
    description: Type text and press key in one step.
  - name: navigate_and_snapshot
    description: Navigate, wait, and snapshot in one call.
  - name: scroll_and_snapshot
    description: Scroll then snapshot.
  - name: camofox_scroll_element_and_snapshot
    description: Scroll container element and snapshot.
  - name: batch_click
    description: Click multiple elements sequentially.
  - name: save_profile
    description: Save tab cookies to a named profile.
  - name: load_profile
    description: Load saved profile cookies.
  - name: list_profiles
    description: List saved profiles.
  - name: delete_profile
    description: Delete a saved profile.
  - name: list_presets
    description: List available geo presets.
```

### setup.sh

```shell
#!/bin/bash
echo "Starting CamoFox MCP in HTTP mode..."
echo "Ensure CamoFox Browser is running on port 9377"
echo ""
CAMOFOX_TRANSPORT=http npx camofox-mcp@1.10.0
```

