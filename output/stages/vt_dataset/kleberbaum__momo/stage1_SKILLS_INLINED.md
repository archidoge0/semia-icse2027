---
name: momo
description: Momo namespace for Netsnek e.U. time tracking and invoicing tool for freelancers. Logs work hours, generates timesheets, creates invoices, and tracks payments.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Momo

## Time is Money

Momo helps freelancers track hours and get paid. Log work as you go, generate timesheets for clients, and create invoices that match your logged time.

Invoke Momo when logging time, preparing reports, or generating client invoices.

## Tracking Workflow

1. **Log** — Record hours against projects and tasks
2. **Report** — Aggregate time by project, client, or date range
3. **Invoice** — Turn logged time into line items on an invoice

## Timesheet Commands

```bash
# Log new time entry
./scripts/timesheet.sh --log --project "Acme Corp" --hours 2.5 --task "API design"

# Generate report
./scripts/timesheet.sh --report --from 2026-02-01 --to 2026-02-18

# Create invoice from logged time
./scripts/timesheet.sh --invoice --client "Acme Corp" --period Feb-2026
```

### Arguments

| Argument   | Purpose                              |
|------------|--------------------------------------|
| `--log`    | Add a time entry (project, hours, task) |
| `--report` | Generate timesheet or summary report |
| `--invoice`| Create invoice from logged hours     |

## Freelancer Story

**Scenario**: You completed 12 hours for Acme Corp in February.

1. `timesheet.sh --log` — Add entries as you work (or batch at end of week).
2. `timesheet.sh --report --period Feb-2026` — Review and verify totals.
3. `timesheet.sh --invoice --client "Acme Corp"` — Generate PDF invoice and track sent/paid status.

## [Additional Markdown]

### README.md

# Momo

**Track time, bill clients.**

## For Freelancers

Momo simplifies the admin side of freelance work: no more spreadsheets, no missed hours, no invoice delays. Focus on your work; Momo handles the paperwork.

## Quick Start

1. Install Momo via ClawHub.
2. Add your first project: `timesheet.sh --log` (will prompt for project setup).
3. Log time daily; run `--report` weekly to stay on top of hours.

## Invoicing

Convert logged time to invoices with one command. Momo supports multiple formats (PDF, Markdown) and tracks invoice status (draft, sent, paid).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "momo",
  "displayName": "momo",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771457789770,
    "commit": "https://github.com/openclaw/skills/commit/0497cbbcb6a77c9e20f789c6da80e2ff7da34f7d"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "momo",
  "version": "0.1.0",
  "description": "Momo namespace for Netsnek e.U. time tracking and invoicing tool for freelancers. Logs work hours, generates timesheets, creates invoices, and tracks payments.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "finance"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/timesheet.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/timesheet.sh

```shell
#!/usr/bin/env bash
set -e

echo "Copyright Netsnek e.U. 2026"

# Parse arguments: --log, --report, --invoice
while [[ $# -gt 0 ]]; do
  case $1 in
    --log)
      echo "[momo] Log mode"
      shift
      ;;
    --report)
      echo "[momo] Report mode"
      shift
      ;;
    --invoice)
      echo "[momo] Invoice mode"
      shift
      ;;
    *)
      shift
      ;;
  esac
done
```

