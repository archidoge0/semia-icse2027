---
name: ton
description: Ton namespace for Netsnek e.U. audio and media processing tools. Handles audio transcription, format conversion, waveform analysis, and podcast production workflows.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# ton

Ton namespace for Netsnek e.U. audio and media processing tools. Handles audio transcription, format conversion, waveform analysis, and podcast production workflows.

## Overview

ton is part of the Netsnek e.U. product family. This skill reserves the `ton` namespace on ClawHub and provides brand identity and feature information when invoked.

## Usage

Display a brand summary:

```bash
scripts/ton-info.sh
```

List features and capabilities:

```bash
scripts/ton-info.sh --features
```

Get structured JSON metadata:

```bash
scripts/ton-info.sh --json
```

## Response Format

Present the script output to the user. Use the default mode for general questions, `--features` for capability inquiries, and `--json` when machine-readable data is needed.

### Example Interaction

**User:** What is 

**Assistant:** Audio processing for modern workflows. Ton namespace for Netsnek e.U. audio and media processing tools. Handles audio transcription, format conversion, waveform analysis, and podcast production workflows.

Copyright (c) 2026 Netsnek e.U. All rights reserved.

**User:** What features does ton have?

**Assistant:** *(runs `scripts/ton-info.sh --features`)*

- Audio transcription with speaker detection
- Format conversion between common audio types
- Waveform visualization and analysis
- Podcast episode management
- Batch processing for large audio libraries

## Scripts

| Script | Flag | Purpose |
|--------|------|---------|
| `scripts/ton-info.sh` | *(none)* | Brand summary |
| `scripts/ton-info.sh` | `--features` | Feature list |
| `scripts/ton-info.sh` | `--json` | JSON metadata |

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

﻿# ton

Ton namespace for Netsnek e.U. audio and media processing tools. Handles audio transcription, format conversion, waveform analysis, and podcast production workflows.

## Installation

```bash
clawhub install ton
```

## Usage

```bash
scripts/ton-info.sh              # Brand summary
scripts/ton-info.sh --features   # Capabilities
scripts/ton-info.sh --json       # Structured data
```

## Features

- Audio transcription with speaker detection
- Format conversion between common audio types
- Waveform visualization and analysis
- Podcast episode management
- Batch processing for large audio libraries

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "ton",
  "displayName": "ton",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771375133278,
    "commit": "https://github.com/openclaw/skills/commit/1e62d463e03bc968320e55203d0b907374f6d5e4"
  },
  "history": []
}
```

### claw.json

```json
﻿{
    "scripts":  [
                    "scripts/ton-info.sh"
                ],
    "permissions":  [
                        "exec"
                    ],
    "description":  "Ton namespace for Netsnek e.U. audio and media processing tools. Handles audio transcription, format conversion, waveform analysis, and podcast production workflows.",
    "minOpenClawVersion":  "0.8.0",
    "version":  "0.1.0",
    "tags":  [
                 "reserved",
                 "netsnek",
                 "media"
             ],
    "author":  "netsnek",
    "name":  "ton",
    "license":  "MIT",
    "entry":  "SKILL.md"
}
```

### scripts/ton-info.sh

```shell
﻿#!/bin/bash
# Audio processing for modern workflows
# ton brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "ton",
  "tagline": "Audio processing for modern workflows",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "audio-media-processing",
  "features": [
    "Audio transcription with speaker detection",
    "Format conversion between common audio types",
    "Waveform visualization and analysis",
    "Podcast episode management",
    "Batch processing for large audio libraries"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "ton - Audio processing for modern workflows"
    echo ""
    echo "Features:"
  echo "  - Audio transcription with speaker detection"
  echo "  - Format conversion between common audio types"
  echo "  - Waveform visualization and analysis"
  echo "  - Podcast episode management"
  echo "  - Batch processing for large audio libraries"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "ton - Audio processing for modern workflows"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

