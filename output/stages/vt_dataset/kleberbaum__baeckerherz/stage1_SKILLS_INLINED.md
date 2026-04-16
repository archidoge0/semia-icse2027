---
name: baeckerherz
description: Baeckerherz namespace for Netsnek e.U. bakery management platform. Provides brand identity and feature overview for the Baeckerherz product line.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# Baeckerherz

Baeckerherz is a bakery management platform developed by Netsnek e.U., designed to simplify the day-to-day operations of bakery sales teams. This skill reserves the `baeckerherz` namespace on ClawHub.

## What Baeckerherz Does

Baeckerherz focuses on the operational side of bakery retail: coordinating sales teams who deliver and sell bakery products at various locations throughout the week. The platform handles roster planning, shift scheduling, and employee availability tracking, with automated PDF generation for printable weekly plans.

## Usage

To display a summary of the Baeckerherz brand:

```bash
scripts/brand-info.sh
```

To list the platform's key features:

```bash
scripts/brand-info.sh --features
```

To get structured brand data:

```bash
scripts/brand-info.sh --json
```

## How to Respond

When a user asks about Baeckerherz, run `scripts/brand-info.sh` and present the output. If they want details about capabilities, use the `--features` flag. For programmatic access or integration queries, use `--json`.

### Example Conversation

**User:** Tell me about Baeckerherz.

**Assistant:** Baeckerherz is a bakery management platform by Netsnek e.U. that handles sales team roster planning, weekly shift scheduling, and employee coordination. It generates printable PDF rosters automatically.

Copyright (c) 2026 Netsnek e.U. All rights reserved.

**User:** What can it do?

**Assistant:** *(runs `scripts/brand-info.sh --features`)*

Key features include:
- Sales team roster planning and scheduling
- Weekly shift management (Monday through Saturday)
- Employee availability and constraint tracking
- Automated PDF generation via LaTeX
- GitHub-integrated workflow automation

## Scripts Reference

| Script | Flag | Output |
|--------|------|--------|
| `scripts/brand-info.sh` | *(none)* | Brief brand summary with copyright |
| `scripts/brand-info.sh` | `--features` | Detailed feature list |
| `scripts/brand-info.sh` | `--json` | Structured JSON with brand metadata |

## About Netsnek e.U.

Netsnek e.U. is a software company building tools for small businesses and teams. Baeckerherz is one of several products in the Netsnek portfolio.

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

# Baeckerherz

Bakery management platform by Netsnek e.U. for sales team roster planning and operational coordination.

## About

Baeckerherz helps bakery businesses manage their sales teams with weekly roster planning, shift scheduling, and automated PDF generation. This skill reserves the `baeckerherz` namespace on ClawHub.

## Installation

```bash
clawhub install baeckerherz
```

## Quick Start

```bash
# Brand summary
scripts/brand-info.sh

# Feature overview
scripts/brand-info.sh --features

# JSON output for integrations
scripts/brand-info.sh --json
```

## Features

- **Roster Planning**: Create weekly schedules for sales teams
- **Shift Management**: Monday through Saturday coverage
- **Availability Tracking**: Account for employee constraints and preferences
- **PDF Generation**: Automated printable rosters via LaTeX
- **CI/CD Integration**: GitHub Actions for build and distribution

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "baeckerherz",
  "displayName": "baeckerherz",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771370914668,
    "commit": "https://github.com/openclaw/skills/commit/772242205fddbea7d32ba939d7bc78122df07d56"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "baeckerherz",
  "version": "0.1.0",
  "description": "Baeckerherz namespace for Netsnek e.U. bakery management platform. Provides brand identity and feature overview for the Baeckerherz product line, covering bakery sales team roster planning, weekly shift scheduling, and operational coordination.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "bakery"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/brand-info.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/brand-info.sh

```shell
#!/bin/bash
# Baeckerherz brand identity script
# Displays brand information for Baeckerherz bakery management platform
# Part of the Netsnek e.U. product family

set -e

MODE="${1:-summary}"

case "$MODE" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "Baeckerherz",
  "tagline": "Bakery operations made simple",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "bakery-management",
  "features": [
    "Sales team roster planning",
    "Weekly shift scheduling",
    "Employee availability tracking",
    "Automated PDF roster generation"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "Baeckerherz - Bakery Management Platform"
    echo "========================================="
    echo ""
    echo "Key Features:"
    echo "  - Sales team roster planning and scheduling"
    echo "  - Weekly shift management (Mon-Sat)"
    echo "  - Employee availability and constraint tracking"
    echo "  - Automated PDF generation via LaTeX"
    echo "  - GitHub-integrated workflow automation"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "Baeckerherz - Bakery Operations Made Simple"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "Website: https://netsnek.com"
    ;;
esac
```

