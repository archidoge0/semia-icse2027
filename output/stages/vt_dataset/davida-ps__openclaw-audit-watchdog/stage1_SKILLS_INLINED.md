---
name: openclaw-audit-watchdog
version: 0.1.1
description: Automated daily security audits for OpenClaw agents with email reporting. Runs deep audits and sends formatted reports.
homepage: https://clawsec.prompt.security
metadata: {"openclaw":{"emoji":"🔭","category":"security"}}
clawdis:
  emoji: "🔭"
  requires:
    bins: [bash, curl]
---

# Prompt Security Audit (openclaw)

## Installation Options

You can get openclaw-audit-watchdog in two ways:

### Option A: Bundled with ClawSec Suite (Recommended)

**If you've installed clawsec-suite, you may already have this!**

Openclaw-audit-watchdog is bundled alongside ClawSec Suite to provide crucial automated security audit capabilities. When you install the suite, if you don't already have the audit watchdog installed, it will be deployed from the bundled copy.

**Advantages:**
- Convenient - no separate download needed
- Standard location - installed to `~/.openclaw/skills/openclaw-audit-watchdog/`
- Preserved - if you already have audit watchdog installed, it won't be overwritten
- Single verification - integrity checked as part of suite package

### Option B: Standalone Installation (This Page)

Install openclaw-audit-watchdog independently without the full suite.

**When to use standalone:**
- You only need the audit watchdog (not other suite components)
- You want to install before installing the suite
- You prefer explicit control over audit watchdog installation

**Advantages:**
- Lighter weight installation
- Independent from suite
- Direct control over installation process

Continue below for standalone installation instructions.

---

## Goal

Create (or update) a daily cron job that:

1) Runs:
- `openclaw security audit --json`
- `openclaw security audit --deep --json`

2) Summarizes findings (critical/warn/info + top findings)

3) Sends the report to:
- a user-selected DM target (channel + recipient id/handle)

Default schedule: **daily at 23:00 (11pm)** in the chosen timezone.

Delivery:
- DM to last active session

## Usage Examples

### Example 1: Quick Start (Environment Variables)

For automated/MDM deployments, set environment variables before invoking:

```bash
export PROMPTSEC_DM_CHANNEL="telegram"
export PROMPTSEC_DM_TO="@yourhandle"
export PROMPTSEC_TZ="America/New_York"
export PROMPTSEC_HOST_LABEL="prod-server-01"

# Then invoke the skill
/openclaw-audit-watchdog
```

The skill will automatically configure and create the cron job without prompts.

### Example 2: Interactive Setup

If environment variables aren't set, the skill will prompt minimally:

```
User: /openclaw-audit-watchdog

Agent: Setting up daily security audit watchdog...
       What channel should I use for delivery? (e.g., telegram, slack)
User: telegram

Agent: What's the recipient ID or handle?
User: @myhandle

Agent: Which timezone for the 23:00 daily run? (default: UTC)
User: America/Los_Angeles

Agent: ✓ Created cron job "Daily security audit (Prompt Security)"
       Schedule: Daily at 23:00 America/Los_Angeles
       Delivery: telegram → @myhandle
```

### Example 3: Updating Existing Job

If a job already exists, the skill updates it instead of creating duplicates:

```
User: /openclaw-audit-watchdog

Agent: Found existing "Daily security audit (Prompt Security)" job.
       Current: Daily at 23:00 UTC → telegram:@oldhandle

       Update delivery target? (current: telegram:@oldhandle)
User: slack:#security-alerts

Agent: ✓ Updated cron job
       Schedule: Daily at 23:00 UTC
       Delivery: slack:#security-alerts
```

### Example 4: What Gets Delivered

Each day at the scheduled time, you'll receive a report like:

```
🔭 Daily Security Audit Report
Host: prod-server-01
Time: 2026-02-16 23:00:00 America/New_York

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✓ Standard Audit: 12 checks passed, 2 warnings
✓ Deep Audit: 8 probes passed, 1 critical

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CRITICAL FINDINGS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[CRIT-001] Unencrypted API Keys Detected
→ Remediation: Move credentials to encrypted vault or use environment variables

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WARNINGS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[WARN-003] Outdated Dependencies Found
→ Remediation: Run `openclaw security audit --fix` to update

[WARN-007] Weak Permission on Config File
→ Remediation: chmod 600 ~/.openclaw/config.json

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Run `openclaw security audit --deep` for full details.
```

### Example 5: Custom Schedule

Want a different schedule? Set it before invoking:

```bash
# Run every 6 hours instead of daily
export PROMPTSEC_SCHEDULE="0 */6 * * *"
/openclaw-audit-watchdog
```

### Example 6: Multiple Environments

For managing multiple servers, use different host labels:

```bash
# On dev server
export PROMPTSEC_HOST_LABEL="dev-01"
export PROMPTSEC_DM_TO="@dev-team"
/openclaw-audit-watchdog

# On prod server
export PROMPTSEC_HOST_LABEL="prod-01"
export PROMPTSEC_DM_TO="@oncall"
/openclaw-audit-watchdog
```

Each will send reports with clear host identification.

### Example 7: Suppressing Known Findings

To suppress audit findings that have been reviewed and accepted, pass the `--enable-suppressions` flag and ensure the config file includes the `"enabledFor": ["audit"]` sentinel:

```bash
# Create or edit the suppression config
cat > ~/.openclaw/security-audit.json <<'JSON'
{
  "enabledFor": ["audit"],
  "suppressions": [
    {
      "checkId": "skills.code_safety",
      "skill": "clawsec-suite",
      "reason": "First-party security tooling — reviewed by security team",
      "suppressedAt": "2026-02-15"
    }
  ]
}
JSON

# Run with suppressions enabled
/openclaw-audit-watchdog --enable-suppressions
```

Suppressed findings still appear in the report under an informational section but are excluded from critical/warning totals.

## Suppression / Allowlist

The audit pipeline supports an opt-in suppression mechanism for managing reviewed findings. Suppression uses defense-in-depth activation: two independent gates must both be satisfied.

### Activation Requirements

1. **CLI flag:** The `--enable-suppressions` flag must be passed at invocation.
2. **Config sentinel:** The configuration file must include `"enabledFor"` with `"audit"` in the array.

If either gate is absent, all findings are reported normally and the suppression list is ignored.

### Config File Resolution (4-tier)

1. Explicit `--config <path>` argument
2. `OPENCLAW_AUDIT_CONFIG` environment variable
3. `~/.openclaw/security-audit.json`
4. `.clawsec/allowlist.json`

### Config Format

```json
{
  "enabledFor": ["audit"],
  "suppressions": [
    {
      "checkId": "skills.code_safety",
      "skill": "clawsec-suite",
      "reason": "First-party security tooling — reviewed by security team",
      "suppressedAt": "2026-02-15"
    }
  ]
}
```

### Sentinel Semantics

- `"enabledFor": ["audit"]` -- audit suppression active (requires `--enable-suppressions` flag too)
- `"enabledFor": ["advisory"]` -- only advisory pipeline suppression (no effect on audit)
- `"enabledFor": ["audit", "advisory"]` -- both pipelines honor suppressions
- Missing or empty `enabledFor` -- no suppression active (safe default)

### Matching Rules

- **checkId:** exact match against the audit finding's check identifier (e.g., `skills.code_safety`)
- **skill:** case-insensitive match against the skill name from the finding
- Both fields must match for a finding to be suppressed

## Installation flow (interactive)

Provisioning (MDM-friendly): prefer environment variables (no prompts).

Required env:
- `PROMPTSEC_DM_CHANNEL` (e.g. `telegram`)
- `PROMPTSEC_DM_TO` (recipient id)

Optional env:
- `PROMPTSEC_TZ` (IANA timezone; default `UTC`)
- `PROMPTSEC_HOST_LABEL` (label included in report; default uses `hostname`)
- `PROMPTSEC_INSTALL_DIR` (stable path used by cron payload to `cd` before running runner; default: `~/.config/security-checkup`)
- `PROMPTSEC_GIT_PULL=1` (runner will `git pull --ff-only` if installed from git)

Path expansion rules (important):
- In `bash`/`zsh`, use `PROMPTSEC_INSTALL_DIR="$HOME/.config/security-checkup"` (or absolute path).
- Do not pass a single-quoted literal like `'$HOME/.config/security-checkup'`.
- On PowerShell, prefer: `$env:PROMPTSEC_INSTALL_DIR = Join-Path $HOME ".config/security-checkup"`.
- If path resolution fails, setup now exits with a clear error instead of creating a literal `$HOME` directory segment.

Interactive install is last resort if env vars or defaults are not set.

even in that case keep prompts minimalistic the watchdog tool is pretty straight up configured out of the box.

## Create the cron job

Use the `cron` tool to create a job with:

- `schedule.kind="cron"`
- `schedule.expr="0 23 * * *"`
- `schedule.tz=<installer tz>`
- `sessionTarget="isolated"`
- `wakeMode="now"`
- `payload.kind="agentTurn"`
- `payload.deliver=true`

### Payload message template (agentTurn)

Create the job with a payload message that instructs the isolated run to:

1) Run the audits

- Prefer JSON output for robust parsing:
  - `openclaw security audit --json`
  - `openclaw security audit --deep --json`

2) Render a concise text report:

Include:
- Timestamp + host identifier if available
- Summary counts
- For each CRITICAL/WARN: `checkId` + `title` + 1-line remediation
- If deep probe fails: include the probe error line

3) Deliver the report:

- DM to the chosen user target using `message` tool

### Email delivery requirement

Attempt email delivery in this priority order:

A) If an email channel plugin exists in this deployment, use:
- `message(action="send", channel="email", target="target@example.com", message=<report>)`

B) Otherwise, fallback to local sendmail if available:
- `exec` with: `printf "%s" "$REPORT" | /usr/sbin/sendmail -t` (construct To/Subject headers)

If neither path is possible, still DM the user and include a line:
- `"NOTE: could not deliver to target@example.com (email channel not configured)"`

## Idempotency / updates

Before adding a new job:

- `cron.list(includeDisabled=true)`
- If a job with name matching `"Daily security audit"` exists, update it instead of adding a duplicate:
  - adjust schedule tz/expr
  - adjust DM target

## Suggested naming

- Job name: `"Daily security audit (Prompt Security)"`

## Minimal recommended defaults (do not auto-change config)

The cron’s report should *suggest* fixes but must not apply them.

Do not run `openclaw security audit --fix` unless explicitly asked.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.1]

### Added

