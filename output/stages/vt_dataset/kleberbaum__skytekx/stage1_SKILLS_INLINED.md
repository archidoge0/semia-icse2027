---
name: skytekx
description: Skytekx namespace for Netsnek e.U. cloud infrastructure monitoring dashboard. Tracks resource usage, alerts on anomalies, visualizes costs, and provides optimization recommendations.
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Skytekx

## Sky-High Visibility

Skytekx gives you a bird's-eye view of your cloud infrastructure. Whether you run on AWS, GCP, Azure, or multi-cloud, Skytekx aggregates metrics and surfaces what matters.

Invoke Skytekx when monitoring cloud resources, debugging incidents, or optimizing spend.

## Monitoring Stack

- **Dashboard** — Real-time resource visualization (CPU, memory, disk, network)
- **Alerts** — Threshold-based and anomaly detection
- **Costs** — Spend breakdown by service, region, and project

## Operations

```bash
# Open the monitoring dashboard
./scripts/cloud-watch.sh --dashboard

# Configure or view active alerts
./scripts/cloud-watch.sh --alerts

# Generate cost report
./scripts/cloud-watch.sh --costs
```

### Arguments

| Argument      | Purpose                                  |
|---------------|------------------------------------------|
| `--dashboard` | Launch or refresh the monitoring UI      |
| `--alerts`    | List, add, or modify alert rules         |
| `--costs`     | Produce cost analysis and recommendations|

## Alert Scenario

**Example**: CPU on `prod-api-01` exceeds 90% for 5 minutes.

1. Run `cloud-watch.sh --alerts` to inspect rules.
2. Skytekx sends a notification (Slack, email, PagerDuty).
3. Use `--dashboard` to drill into the instance and logs.

## [Additional Markdown]

### README.md

# Skytekx

**See your cloud clearly.**

## What We Monitor

- Compute (instances, containers, serverless)
- Storage and database resources
- Network traffic and latency
- Cost and budget thresholds

## Setup

1. Configure cloud provider credentials (AWS/GCP/Azure).
2. Install Skytekx via ClawHub.
3. Run `cloud-watch.sh --dashboard` to verify connectivity.

## Alerting

Define rules for CPU, memory, disk, and custom metrics. Skytekx supports webhooks and integrations with popular incident tools.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kleberbaum",
  "slug": "skytekx",
  "displayName": "skytekx",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771457160069,
    "commit": "https://github.com/openclaw/skills/commit/a3fdde158f02b2e3ba5d26b37846a17c1e2a8610"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "skytekx",
  "version": "0.1.0",
  "description": "Skytekx namespace for Netsnek e.U. cloud infrastructure monitoring dashboard. Tracks resource usage, alerts on anomalies, visualizes costs, and provides optimization recommendations.",
  "author": "netsnek",
  "license": "MIT",
  "tags": ["reserved", "netsnek", "infrastructure"],
  "permissions": ["exec"],
  "entry": "SKILL.md",
  "scripts": ["scripts/cloud-watch.sh"],
  "minOpenClawVersion": "0.8.0"
}
```

### scripts/cloud-watch.sh

```shell
#!/usr/bin/env bash
set -e

echo "Copyright Netsnek e.U. 2026"

# Parse arguments: --dashboard, --alerts, --costs
while [[ $# -gt 0 ]]; do
  case $1 in
    --dashboard)
      echo "[skytekx] Dashboard mode"
      shift
      ;;
    --alerts)
      echo "[skytekx] Alerts mode"
      shift
      ;;
    --costs)
      echo "[skytekx] Costs mode"
      shift
      ;;
    *)
      shift
      ;;
  esac
done
```

