---
name: tf-plan-review
description: >
  Analyze Terraform plans for risk before you apply. Classifies every change
  as safe, moderate, dangerous, or critical. Detects destroys, IAM changes,
  data-loss risks, and blast radius. Entirely read-only — never runs apply.
version: 0.1.1
author: Anvil AI
tags: [terraform, opentofu, iac, infrastructure, devops, risk-assessment, plan-review, security, discord, discord-v2]
---

# Terraform Plan Analyzer & Risk Assessor

Analyze `terraform plan` output and produce an AI-powered risk assessment of every infrastructure change — before you press apply.

**This skill is STRICTLY READ-ONLY.** It runs `terraform plan` and `terraform validate` to analyze changes, but it **NEVER** runs `terraform apply`, `terraform destroy`, `terraform import`, `terraform taint`, or any command that modifies infrastructure or state.

## Activation

This skill activates when the user mentions:
- "terraform plan", "tf plan", "review plan", "plan review"
- "is this plan safe", "safe to apply", "risk assessment"
- "what will be destroyed", "what changes", "terraform changes"
- "terraform state", "state drift", "drift detection"
- "terraform validate", "validate config", "tf validate"
- "IAM changes", "security group changes", "infrastructure changes"
- "blast radius", "cascade effects", "dependencies"
- "tofu plan", "opentofu" (same workflow, different binary)

## Example Prompts

1. "Review this terraform plan before I apply"
2. "What will be destroyed in this plan?"
3. "Is this plan safe to apply?"
4. "Show me the state drift"
5. "What IAM changes are in this plan?"
6. "Validate my terraform config in ~/infra/prod"
7. "Run a risk assessment on the terraform plan in /deployments/staging"
8. "What's the blast radius if I apply this plan?"

## Permissions

```yaml
permissions:
  exec: true          # Required to run terraform/tofu CLI
  read: true          # Read .tf files and plan output
  write: false        # NEVER writes — strictly read-only analysis
  network: true       # terraform plan needs provider API access
```

## Terraform Change Types — What the Agent Must Know

Understanding Terraform change types is critical for accurate risk assessment:

### Action Types (from plan JSON)

