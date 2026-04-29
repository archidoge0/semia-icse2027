---
name: browsh
description: A modern text-based browser. Renders web pages in the terminal using headless Firefox.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":["browsh","firefox"]}}}
---

# Browsh

A fully-modern text-based browser. It renders stories and videos, filters ads, and saves bandwidth.

## Prerequisites
- `browsh` binary must be in PATH.
- `firefox` binary must be in PATH (Browsh uses it as a headless backend).

**Local Setup (if installed in `~/apps`):**
Ensure your PATH includes the installation directories:
```bash
export PATH=$HOME/apps:$HOME/apps/firefox:$PATH
```

## Usage

Start Browsh:
```bash
browsh
```

Open a specific URL:
```bash
browsh --startup-url https://google.com
```

**Note:** Browsh is a TUI application. Run it inside a PTY session (e.g., using `tmux` or the `process` tool with `pty=true`).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gumadeiras",
  "slug": "browsh",
  "displayName": "browsh",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768936491160,
    "commit": "https://github.com/clawdbot/skills/commit/26307c2139daacfc3278f31e5197215cb6959c11"
  },
  "history": []
}
```

