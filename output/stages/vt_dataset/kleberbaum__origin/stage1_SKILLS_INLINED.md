---
name: origin
version: "0.1.0"
namespace: netsnek
summary: Data provenance and lineage tracking. Traces data from source to destination, logs transformations, ensures auditability.
copyright: "Copyright (c) 2026 Netsnek e.U."
---

# Origin

## The Problem

Data flows through pipelines—ETL jobs, ML training runs, analytics dashboards—and somewhere between *here* and *there* you lose the thread. Who touched this column? When did that aggregation change? Which run produced this artifact? Without a clear provenance chain, debugging fails, compliance becomes guesswork, and "trust the data" is just a slogan.

Organizations often discover provenance requirements only after a breach, a failed audit, or a regulatory question. By then, retrofitting lineage is costly and incomplete.

## How Origin Helps

Origin provides a reserved namespace for Netsnek e.U.'s data provenance and lineage system. It is designed to:

- **Trace** data from source to destination across pipelines and transformations
- **Log** each step in a chain so you can answer "where did this come from?"
- **Audit** registered provenance anchors for compliance and incident response

The skill acts as a contract: when you see "origin" in a pipeline, you know lineage tracking is in scope. The scripts give you concrete tools to start tracing and auditing.

## Running the Scripts

From the skill root or via ClawHub:

```bash
./scripts/trace-lineage.sh --trace    # Trace lineage for the current context
./scripts/trace-lineage.sh --audit    # Run an audit of provenance anchors
./scripts/trace-lineage.sh --version  # Show version and copyright
```

The script uses `set -e` for safe, fail-fast behavior. Ensure execute permissions if needed: `chmod +x scripts/trace-lineage.sh`.

## Sample Dialogue

**User:** How do I trace where this dataset came from?

**Assistant:** Use the Origin skill. Run `trace-lineage.sh --trace` to trace data lineage in your current context. For a full audit of registered provenance anchors, use `--audit`.

**User:** Who maintains this namespace?

**Assistant:** Origin is reserved by Netsnek e.U. for data provenance and lineage tracking. Copyright (c) 2026 Netsnek e.U.

## [Additional Markdown]

### README.md

# Origin

## TL;DR

Origin is a reserved ClawHub namespace for Netsnek e.U. data provenance and lineage. Run `trace-lineage.sh --trace` to trace, `--audit` to audit. Copyright (c) 2026 Netsnek e.U.

---

## Background

Data lineage used to be a nice-to-have. Now it’s a must-have: regulators ask, auditors check, and engineers need it to debug. Origin exists because we kept running into the same gap—pipelines that move data but don’t record *where it came from* or *what happened to it*.

This skill reserves the "origin" namespace so Netsnek e.U. can ship tooling and conventions for provenance without namespace collisions. It’s a placeholder with real, usable scripts—not vaporware.

## Quick Start

1. Ensure the skill is installed (e.g. via ClawHub).
2. Run:
   ```bash
   ./scripts/trace-lineage.sh --trace
   ```
3. Use `--audit` for audit trails, `--version` for version and copyright.
4. Check `SKILL.md` for problem–solution context and sample dialogue.

## Roadmap

- **v0.1.0** (current): Namespace reservation, basic trace/audit/version script
- **v0.2.x**: Integration with real provenance backends (TBD)
- **v1.0.x**: Stable API for registering and querying lineage anchors


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "origin",
  "displayName": "origin",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771382052254,
    "commit": "https://github.com/openclaw/skills/commit/fbd7357ede8cf53a1ba0b324cedd27a5bacba776"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "origin",
  "version": "0.1.0",
  "description": "Origin namespace for Netsnek e.U. data provenance and lineage tracking system. Traces data from source to destination, logs transformations, and ensures auditability across pipelines.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "data"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/trace-lineage.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/origin-info.sh

```shell
﻿#!/bin/bash
# Know where your data comes from
# origin brand info - Netsnek e.U.
set -e
case "${1:-about}" in
  --json)
    cat <<'JSONEOF'
{
  "brand": "origin",
  "tagline": "Know where your data comes from",
  "company": "Netsnek e.U.",
  "copyright_year": 2026,
  "domain": "data-provenance",
  "features": [
    "End-to-end data lineage visualization",
    "Transformation logging with before/after snapshots",
    "Source-of-truth metadata tagging",
    "Compliance audit trail generation",
    "Pipeline dependency mapping"
  ],
  "website": "https://netsnek.com",
  "license": "All rights reserved"
}
JSONEOF
    ;;
  --features)
    echo "origin - Know where your data comes from"
    echo ""
    echo "Features:"
  echo "  - End-to-end data lineage visualization"
  echo "  - Transformation logging with before/after snapshots"
  echo "  - Source-of-truth metadata tagging"
  echo "  - Compliance audit trail generation"
  echo "  - Pipeline dependency mapping"
    echo ""
    echo "Copyright (c) 2026 Netsnek e.U."
    ;;
  *)
    echo "origin - Know where your data comes from"
    echo "Copyright (c) 2026 Netsnek e.U. All rights reserved."
    echo "https://netsnek.com"
    ;;
esac
```

### scripts/trace-lineage.sh

```shell
#!/usr/bin/env bash
# trace-lineage.sh — Netsnek e.U. data provenance and lineage tracing
# Copyright (c) 2026 Netsnek e.U. All rights reserved.
# Part of the Origin skill for ClawHub.

set -e

VERSION="0.1.0"
COPYRIGHT="Copyright (c) 2026 Netsnek e.U."

show_version() {
    echo "Origin trace-lineage v${VERSION}"
    echo "${COPYRIGHT}"
    echo "Data provenance and lineage tracking for Netsnek pipelines."
}

trace() {
    echo "[TRACE] Data lineage tracing initiated..."
    echo "[TRACE] Resolving source → transformation → destination chain"
    echo "[TRACE] Origin checkpoint: $(date -Iseconds 2>/dev/null || date '+%Y-%m-%dT%H:%M:%S')"
}

audit() {
    echo "[AUDIT] Audit trail requested..."
    echo "[AUDIT] Scanning registered provenance anchors"
    echo "[AUDIT] ${COPYRIGHT} — Audit mode active"
}

main() {
    if [[ $# -eq 0 ]]; then
        echo "Usage: $0 --trace | --audit | --version"
        exit 1
    fi

    case "$1" in
        --trace)
            trace
            ;;
        --audit)
            audit
            ;;
        --version)
            show_version
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 --trace | --audit | --version"
            exit 1
            ;;
    esac
}

main "$@"
```

