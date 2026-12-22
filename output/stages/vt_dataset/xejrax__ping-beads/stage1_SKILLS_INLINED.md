---
name: ping-beads
description: "Verify the bead daemon is alive and responsive"
metadata:
  {
    "openclaw":
      {
        "emoji": "🫘",
        "requires": { "bins": ["bd"] },
        "install": [],
      },
  }
---

# Ping Beads

Verify the bead daemon is alive and responsive. Checks the `bd.sock` socket to confirm the bead daemon (`bd`) is running and accepting connections.

## Commands

```bash
# Check if the bead daemon is alive (checks bd.sock)
ping-beads

# Show detailed bead daemon status
ping-beads status
```

## Install

No installation needed. `bd` is expected to be in PATH as part of the beads system.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "ping-beads",
  "displayName": "Ping Beads",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135710820,
    "commit": "https://github.com/clawdbot/skills/commit/532ad63dece675d9cae2e056eaeaedca38c1bdde"
  },
  "history": []
}
```

