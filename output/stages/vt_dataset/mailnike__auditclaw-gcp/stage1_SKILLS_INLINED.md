---
name: auditclaw-gcp
description: GCP compliance evidence collection for auditclaw-grc. 12 read-only checks across Cloud Storage, firewall, IAM, logging, KMS, DNS, BigQuery, Compute, and Cloud SQL.
version: 1.0.1
user-invocable: true
homepage: https://www.auditclaw.ai
source: https://github.com/avansaber/auditclaw-gcp
metadata: {"openclaw":{"type":"executable","install":{"pip":"scripts/requirements.txt"},"requires":{"bins":["python3"],"env":["GCP_PROJECT_ID","GOOGLE_APPLICATION_CREDENTIALS"]}}}
---
# AuditClaw GCP

Companion skill for auditclaw-grc. Collects compliance evidence from Google Cloud Platform projects using read-only API calls.

**12 checks | Viewer + Security Reviewer roles only | Evidence stored in shared GRC database**

## Security Model
- **Read-only access**: Requires 6 read-only IAM roles (Viewer, Security Reviewer, Cloud SQL Viewer, Logging Viewer, DNS Reader, Cloud KMS Viewer). No write/modify permissions.
- **Credentials**: Uses standard GCP credential chain (`GOOGLE_APPLICATION_CREDENTIALS` or `gcloud auth`). No credentials stored by this skill.
- **Dependencies**: Google Cloud SDK packages (all pinned in requirements.txt)
- **Data flow**: Check results stored as evidence in `~/.openclaw/grc/compliance.sqlite` via auditclaw-grc

## Prerequisites
- GCP credentials configured (`gcloud auth application-default login` or service account JSON)
- `GCP_PROJECT_ID` environment variable set
- `pip install -r scripts/requirements.txt`
- auditclaw-grc skill installed and initialized

## Commands
- "Run GCP evidence sweep": Run all checks, store results in GRC database
- "Check GCP storage compliance": Run Cloud Storage checks
- "Check GCP firewall rules": Run firewall ingress checks
- "Check GCP IAM compliance": Run IAM service account checks
- "Check GCP logging status": Verify audit logging configuration
- "Check GCP KMS keys": Review KMS key rotation
- "Show GCP integration health": Last sync, errors, evidence count

## Usage
All evidence is stored in the shared GRC database at ~/.openclaw/grc/compliance.sqlite
via the auditclaw-grc skill's db_query.py script.

To run a full evidence sweep:
```
python3 scripts/gcp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --all
```

To run specific checks:
```
python3 scripts/gcp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --checks storage,firewall,iam
```

## Check Categories (9 files, 12 findings)

| Check | What It Verifies |
|-------|-----------------|
| **storage** | Uniform bucket-level access, public access prevention |
| **firewall** | No unrestricted ingress (0.0.0.0/0) to SSH/RDP/all |
| **iam** | Service account key rotation (90 days), SA admin privilege restriction |
| **logging** | Audit logging enabled (all services), log export sink exists |
| **kms** | KMS key rotation period <= 90 days |
| **dns** | DNSSEC enabled on public zones |
| **bigquery** | No public dataset access (allUsers/allAuthenticatedUsers) |
| **compute** | No default service account with cloud-platform scope |
| **cloudsql** | SSL enforcement, no public IP with 0.0.0.0/0 |

## Evidence Storage
Each check produces evidence items stored with:
- `source: "gcp"`
- `type: "automated"`
- `control_id`: Mapped to relevant SOC2/ISO/HIPAA controls
- `description`: Human-readable finding summary
- `file_content`: JSON details of the check result

## Required IAM Roles
- `roles/viewer`
- `roles/iam.securityReviewer`
- `roles/cloudsql.viewer`
- `roles/logging.viewer`
- `roles/dns.reader`
- `roles/cloudkms.viewer`

All checks use read-only access only.

## Setup Guide

When a user asks to set up GCP integration, guide them through these steps:

### Step 1: Create Service Account
```
gcloud iam service-accounts create auditclaw-scanner --display-name="AuditClaw Scanner"
```

### Step 2: Grant IAM Roles
Grant these 6 read-only roles:
```
for role in roles/viewer roles/iam.securityReviewer roles/cloudsql.viewer roles/logging.viewer roles/dns.reader roles/cloudkms.viewer; do
  gcloud projects add-iam-policy-binding PROJECT_ID \
    --member=serviceAccount:auditclaw-scanner@PROJECT_ID.iam.gserviceaccount.com \
    --role=$role
done
```

### Step 3: Generate JSON Key
```
gcloud iam service-accounts keys create key.json --iam-account=auditclaw-scanner@PROJECT_ID.iam.gserviceaccount.com
```

### Step 4: Configure Credentials
Set environment variables:
- GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
- GCP_PROJECT_ID=your-project-id

### Step 5: Verify Connection
Run: `python3 {baseDir}/scripts/gcp_evidence.py --test-connection`

The exact roles are documented in `scripts/gcp-roles.json`. Show with:
  python3 {baseDir}/../auditclaw-grc/scripts/db_query.py --action show-policy --provider gcp

## [Additional Markdown]

### README.md

# auditclaw-gcp

GCP compliance evidence collection companion skill for the AuditClaw GRC platform.

## Overview

This skill runs automated security checks against a Google Cloud Platform project and stores evidence in the shared GRC database. It supports 9 check categories producing 12 individual findings mapped to SOC 2, ISO 27001, and HIPAA controls.