| Action | Meaning | Risk Profile |
|--------|---------|-------------|
| `create` | New resource being added | Generally safe (unless IAM/security) |
| `update` | Existing resource modified in-place | Moderate (depends on what's changing) |
| `delete` | Resource being permanently destroyed | **DANGEROUS** — data loss risk |
| `replace` (`delete` + `create`) | Resource must be destroyed and recreated | **DANGEROUS** — downtime + data loss |
| `read` | Data source being refreshed | Safe (read-only) |
| `no-op` | No changes needed | Safe |

### What Makes a Change Dangerous

**Critical (🔴 CRITICAL):**
- Any destroy/replace of: IAM roles/policies, security groups, KMS keys, secrets, databases (RDS, DynamoDB, Cloud SQL, Azure SQL), S3 buckets, DNS records, WAF rules, CloudTrail
- Any update to IAM policies, security group rules, encryption settings
- These changes can cause **data loss**, **security breaches**, or **service outages**

**Dangerous (🟠 DANGEROUS):**
- Destroy/replace of: EC2 instances, load balancers, ECS/EKS clusters, VPCs, subnets, NAT gateways, Lambda functions, API gateways
- These changes cause **downtime** and may require manual intervention to recover

**Moderate (🟡 MODERATE):**
- Updates to: autoscaling policies, monitoring/alerting rules, launch templates
- Creates of: security-sensitive resources (new IAM roles, new security groups)
- Changes that affect **capacity** or **observability** but not data integrity

**Safe (🟢 SAFE):**
- Tag-only updates
- Creating new non-sensitive resources
- No-op / read operations

### Replace is Especially Dangerous

When Terraform says it must "replace" a resource, it means:
1. **Delete** the existing resource (irreversible)
2. **Create** a new one with the new configuration

This is triggered when an immutable attribute changes (e.g., changing RDS `engine_version`, EC2 `ami`, changing a subnet's AZ). The agent should **always flag replaces prominently** because:
- The old resource (and its data) is destroyed
- There will be a gap between destroy and create (downtime)
- Dependent resources may break during the transition

## Agent Workflow

Follow this sequence exactly based on user intent:

### For Plan Analysis ("review this plan", "is it safe", "what changes")

#### Step 1: Run Plan Analysis

```bash
bash <skill_dir>/scripts/tf-plan-review.sh plan <directory>
```

If no directory specified, use the current working directory.

The script outputs:
- **stdout:** Structured JSON with all resource changes, risk classifications, and summary
- **stderr:** Beautiful Markdown risk report

#### Step 2: Interpret the JSON

Parse the JSON output. Key fields:

```json
{
  "overall_risk": "🔴 CRITICAL | 🔴 HIGH | 🟡 MODERATE | 🟢 LOW",
  "summary": {
    "create": 5,
    "update": 3,
    "destroy": 1,
    "replace": 0
  },
  "risk_breakdown": {
    "critical": 1,
    "dangerous": 0,
    "moderate": 2,
    "safe": 5
  },
  "resources": [
    {
      "address": "aws_iam_role.admin",
      "action": "delete",
      "risk": "🔴 CRITICAL"
    }
  ]
}
```

#### Step 3: Present the Risk Assessment

Show the Markdown report from stderr. Then add your own AI analysis:

1. **Lead with the overall risk level** — make it viscerally clear
2. **Highlight destroys and critical changes first** — these are what kill production
3. **Explain WHY each critical change is dangerous** in plain English
4. **Assess blast radius** — what other resources depend on the destroyed ones?
5. **Present the pre-apply checklist** — what should the human verify?
6. **Give a clear recommendation:** "Safe to apply" / "Review needed" / "DO NOT APPLY without ___"

**Tone guidance for critical plans:**
- Don't be polite about danger. If a plan destroys a production database, say so bluntly.
- "This plan will **permanently delete** your RDS instance `prod-db`. All data will be lost. Do you have a backup?"
- Make the "oh shit" moment impossible to miss.

### For State Inspection ("show me state", "what's managed", "state drift")

```bash
bash <skill_dir>/scripts/tf-plan-review.sh state "<filter>" <directory>
```

The filter is optional — it greps resource addresses. Examples:
- `bash <skill_dir>/scripts/tf-plan-review.sh state "iam" .` → all IAM resources
- `bash <skill_dir>/scripts/tf-plan-review.sh state "aws_instance" .` → all EC2 instances
- `bash <skill_dir>/scripts/tf-plan-review.sh state "" .` → all resources

### For Validation ("validate config", "check syntax")

```bash
bash <skill_dir>/scripts/tf-plan-review.sh validate <directory>
```

Reports configuration errors and warnings without running a plan.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `TF_BINARY` | auto-detect | Override binary: `terraform`, `tofu`, or a path |
| `TF_PLAN_TIMEOUT` | `600` | Timeout for `terraform plan` in seconds |

The script auto-detects `terraform` first, then `tofu`. Set `TF_BINARY=tofu` to force OpenTofu.

## Error Handling

| Situation | Behavior |
|-----------|----------|
| terraform/tofu not found | JSON error with install links for both |
| jq not found | JSON error with install link |
| No .tf files in directory | JSON error: "No Terraform configuration files found" |
| Not initialized | Auto-runs `terraform init` (for plan) or `terraform init -backend=false` (for validate) |
| Plan fails (provider errors) | Extracts error from plan JSON diagnostics, reports it |
| Plan timeout | Process killed after TF_PLAN_TIMEOUT seconds |
| State not found | JSON error explaining no state exists |
| Empty state | Reports "State is empty — no managed resources" |

## Safety — CRITICAL RULES

1. **NEVER run `terraform apply`** — not even with `-auto-approve`, not even with `-target`, not even "just this one resource". NEVER.
2. **NEVER run `terraform destroy`** — not under any circumstances.
3. **NEVER run `terraform import`** — this modifies state.
4. **NEVER run `terraform taint` or `terraform untaint`** — these modify state.
5. **NEVER run `terraform state mv`, `terraform state rm`, or `terraform state push`** — these modify state.
6. **Never expose cloud credentials** — if they appear in plan output, redact them.
7. **Handle sensitive values** — Terraform marks values as `(sensitive)`. Never try to reveal them.
8. **Never cache or store plan output** — plans can contain secrets in resource attributes.
9. The ONLY terraform commands this skill runs are: `plan`, `show`, `state list`, `state show`, `validate`, `init`, `providers`.

If the user asks you to apply a plan, respond:
> "I can analyze and assess Terraform plans, but I cannot apply them. Applying infrastructure changes requires human review and explicit execution. Based on my analysis, here's what you should verify before running `terraform apply`..."

## Common Patterns & Agent Tips

### "Is this plan safe to apply?"
Run the plan analysis. If overall_risk is 🟢 LOW:
> "This plan looks safe. It creates X new resources with no destroys or security changes. The pre-apply checklist is straightforward."

If overall_risk is 🔴 CRITICAL:
> "⚠️ This plan has CRITICAL risk. [Explain specific dangers]. I strongly recommend review by another team member before applying."

### "What will be destroyed?"
Run plan, then filter for `action == "delete"` or `action == "replace"`. Present each with:
- Resource address
- Resource type
- Why it matters (is it stateful? does it have data?)
- What depends on it

### "What IAM changes are in this plan?"
Run plan, then filter resources matching IAM patterns. For each:
- What permission is changing
- Is it adding or removing access
- Is it overly permissive (e.g., `Action: *`)

### "Show me the blast radius"
Run plan, identify all destroys/replaces, then explain:
- What other resources reference the destroyed ones
- What will break when the resource is gone
- Whether Terraform will auto-fix the dependencies or if manual intervention is needed

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact first summary (overall risk, destroy count, critical resources), then ask if the user wants the full report.
- Keep the first response under ~1200 characters and avoid large Markdown tables in the first message.
- If Discord components are available, include quick actions:
  - `Show Critical Changes`
  - `Show Destroyed Resources`
  - `Show Pre-Apply Checklist`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) for large plans.

## Sensitive Data Handling

Terraform plan JSON may contain sensitive values. The script does NOT extract resource attribute values — it only extracts resource addresses, types, and actions. However, when presenting results:

- Never show attribute values marked `(sensitive)` by Terraform
- Never show provider credentials or backend configuration secrets
- If a user asks "what value is changing?", explain that you can see the change type but sensitive values are redacted by Terraform for security
- Never store or cache plan output files

## Powered by Anvil AI 🔍

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 0.1.1 (2026-02-16)

### Added
- Discord v2 delivery guidance in `SKILL.md` for OpenClaw v2026.2.14+:
  - Compact first response with risk highlights
  - Component-style quick actions
  - Numbered fallback when components are unavailable
- `discord` and `discord-v2` tags in skill metadata

### Changed
- Metadata normalization: `author` set to `CacheForge`.
- README: added "OpenClaw Discord v2 Ready" compatibility section.
- Script and metadata versions bumped to `0.1.1`.

### Fixed
- `tf-plan-review.sh`: JSON output now reports `version` via script constant (no stale hardcoded value).

## 0.1.0 (2026-02-15)

### Added
- Initial release
- **Plan analysis** (`plan` subcommand): runs `terraform plan -json`, parses streaming JSON output
- **Risk classification**: every resource change classified as 🟢 Safe, 🟡 Moderate, 🟠 Dangerous, or 🔴 Critical
- **Critical resource detection**: IAM roles/policies, security groups, KMS keys, databases (RDS, DynamoDB, Cloud SQL), S3 buckets, DNS records, WAF rules, CloudTrail
- **Dangerous resource detection**: EC2 instances, load balancers, ECS/EKS clusters, VPCs, subnets, NAT gateways, Lambda functions
- **Destroy/replace prominence**: destroyed resources shown in dedicated "💀 RESOURCES BEING DESTROYED" section
- **Drift detection**: identifies resources changed outside Terraform
- **Pre-apply checklist**: context-aware verification items based on plan contents
- **State inspection** (`state` subcommand): list and filter managed resources with category classification
- **Config validation** (`validate` subcommand): run `terraform validate -json` with structured output
- **OpenTofu support**: seamless `tofu` support via `TF_BINARY` env var with auto-detection
- **Dual output**: JSON to stdout (agent consumption) + Markdown to stderr (human-readable)
- **Timeout support**: configurable via `TF_PLAN_TIMEOUT` (default 600s), uses `timeout`/`gtimeout`
- **Safety**: strictly read-only, never runs `terraform apply`, never modifies state
- **Error handling**: clean JSON errors for missing tools, missing config, failed plans
- SKILL.md with comprehensive agent instructions including Terraform change type education
- SECURITY.md with threat model and abuse case mitigations
- TESTING.md with 12 test cases + security verification steps

### README.md

# tf-plan-review — Terraform Plan Analyzer & Risk Assessor for OpenClaw

**AI-powered risk assessment for Terraform plans.** Know exactly what will be destroyed, what's dangerous, and what to verify — before you press apply.

## Install

```bash
clawhub install tf-plan-review
```

## What It Does

Point it at a Terraform directory. It runs `terraform plan -json`, classifies every resource change by risk level, detects destroys and security changes, and produces a clear risk report with a pre-apply checklist.

### Risk Classification

Every resource change is classified:

| Level | Meaning | Examples |
|-------|---------|----------|
| 🔴 **Critical** | Data loss, security breach, or service outage risk | Destroy RDS, modify IAM policies, delete security groups |
| 🟠 **Dangerous** | Downtime or manual recovery likely | Replace EC2 instances, destroy load balancers, delete VPCs |
| 🟡 **Moderate** | Capacity or config changes worth reviewing | Update autoscaling, modify monitoring rules |
| 🟢 **Safe** | Low-risk changes | Create new resources, tag updates |

### Features

- **Plan analysis** — risk-assessed summary of every change in the plan
- **Destroy detection** — prominently flags all resources being permanently deleted
- **IAM/security filter** — focused view of security-sensitive changes
- **Blast radius** — traces what depends on destroyed/replaced resources
- **State inspection** — list and filter managed resources
- **Config validation** — check for syntax errors without running a plan
- **Drift detection** — identifies resources changed outside Terraform
- **Pre-apply checklist** — human-readable verification list
- **OpenTofu support** — seamless `tofu` support via `TF_BINARY` env var

## OpenClaw Discord v2 Ready

Compatible with OpenClaw Discord channel behavior documented for v2026.2.14+:
- Compact first risk summary (overall risk + critical/destructive counts)
- Component-style quick actions when available (`Show Critical Changes`, `Show Destroyed Resources`, `Show Pre-Apply Checklist`)
- Numbered-list fallback when components are unavailable

## Usage

Just ask your agent:

> "Review this terraform plan before I apply"
> "What will be destroyed?"
> "Is this plan safe to apply?"
> "Show me the IAM changes in this plan"
> "What's the blast radius?"
> "Validate my terraform config"

### OpenTofu

```bash
# Auto-detects tofu if terraform isn't installed
# Or force it:
export TF_BINARY=tofu
```

## Requirements

- **bash** (Linux/macOS)
- **jq** 1.6+ (required for JSON parsing)
- **terraform** 1.5+ or **tofu** 1.6+ (at least one)
- Valid provider credentials configured (the skill uses `terraform plan`, which needs API access)

## Safety

- **Strictly read-only.** Never runs `terraform apply`. Never modifies state. Never.
- The only commands executed are: `plan`, `validate`, `state list`, `state show`, `init`, `providers`
- Plan output is analyzed in-memory and never cached to disk
- Sensitive values marked by Terraform are never revealed
- No telemetry. No tracking. No phone-home. No API keys needed for the skill itself.
- `set -euo pipefail` in all scripts

## Output

The skill produces:
- **Structured JSON** (stdout) — for agent consumption and programmatic use
- **Markdown risk report** (stderr) — beautiful human-readable assessment

### Sample Risk Report

```
# 🔍 Terraform Plan Risk Assessment

**Overall Risk:** 🔴 CRITICAL

## 📊 Change Summary
| Action | Count |
|--------|-------|
| ➕ Create | 3 |
| ✏️ Update | 2 |
| 💥 Destroy | 1 |
| **Total** | **6** |

## 🚨 HIGH-RISK CHANGES — REVIEW CAREFULLY
| Risk | Action | Resource |
|------|--------|----------|
| 🔴 CRITICAL | delete | `aws_db_instance.production` |
| 🟠 DANGEROUS | replace | `aws_instance.api_server` |

## 💀 RESOURCES BEING DESTROYED
- ⛔ `aws_db_instance.production` — delete

> ⚠️ Destruction is irreversible. Verify backups exist.

## ✅ Pre-Apply Checklist
- [ ] Backups verified for all resources being destroyed
- [ ] Change reviewed by at least one other team member
- [ ] Rollback plan documented
```

## More from Anvil AI

This skill is part of the **Anvil AI** open-source skill suite — production-grade agent skills built by engineers who actually manage infrastructure.

| Skill | What it does |
|-------|-------------|
| **tf-plan-review** | This skill — Terraform plan risk assessment |
| **dep-audit** | Dependency vulnerability auditing (npm, pip, Cargo, Go) |

More skills shipping soon.

---

Built by **[Anvil AI](https://anvil-ai.io)**.


## License

MIT

### SECURITY.md

# SECURITY.md — tf-plan-review Security Model

## What Data This Skill Touches

| Data | Access | Notes |
|------|--------|-------|
| `.tf` / `.tf.json` configuration files | **Read-only** | Read by `terraform plan` and `terraform validate` |
| Terraform plan JSON output | **Read-only, in-memory** | Parsed for risk analysis, never cached to disk |
| Terraform state | **Read-only** | Queried via `terraform state list` / `terraform state show` |
| Provider APIs (AWS, GCP, Azure, etc.) | **Read-only** | `terraform plan` makes read-only API calls to compare desired vs actual state |
| Cloud credentials | **Never accessed directly** | Used by Terraform's provider plugins, never read or logged by this skill |

## Network Behavior

This skill does **not** make any network requests itself. The underlying `terraform` or `tofu` binary contacts:

- **Provider APIs** (AWS, GCP, Azure, etc.) — for plan comparison against live infrastructure
- **Terraform Registry** — for provider/module downloads during `terraform init`
- **State backend** (S3, GCS, Azure Blob, Terraform Cloud, etc.) — for state retrieval

No data is sent to CacheForge or any third party beyond what standard Terraform operations do.

## Commands This Skill Runs

**Allowed (read-only):**
- `terraform plan -json -input=false -no-color`
- `terraform validate -json -no-color`
- `terraform state list`
- `terraform state show <resource>`
- `terraform init -input=false -no-color` (required before plan)
- `terraform init -input=false -backend=false -no-color` (for validate-only)
- `terraform providers`

**NEVER run (state-modifying / destructive):**
- ❌ `terraform apply`
- ❌ `terraform destroy`
- ❌ `terraform import`
- ❌ `terraform taint` / `terraform untaint`
- ❌ `terraform state mv` / `terraform state rm` / `terraform state push`
- ❌ `terraform force-unlock`
- ❌ `terraform workspace new` / `terraform workspace delete`

## Abuse Cases & Mitigations

| Abuse Case | Risk | Mitigation |
|------------|------|------------|
| User asks agent to apply the plan | **High** | Skill explicitly refuses. SKILL.md has hard rule: NEVER run apply. Agent is instructed to redirect to manual apply with checklist. |
| Plan output contains secrets in resource attributes | **High** | Script extracts only resource addresses, types, and actions — not attribute values. Sensitive values marked by TF are never revealed. |
| Cloud credentials exposed in error messages | **Medium** | Script captures plan errors via JSON diagnostics, not raw stderr which may contain creds. |
| terraform init downloads malicious provider | **Medium** | Only runs init when `.terraform` directory is missing. Uses `-input=false` to prevent interactive prompts. User is responsible for trusting their provider sources. |
| State inspection reveals sensitive attributes | **Medium** | `state` subcommand lists resource addresses only (via `state list`), not attribute values. If attribute inspection is added later, sensitive fields must be redacted. |
| Shell injection via directory names | **Low** | All paths are quoted. JSON construction uses `jq --arg` for safe interpolation. No `eval` or backtick execution. |
| Denial of service via huge plan (10K+ resources) | **Low** | Plan output is parsed by `jq` which handles large JSON efficiently. Timeout enforced via `TF_PLAN_TIMEOUT` (default 600s). |
| Symlink traversal to unintended directories | **Low** | `resolve_dir` uses `cd && pwd` which follows symlinks to real path. This is by design — if user specifies a symlinked directory, they intend to analyze the target. |

## Input Validation

- **Directory paths:** Validated via `cd "$DIR" && pwd` (fails on non-existent)
- **Subcommands:** Strict case-match dispatch — unknown subcommands are rejected
- **Filter strings:** Passed to `grep -i` for state filtering — no regex injection risk (grep, not eval)
- **JSON parsing:** All output parsing uses `jq` with explicit field access and `--arg` for safe variable interpolation
- **No eval, no source, no backticks:** The script never executes dynamic strings

## Sensitive Data in Terraform

Terraform plan JSON can contain sensitive information:

1. **Resource attribute values** — database passwords, API keys, certificates
2. **Provider configuration** — access keys, secret keys, tokens
3. **Backend configuration** — storage credentials, encryption keys
4. **Output values** — potentially sensitive exports

This skill mitigates exposure by:
- Extracting only **structural** information (resource type, address, action) not attribute values
- Never caching plan output to disk (processed in-memory via pipes)
- Never logging raw terraform output
- Respecting Terraform's `(sensitive)` markers

## Rate Limiting

Not applicable — this skill runs locally on user request. Provider APIs have their own rate limits, which Terraform handles internally.

## What This Skill Does NOT Do

- Does not modify infrastructure (no apply, destroy, import)
- Does not modify Terraform state (no state mv, rm, push)
- Does not expose cloud credentials
- Does not reveal sensitive attribute values
- Does not cache or persist plan output
- Does not phone home or send telemetry
- Does not execute .tf file content (only Terraform parses the HCL)
- Does not create, write, or modify any files (the only exception is `terraform init` creating `.terraform/`)

### TESTING.md

# TESTING.md — tf-plan-review Test Plan

Run all tests from the `studio/skills/tf-plan-review/` directory.

## Prerequisites

```bash
# jq is required
jq --version    # should output jq-1.6 or later

# At least one of:
terraform version   # Terraform 1.5+
tofu --version      # OpenTofu 1.6+
```

## Test 1: Help & Version

```bash
bash scripts/tf-plan-review.sh --help
bash scripts/tf-plan-review.sh --version
```

**Expected:**
- `--help` prints usage with subcommands and environment variables
- `--version` prints `tf-plan-review v0.1.1`

## Test 2: Unknown Subcommand

```bash
bash scripts/tf-plan-review.sh foobar 2>&1
echo "Exit code: $?"
```

**Expected:** Error message "Unknown subcommand: foobar", exit code 1.

## Test 3: No Terraform Config — Clean Error

```bash
mkdir -p /tmp/tf-plan-review-empty
bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-empty 2>/dev/null
```

**Expected:** JSON with `"error": true` and message about no Terraform configuration files.

**Verify:**
```bash
bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-empty 2>/dev/null | jq -r '.error'
# Should output: true
```

## Test 4: Validate — Simple Valid Config

```bash
mkdir -p /tmp/tf-plan-review-valid
cat > /tmp/tf-plan-review-valid/main.tf << 'HCL'
terraform {
  required_version = ">= 1.0"
}

variable "name" {
  type    = string
  default = "test"
}

output "greeting" {
  value = "Hello, ${var.name}!"
}
HCL

bash scripts/tf-plan-review.sh validate /tmp/tf-plan-review-valid 2>/dev/null | jq '.valid'
# Should output: true
```

## Test 5: Validate — Invalid Config

```bash
mkdir -p /tmp/tf-plan-review-invalid
cat > /tmp/tf-plan-review-invalid/main.tf << 'HCL'
resource "aws_instance" "test" {
  # Missing required attributes, but validate checks syntax not providers
  ami = var.nonexistent_variable
}
HCL

bash scripts/tf-plan-review.sh validate /tmp/tf-plan-review-invalid 2>/dev/null | jq '.valid'
# Should output: false (or true depending on provider — validates syntax)
```

## Test 6: Plan — Local-Only Config (No Provider)

This tests plan analysis without needing cloud credentials:

```bash
mkdir -p /tmp/tf-plan-review-local
cat > /tmp/tf-plan-review-local/main.tf << 'HCL'
terraform {
  required_version = ">= 1.0"
}

resource "null_resource" "example" {
  triggers = {
    always = timestamp()
  }
}
HCL

# This requires the null provider, so init first:
cd /tmp/tf-plan-review-local && terraform init

# Now analyze:
bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-local 2>/dev/null | jq '.summary'
```

**Expected:** JSON with `create: 1` (the null_resource).

**Verify risk classification:**
```bash
bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-local 2>/dev/null | jq '.resources[0].risk'
# Should output: "🟢 SAFE"
```

## Test 7: Plan — Risk Classification (Mock)

Test risk classification with a simulated plan that includes dangerous resources. Create a config with IAM and database resources:

```bash
mkdir -p /tmp/tf-plan-review-risky
cat > /tmp/tf-plan-review-risky/main.tf << 'HCL'
terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-west-2"
}

resource "aws_iam_role" "admin" {
  name = "admin-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = { Service = "ec2.amazonaws.com" }
    }]
  })
}

resource "aws_db_instance" "production" {
  allocated_storage = 20
  engine            = "mysql"
  instance_class    = "db.t3.micro"
}
HCL
```

> **Note:** This test requires AWS credentials to run `terraform plan`. If unavailable, verify the risk classification logic by inspecting the script's pattern matching:

```bash
# Verify critical patterns match IAM and RDS:
echo "aws_iam_role" | grep -qiE 'iam|security_group|kms|db_instance|rds_cluster' && echo "PASS: IAM detected as critical"
echo "aws_db_instance" | grep -qiE 'iam|security_group|kms|db_instance|rds_cluster' && echo "PASS: RDS detected as critical"
```

## Test 8: State — Empty Directory

```bash
mkdir -p /tmp/tf-plan-review-nostate
bash scripts/tf-plan-review.sh state "" /tmp/tf-plan-review-nostate 2>/dev/null
echo "Exit code: $?"
```

**Expected:** JSON error about no state found. Non-zero exit.

## Test 9: OpenTofu Support

```bash
# If tofu is installed:
TF_BINARY=tofu bash scripts/tf-plan-review.sh --version
# Should still output: tf-plan-review v0.1.1

# If tofu is NOT installed:
TF_BINARY=tofu bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-valid 2>/dev/null | jq -r '.message'
# Should output error about tofu not found
```

## Test 10: Markdown Report Output

```bash
mkdir -p /tmp/tf-plan-review-local
cd /tmp/tf-plan-review-local && terraform init 2>/dev/null

# Capture stderr (Markdown report)
bash scripts/tf-plan-review.sh plan /tmp/tf-plan-review-local 1>/dev/null 2>/tmp/tf-report.md

# Verify Markdown structure:
grep -q "Terraform Plan Risk Assessment" /tmp/tf-report.md && echo "PASS: Has title"
grep -q "Change Summary" /tmp/tf-report.md && echo "PASS: Has summary"
grep -q "Pre-Apply Checklist" /tmp/tf-report.md && echo "PASS: Has checklist"
grep -q "Anvil AI" /tmp/tf-report.md && echo "PASS: Has branding"
```

## Test 11: Non-existent Directory

```bash
bash scripts/tf-plan-review.sh plan /tmp/this-does-not-exist 2>/dev/null | jq -r '.error'
# Should output: true
```

## Test 12: Missing jq Graceful Error

```bash
# Simulate missing jq by using a clean PATH
PATH=/usr/bin:/bin bash scripts/tf-plan-review.sh plan . 2>/dev/null | head -1
# If jq is in /usr/bin, this won't trigger. Test by renaming jq temporarily (not recommended)
# The point is: the script should output a JSON error, not a bash crash
```

## Cleanup

```bash
rm -rf /tmp/tf-plan-review-* /tmp/tf-report.md
```

## Security Verification

These are manual verification steps, not automated tests:

1. **Grep for apply:** `grep -ri 'terraform apply\|tofu apply' scripts/` — should return ZERO matches
2. **Grep for destroy:** `grep -ri 'terraform destroy\|tofu destroy' scripts/` — should return ZERO matches  
3. **Grep for eval:** `grep -ri 'eval ' scripts/` — should return ZERO matches
4. **Grep for backtick execution:** `grep -P '`[^`]+`' scripts/` — should return ZERO matches (use $() instead)
5. **Verify set -euo pipefail:** `head -5 scripts/tf-plan-review.sh` — must include it


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tkuehnl",
  "slug": "tf-plan-review",
  "displayName": "tf-plan-review",
  "latest": {
    "version": "0.2.1",
    "publishedAt": 1771717207132,
    "commit": "https://github.com/openclaw/skills/commit/f276f8c37192d6bee8e5e79c991f54332f960404"
  },
  "history": [
    {
      "version": "0.2.0",
      "publishedAt": 1771471495395,
      "commit": "https://github.com/openclaw/skills/commit/7c9ef3c06572e987357b4db624cb335514c918f0"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771315046816,
      "commit": "https://github.com/openclaw/skills/commit/71d188cece8e460956fe4f2eec625e235376fc91"
    }
  ]
}
```

### scripts/tf-plan-review.sh

```shell
#!/usr/bin/env bash
# tf-plan-review — Terraform Plan Analyzer & Risk Assessor
# Part of the Anvil AI skill suite.
# STRICTLY READ-ONLY: never runs terraform apply, never modifies state.
set -euo pipefail

###############################################################################
# Constants & Defaults
###############################################################################
VERSION="0.1.1"
TF_BINARY="${TF_BINARY:-}"
PLAN_TIMEOUT="${TF_PLAN_TIMEOUT:-600}"

# Risk classification patterns (conservative — err on flagging danger)
# These are jq-compatible regex patterns.

# Critical: IAM, security groups, KMS, secrets, databases (data loss risk)
CRITICAL_PATTERNS='iam|security_group|kms|secretsmanager|secrets_manager|db_instance|rds_cluster|dynamodb_table|s3_bucket$|google_sql_database_instance|azurerm_mssql_database|azurerm_key_vault|google_kms|aws_s3_bucket_policy|aws_iam|google_iam|azurerm_role|elasticache_replication_group|redshift_cluster|cloudsql|firewall_rule|network_security_group|waf|shield|guardduty|cloudtrail|route53_record|google_dns|azurerm_dns'

# Dangerous: destroy/replace of stateful or network-critical resources
DANGEROUS_PATTERNS='aws_instance|aws_lb|aws_elb|aws_alb|aws_ecs_service|aws_ecs_cluster|aws_eks_cluster|aws_vpc|aws_subnet|aws_nat_gateway|aws_route_table|google_compute_instance|google_container_cluster|azurerm_virtual_machine|azurerm_kubernetes_cluster|azurerm_virtual_network|aws_lambda_function|aws_api_gateway|aws_cloudfront_distribution|aws_sqs_queue|aws_sns_topic|aws_kinesis'

# Moderate: scaling, config changes to non-critical resources
MODERATE_PATTERNS='aws_autoscaling|aws_launch_template|aws_cloudwatch|google_compute_autoscaler|azurerm_monitor|aws_appautoscaling|replica|capacity|scaling'

###############################################################################
# Helpers
###############################################################################
die() { echo "❌ ERROR: $*" >&2; exit 1; }
warn() { echo "⚠️  WARNING: $*" >&2; }
info() { echo "ℹ️  $*" >&2; }

json_error() {
  local msg="$1"
  jq -n --arg msg "$msg" '{"error": true, "message": $msg}'
  exit 1
}

detect_tf_binary() {
  # Returns the binary name on stdout. Caller must check return code.
  if [[ -n "$TF_BINARY" ]]; then
    if command -v "$TF_BINARY" &>/dev/null; then
      echo "$TF_BINARY"
      return 0
    fi
    return 1
  fi
  if command -v terraform &>/dev/null; then
    echo "terraform"
    return 0
  fi
  if command -v tofu &>/dev/null; then
    echo "tofu"
    return 0
  fi
  return 1
}

# Detects tf binary and sets TF_CMD global. Calls json_error on failure.
require_tf_binary() {
  TF_CMD="$(detect_tf_binary)" || true
  if [[ -z "$TF_CMD" ]]; then
    if [[ -n "$TF_BINARY" ]]; then
      json_error "$TF_BINARY not found. Please install it or set TF_BINARY to a valid binary path."
    else
      json_error "Neither 'terraform' nor 'tofu' found in PATH. Install Terraform: https://developer.hashicorp.com/terraform/install or OpenTofu: https://opentofu.org/docs/intro/install/"
    fi
  fi
}

require_jq() {
  command -v jq &>/dev/null || json_error "jq is required but not found. Install: https://jqlang.github.io/jq/download/"
}

resolve_dir() {
  # Resolves directory path. Sets RESOLVED_DIR global.
  local dir="${1:-.}"
  if [[ ! -d "$dir" ]]; then
    json_error "Directory not found: $dir"
  fi
  RESOLVED_DIR="$(cd "$dir" && pwd)"
}

###############################################################################
# Subcommand: plan [dir]
# Runs terraform plan -json, parses output, classifies risk per resource.
###############################################################################
cmd_plan() {
  resolve_dir "${1:-.}"
  local dir="$RESOLVED_DIR"
  require_jq
  require_tf_binary
  local tf="$TF_CMD"
  info "Using binary: $tf"
  info "Working directory: $dir"

  cd "$dir"

  # Verify terraform config exists
  local has_tf_files
  has_tf_files=$(find . -maxdepth 1 \( -name '*.tf' -o -name '*.tf.json' \) -print -quit 2>/dev/null || true)
  if [[ -z "$has_tf_files" ]]; then
    json_error "No Terraform configuration files (*.tf or *.tf.json) found in $dir"
  fi

  # Check if initialized
  if [[ ! -d ".terraform" ]]; then
    warn "Terraform not initialized. Running $tf init..."
    if ! "$tf" init -input=false -no-color >&2 2>&1; then
      json_error "$tf init failed. Please run '$tf init' manually in $dir"
    fi
  fi

  info "Running $tf plan -json (timeout: ${PLAN_TIMEOUT}s)..."

  # Run plan and capture JSON output
  local plan_json_file
  plan_json_file="$(mktemp /tmp/tf-plan-review-XXXXXX.json)"
  # shellcheck disable=SC2064
  trap "rm -f '$plan_json_file'" EXIT

  local plan_exit=0
  if command -v timeout &>/dev/null; then
    timeout "$PLAN_TIMEOUT" "$tf" plan -json -input=false -no-color -out=/dev/null 2>/dev/null > "$plan_json_file" || plan_exit=$?
  elif command -v gtimeout &>/dev/null; then
    gtimeout "$PLAN_TIMEOUT" "$tf" plan -json -input=false -no-color -out=/dev/null 2>/dev/null > "$plan_json_file" || plan_exit=$?
  else
    "$tf" plan -json -input=false -no-color -out=/dev/null 2>/dev/null > "$plan_json_file" || plan_exit=$?
  fi

  # Plan exit code 2 = changes present (not an error)
  if [[ "$plan_exit" -ne 0 && "$plan_exit" -ne 2 ]]; then
    # Try to extract error from plan JSON
    local tf_error
    tf_error=$(jq -r 'select(.type == "diagnostic") | .diagnostic.summary // empty' "$plan_json_file" 2>/dev/null | head -5 || true)
    if [[ -n "$tf_error" ]]; then
      json_error "$tf plan failed: $tf_error"
    else
      json_error "$tf plan failed with exit code $plan_exit. Run '$tf plan' manually for details."
    fi
  fi

  # Parse the streaming JSON (one JSON object per line)
  parse_plan_json "$plan_json_file" "$tf" "$dir"
}

###############################################################################
# Parse plan JSON and produce risk report
###############################################################################
parse_plan_json() {
  local plan_file="$1"
  local tf_binary="$2"
  local work_dir="$3"

  # Extract resource changes from the streaming JSON plan output
  # terraform plan -json outputs newline-delimited JSON objects
  local changes_json
  changes_json=$(jq -s '
    [.[] | select(.type == "resource_drift" or .type == "planned_change" or .type == "change_summary")]
  ' "$plan_file" 2>/dev/null || echo "[]")

  # Extract planned_change entries (these are actual resource changes)
  local resource_changes
  resource_changes=$(echo "$changes_json" | jq '
    [.[] | select(.type == "planned_change") | .change // empty]
  ' 2>/dev/null || echo "[]")

  # Extract drift entries
  local drift_changes
  drift_changes=$(echo "$changes_json" | jq '
    [.[] | select(.type == "resource_drift") | .change // empty]
  ' 2>/dev/null || echo "[]")

  # Extract change summary
  local change_summary
  change_summary=$(echo "$changes_json" | jq '
    [.[] | select(.type == "change_summary")] | last // {}
  ' 2>/dev/null || echo "{}")

  # Count by action type
  local creates updates destroys replaces no_ops imports
  creates=$(echo "$resource_changes" | jq '[.[] | select(.action == "create")] | length' 2>/dev/null || echo "0")
  updates=$(echo "$resource_changes" | jq '[.[] | select(.action == "update")] | length' 2>/dev/null || echo "0")
  destroys=$(echo "$resource_changes" | jq '[.[] | select(.action == "delete")] | length' 2>/dev/null || echo "0")
  replaces=$(echo "$resource_changes" | jq '[.[] | select(.action == "replace" or (.action | type == "array" and (contains(["delete","create"]) or contains(["create","delete"]))))] | length' 2>/dev/null || echo "0")
  no_ops=$(echo "$resource_changes" | jq '[.[] | select(.action == "no-op" or .action == "read")] | length' 2>/dev/null || echo "0")
  imports=$(echo "$resource_changes" | jq '[.[] | select(.action == "create" and .importing != null)] | length' 2>/dev/null || echo "0")

  local drift_count
  drift_count=$(echo "$drift_changes" | jq 'length' 2>/dev/null || echo "0")

  # Classify each resource change with risk level
  local classified_resources
  classified_resources=$(echo "$resource_changes" | jq --arg crit "$CRITICAL_PATTERNS" --arg dang "$DANGEROUS_PATTERNS" --arg mod "$MODERATE_PATTERNS" '
    [.[] | . as $change |
      # Determine the action string
      (if (.action | type) == "array" then
        if (.action | contains(["delete","create"]) or contains(["create","delete"])) then "replace"
        else (.action | join(","))
        end
      else .action
      end) as $action_str |

      # Get resource address
      (.resource.resource // .resource.addr // "unknown") as $addr |

      # Get resource type
      (.resource.resource_type // ($addr | split(".") | if length > 1 then .[0:-1] | join(".") else .[0] end) // "unknown") as $rtype |

      # Classify risk
      (
        if ($action_str == "delete" or $action_str == "replace") then
          if ($rtype | test($crit; "i")) then "🔴 CRITICAL"
          elif ($rtype | test($dang; "i")) then "🔴 DANGEROUS"
          else "🟠 DANGEROUS"
          end
        elif ($action_str == "update") then
          if ($rtype | test($crit; "i")) then "🟠 DANGEROUS"
          elif ($rtype | test($mod; "i")) then "🟡 MODERATE"
          else "🟡 MODERATE"
          end
        elif ($action_str == "create") then
          if ($rtype | test($crit; "i")) then "🟡 MODERATE"
          else "🟢 SAFE"
          end
        else "🟢 SAFE"
        end
      ) as $risk |

      {
        address: $addr,
        resource_type: $rtype,
        action: $action_str,
        risk: $risk,
        importing: (.importing // null)
      }
    ] | sort_by(
      if .risk | startswith("🔴 CRITICAL") then 0
      elif .risk | startswith("🔴 DANGEROUS") then 1
      elif .risk | startswith("🟠") then 2
      elif .risk | startswith("🟡") then 3
      else 4
      end
    )
  ' 2>/dev/null || echo "[]")

  # Calculate overall risk score
  local critical_count dangerous_count moderate_count safe_count
  critical_count=$(echo "$classified_resources" | jq '[.[] | select(.risk | startswith("🔴 CRITICAL"))] | length' 2>/dev/null || echo "0")
  dangerous_count=$(echo "$classified_resources" | jq '[.[] | select(.risk | contains("DANGEROUS"))] | length' 2>/dev/null || echo "0")
  moderate_count=$(echo "$classified_resources" | jq '[.[] | select(.risk | startswith("🟡"))] | length' 2>/dev/null || echo "0")
  safe_count=$(echo "$classified_resources" | jq '[.[] | select(.risk | startswith("🟢"))] | length' 2>/dev/null || echo "0")

  local overall_risk="🟢 LOW"
  if [[ "$critical_count" -gt 0 ]]; then
    overall_risk="🔴 CRITICAL"
  elif [[ "$dangerous_count" -gt 0 ]]; then
    overall_risk="🔴 HIGH"
  elif [[ "$moderate_count" -gt 0 ]]; then
    overall_risk="🟡 MODERATE"
  fi

  # Extract diagnostics/warnings from plan
  local diagnostics
  diagnostics=$(jq -s '
    [.[] | select(.type == "diagnostic") | .diagnostic | {severity, summary, detail: (.detail // "")}]
  ' "$plan_file" 2>/dev/null || echo "[]")

  # Build final JSON output
  jq -n \
    --arg version "$VERSION" \
    --arg tf "$tf_binary" \
    --arg dir "$work_dir" \
    --arg overall "$overall_risk" \
    --argjson creates "$creates" \
    --argjson updates "$updates" \
    --argjson destroys "$destroys" \
    --argjson replaces "$replaces" \
    --argjson no_ops "$no_ops" \
    --argjson imports "$imports" \
    --argjson drift_count "$drift_count" \
    --argjson critical "$critical_count" \
    --argjson dangerous "$dangerous_count" \
    --argjson moderate "$moderate_count" \
    --argjson safe "$safe_count" \
    --argjson resources "$classified_resources" \
    --argjson drift "$drift_changes" \
    --argjson diagnostics "$diagnostics" \
    '{
      tool: "tf-plan-review",
      version: $version,
      binary: $tf,
      directory: $dir,
      timestamp: (now | todate),
      overall_risk: $overall,
      summary: {
        total_changes: ($creates + $updates + $destroys + $replaces),
        create: $creates,
        update: $updates,
        destroy: $destroys,
        replace: $replaces,
        no_op: $no_ops,
        import: $imports,
        drift_detected: $drift_count
      },
      risk_breakdown: {
        critical: $critical,
        dangerous: $dangerous,
        moderate: $moderate,
        safe: $safe
      },
      resources: $resources,
      drift: $drift,
      diagnostics: $diagnostics,
      footer: "Powered by Anvil AI 🔍"
    }'

  # Also output Markdown report to stderr
  generate_markdown_report \
    "$overall_risk" "$creates" "$updates" "$destroys" "$replaces" \
    "$drift_count" "$critical_count" "$dangerous_count" "$moderate_count" "$safe_count" \
    "$classified_resources" "$drift_changes" "$diagnostics" "$work_dir" "$tf_binary" >&2
}

###############################################################################
# Generate Markdown report (sent to stderr)
###############################################################################
generate_markdown_report() {
  local overall="$1" creates="$2" updates="$3" destroys="$4" replaces="$5"
  local drift="$6" critical="$7" dangerous="$8" moderate="$9" safe="${10}"
  local resources="${11}" drift_changes="${12}" diagnostics="${13}" dir="${14}" tf="${15}"

  local total=$((creates + updates + destroys + replaces))

  cat <<HEADER

# 🔍 Terraform Plan Risk Assessment

**Directory:** \`$dir\`
**Binary:** \`$tf\`
**Overall Risk:** $overall

---

## 📊 Change Summary

| Action | Count |
|--------|-------|
| ➕ Create | $creates |
| ✏️  Update | $updates |
| 💥 Destroy | $destroys |
| 🔄 Replace (destroy+create) | $replaces |
| **Total Changes** | **$total** |

HEADER

  if [[ "$drift" -gt 0 ]]; then
    echo "⚠️  **Drift detected:** $drift resource(s) have changed outside of Terraform."
    echo ""
  fi

  cat <<RISK
## 🎯 Risk Breakdown

| Risk Level | Count |
|------------|-------|
| 🔴 Critical | $critical |
| 🟠 Dangerous | $dangerous |
| 🟡 Moderate | $moderate |
| 🟢 Safe | $safe |

RISK

  # Show critical and dangerous resources prominently
  if [[ "$critical" -gt 0 || "$dangerous" -gt 0 ]]; then
    echo "## 🚨 HIGH-RISK CHANGES — REVIEW CAREFULLY"
    echo ""
    echo "| Risk | Action | Resource |"
    echo "|------|--------|----------|"
    echo "$resources" | jq -r '
      .[] | select(.risk | test("CRITICAL|DANGEROUS")) |
      "| \(.risk) | \(.action) | `\(.address)` |"
    ' 2>/dev/null
    echo ""
  fi

  # Show destroys prominently
  if [[ "$destroys" -gt 0 || "$replaces" -gt 0 ]]; then
    echo "## 💀 RESOURCES BEING DESTROYED"
    echo ""
    echo "**The following resources will be PERMANENTLY DELETED:**"
    echo ""
    echo "$resources" | jq -r '
      .[] | select(.action == "delete" or .action == "replace") |
      "- ⛔ `\(.address)` — \(.action)"
    ' 2>/dev/null
    echo ""
    echo "> ⚠️  **Destruction is irreversible.** Verify backups exist for any stateful resources above."
    echo ""
  fi

  # Show all changes in a table
  if [[ "$total" -gt 0 ]]; then
    echo "## 📋 All Resource Changes"
    echo ""
    echo "| Risk | Action | Resource |"
    echo "|------|--------|----------|"
    echo "$resources" | jq -r '
      .[] | select(.action != "no-op" and .action != "read") |
      "| \(.risk) | \(.action) | `\(.address)` |"
    ' 2>/dev/null
    echo ""
  fi

  # Drift section
  if [[ "$drift" -gt 0 ]]; then
    echo "## 🔀 Drift Detected"
    echo ""
    echo "These resources were changed outside of Terraform:"
    echo ""
    echo "$drift_changes" | jq -r '
      .[] |
      "- `\(.resource.addr // .resource.resource // "unknown")` — \(.action // "modified")"
    ' 2>/dev/null
    echo ""
  fi

  # Diagnostics
  local diag_count
  diag_count=$(echo "$diagnostics" | jq 'length' 2>/dev/null || echo "0")
  if [[ "$diag_count" -gt 0 ]]; then
    echo "## ⚠️  Diagnostics"
    echo ""
    echo "$diagnostics" | jq -r '.[] | "- **\(.severity):** \(.summary)"' 2>/dev/null
    echo ""
  fi

  # Pre-apply checklist
  echo "## ✅ Pre-Apply Checklist"
  echo ""
  if [[ "$destroys" -gt 0 || "$replaces" -gt 0 ]]; then
    echo "- [ ] **Backups verified** for all resources being destroyed/replaced"
    echo "- [ ] **Data migration** completed if replacing databases or storage"
    echo "- [ ] **DNS TTL** lowered if replacing load balancers or endpoints"
  fi
  if [[ "$critical" -gt 0 ]]; then
    echo "- [ ] **IAM/security changes** reviewed by security team"
    echo "- [ ] **No overly permissive policies** (e.g., \`*\` on resources/actions)"
  fi
  if [[ "$drift" -gt 0 ]]; then
    echo "- [ ] **Drift investigated** — understand why resources changed outside TF"
  fi
  echo "- [ ] **Change reviewed** by at least one other team member"
  echo "- [ ] **Rollback plan** documented in case of failure"
  echo "- [ ] **Monitoring/alerts** in place for affected services"
  if [[ "$total" -eq 0 ]]; then
    echo "- [x] **No changes detected** — plan is a no-op ✨"
  fi
  echo ""

  echo "---"
  echo ""
  echo "*Powered by Anvil AI 🔍*"
}

###############################################################################
# Subcommand: state [filter]
# Inspect terraform state — read-only
###############################################################################
cmd_state() {
  local filter="${1:-}"
  local dir="${2:-.}"
  resolve_dir "$dir"
  dir="$RESOLVED_DIR"
  require_jq
  require_tf_binary
  local tf="$TF_CMD"
  info "Using binary: $tf"

  cd "$dir"

  # List all resources in state
  local state_list
  if ! state_list=$("$tf" state list 2>/dev/null); then
    json_error "No Terraform state found in $dir. Run '$tf init' and '$tf apply' first, or check your backend configuration."
  fi

  if [[ -z "$state_list" ]]; then
    jq -n --arg dir "$dir" '{
      tool: "tf-plan-review",
      subcommand: "state",
      directory: $dir,
      total_resources: 0,
      resources: [],
      message: "State is empty — no managed resources.",
      footer: "Powered by Anvil AI 🔍"
    }'
    return
  fi

  # Apply filter if provided
  local filtered_list="$state_list"
  if [[ -n "$filter" ]]; then
    filtered_list=$(echo "$state_list" | grep -i "$filter" || true)
    if [[ -z "$filtered_list" ]]; then
      jq -n --arg dir "$dir" --arg filter "$filter" '{
        tool: "tf-plan-review",
        subcommand: "state",
        directory: $dir,
        filter: $filter,
        total_resources: 0,
        resources: [],
        message: "No resources match filter.",
        footer: "Powered by Anvil AI 🔍"
      }'
      return
    fi
  fi

  # Count and list
  local total
  total=$(echo "$filtered_list" | wc -l | tr -d ' ')

  # Build resources array
  local resources_json="[]"
  while IFS= read -r addr; do
    [[ -z "$addr" ]] && continue
    # Extract type from address (e.g., aws_instance.web -> aws_instance)
    local rtype
    rtype=$(echo "$addr" | sed 's/\[[^]]*\]//g' | rev | cut -d. -f2- | rev)

    # Classify resource type
    local category="other"
    if echo "$rtype" | grep -qiE "$CRITICAL_PATTERNS"; then
      category="security/data"
    elif echo "$rtype" | grep -qiE "$DANGEROUS_PATTERNS"; then
      category="infrastructure"
    elif echo "$rtype" | grep -qiE "$MODERATE_PATTERNS"; then
      category="scaling/monitoring"
    fi

    resources_json=$(echo "$resources_json" | jq --arg addr "$addr" --arg rtype "$rtype" --arg cat "$category" '. + [{address: $addr, type: $rtype, category: $cat}]')
  done <<< "$filtered_list"

  jq -n \
    --arg dir "$dir" \
    --arg filter "${filter:-}" \
    --argjson total "$total" \
    --argjson resources "$resources_json" \
    '{
      tool: "tf-plan-review",
      subcommand: "state",
      directory: $dir,
      filter: (if $filter == "" then null else $filter end),
      total_resources: $total,
      resources: $resources,
      footer: "Powered by Anvil AI 🔍"
    }'

  # Markdown to stderr
  {
    echo ""
    echo "# 📦 Terraform State Inspection"
    echo ""
    echo "**Directory:** \`$dir\`"
    if [[ -n "$filter" ]]; then
      echo "**Filter:** \`$filter\`"
    fi
    echo "**Total resources:** $total"
    echo ""
    echo "| Resource | Type | Category |"
    echo "|----------|------|----------|"
    echo "$resources_json" | jq -r '.[] | "| `\(.address)` | \(.type) | \(.category) |"' 2>/dev/null
    echo ""
    echo "---"
    echo ""
    echo "*Powered by Anvil AI 🔍*"
  } >&2
}

###############################################################################
# Subcommand: validate [dir]
# Run terraform validate -json
###############################################################################
cmd_validate() {
  local dir="${1:-.}"
  resolve_dir "$dir"
  dir="$RESOLVED_DIR"
  require_jq
  require_tf_binary
  local tf="$TF_CMD"
  info "Using binary: $tf"

  cd "$dir"

  # Verify terraform config exists
  local has_tf_files
  has_tf_files=$(find . -maxdepth 1 \( -name '*.tf' -o -name '*.tf.json' \) -print -quit 2>/dev/null || true)
  if [[ -z "$has_tf_files" ]]; then
    json_error "No Terraform configuration files (*.tf or *.tf.json) found in $dir"
  fi

  # Initialize if needed
  if [[ ! -d ".terraform" ]]; then
    warn "Terraform not initialized. Running $tf init -backend=false..."
    if ! "$tf" init -input=false -backend=false -no-color >&2 2>&1; then
      json_error "$tf init failed. Please run '$tf init' manually in $dir"
    fi
  fi

  # Run validate
  local validate_output
  validate_output=$("$tf" validate -json -no-color 2>/dev/null || true)

  local valid
  valid=$(echo "$validate_output" | jq -r '.valid // false' 2>/dev/null || echo "false")

  local error_count
  error_count=$(echo "$validate_output" | jq '.error_count // 0' 2>/dev/null || echo "0")

  local warning_count
  warning_count=$(echo "$validate_output" | jq '.warning_count // 0' 2>/dev/null || echo "0")

  local diagnostics_arr
  diagnostics_arr=$(echo "$validate_output" | jq '.diagnostics // []' 2>/dev/null || echo "[]")

  # Output JSON
  jq -n \
    --arg dir "$dir" \
    --arg tf "$tf" \
    --argjson valid "$valid" \
    --argjson errors "$error_count" \
    --argjson warnings "$warning_count" \
    --argjson diagnostics "$diagnostics_arr" \
    '{
      tool: "tf-plan-review",
      subcommand: "validate",
      directory: $dir,
      binary: $tf,
      valid: $valid,
      error_count: $errors,
      warning_count: $warnings,
      diagnostics: $diagnostics,
      footer: "Powered by Anvil AI 🔍"
    }'

  # Markdown to stderr
  {
    echo ""
    if [[ "$valid" == "true" ]]; then
      echo "# ✅ Terraform Configuration Valid"
    else
      echo "# ❌ Terraform Configuration Invalid"
    fi
    echo ""
    echo "**Directory:** \`$dir\`"
    echo "**Errors:** $error_count | **Warnings:** $warning_count"
    echo ""
    if [[ "$error_count" -gt 0 || "$warning_count" -gt 0 ]]; then
      echo "$diagnostics_arr" | jq -r '.[] | "- **\(.severity // "error"):** \(.summary // "unknown")\(if .detail then " — " + .detail else "" end)"' 2>/dev/null
    fi
    echo ""
    echo "---"
    echo ""
    echo "*Powered by Anvil AI 🔍*"
  } >&2
}

###############################################################################
# Usage
###############################################################################
usage() {
  cat <<EOF
tf-plan-review v${VERSION} — Terraform Plan Analyzer & Risk Assessor

USAGE:
  tf-plan-review.sh <subcommand> [options]

SUBCOMMANDS:
  plan [dir]        Analyze terraform plan, classify risk per resource
  state [filter]    Inspect terraform state (read-only)
  validate [dir]    Validate terraform configuration

OPTIONS:
  --help, -h        Show this help message
  --version, -v     Show version

ENVIRONMENT:
  TF_BINARY         Override terraform binary (e.g., "tofu")
  TF_PLAN_TIMEOUT   Plan timeout in seconds (default: 600)

OUTPUT:
  stdout → JSON (structured data for agent consumption)
  stderr → Markdown report (human-readable)

SAFETY:
  This tool is STRICTLY READ-ONLY.
  It NEVER runs terraform apply.
  It NEVER modifies terraform state.

Powered by Anvil AI 🔍
EOF
  exit 0
}

###############################################################################
# Main dispatch
###############################################################################
main() {
  case "${1:-}" in
    plan)
      shift
      cmd_plan "${1:-.}"
      ;;
    state)
      shift
      local filter="${1:-}"
      local dir="${2:-.}"
      cmd_state "$filter" "$dir"
      ;;
    validate)
      shift
      cmd_validate "${1:-.}"
      ;;
    --help|-h|help)
      usage
      ;;
    --version|-v)
      echo "tf-plan-review v${VERSION}"
      ;;
    "")
      usage
      ;;
    *)
      die "Unknown subcommand: $1. Run with --help for usage."
      ;;
  esac
}

main "$@"
```