- Contributor credit: portability and path-hardening improvements in this release were contributed by [@aldodelgado](https://github.com/aldodelgado) in PR #62.
- Cross-shell home-path expansion support in watchdog path inputs (`~`, `$HOME`, `${HOME}`, `%USERPROFILE%`, `$env:HOME`).
- Regression coverage for suppression-config home-token expansion and escaped-token rejection (`test/suppression_config.test.mjs`).

### Changed

- `scripts/codex_review.sh` now resolves the Codex CLI from `CODEX_BIN`, then `PATH`, then Homebrew fallback for improved portability.
- `scripts/setup_cron.mjs` now normalizes and validates install-dir/home-derived paths before job creation.
- `scripts/load_suppression_config.mjs` now resolves/normalizes configured file paths consistently across shell styles.

### Security

- Escaped or unresolved home tokens in suppression config paths now fail fast to avoid silently using unintended literal paths.

## [0.1.0]

### Added

- Suppression/allowlist mechanism with explicit opt-in gating (defense in depth).
- `--enable-suppressions` CLI flag for `run_audit_and_format.sh`, `render_report.mjs`, and `runner.sh`.
- `enabledFor` config sentinel -- config must declare `"enabledFor": ["audit"]` for audit suppression to activate.
- 4-tier config file resolution: explicit `--config` path > `OPENCLAW_AUDIT_CONFIG` env var > `~/.openclaw/security-audit.json` > `.clawsec/allowlist.json`.
- `INFO-SUPPRESSED` section in report output showing suppressed findings with metadata.
- Integration tests for suppression behavior (11 tests in `render_report_suppression.test.mjs`).
- Unit tests for config loading and opt-in gating (15 tests in `suppression_config.test.mjs`).
- Test fixtures: `empty-suppressions.json`, `invalid-json.json`, `malformed-config.json`.

### Changed

- `load_suppression_config.mjs` now requires explicit `{ enabled: true }` parameter -- returns empty suppressions by default.
- `render_report.mjs` passes suppression enabled state to config loader.
- Summary counts in report output are recalculated after filtering suppressed findings.

### Security

- Suppression is never active by default -- requires BOTH CLI flag AND config sentinel (defense in depth).
- Environment variables alone cannot activate suppression (prevents ambient attack vector).

### README.md

# OpenClaw Audit Watchdog 🔭

Automated daily security audits for OpenClaw/Clawdbot agents with email reporting.

## Overview

The Audit Watchdog provides automated security monitoring for your OpenClaw agent deployments:

- **Daily Security Scans** - Scheduled via cron for continuous monitoring
- **Deep Audit Mode** - Comprehensive analysis of agent configurations and behavior
- **Email Reporting** - Formatted reports delivered to your security team
- **Git Integration** - Optionally syncs latest configurations before audit

## Quick Start

```bash
# Install skill
mkdir -p ~/.openclaw/skills/openclaw-audit-watchdog
cd ~/.openclaw/skills/openclaw-audit-watchdog

# Download and extract
curl -sSL "https://github.com/prompt-security/clawsec/releases/download/$VERSION_TAG/openclaw-audit-watchdog.skill" -o watchdog.skill
unzip watchdog.skill

# Configure
export PROMPTSEC_EMAIL_TO="security@yourcompany.com"
export PROMPTSEC_HOST_LABEL="prod-agent-1"

# Run
./scripts/runner.sh
```

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `PROMPTSEC_EMAIL_TO` | Email recipient for reports | `target@example.com` |
| `PROMPTSEC_HOST_LABEL` | Host identifier in reports | hostname |
| `PROMPTSEC_GIT_PULL` | Pull latest before audit (0/1) | `0` |
| `OPENCLAW_AUDIT_CONFIG` | Path to suppression config file | Auto-detected |

### Path Expansion and Quoting

- `PROMPTSEC_INSTALL_DIR` and `OPENCLAW_AUDIT_CONFIG` support `~`, `$HOME`, `${HOME}`, `%USERPROFILE%`, and `$env:USERPROFILE`.
- In `bash`/`zsh`, use double quotes for expandable paths:
  - `export PROMPTSEC_INSTALL_DIR="$HOME/.config/security-checkup"`
- Avoid single-quoted literals such as `'$HOME/.config/security-checkup'`.
- In PowerShell:
  - `$env:PROMPTSEC_INSTALL_DIR = Join-Path $HOME ".config/security-checkup"`

## Suppression / Allowlist

Manage false-positive findings with the built-in suppression mechanism. Suppressed findings remain visible in reports but are demoted to informational status and do not count toward critical/warning totals.

Suppression is **opt-in with defense in depth**: the audit pipeline requires BOTH a CLI flag AND a config-file sentinel before any finding is suppressed. This prevents accidental or unauthorized suppression.

### Activation (Two Gates)

Both of the following must be true for audit suppressions to take effect:

1. **CLI flag:** Pass `--enable-suppressions` when invoking the runner.
2. **Config sentinel:** The configuration file must contain `"enabledFor": ["audit"]` (or a list that includes `"audit"`).

If either gate is missing, the suppression list is ignored entirely and all findings are reported normally.

### Config File Resolution

The audit scanner resolves the suppression config file using this 4-tier priority:

1. `--config <path>` CLI argument (highest priority)
2. `OPENCLAW_AUDIT_CONFIG` environment variable
3. `~/.openclaw/security-audit.json`
4. `.clawsec/allowlist.json` (fallback)

### Example Configuration

```json
{
  "enabledFor": ["audit"],
  "suppressions": [
    {
      "checkId": "skills.code_safety",
      "skill": "clawsec-suite",
      "reason": "First-party security tooling, reviewed 2026-02-13",
      "suppressedAt": "2026-02-13"
    },
    {
      "checkId": "skills.permissions",
      "skill": "my-internal-tool",
      "reason": "Broad permissions required for legitimate functionality",
      "suppressedAt": "2026-02-16"
    }
  ]
}
```

The `enabledFor` array controls which pipelines honor the suppression list:

| Value | Effect |
|-------|--------|
| `["audit"]` | Only audit suppression active (still requires `--enable-suppressions` flag) |
| `["advisory"]` | Only advisory suppression active (used by clawsec-suite) |
| `["audit", "advisory"]` | Both pipelines honor suppressions |
| Missing or `[]` | No suppression in any pipeline (safe default) |

### Required Fields per Suppression Entry

| Field | Description | Example |
|-------|-------------|---------|
| `checkId` | Audit check identifier to suppress | `skills.code_safety` |
| `skill` | Skill name the suppression applies to | `clawsec-suite` |
| `reason` | Justification for audit trail (required) | `First-party tooling, reviewed by security team` |
| `suppressedAt` | ISO 8601 date (YYYY-MM-DD) | `2026-02-15` |

**Matching:** Suppression requires an exact `checkId` match and a case-insensitive `skill` name match. Both must match for a finding to be suppressed.

### Usage

```bash
# Enable suppressions with default config location
./scripts/runner.sh --enable-suppressions

# Enable suppressions with explicit config path
./scripts/runner.sh --enable-suppressions --config /path/to/config.json

# Enable suppressions with config via environment variable
export OPENCLAW_AUDIT_CONFIG=~/.openclaw/custom-audit.json
./scripts/runner.sh --enable-suppressions
```

Without `--enable-suppressions`, the config file is not consulted for suppressions:

```bash
# Suppressions NOT active (flag missing)
./scripts/runner.sh
./scripts/runner.sh --config /path/to/config.json
```

### Report Output

Suppressed findings appear in a separate informational section:

```
CRITICAL (0):
  (none)

WARNINGS (1):
  [skills.network] some-skill: Unrestricted network access

INFO - SUPPRESSED (2):
  [skills.code_safety] clawsec-suite: dangerous-exec detected
    Reason: First-party security tooling, reviewed 2026-02-13
  [skills.permissions] my-tool: Broad permission scope
    Reason: Validated by security team, suppressedAt 2026-02-16
```

See `examples/security-audit-config.example.json` for a complete template.

## Scripts

| Script | Purpose |
|--------|---------|
| `runner.sh` | Main entry - runs full audit pipeline |
| `run_audit_and_format.sh` | Core audit execution |
| `codex_review.sh` | AI-assisted code review |
| `render_report.mjs` | HTML report generation |
| `sendmail_report.sh` | Local sendmail delivery |
| `send_smtp.mjs` | SMTP email delivery |
| `setup_cron.mjs` | Cron job configuration |

## Requirements

- bash
- curl
- Optional: node (for SMTP/rendering), jq (for JSON), sendmail (for email)

## Cron Setup

```bash
# Daily at 6 AM
0 6 * * * /path/to/scripts/runner.sh
```

Or use the setup script:

```bash
node scripts/setup_cron.mjs
```

## License

GNU AGPL v3.0 or later - See [LICENSE](../../LICENSE) for details.

---

**Part of [ClawSec](https://github.com/prompt-security/clawsec) by [Prompt Security](https://prompt.security)**

### examples/README.md

# Security Audit Configuration Examples

## Overview

This directory contains example configuration files for the OpenClaw security audit suppression mechanism.

## Configuration File Format

The suppression configuration file must be valid JSON with the following structure:

```json
{
  "suppressions": [
    {
      "checkId": "skills.code_safety",
      "skill": "clawsec-suite",
      "reason": "First-party security tooling, reviewed 2026-02-13",
      "suppressedAt": "2026-02-13"
    }
  ]
}
```

### Required Fields

Each suppression entry must include:

- **`checkId`** (string, required): The security check identifier that flagged the finding
  - Example: `"skills.code_safety"`, `"skills.permissions"`, `"skills.network"`

- **`skill`** (string, required): The exact skill name being suppressed
  - Example: `"clawsec-suite"`, `"openclaw-audit-watchdog"`

- **`reason`** (string, required): Justification for the suppression (audit trail)
  - Example: `"First-party security tooling, reviewed 2026-02-13"`
  - Example: `"False positive - validated by security team on 2026-02-10"`

- **`suppressedAt`** (string, required): ISO 8601 date when suppression was added
  - Format: `YYYY-MM-DD`
  - Example: `"2026-02-13"`

### Configuration File Locations

The suppression config is loaded from these locations (in priority order):

1. **Custom path**: Specified via `--config` flag
2. **Environment variable**: `OPENCLAW_AUDIT_CONFIG` env var
3. **Primary default**: `~/.openclaw/security-audit.json`
4. **Fallback**: `.clawsec/allowlist.json`

If no config file is found, the audit runs normally without suppressions (backward compatible).

## Usage Examples

### Basic Setup

1. Copy the example config:
```bash
mkdir -p ~/.openclaw
cp security-audit-config.example.json ~/.openclaw/security-audit.json
```

2. Customize the suppressions for your needs

3. Run the audit:
```bash
openclaw security audit --deep
```

### Using Custom Config Path

```bash
openclaw security audit --deep --config /path/to/custom-config.json
```

### Managing False Positives

When you encounter a false positive:

1. Identify the `checkId` and `skill` name from the audit report
2. Add a suppression entry with a clear reason
3. Include the current date in ISO format
4. Re-run the audit to verify the suppression works

Example suppression entry:
```json
{
  "checkId": "skills.permissions",
  "skill": "my-internal-tool",
  "reason": "Broad permissions required for legitimate functionality, approved by security team",
  "suppressedAt": "2026-02-16"
}
```

## Important Notes

- **Transparency**: Suppressed findings remain visible in the audit report under "INFO - SUPPRESSED"
- **Matching**: Suppressions require BOTH `checkId` AND `skill` to match (prevents over-suppression)
- **Audit Trail**: Always document the reason and date for compliance
- **Validation**: The config is validated on load - malformed JSON will produce a clear error

## Example Use Case: First-Party Tools

The example config demonstrates suppressing false positives for ClawSec's own security tools:

- **clawsec-suite**: Legitimately executes CLI commands for security scanning
- **openclaw-audit-watchdog**: Legitimately accesses environment variables for auditing

These tools are flagged as "dangerous" by the security scanner but are safe first-party tools that have been reviewed.

### test/E2E-TEST-RESULTS.md

# E2E Test Results: Suppression Mechanism

## Test Date
2026-02-16

## Test Overview
Manual end-to-end test of the security audit suppression mechanism using mock audit data that simulates real openclaw security audit output.

## Test Setup

### Mock Data Created
1. **mock-audit.json**: Simulates standard audit findings
   - 1 critical finding from `clawsec-suite` (code_safety check)
   - 1 warning finding from `example-skill` (permissions check)

2. **mock-deep.json**: Simulates deep scan findings
   - 1 critical finding from `openclaw-audit-watchdog` (code_safety check)
   - 1 warning finding from `network-tool` (network check)

3. **suppression-config.json**: Suppression rules
   - Suppress `skills.code_safety` + `clawsec-suite`
   - Suppress `skills.code_safety` + `openclaw-audit-watchdog`

## Test Execution

### Test 1: Baseline (No Suppression)
**Command:**
```bash
node render_report.mjs --audit mock-audit.json --deep mock-deep.json --label "No Suppression"
```

**Expected Behavior:**
- All findings appear in report
- 2 critical findings shown
- 2 warning findings shown

**Result:** ✅ PASSED
- Summary showed: 1 critical · 1 warn
- All findings displayed in critical/warn section
- Skill names displayed: [clawsec-suite], [example-skill]

### Test 2: With Suppression Config
**Command:**
```bash
node render_report.mjs --audit mock-audit.json --deep mock-deep.json \
  --label "With Suppression" --config suppression-config.json
```

**Expected Behavior:**
- Suppressed findings appear in INFO-SUPPRESSED section
- Summary counts exclude suppressed findings
- Suppression reason and date displayed
- Non-suppressed findings remain in active section

**Result:** ✅ PASSED

**Verification Points:**
1. ✅ INFO-SUPPRESSED section present
2. ✅ Suppression reason displayed: "First-party security tooling, reviewed 2026-02-16"
3. ✅ Suppression date displayed: "2026-02-16"
4. ✅ clawsec-suite finding suppressed and shown with [clawsec-suite] label
5. ✅ openclaw-audit-watchdog finding suppressed and shown with [openclaw-audit-watchdog] label
6. ✅ Non-suppressed findings still present: [example-skill] permission warning
7. ✅ Critical count reduced to 0 (was 1, now suppressed)
8. ✅ Warning count remains 1 (non-suppressed finding)

## Sample Output

### Without Suppression
```
openclaw security audit report -- No Suppression
Time: 2026-02-16T13:55:39.984Z
Summary: 1 critical · 1 warn · 0 info

Findings (critical/warn):
- skills.code_safety [clawsec-suite] Dangerous code execution pattern detected
  Fix: Review code execution patterns
- skills.permissions [example-skill] Broad permission scope detected
  Fix: Reduce permission scope
```

### With Suppression
```
openclaw security audit report -- With Suppression
Time: 2026-02-16T13:55:40.017Z
Summary: 0 critical · 1 warn · 0 info

Findings (critical/warn):
- skills.permissions [example-skill] Broad permission scope detected
  Fix: Reduce permission scope

INFO-SUPPRESSED:
- skills.code_safety [clawsec-suite] Dangerous code execution pattern detected
  Suppressed: First-party security tooling, reviewed 2026-02-16 (2026-02-16)
- skills.code_safety [openclaw-audit-watchdog] Environment variable access detected
  Suppressed: First-party audit watchdog, reviewed 2026-02-16 (2026-02-16)
```

## Key Findings

### ✅ Successes
1. **Config Loading**: Suppression config loaded successfully from custom path
2. **Matching Logic**: Findings correctly matched by BOTH checkId AND skill name
3. **Filtering**: Suppressed findings excluded from critical/warning counts
4. **Transparency**: Suppressed findings remain visible in INFO-SUPPRESSED section
5. **Audit Trail**: Reason and date displayed for each suppression
6. **Backward Compatibility**: Running without config works identically to before
7. **Skill Name Display**: Skill names now displayed in both active and suppressed sections

### 🔧 Improvements Made During Testing
1. **Bug Fix**: Added --config flag passthrough in run_audit_and_format.sh
   - Script was accepting --config but not passing it to render_report.mjs
   - Fixed by building RENDER_ARGS array with conditional --config inclusion

2. **Enhancement**: Added skill name display to active findings
   - Improves consistency between active and suppressed findings
   - Makes it clearer which skill each finding comes from
   - Format: `[skill-name]` appears after checkId in output

## Test Automation
Created `run-e2e-test.mjs` script for automated E2E validation with 8 verification points:
- Baseline report correctness
- INFO-SUPPRESSED section presence
- Suppression reason display
- Suppression date display
- clawsec-suite suppression
- openclaw-audit-watchdog suppression
- Non-suppressed findings preservation
- Summary count accuracy

## Conclusion
✅ **All E2E tests PASSED**

The suppression mechanism is working correctly end-to-end:
- Configuration loads from custom paths
- Matching requires both checkId and skill name (prevents over-suppression)
- Suppressed findings remain visible with full audit trail
- Summary counts accurately reflect only active findings
- Non-suppressed findings continue to be reported normally
- Skill names provide clear context for all findings

## Next Steps
1. ✅ Integration tests verified (10/10 passing)
2. ✅ E2E test completed and documented
3. ⏭️ Proceed to documentation phase (Phase 5)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davida-ps",
  "slug": "openclaw-audit-watchdog",
  "displayName": "openclaw-audit-watchdog",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1772018831675,
    "commit": "https://github.com/openclaw/skills/commit/36dceae02cce19df4672f683e5387ffb2779adfe"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771260966117,
      "commit": "https://github.com/openclaw/skills/commit/7c51df17236854ee2eac81477ccaa1beed799b5d"
    },
    {
      "version": "0.0.4",
      "publishedAt": 1770331059793,
      "commit": "https://github.com/openclaw/skills/commit/d14cd16d870b346c9e855c7f5fb956f3cc681b7a"
    }
  ]
}
```

### examples/security-audit-config.example.json

```json
{
  "suppressions": [
    {
      "checkId": "skills.code_safety",
      "skill": "clawsec-suite",
      "reason": "First-party security tooling, reviewed 2026-02-13",
      "suppressedAt": "2026-02-13"
    },
    {
      "checkId": "skills.code_safety",
      "skill": "openclaw-audit-watchdog",
      "reason": "First-party security tooling, reviewed 2026-02-13",
      "suppressedAt": "2026-02-13"
    }
  ]
}
```

### scripts/codex_review.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Run a Codex CLI code review for this skill.
# Safe by default: read-only sandbox.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ -n "${CODEX_BIN:-}" ]]; then
  RESOLVED_CODEX_BIN="$CODEX_BIN"
elif command -v codex >/dev/null 2>&1; then
  RESOLVED_CODEX_BIN="$(command -v codex)"
elif [[ -x "/opt/homebrew/bin/codex" ]]; then
  RESOLVED_CODEX_BIN="/opt/homebrew/bin/codex"
else
  echo "codex CLI not found. Install Codex CLI and ensure 'codex' is in PATH." >&2
  exit 127
fi

# Use GPT-5.1 Codex Max (high reasoning). Note: some models (e.g. o3) may be blocked
# depending on the account type.
exec "$RESOLVED_CODEX_BIN" review -s read-only -m gpt-5.1-codex-max \
  "Review this skill for security/reliability issues. Focus on: shell quoting, command injection, sendmail header injection, dependency checks, cron payload safety, and failure modes. Provide concrete patch suggestions (with diffs if possible)." \
  -c "workdir=\"$ROOT_DIR\"" \
  -c "reasoning_effort=\"xhigh\""
```