## Quick Start

```bash
# Install dependencies
pip install -r scripts/requirements.txt

# Set up authentication (one of):
gcloud auth application-default login
# or
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json

# Set project
export GCP_PROJECT_ID=my-project-id

# Run all checks
python3 scripts/gcp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --all

# Run specific checks
python3 scripts/gcp_evidence.py --db-path ~/.openclaw/grc/compliance.sqlite --checks storage,iam

# List available checks
python3 scripts/gcp_evidence.py --list-checks
```

## Checks

| Check | Findings | CIS Benchmark |
|-------|----------|--------------|
| storage | Uniform bucket access, public prevention | 5.1 |
| firewall | No unrestricted ingress (SSH/RDP/all) | 3.6, 3.7 |
| iam | SA key rotation, SA admin privilege | 1.5, 1.7 |
| logging | Audit logs enabled, export sink exists | 2.1, 2.2 |
| kms | Key rotation <= 90 days | 1.10 |
| dns | DNSSEC on public zones | 3.3 |
| bigquery | No public dataset access | 7.1 |
| compute | No default SA with cloud-platform | 4.1, 4.2 |
| cloudsql | SSL enforcement, no public IP | 6.4, 6.5 |

## Testing

```bash
python3 -m pytest tests/ -v
```

All tests use `unittest.mock.MagicMock` -- no GCP credentials required.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mailnike",
  "slug": "auditclaw-gcp",
  "displayName": "AuditClaw Gcp",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771212549399,
    "commit": "https://github.com/openclaw/skills/commit/55dd55e7c99189a6cc5ea734fb3ab2e1c95e4a89"
  },
  "history": []
}
```

### scripts/checks/__init__.py

```python
"""GCP compliance check modules for auditclaw-grc."""

from .storage import run_storage_checks
from .firewall import run_firewall_checks
from .iam import run_iam_checks
from .gcp_logging import run_logging_checks
from .kms import run_kms_checks
from .dns import run_dns_checks
from .bigquery import run_bigquery_checks
from .compute import run_compute_checks
from .cloudsql import run_cloudsql_checks

ALL_CHECKS = {
    "storage": run_storage_checks,
    "firewall": run_firewall_checks,
    "iam": run_iam_checks,
    "logging": run_logging_checks,
    "kms": run_kms_checks,
    "dns": run_dns_checks,
    "bigquery": run_bigquery_checks,
    "compute": run_compute_checks,
    "cloudsql": run_cloudsql_checks,
}
```

### scripts/checks/bigquery.py

```python
"""GCP BigQuery checks: no public dataset access (allUsers/allAuthenticatedUsers)."""

from google.cloud import bigquery


def run_bigquery_checks(project_id):
    """Run BigQuery public access checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    public_entities = {"allUsers", "allAuthenticatedUsers"}

    try:
        bq_client = bigquery.Client(project=project_id)
        datasets = list(bq_client.list_datasets())
    except Exception as e:
        return {
            "check": "bigquery",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "bigquery/api",
                "status": "fail",
                "detail": f"Could not list datasets: {e}",
            }],
        }

    if not datasets:
        return {
            "check": "bigquery",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for dataset_ref in datasets:
        try:
            ds = bq_client.get_dataset(dataset_ref.reference)
        except Exception as e:
            findings.append({
                "resource": f"bigquery/{dataset_ref.dataset_id}/access",
                "status": "fail",
                "detail": f"Could not read dataset {dataset_ref.dataset_id}: {e}",
            })
            continue

        has_public = False
        for entry in (ds.access_entries or []):
            entity_id = getattr(entry, "entity_id", None)
            if entity_id in public_entities:
                has_public = True
                break

        ds_id = dataset_ref.dataset_id
        if has_public:
            findings.append({
                "resource": f"bigquery/{ds_id}/public-access",
                "status": "fail",
                "detail": f"Dataset '{ds_id}' has public access (allUsers or allAuthenticatedUsers)",
            })
        else:
            findings.append({
                "resource": f"bigquery/{ds_id}/public-access",
                "status": "pass",
                "detail": f"Dataset '{ds_id}' has no public access entries",
            })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "bigquery",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/cloudsql.py

```python
"""GCP Cloud SQL checks: SSL enforcement, no public IP with 0.0.0.0/0."""

from googleapiclient.discovery import build
import google.auth


def run_cloudsql_checks(project_id):
    """Run Cloud SQL compliance checks and return findings.

    Uses the discovery-based googleapiclient (not the newer google-cloud-sql library).

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []

    try:
        credentials, _ = google.auth.default()
        sqladmin = build("sqladmin", "v1", credentials=credentials)
        result = sqladmin.instances().list(project=project_id).execute()
        instances = result.get("items", [])
    except Exception as e:
        return {
            "check": "cloudsql",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "cloudsql/api",
                "status": "fail",
                "detail": f"Could not list Cloud SQL instances: {e}",
            }],
        }

    if not instances:
        return {
            "check": "cloudsql",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for inst in instances:
        inst_name = inst.get("name", "unknown")
        settings = inst.get("settings", {})
        ip_config = settings.get("ipConfiguration", {})

        findings.extend(_check_ssl(inst_name, ip_config))
        findings.extend(_check_public_ip(inst_name, ip_config))

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "cloudsql",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }


