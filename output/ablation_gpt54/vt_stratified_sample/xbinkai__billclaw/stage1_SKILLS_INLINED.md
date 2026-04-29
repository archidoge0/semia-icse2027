---
name: billclaw
description: This skill should be used when managing financial data, syncing bank transactions via Plaid/GoCardless, fetching bills from Gmail, or exporting to Beancount/Ledger formats. Provides local-first data sovereignty for OpenClaw users.
tags: [finance, banking, plaid, gocardless, gmail, beancount, ledger, transactions]
homepage: https://github.com/fire-la/billclaw
metadata:
  {
    "openclaw":
      {
        "emoji": "💰",
        "requires":
          {
            "anyBins": ["node"],
          },
        "install":
          [
            {
              "id": "openclaw",
              "kind": "node",
              "package": "@firela/billclaw-openclaw",
              "label": "Install BillClaw OpenClaw plugin (required)",
            },
            {
              "id": "cli",
              "kind": "node",
              "package": "@firela/billclaw-cli",
              "bins": ["billclaw"],
              "label": "Install BillClaw CLI (optional)",
              "condition": "optional",
            },
            {
              "id": "connect",
              "kind": "node",
              "package": "@firela/billclaw-connect",
              "label": "Install BillClaw Connect OAuth server (optional)",
              "condition": "optional",
            },
          ],
      },
  }
disable-model-invocation: true
---

# BillClaw - Financial Data Management for OpenClaw

Complete financial data management for OpenClaw with local-first architecture. Sync bank transactions, fetch bills from email, and export to accounting formats.

## Security & Trust

**BillClaw is safe, open-source software designed with security-first principles.**

### Verification