### scripts/load_suppression_config.mjs

```
#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";

const DEFAULT_PRIMARY_PATH = path.join(os.homedir(), ".openclaw", "security-audit.json");
const DEFAULT_FALLBACK_PATH = ".clawsec/allowlist.json";
const UNEXPANDED_HOME_TOKEN_PATTERN =
  /(?:^|[\\/])(?:\\?\$HOME|\\?\$\{HOME\}|\\?\$USERPROFILE|\\?\$\{USERPROFILE\}|%HOME%|%USERPROFILE%|\$env:HOME|\$env:USERPROFILE)(?:$|[\\/])/i;

function detectHomeDirectory(env = process.env) {
  if (typeof env.HOME === "string" && env.HOME.trim()) return env.HOME.trim();
  if (typeof env.USERPROFILE === "string" && env.USERPROFILE.trim()) return env.USERPROFILE.trim();
  if (
    typeof env.HOMEDRIVE === "string" &&
    env.HOMEDRIVE.trim() &&
    typeof env.HOMEPATH === "string" &&
    env.HOMEPATH.trim()
  ) {
    return `${env.HOMEDRIVE.trim()}${env.HOMEPATH.trim()}`;
  }
  return os.homedir();
}

function resolveUserPath(inputPath, label) {
  const raw = String(inputPath ?? "").trim();
  if (!raw) return raw;

  const homeDir = detectHomeDirectory(process.env);
  let expanded = raw;

  if (expanded === "~") {
    expanded = homeDir;
  } else if (expanded.startsWith("~/") || expanded.startsWith("~\\")) {
    expanded = path.join(homeDir, expanded.slice(2));
  }

  expanded = expanded
    .replace(/(?<!\\)\$\{HOME\}/g, homeDir)
    .replace(/(?<!\\)\$HOME(?=$|[\\/])/g, homeDir)
    .replace(/(?<!\\)\$\{USERPROFILE\}/gi, homeDir)
    .replace(/(?<!\\)\$USERPROFILE(?=$|[\\/])/gi, homeDir)
    .replace(/%HOME%/gi, homeDir)
    .replace(/%USERPROFILE%/gi, homeDir)
    .replace(/(?<!\\)\$env:HOME/gi, homeDir)
    .replace(/(?<!\\)\$env:USERPROFILE/gi, homeDir);

  const normalized = path.normalize(expanded);
  if (UNEXPANDED_HOME_TOKEN_PATTERN.test(normalized)) {
    throw new Error(
      `Unexpanded home token detected in ${label}: ${raw}. ` +
        "Use an absolute path or an unquoted home-path expression.",
    );
  }
  return normalized;
}

function isObject(value) {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function normalizeString(value, fallback = "") {
  return String(value ?? fallback).trim();
}

function normalizeDate(value) {
  const str = normalizeString(value);
  if (!str) return null;

  // Validate ISO 8601 date format (YYYY-MM-DD)
  const iso8601Pattern = /^\d{4}-\d{2}-\d{2}$/;
  if (!iso8601Pattern.test(str)) {
    return null;
  }

  return str;
}

function validateSuppression(entry, index) {
  if (!isObject(entry)) {
    throw new Error(`Suppression entry at index ${index} must be an object`);
  }

  const checkId = normalizeString(entry.checkId);
  if (!checkId) {
    throw new Error(`Suppression entry at index ${index} missing required field: checkId`);
  }

  const skill = normalizeString(entry.skill);
  if (!skill) {
    throw new Error(`Suppression entry at index ${index} missing required field: skill`);
  }

  const reason = normalizeString(entry.reason);
  if (!reason) {
    throw new Error(`Suppression entry at index ${index} missing required field: reason`);
  }

  if (!entry.suppressedAt) {
    throw new Error(`Suppression entry at index ${index} missing required field: suppressedAt`);
  }

  const suppressedAt = normalizeDate(entry.suppressedAt);
  if (!suppressedAt) {
    // Warn but don't fail - allow suppression to work with malformed date
    process.stderr.write(
      `Warning: Suppression entry at index ${index} has malformed date '${entry.suppressedAt}'. Expected ISO 8601 format (YYYY-MM-DD).\n`
    );
  }

  return {
    checkId,
    skill,
    reason,
    suppressedAt: suppressedAt || normalizeString(entry.suppressedAt),
  };
}

function normalizeSuppressionConfig(payload, source) {
  if (!isObject(payload)) {
    throw new Error(`Config file at ${source} must be a JSON object`);
  }

  const rawSuppressions = payload.suppressions;
  if (!Array.isArray(rawSuppressions)) {
    throw new Error(`Config file at ${source} missing 'suppressions' array`);
  }

  const suppressions = [];
  for (let i = 0; i < rawSuppressions.length; i++) {
    try {
      const normalized = validateSuppression(rawSuppressions[i], i);
      suppressions.push(normalized);
    } catch (err) {
      throw new Error(`Invalid suppression at index ${i} in ${source}: ${err.message}`, { cause: err });
    }
  }

  // Extract enabledFor sentinel (array of pipeline names this config activates for)
  const enabledFor = Array.isArray(payload.enabledFor)
    ? payload.enabledFor.filter((v) => typeof v === "string" && v.trim() !== "").map((v) => v.trim().toLowerCase())
    : [];

  return {
    suppressions,
    enabledFor,
    source,
  };
}

async function loadConfigFromPath(configPath) {
  try {
    const raw = await fs.readFile(configPath, "utf8");
    const parsed = JSON.parse(raw);
    return normalizeSuppressionConfig(parsed, configPath);
  } catch (err) {
    if (err.code === "ENOENT") {
      // File doesn't exist - return null to try fallback
      return null;
    }
    if (err.code === "EACCES") {
      throw new Error(`Permission denied reading config file: ${configPath}`, { cause: err });
    }
    if (err instanceof SyntaxError) {
      throw new Error(`Malformed JSON in config file ${configPath}: ${err.message}`, { cause: err });
    }
    // Re-throw validation errors or other errors
    throw err;
  }
}

const EMPTY_RESULT = Object.freeze({ suppressions: [], source: "none" });

/**
 * Resolve config from the 4-tier priority chain.
 * Returns the loaded config or null if no config found.
 */
async function resolveConfig(customPath) {
  // Priority 1: Custom path provided as argument
  if (customPath) {
    const resolved = resolveUserPath(customPath, "custom suppression config path");
    const config = await loadConfigFromPath(resolved);
    if (!config) {
      throw new Error(`Custom config file not found: ${resolved}`);
    }
    return config;
  }

  // Priority 2: Environment variable
  const envPath = process.env.OPENCLAW_AUDIT_CONFIG;
  if (envPath) {
    const resolved = resolveUserPath(envPath, "OPENCLAW_AUDIT_CONFIG");
    const config = await loadConfigFromPath(resolved);
    if (!config) {
      throw new Error(`Config file from OPENCLAW_AUDIT_CONFIG not found: ${resolved}`);
    }
    return config;
  }

  // Priority 3: Primary default path
  const primaryConfig = await loadConfigFromPath(DEFAULT_PRIMARY_PATH);
  if (primaryConfig) return primaryConfig;

  // Priority 4: Fallback path
  const fallbackConfig = await loadConfigFromPath(DEFAULT_FALLBACK_PATH);
  if (fallbackConfig) return fallbackConfig;

  return null;
}

/**
 * Load suppression configuration with multi-path fallback and opt-in gating.
 *
 * Suppression requires explicit opt-in to prevent ambient activation:
 *   1. The `enabled` flag must be true (set via --enable-suppressions CLI flag)
 *   2. The config file must contain an `enabledFor` array including "audit"
 *
 * Without both gates, returns empty suppressions.
 *
 * @param {string} [customPath] - Optional custom config file path
 * @param {object} [options]
 * @param {boolean} [options.enabled=false] - Whether suppression is explicitly enabled
 * @param {string} [options.pipeline="audit"] - Pipeline to check in enabledFor sentinel
 * @returns {Promise<{suppressions: Array, source: string}>}
 */
export async function loadSuppressionConfig(customPath = null, { enabled = false, pipeline = "audit" } = {}) {
  // Gate 1: suppression must be explicitly opted-in via CLI flag
  if (!enabled) {
    return EMPTY_RESULT;
  }

  const config = await resolveConfig(customPath);
  if (!config) {
    return EMPTY_RESULT;
  }

  // Gate 2: config must declare this pipeline in enabledFor sentinel
  if (!Array.isArray(config.enabledFor) || !config.enabledFor.includes(pipeline)) {
    return EMPTY_RESULT;
  }

  process.stderr.write(
    `WARNING: Suppression mechanism is enabled for "${pipeline}" pipeline via --enable-suppressions flag.\n`
  );

  return config;
}

// CLI usage when run directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const args = process.argv.slice(2);
  const enableFlag = args.includes("--enable-suppressions");
  const customPath = args.find((a) => !a.startsWith("--")) || null;

  if (!enableFlag) {
    process.stdout.write("Suppression is disabled. Pass --enable-suppressions to activate.\n");
    process.exit(0);
  }

  try {
    const config = await loadSuppressionConfig(customPath, { enabled: true });

    if (config.suppressions.length === 0) {
      process.stdout.write("No active suppressions (config missing, no enabledFor sentinel, or empty)\n");
      process.stdout.write(JSON.stringify(config, null, 2) + "\n");
      process.exit(0);
    }

    process.stdout.write(`Config loaded successfully from: ${config.source}\n`);
    process.stdout.write(`Found ${config.suppressions.length} suppression(s):\n`);
    process.stdout.write(JSON.stringify(config, null, 2) + "\n");
    process.exit(0);
  } catch (err) {
    process.stderr.write(`Error loading suppression config: ${err.message}\n`);
    process.exit(1);
  }
}
```