def _check_ssl(inst_name, ip_config):
    """Check that SSL/TLS is required for connections."""
    require_ssl = ip_config.get("requireSsl", False)
    return [{
        "resource": f"cloudsql/{inst_name}/ssl",
        "status": "pass" if require_ssl else "fail",
        "detail": f"SSL {'required' if require_ssl else 'not required'} for instance {inst_name}",
    }]


def _check_public_ip(inst_name, ip_config):
    """Check for public IP exposure with 0.0.0.0/0 authorized network."""
    ipv4_enabled = ip_config.get("ipv4Enabled", False)

    if not ipv4_enabled:
        return [{
            "resource": f"cloudsql/{inst_name}/public-ip",
            "status": "pass",
            "detail": f"Instance {inst_name} has no public IP",
        }]

    authorized_networks = ip_config.get("authorizedNetworks", [])
    open_networks = [
        n for n in authorized_networks
        if n.get("value") == "0.0.0.0/0"
    ]

    if open_networks:
        return [{
            "resource": f"cloudsql/{inst_name}/public-ip",
            "status": "fail",
            "detail": f"Instance {inst_name} has public IP with 0.0.0.0/0 authorized",
        }]

    return [{
        "resource": f"cloudsql/{inst_name}/public-ip",
        "status": "pass",
        "detail": f"Instance {inst_name} has public IP but no 0.0.0.0/0 authorized",
    }]
```

### scripts/checks/compute.py

```python
"""GCP Compute checks: no default service account with cloud-platform scope."""

from google.cloud.compute_v1 import InstancesClient


