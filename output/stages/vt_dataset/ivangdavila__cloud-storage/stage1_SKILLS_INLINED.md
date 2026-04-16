---
name: Cloud Storage
slug: cloud-storage
version: 1.0.1
description: Manage files across cloud providers with authentication, cost awareness, and multi-provider operations.
changelog: Added When to Use section for consistency
metadata: {"clawdbot":{"emoji":"☁️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to upload, download, sync, or manage files across cloud storage providers. Agent handles multi-provider operations with cost awareness.

## Quick Reference

| Topic | File |
|-------|------|
| Provider-specific patterns | `providers.md` |
| Authentication setup | `auth.md` |
| Cost calculation | `costs.md` |

## Scope

This skill covers operational cloud storage tasks across providers:
- S3, GCS, Azure Blob, Backblaze B2, Cloudflare R2
- Google Drive, Dropbox, OneDrive, iCloud

For storage architecture decisions, see `storage` skill.
For S3-specific deep patterns, see `s3` skill.

## Critical Rules

1. **Verify operations completed** — API 200 ≠ success; check file exists with correct size/checksum
2. **Calculate ALL costs before large transfers** — egress fees often exceed storage costs; check `costs.md`
3. **Never delete without backup verification** — confirm backup exists AND is restorable before removing source
4. **Handle partial failures** — long operations fail mid-way; implement checkpoints and resume logic
5. **Rate limits vary wildly** — Google 750GB/day upload, Dropbox batch limits, S3 3500 PUT/s per prefix

## Authentication Traps

- **OAuth tokens expire** — refresh before long operations, not during
- **Service account ≠ user account** — different quotas, permissions, audit trails
- **Wrong region/endpoint** — S3 bucket in `eu-west-1` won't work with `s3.amazonaws.com`
- **MFA required** — some operations need session tokens, plan for interactive auth

## Multi-Provider Gotchas

| Concept | Translates differently |
|---------|----------------------|
| Shared folder | Drive "Shared with me" ≠ Dropbox "Team Folders" ≠ OneDrive "SharePoint" |
| File ID | Drive uses IDs; Dropbox uses paths; S3 uses keys |
| Versioning | S3 explicit enable; Drive automatic; Dropbox 180 days |
| Permissions | S3 ACLs + policies; Drive roles; Dropbox link-based |

## Before Any Bulk Operation

- [ ] Estimated time calculated (size ÷ bandwidth)
- [ ] Rate limits checked for both source AND destination
- [ ] Cost estimate including egress + API calls
- [ ] Checkpoint/resume strategy for failures
- [ ] Verification method defined (checksum, count, spot-check)

## [Additional Markdown]

### auth.md

# Authentication Setup

## Service Accounts vs User Accounts

| Aspect | Service Account | User Account |
|--------|-----------------|--------------|
| Best for | Automated operations, servers | Interactive, per-user access |
| Quotas | Usually higher | Per-user limits |
| MFA | Not applicable | May be required |
| Audit | Clear service identity | Mixed with user activity |

**Rule:** Use service accounts for automation; user accounts for interactive tools.

---

## AWS Authentication

```bash
# Environment variables (session)
export AWS_ACCESS_KEY_ID=AKIA...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=us-east-1

# Named profiles (~/.aws/credentials)
[profile-name]
aws_access_key_id = AKIA...
aws_secret_access_key = ...
region = us-east-1

# IAM roles (recommended for EC2/Lambda)
# Automatic via instance metadata
```

**Traps:**
- Access keys rotate; automate rotation
- Root account keys = security incident
- Region mismatch = "bucket not found" errors

---

## Google Cloud Authentication

```bash
# Service account (recommended)
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json

# User account (interactive)
gcloud auth login
gcloud auth application-default login

# Impersonation (for local dev with SA permissions)
gcloud auth application-default login --impersonate-service-account=SA@PROJECT.iam.gserviceaccount.com
```

**Traps:**
- OAuth tokens expire in 1 hour
- Service account keys are security-sensitive; prefer Workload Identity
- `application-default` vs `gcloud auth` are different credential chains

---

## Azure Authentication

```bash
# Service Principal
export AZURE_CLIENT_ID=...
export AZURE_TENANT_ID=...
export AZURE_CLIENT_SECRET=...

# CLI login
az login
az account set --subscription NAME

# Managed Identity (Azure VMs)
# Automatic via IMDS
```

**Traps:**
- Tenant vs subscription confusion
- SAS tokens leak easily; use short expiration
- RBAC propagation takes minutes

---

## OAuth for Consumer Services

### Google Drive / Dropbox / OneDrive

1. **Create OAuth app** in provider console
2. **Request minimal scopes** — `drive.file` not `drive` for Google
3. **Store refresh tokens** — access tokens expire quickly
4. **Handle token refresh** before long operations

**Traps:**
- Refresh tokens can be revoked by user
- Scopes determine what operations work
- Rate limits often per-user, not per-app

### costs.md

# Cost Calculation

## The Three Cost Categories

| Category | What it includes | Often overlooked |
|----------|-----------------|------------------|
| Storage | GB/month stored | Minimum storage duration (Glacier = 90 days) |
| Operations | PUT, GET, LIST requests | LIST is expensive at scale |
| Transfer | Egress bandwidth | Usually the biggest surprise |

---

## Cost Comparison (approximate, verify current pricing)

| Provider | Storage/GB/mo | Egress/GB | PUT/10K | GET/10K |
|----------|--------------|-----------|---------|---------|
| S3 Standard | $0.023 | $0.09 | $0.05 | $0.004 |
| S3 Glacier | $0.004 | $0.09 + retrieval | $0.05 | varies |
| GCS Standard | $0.020 | $0.12 | $0.05 | $0.004 |
| Azure Hot | $0.018 | $0.087 | $0.05 | $0.004 |
| Backblaze B2 | $0.006 | $0.01 | free | free |
| Cloudflare R2 | $0.015 | **FREE** | $4.50/M | $0.36/M |

**Key insight:** R2 wins for serving public content; B2 wins for archival.

---

## Hidden Costs

### Minimum Storage Duration
- **S3 Glacier:** 90 days minimum; delete early = charged for 90 days anyway
- **S3 Deep Archive:** 180 days minimum
- **GCS Archive:** 365 days minimum

### Small File Overhead
- **B2:** Files <10KB charged as 10KB
- **Glacier:** Per-request overhead makes small files expensive

### API Call Costs at Scale
- **LIST operations:** $5/million objects listed
- **10M files to audit:** ~$50 just to list them
- **Use inventories** for large buckets (S3 Inventory = $0.0025/M objects)

### Cross-Region Egress
- Replicating between regions = egress fees both ways
- Same-region replication = no egress but still PUT costs

---

## Before Large Operations

### Migration Cost Estimate

```
Files: 100,000
Size: 500 GB
Source: S3 us-east-1
Destination: GCS europe-west1

Egress from S3: 500 GB × $0.09 = $45
PUT to GCS: 100,000 ÷ 10,000 × $0.05 = $0.50
Total: ~$46

Compare: Just keep in S3 = $0.023 × 500 = $11.50/month
Break-even: ~4 months
```

### Serving Cost Estimate

```
Monthly serves: 10M requests
Average file: 1 MB

Egress: 10 TB × $0.09 = $900 (S3)
Egress: 10 TB × $0.00 = $0 (R2)

R2 saves $900/month for high-traffic serving
```

---

## Cost Optimization Checklist

- [ ] Are cold files in cold storage tier?
- [ ] Are lifecycle rules moving/deleting unused files?
- [ ] Is egress the main cost? Consider CDN or R2
- [ ] Are you listing the same objects repeatedly? Cache or use inventories
- [ ] Multi-part uploads abandoned? Enable cleanup rules

### providers.md

# Provider-Specific Patterns

## Object Storage (S3-compatible)

### AWS S3
- **Presigned URLs** — v4 signatures required; include `Content-Type` for uploads
- **Eventual consistency** — `PUT` then immediate `GET` may 404; wait or use strong consistency regions
- **Lifecycle rules** — transition conflicts with delete; check rule order

### Google Cloud Storage
- **Signed URLs** — use `signBlob` IAM permission; service account required
- **Object holds** — legal hold blocks deletion even by owner
- **Composite objects** — max 32 components per compose operation

### Azure Blob
- **SAS tokens** — account-level vs container-level vs blob-level scope
- **Hot/Cool/Archive** — archive retrieval takes hours; plan ahead
- **Soft delete** — enabled by default on new accounts; check retention

### Backblaze B2
- **S3-compatible API** — most S3 tools work; use `s3.region.backblazeb2.com` endpoint
- **Application keys** — bucket-restricted keys for least privilege
- **Minimum file size** — small files charged as 10KB minimum

### Cloudflare R2
- **No egress fees** — major cost advantage for serving content
- **S3 compatibility** — most operations work; some advanced features missing
- **Workers integration** — can access R2 without egress via Workers

---

## Consumer/Prosumer Storage

### Google Drive
- **Shortcuts vs files** — shortcuts don't copy; operations on shortcuts affect original
- **Shared drives** — different ownership model; files owned by organization
- **API quotas** — 10 queries/second/user; batch requests help
- **Export formats** — Google Docs download as DOCX/PDF, not native format

### Dropbox
- **Team folders** — admin controls override user permissions
- **Paper docs** — separate from regular files; different API
- **Selective sync** — `.dropbox` files appear when excluded
- **2GB file limit** — API upload; desktop client handles larger via chunked

### OneDrive / SharePoint
- **Personal vs Business** — different APIs, quotas, features
- **Conflict handling** — renames to `file (1).txt` automatically
- **SharePoint libraries** — complex permission inheritance
- **Delta sync** — use delta API for efficient change detection

### iCloud
- **No public API** — use CloudKit for app data, not file access
- **Optimized storage** — files may be stubs; download before operations
- **Family sharing** — shared folder permissions are limited


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cloud-storage",
  "displayName": "Cloud Storage",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771412465611,
    "commit": "https://github.com/openclaw/skills/commit/c25d4850db7cd91401ebbc167cdd6f66289fddfb"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771183362567,
      "commit": "https://github.com/openclaw/skills/commit/6c5b18fdd20cb711f512f6b958eac19393933aae"
    }
  ]
}
```