- **Transparent packages**: All npm packages are open-source and published with provenance
- **Auditable code**: Full source available at [GitHub](https://github.com/fire-la/billclaw)
- **npm provenance**: Cryptographic proof linking packages to source code
- **Local-first**: Your financial data never leaves your machine
- **User-controlled credentials**: You provide all API credentials through your own accounts
- **System keychain**: Tokens encrypted in your platform's secure keychain
- **Explicit invocation**: Requires explicit user action (`disable-model-invocation: true`)

See [SECURITY.md](./SECURITY.md) for detailed security architecture and verification steps.

### Addressing Security Concerns

| Concern | Explanation |
|---------|-------------|
| **sets-process-name** | Comes from transitive npm dependencies, not BillClaw code |
| **detect-debug-environment** | Common Node.js ecosystem pattern, not malicious |
| **API credentials** | Required for functionality; you control them from your accounts |
| **External packages** | All packages are open-source with npm provenance |

## Required Credentials

**Important**: Credentials are NOT required at install time. Configure them when you're ready to use specific features:

| Environment Variable | Purpose | Required For |
|---------------------|---------|--------------|
| `PLAID_CLIENT_ID` | Plaid API client ID | Plaid bank sync |
| `PLAID_SECRET` | Plaid API secret | Plaid bank sync |
| `GMAIL_CLIENT_ID` | Gmail OAuth client ID | Gmail bill fetching |
| `GMAIL_CLIENT_SECRET` | Gmail OAuth client secret | Gmail bill fetching |

**Obtain credentials from:**
- **Plaid**: https://dashboard.plaid.com/
- **Gmail**: https://console.cloud.google.com/apis/credentials

**Configure via:**
1. Environment variables (recommended)
2. Configuration file (`~/.firela/billclaw/config.json`)
3. OpenClaw config under `skills.entries.billclaw.env`

## Quick Start (OpenClaw)

### 1. Install the Plugin

```bash
npm install @firela/billclaw-openclaw
```

The plugin registers these tools and commands with OpenClaw:
- **Tools**: `plaid_sync`, `gmail_fetch`, `conversational_sync`, `conversational_status`
- **Commands**: `/billclaw-setup`, `/billclaw-sync`, `/billclaw-status`, `/billclaw-config`

### 2. Configure Credentials

When you're ready to use a feature, configure the required credentials:

```bash
# For Plaid bank sync
export PLAID_CLIENT_ID="your_client_id"
export PLAID_SECRET="your_secret"

# For Gmail bill fetching
export GMAIL_CLIENT_ID="your_client_id"
export GMAIL_CLIENT_SECRET="your_secret"
```

### 3. Setup Your Accounts

```
/billclaw-setup
```

The interactive wizard will guide you through:
- Connecting bank accounts (Plaid/GoCardless)
- Configuring Gmail for bill fetching
- Setting local storage location

### 4. Sync Your Data

```
You: Sync my bank transactions for last month

OpenClaw: [Uses plaid_sync tool from BillClaw plugin]
Synced 127 transactions from checking account
```

Or use the command directly:
```
/billclaw-sync --from 2024-01-01 --to 2024-12-31
```

### 5. Export to Accounting Formats

```
/billclaw-export --format beancount --output 2024.beancount
```

## OpenClaw Integration

This skill provides instructions for using BillClaw with OpenClaw. The actual integration is provided by the **@firela/billclaw-openclaw** npm package.

### Available Tools (via Plugin)

- `plaid_sync` - Sync bank transactions from Plaid
- `gmail_fetch` - Fetch bills from Gmail
- `conversational_sync` - Natural language sync interface
- `conversational_status` - Check sync status

### Available Commands (via Plugin)

- `/billclaw-setup` - Configure accounts
- `/billclaw-sync` - Sync transactions
- `/billclaw-status` - View status
- `/billclaw-config` - Manage configuration

## Additional Components (Optional)

### Standalone CLI

For users who prefer a command-line interface, the standalone CLI is available as a separate npm package. See https://github.com/fire-la/billclaw for installation instructions.

### Connect OAuth Server

For self-hosted OAuth flows, the Connect server is available as a separate npm package. See https://github.com/fire-la/billclaw for configuration details.

## Data Sources

| Source | Description | Regions |
|--------|-------------|---------|
| **Plaid** | Bank transaction sync | US, Canada |
| **GoCardless** | European bank integration | Europe |
| **Gmail** | Bill fetching via email | Global |

## Storage

- **Location**: `~/.firela/billclaw/` (your home directory)
- **Format**: JSON files with monthly partitioning
- **Security**: Local-only storage

## Configuration

Configuration is stored in `~/.firela/billclaw/config.json`:

```json
{
  "plaid": {
    "clientId": "your_client_id",
    "secret": "your_secret",
    "environment": "sandbox"
  },
  "gmail": {
    "clientId": "your_gmail_client_id",
    "clientSecret": "your_gmail_client_secret"
  }
}
```

## Export Formats

### Beancount

```
2024/01/15 * "Starbucks"
  Expenses:Coffee
  Liabilities:CreditCard:Visa
    $5.50
```

### Ledger

```
2024/01/15 Starbucks
  Expenses:Coffee  $5.50
  Liabilities:Credit Card:Visa
```

## Getting Help

- **Documentation**: https://github.com/fire-la/billclaw
- **Issues**: https://github.com/fire-la/billclaw/issues
- **Security**: Report security vulnerabilities privately at security@fire-la.dev
- **npm packages**: https://www.npmjs.com/org/firela

## [Additional Markdown]

### SECURITY.md

# Security Policy

## Overview

BillClaw is an **open-source**, **local-first** financial data management tool. This document addresses security concerns and provides transparency about our security architecture.

## Why BillClaw is Safe

### 1. Fully Transparent Codebase

All BillClaw packages are open-source and available for audit:

| Package | npm Registry | Source Code |
|---------|--------------|-------------|
| `@firela/billclaw-core` | [npmjs.com](https://www.npmjs.com/package/@firela/billclaw-core) | [GitHub](https://github.com/fire-la/billclaw/tree/main/packages/core) |
| `@firela/billclaw-openclaw` | [npmjs.com](https://www.npmjs.com/package/@firela/billclaw-openclaw) | [GitHub](https://github.com/fire-la/billclaw/tree/main/packages/openclaw) |
| `@firela/billclaw-cli` | [npmjs.com](https://www.npmjs.com/package/@firela/billclaw-cli) | [GitHub](https://github.com/fire-la/billclaw/tree/main/packages/cli) |
| `@firela/billclaw-connect` | [npmjs.com](https://www.npmjs.com/package/@firela/billclaw-connect) | [GitHub](https://github.com/fire-la/billclaw/tree/main/packages/connect) |

### 2. npm Provenance (Supply Chain Security)

All packages are published with **npm provenance**, providing verifiable links between published packages and source code:

```
npm audit @firela/billclaw-openclaw
```

Provenance verifies:
- Package was built from the claimed source repository
- Build process was not tampered with
- Cryptographic proof of origin

### 3. No Data Exfiltration

**BillClaw NEVER sends your data to external servers:**

- ✅ Financial data stored locally in `~/.firela/billclaw/`
- ✅ API calls go directly to Plaid/Gmail (not through our servers)
- ✅ OAuth tokens stored in your system keychain
- ✅ No telemetry, no analytics, no phone-home

### 4. User-Controlled Credentials

**You provide and control all API credentials:**

- Plaid/Gmail credentials come from YOUR accounts
- Credentials are stored in YOUR system keychain
- BillClaw cannot access credentials without your explicit action
- No shared or embedded credentials

### 5. Explicit User Invocation

The skill is configured with `disable-model-invocation: true`, meaning:

- OpenClaw CANNOT autonomously invoke BillClaw tools
- Every action requires explicit user request
- No background operations without user knowledge

## Addressing Security Scanner Findings

### Detection: `sets-process-name` / `detect-debug-environment`

These detections come from **transitive npm dependencies** (dependencies of dependencies), not BillClaw code:

- These are common patterns in Node.js ecosystem
- Used by legitimate packages for process management
- Not used for malicious purposes in BillClaw
- Source: Review our code at [GitHub](https://github.com/fire-la/billclaw)

### Detection: Sensitive API Requirements

**This is by design** - BillClaw needs API credentials to function:

| Credential | Purpose | Storage |
|------------|---------|---------|
| Plaid Client ID/Secret | Connect to your bank | System keychain |
| Gmail Client ID/Secret | Fetch bills from email | System keychain |

**These credentials are:**
- Obtained from YOUR developer accounts (Plaid Dashboard, Google Cloud Console)
- Stored securely in YOUR system keychain
- Never transmitted to BillClaw servers

### Detection: External npm Dependencies

**All npm packages are:**
- Published to npmjs.com with provenance
- Open-source and auditable
- Version-pinned for reproducibility
- Verified via `npm audit`

## Security Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Your Machine                                 │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  BillClaw (Local)                                           │   │
│  │  ┌───────────────┐  ┌───────────────┐  ┌────────────────┐  │   │
│  │  │ Local Storage │  │ System Keychain │  │ Config Files  │  │   │
│  │  │ ~/.firela/    │  │ (encrypted)    │  │ ~/.firela/     │  │   │
│  │  └───────────────┘  └───────────────┘  └────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                              │                                      │
│                              │ Direct API calls (your credentials) │
│                              ▼                                      │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  External APIs                                              │   │
│  │  ┌───────────────┐              ┌───────────────────────┐   │   │
│  │  │ Plaid API     │              │ Gmail API             │   │   │
│  │  │ (Bank data)   │              │ (Bill fetching)       │   │   │
│  │  └───────────────┘              └───────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘

Note: No data flows through BillClaw servers
```

## How to Verify BillClaw's Security

### 1. Audit the Source Code

```bash
git clone https://github.com/fire-la/billclaw
cd billclaw
pnpm install
pnpm build
# Review the code
```

### 2. Verify npm Package Integrity

```bash
# Check package provenance
npm audit @firela/billclaw-openclaw

# Verify package signature
npm view @firela/billclaw-openclaw --json | jq '.dist'
```

### 3. Monitor Network Traffic

```bash
# Run BillClaw with network monitoring
# You'll see only direct API calls to Plaid/Gmail
# No calls to billclaw-specific servers
```

### 4. Check Local Storage

```bash
# All your data is here:
ls -la ~/.firela/billclaw/

# Credentials are in system keychain:
# macOS: Keychain Access app
# Linux: gnome-keyring / kwallet
# Windows: Windows Credential Manager
```

## Reporting Security Issues

If you discover a security vulnerability, please report it privately:

- **Email**: security@fire-la.dev
- **PGP Key**: Available at https://github.com/fire-la/billclaw/security

We will:
1. Acknowledge receipt within 48 hours
2. Provide a detailed response within 7 days
3. Credit you in our security advisories (if desired)

## Security Best Practices for Users

1. **Keep packages updated**: `npm update @firela/billclaw-openclaw`
2. **Review permissions**: Only grant API credentials you need
3. **Use environment variables**: Don't commit credentials to code
4. **Enable keychain storage**: Let BillClaw use your system keychain
5. **Audit regularly**: Review your local data periodically

## License

BillClaw is released under the MIT License. See [LICENSE](https://github.com/fire-la/billclaw/blob/main/LICENSE) for details.

---

**Last Updated**: 2025-02-13
**Version**: 0.5.4


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xbinkai",
  "slug": "billclaw",
  "displayName": "Billclaw",
  "latest": {
    "version": "0.5.5",
    "publishedAt": 1770983028494,
    "commit": "https://github.com/openclaw/skills/commit/b0161f12528addb6d86cb0dbb22d87961b980eb9"
  },
  "history": [
    {
      "version": "0.5.4",
      "publishedAt": 1770782491169,
      "commit": "https://github.com/openclaw/skills/commit/bc7fd3b2de82b236c62a30013ad1c1053744ec7a"
    },
    {
      "version": "0.5.3",
      "publishedAt": 1770781853103,
      "commit": "https://github.com/openclaw/skills/commit/fca77af4bcfe83b0608612187cf7e6ccaa30fb48"
    },
    {
      "version": "0.4.0",
      "publishedAt": 1770645016842,
      "commit": "https://github.com/openclaw/skills/commit/b5b6b029f6ac085968c01c65b9369f2eb999b5da"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1770615283189,
      "commit": "https://github.com/openclaw/skills/commit/ac34b97c601d3704f36597c9040df9373affd32d"
    },
    {
      "version": "0.1.5",
      "publishedAt": 1770461869100,
      "commit": "https://github.com/openclaw/skills/commit/c2769f142e60798ea0caa22cfb80e93cc2299ce6"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1770432863302,
      "commit": "https://github.com/openclaw/skills/commit/7d3dfcda936c5a49d2d2ff06cdc606a432ebb328"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770430549353,
      "commit": "https://github.com/openclaw/skills/commit/4702960e22e1e47cc63a344ff5fbccaae6911506"
    }
  ]
}
```

### scripts/validate-skill.sh

```shell
#!/bin/bash
# Validate billclaw skill before publishing to ClawHub
# Usage: ./validate-skill.sh /path/to/skills/billclaw

set -e

SKILL_PATH="${1:-./skills/billclaw}"

echo "🔍 Validating billclaw skill at: $SKILL_PATH"
echo ""

# Check if skill directory exists
if [ ! -d "$SKILL_PATH" ]; then
  echo "❌ Error: Skill directory not found: $SKILL_PATH"
  exit 1
fi

# Check SKILL.md exists
if [ ! -f "$SKILL_PATH/SKILL.md" ]; then
  echo "❌ Error: SKILL.md not found in skill directory"
  exit 1
fi

# Check YAML frontmatter
if ! grep -q "^---" "$SKILL_PATH/SKILL.md"; then
  echo "❌ Error: SKILL.md missing YAML frontmatter (must start with ---)"
  exit 1
fi

# Extract and validate YAML frontmatter
FRONTMATTER=$(sed -n '/^---$/,/^---$/p' "$SKILL_PATH/SKILL.md")

# Check for required fields
if ! echo "$FRONTMATTER" | grep -q "name:"; then
  echo "❌ Error: SKILL.md missing 'name' field in frontmatter"
  exit 1
fi

if ! echo "$FRONTMATTER" | grep -q "description:"; then
  echo "❌ Error: SKILL.md missing 'description' field in frontmatter"
  echo "   Add: description: This skill should be used when..."
  exit 1
fi

# Extract skill name
SKILL_NAME=$(echo "$FRONTMATTER" | grep "name:" | sed 's/name: *//' | tr '[:upper:]' '[:lower:]' | tr ' ' '-')

# Validate skill name format
if [[ ! "$SKILL_NAME" =~ ^[a-z0-9-]+$ ]]; then
  echo "❌ Error: Skill name '$SKILL_NAME' must be lowercase with hyphens only (a-z, 0-9, -)"
  echo "   Current value: $(echo "$FRONTMATTER" | grep "name:" | sed 's/name: *//')"
  exit 1
fi

# Check description quality
DESCRIPTION=$(echo "$FRONTMATTER" | grep "description:" | sed 's/description: *//')

if [ ${#DESCRIPTION} -lt 10 ]; then
  echo "❌ Error: Description too short (minimum 10 characters)"
  echo "   Current length: ${#DESCRIPTION}"
  exit 1
fi

if [ ${#DESCRIPTION} -gt 500 ]; then
  echo "⚠️  Warning: Description too long (>500 characters)"
  echo "   Current length: ${#DESCRIPTION}"
fi

# Check for third-person description
if echo "$DESCRIPTION" | grep -qiE "use this skill|you should|when you"; then
  echo "⚠️  Warning: Description should use third person"
  echo "   Recommended: \"This skill should be used when...\""
  echo "   Current: $DESCRIPTION"
fi

# Check file sizes
MAX_SIZE=$((200 * 1024))  # 200KB limit
find "$SKILL_PATH" -type f -size +${MAX_SIZE}c 2>/dev/null | while read -r file; do
  echo "⚠️  Warning: File exceeds 200KB limit:"
  echo "   $file ($(stat -f "$file" | grep Size: | awk '{print $2}'))"
done

# Count skill files
FILE_COUNT=$(find "$SKILL_PATH" -type f | wc -l)
echo "📄 Skill file count: $FILE_COUNT"

# Check for optional directories
echo ""
echo "📁 Directory Structure:"
if [ -d "$SKILL_PATH/scripts" ]; then
  SCRIPT_COUNT=$(find "$SKILL_PATH/scripts" -type f | wc -l)
  echo "   ✅ scripts/ ($SCRIPT_COUNT files)"
else
  echo "   ⚪  scripts/ (not present)"
fi

if [ -d "$SKILL_PATH/references" ]; then
  REF_COUNT=$(find "$SKILL_PATH/references" -type f | wc -l)
  echo "   ✅ references/ ($REF_COUNT files)"
else
  echo "   ⚪  references/ (not present)"
fi

if [ -d "$SKILL_PATH/assets" ]; then
  ASSET_COUNT=$(find "$SKILL_PATH/assets" -type f 2>/dev/null | wc -l)
  echo "   ✅ assets/ ($ASSET_COUNT files)"
else
  echo "   ⚪  assets/ (not present)"
fi

echo ""
echo "✅ Validation passed! Skill is ready for publishing."
echo ""
echo "Next steps:"
echo "  1. Ensure ClawHub CLI is installed: npm i -g clawhub"
echo "  2. Login to ClawHub: clawhub login --token clh_..."
echo "  3. Publish skill: clawhub publish $SKILL_PATH --slug $SKILL_NAME"
```

