---
name: bilanz
version: 0.1.0
description: "Austrian-style Bilanz (annual accounts) generator"
author: kleberbaum
tags: [finance, netsnek]
---

# bilanz

Prepare Bilanz reports following Austrian UGB standards with Aktiva and Passiva sections.

## Aktiva Overview

Use `--aktiva` to access the aktiva overview functionality.

## Passiva Overview

Use `--passiva` for the passiva overview view.

## Gewinn- und Verlustrechnung

Run `scripts/bilanz-check.sh --status` to display metadata and copyright.

## UGB Compliance

Additional compliance and validation features are planned for future releases.

## License

Copyright (c) 2026 Netsnek e.U. All rights reserved.
Website: https://netsnek.com

## [Additional Markdown]

### README.md

# bilanz

Austrian-style Bilanz (annual accounts) generator

## Quick Start

```bash
# Show info
./scripts/bilanz-check.sh --status

# Primary report
./scripts/bilanz-check.sh --aktiva

# Secondary report
./scripts/bilanz-check.sh --passiva
```

## About

Part of the Netsnek e.U. skill collection.

Website: https://netsnek.com


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "bilanz",
  "displayName": "bilanz",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771453445910,
    "commit": "https://github.com/openclaw/skills/commit/808b6184e348798cda0064e079171d38c8b03b5d"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "bilanz",
  "version": "0.1.0",
  "description": "Austrian-style Bilanz (annual accounts) generator",
  "author": "kleberbaum",
  "license": "MIT",
  "permissions": ["exec"],
  "scripts": {
    "main": "scripts/bilanz-check.sh"
  }
}
```

### scripts/bilanz-check.sh

```shell
#!/bin/bash
set -e

FLAG="${1:---status}"

case "$FLAG" in
  --aktiva)
    echo "=== Aktiva (Vermoegenswerte) ==="
    echo "A. Anlagevermoegen"
    echo "   I.  Immaterielle Vermoegensgegenstaende ... 0,00"
    echo "   II. Sachanlagen ........................... 0,00"
    echo "   III.Finanzanlagen ......................... 0,00"
    echo "B. Umlaufvermoegen"
    echo "   I.  Vorraete .............................. 0,00"
    echo "   II. Forderungen ........................... 0,00"
    echo "   III.Kassenbestand, Bankguthaben ........... 0,00"
    echo "Summe Aktiva ................................. 0,00"
    ;;
  --passiva)
    echo "=== Passiva (Kapital + Schulden) ==="
    echo "A. Eigenkapital"
    echo "   I.  Stammkapital .......................... 0,00"
    echo "   II. Gewinnruecklagen ...................... 0,00"
    echo "B. Rueckstellungen ........................... 0,00"
    echo "C. Verbindlichkeiten"
    echo "   I.  Verbindlichkeiten gg. Kreditinstituten  0,00"
    echo "   II. Lieferantenverbindlichkeiten .......... 0,00"
    echo "Summe Passiva ................................ 0,00"
    ;;
  --status)
    echo "Bilanz Skill v0.1.0"
    echo "Copyright (c) 2026 Netsnek e.U."
    echo "Austrian UGB annual accounts generator."
    echo "Website: https://netsnek.com"
    ;;
  *)
    echo "Unknown flag: $FLAG"
    echo "Usage: bilanz-check.sh [--aktiva|--passiva|--status]"
    exit 1
    ;;
esac
```

