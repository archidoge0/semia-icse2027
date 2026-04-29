---
name: codexmonitor
version: 0.2.1
description: >
  List/inspect/watch local OpenAI Codex sessions (CLI + VS Code) using the
  CodexMonitor Homebrew formula. Reads sessions from ~/.codex/sessions by default
  (or via CODEX_SESSIONS_DIR / CODEX_HOME overrides). Requires the cocoanetics/tap
  Homebrew tap.
homepage: https://github.com/Cocoanetics/CodexMonitor
metadata:
  moltbot:
    emoji: "🧾"
    os: ["darwin"]
    requires:
      bins: ["codexmonitor"]
    install:
      - id: brew
        kind: brew
        formula: cocoanetics/tap/codexmonitor
        bins: ["codexmonitor"]
        label: "Install codexmonitor (brew)"
  openclaw:
    requires:
      bins: ["codexmonitor"]
    install:
      - id: brew
        kind: brew
        formula: cocoanetics/tap/codexmonitor
        bins: ["codexmonitor"]
        label: "Install codexmonitor via Homebrew"
---

# codexmonitor

Use `codexmonitor` to browse local OpenAI Codex sessions.

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Common commands

- List sessions (day): `codexmonitor list 2026/01/08`
- List sessions (day, JSON): `codexmonitor list --json 2026/01/08`
- Show a session: `codexmonitor show <session-id>`
- Show with ranges: `codexmonitor show <session-id> --ranges 1...3,26...28`
- Show JSON: `codexmonitor show <session-id> --json`
- Watch all: `codexmonitor watch`
- Watch specific: `codexmonitor watch --session <session-id>`

## Notes
- Sessions live under `~/.codex/sessions/YYYY/MM/DD/` by default.
- If your sessions live somewhere else, set `CODEX_SESSIONS_DIR` (preferred) or `CODEX_HOME`.
- Sessions can be resumed/appended by id via Codex: `codex exec resume <SESSION_ID> "message"`.

## [Additional Markdown]

### SETUP.md

# CodexMonitor - Setup Instructions

## Prerequisites

### Required Software

- **macOS** — This tool is macOS-only
- **Codex CLI or VS Code Extension** — Must be installed and producing session logs
  - Codex creates session files in `~/.codex/sessions/`

### Installation

Install via Homebrew:

```bash
brew tap cocoanetics/tap
brew install codexmonitor
```

This installs the `codexmonitor` binary to your PATH.

## Configuration

### Sessions Directory

By default, CodexMonitor reads from `~/.codex/sessions/`.

If your sessions are stored elsewhere, set one of these environment variables:

- **`CODEX_SESSIONS_DIR`** — Absolute path to sessions directory (preferred)
  ```bash
  export CODEX_SESSIONS_DIR="/path/to/sessions"
  ```

- **`CODEX_HOME`** — CodexMonitor will use `$CODEX_HOME/sessions`
  ```bash
  export CODEX_HOME="/path/to/codex"
  ```

### Session Structure

Sessions are organized by date:
```
~/.codex/sessions/
├── YYYY/
│   ├── MM/
│   │   ├── DD/
│   │   │   ├── session-id-1.jsonl
│   │   │   ├── session-id-2.jsonl
│   │   │   └── ...
```

## Verification

Verify installation:
```bash
codexmonitor --version
```

Check that sessions are detected:
```bash
codexmonitor list $(date +%Y/%m/%d)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "codexmonitor",
  "displayName": "CodexMonitor",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1770964149661,
    "commit": "https://github.com/openclaw/skills/commit/c497633ce7053071e3d1970441d37c0d4180d095"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1770831602647,
      "commit": "https://github.com/openclaw/skills/commit/5af16f62363a9fda2b4112ff20bbe32ba88c25b9"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1767975853633,
      "commit": "https://github.com/clawdbot/skills/commit/16cac8d5c8e9ff96912f63d598086a433e6b2db1"
    }
  ]
}
```