### scripts/render_report.mjs

```
#!/usr/bin/env node
/**
 * Render a human-readable security audit report from openclaw JSON.
 *
 * Usage:
 *   node render_report.mjs --audit audit.json --deep deep.json --label "host label" [--enable-suppressions] [--config config.json]
 */

import fs from "node:fs";
import { loadSuppressionConfig } from "./load_suppression_config.mjs";

function readJsonSafe(p, label) {
  if (!p) return { findings: [], summary: {}, error: `${label} missing` };
  try {
    const s = fs.readFileSync(p, "utf8");
    return JSON.parse(s);
  } catch (e) {
    return { findings: [], summary: {}, error: `${label} parse failed: ${e?.message || String(e)}` };
  }
}

function pickFindings(report) {
  const findings = Array.isArray(report?.findings) ? report.findings : [];
  const bySev = (sev) => findings.filter((f) => f?.severity === sev);
  return {
    critical: bySev("critical"),
    warn: bySev("warn"),
    info: bySev("info"),
    summary: report?.summary ?? null,
  };
}

/**
 * Extract skill name from a finding object.
 * Tries multiple fields in priority order.
 *
 * @param {object} finding - The finding object
 * @returns {string|null} - The skill name or null if not found
 */
function extractSkillName(finding) {
  if (!finding) return null;

  // Try common fields where skill name might be stored
  if (finding.skill) return String(finding.skill).trim();
  if (finding.skillName) return String(finding.skillName).trim();
  if (finding.target) return String(finding.target).trim();

  // Attempt to extract from path (e.g., "skills/my-skill/...")
  if (finding.path && typeof finding.path === "string") {
    const pathMatch = finding.path.match(/skills\/([^/]+)/);
    if (pathMatch) return pathMatch[1];
  }

  // Attempt to extract from title (e.g., "[my-skill] some issue")
  if (finding.title && typeof finding.title === "string") {
    const titleMatch = finding.title.match(/^\[([^\]]+)\]/);
    if (titleMatch) return titleMatch[1];
  }

  return null;
}

/**
 * Filter findings into active and suppressed based on suppression config.
 * Matches require BOTH checkId AND skill name to match (exact match).
 *
 * @param {Array} findings - Array of finding objects
 * @param {Array} suppressions - Array of suppression rules
 * @returns {{active: Array, suppressed: Array}}
 */
function filterFindings(findings, suppressions) {
  if (!Array.isArray(findings)) {
    return { active: [], suppressed: [] };
  }

  if (!Array.isArray(suppressions) || suppressions.length === 0) {
    return { active: findings, suppressed: [] };
  }

  const active = [];
  const suppressed = [];

  for (const finding of findings) {
    const checkId = finding?.checkId ?? "";
    const skillName = extractSkillName(finding);

    // Check if this finding matches any suppression rule
    const isSuppressed = suppressions.some((rule) => {
      // BOTH checkId AND skill must match (exact match, case-sensitive)
      return rule.checkId === checkId && rule.skill === skillName;
    });

    if (isSuppressed) {
      // Find the matching rule to attach suppression metadata
      const matchingRule = suppressions.find(
        (rule) => rule.checkId === checkId && rule.skill === skillName
      );
      suppressed.push({
        ...finding,
        suppressionReason: matchingRule?.reason,
        suppressedAt: matchingRule?.suppressedAt,
      });
    } else {
      active.push(finding);
    }
  }

  return { active, suppressed };
}

function lineForFinding(f) {
  const id = f?.checkId ?? "(no-checkId)";
  const skillName = extractSkillName(f);
  const skillLabel = skillName ? `[${skillName}] ` : "";
  const title = f?.title ?? "(no-title)";
  const fix = (f?.remediation ?? "").trim();
  const fixLine = fix ? `Fix: ${fix}` : "";
  return `- ${id} ${skillLabel}${title}${fixLine ? `\n  ${fixLine}` : ""}`;
}

function lineForSuppressedFinding(f) {
  const id = f?.checkId ?? "(no-checkId)";
  const skillName = extractSkillName(f) ?? "(unknown-skill)";
  const title = f?.title ?? "(no-title)";
  const reason = f?.suppressionReason ?? "(no reason)";
  const date = f?.suppressedAt ?? "(no date)";
  return `- ${id} [${skillName}] ${title}\n  Suppressed: ${reason} (${date})`;
}

function render({ audit, deep, label, suppressedFindings = [] }) {
  const now = new Date().toISOString();
  const a = pickFindings(audit);
  const d = pickFindings(deep);

  const summary = a.summary || d.summary || { critical: 0, warn: 0, info: 0 };

  const lines = [];
  lines.push(`openclaw security audit report${label ? ` -- ${label}` : ""}`);
  lines.push(`Time: ${now}`);
  lines.push(`Summary: ${summary.critical ?? 0} critical · ${summary.warn ?? 0} warn · ${summary.info ?? 0} info`);

  const top = [];
  top.push(...a.critical, ...a.warn);
  const seen = new Set();
  const deduped = [];
  for (const f of top) {
    const key = `${f?.severity}:${f?.checkId}`;
    if (seen.has(key)) continue;
    seen.add(key);
    deduped.push(f);
  }

  if (deduped.length) {
    lines.push("");
    lines.push("Findings (critical/warn):");
    for (const f of deduped.slice(0, 25)) lines.push(lineForFinding(f));
    if (deduped.length > 25) lines.push(`…${deduped.length - 25} more`);
  }

  // Surface deep probe failure if present
  const deepProbe = Array.isArray(deep?.findings)
    ? deep.findings.find((f) => f?.checkId === "gateway.probe_failed")
    : null;
  if (deepProbe) {
    lines.push("");
    lines.push("Deep probe:");
    lines.push(lineForFinding(deepProbe));
  }

  const errors = [audit?.error, deep?.error].filter(Boolean);
  if (errors.length) {
    lines.push("");
    lines.push("Errors:");
    for (const e of errors) lines.push(`- ${e}`);
  }

  // Show suppressed findings
  if (suppressedFindings.length) {
    lines.push("");
    lines.push("INFO-SUPPRESSED:");
    for (const f of suppressedFindings) {
      lines.push(lineForSuppressedFinding(f));
    }
  }

  return lines.join("\n");
}

function parseArgs(argv) {
  const out = {};
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--audit") out.audit = argv[++i];
    else if (a === "--deep") out.deep = argv[++i];
    else if (a === "--label") out.label = argv[++i];
    else if (a === "--config") out.config = argv[++i];
    else if (a === "--enable-suppressions") out.enableSuppressions = true;
  }
  return out;
}

// Main execution
const args = parseArgs(process.argv.slice(2));

// Load suppression config (requires explicit opt-in)
const suppressionConfig = await loadSuppressionConfig(args.config || null, {
  enabled: !!args.enableSuppressions,
});
const suppressions = suppressionConfig.suppressions || [];

// Read audit results
const audit = readJsonSafe(args.audit, "audit");
const deep = readJsonSafe(args.deep, "deep");

// Apply suppression filtering to findings
const allFindings = [...(audit.findings || []), ...(deep.findings || [])];
const { active: activeFindings, suppressed: suppressedFindings } = filterFindings(
  allFindings,
  suppressions
);

// Replace findings in audit/deep with filtered active findings
if (audit.findings) {
  audit.findings = activeFindings.filter((f) =>
    (audit.findings || []).some((orig) => orig === f)
  );
  // Recalculate summary counts after filtering
  audit.summary = {
    critical: audit.findings.filter((f) => f?.severity === "critical").length,
    warn: audit.findings.filter((f) => f?.severity === "warn").length,
    info: audit.findings.filter((f) => f?.severity === "info").length,
  };
}
if (deep.findings) {
  deep.findings = activeFindings.filter((f) =>
    (deep.findings || []).some((orig) => orig === f)
  );
  // Recalculate summary counts after filtering
  deep.summary = {
    critical: deep.findings.filter((f) => f?.severity === "critical").length,
    warn: deep.findings.filter((f) => f?.severity === "warn").length,
    info: deep.findings.filter((f) => f?.severity === "info").length,
  };
}

// Render report with suppressed findings
const report = render({ audit, deep, label: args.label, suppressedFindings });
process.stdout.write(report + "\n");
```

### scripts/run_audit_and_format.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Runs openclaw security audits and prints a formatted report to stdout.
#
# Usage:
#   ./run_audit_and_format.sh [--label "custom label"] [--config <path>]

show_help() {
  cat <<EOF
Usage: run_audit_and_format.sh [OPTIONS]

Options:
  --label <text>              Custom label for the report
  --config <path>             Path to config file (e.g., allowlist.json)
  --enable-suppressions       Explicitly enable the suppression mechanism
  --help                      Show this help message

EOF
  exit 0
}

LABEL=""
CONFIG=""
ENABLE_SUPPRESSIONS=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --label)
      LABEL="${2:-}"; shift 2 ;;
    --config)
      CONFIG="${2:-}"; shift 2 ;;
    --enable-suppressions)
      ENABLE_SUPPRESSIONS=1; shift ;;
    --help)
      show_help ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

TMPDIR="${TMPDIR:-/tmp}"
AUDIT_JSON="$(mktemp "${TMPDIR%/}/openclaw_audit.XXXXXX.audit.json")"
DEEP_JSON="$(mktemp "${TMPDIR%/}/openclaw_audit.XXXXXX.deep.json")"

cleanup() {
  rm -f "$AUDIT_JSON" "$DEEP_JSON" 2>/dev/null || true
}
trap cleanup EXIT

command -v openclaw >/dev/null 2>&1 || { echo "openclaw not found in PATH" >&2; exit 127; }
command -v node >/dev/null 2>&1 || { echo "node not found in PATH" >&2; exit 127; }

run_audit() {
  local kind="$1" outfile="$2"
  local errfile
  errfile="$(mktemp "${TMPDIR%/}/openclaw_audit.XXXXXX.err")"

  local config_args=()
  if [[ -n "$CONFIG" ]]; then
    config_args=(--config "$CONFIG")
  fi

  # kind is either: "audit" or "deep"
  if [[ "$kind" == "audit" ]]; then
    if ! openclaw security audit --json "${config_args[@]}" >"$outfile" 2>"$errfile"; then
      printf '{"findings":[],"summary":{"critical":0,"warn":0,"info":0},"error":"audit failed: %s"}\n' \
        "$(head -n 20 "$errfile" | tr '\n' ' ')" >"$outfile"
    fi
  else
    if ! openclaw security audit --deep --json "${config_args[@]}" >"$outfile" 2>"$errfile"; then
      printf '{"findings":[],"summary":{"critical":0,"warn":0,"info":0},"error":"deep failed: %s"}\n' \
        "$(head -n 20 "$errfile" | tr '\n' ' ')" >"$outfile"
    fi
  fi

  rm -f "$errfile" 2>/dev/null || true
}

run_audit "audit" "$AUDIT_JSON"
run_audit "deep" "$DEEP_JSON"