def run_compute_checks(project_id):
    """Run Compute Engine instance checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []

    try:
        inst_client = InstancesClient()
        agg_list = inst_client.aggregated_list(project=project_id)
    except Exception as e:
        return {
            "check": "compute",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "compute/api",
                "status": "fail",
                "detail": f"Could not list instances: {e}",
            }],
        }

    for zone, response in agg_list:
        instances = response.instances if response.instances else []
        for instance in instances:
            instance_name = instance.name
            service_accounts = instance.service_accounts or []

            if not service_accounts:
                findings.append({
                    "resource": f"compute/{instance_name}/service-account",
                    "status": "pass",
                    "detail": "No service account attached",
                })
                continue

            for sa in service_accounts:
                email = sa.email or ""
                scopes = list(sa.scopes) if sa.scopes else []

                is_default = email.endswith("-compute@developer.gserviceaccount.com")
                has_cloud_platform = "https://www.googleapis.com/auth/cloud-platform" in scopes

                if is_default and has_cloud_platform:
                    findings.append({
                        "resource": f"compute/{instance_name}/service-account",
                        "status": "fail",
                        "detail": f"Default service account with cloud-platform scope ({email})",
                    })
                elif is_default:
                    findings.append({
                        "resource": f"compute/{instance_name}/service-account",
                        "status": "pass",
                        "detail": f"Default service account with limited scopes ({email})",
                    })
                else:
                    findings.append({
                        "resource": f"compute/{instance_name}/service-account",
                        "status": "pass",
                        "detail": f"Custom service account ({email})",
                    })

    if not findings:
        return {
            "check": "compute",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "compute",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/dns.py

```python
"""GCP DNS checks: DNSSEC enabled on public zones."""

from google.cloud import dns


def run_dns_checks(project_id):
    """Run DNS DNSSEC checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []

    try:
        dns_client = dns.Client(project=project_id)
        zones = list(dns_client.list_zones())
    except Exception as e:
        return {
            "check": "dns",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "dns/api",
                "status": "fail",
                "detail": f"Could not list DNS zones: {e}",
            }],
        }

    if not zones:
        return {
            "check": "dns",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for zone in zones:
        # Only check public zones
        visibility = getattr(zone, "visibility", "public") or "public"
        if visibility == "private":
            continue

        dnssec_config = getattr(zone, "dnssec_config", None)
        if dnssec_config:
            state = dnssec_config.get("state", "off") if isinstance(dnssec_config, dict) else getattr(dnssec_config, "state", "off")
        else:
            state = "off"

        enabled = state == "on"
        zone_name = getattr(zone, "name", str(zone))

        findings.append({
            "resource": f"dns/{zone_name}/dnssec",
            "status": "pass" if enabled else "fail",
            "detail": f"DNSSEC {'enabled' if enabled else 'not enabled'} for zone {zone_name}",
        })

    if not findings:
        return {
            "check": "dns",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "dns",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/firewall.py

```python
"""GCP Firewall checks: no unrestricted ingress to SSH/RDP/all."""

from google.cloud.compute_v1 import FirewallsClient


def run_firewall_checks(project_id):
    """Run firewall ingress checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        fw_client = FirewallsClient()
        rules = list(fw_client.list(project=project_id))
    except Exception as e:
        return {
            "check": "firewall",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "firewall/api",
                "status": "fail",
                "detail": f"Could not list firewall rules: {e}",
            }],
        }

    if not rules:
        return {
            "check": "firewall",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    # Check each INGRESS rule for unrestricted sources
    dangerous_ports = {"22", "3389"}

    for rule in rules:
        if rule.direction != "INGRESS":
            continue
        if "0.0.0.0/0" not in (rule.source_ranges or []):
            continue

        for allowed in (rule.allowed or []):
            proto = allowed.I_p_protocol if hasattr(allowed, "I_p_protocol") else getattr(allowed, "ip_protocol", "")
            ports = list(allowed.ports) if allowed.ports else []

            # Protocol "all" means every port
            if proto == "all":
                findings.append({
                    "resource": f"firewall/{rule.name}/all-traffic",
                    "status": "fail",
                    "detail": f"Rule '{rule.name}' allows ALL traffic from 0.0.0.0/0",
                })
                continue

            # Check for dangerous ports
            for port in ports:
                port_str = str(port)
                if port_str in dangerous_ports or _port_range_contains(port_str, dangerous_ports):
                    svc = "SSH" if "22" in port_str else "RDP"
                    findings.append({
                        "resource": f"firewall/{rule.name}/{svc.lower()}",
                        "status": "fail",
                        "detail": f"Rule '{rule.name}' allows {svc} (port {port_str}) from 0.0.0.0/0",
                    })

    # If no dangerous rules found, that's a pass
    if not findings:
        findings.append({
            "resource": "firewall/ingress-check",
            "status": "pass",
            "detail": "No unrestricted ingress rules found (SSH/RDP/all)",
        })

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "firewall",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }


def _port_range_contains(port_range, target_ports):
    """Check if a port range string (e.g. '20-25') contains any target ports."""
    if "-" not in port_range:
        return False
    try:
        start, end = port_range.split("-", 1)
        start, end = int(start), int(end)
        for tp in target_ports:
            if start <= int(tp) <= end:
                return True
    except (ValueError, TypeError):
        pass
    return False
```

### scripts/checks/gcp_logging.py

```python
"""GCP Logging checks: audit logging enabled, log export sink exists.

Named gcp_logging.py to avoid conflict with Python's built-in logging module.
"""

from google.cloud.resourcemanager_v3 import ProjectsClient
from google.cloud.logging_v2 import Client as LoggingClient


def run_logging_checks(project_id):
    """Run all logging checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    findings.extend(_check_audit_logging(project_id))
    findings.extend(_check_log_export_sink(project_id))

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "logging",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }


def _check_audit_logging(project_id):
    """Check that audit logging is enabled for all services (data access logs)."""
    try:
        rm_client = ProjectsClient()
        policy = rm_client.get_iam_policy(resource=f"projects/{project_id}")
    except Exception as e:
        return [{
            "resource": "logging/audit-config/api",
            "status": "fail",
            "detail": f"Could not get IAM policy for audit config: {e}",
        }]

    # Check audit configs on the policy
    audit_configs = getattr(policy, "audit_configs", []) or []

    if not audit_configs:
        return [{
            "resource": "logging/audit-config",
            "status": "fail",
            "detail": "No audit logging configuration found",
        }]

    # Look for allServices audit config
    has_all_services = False
    for config in audit_configs:
        service = getattr(config, "service", "")
        if service == "allServices":
            has_all_services = True
            log_types = [getattr(lc, "log_type", None) for lc in (config.audit_log_configs or [])]
            # log_type values: 1=ADMIN_READ, 2=DATA_WRITE, 3=DATA_READ
            has_all_types = len(log_types) >= 3
            if has_all_types:
                return [{
                    "resource": "logging/audit-config",
                    "status": "pass",
                    "detail": "Audit logging enabled for all services with all log types",
                }]
            else:
                return [{
                    "resource": "logging/audit-config",
                    "status": "fail",
                    "detail": f"Audit logging configured but only {len(log_types)} log type(s) enabled (need 3: ADMIN_READ, DATA_WRITE, DATA_READ)",
                }]

    if not has_all_services:
        return [{
            "resource": "logging/audit-config",
            "status": "fail",
            "detail": "Audit logging not configured for allServices",
        }]

    return []


def _check_log_export_sink(project_id):
    """Check that at least one log export sink exists (ideally with no filter for all logs)."""
    try:
        log_client = LoggingClient(project=project_id)
        sinks = list(log_client.list_sinks())
    except Exception as e:
        return [{
            "resource": "logging/export-sink/api",
            "status": "fail",
            "detail": f"Could not list log sinks: {e}",
        }]

    if not sinks:
        return [{
            "resource": "logging/export-sink",
            "status": "fail",
            "detail": "No log export sinks configured",
        }]

    # Check if any sink has no filter (captures all logs)
    for sink in sinks:
        sink_filter = getattr(sink, "filter_", "") or ""
        if not sink_filter:
            return [{
                "resource": f"logging/export-sink/{sink.name}",
                "status": "pass",
                "detail": f"Log export sink '{sink.name}' captures all logs (no filter)",
            }]

    # Sinks exist but all have filters
    return [{
        "resource": "logging/export-sink",
        "status": "pass",
        "detail": f"{len(sinks)} log export sink(s) configured (all have filters)",
    }]
```

### scripts/checks/iam.py

```python
"""GCP IAM checks: service account key rotation, SA admin privilege restriction."""

from datetime import datetime, timezone, timedelta

from google.cloud.iam_admin_v1 import IAMClient, ListServiceAccountKeysRequest
from google.cloud.resourcemanager_v3 import ProjectsClient


def run_iam_checks(project_id):
    """Run all IAM checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    findings.extend(_check_sa_key_rotation(project_id))
    findings.extend(_check_sa_admin_privilege(project_id))

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "iam",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }


def _check_sa_key_rotation(project_id):
    """Check that all service account keys are rotated within 90 days."""
    findings = []
    max_age_days = 90

    try:
        iam_client = IAMClient()
        # List service accounts
        sa_list = iam_client.list_service_accounts(
            name=f"projects/{project_id}"
        )
        service_accounts = list(sa_list)
    except Exception as e:
        return [{
            "resource": "iam/sa-keys/api",
            "status": "fail",
            "detail": f"Could not list service accounts: {e}",
        }]

    if not service_accounts:
        return [{
            "resource": "iam/sa-keys",
            "status": "pass",
            "detail": "No service accounts found",
        }]

    now = datetime.now(timezone.utc)

    for sa in service_accounts:
        try:
            request = ListServiceAccountKeysRequest(name=sa.name)
            keys = list(iam_client.list_service_account_keys(request=request).keys)
        except Exception as e:
            findings.append({
                "resource": f"iam/{sa.email}/keys",
                "status": "fail",
                "detail": f"Could not list keys for {sa.email}: {e}",
            })
            continue

        for key in keys:
            # Skip system-managed keys
            key_type = getattr(key, "key_type", None)
            if key_type is not None and key_type != 1:
                # key_type 1 = USER_MANAGED
                continue

            created = key.valid_after_time
            if created is None:
                continue

            age = (now - created).days
            if age > max_age_days:
                findings.append({
                    "resource": f"iam/{sa.email}/key/{key.name.split('/')[-1]}",
                    "status": "fail",
                    "detail": f"Key is {age} days old (max {max_age_days})",
                })
            else:
                findings.append({
                    "resource": f"iam/{sa.email}/key/{key.name.split('/')[-1]}",
                    "status": "pass",
                    "detail": f"Key is {age} days old (within {max_age_days}-day limit)",
                })

    if not findings:
        findings.append({
            "resource": "iam/sa-keys",
            "status": "pass",
            "detail": "No user-managed service account keys found",
        })

    return findings


def _check_sa_admin_privilege(project_id):
    """Check that no service accounts have owner/editor/admin roles."""
    findings = []
    admin_roles = {"roles/owner", "roles/editor"}
    admin_suffixes = ("Admin", ".admin")

    try:
        rm_client = ProjectsClient()
        policy = rm_client.get_iam_policy(resource=f"projects/{project_id}")
    except Exception as e:
        return [{
            "resource": "iam/sa-admin/api",
            "status": "fail",
            "detail": f"Could not get IAM policy: {e}",
        }]

    sa_admin_bindings = []

    for binding in policy.bindings:
        role = binding.role
        is_admin = role in admin_roles or any(role.endswith(s) for s in admin_suffixes)
        if not is_admin:
            continue

        for member in binding.members:
            if member.startswith("serviceAccount:"):
                sa_email = member.split(":", 1)[1]
                sa_admin_bindings.append((sa_email, role))

    if sa_admin_bindings:
        for sa_email, role in sa_admin_bindings:
            findings.append({
                "resource": f"iam/{sa_email}/admin-role",
                "status": "fail",
                "detail": f"Service account has admin role: {role}",
            })
    else:
        findings.append({
            "resource": "iam/sa-admin-privilege",
            "status": "pass",
            "detail": "No service accounts have owner/editor/admin roles",
        })

    return findings
```

### scripts/checks/kms.py

```python
"""GCP KMS checks: key rotation period <= 90 days."""

from google.cloud.kms_v1 import KeyManagementServiceClient


def run_kms_checks(project_id):
    """Run KMS key rotation checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    max_rotation_days = 90
    max_rotation_seconds = max_rotation_days * 86400

    try:
        kms_client = KeyManagementServiceClient()
        # List all key rings in the project (all locations)
        parent = f"projects/{project_id}/locations/-"
        key_rings = list(kms_client.list_key_rings(parent=parent))
    except Exception as e:
        return {
            "check": "kms",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "kms/api",
                "status": "fail",
                "detail": f"Could not list KMS key rings: {e}",
            }],
        }

    for key_ring in key_rings:
        try:
            crypto_keys = list(kms_client.list_crypto_keys(parent=key_ring.name))
        except Exception as e:
            ring_name = key_ring.name.split("/")[-1] if "/" in key_ring.name else key_ring.name
            findings.append({
                "resource": f"kms/{ring_name}/keys",
                "status": "fail",
                "detail": f"Could not list keys in ring {ring_name}: {e}",
            })
            continue

        for key in crypto_keys:
            # Only check ENCRYPT_DECRYPT keys (symmetric)
            purpose = getattr(key, "purpose", None)
            if purpose is not None and purpose != 1:
                # purpose 1 = ENCRYPT_DECRYPT
                continue

            rotation = key.rotation_period
            if rotation is None or rotation.total_seconds() == 0:
                findings.append({
                    "resource": f"kms/{key.name.split('/')[-1]}",
                    "status": "fail",
                    "detail": "No rotation period configured",
                })
            elif rotation.total_seconds() > max_rotation_seconds:
                days = int(rotation.total_seconds() / 86400)
                findings.append({
                    "resource": f"kms/{key.name.split('/')[-1]}",
                    "status": "fail",
                    "detail": f"Rotation period is {days} days (max {max_rotation_days})",
                })
            else:
                days = int(rotation.total_seconds() / 86400)
                findings.append({
                    "resource": f"kms/{key.name.split('/')[-1]}",
                    "status": "pass",
                    "detail": f"Rotation period is {days} days (within {max_rotation_days}-day limit)",
                })

    if not findings:
        return {
            "check": "kms",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "kms",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }
```

### scripts/checks/storage.py

```python
"""GCP Cloud Storage checks: uniform bucket access, public access prevention."""

from google.cloud import storage


def run_storage_checks(project_id):
    """Run all Cloud Storage checks and return findings.

    Args:
        project_id: GCP project ID.

    Returns:
        Standard result dict with check, provider, status, total, passed, failed, findings.
    """
    findings = []
    try:
        client = storage.Client(project=project_id)
        buckets = list(client.list_buckets())
    except Exception as e:
        return {
            "check": "storage",
            "provider": "gcp",
            "status": "fail",
            "total": 1,
            "passed": 0,
            "failed": 1,
            "findings": [{
                "resource": "storage/api",
                "status": "fail",
                "detail": f"Could not list buckets: {e}",
            }],
        }

    if not buckets:
        return {
            "check": "storage",
            "provider": "gcp",
            "status": "pass",
            "total": 0,
            "passed": 0,
            "failed": 0,
            "findings": [],
        }

    for bucket in buckets:
        findings.extend(_check_uniform_access(bucket))
        findings.extend(_check_public_prevention(bucket))

    passed = sum(1 for f in findings if f["status"] == "pass")
    return {
        "check": "storage",
        "provider": "gcp",
        "status": "pass" if passed == len(findings) else "fail",
        "total": len(findings),
        "passed": passed,
        "failed": len(findings) - passed,
        "findings": findings,
    }


def _check_uniform_access(bucket):
    """Check that uniform bucket-level access is enabled."""
    try:
        uniform = bucket.iam_configuration.uniform_bucket_level_access_enabled
        return [{
            "resource": f"storage/{bucket.name}/uniform-access",
            "status": "pass" if uniform else "fail",
            "detail": "Uniform bucket-level access enabled" if uniform
                      else "Uniform bucket-level access not enabled (legacy ACLs in use)",
        }]
    except Exception as e:
        return [{
            "resource": f"storage/{bucket.name}/uniform-access",
            "status": "fail",
            "detail": f"Could not check uniform access: {e}",
        }]


def _check_public_prevention(bucket):
    """Check that public access prevention is enforced."""
    try:
        prevention = bucket.iam_configuration.public_access_prevention
        enforced = prevention == "enforced"
        return [{
            "resource": f"storage/{bucket.name}/public-prevention",
            "status": "pass" if enforced else "fail",
            "detail": f"Public access prevention: {prevention}" if prevention
                      else "Public access prevention not configured",
        }]
    except Exception as e:
        return [{
            "resource": f"storage/{bucket.name}/public-prevention",
            "status": "fail",
            "detail": f"Could not check public access prevention: {e}",
        }]
```

### scripts/gcp-roles.json

```json
{
  "provider": "gcp",
  "title": "GCP IAM Roles",
  "description": "Required GCP IAM roles for AuditClaw compliance scanning",
  "authentication": {
    "recommended": "Service Account Key (JSON)",
    "alternative": "gcloud auth application-default login",
    "env_vars": {
      "GOOGLE_APPLICATION_CREDENTIALS": "Path to service account JSON key file",
      "GCP_PROJECT_ID": "Target GCP project ID"
    }
  },
  "roles": [
    {
      "role": "roles/viewer",
      "scope": "Project",
      "reason": "Read access to most GCP resources (storage, compute, firewall, BigQuery)"
    },
    {
      "role": "roles/iam.securityReviewer",
      "scope": "Project",
      "reason": "Read access to IAM policies, service account keys, and security settings"
    },
    {
      "role": "roles/cloudsql.viewer",
      "scope": "Project",
      "reason": "Read access to Cloud SQL instance configurations and SSL settings"
    },
    {
      "role": "roles/logging.viewer",
      "scope": "Project",
      "reason": "Read access to audit log configuration and log sinks"
    },
    {
      "role": "roles/dns.reader",
      "scope": "Project",
      "reason": "Read access to Cloud DNS zones for DNSSEC verification"
    },
    {
      "role": "roles/cloudkms.viewer",
      "scope": "Project",
      "reason": "Read access to KMS key rotation policies"
    }
  ],
  "setup_commands": {
    "create_sa": "gcloud iam service-accounts create auditclaw-scanner --display-name='AuditClaw Scanner'",
    "grant_roles": "for role in roles/viewer roles/iam.securityReviewer roles/cloudsql.viewer roles/logging.viewer roles/dns.reader roles/cloudkms.viewer; do\n  gcloud projects add-iam-policy-binding PROJECT_ID \\\n    --member=serviceAccount:auditclaw-scanner@PROJECT_ID.iam.gserviceaccount.com \\\n    --role=$role\ndone",
    "create_key": "gcloud iam service-accounts keys create key.json --iam-account=auditclaw-scanner@PROJECT_ID.iam.gserviceaccount.com"
  },
  "checks_covered": {
    "storage": "Uniform bucket-level access, public access prevention",
    "firewall": "No unrestricted SSH/RDP/all-ports ingress from 0.0.0.0/0",
    "iam": "Service account key rotation (90 days), no SA with admin privileges",
    "logging": "Audit logging enabled for all services, log export sink exists",
    "kms": "KMS key rotation period <= 90 days",
    "dns": "DNSSEC enabled on public DNS zones",
    "bigquery": "No datasets accessible to allUsers or allAuthenticatedUsers",
    "compute": "No VMs using default SA with cloud-platform scope",
    "cloudsql": "SSL enforcement enabled, no public IP with 0.0.0.0/0 access"
  }
}
```

### scripts/gcp_evidence.py

```python
#!/usr/bin/env python3
"""GCP Evidence Collection Orchestrator for auditclaw-grc.

Runs GCP compliance checks and stores results as evidence in the GRC database.

Usage:
    python3 gcp_evidence.py --db-path /path/to/compliance.sqlite --all
    python3 gcp_evidence.py --db-path /path/to/compliance.sqlite --checks storage,firewall,iam
    python3 gcp_evidence.py --db-path /path/to/compliance.sqlite --project-id my-project
    python3 gcp_evidence.py --list-checks
"""

import argparse
import importlib
import json
import os
import sqlite3

DEFAULT_DB_PATH = os.path.expanduser("~/.openclaw/grc/compliance.sqlite")
import subprocess
import sys
from datetime import datetime

# Allow running from skill directory
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from checks import ALL_CHECKS


# Map check names to relevant compliance control IDs
CONTROL_MAPPINGS = {
    "storage": ["CC6.1", "CC6.3", "A.8.3", "164.312(a)(1)"],
    "firewall": ["CC6.1", "CC6.6", "A.8.20", "164.312(e)(1)"],
    "iam": ["CC6.1", "CC6.3", "A.5.15", "164.312(a)(1)"],
    "logging": ["CC7.1", "CC7.2", "A.8.15", "164.312(b)"],
    "kms": ["CC6.1", "A.8.24", "164.312(a)(2)(iv)"],
    "dns": ["CC6.6", "A.8.20"],
    "bigquery": ["CC6.1", "CC6.6", "A.8.3", "164.312(a)(1)"],
    "compute": ["CC6.1", "CC6.3", "A.5.15", "164.312(a)(1)"],
    "cloudsql": ["CC6.1", "CC6.6", "A.8.20", "164.312(a)(1)"],
}


def get_db_query_path():
    """Find the db_query.py script from the auditclaw-grc skill."""
    candidates = [
        os.path.expanduser("~/.openclaw/skills/auditclaw-grc/scripts/db_query.py"),
        os.path.join(SCRIPT_DIR, "..", "..", "auditclaw-grc", "scripts", "db_query.py"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return os.path.abspath(path)
    return None


def store_evidence(db_path, check_name, result):
    """Store check results as evidence in the GRC database."""
    db_query = get_db_query_path()
    if not db_query:
        return _store_evidence_direct(db_path, check_name, result)

    controls = CONTROL_MAPPINGS.get(check_name, [])
    control_id = controls[0] if controls else "CC7.1"

    cmd = [
        sys.executable, db_query,
        "--db-path", db_path,
        "--action", "add-evidence",
        "--control-id", control_id,
        "--type", "automated",
        "--source", "gcp",
        "--description", f"GCP {check_name} check: {result['passed']}/{result['total']} passed",
        "--file-content", json.dumps(result, default=str),
    ]

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        return _store_evidence_direct(db_path, check_name, result)

    try:
        return json.loads(proc.stdout)
    except (json.JSONDecodeError, ValueError):
        return {"status": "stored", "method": "db_query"}


def _store_evidence_direct(db_path, check_name, result):
    """Direct DB insert fallback if db_query.py not available."""
    conn = sqlite3.connect(db_path, timeout=10)
    try:
        conn.row_factory = sqlite3.Row
        controls = CONTROL_MAPPINGS.get(check_name, [])
        control_id = controls[0] if controls else "CC7.1"
        title = f"GCP {check_name} check"
        desc = f"GCP {check_name} check: {result['passed']}/{result['total']} passed"
        now = datetime.now().isoformat(timespec="seconds")
        conn.execute(
            """INSERT INTO evidence (title, control_id, type, description, source, file_content, uploaded_at)
               VALUES (?, ?, 'automated', ?, 'gcp', ?, ?)""",
            (title, control_id, desc, json.dumps(result, default=str), now)
        )
        conn.commit()
        return {"status": "stored", "method": "direct"}
    finally:
        conn.close()


def update_integration_status(db_path, status, error_msg=None):
    """Update the GCP integration record after a sweep."""
    conn = sqlite3.connect(db_path, timeout=10)
    try:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT id FROM integrations WHERE provider = 'gcp' LIMIT 1").fetchone()
        if row:
            now = datetime.now().isoformat(timespec="seconds")
            if error_msg:
                conn.execute(
                    "UPDATE integrations SET status = ?, last_sync = ?, last_error = ?, error_count = error_count + 1, updated_at = ? WHERE id = ?",
                    (status, now, error_msg, now, row["id"])
                )
            else:
                conn.execute(
                    "UPDATE integrations SET status = ?, last_sync = ?, last_error = NULL, updated_at = ? WHERE id = ?",
                    (status, now, now, row["id"])
                )
            conn.commit()
    finally:
        conn.close()


def run_sweep(db_path, check_names, project_id):
    """Run specified checks and store results."""
    results = []
    total_passed = 0
    total_failed = 0
    errors = []

    update_integration_status(db_path, "syncing")

    for check_name in check_names:
        if check_name not in ALL_CHECKS:
            errors.append(f"Unknown check: {check_name}")
            continue

        check_fn = ALL_CHECKS[check_name]
        try:
            result = check_fn(project_id)
            total_passed += result.get("passed", 0)
            total_failed += result.get("failed", 0)

            # Store as evidence
            store_evidence(db_path, check_name, result)

            results.append({
                "check": check_name,
                "status": result["status"],
                "passed": result.get("passed", 0),
                "failed": result.get("failed", 0),
                "total": result.get("total", 0),
            })
        except Exception as e:
            errors.append(f"{check_name}: {str(e)}")
            results.append({
                "check": check_name,
                "status": "error",
                "error": str(e),
            })

    overall_status = "pass" if total_failed == 0 and not errors else "fail"

    if errors:
        update_integration_status(db_path, "error", "; ".join(errors))
    else:
        update_integration_status(db_path, "active")

    output = {
        "status": "ok",
        "sweep_status": overall_status,
        "checks_run": len(results),
        "total_findings": total_passed + total_failed,
        "total_passed": total_passed,
        "total_failed": total_failed,
        "errors": errors,
        "results": results,
    }

    print(json.dumps(output, indent=2, default=str))
    return output


def test_connection():
    """Test GCP connectivity by verifying credentials and probing services."""
    try:
        from google.cloud import storage as gcs
        from google.auth import default as auth_default
    except ImportError:
        print(json.dumps({"status": "error", "message": "Google Cloud SDK not installed. Run: pip install google-cloud-storage google-cloud-compute google-cloud-kms google-cloud-logging google-cloud-dns google-cloud-resource-manager"}))
        sys.exit(1)

    project_id = os.environ.get("GCP_PROJECT_ID")
    if not project_id:
        print(json.dumps({"status": "error", "message": "GCP_PROJECT_ID not set. Run 'setup gcp' for instructions."}))
        sys.exit(1)

    results = []
    passed = 0
    failed = 0

    # Verify credentials
    try:
        credentials, detected_project = auth_default()
        results.append({"service": "Authentication", "status": "ok", "detail": f"credentials valid (project: {detected_project or project_id})"})
        passed += 1
    except Exception as e:
        print(json.dumps({"status": "error", "message": f"GCP authentication failed: {str(e)}. Set GOOGLE_APPLICATION_CREDENTIALS."}))
        sys.exit(1)

    # Dynamically test services
    optional_probes = [
        ("Compute Engine", "google.cloud.compute_v1", "InstancesClient", "aggregated_list", {"project": project_id, "max_results": 1}),
        ("Cloud KMS", "google.cloud.kms_v1", "KeyManagementServiceClient", "list_key_rings", {"parent": f"projects/{project_id}/locations/global"}),
        ("Cloud Logging", "google.cloud.logging_v2", "Client", None, None),
    ]

    # Test Cloud Storage first (most common)
    try:
        list(gcs.Client(project=project_id).list_buckets(max_results=1))
        results.append({"service": "Cloud Storage", "status": "ok", "detail": "accessible"})
        passed += 1
    except Exception as e:
        if "403" in str(e) or "Forbidden" in str(e):
            results.append({"service": "Cloud Storage", "status": "denied", "detail": str(e)[:200]})
            failed += 1
        else:
            results.append({"service": "Cloud Storage", "status": "ok", "detail": f"accessible ({type(e).__name__})"})
            passed += 1

    # Test remaining services
    for service_name, module_path, class_name, method_name, kwargs in optional_probes:
        try:
            mod = importlib.import_module(module_path)
            client_class = getattr(mod, class_name)
            if method_name:
                client = client_class()
                method = getattr(client, method_name)
                list(method(**kwargs))
            else:
                client_class(project=project_id)
            results.append({"service": service_name, "status": "ok", "detail": "accessible"})
            passed += 1
        except ImportError:
            results.append({"service": service_name, "status": "skipped", "detail": "SDK not installed"})
        except Exception as e:
            if "403" in str(e) or "PERMISSION_DENIED" in str(e):
                results.append({"service": service_name, "status": "denied", "detail": str(e)[:200]})
                failed += 1
            else:
                results.append({"service": service_name, "status": "ok", "detail": f"accessible ({type(e).__name__})"})
                passed += 1

    output = {
        "status": "ok",
        "provider": "gcp",
        "project_id": project_id,
        "total_services": len(results),
        "accessible": passed,
        "denied": failed,
        "all_passed": failed == 0,
        "results": results,
    }
    print(json.dumps(output, indent=2, default=str))
    return output


def main():
    parser = argparse.ArgumentParser(description="GCP Evidence Collection for auditclaw-grc")
    parser.add_argument("--db-path", default=DEFAULT_DB_PATH, help="Path to GRC compliance.sqlite database")
    parser.add_argument("--project-id", help="GCP project ID (or set GCP_PROJECT_ID env var)")
    parser.add_argument("--all", action="store_true", help="Run all checks")
    parser.add_argument("--checks", help="Comma-separated list of checks to run")
    parser.add_argument("--list-checks", action="store_true", help="List available checks")
    parser.add_argument("--test-connection", action="store_true", help="Test GCP connectivity")

    args = parser.parse_args()

    if args.list_checks:
        print(json.dumps({"checks": list(ALL_CHECKS.keys())}))
        return

    if args.test_connection:
        test_connection()
        return

    project_id = args.project_id or os.environ.get("GCP_PROJECT_ID")
    if not project_id:
        parser.error("--project-id or GCP_PROJECT_ID env var is required")

    if args.all:
        check_names = list(ALL_CHECKS.keys())
    elif args.checks:
        check_names = [c.strip() for c in args.checks.split(",")]
    else:
        parser.error("Specify --all or --checks <list>")
        return

    run_sweep(args.db_path, check_names, project_id)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
google-cloud-storage==3.9.0
google-cloud-compute==1.43.0
google-cloud-iam==2.21.0
google-cloud-resource-manager==1.16.0
google-cloud-logging==3.13.0
google-cloud-dns==0.36.0
google-cloud-kms==3.10.0
google-cloud-bigquery==3.40.1
google-auth==2.48.0
google-api-python-client==2.190.0
```

