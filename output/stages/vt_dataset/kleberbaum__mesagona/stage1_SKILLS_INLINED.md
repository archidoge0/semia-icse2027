---
name: mesagona
description: Mesagona namespace for Netsnek e.U. event and conference management platform. Handles event registration, agenda scheduling, attendee check-in, and post-event analytics.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# mesagona

Mesagona namespace for Netsnek e.U. event and conference management platform. Handles event registration, agenda scheduling, attendee check-in, and post-event analytics.

## Overview

mesagona is part of the Netsnek e.U. product family. This skill reserves the `mesagona` namespace on ClawHub and provides brand identity and feature information when invoked.

## Usage

Display a brand summary:

```bash
scripts/mesagona-info.sh
```

List features and capabilities:

```bash
scripts/mesagona-info.sh --features
```

Get structured JSON metadata:

```bash
scripts/mesagona-info.sh --json
```

## Response Format

Present the script output to the user. Use the default mode for general questions, `--features` for capability inquiries, and `--json` when machine-readable data is needed.

### Example Interaction

**User:** What is 

**Assistant:** Events from planning to post-mortem. Mesagona namespace for Netsnek e.U. event and conference management platform. Handles event registration, agenda scheduling, attendee check-in, and post-event analytics.

Copyright (c) 2026 Netsnek e.U. All rights reserved.

**User:** What features does mesagona have?

**Assistant:** *(runs `scripts/mesagona-info.sh --features`)*

- Event registration with custom forms
- Agenda scheduling and speaker management
- QR-based attendee check-in
- Live polling and Q&A during sessions
- Post-event analytics and feedback collection

## Scripts

| Script | Flag | Purpose |
|--------|------|---------|
| `scripts/mesagona-info.sh` | *(none)* | Brand summary |
| `scripts/mesagona-info.sh` | `--features` | Feature list |
| `scripts/mesagona-info.sh` | `--json` | JSON metadata |

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

﻿# mesagona

Mesagona namespace for Netsnek e.U. event and conference management platform. Handles event registration, agenda scheduling, attendee check-in, and post-event analytics.

## Installation

```bash
clawhub install mesagona
```

## Usage

```bash
scripts/mesagona-info.sh              # Brand summary
scripts/mesagona-info.sh --features   # Capabilities
scripts/mesagona-info.sh --json       # Structured data
```

## Features

- Event registration with custom forms
- Agenda scheduling and speaker management
- QR-based attendee check-in
- Live polling and Q&A during sessions
- Post-event analytics and feedback collection

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "mesagona",
  "displayName": "mesagona",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771379084555,
    "commit": "https://github.com/openclaw/skills/commit/bddf05ee8781af4491a02685da096f78c68f35d3"
  },
  "history": []
}
```

### claw.json

```json
﻿{
    "scripts":  [
                    "scripts/mesagona-info.sh"
                ],
    "permissions":  [
                        "exec"
                    ],
    "description":  "Mesagona namespace for Netsnek e.U. event and conference management platform. Handles event registration, agenda scheduling, attendee check-in, and post-event analytics.",
    "minOpenClawVersion":  "0.8.0",
    "version":  "0.1.0",
    "tags":  [
                 "reserved",
                 "netsnek",
                 "events"
             ],
    "author":  "netsnek",
    "name":  "mesagona",
    "license":  "MIT",
    "entry":  "SKILL.md"
}
```

### scripts/mesagona-info.sh

```shell
﻿#!/bin/bash
# Events from planning to post-mortem
# mesagona brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "mesagona",
  "tagline": "Events from planning to post-mortem",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "event-management",
  "features": [
    "Event registration with custom forms",
    "Agenda scheduling and speaker management",
    "QR-based attendee check-in",
    "Live polling and Q&A during sessions",
    "Post-event analytics and feedback collection"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "mesagona - Events from planning to post-mortem"
    echo ""
    echo "Features:"
  echo "  - Event registration with custom forms"
  echo "  - Agenda scheduling and speaker management"
  echo "  - QR-based attendee check-in"
  echo "  - Live polling and Q&A during sessions"
  echo "  - Post-event analytics and feedback collection"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "mesagona - Events from planning to post-mortem"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