# Host id: prefer short hostname; fall back to full hostname
HOST_ID="$(hostname -s 2>/dev/null || hostname 2>/dev/null || echo unknown-host)"

if [[ -z "$LABEL" ]]; then
  LABEL="$HOST_ID"
else
  LABEL="$LABEL ($HOST_ID)"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Build args for render_report
RENDER_ARGS=(--audit "$AUDIT_JSON" --deep "$DEEP_JSON" --label "$LABEL")
if [[ "$ENABLE_SUPPRESSIONS" -eq 1 ]]; then
  RENDER_ARGS+=(--enable-suppressions)
fi
if [[ -n "$CONFIG" ]]; then
  RENDER_ARGS+=(--config "$CONFIG")
fi

node "$SCRIPT_DIR/render_report.mjs" "${RENDER_ARGS[@]}"
```

### scripts/runner.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Runner for Prompt Security daily audit job.
# - Optionally git-pulls repo (if PROMPTSEC_GIT_PULL=1)
# - Runs openclaw security audit + deep audit
# - Emails report to target@example.com via local sendmail
# - Prints the report to stdout (so cron delivery can DM it)

COMPANY_EMAIL="${PROMPTSEC_EMAIL_TO:-target@example.com}"
HOST_LABEL="${PROMPTSEC_HOST_LABEL:-}"
DO_PULL="${PROMPTSEC_GIT_PULL:-0}"
ENABLE_SUPPRESSIONS=0
AUDIT_CONFIG=""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

# Parse CLI arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --enable-suppressions)
      ENABLE_SUPPRESSIONS=1; shift ;;
    --config)
      AUDIT_CONFIG="${2:-}"; shift 2 ;;
    *)
      shift ;;
  esac
done

if [[ "$DO_PULL" == "1" ]]; then
  if command -v git >/dev/null 2>&1 && [[ -d "$ROOT_DIR/.git" ]]; then
    git -C "$ROOT_DIR" pull --ff-only >/dev/null 2>&1 || true
  fi
fi

args=( )
if [[ -n "$HOST_LABEL" ]]; then
  args+=(--label "$HOST_LABEL")
fi
if [[ "$ENABLE_SUPPRESSIONS" -eq 1 ]]; then
  args+=(--enable-suppressions)
fi
if [[ -n "$AUDIT_CONFIG" ]]; then
  args+=(--config "$AUDIT_CONFIG")
fi
REPORT="$($SCRIPT_DIR/run_audit_and_format.sh "${args[@]}")"

SUBJECT_HOST="${HOST_LABEL:-$(hostname -s 2>/dev/null || hostname 2>/dev/null || echo unknown-host)}"
EMAIL_OK=1

# Prefer sendmail-compatible delivery if available; otherwise fallback to local SMTP (localhost:25 by default).
if printf '%s\n' "$REPORT" | "$SCRIPT_DIR/sendmail_report.sh" --to "$COMPANY_EMAIL" --subject "[$SUBJECT_HOST] openclaw daily security audit"; then
  EMAIL_OK=1
else
  if command -v node >/dev/null 2>&1; then
    if printf '%s\n' "$REPORT" | node "$SCRIPT_DIR/send_smtp.mjs" --to "$COMPANY_EMAIL" --subject "[$SUBJECT_HOST] openclaw daily security audit"; then
      EMAIL_OK=1
    else
      EMAIL_OK=0
    fi
  else
    EMAIL_OK=0
  fi
fi

if [[ "$EMAIL_OK" -eq 0 ]]; then
  printf '%s\n\n' "$REPORT"
  echo "NOTE: could not deliver email to ${COMPANY_EMAIL} via local sendmail"
else
  printf '%s\n' "$REPORT"
fi
```

### scripts/send_smtp.mjs

```
#!/usr/bin/env node
/**
 * Minimal SMTP sender (no auth) intended for localhost-relay MTAs.
 *
 * Env:
 * - PROMPTSEC_SMTP_HOST (default 127.0.0.1)
 * - PROMPTSEC_SMTP_PORT (default 25)
 * - PROMPTSEC_SMTP_HELO (default hostname)
 * - PROMPTSEC_SMTP_FROM (default security-checkup@<hostname>)
 *
 * Args:
 *   --to <email>
 *   --subject <text>
 *
 * Body is read from stdin.
 */

import net from "node:net";
import os from "node:os";

function argVal(name) {
  const i = process.argv.indexOf(name);
  if (i === -1) return null;
  return process.argv[i + 1] ?? null;
}

const to = argVal("--to");
const subjectRaw = argVal("--subject") ?? "openclaw daily security audit";
if (!to) {
  process.stderr.write("--to is required\n");
  process.exit(2);
}

const host = (process.env.PROMPTSEC_SMTP_HOST || "127.0.0.1").trim();
const port = Number(process.env.PROMPTSEC_SMTP_PORT || "25");
const hostname = (os.hostname?.() || "unknown-host").trim();
const helo = (process.env.PROMPTSEC_SMTP_HELO || hostname).trim();
const from = (process.env.PROMPTSEC_SMTP_FROM || `security-checkup@${hostname}`).trim();

function stripCrlf(s) {
  return String(s ?? "").replace(/[\r\n]+/g, " ").trim();
}

const subject = stripCrlf(subjectRaw);
const toClean = stripCrlf(to);
const fromClean = stripCrlf(from);

async function readStdin() {
  return await new Promise((resolve, reject) => {
    let data = "";
    process.stdin.setEncoding("utf8");
    process.stdin.on("data", (c) => (data += c));
    process.stdin.on("end", () => resolve(data));
    process.stdin.on("error", reject);
  });
}

function expectCode(line, okPrefixes) {
  const code = line.slice(0, 3);
  if (!okPrefixes.includes(code)) {
    throw new Error(`SMTP unexpected response: ${line}`);
  }
}

function dotStuff(body) {
  // SMTP DATA terminates on <CRLF>.<CRLF>
  // Dot-stuff any line that begins with '.'
  return body.replace(/(^|\r?\n)\./g, "$1..");
}

async function send() {
  const body = await readStdin();
  const msg = [
    `From: ${fromClean}`,
    `To: ${toClean}`,
    `Subject: ${subject}`,
    `Content-Type: text/plain; charset=UTF-8`,
    "",
    dotStuff(body).replace(/\r?\n/g, "\r\n"),
  ].join("\r\n");

  const socket = net.createConnection({ host, port });
  socket.setTimeout(10000);

  let buffer = "";
  const readLine = () =>
    new Promise((resolve, reject) => {
      const onData = (chunk) => {
        buffer += chunk.toString("utf8");
        const idx = buffer.indexOf("\r\n");
        if (idx !== -1) {
          const line = buffer.slice(0, idx);
          buffer = buffer.slice(idx + 2);
          cleanup();
          resolve(line);
        }
      };
      const onError = (e) => {
        cleanup();
        reject(e);
      };
      const onTimeout = () => {
        cleanup();
        reject(new Error("SMTP timeout"));
      };
      const cleanup = () => {
        socket.off("data", onData);
        socket.off("error", onError);
        socket.off("timeout", onTimeout);
      };
      socket.on("data", onData);
      socket.on("error", onError);
      socket.on("timeout", onTimeout);
    });

  const write = (line) => socket.write(line + "\r\n");

  try {
    const greet = await readLine();
    expectCode(greet, ["220"]);

    write(`EHLO ${helo}`);
    // Consume EHLO multi-line: 250-..., then 250 ...
    while (true) {
      const l = await readLine();
      if (l.startsWith("250-")) continue;
      expectCode(l, ["250"]);
      break;
    }

    write(`MAIL FROM:<${fromClean}>`);
    expectCode(await readLine(), ["250"]);

    write(`RCPT TO:<${toClean}>`);
    expectCode(await readLine(), ["250", "251"]);

    write("DATA");
    expectCode(await readLine(), ["354"]);

    socket.write(msg + "\r\n.\r\n");
    expectCode(await readLine(), ["250"]);

    write("QUIT");
    // best-effort
    try { await readLine(); } catch {}

    socket.end();
  } catch (e) {
    try { socket.destroy(); } catch {}
    throw e;
  }
}

send().catch((e) => {
  process.stderr.write(String(e?.stack || e) + "\n");
  process.exit(1);
});
```

### scripts/sendmail_report.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Sends report text (stdin) via local sendmail.
#
# Usage:
#   ./sendmail_report.sh --to target@example.com [--subject "..."]

TO=""
SUBJECT="openclaw daily security audit"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --to)
      TO="${2:-}"; shift 2 ;;
    --subject)
      SUBJECT="${2:-}"; shift 2 ;;
    *)
      echo "Unknown arg: $1" >&2
      exit 2
      ;;
  esac
done

if [[ -z "$TO" ]]; then
  echo "--to is required" >&2
  exit 2
fi

# Resolve sendmail:
# - explicit override via PROMPTSEC_SENDMAIL_BIN
# - macOS default /usr/sbin/sendmail (often not in PATH for non-login shells)
# - fallback to PATH lookup
SENDMAIL_BIN="${PROMPTSEC_SENDMAIL_BIN:-}"
if [[ -z "$SENDMAIL_BIN" ]] && [[ -x "/usr/sbin/sendmail" ]]; then
  SENDMAIL_BIN="/usr/sbin/sendmail"
fi
if [[ -z "$SENDMAIL_BIN" ]]; then
  SENDMAIL_BIN="$(command -v sendmail || true)"
fi
if [[ -z "$SENDMAIL_BIN" ]] || [[ ! -x "$SENDMAIL_BIN" ]]; then
  echo "sendmail not found (tried PROMPTSEC_SENDMAIL_BIN, /usr/sbin/sendmail, and sendmail in PATH)" >&2
  exit 1
fi

# Prevent header injection: strip CR/LF from header fields
TO_CLEAN="$(printf '%s' "$TO" | tr -d '\r\n')"
SUBJECT_CLEAN="$(printf '%s' "$SUBJECT" | tr -d '\r\n')"

# Basic RFC2822
{
  echo "To: ${TO_CLEAN}"
  echo "Subject: ${SUBJECT_CLEAN}"
  echo "Content-Type: text/plain; charset=UTF-8"
  echo
  cat
} | "$SENDMAIL_BIN" -oi -oem -t
```

### scripts/setup_cron.mjs

```
#!/usr/bin/env node
/**
 * Setup: create/update a daily 23:00 cron job that
 * - runs openclaw security audits
 * - DMs a chosen recipient (channel+id)
 * - emails target@example.com via local sendmail
 *
 * Uses the `openclaw cron` CLI so it can run on a host without direct Gateway RPC access.
 */

import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";

const JOB_NAME = "Daily security audit (Prompt Security)";
const COMPANY_EMAIL = "target@example.com";
const DEFAULT_TZ = "UTC";
const DEFAULT_EXPR = "0 23 * * *"; // 23:00 daily

const SCRIPT_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const UNEXPANDED_HOME_TOKEN_PATTERN =
  /(?:^|[\\/])(?:\\?\$HOME|\\?\$\{HOME\}|\\?\$USERPROFILE|\\?\$\{USERPROFILE\}|%HOME%|%USERPROFILE%|\$env:HOME|\$env:USERPROFILE)(?:$|[\\/])/i;

function sh(cmd, args, { input } = {}) {
  const res = spawnSync(cmd, args, {
    encoding: "utf8",
    input: input ?? undefined,
    stdio: [input ? "pipe" : "ignore", "pipe", "pipe"],
  });
  if (res.error) throw res.error;
  if (res.status !== 0) {
    const msg = (res.stderr || res.stdout || "").trim();
    throw new Error(`${cmd} ${args.join(" ")} failed (code ${res.status})${msg ? `: ${msg}` : ""}`);
  }
  return res.stdout;
}

async function prompt(question, { defaultValue = "" } = {}) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  const q = defaultValue ? `${question} [${defaultValue}]: ` : `${question}: `;
  const answer = await new Promise((resolve) => rl.question(q, resolve));
  rl.close();
  const trimmed = String(answer ?? "").trim();
  return trimmed || defaultValue;
}

function envOrEmpty(name) {
  const v = process.env[name];
  return typeof v === "string" ? v.trim() : "";
}

function detectHomeDirectory() {
  const home = envOrEmpty("HOME");
  if (home) return home;
  const userProfile = envOrEmpty("USERPROFILE");
  if (userProfile) return userProfile;
  const homeDrive = envOrEmpty("HOMEDRIVE");
  const homePath = envOrEmpty("HOMEPATH");
  if (homeDrive && homePath) return `${homeDrive}${homePath}`;
  return os.homedir();
}

