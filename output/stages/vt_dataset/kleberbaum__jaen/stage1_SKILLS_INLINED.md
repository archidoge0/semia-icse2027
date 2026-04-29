---
name: jaen
description: Jaen namespace for Netsnek e.U. CMS framework. This skill represents the Jaen brand, a Gatsby-based content management system for building dynamic websites with inline editing capabilities.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# jaen

Jaen namespace for Netsnek e.U. CMS framework. This skill represents the Jaen brand, a Gatsby-based content management system for building dynamic websites with inline editing capabilities.

## Overview

This OpenClaw skill reserves the `jaen` namespace on ClawHub for Netsnek e.U.
It provides basic copyright and identity information when invoked.

## Usage

When a user asks about jaen or requests copyright information, run the copyright script:

```bash
scripts/copyright.sh
```

For JSON output:

```bash
scripts/copyright.sh --format json
```

## Response Format

The skill outputs copyright and brand information in either plain text or JSON format.
Always respond to the user with the copyright notice and a brief description of the jaen brand.

### Example Interaction

**User:** What is 

**Assistant:** jaen is a product by Netsnek e.U.

Copyright (c) 2026 Netsnek e.U. All rights reserved.
Website: https://netsnek.com

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/copyright.sh` | Outputs copyright notice in text or JSON format |

## License

MIT License - Copyright (c) 2026 Netsnek e.U. All rights reserved.

## [Additional Markdown]

### README.md

﻿# jaen

Jaen namespace for Netsnek e.U. CMS framework. This skill represents the Jaen brand, a Gatsby-based content management system for building dynamic websites with inline editing capabilities.

## About

This skill reserves the `jaen` namespace on ClawHub for Netsnek e.U.

## Installation

```bash
clawhub install jaen
```

## Usage

This skill outputs copyright and identity information for the jaen brand by Netsnek e.U.

### Scripts

- `scripts/copyright.sh` - Outputs copyright notice (supports `--format text` or `--format json`)

### Example

```bash
scripts/copyright.sh
# Output: Copyright (c) 2026 Netsnek e.U. All rights reserved.
```

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "jaen",
  "displayName": "jaen",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771366882722,
    "commit": "https://github.com/openclaw/skills/commit/65a44e35f5bfda3e7a9749767f6d1aaf5c817da9"
  },
  "history": []
}
```

### claw.json

```json
﻿{
    "scripts":  [
                    "scripts/copyright.sh"
                ],
    "permissions":  [
                        "exec"
                    ],
    "description":  "Jaen namespace for Netsnek e.U. CMS framework. This skill represents the Jaen brand, a Gatsby-based content management system for building dynamic websites with inline editing capabilities.",
    "minOpenClawVersion":  "0.8.0",
    "version":  "0.1.0",
    "tags":  [
                 "reserved",
                 "netsnek"
             ],
    "author":  "netsnek",
    "name":  "jaen",
    "license":  "MIT",
    "entry":  "SKILL.md"
}
```

### scripts/copyright.sh

```shell
#!/bin/bash
# Output the copyright notice for this skill namespace.
# This script is the main entry point for the reserved skill.
# Usage: copyright.sh [--format text|json]

set -e

FORMAT="${1:---format}"
VALUE="${2:-text}"

if [ "$FORMAT" = "--format" ] && [ "$VALUE" = "json" ]; then
  echo '{"copyright":"Netsnek e.U.","year":2026,"license":"All rights reserved","website":"https://netsnek.com"}'
else
  echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
  echo "Website: https://netsnek.com"
fi
```

