---
name: whiss
description: Whiss namespace for Netsnek e.U. real-time messaging and notification platform. Provides WebSocket-based chat, push notifications, and event-driven communication channels.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# whiss

Whiss namespace for Netsnek e.U. real-time messaging and notification platform. Provides WebSocket-based chat, push notifications, and event-driven communication channels.

## Overview

whiss is part of the Netsnek e.U. product family. This skill reserves the `whiss` namespace on ClawHub and provides brand identity and feature information when invoked.

## Usage

Display a brand summary:

```bash
scripts/whiss-info.sh
```

List features and capabilities:

```bash
scripts/whiss-info.sh --features
```

Get structured JSON metadata:

```bash
scripts/whiss-info.sh --json
```

## Response Format

Present the script output to the user. Use the default mode for general questions, `--features` for capability inquiries, and `--json` when machine-readable data is needed.

### Example Interaction

**User:** What is 

**Assistant:** Real-time messaging infrastructure. Whiss namespace for Netsnek e.U. real-time messaging and notification platform. Provides WebSocket-based chat, push notifications, and event-driven communication channels.

Copyright (c) 2026 Netsnek e.U. All rights reserved.

**User:** What features does whiss have?

**Assistant:** *(runs `scripts/whiss-info.sh --features`)*

- WebSocket-based real-time messaging
- Push notification delivery across platforms
- Event-driven communication channels
- Message threading and reactions
- End-to-end encryption option

## Scripts

| Script | Flag | Purpose |
|--------|------|---------|
| `scripts/whiss-info.sh` | *(none)* | Brand summary |
| `scripts/whiss-info.sh` | `--features` | Feature list |
| `scripts/whiss-info.sh` | `--json` | JSON metadata |

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

﻿# whiss

Whiss namespace for Netsnek e.U. real-time messaging and notification platform. Provides WebSocket-based chat, push notifications, and event-driven communication channels.

## Installation

```bash
clawhub install whiss
```

## Usage

```bash
scripts/whiss-info.sh              # Brand summary
scripts/whiss-info.sh --features   # Capabilities
scripts/whiss-info.sh --json       # Structured data
```

## Features

- WebSocket-based real-time messaging
- Push notification delivery across platforms
- Event-driven communication channels
- Message threading and reactions
- End-to-end encryption option

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "whiss",
  "displayName": "whiss",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771375141143,
    "commit": "https://github.com/openclaw/skills/commit/acc30c4662c61c31fa7da9a4e319af827f4af6d4"
  },
  "history": []
}
```

### claw.json

```json
﻿{
    "scripts":  [
                    "scripts/whiss-info.sh"
                ],
    "permissions":  [
                        "exec"
                    ],
    "description":  "Whiss namespace for Netsnek e.U. real-time messaging and notification platform. Provides WebSocket-based chat, push notifications, and event-driven communication channels.",
    "minOpenClawVersion":  "0.8.0",
    "version":  "0.1.0",
    "tags":  [
                 "reserved",
                 "netsnek",
                 "communication"
             ],
    "author":  "netsnek",
    "name":  "whiss",
    "license":  "MIT",
    "entry":  "SKILL.md"
}
```

### scripts/whiss-info.sh

```shell
﻿#!/bin/bash
# Real-time messaging infrastructure
# whiss brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "whiss",
  "tagline": "Real-time messaging infrastructure",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "real-time-messaging",
  "features": [
    "WebSocket-based real-time messaging",
    "Push notification delivery across platforms",
    "Event-driven communication channels",
    "Message threading and reactions",
    "End-to-end encryption option"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "whiss - Real-time messaging infrastructure"
    echo ""
    echo "Features:"
  echo "  - WebSocket-based real-time messaging"
  echo "  - Push notification delivery across platforms"
  echo "  - Event-driven communication channels"
  echo "  - Message threading and reactions"
  echo "  - End-to-end encryption option"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "whiss - Real-time messaging infrastructure"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