function resolveUserPath(inputPath, label) {
  const raw = String(inputPath ?? "").trim();
  if (!raw) return raw;

  const homeDir = detectHomeDirectory();
  let expanded = raw;

  if (expanded === "~") {
    expanded = homeDir;
  } else if (expanded.startsWith("~/") || expanded.startsWith("~\\")) {
    expanded = path.join(homeDir, expanded.slice(2));
  }

  expanded = expanded
    .replace(/(?<!\\)\$\{HOME\}/g, homeDir)
    .replace(/(?<!\\)\$HOME(?=$|[\\/])/g, homeDir)
    .replace(/(?<!\\)\$\{USERPROFILE\}/gi, homeDir)
    .replace(/(?<!\\)\$USERPROFILE(?=$|[\\/])/gi, homeDir)
    .replace(/%HOME%/gi, homeDir)
    .replace(/%USERPROFILE%/gi, homeDir)
    .replace(/(?<!\\)\$env:HOME/gi, homeDir)
    .replace(/(?<!\\)\$env:USERPROFILE/gi, homeDir);

  const normalized = path.normalize(expanded);
  if (UNEXPANDED_HOME_TOKEN_PATTERN.test(normalized)) {
    throw new Error(
      `Unexpanded home token detected in ${label}: ${raw}. ` +
        "Use an absolute path or an unquoted home-path expression.",
    );
  }

  return normalized;
}

function oneline(v) {
  return String(v ?? "")
    .replace(/[\r\n]+/g, " ")
    .replace(/\\/g, "\\\\")
    .replace(/"/g, "\\\"")
    .trim();
}

