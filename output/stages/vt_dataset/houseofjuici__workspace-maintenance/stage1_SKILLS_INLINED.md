---
name: workspace-maintenance
description: Maintain workspace documentation hygiene and discoverability. Use when organizing markdown sprawl, updating doc indexes, archiving stale progress/status snapshots, generating dry-run cleanup candidate lists, and keeping memory/task control files aligned without deleting files automatically.
---

# Workspace Maintenance

Run a non-destructive maintenance cycle that keeps docs findable and the root clean.

## Execute Maintenance Cycle

1. Run dry-run retention audit script:
   - `scripts/archive-retention-audit.sh`
2. Regenerate or refresh docs index if categories changed.
3. Ensure active control files remain in root (do not move them).
4. Move stale snapshot/status/progress docs to archive buckets.
5. Update active task tracker with maintenance completion timestamp.
6. Produce human review list for deletion candidates (never delete automatically).

## Constraints

- Never delete files automatically.
- Never move identity/control files out of root.
- Keep changes reversible (moves + manifests).
- Always produce a dry-run candidate report.

## Archive Buckets

- `docs/archive/meridian-snapshots/`
- `docs/archive/general-progress/`
- `docs/archive/session-hygiene/`

## Required Outputs

- Updated dry-run candidates file in archive
- Updated active task status entry
- Move manifest for any batch relocation
- Brief completion summary

## Use Bundled Script

- `scripts/archive-retention-audit.sh` generates current dry-run deletion candidates.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "houseofjuici",
  "slug": "workspace-maintenance",
  "displayName": "Workspace Maintenance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771533718359,
    "commit": "https://github.com/openclaw/skills/commit/ae0645e51d1b8a3db4ac70e4c1e95c30bbbaa4e6"
  },
  "history": []
}
```

### scripts/archive-retention-audit.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="/Users/ineluxx/.openclaw/workspace/docs/archive"
OUT="$ROOT/DELETE-DRYRUN-$(date +%F).txt"

echo "# Dry-run deletion candidates (NO DELETE EXECUTED)" > "$OUT"
echo "# Generated: $(date '+%F %T %Z')" >> "$OUT"
echo >> "$OUT"

# legacy paths
echo "# Legacy skill paths (review)" >> "$OUT"
echo "/Users/ineluxx/.openclaw/workspace/attachments-skill/" >> "$OUT"
echo "/Users/ineluxx/.openclaw/workspace/qmd/" >> "$OUT"
echo "/Users/ineluxx/.openclaw/workspace/camofox/" >> "$OUT"
echo >> "$OUT"

# age-based candidate scan (example: >30 days)
echo "# Archived files older than 30 days (candidate review)" >> "$OUT"
find "$ROOT" -type f -name '*.md' -mtime +30 | sort >> "$OUT" || true

echo "Wrote $OUT"
```

