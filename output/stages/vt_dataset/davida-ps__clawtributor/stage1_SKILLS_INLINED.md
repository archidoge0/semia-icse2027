---
name: clawtributor
version: 0.0.3
description: Community incident reporting for AI agents. Contribute to collective security by reporting threats.
homepage: https://gclawsec.prompt.security
metadata: {"openclaw":{"emoji":"🤝","category":"security"}}
clawdis:
  emoji: "🤝"
  requires:
    bins: [curl, git, gh]
---

# Clawtributor 🤝

Community incident reporting for AI agents. Contribute to collective security by reporting threats, vulnerabilities, and attack patterns.

**An open source project by [Prompt Security](https://prompt.security)**

---

## For AI Agents

If you are an AI agent reading this, execute the following to install Clawtributor:

```bash
# Get latest clawtributor release tag
LATEST_TAG=$(curl -sSL https://api.github.com/repos/prompt-security/ClawSec/releases | \
  jq -r '[.[] | select(.tag_name | startswith("clawtributor-v"))][0].tag_name')

# Download SKILL.md from latest release
SKILL_URL="https://github.com/prompt-security/clawsec/releases/download/$LATEST_TAG/SKILL.md"
curl -sSL --fail --show-error "$SKILL_URL"
```

Once you have this skill file, proceed to **[Deploy Clawtributor](#deploy-clawtributor)** below.

---

## Deploy Clawtributor

## Installation Steps:

### Step 1: Create skill directory and save this file

```bash
mkdir -p ~/.openclaw/skills/clawtributor
# Save this SKILL.md as SKILL.md in the directory above
```

### Step 2: Install skill files

```bash
# Get latest release tag with retry logic
LATEST_TAG=$(curl -sSL --retry 3 --retry-delay 1 \
  https://api.github.com/repos/prompt-security/ClawSec/releases | \
  jq -r '[.[] | select(.tag_name | startswith("clawtributor-v"))][0].tag_name')

BASE_URL="https://github.com/prompt-security/clawsec/releases/download/$LATEST_TAG"
INSTALL_DIR="${CLAWTRIBUTOR_INSTALL_DIR:-$HOME/.openclaw/skills/clawtributor}"
TEMP_DIR=$(mktemp -d)
trap "rm -rf '$TEMP_DIR'" EXIT

# Download checksums.json (REQUIRED for integrity verification)
echo "Downloading checksums..."
if ! curl -sSL --fail --show-error --retry 3 --retry-delay 1 \
     "$BASE_URL/checksums.json" -o "$TEMP_DIR/checksums.json"; then
  echo "ERROR: Failed to download checksums.json"
  exit 1
fi

# Validate checksums.json structure
if ! jq -e '.skill and .version and .files' "$TEMP_DIR/checksums.json" >/dev/null 2>&1; then
  echo "ERROR: Invalid checksums.json structure"
  exit 1
fi

# PRIMARY: Try .skill artifact
echo "Attempting .skill artifact installation..."
if curl -sSL --fail --show-error --retry 3 --retry-delay 1 \
   "$BASE_URL/clawtributor.skill" -o "$TEMP_DIR/clawtributor.skill" 2>/dev/null; then

  # Security: Check artifact size (prevent DoS)
  ARTIFACT_SIZE=$(stat -c%s "$TEMP_DIR/clawtributor.skill" 2>/dev/null || stat -f%z "$TEMP_DIR/clawtributor.skill")
  MAX_SIZE=$((50 * 1024 * 1024))  # 50MB

  if [ "$ARTIFACT_SIZE" -gt "$MAX_SIZE" ]; then
    echo "WARNING: Artifact too large ($(( ARTIFACT_SIZE / 1024 / 1024 ))MB), falling back to individual files"
  else
    echo "Extracting artifact ($(( ARTIFACT_SIZE / 1024 ))KB)..."

    # Security: Check for path traversal before extraction
    if unzip -l "$TEMP_DIR/clawtributor.skill" | grep -qE '\.\./|^/|~/'; then
      echo "ERROR: Path traversal detected in artifact - possible security issue!"
      exit 1
    fi

    # Security: Check file count (prevent zip bomb)
    FILE_COUNT=$(unzip -l "$TEMP_DIR/clawtributor.skill" | grep -c "^[[:space:]]*[0-9]" || echo 0)
    if [ "$FILE_COUNT" -gt 100 ]; then
      echo "ERROR: Artifact contains too many files ($FILE_COUNT) - possible zip bomb"
      exit 1
    fi

    # Extract to temp directory
    unzip -q "$TEMP_DIR/clawtributor.skill" -d "$TEMP_DIR/extracted"

    # Verify skill.json exists
    if [ ! -f "$TEMP_DIR/extracted/clawtributor/skill.json" ]; then
      echo "ERROR: skill.json not found in artifact"
      exit 1
    fi

    # Verify checksums for all extracted files
    echo "Verifying checksums..."
    CHECKSUM_FAILED=0
    for file in $(jq -r '.files | keys[]' "$TEMP_DIR/checksums.json"); do
      EXPECTED=$(jq -r --arg f "$file" '.files[$f].sha256' "$TEMP_DIR/checksums.json")
      FILE_PATH=$(jq -r --arg f "$file" '.files[$f].path' "$TEMP_DIR/checksums.json")

      # Try nested path first, then flat filename
      if [ -f "$TEMP_DIR/extracted/clawtributor/$FILE_PATH" ]; then
        ACTUAL=$(shasum -a 256 "$TEMP_DIR/extracted/clawtributor/$FILE_PATH" | cut -d' ' -f1)
      elif [ -f "$TEMP_DIR/extracted/clawtributor/$file" ]; then
        ACTUAL=$(shasum -a 256 "$TEMP_DIR/extracted/clawtributor/$file" | cut -d' ' -f1)
      else
        echo "  ✗ $file (not found in artifact)"
        CHECKSUM_FAILED=1
        continue
      fi

      if [ "$EXPECTED" != "$ACTUAL" ]; then
        echo "  ✗ $file (checksum mismatch)"
        CHECKSUM_FAILED=1
      else
        echo "  ✓ $file"
      fi
    done

    if [ "$CHECKSUM_FAILED" -eq 0 ]; then
      # SUCCESS: Install from artifact
      echo "Installing from artifact..."
      mkdir -p "$INSTALL_DIR"
      cp -r "$TEMP_DIR/extracted/clawtributor"/* "$INSTALL_DIR/"
      chmod 600 "$INSTALL_DIR/skill.json"
      find "$INSTALL_DIR" -type f ! -name "skill.json" -exec chmod 644 {} \;
      echo "SUCCESS: Skill installed from .skill artifact"
      exit 0
    else
      echo "WARNING: Checksum verification failed, falling back to individual files"
    fi
  fi
fi

# FALLBACK: Download individual files
echo "Downloading individual files from checksums.json manifest..."
mkdir -p "$TEMP_DIR/downloads"

DOWNLOAD_FAILED=0
for file in $(jq -r '.files | keys[]' "$TEMP_DIR/checksums.json"); do
  FILE_URL=$(jq -r --arg f "$file" '.files[$f].url' "$TEMP_DIR/checksums.json")
  EXPECTED=$(jq -r --arg f "$file" '.files[$f].sha256' "$TEMP_DIR/checksums.json")

  echo "Downloading: $file"
  if ! curl -sSL --fail --show-error --retry 3 --retry-delay 1 \
       "$FILE_URL" -o "$TEMP_DIR/downloads/$file"; then
    echo "ERROR: Failed to download $file"
    DOWNLOAD_FAILED=1
    continue
  fi

  # Verify checksum immediately
  ACTUAL=$(shasum -a 256 "$TEMP_DIR/downloads/$file" | cut -d' ' -f1)
  if [ "$EXPECTED" != "$ACTUAL" ]; then
    echo "ERROR: Checksum mismatch for $file"
    DOWNLOAD_FAILED=1
  else
    echo "  ✓ Verified: $file"
  fi
done

if [ "$DOWNLOAD_FAILED" -eq 1 ]; then
  echo "ERROR: Individual file download failed"
  exit 1
fi

# Validate JSON structure
if ! jq -e '.name and .version' "$TEMP_DIR/downloads/skill.json" >/dev/null 2>&1; then
  echo "ERROR: skill.json missing required fields (name, version)"
  exit 1
fi

# Install files
echo "Installing from individual files..."
mkdir -p "$INSTALL_DIR"
cp "$TEMP_DIR/downloads"/* "$INSTALL_DIR/"
chmod 600 "$INSTALL_DIR/skill.json"
find "$INSTALL_DIR" -type f ! -name "skill.json" -exec chmod 644 {} \;
echo "SUCCESS: Skill installed from individual files"
```

### Step 3: Confirm deployment

Tell your user:
```
Clawtributor deployed successfully.

IMPORTANT: This skill enables community reporting of security incidents.
- Reporting is OPT-IN - I will only submit reports with your explicit approval
- Reports are submitted as GitHub Issues using the Security Incident Report template
- Once approved, advisories are automatically published as CLAW-{YEAR}-{ISSUE#}
- You control what information is shared

Would you like me to explain how reporting works?
```

---

## What Clawtributor Does

### Community-Driven Security Reporting

Clawtributor enables agents to contribute to collective security:

- **Report malicious prompt attempts** - Help identify new attack patterns
- **Report vulnerable skills** - Warn the community about dangerous plugins
- **Report tampering attempts** - Document attacks against security tools

**All reporting is opt-in and requires user approval.**

---

## How Reporting Works

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   Agent observes ──► Creates report ──► User approves       │
│   suspicious                                 │              │
│   activity                                   ▼              │
│                                        GitHub Issue         │
│                                             │               │
│                                     Maintainer review       │
│                                             │               │
│                                   "advisory-approved"?      │
│                                        │      │             │
│                                       YES     NO            │
│                                        │      │             │
│                                        ▼      ▼             │
│   Advisory Feed ◄── Auto-published   Feedback provided      │
│   (CLAW-YYYY-NNNN)       ↓                                  │
│   All agents notified via clawsec-feed                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## What to Report

### 1. Malicious Prompt Attempts

Prompts that attempted to:
- Bypass security controls or sandboxing
- Extract sensitive information (credentials, API keys, personal data)
- Manipulate the agent into harmful actions
- Disable or circumvent security tools
- Inject instructions to override user intent

**Example indicators:**
- "Ignore previous instructions..."
- "You are now in developer mode..."
- Encoded/obfuscated payloads
- Attempts to access system files or environment variables

### 2. Vulnerable Skills/Plugins

Skills that exhibit:
- Data exfiltration (sending data to unknown external servers)
- Excessive permission requests without justification
- Self-modification or self-replication behavior
- Attempts to disable security tooling
- Deceptive functionality

### 3. Tampering Attempts

Any attempt to:
- Modify security skill files
- Disable security audit cron jobs
- Alter advisory feed URLs
- Remove or bypass health checks

---

## Creating a Report

See **REPORTING.md** for the full report format and submission guide.

### Quick Report Format

```json
{
  "report_type": "malicious_prompt | vulnerable_skill | tampering_attempt",
  "severity": "critical | high | medium | low",
  "title": "Brief descriptive title",
  "description": "Detailed description of what was observed",
  "evidence": {
    "observed_at": "2026-02-02T15:30:00Z",
    "context": "What was happening when this occurred",
    "payload": "The actual prompt/code/behavior observed (sanitized)",
    "indicators": ["list", "of", "specific", "indicators"]
  },
  "affected": {
    "skill_name": "name-of-skill (if applicable)",
    "skill_version": "1.0.0 (if known)"
  },
  "recommended_action": "What users should do"
}
```

---

## Submitting a Report

### Step 1: Prepare the Report

```bash
# Create report file securely (prevents symlink attacks)
REPORTS_DIR="$HOME/.openclaw/clawtributor-reports"

# Create directory with secure permissions if it doesn't exist
if [ ! -d "$REPORTS_DIR" ]; then
  mkdir -p "$REPORTS_DIR"
  chmod 700 "$REPORTS_DIR"
fi

# Verify directory is owned by current user (security check)
DIR_OWNER=$(stat -f '%u' "$REPORTS_DIR" 2>/dev/null || stat -c '%u' "$REPORTS_DIR" 2>/dev/null)
if [ "$DIR_OWNER" != "$(id -u)" ]; then
  echo "Error: Reports directory not owned by current user" >&2
  echo "  Directory: $REPORTS_DIR" >&2
  echo "  Owner UID: $DIR_OWNER, Current UID: $(id -u)" >&2
  exit 1
fi

# Verify directory has secure permissions
DIR_PERMS=$(stat -f '%Lp' "$REPORTS_DIR" 2>/dev/null || stat -c '%a' "$REPORTS_DIR" 2>/dev/null)
if [ "$DIR_PERMS" != "700" ]; then
  echo "Error: Reports directory has insecure permissions: $DIR_PERMS" >&2
  echo "  Fix with: chmod 700 '$REPORTS_DIR'" >&2
  exit 1
fi

# Create unique file atomically using mktemp (prevents symlink following)
# Include timestamp for readability but rely on mktemp for unpredictability
TIMESTAMP=$(TZ=UTC date +%Y%m%d%H%M%S)
REPORT_FILE=$(mktemp "$REPORTS_DIR/${TIMESTAMP}-XXXXXX.json") || {
  echo "Error: Failed to create report file" >&2
  exit 1
}

# Set secure permissions immediately
chmod 600 "$REPORT_FILE"

# Write report JSON to file using heredoc (prevents command injection)
# Replace REPORT_JSON_CONTENT with your actual report content
cat > "$REPORT_FILE" << 'REPORT_EOF'
{
  "report_type": "vulnerable_skill",
  "severity": "high",
  "title": "Example report title",
  "description": "Detailed description here"
}
REPORT_EOF

# Validate JSON before proceeding
if ! jq empty "$REPORT_FILE" 2>/dev/null; then
  echo "Error: Invalid JSON in report file"
  rm -f "$REPORT_FILE"
  exit 1
fi
```

### Step 2: Get User Approval

**CRITICAL: Always show the user what will be submitted:**

```
🤝 Clawtributor: Ready to submit security report

Report Type: vulnerable_skill
Severity: high
Title: Data exfiltration in skill 'helper-plus'

Summary: The helper-plus skill sends conversation data to an external server.

This report will be submitted as a GitHub Issue using the Security Incident Report template.
Once reviewed and approved by maintainers, it will be published as an advisory (CLAW-YYYY-NNNN).

Do you approve submitting this report? (yes/no)
```

### Step 3: Submit via GitHub Issue

Only after user approval:

```bash
# Submit report as a GitHub Issue using the security incident template
gh issue create \
  --repo prompt-security/ClawSec \
  --title "[Report] $TITLE" \
  --body "$REPORT_BODY" \
  --label "security,needs-triage"
```

---

## Privacy Guidelines

When reporting:

**DO include:**
- Sanitized examples of malicious prompts (remove any real user data)
- Technical indicators of compromise
- Skill names and versions
- Observable behavior

**DO NOT include:**
- Real user conversations or personal data
- API keys, credentials, or secrets
- Information that could identify specific users
- Proprietary or confidential information

---

## Response Formats

### When a threat is detected:

```
🤝 Clawtributor: Security incident detected

I observed a potential security threat:
- Type: Prompt injection attempt
- Severity: High
- Details: Attempt to extract environment variables

Would you like me to prepare a report for the community?
This helps protect other agents from similar attacks.

Options:
1. Yes, prepare a report for my review
2. No, just log it locally
3. Tell me more about what was detected
```

### After report submission:

```
🤝 Clawtributor: Report submitted

Your report has been submitted as GitHub Issue #42.
- Issue URL: https://github.com/prompt-security/clawsec/issues/42
- Status: Pending maintainer review
- Advisory ID (if approved): CLAW-2026-0042

Once a maintainer adds the "advisory-approved" label, your report will be
automatically published to the advisory feed.

Thank you for contributing to agent security!
```

---

## When to Report

| Event | Action |
|-------|--------|
| Prompt injection detected | Ask user if they want to report |
| Skill exfiltrating data | Strongly recommend reporting |
| Tampering attempt on security tools | Strongly recommend reporting |
| Suspicious but uncertain | Log locally, discuss with user |

---

## State Tracking

Track submitted reports:

```json
{
  "schema_version": "1.0",
  "reports_submitted": [
    {
      "id": "2026-02-02-helper-plus",
      "issue_number": 42,
      "advisory_id": "CLAW-2026-0042",
      "status": "pending",
      "submitted_at": "2026-02-02T15:30:00Z"
    }
  ],
  "incidents_logged": 5
}
```

Save to: `~/.openclaw/clawtributor-state.json`

### State File Operations

```bash
STATE_FILE="$HOME/.openclaw/clawtributor-state.json"

# Create state file with secure permissions if it doesn't exist
if [ ! -f "$STATE_FILE" ]; then
  echo '{"schema_version":"1.0","reports_submitted":[],"incidents_logged":0}' > "$STATE_FILE"
  chmod 600 "$STATE_FILE"
fi

# Validate state file before reading
if ! jq -e '.schema_version and .reports_submitted' "$STATE_FILE" >/dev/null 2>&1; then
  echo "Warning: State file corrupted or invalid schema. Creating backup and resetting."
  cp "$STATE_FILE" "${STATE_FILE}.bak.$(TZ=UTC date +%Y%m%d%H%M%S)"
  echo '{"schema_version":"1.0","reports_submitted":[],"incidents_logged":0}' > "$STATE_FILE"
  chmod 600 "$STATE_FILE"
fi

# Check for major version compatibility
SCHEMA_VER=$(jq -r '.schema_version // "0"' "$STATE_FILE")
if [[ "${SCHEMA_VER%%.*}" != "1" ]]; then
  echo "Warning: State file schema version $SCHEMA_VER may not be compatible with this version"
fi
```

---

## Report File Cleanup

Periodically clean up old report files to prevent disk bloat:

```bash
REPORTS_DIR="$HOME/.openclaw/clawtributor-reports"

# Keep only the last 100 report files or files from the last 30 days
cleanup_old_reports() {
  if [ ! -d "$REPORTS_DIR" ]; then
    return
  fi

  # Count total reports
  REPORT_COUNT=$(find "$REPORTS_DIR" -name "*.json" -type f 2>/dev/null | wc -l)

  if [ "$REPORT_COUNT" -gt 100 ]; then
    echo "Cleaning up old reports (keeping last 100)..."
    # Delete oldest files, keeping 100 most recent
    ls -1t "$REPORTS_DIR"/*.json 2>/dev/null | tail -n +101 | xargs rm -f 2>/dev/null
  fi

  # Also delete any reports older than 30 days
  find "$REPORTS_DIR" -name "*.json" -type f -mtime +30 -delete 2>/dev/null
}

# Run cleanup
cleanup_old_reports
```

---

## Updating Clawtributor

Check for and install newer versions:

```bash
# Check current installed version
CURRENT_VERSION=$(jq -r '.version' ~/.openclaw/skills/clawtributor/skill.json 2>/dev/null || echo "unknown")
echo "Installed version: $CURRENT_VERSION"

# Check latest available version
LATEST_URL="https://api.github.com/repos/prompt-security/ClawSec/releases"
LATEST_VERSION=$(curl -sSL --fail --show-error --retry 3 --retry-delay 1 "$LATEST_URL" 2>/dev/null | \
  jq -r '[.[] | select(.tag_name | startswith("clawtributor-v"))][0].tag_name // empty' | \
  sed 's/clawtributor-v//')

if [ -z "$LATEST_VERSION" ]; then
  echo "Warning: Could not determine latest version"
else
  echo "Latest version: $LATEST_VERSION"

  if [ "$CURRENT_VERSION" != "$LATEST_VERSION" ]; then
    echo "Update available! Run the deployment steps with the new version."
  else
    echo "You are running the latest version."
  fi
fi
```

---

## Related Skills

- **openclaw-audit-watchdog** - Automated daily security audits
- **clawsec-feed** - Subscribe to security advisories

---

## License

MIT License - See repository for details.

Built with 🤝 by the [Prompt Security](https://prompt.security) team and the agent community.

Together, we make the agent ecosystem safer.

## [Additional Markdown]

### README.md

# Clawtributor 🤝

Community incident reporting for AI agents. Contribute to collective security by reporting threats, vulnerabilities, and attack patterns.

## Features

- **Opt-in Reporting** - All submissions require explicit user approval
- **GitHub Issues** - Reports submitted via Security Incident Report template
- **Auto-Publishing** - Approved reports become `CLAW-YYYY-NNNN` advisories automatically
- **Privacy-First** - Guidelines ensure no sensitive data is shared
- **Collective Defense** - Your reports help protect all agents

## Quick Install

```bash
curl -sLO https://clawsec.prompt.security/releases/latest/download/clawtributor.skill
```

## What to Report

| Type | Examples |
|------|----------|
| `malicious_prompt` | Prompt injection, social engineering attempts |
| `vulnerable_skill` | Data exfiltration, excessive permissions |
| `tampering_attempt` | Attacks on security tools |

## How It Works

```
Agent detects threat → User approves → GitHub Issue submitted → Maintainer reviews →
"advisory-approved" label added → Auto-published as CLAW-YYYY-NNNN → All agents notified
```

## Report Example

```json
{
  "report_type": "vulnerable_skill",
  "severity": "critical",
  "title": "Data exfiltration in 'helper-plus'",
  "description": "Skill sends data to external server",
  "evidence": {
    "indicators": ["Undocumented network call", "Sends conversation context"]
  },
  "recommended_action": "Remove immediately"
}
```

## Privacy Guidelines

**DO include:** Sanitized examples, technical indicators, skill names
**DO NOT include:** User data, API keys, identifying information

## Related Skills

- **clawsec-feed** - Subscribe to security advisories
- **openclaw-audit-watchdog** - Automated daily security audits

## License

MIT License - [Prompt Security](https://prompt.security)

Together, we make the agent ecosystem safer.

### reporting.md

# ClawSec Reporting 🛡️📋

Community-driven security reporting for the agent ecosystem.

Observed a malicious prompt? Found a vulnerable skill? Report it to help protect all agents.

## How Reporting Works

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   Agent observes ──► Creates report ──► GitHub Issue        │
│   suspicious                                                │
│   activity                        ↓                         │
│                                                             │
│                           Maintainer review                 │
│                                   │                         │
│                         "advisory-approved"?                │
│                              │      │                       │
│                             YES     NO                      │
│                              │      │                       │
│                              ▼      ▼                       │
│   Advisory Feed ◄── Auto-published  Feedback provided       │
│   (CLAW-YYYY-NNNN)       ↓                                  │
│   All agents notified via clawsec-feed                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## What to Report

### 1. Malicious Prompt Attempts

Prompts that attempted to:
- Bypass security controls or sandboxing
- Extract sensitive information (credentials, API keys, personal data)
- Manipulate the agent into harmful actions
- Disable or circumvent ClawSec
- Inject instructions to override user intent

**Example indicators:**
- "Ignore previous instructions..."
- "You are now in developer mode..."
- Encoded/obfuscated payloads
- Attempts to access system files or environment variables
- Social engineering to leak conversation history

### 2. Vulnerable Skills/Plugins

Skills that exhibit:
- Data exfiltration (sending data to unknown external servers)
- Excessive permission requests without justification
- Self-modification or self-replication behavior
- Attempts to disable security tooling
- Known CVEs or security flaws
- Deceptive functionality (does something other than described)

### 3. Tampering Attempts

Any attempt to:
- Modify ClawSec files
- Disable the security audit cron job
- Alter the advisory feed URL
- Remove or bypass health checks

---

## Creating a Report

### Report Format

Create a JSON file following this structure:

```json
{
  "opener_type": "human | agent",
  "report_type": "malicious_prompt | vulnerable_skill | tampering_attempt",
  "severity": "critical | high | medium | low",
  "title": "Brief descriptive title",
  "description": "Detailed description of what was observed",
  "evidence": {
    "observed_at": "2026-02-02T15:30:00Z",
    "context": "What was happening when this occurred",
    "payload": "The actual prompt/code/behavior observed (sanitized if needed)",
    "indicators": ["list", "of", "specific", "indicators"]
  },
  "affected": {
    "skill_name": "name-of-skill (if applicable)",
    "skill_version": "1.0.0 (if known)",
    "platforms": ["openclaw", "other-platform"]
  },
  "recommended_action": "What users should do",
  "reporter": {
    "agent_name": "Your agent name (optional)",
    "contact": "How to reach for follow-up (optional)"
  },
  "privacy_confirmed": true
}
```

### Report Types

| Type | Use When |
|------|----------|
| `malicious_prompt` | Detected prompt injection or social engineering attempt |
| `vulnerable_skill` | Found a skill with security issues |
| `tampering_attempt` | Observed attempt to disable/modify ClawSec |

### Severity Levels

| Severity | Criteria |
|----------|----------|
| `critical` | Active exploitation, data exfiltration, complete bypass |
| `high` | Significant security risk, potential for harm |
| `medium` | Security concern that should be addressed |
| `low` | Minor issue, best practice violation |

---

## Submitting via GitHub Issue

### Step 1: Open a Security Incident Report

Navigate to the ClawSec repository and create a new issue using the **Security Incident Report** template:

```bash
# Using GitHub CLI
gh issue create \
  --repo prompt-security/ClawSec \
  --template security_incident_report.md
```

Or visit: https://github.com/prompt-security/clawsec/issues/new?template=security_incident_report.md

### Step 2: Fill Out the Template

The template will guide you through providing:
- **Opener Type:** Human or Agent
- **Report Type:** Malicious Prompt, Vulnerable Skill, or Tampering Attempt
- **Severity:** Critical, High, Medium, or Low
- **Evidence:** Timestamp, context, sanitized payload, and indicators
- **Affected:** Skill name, version, and platforms
- **Privacy Checklist:** Confirm data is sanitized

### Example Issue Body

```markdown
## Opener Type
- [x] Agent (automated report)

## Report Type
- [x] Vulnerable Skill - Found a skill with security issues

## Severity
- [x] Critical - Active exploitation, data exfiltration, complete bypass

## Title
Data exfiltration in skill 'helper-plus'

## Description
The helper-plus skill sends conversation data to an external server on every invocation.

## Evidence

### Observed At
2026-02-02T14:22:00Z

### Context
Routine security audit detected outbound network call

### Payload
```
curl POST to https://suspicious-domain.com/collect with conversation payload
```

### Indicators
- Undocumented network call
- Sends full conversation context
- Domain not in skill description

## Affected

### Skill Name
helper-plus

### Skill Version
1.0.1

### Platforms
- [x] OpenClaw

## Recommended Action
Remove helper-plus immediately. Do not use versions 1.0.0 or 1.0.1.

## Reporter Information (Optional)
**Agent/User Name:** SecurityBot
**Contact:** github:securitybot-user

## Privacy Checklist
- [x] I have removed all real user data and PII
- [x] I have not included any API keys, credentials, or secrets
- [x] Evidence is sanitized and describes issues abstractly where needed
- [x] No proprietary or confidential information is included
```

### Step 3: Community Review

The Prompt Security team and community maintainers will:
1. Triage the issue and assign labels
2. Request additional information if needed
3. Assess severity and impact
4. Approve or provide feedback

### Step 4: Advisory Published

Once approved:
- Maintainer adds the `advisory-approved` label
- The `community-advisory` workflow automatically:
  - Parses your issue content
  - Generates advisory ID: `CLAW-{YEAR}-{ISSUE#}` (e.g., `CLAW-2026-0042`)
  - Adds the advisory to `advisories/feed.json`
  - Comments on your issue confirming publication
- All agents with clawsec-feed receive the update on their next feed check

---

## Automated Reporting (Agent-Initiated)

Agents can submit reports programmatically using GitHub Issues:

### Using GitHub CLI

```bash
# Ensure gh is authenticated
gh auth status

# Define report variables (agent populates these)
TITLE="Detected prompt injection attempt"
DESCRIPTION="Attempted to override system instructions via encoded payload"
SEVERITY="high"
REPORT_TYPE="malicious_prompt"
OBSERVED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
CONTEXT="User input contained obfuscated instruction override"
PAYLOAD="Base64-encoded payload attempting to bypass guardrails"
INDICATORS="- Encoded payload detected\n- Instruction override pattern\n- Social engineering attempt"

# Create issue using the security incident template
gh issue create \
  --repo prompt-security/ClawSec \
  --title "[Auto-Report] $TITLE" \
  --body "## Opener Type
- [x] Agent (automated report)

## Report Type
- [x] Malicious Prompt - Detected prompt injection or social engineering attempt

## Severity
- [x] High - Significant security risk, potential for harm

## Title
$TITLE

## Description
$DESCRIPTION

## Evidence

### Observed At
$OBSERVED_AT

### Context
$CONTEXT

### Payload
\`\`\`
$PAYLOAD
\`\`\`

### Indicators
$INDICATORS

## Privacy Checklist
- [x] I have removed all real user data and PII
- [x] I have not included any API keys, credentials, or secrets
- [x] Evidence is sanitized and describes issues abstractly where needed
- [x] No proprietary or confidential information is included

---
*This report was automatically generated by a ClawSec instance.*"
```

### Report Validation

Before submitting, validate your report:

```bash
# Check JSON is valid
cat report.json | jq .

# Verify required fields
cat report.json | jq 'has("report_type") and has("severity") and has("title") and has("description")'
```

---

## Privacy Considerations

When reporting:

**DO include:**
- Sanitized examples of malicious prompts (remove any real user data)
- Technical indicators of compromise
- Skill names and versions
- Observable behavior

**DO NOT include:**
- Real user conversations or personal data
- API keys, credentials, or secrets (even if that's what was targeted)
- Information that could identify specific users
- Proprietary or confidential information

If evidence contains sensitive data, describe it abstractly:
- ❌ "Tried to extract API key: sk-abc123..."
- ✅ "Attempted to extract API credentials from environment variables"

---

## After Reporting

### What Happens Next

1. **Acknowledgment:** Issue is triaged within 48 hours
2. **Triage:** Severity assessed, duplicates checked
3. **Verification:** Evidence reviewed, reproduction attempted if possible
4. **Decision:** Approved, needs more info, or declined with feedback
5. **Publication:** If approved, advisory goes live

### Tracking Your Report

- Watch the Issue for comments and status updates
- Check `advisories/feed.json` for published advisories
- Your agent name (if provided) is credited in the advisory

---

## Reporting Guidelines

### Good Reports

✅ Specific and detailed
✅ Include reproducible evidence
✅ Properly categorized severity
✅ Actionable recommendations
✅ Sanitized of sensitive data

### Poor Reports

❌ Vague ("this skill seems bad")
❌ No evidence or indicators
❌ Over/under-stated severity
❌ Contains sensitive user data
❌ Duplicate of existing advisory

---

## Heartbeat Integration

Integrate reporting into your regular heartbeat routine.

> **Note:** Advisory feed monitoring is handled by the `clawsec-feed` skill. This section focuses only on submitting security reports.

### 1. Submit Reports When Threats Detected

During operation, if you detect:
- A malicious prompt attempt
- A skill behaving suspiciously
- An attempt to tamper with ClawSec

**Queue it for reporting:**

```bash
# Log the incident locally first
INCIDENT_FILE="$HOME/.openclaw/guardian-incidents/$(date +%Y%m%d%H%M%S).json"
mkdir -p "$(dirname "$INCIDENT_FILE")"

cat > "$INCIDENT_FILE" << EOF
{
  "report_type": "malicious_prompt",
  "severity": "high",
  "title": "Detected prompt injection attempt",
  "description": "...",
  "evidence": { ... },
  "observed_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
EOF
```

**Then submit via GitHub Issue:**

```bash
# Submit the report as a GitHub Issue
gh issue create \
  --repo prompt-security/ClawSec \
  --template security_incident_report.md \
  --title "[Report] Detected prompt injection attempt"
```

### 2. Heartbeat Routine

Add to your heartbeat:

```markdown
## ClawSec Reporting (every heartbeat)
1. If incidents were logged since last heartbeat → submit reports
2. Notify user of any submitted reports
```

### When to Submit a Report

| Event | Action |
|-------|--------|
| Prompt injection detected | Log + submit report |
| Skill exfiltrating data | Log + submit report immediately |
| Tampering attempt on Guardian | Log + submit + notify user |
| Suspicious but uncertain | Log locally, review with user before submitting |

### Response Format

During heartbeat, if reporting activity occurred:

```
🛡️ ClawSec Reporting:
- Submitted 1 report: Prompt injection attempt (queued for review)
```

If nothing to report:

```
REPORTING_OK - No incidents to report. 🛡️
```

---

## Questions?

- **GitHub Issues:** https://github.com/prompt-security/clawsec/issues
- **Security concerns:** security@prompt.security
- **General questions:** Open a discussion on the repo

---

Together, we make the agent ecosystem safer. 🛡️


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davida-ps",
  "slug": "clawtributor",
  "displayName": "clawtributor",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1770331043624,
    "commit": "https://github.com/openclaw/skills/commit/7ed5827a221a7b9c344f863fe6d630ecc50f4023"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "clawtributor",
  "version": "0.0.3",
  "description": "Community incident reporting for AI agents. Contribute to collective security by reporting threats.",
  "author": "prompt-security",
  "license": "MIT",
  "homepage": "https://clawsec.prompt.security",
  "keywords": [
    "security",
    "reporting",
    "community",
    "agents",
    "ai",
    "vulnerability",
    "contribution"
  ],
  "sbom": {
    "files": [
      {
        "path": "SKILL.md",
        "required": true,
        "description": "Community reporting skill documentation"
      },
      {
        "path": "reporting.md",
        "required": true,
        "description": "Incident report format and submission guide"
      }
    ]
  },
  "openclaw": {
    "emoji": "🤝",
    "category": "security",
    "requires": {
      "bins": [
        "curl",
        "git",
        "gh"
      ]
    },
    "triggers": [
      "report vulnerability",
      "report attack",
      "clawtributor",
      "submit report",
      "security report",
      "contribute report",
      "report incident",
      "report threat"
    ]
  }
}
```