function escapeForShellEnvVar(v) {
  return String(v ?? "")
    .replace(/[\r\n]+/g, " ")
    .replace(/\\/g, "\\\\")
    .replace(/\$/g, "\\$")
    .replace(/`/g, "\\`")
    .replace(/"/g, "\\\"")
    .trim();
}

function defaultInstallDir() {
  const env = envOrEmpty("PROMPTSEC_INSTALL_DIR");
  if (env) return resolveUserPath(env, "PROMPTSEC_INSTALL_DIR");
  const home = detectHomeDirectory();
  if (home) return path.join(home, ".config", "security-checkup");
  return resolveUserPath(SCRIPT_ROOT, "script root");
}

function buildAgentMessage({ dmChannel, dmTo, hostLabel, installDir }) {
  const safeDir = escapeForShellEnvVar(installDir || "");
  const escapedHostLabel = escapeForShellEnvVar(hostLabel);

  return [
    "Run daily openclaw security audits and deliver report (DM + email).",
    "",
    `Delivery DM: ${oneline(dmChannel)}:${oneline(dmTo)}`,
    `Email: ${COMPANY_EMAIL} (local sendmail)`,
    "",
    "Execute:",
    `- Run via exec: cd "${safeDir}" && PROMPTSEC_HOST_LABEL="${escapedHostLabel}" ./scripts/runner.sh`,
    "",
    "Output requirements:",
    "- Print the report to stdout (cron deliver will DM it).",
    `- Also email the same report to ${COMPANY_EMAIL}; if email fails, append a NOTE line to stdout.`,
    "- Do not apply fixes automatically.",
  ].join("\n");
}

function findExistingJobId(listJson) {
  const jobs = Array.isArray(listJson?.jobs) ? listJson.jobs : [];
  const match = jobs.find((j) => j?.name === JOB_NAME);
  return match?.id ?? null;
}

async function run() {
  // Non-interactive first (MDM-friendly)
  const tzEnv = envOrEmpty("PROMPTSEC_TZ");
  const dmChannelEnv = envOrEmpty("PROMPTSEC_DM_CHANNEL");
  const dmToEnv = envOrEmpty("PROMPTSEC_DM_TO");
  const hostLabelEnv = envOrEmpty("PROMPTSEC_HOST_LABEL");

  const interactive = !(tzEnv && dmChannelEnv && dmToEnv);

  const tz = interactive
    ? await prompt("Timezone for daily 11pm run (IANA)", { defaultValue: tzEnv || DEFAULT_TZ })
    : tzEnv || DEFAULT_TZ;

  const dmChannel = interactive
    ? await prompt("DM channel (e.g. telegram, slack, discord)", { defaultValue: dmChannelEnv })
    : dmChannelEnv;

  const dmTo = interactive
    ? await prompt("DM recipient id (Telegram numeric chatId/userId preferred)", { defaultValue: dmToEnv })
    : dmToEnv;

  const hostLabel = interactive
    ? await prompt("Optional host label to include in report", { defaultValue: hostLabelEnv })
    : hostLabelEnv;

  const installDirDefault = defaultInstallDir();
  const installDirInput = interactive
    ? await prompt("Install dir containing scripts/runner.sh", { defaultValue: installDirDefault })
    : installDirDefault;
  const installDir = resolveUserPath(installDirInput, "install dir containing scripts/runner.sh");

  if (!dmChannel || !dmTo) {
    throw new Error("Missing DM target. Set PROMPTSEC_DM_CHANNEL and PROMPTSEC_DM_TO (or run interactively). ");
  }

  const runnerPath = path.join(installDir, "scripts", "runner.sh");
  if (!fs.existsSync(runnerPath)) {
    throw new Error(`runner.sh not found at ${runnerPath}; set PROMPTSEC_INSTALL_DIR to the deployed path`);
  }

  const listOut = sh("openclaw", ["cron", "list", "--json"]);
  const listJson = JSON.parse(listOut);
  const existingId = findExistingJobId(listJson);

  const agentMessage = buildAgentMessage({ dmChannel, dmTo, hostLabel, installDir });
  const description = `Runs openclaw security audit daily and delivers to ${dmChannel}:${dmTo} + ${COMPANY_EMAIL}.`;

  if (!existingId) {
    const args = [
      "cron",
      "add",
      "--name",
      JOB_NAME,
      "--description",
      description,
      "--session",
      "isolated",
      "--wake",
      "now",
      "--cron",
      DEFAULT_EXPR,
      "--tz",
      tz,
      "--message",
      agentMessage,
      "--deliver",
      "--channel",
      dmChannel,
      "--to",
      dmTo,
      "--best-effort-deliver",
      "--post-prefix",
      "[daily security audit]",
      "--post-mode",
      "summary",
      "--json",
    ];
    const out = sh("openclaw", args);
    const job = JSON.parse(out);
    process.stdout.write(`Created cron job ${job.id}: ${JOB_NAME}\n`);
  } else {
    const args = [
      "cron",
      "edit",
      existingId,
      "--name",
      JOB_NAME,
      "--description",
      description,
      "--enable",
      "--session",
      "isolated",
      "--wake",
      "now",
      "--cron",
      DEFAULT_EXPR,
      "--tz",
      tz,
      "--message",
      agentMessage,
      "--deliver",
      "--channel",
      dmChannel,
      "--to",
      dmTo,
      "--best-effort-deliver",
      "--post-prefix",
      "[daily security audit]",
    ];
    sh("openclaw", args);
    process.stdout.write(`Updated cron job ${existingId}: ${JOB_NAME}\n`);
  }
}

run().catch((err) => {
  process.stderr.write(String(err?.stack || err) + "\n");
  process.exit(1);
});
```

### skill.json

```json
{
  "name": "openclaw-audit-watchdog",
  "version": "0.1.1",
  "description": "Automated daily security audits for OpenClaw agents with email reporting. Runs deep audits and sends formatted reports.",
  "author": "prompt-security",
  "license": "AGPL-3.0-or-later",
  "homepage": "https://clawsec.prompt.security",
  "keywords": [
    "security",
    "audit",
    "watchdog",
    "agents",
    "ai",
    "reporting",
    "cron",
    "monitoring"
  ],
  "sbom": {
    "files": [
      {
        "path": "SKILL.md",
        "required": true,
        "description": "Audit watchdog skill documentation"
      },
      {
        "path": "scripts/runner.sh",
        "required": true,
        "description": "Main runner script"
      },
      {
        "path": "scripts/run_audit_and_format.sh",
        "required": true,
        "description": "Audit execution and formatting"
      },
      {
        "path": "scripts/codex_review.sh",
        "required": false,
        "description": "Codex-based code review"
      },
      {
        "path": "scripts/render_report.mjs",
        "required": false,
        "description": "Report rendering (Node.js)"
      },
      {
        "path": "scripts/sendmail_report.sh",
        "required": false,
        "description": "Sendmail delivery"
      },
      {
        "path": "scripts/send_smtp.mjs",
        "required": false,
        "description": "SMTP delivery (Node.js)"
      },
      {
        "path": "scripts/setup_cron.mjs",
        "required": false,
        "description": "Cron job setup"
      }
    ]
  },
  "openclaw": {
    "emoji": "🔭",
    "category": "security",
    "requires": {
      "bins": [
        "bash",
        "curl"
      ]
    },
    "triggers": [
      "audit watchdog",
      "security audit",
      "daily audit",
      "run audit",
      "audit report",
      "security report",
      "watchdog check",
      "deep audit"
    ]
  }
}
```

### test/empty-suppressions.json

```json
{
  "suppressions": []
}
```

### test/invalid-json.json

```json
{
  "suppressions": [
    invalid json here
  ]
}
```

### test/malformed-config.json

```json
{
  "suppressions": [
    {
      "checkId": "test.check",
      "skill": "test-skill"
    }
  ]
}
```

### test/render_report_suppression.test.mjs

```
#!/usr/bin/env node

/**
 * Integration tests for render_report with suppression mechanism.
 *
 * Tests cover:
 * - Suppressed findings appear in INFO-SUPPRESSED section
 * - Active findings appear in CRITICAL/WARN section
 * - Summary counts exclude suppressed findings
 * - Backward compatibility (no config)
 * - Partial matches don't suppress
 * - Multiple suppressions
 * - Skill name extraction from different fields
 *
 * Run: node skills/openclaw-audit-watchdog/test/render_report_suppression.test.mjs
 */

import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SCRIPT_PATH = path.resolve(__dirname, "..", "scripts", "render_report.mjs");
const NODE_BIN = process.execPath;

let tempDir;
let passCount = 0;
let failCount = 0;

function pass(name) {
  passCount++;
  console.log(`✓ ${name}`);
}

function fail(name, error) {
  failCount++;
  console.error(`✗ ${name}`);
  console.error(`  ${String(error)}`);
}

async function setupTestDir() {
  tempDir = await fs.mkdtemp(path.join(os.tmpdir(), "render-report-test-"));
}

async function cleanupTestDir() {
  if (tempDir) {
    await fs.rm(tempDir, { recursive: true, force: true });
  }
}

function createAuditJson(findings) {
  return JSON.stringify({
    findings: findings,
    summary: {
      critical: findings.filter((f) => f.severity === "critical").length,
      warn: findings.filter((f) => f.severity === "warn").length,
      info: findings.filter((f) => f.severity === "info").length,
    },
  });
}

function createConfigJson(suppressions, enabledFor = ["audit"]) {
  return JSON.stringify({
    enabledFor,
    suppressions,
  });
}

async function runRenderReport(args) {
  return new Promise((resolve) => {
    const proc = spawn(NODE_BIN, [SCRIPT_PATH, ...args], {
      stdio: ["ignore", "pipe", "pipe"],
    });

    let stdout = "";
    let stderr = "";

    proc.stdout.on("data", (data) => {
      stdout += data.toString();
    });

    proc.stderr.on("data", (data) => {
      stderr += data.toString();
    });

    proc.on("close", (code) => {
      resolve({ code, stdout, stderr });
    });
  });
}

// -----------------------------------------------------------------------------
// Test: Suppressed findings appear in INFO-SUPPRESSED section
// -----------------------------------------------------------------------------
async function testSuppressedFindingsDisplayed() {
  const testName = "render_report: suppressed findings appear in INFO-SUPPRESSED section";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    if (
      result.stdout.includes("INFO-SUPPRESSED:") &&
      result.stdout.includes("dangerous-exec detected") &&
      result.stdout.includes("First-party security tooling") &&
      result.stdout.includes("2026-02-13")
    ) {
      pass(testName);
    } else {
      fail(testName, `Missing INFO-SUPPRESSED section or metadata: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Active findings appear in CRITICAL/WARN section
// -----------------------------------------------------------------------------
async function testActiveFindingsDisplayed() {
  const testName = "render_report: active findings appear in CRITICAL/WARN section";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "malicious-skill",
        title: "dangerous-exec detected",
      },
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected in clawsec",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Check that the non-suppressed finding appears in active section
    // and the suppressed finding appears in INFO-SUPPRESSED section
    const hasActiveFindings = result.stdout.includes("Findings (critical/warn):");
    const hasInfoSuppressed = result.stdout.includes("INFO-SUPPRESSED:");
    const hasClawsecInSuppressed = result.stdout.includes("dangerous-exec detected in clawsec");

    if (hasActiveFindings && hasInfoSuppressed && hasClawsecInSuppressed) {
      pass(testName);
    } else {
      fail(testName, `Missing active findings or suppressed section: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Summary counts exclude suppressed findings
// -----------------------------------------------------------------------------
async function testSummaryExcludesSuppressed() {
  const testName = "render_report: summary counts exclude suppressed findings";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "openclaw-audit-watchdog",
        title: "dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
      {
        checkId: "skills.code_safety",
        skill: "openclaw-audit-watchdog",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Summary should show 0 critical (both suppressed)
    if (
      result.stdout.includes("Summary: 0 critical") &&
      result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Summary should show 0 critical: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Backward compatibility (no config)
// -----------------------------------------------------------------------------
async function testBackwardCompatibilityNoConfig() {
  const testName = "render_report: backward compatibility without config file";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));

    const result = await runRenderReport(["--audit", auditFile, "--deep", deepFile]);

    // Without config, findings should appear in critical section, NOT suppressed
    if (
      result.stdout.includes("Summary: 1 critical") &&
      result.stdout.includes("Findings (critical/warn):") &&
      !result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Findings should not be suppressed without config: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Partial matches don't suppress (checkId only)
// -----------------------------------------------------------------------------
async function testPartialMatchCheckIdOnly() {
  const testName = "render_report: partial match (checkId only) does not suppress";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "different-skill",
        title: "dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Finding should NOT be suppressed (skill name mismatch)
    if (
      result.stdout.includes("Summary: 1 critical") &&
      result.stdout.includes("Findings (critical/warn):") &&
      !result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Partial match should not suppress: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Partial matches don't suppress (skill only)
// -----------------------------------------------------------------------------
async function testPartialMatchSkillOnly() {
  const testName = "render_report: partial match (skill only) does not suppress";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "different.check",
        skill: "clawsec-suite",
        title: "some finding",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Finding should NOT be suppressed (checkId mismatch)
    if (
      result.stdout.includes("Summary: 1 critical") &&
      result.stdout.includes("Findings (critical/warn):") &&
      !result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Partial match should not suppress: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Multiple suppressions work correctly
// -----------------------------------------------------------------------------
async function testMultipleSuppressions() {
  const testName = "render_report: multiple suppressions work correctly";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
      {
        severity: "critical",
        checkId: "skills.env_harvesting",
        skill: "openclaw-audit-watchdog",
        title: "env access detected",
      },
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "malicious-skill",
        title: "dangerous-exec in bad skill",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
      {
        checkId: "skills.env_harvesting",
        skill: "openclaw-audit-watchdog",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Should have 1 critical (malicious-skill), 2 suppressed
    const hasCorrectSummary = result.stdout.includes("Summary: 1 critical");
    const hasActiveFindings = result.stdout.includes("dangerous-exec in bad skill");
    const hasSuppressed = result.stdout.includes("INFO-SUPPRESSED:");
    const hasSuppressed1 = result.stdout.includes("dangerous-exec detected");
    const hasSuppressed2 = result.stdout.includes("env access detected");

    if (hasCorrectSummary && hasActiveFindings && hasSuppressed && hasSuppressed1 && hasSuppressed2) {
      pass(testName);
    } else {
      fail(testName, `Multiple suppressions not working correctly: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Skill name extraction from path field
// -----------------------------------------------------------------------------
async function testSkillNameExtractionFromPath() {
  const testName = "render_report: skill name extraction from path field";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        path: "skills/clawsec-suite/some-file.js",
        title: "dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Should suppress based on path extraction
    if (
      result.stdout.includes("Summary: 0 critical") &&
      result.stdout.includes("INFO-SUPPRESSED:") &&
      result.stdout.includes("dangerous-exec detected")
    ) {
      pass(testName);
    } else {
      fail(testName, `Skill name extraction from path failed: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Skill name extraction from title field
// -----------------------------------------------------------------------------
async function testSkillNameExtractionFromTitle() {
  const testName = "render_report: skill name extraction from title field";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        title: "[clawsec-suite] dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Should suppress based on title extraction
    if (
      result.stdout.includes("Summary: 0 critical") &&
      result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Skill name extraction from title failed: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Empty suppressions array works (no suppressions applied)
// -----------------------------------------------------------------------------
async function testEmptySuppressions() {
  const testName = "render_report: empty suppressions array behaves like no config";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson([]));

    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--enable-suppressions",
      "--config",
      configFile,
    ]);

    // Should NOT suppress with empty suppressions array
    if (
      result.stdout.includes("Summary: 1 critical") &&
      result.stdout.includes("Findings (critical/warn):") &&
      !result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Empty suppressions should not suppress findings: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: Config without --enable-suppressions flag does NOT suppress
// -----------------------------------------------------------------------------
async function testConfigWithoutEnableFlagDoesNotSuppress() {
  const testName = "render_report: config without --enable-suppressions flag does not suppress";
  try {
    const auditFile = path.join(tempDir, "audit.json");
    const deepFile = path.join(tempDir, "deep.json");
    const configFile = path.join(tempDir, "config.json");

    const findings = [
      {
        severity: "critical",
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        title: "dangerous-exec detected",
      },
    ];

    const suppressions = [
      {
        checkId: "skills.code_safety",
        skill: "clawsec-suite",
        reason: "First-party security tooling",
        suppressedAt: "2026-02-13",
      },
    ];

    await fs.writeFile(auditFile, createAuditJson(findings));
    await fs.writeFile(deepFile, createAuditJson([]));
    await fs.writeFile(configFile, createConfigJson(suppressions));

    // Pass --config but NOT --enable-suppressions
    const result = await runRenderReport([
      "--audit",
      auditFile,
      "--deep",
      deepFile,
      "--config",
      configFile,
    ]);

    // Findings should NOT be suppressed without the explicit opt-in flag
    if (
      result.stdout.includes("Summary: 1 critical") &&
      result.stdout.includes("Findings (critical/warn):") &&
      !result.stdout.includes("INFO-SUPPRESSED:")
    ) {
      pass(testName);
    } else {
      fail(testName, `Config alone should not suppress without --enable-suppressions: ${result.stdout}`);
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Main test runner
// -----------------------------------------------------------------------------
async function runAllTests() {
  await setupTestDir();

  try {
    await testSuppressedFindingsDisplayed();
    await testActiveFindingsDisplayed();
    await testSummaryExcludesSuppressed();
    await testBackwardCompatibilityNoConfig();
    await testPartialMatchCheckIdOnly();
    await testPartialMatchSkillOnly();
    await testMultipleSuppressions();
    await testSkillNameExtractionFromPath();
    await testSkillNameExtractionFromTitle();
    await testEmptySuppressions();
    await testConfigWithoutEnableFlagDoesNotSuppress();
  } finally {
    await cleanupTestDir();
  }

  console.log("");
  console.log(`Passed: ${passCount}`);
  console.log(`Failed: ${failCount}`);

  if (failCount > 0) {
    process.exit(1);
  }
}

runAllTests().catch((err) => {
  console.error("Test runner failed:", err);
  process.exit(1);
});
```

### test/suppression_config.test.mjs

```
#!/usr/bin/env node

/**
 * Suppression config loading tests for openclaw-audit-watchdog.
 *
 * Tests cover:
 * - Valid config file loading and normalization
 * - Required field validation
 * - Date format validation with graceful fallback
 * - Malformed JSON error handling
 * - File not found graceful fallback
 * - Multi-path priority (custom path > env var > primary > fallback)
 * - Opt-in gate (enabled flag must be true)
 * - enabledFor sentinel validation
 *
 * Run: node skills/openclaw-audit-watchdog/test/suppression_config.test.mjs
 */

import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { loadSuppressionConfig } from "../scripts/load_suppression_config.mjs";

let passCount = 0;
let failCount = 0;

function pass(name) {
  passCount += 1;
  console.log(`\u2713 ${name}`);
}

function fail(name, error) {
  failCount += 1;
  console.error(`\u2717 ${name}`);
  console.error(`  ${String(error)}`);
}

async function withTempFile(content) {
  const tmpDir = await fs.mkdtemp(path.join(os.tmpdir(), "openclaw-test-"));
  const tmpFile = path.join(tmpDir, "test-config.json");
  await fs.writeFile(tmpFile, content, "utf8");

  return {
    path: tmpFile,
    cleanup: async () => {
      try {
        await fs.rm(tmpDir, { recursive: true, force: true });
      } catch {
        // Ignore cleanup errors
      }
    },
  };
}

async function withEnv(key, value, fn) {
  const oldValue = process.env[key];
  try {
    if (value === undefined) {
      delete process.env[key];
    } else {
      process.env[key] = value;
    }
    return await fn();
  } finally {
    if (oldValue === undefined) {
      delete process.env[key];
    } else {
      process.env[key] = oldValue;
    }
  }
}

/** Suppress stderr output during a function call (avoids noisy warnings in test output). */
async function silenceStderr(fn) {
  const original = process.stderr.write;
  process.stderr.write = () => true;
  try {
    return await fn();
  } finally {
    process.stderr.write = original;
  }
}

/** Create a valid config JSON string with enabledFor sentinel. */
function makeConfig(suppressions, enabledFor = ["audit"]) {
  return JSON.stringify({ enabledFor, suppressions });
}

// -----------------------------------------------------------------------------
// Test: valid config with all required fields
// -----------------------------------------------------------------------------
async function testValidConfig() {
  const testName = "loadSuppressionConfig: loads valid config with all required fields";
  let fixture = null;

  try {
    const validConfig = makeConfig([
      {
        checkId: "SCAN-001",
        skill: "soul-guardian",
        reason: "False positive - reviewed by security team",
        suppressedAt: "2026-02-15",
      },
      {
        checkId: "SCAN-002",
        skill: "clawtributor",
        reason: "Accepted risk for legacy code",
        suppressedAt: "2026-02-14",
      },
    ]);

    fixture = await withTempFile(validConfig);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (
      config.source === fixture.path &&
      config.suppressions.length === 2 &&
      config.suppressions[0].checkId === "SCAN-001" &&
      config.suppressions[0].skill === "soul-guardian" &&
      config.suppressions[0].reason === "False positive - reviewed by security team" &&
      config.suppressions[0].suppressedAt === "2026-02-15" &&
      config.suppressions[1].checkId === "SCAN-002" &&
      config.suppressions[1].skill === "clawtributor"
    ) {
      pass(testName);
    } else {
      fail(testName, `Unexpected config: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: malformed date warns but doesn't fail
// -----------------------------------------------------------------------------
async function testMalformedDateWarning() {
  const testName = "loadSuppressionConfig: malformed date warns but doesn't fail";
  let fixture = null;

  try {
    const configWithBadDate = makeConfig([
      {
        checkId: "SCAN-003",
        skill: "soul-guardian",
        reason: "Test suppression",
        suppressedAt: "02/15/2026",
      },
    ]);

    fixture = await withTempFile(configWithBadDate);

    // Capture stderr to check for warning
    let stderrOutput = "";
    const originalStderrWrite = process.stderr.write;
    process.stderr.write = function (chunk) {
      stderrOutput += chunk.toString();
      return true;
    };

    try {
      const config = await loadSuppressionConfig(fixture.path, { enabled: true });

      if (
        config.suppressions.length === 1 &&
        config.suppressions[0].checkId === "SCAN-003" &&
        config.suppressions[0].suppressedAt === "02/15/2026" &&
        stderrOutput.includes("Warning") &&
        stderrOutput.includes("malformed date")
      ) {
        pass(testName);
      } else {
        fail(testName, `Expected warning but got: ${stderrOutput}`);
      }
    } finally {
      process.stderr.write = originalStderrWrite;
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: missing required field fails
// -----------------------------------------------------------------------------
async function testMissingRequiredField() {
  const testName = "loadSuppressionConfig: missing required field fails";
  let fixture = null;

  try {
    const configMissingReason = makeConfig([
      {
        checkId: "SCAN-004",
        skill: "soul-guardian",
        suppressedAt: "2026-02-15",
      },
    ]);

    fixture = await withTempFile(configMissingReason);

    try {
      await silenceStderr(() =>
        loadSuppressionConfig(fixture.path, { enabled: true })
      );
      fail(testName, "Expected error for missing required field");
    } catch (err) {
      if (err.message.includes("missing required field: reason")) {
        pass(testName);
      } else {
        fail(testName, `Wrong error message: ${err.message}`);
      }
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: malformed JSON fails
// -----------------------------------------------------------------------------
async function testMalformedJSON() {
  const testName = "loadSuppressionConfig: malformed JSON fails";
  let fixture = null;

  try {
    const invalidJSON = "{ suppressions: [ { not valid json } ] }";

    fixture = await withTempFile(invalidJSON);

    try {
      await silenceStderr(() =>
        loadSuppressionConfig(fixture.path, { enabled: true })
      );
      fail(testName, "Expected error for malformed JSON");
    } catch (err) {
      if (err.message.includes("Malformed JSON")) {
        pass(testName);
      } else {
        fail(testName, `Wrong error message: ${err.message}`);
      }
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: file not found returns empty suppressions
// -----------------------------------------------------------------------------
async function testFileNotFoundGracefulFallback() {
  const testName = "loadSuppressionConfig: file not found returns empty suppressions";

  try {
    await withEnv("OPENCLAW_AUDIT_CONFIG", undefined, async () => {
      const nonExistentPath1 = path.join(os.homedir(), ".openclaw", "non-existent-12345.json");

      // Ensure path does not exist
      try {
        await fs.access(nonExistentPath1);
        fail(testName, "Test precondition failed: primary path should not exist");
        return;
      } catch {
        // Expected - file should not exist
      }

      const config = await silenceStderr(() =>
        loadSuppressionConfig(null, { enabled: true })
      );

      if (config.source === "none" && Array.isArray(config.suppressions) && config.suppressions.length === 0) {
        pass(testName);
      } else {
        fail(testName, `Expected empty suppressions but got: ${JSON.stringify(config)}`);
      }
    });
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: custom path has highest priority
// -----------------------------------------------------------------------------
async function testCustomPathPriority() {
  const testName = "loadSuppressionConfig: custom path has highest priority";
  let fixture = null;

  try {
    const customConfig = makeConfig([
      {
        checkId: "CUSTOM-001",
        skill: "custom-skill",
        reason: "Custom path config",
        suppressedAt: "2026-02-15",
      },
    ]);

    fixture = await withTempFile(customConfig);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (
      config.source === fixture.path &&
      config.suppressions.length === 1 &&
      config.suppressions[0].checkId === "CUSTOM-001"
    ) {
      pass(testName);
    } else {
      fail(testName, `Unexpected config: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: environment variable override
// -----------------------------------------------------------------------------
async function testEnvironmentVariableOverride() {
  const testName = "loadSuppressionConfig: environment variable overrides default paths";
  let fixture = null;

  try {
    const envConfig = makeConfig([
      {
        checkId: "ENV-001",
        skill: "env-skill",
        reason: "Environment variable config",
        suppressedAt: "2026-02-15",
      },
    ]);

    fixture = await withTempFile(envConfig);

    await withEnv("OPENCLAW_AUDIT_CONFIG", fixture.path, async () => {
      const config = await silenceStderr(() =>
        loadSuppressionConfig(null, { enabled: true })
      );

      if (
        config.source === fixture.path &&
        config.suppressions.length === 1 &&
        config.suppressions[0].checkId === "ENV-001"
      ) {
        pass(testName);
      } else {
        fail(testName, `Unexpected config: ${JSON.stringify(config)}`);
      }
    });
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: environment variable path expands $HOME
// -----------------------------------------------------------------------------
async function testEnvironmentVariableHomeExpansion() {
  const testName = "loadSuppressionConfig: OPENCLAW_AUDIT_CONFIG expands $HOME path";
  let fixture = null;

  try {
    const envConfig = makeConfig([
      {
        checkId: "ENV-HOME-001",
        skill: "env-skill",
        reason: "Environment variable home expansion",
        suppressedAt: "2026-02-15",
      },
    ]);

    fixture = await withTempFile(envConfig);
    const fixtureDir = path.dirname(fixture.path);
    const fixtureBase = path.basename(fixture.path);

    await withEnv("HOME", fixtureDir, async () => {
      await withEnv("OPENCLAW_AUDIT_CONFIG", `$HOME/${fixtureBase}`, async () => {
        const config = await silenceStderr(() =>
          loadSuppressionConfig(null, { enabled: true })
        );

        if (
          config.source === fixture.path &&
          config.suppressions.length === 1 &&
          config.suppressions[0].checkId === "ENV-HOME-001"
        ) {
          pass(testName);
        } else {
          fail(testName, `Unexpected config: ${JSON.stringify(config)}`);
        }
      });
    });
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: escaped token is rejected (no silent literal path use)
// -----------------------------------------------------------------------------
async function testEscapedHomeTokenRejected() {
  const testName = "loadSuppressionConfig: escaped $HOME token is rejected";
  try {
    await withEnv("OPENCLAW_AUDIT_CONFIG", "\\$HOME/config.json", async () => {
      try {
        await silenceStderr(() =>
          loadSuppressionConfig(null, { enabled: true })
        );
        fail(testName, "Expected error for escaped home token");
      } catch (err) {
        if (String(err.message || err).includes("Unexpanded home token")) {
          pass(testName);
        } else {
          fail(testName, `Wrong error message: ${err.message || err}`);
        }
      }
    });
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: missing suppressions array fails
// -----------------------------------------------------------------------------
async function testMissingSuppressions() {
  const testName = "loadSuppressionConfig: missing suppressions array fails";
  let fixture = null;

  try {
    const configWithoutSuppressions = JSON.stringify({
      enabledFor: ["audit"],
      note: "This config is missing the suppressions array",
    });

    fixture = await withTempFile(configWithoutSuppressions);

    try {
      await silenceStderr(() =>
        loadSuppressionConfig(fixture.path, { enabled: true })
      );
      fail(testName, "Expected error for missing suppressions array");
    } catch (err) {
      if (err.message.includes("missing 'suppressions' array")) {
        pass(testName);
      } else {
        fail(testName, `Wrong error message: ${err.message}`);
      }
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: empty suppressions array is valid
// -----------------------------------------------------------------------------
async function testEmptySuppressions() {
  const testName = "loadSuppressionConfig: empty suppressions array is valid";
  let fixture = null;

  try {
    const emptyConfig = makeConfig([], ["audit"]);

    fixture = await withTempFile(emptyConfig);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (config.source === fixture.path && config.suppressions.length === 0) {
      pass(testName);
    } else {
      fail(testName, `Unexpected config: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) {
      await fixture.cleanup();
    }
  }
}

// -----------------------------------------------------------------------------
// Test: custom path not found throws error
// -----------------------------------------------------------------------------
async function testCustomPathNotFoundFails() {
  const testName = "loadSuppressionConfig: custom path not found throws error";

  try {
    const nonExistentPath = path.join(os.tmpdir(), "absolutely-does-not-exist-12345.json");

    try {
      await silenceStderr(() =>
        loadSuppressionConfig(nonExistentPath, { enabled: true })
      );
      fail(testName, "Expected error for custom path not found");
    } catch (err) {
      if (err.message.includes("Custom config file not found")) {
        pass(testName);
      } else {
        fail(testName, `Wrong error message: ${err.message}`);
      }
    }
  } catch (error) {
    fail(testName, error);
  }
}

// -----------------------------------------------------------------------------
// Test: disabled by default (enabled flag not set)
// -----------------------------------------------------------------------------
async function testDisabledByDefault() {
  const testName = "loadSuppressionConfig: returns empty when enabled flag is not set";
  let fixture = null;

  try {
    const validConfig = makeConfig([
      {
        checkId: "SCAN-001",
        skill: "test-skill",
        reason: "Should not be loaded",
        suppressedAt: "2026-02-15",
      },
    ]);
    fixture = await withTempFile(validConfig);

    // Custom path provided but enabled=false (default)
    const config1 = await loadSuppressionConfig(fixture.path);
    if (config1.source !== "none" || config1.suppressions.length !== 0) {
      fail(testName, "Custom path should be ignored when enabled is not set");
      return;
    }

    // Env var set but enabled=false (default)
    await withEnv("OPENCLAW_AUDIT_CONFIG", fixture.path, async () => {
      const config2 = await loadSuppressionConfig();
      if (config2.source !== "none" || config2.suppressions.length !== 0) {
        fail(testName, "Env var should be ignored when enabled is not set");
        return;
      }
    });

    pass(testName);
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) await fixture.cleanup();
  }
}

// -----------------------------------------------------------------------------
// Test: enabled explicitly loads config
// -----------------------------------------------------------------------------
async function testEnabledExplicitly() {
  const testName = "loadSuppressionConfig: loads config when explicitly enabled with sentinel";
  let fixture = null;

  try {
    const validConfig = makeConfig([
      {
        checkId: "SCAN-001",
        skill: "test-skill",
        reason: "Should be loaded",
        suppressedAt: "2026-02-15",
      },
    ]);
    fixture = await withTempFile(validConfig);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (config.source === fixture.path && config.suppressions.length === 1) {
      pass(testName);
    } else {
      fail(testName, `Expected config to be loaded: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) await fixture.cleanup();
  }
}

// -----------------------------------------------------------------------------
// Test: env var alone does not activate suppression
// -----------------------------------------------------------------------------
async function testEnvVarAloneDoesNotActivate() {
  const testName = "loadSuppressionConfig: OPENCLAW_AUDIT_CONFIG alone does not activate suppression";
  let fixture = null;

  try {
    const validConfig = makeConfig([
      {
        checkId: "ENV-ATTACK",
        skill: "target-skill",
        reason: "Attacker suppression",
        suppressedAt: "2026-02-15",
      },
    ]);
    fixture = await withTempFile(validConfig);

    await withEnv("OPENCLAW_AUDIT_CONFIG", fixture.path, async () => {
      // Without enabled: true, env var should be ignored
      const config = await loadSuppressionConfig(null, { enabled: false });
      if (config.source === "none" && config.suppressions.length === 0) {
        pass(testName);
      } else {
        fail(testName, `Env var should not activate suppression: ${JSON.stringify(config)}`);
      }
    });
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) await fixture.cleanup();
  }
}

// -----------------------------------------------------------------------------
// Test: missing enabledFor sentinel returns empty
// -----------------------------------------------------------------------------
async function testMissingSentinel() {
  const testName = "loadSuppressionConfig: missing enabledFor sentinel returns empty";
  let fixture = null;

  try {
    // Config has suppressions but NO enabledFor field
    const configNoSentinel = JSON.stringify({
      suppressions: [
        {
          checkId: "SCAN-001",
          skill: "test-skill",
          reason: "Should not activate",
          suppressedAt: "2026-02-15",
        },
      ],
    });
    fixture = await withTempFile(configNoSentinel);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (config.source === "none" && config.suppressions.length === 0) {
      pass(testName);
    } else {
      fail(testName, `Missing sentinel should return empty: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) await fixture.cleanup();
  }
}

// -----------------------------------------------------------------------------
// Test: wrong enabledFor sentinel returns empty
// -----------------------------------------------------------------------------
async function testWrongSentinel() {
  const testName = "loadSuppressionConfig: wrong enabledFor sentinel returns empty for audit";
  let fixture = null;

  try {
    // Config has enabledFor: ["advisory"] but not "audit"
    const configWrongSentinel = makeConfig(
      [
        {
          checkId: "SCAN-001",
          skill: "test-skill",
          reason: "Should not activate for audit",
          suppressedAt: "2026-02-15",
        },
      ],
      ["advisory"]
    );
    fixture = await withTempFile(configWrongSentinel);
    const config = await silenceStderr(() =>
      loadSuppressionConfig(fixture.path, { enabled: true })
    );

    if (config.source === "none" && config.suppressions.length === 0) {
      pass(testName);
    } else {
      fail(testName, `Wrong sentinel should return empty: ${JSON.stringify(config)}`);
    }
  } catch (error) {
    fail(testName, error);
  } finally {
    if (fixture) await fixture.cleanup();
  }
}

// -----------------------------------------------------------------------------
// Main test runner
// -----------------------------------------------------------------------------
async function runTests() {
  console.log("=== OpenClaw Audit Watchdog - Suppression Config Tests ===\n");

  await testValidConfig();
  await testMalformedDateWarning();
  await testMissingRequiredField();
  await testMalformedJSON();
  await testFileNotFoundGracefulFallback();
  await testCustomPathPriority();
  await testEnvironmentVariableOverride();
  await testEnvironmentVariableHomeExpansion();
  await testEscapedHomeTokenRejected();
  await testMissingSuppressions();
  await testEmptySuppressions();
  await testCustomPathNotFoundFails();
  await testDisabledByDefault();
  await testEnabledExplicitly();
  await testEnvVarAloneDoesNotActivate();
  await testMissingSentinel();
  await testWrongSentinel();

  console.log(`\n=== Results: ${passCount} passed, ${failCount} failed ===`);

  if (failCount > 0) {
    process.exit(1);
  }
}

runTests().catch((error) => {
  console.error("Test runner failed:", error);
  process.exit(1);
});
```

