---
name: benos-memory-core
description: |
  Core runtime/volatile memory module for BenOS agent environment.
  Use to: store and retrieve active session state, open loops, decisions, and scratch notes at runtime.
---

# BenOS Memory Core

**Purpose:**
- Interface for runtime/volatile memory for BenOS agents and submodules.
- Store session info, open loops, decisions, and notes through index.js commands or direct file edits.

**State/storage location:**
- Default: `~/.openclaw/workspace/benos/runtime/state.json`
- Convention: Also supports related runtime and session files under `benos/runtime/`.

**Usage:**
- Use skill commands for agent-controlled read/write.
- Edit files directly for manual repairs or migration as needed.

**Schema v1:**
- schemaVersion: number
- lastHydratedAt: ISO8601 or null
- lastSessionRef: string or null
- activeInitiatives: array
- openLoops: array
- recentDecisions: array
- notes: array

**Extension:**
Add new fields via additional versioned schemas or skill upgrades as needed.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "benmjohnson69",
  "slug": "benos-memory-core",
  "displayName": "BenOS Memory Core",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771287386804,
    "commit": "https://github.com/openclaw/skills/commit/0c7e3494b0ad92931e301efa343bbd22447f829c"
  },
  "history": []
}
```

### index.js

```javascript
const fs = require('fs');
const path = require('path');

const statePath = path.resolve(
  process.env.HOME,
  '.openclaw/workspace/benos/runtime/state.json'
);

const lastPath = path.resolve(
  process.env.HOME,
  '.openclaw/workspace/benos/runtime/last-session.md'
);

module.exports = {
  name: "benos-memory-core",
  description: "BenOS runtime memory module",

  async run(ctx) {
    return {
      ok: true,
      message: "BenOS core memory module is active."
    };
  },

  async hydrate(ctx) {
    try {
      const state = fs.existsSync(statePath)
        ? JSON.parse(fs.readFileSync(statePath, 'utf8'))
        : {};

      const last = fs.existsSync(lastPath)
        ? fs.readFileSync(lastPath, 'utf8')
        : "";

      return {
        ok: true,
        hydration: {
          lastSession: last,
          state
        }
      };
    } catch (err) {
      return {
        ok: false,
        error: err.message
      };
    }
  }
};
```

### skill.json

```json
{
  "name": "benos-memory-core",
  "version": "0.1.2",
  "description": "Core runtime/volatile memory module for BenOS agent runtime. Use for storing and retrieving active session state, open loops, decisions, and notes.",
  "type": "native",
  "entry": "index.js"
}
```

