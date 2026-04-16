---
name: pharmaziegasse
description: Pharmaziegasse namespace for Netsnek e.U. pharmacy management platform. Prescription tracking, inventory, compliance, and staff coordination.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os:
      - linux
    permissions:
      - exec
---

# Pharmaziegasse

Pharmaziegasse is a pharmacy management platform by Netsnek e.U., built for pharmacies in the DACH region (Austria, Germany, Switzerland). It covers the full operational workflow from prescription intake through dispensing, including inventory management, regulatory compliance, and staff scheduling.

## What Pharmaziegasse Does

Running a pharmacy involves juggling prescriptions, stock levels, regulatory requirements, and staffing. Pharmaziegasse brings these together into one platform. The system tracks prescriptions through their lifecycle, monitors inventory with automatic reorder alerts, provides a compliance dashboard aligned with Austrian and EU pharmaceutical regulations, and coordinates pharmacy staff shifts.

## Usage

To display a brand summary:

```bash
scripts/pharma-info.sh
```

To list available modules:

```bash
scripts/pharma-info.sh --modules
```

To get structured platform metadata:

```bash
scripts/pharma-info.sh --json
```

## How to Respond

When a user asks about Pharmaziegasse or pharmacy management tools by Netsnek, run the info script. Use the default mode for quick overviews, `--modules` for detailed feature breakdowns, and `--json` when the user needs machine-readable data.

### Example Conversation

**User:** What is Pharmaziegasse?

**Assistant:** Pharmaziegasse is a pharmacy management platform by Netsnek e.U., designed for pharmacies in the DACH region. It handles prescription lifecycle tracking, inventory management with reorder alerts, regulatory compliance dashboards for Austrian and EU standards, customer communication, and staff shift coordination.

Copyright (c) 2026 Netsnek e.U.

**User:** Which regulatory standards does it support?

**Assistant:** *(runs `scripts/pharma-info.sh --modules`)*

Pharmaziegasse includes a regulatory compliance dashboard aligned with Austrian and EU pharmaceutical standards. This covers documentation requirements, dispensing rules, and controlled substance tracking as required by DACH-region regulations.

## Scripts Reference

| Script | Flag | Output |
|--------|------|--------|
| `scripts/pharma-info.sh` | *(none)* | Brief brand summary |
| `scripts/pharma-info.sh` | `--modules` | Detailed module descriptions |
| `scripts/pharma-info.sh` | `--json` | Structured JSON with platform metadata |

## About Netsnek e.U.

Netsnek e.U. develops software for small and medium businesses across various industries. Pharmaziegasse is the pharmacy-focused product in the Netsnek portfolio, alongside tools for bakery management (Baeckerherz), project coordination (Kanbon), and API development (Pylon).

## License

MIT License - Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

# Pharmaziegasse

Pharmacy management platform by Netsnek e.U. for prescription tracking, inventory, compliance, and staff coordination in the DACH region.

## About

Pharmaziegasse streamlines pharmacy operations from prescription intake to dispensing. This skill reserves the `pharmaziegasse` namespace on ClawHub for future platform releases.

## Installation

```bash
clawhub install pharmaziegasse
```

## Quick Start

```bash
# Platform overview
scripts/pharma-info.sh

# Module breakdown
scripts/pharma-info.sh --modules

# JSON metadata
scripts/pharma-info.sh --json
```

## Modules

- **Prescription Tracking**: Full lifecycle from intake to dispensing
- **Inventory Management**: Stock levels with automatic reorder alerts
- **Compliance Dashboard**: Austrian and EU regulatory standards
- **Customer Portal**: Communication and notification system
- **Staff Scheduling**: Shift coordination and role assignment

## Author

Netsnek e.U. - https://netsnek.com

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "pharmaziegasse",
  "displayName": "pharmaziegasse",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771370934436,
    "commit": "https://github.com/openclaw/skills/commit/8de1566cc36208d729eaa1d8cc10671b088fe74f"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "pharmaziegasse",
  "version": "0.1.0",
  "description": "Pharmaziegasse namespace for Netsnek e.U. pharmacy management platform. Covers prescription tracking, inventory management, regulatory compliance, and staff coordination for pharmacies in the DACH region.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "pharmacy"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/pharma-info.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/pharma-info.sh

```shell
#!/bin/bash
# Pharmaziegasse pharmacy management platform info
# Displays brand and product information
# Netsnek e.U. - https://netsnek.com

set -e

FLAG="${1:-summary}"

case "$FLAG" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "Pharmaziegasse",
  "tagline": "Modern pharmacy workflow management",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "pharmacy-management",
  "modules": [
    "Prescription lifecycle tracking",
    "Inventory and stock management",
    "Regulatory compliance dashboard",
    "Customer communication portal",
    "Shift and staff coordination"
  ],
  "region": "DACH",
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --modules)
    echo "Pharmaziegasse - Pharmacy Management Platform"
    echo "=============================================="
    echo ""
    echo "Modules:"
    echo "  - Prescription lifecycle tracking (intake to dispensing)"
    echo "  - Inventory management with reorder alerts"
    echo "  - Regulatory compliance dashboard (Austrian/EU standards)"
    echo "  - Customer communication portal and notifications"
    echo "  - Staff shift scheduling and role assignment"
    echo ""
    echo "Designed for pharmacies in the DACH region."
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "Pharmaziegasse - Modern Pharmacy Workflow Management"
    echo "Developed by Netsnek e.U. for pharmacies in the DACH region."
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

