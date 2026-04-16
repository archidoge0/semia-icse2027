---
name: openclaw-doctor-pro
description: Comprehensive diagnostic, error-fixing, and skill recommendation tool for OpenClaw
license: MIT
version: 1.0.0
homepage: https://github.com/PhenixStar/openclaw-doctor-pro
user-invocable: true
disable-model-invocation: false
metadata:
  {
    "openclaw": {
      "emoji": "🏥",
      "requires": {
        "bins": ["python3"],
        "env": []
      },
      "install": [
        {
          "id": "pip-deps",
          "kind": "shell",
          "command": "pip install click rich requests beautifulsoup4",
          "label": "Install Python dependencies"
        }
      ]
    }
  }
---

# OpenClaw Doctor Pro

Ultimate diagnostic, error-fixing, and skill recommendation tool for OpenClaw.

## When to Use

Activate when user wants to:
- Diagnose OpenClaw errors or issues
- Auto-fix common problems
- Find and recommend ClawHub skills
- Run extended health checks
- Setup OpenClaw for first time
- Update documentation and caches

## Available Tools

### Error Fixer
Diagnose and auto-fix OpenClaw errors.
```bash
# Diagnose by error code
python3 {baseDir}/scripts/error-fixer.py --error 401

# Analyze log file
python3 {baseDir}/scripts/error-fixer.py --input /path/to/log

# Auto-fix safe issues
python3 {baseDir}/scripts/error-fixer.py --error EADDRINUSE --auto-fix

# List errors by category
python3 {baseDir}/scripts/error-fixer.py --category authentication
```

### Skill Recommender
Smart ClawHub skill recommendations.
```bash
# Recommend for channel
python3 {baseDir}/scripts/skill-recommender.py --channel whatsapp --top 5

# Recommend by use case
python3 {baseDir}/scripts/skill-recommender.py --use-case "image generation"

# Auto-detect from config
python3 {baseDir}/scripts/skill-recommender.py --auto-detect

# Check for updates
python3 {baseDir}/scripts/skill-recommender.py --check-updates
```

### Enhanced Doctor
Extended diagnostic checks.
```bash
# Full diagnostics
python3 {baseDir}/scripts/enhanced-doctor.py

# Deep scan with log analysis
python3 {baseDir}/scripts/enhanced-doctor.py --deep

# JSON output
python3 {baseDir}/scripts/enhanced-doctor.py --json
```

### Self-Updater
Keep references and caches current.
```bash
# Check what's outdated
python3 {baseDir}/scripts/self-updater.py --check

# Update everything
python3 {baseDir}/scripts/self-updater.py --update

# Update only skill cache
python3 {baseDir}/scripts/self-updater.py --update --skills-only
```

### Setup Wizard
Interactive first-time setup.
```bash
# Interactive setup
python3 {baseDir}/scripts/setup-wizard.py

# Check prerequisites only
python3 {baseDir}/scripts/setup-wizard.py --check-only
```

## Reference Files
- [Error Catalog](references/error-catalog.md) - Master error index
- [Auto-Fix Capabilities](references/auto-fix-capabilities.md) - Safe vs manual fixes
- [Diagnostic Commands](references/diagnostic-commands.md) - CLI quick reference
- [Troubleshooting Workflow](references/troubleshooting-workflow.md) - Decision tree
- [Authentication Errors](references/authentication-errors.md) - Auth issues
- [Rate Limiting Errors](references/rate-limiting-errors.md) - Quota management
- [Gateway Errors](references/gateway-errors.md) - Network issues
- [Channel Errors](references/channel-errors.md) - Channel-specific
- [Sandbox Errors](references/sandbox-errors.md) - Docker issues
- [Configuration Errors](references/configuration-errors.md) - Config problems
- [Installation Errors](references/installation-errors.md) - Setup issues
- [ClawHub Integration](references/clawhub-integration.md) - Skill management

## Templates
- [Error Report](templates/error-report.md) - Diagnostic output format
- [Recommendation Report](templates/recommendation-report.md) - Skill suggestions format

## [Additional Markdown]

### README.md

# OpenClaw Doctor Pro

Comprehensive diagnostic, error-fixing, and skill recommendation tool for OpenClaw.

## What is OpenClaw Doctor Pro?

OpenClaw Doctor Pro is an advanced troubleshooting suite for [OpenClaw](https://github.com/openclaw/openclaw) - a self-hosted AI gateway that connects messaging apps (WhatsApp, Telegram, Discord, Slack, Signal) to AI agents.

**Key Features:**
- 🔍 Automated error diagnosis across 10 error categories
- 🔧 Auto-fix capabilities for 40+ common issues
- 💡 Smart skill recommendations from ClawHub (5,700+ skills)
- 📊 Deep health checks and performance monitoring
- 📚 Comprehensive reference documentation
- 🎯 Interactive setup wizard for first-time users

## Quick Start

### Installation

```bash
# Install dependencies
pip install click rich requests beautifulsoup4

# Run diagnostic
python3 scripts/enhanced-doctor.py

# Fix errors automatically
python3 scripts/error-fixer.py --fix-all-safe

# Get skill recommendations
python3 scripts/skill-recommender.py --auto-detect
```

### First-Time Setup

```bash
# Interactive setup wizard
python3 scripts/setup-wizard.py

# Or check prerequisites only
python3 scripts/setup-wizard.py --check-only
```

## Tools Overview

### 1. Enhanced Doctor
Extended diagnostic checks beyond built-in `openclaw doctor`.

```bash
# Full diagnostics
python3 scripts/enhanced-doctor.py

# Deep scan with log analysis
python3 scripts/enhanced-doctor.py --deep

# JSON output
python3 scripts/enhanced-doctor.py --json
```

### 2. Error Fixer
Diagnose and auto-fix OpenClaw errors.

```bash
# Diagnose by error code
python3 scripts/error-fixer.py --error 401

# Analyze log file
python3 scripts/error-fixer.py --input /path/to/log

# Auto-fix safe issues
python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix

# List errors by category
python3 scripts/error-fixer.py --category authentication
```

### 3. Skill Recommender
Smart ClawHub skill recommendations.

```bash
# Recommend for channel
python3 scripts/skill-recommender.py --channel whatsapp --top 5

# Recommend by use case
python3 scripts/skill-recommender.py --use-case "image generation"

# Auto-detect from config
python3 scripts/skill-recommender.py --auto-detect

# Check for updates
python3 scripts/skill-recommender.py --check-updates
```

### 4. Self-Updater
Keep references and caches current.

```bash
# Check what's outdated
python3 scripts/self-updater.py --check

# Update everything
python3 scripts/self-updater.py --update

# Update only skill cache
python3 scripts/self-updater.py --update --skills-only
```

### 5. Setup Wizard
Interactive first-time setup.

```bash
# Interactive setup
python3 scripts/setup-wizard.py

# Check prerequisites only
python3 scripts/setup-wizard.py --check-only
```

## Documentation Structure

### Reference Documentation (`references/`)

Comprehensive guides covering all aspects of OpenClaw troubleshooting:

| File | Description |
|------|-------------|
| [error-catalog.md](references/error-catalog.md) | Master index of all error types (10 categories, 50+ errors) |
| [authentication-errors.md](references/authentication-errors.md) | 401, API keys, tokens, env vars |
| [rate-limiting-errors.md](references/rate-limiting-errors.md) | 429, quotas, throttling, retry strategies |
| [gateway-errors.md](references/gateway-errors.md) | 502, port conflicts, network issues |
| [channel-errors.md](references/channel-errors.md) | WhatsApp, Telegram, Discord, Slack, Signal |
| [sandbox-errors.md](references/sandbox-errors.md) | Docker, containers, OOM, timeouts |
| [configuration-errors.md](references/configuration-errors.md) | Config validation, schema, types |
| [installation-errors.md](references/installation-errors.md) | Node.js, pnpm, PATH, dependencies |
| [diagnostic-commands.md](references/diagnostic-commands.md) | CLI command reference |
| [clawhub-integration.md](references/clawhub-integration.md) | Skill management, publishing |
| [auto-fix-capabilities.md](references/auto-fix-capabilities.md) | What can be auto-fixed |
| [troubleshooting-workflow.md](references/troubleshooting-workflow.md) | Decision trees and flows |

### Templates (`templates/`)

Report templates for consistent output:

| File | Purpose |
|------|---------|
| [error-report.md](templates/error-report.md) | Error diagnostic report format |
| [recommendation-report.md](templates/recommendation-report.md) | Skill recommendation report format |

## Error Categories

OpenClaw Doctor Pro handles 10 error categories:

1. **Authentication** - API keys, tokens, credentials
2. **Rate Limiting** - Quotas, throttling, burst limits
3. **Gateway** - Network, ports, connectivity
4. **Channels** - WhatsApp, Telegram, Discord, Slack, Signal
5. **Sandbox** - Docker, containers, execution
6. **Configuration** - Schema, validation, types
7. **Installation** - Dependencies, versions, PATH
8. **Plugins** - Loading, initialization, versions
9. **Skills** - ClawHub, execution, manifests
10. **System** - Disk, memory, permissions

## Auto-Fix Capabilities

### Safety Levels

- ✅ **Safe** - Fully automated, no user confirmation needed
- ⚠️ **Moderate** - Automated with optional confirmation
- 🔴 **Risky** - Requires explicit user confirmation
- ❌ **Manual** - Cannot auto-fix, guidance provided

### Examples

**Safe Auto-Fixes:**
- Increase sandbox timeout
- Enable retry strategy
- Convert config value types
- Migrate deprecated keys
- Refresh auth tokens

**Moderate Auto-Fixes:**
- Kill process on port (EADDRINUSE)
- Fix workspace permissions
- Install missing packages
- Re-set webhooks

**Risky Auto-Fixes:**
- Regenerate gateway token
- Start Docker daemon
- Install Signal CLI
- Modify firewall rules

See [auto-fix-capabilities.md](references/auto-fix-capabilities.md) for complete list.

## Common Workflows

### Gateway Won't Start
```bash
# 1. Run diagnostics
python3 scripts/enhanced-doctor.py

# 2. Fix common issues
python3 scripts/error-fixer.py --fix-all-safe

# 3. Check port
lsof -i :18789

# 4. Fix port conflict if needed
python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix
```

### Channel Not Working
```bash
# 1. Check channel status
openclaw channels status whatsapp

# 2. View channel-specific errors
python3 scripts/error-fixer.py --category channel

# 3. Test channel
openclaw channels test whatsapp

# 4. Follow channel-specific guide
# See references/channel-errors.md
```

### API Rate Limits
```bash
# 1. Check quota
openclaw quota show

# 2. Enable retry strategy
python3 scripts/error-fixer.py --error 429 --auto-fix

# 3. Enable fallback provider
openclaw config set ai.fallback.enabled true
```

### Find Relevant Skills
```bash
# 1. Auto-detect needs
python3 scripts/skill-recommender.py --auto-detect

# 2. Install recommended
openclaw skills install skill-name

# 3. Check updates
python3 scripts/skill-recommender.py --check-updates
```

## ClawHub Integration

Access to 5,700+ skills across categories:

**Categories:**
- AI & Machine Learning (image gen, embeddings, sentiment)
- Automation (workflows, schedulers, triggers)
- Utilities (PDF, image tools, converters)
- Integrations (Google, GitHub, Zapier)
- Communication (email, SMS, notifications)
- Data (databases, analytics, visualization)

**Popular Skills:**
- `image-generator-pro` - Multi-provider image generation
- `pdf-toolkit` - Complete PDF manipulation
- `workflow-builder` - Visual automation
- `google-workspace` - Google integration
- `auto-responder` - Smart responses

See [clawhub-integration.md](references/clawhub-integration.md) for details.

## Project Structure

```
openclaw-doctor-pro/
├── SKILL.md                          # ClawHub manifest
├── README.md                         # This file
├── scripts/
│   ├── enhanced-doctor.py           # Extended diagnostics
│   ├── error-fixer.py               # Auto-fix errors
│   ├── skill-recommender.py         # Skill recommendations
│   ├── self-updater.py              # Update tool
│   └── setup-wizard.py              # First-time setup
├── references/
│   ├── error-catalog.md             # Error index
│   ├── authentication-errors.md     # Auth issues
│   ├── rate-limiting-errors.md      # Rate limits
│   ├── gateway-errors.md            # Gateway issues
│   ├── channel-errors.md            # Channel issues
│   ├── sandbox-errors.md            # Sandbox issues
│   ├── configuration-errors.md      # Config issues
│   ├── installation-errors.md       # Install issues
│   ├── diagnostic-commands.md       # CLI reference
│   ├── clawhub-integration.md       # Skill management
│   ├── auto-fix-capabilities.md     # Fix reference
│   └── troubleshooting-workflow.md  # Decision trees
├── templates/
│   ├── error-report.md              # Error report template
│   └── recommendation-report.md     # Recommendation template
├── data/
│   ├── error-patterns.json          # Error definitions
│   └── skills-cache.json            # ClawHub cache
└── cache/
    └── skill-recommendations.json   # Cached recommendations
```

## Requirements

- Python 3.8+
- OpenClaw installed
- Dependencies: `click`, `rich`, `requests`, `beautifulsoup4`

## Installation

```bash
# Clone or download
git clone https://github.com/username/openclaw-doctor-pro.git
cd openclaw-doctor-pro

# Install dependencies
pip install click rich requests beautifulsoup4

# Run setup wizard
python3 scripts/setup-wizard.py
```

## Contributing

Contributions welcome! Areas to improve:

- Add more error patterns
- Enhance auto-fix recipes
- Improve skill recommendations
- Add more platform support
- Update documentation

## License

MIT License - See LICENSE file for details.

## Support

- GitHub Issues: https://github.com/openclaw/openclaw/issues
- OpenClaw Docs: https://docs.openclaw.io
- Community Discord: https://discord.gg/openclaw

## Acknowledgments

Built for the OpenClaw community. Special thanks to:
- OpenClaw core team
- ClawHub contributors
- Community testers and feedback providers

---

**OpenClaw Doctor Pro** - Because every gateway needs a doctor 🏥

### references/authentication-errors.md

# Authentication Errors

Complete guide to diagnosing and fixing OpenClaw authentication issues.

## Error Types

### 401 Unauthorized

**Symptoms:**
- API requests return 401 status
- "Unauthorized" or "Invalid credentials" messages
- Gateway rejects AI provider requests

**Common Causes:**
- Missing API key in .env file
- Incorrect API key value
- API key not activated with provider
- Typo in environment variable name

**Diagnostic Commands:**
```bash
# Check if API keys are set
openclaw config get ai.provider.apiKey

# Verify environment variables
env | grep -i api_key

# Test provider connection
openclaw doctor --check-auth
```

**Fix:**
```bash
# Set API key via CLI
openclaw config set ai.openai.apiKey "sk-..."

# Or edit .env file
echo "OPENAI_API_KEY=sk-..." >> .env

# Restart gateway
openclaw restart
```

**Auto-Fix Available:** Yes
```bash
python3 scripts/error-fixer.py --error 401 --auto-fix
```

---

### INVALID_API_KEY

**Symptoms:**
- Error message: "API key format invalid"
- Provider returns authentication error
- Key validation fails

**Common Causes:**
- API key missing prefix (e.g., `sk-` for OpenAI)
- Extra whitespace or newlines in key
- Copy-paste truncation
- Wrong provider key used

**Diagnostic Commands:**
```bash
# Validate key format
python3 scripts/error-fixer.py --error INVALID_API_KEY --validate

# Check key length and prefix
openclaw config get ai.provider.apiKey | wc -c
```

**Fix:**
```bash
# Get new key from provider dashboard
# OpenAI: https://platform.openai.com/api-keys
# Anthropic: https://console.anthropic.com/settings/keys
# Google: https://makersuite.google.com/app/apikey

# Set correct key
openclaw config set ai.openai.apiKey "sk-proj-..."

# Clear any cached credentials
openclaw cache clear --auth
```

**Auto-Fix Available:** Yes (detects format issues)

---

### TOKEN_EXPIRED

**Symptoms:**
- "Token expired" error messages
- Authentication works initially then fails
- Intermittent 401 errors

**Common Causes:**
- Session token TTL exceeded
- Gateway token not refreshed
- Clock skew between client/server

**Diagnostic Commands:**
```bash
# Check token expiry
openclaw status --show-tokens

# Verify system time
date && curl -I https://www.google.com | grep Date
```

**Fix:**
```bash
# Refresh gateway token
openclaw auth refresh

# Or restart to get new token
openclaw restart

# Sync system time (if clock skew)
sudo ntpdate -s time.nist.gov  # Linux
```

**Auto-Fix Available:** Yes

---

### MISSING_ENV_VAR

**Symptoms:**
- Error: "Required environment variable not set"
- Config validation fails
- Provider initialization errors

**Common Causes:**
- .env file not loaded
- Variable name typo
- .env.example not copied to .env
- Running from wrong directory

**Required Variables:**
```
OPENAI_API_KEY          # For OpenAI
ANTHROPIC_API_KEY       # For Claude
GOOGLE_API_KEY          # For Gemini
GATEWAY_TOKEN           # For gateway auth
WHATSAPP_TOKEN          # For WhatsApp channel
TELEGRAM_BOT_TOKEN      # For Telegram
DISCORD_BOT_TOKEN       # For Discord
SLACK_BOT_TOKEN         # For Slack
```

**Diagnostic Commands:**
```bash
# Check which vars are missing
openclaw doctor --check-env

# List all expected vars
cat .env.example
```

**Fix:**
```bash
# Copy example and edit
cp .env.example .env
nano .env

# Or set individually
openclaw config set env.OPENAI_API_KEY "sk-..."

# Verify all required vars set
openclaw config validate
```

**Auto-Fix Available:** Partial (can template .env, user must add keys)

---

### GATEWAY_TOKEN_MISMATCH

**Symptoms:**
- Channel connections fail authentication
- Gateway rejects client requests
- "Token mismatch" error in logs

**Common Causes:**
- Different GATEWAY_TOKEN in .env vs running instance
- Gateway restarted with new token
- Multiple OpenClaw instances running
- Client using cached old token

**Diagnostic Commands:**
```bash
# Check running gateway token
openclaw status --show-gateway-token

# Compare with config
openclaw config get gateway.token

# Check for multiple instances
ps aux | grep openclaw
```

**Fix:**
```bash
# Stop all instances
killall openclaw

# Generate new token
openclaw auth generate-token

# Update all clients with new token
openclaw channels update-token

# Restart gateway
openclaw start
```

**Auto-Fix Available:** No (requires manual coordination)

---

## Prevention Best Practices

1. **Use .env file:** Don't hardcode keys in config
2. **Validate on start:** Enable `validateAuth: true` in config
3. **Rotate regularly:** Set up key rotation schedule
4. **Monitor expiry:** Use `openclaw status --watch` to track token TTL
5. **Secure storage:** Use secrets manager for production

## Quick Diagnostic Ladder

1. Run `openclaw doctor --check-auth`
2. Verify .env file exists and is loaded
3. Check API key format and prefix
4. Test provider connection directly
5. Review gateway logs: `openclaw logs --auth-only`
6. Validate system time sync
7. Clear auth cache and restart

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Configuration Errors](configuration-errors.md) - Config issues
- [Diagnostic Commands](diagnostic-commands.md) - CLI reference

### references/auto-fix-capabilities.md

# Auto-Fix Capabilities

Complete reference for automated error fixes in OpenClaw Doctor Pro.

## Fix Safety Levels

| Safety Level | Description | User Confirmation | Rollback Available |
|--------------|-------------|-------------------|-------------------|
| **Safe** | No risk, fully reversible | No | Yes |
| **Moderate** | Low risk, config changes only | Optional | Yes |
| **Risky** | Potential data impact | Required | Partial |
| **Manual** | Cannot auto-fix, guidance provided | N/A | N/A |

## Auto-Fix Recipes

### Authentication Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| 401 | Set API key from env | Safe | Reads API key from .env and sets in config |
| INVALID_API_KEY | Validate and prompt | Moderate | Validates format, prompts for new key if invalid |
| TOKEN_EXPIRED | Refresh token | Safe | Calls auth refresh endpoint |
| MISSING_ENV_VAR | Template .env file | Moderate | Creates .env from .env.example |
| GATEWAY_TOKEN_MISMATCH | Regenerate token | Risky | Generates new token, updates all channels |

**Commands:**
```bash
# Auto-fix auth errors
python3 scripts/error-fixer.py --error 401 --auto-fix
python3 scripts/error-fixer.py --category authentication --auto-fix

# With confirmation
python3 scripts/error-fixer.py --error GATEWAY_TOKEN_MISMATCH --auto-fix --confirm
```

---

### Rate Limiting Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| 429 | Enable retry strategy | Safe | Adds exponential backoff config |
| QUOTA_EXCEEDED | Enable fallback provider | Moderate | Switches to alternate provider |
| PROVIDER_THROTTLE | Reduce request rate | Safe | Lowers RPM in config |
| CONCURRENT_LIMIT | Reduce concurrency | Safe | Lowers max concurrent requests |
| BURST_LIMIT | Add burst protection | Safe | Enables rate limiting per second |

**Commands:**
```bash
# Auto-fix rate limits
python3 scripts/error-fixer.py --error 429 --auto-fix

# Apply recommended config
python3 scripts/error-fixer.py --error QUOTA_EXCEEDED --apply-recommended
```

**What Gets Changed:**
```yaml
# Before
ai:
  retryStrategy:
    enabled: false

# After (429 fix)
ai:
  retryStrategy:
    enabled: true
    maxRetries: 3
    backoffMs: 1000
    backoffMultiplier: 2
    jitter: true
```

---

### Gateway Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| 502 | Restart gateway | Safe | Executes `openclaw restart` |
| EADDRINUSE | Kill process on port | Moderate | Finds and kills process using port 18789 |
| ECONNREFUSED | Fix binding + restart | Moderate | Sets host to 0.0.0.0, restarts gateway |
| NETWORK_TIMEOUT | Increase timeouts | Safe | Raises timeout values in config |
| DNS_RESOLUTION | Set public DNS | Moderate | Configures 8.8.8.8 and 1.1.1.1 |

**Commands:**
```bash
# Auto-fix port conflict
python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix

# Dry-run (show what would change)
python3 scripts/error-fixer.py --error ECONNREFUSED --auto-fix --dry-run
```

**EADDRINUSE Fix Process:**
```bash
# Step 1: Detect process
lsof -t -i:18789

# Step 2: Attempt graceful shutdown
kill -15 <PID>
sleep 2

# Step 3: Force kill if needed
kill -9 <PID>

# Step 4: Verify port free
lsof -i:18789 || echo "Port available"

# Step 5: Start gateway
openclaw start
```

---

### Channel Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| WHATSAPP_NOT_LINKED | Initiate linking | Manual | Guides through QR code linking |
| TELEGRAM_WEBHOOK_FAIL | Re-set webhook | Moderate | Calls Telegram API to set webhook |
| DISCORD_INVALID_PERMS | Generate invite URL | Safe | Creates invite with correct permissions |
| SLACK_BOLT_ERROR | Refresh tokens | Moderate | Regenerates OAuth tokens |
| SIGNAL_CLI_MISSING | Install Signal CLI | Risky | Downloads and installs Signal CLI binary |

**Commands:**
```bash
# Auto-fix Telegram webhook
python3 scripts/error-fixer.py --error TELEGRAM_WEBHOOK_FAIL --auto-fix

# Install Signal CLI
python3 scripts/error-fixer.py --error SIGNAL_CLI_MISSING --auto-fix --confirm
```

**SIGNAL_CLI_MISSING Fix Process:**
```bash
# Step 1: Detect OS
OS=$(uname -s)

# Step 2: Download binary
wget https://github.com/AsamK/signal-cli/releases/download/v0.11.11/signal-cli-0.11.11-Linux.tar.gz

# Step 3: Extract
tar xf signal-cli-*.tar.gz -C /opt

# Step 4: Symlink
sudo ln -sf /opt/signal-cli-*/bin/signal-cli /usr/local/bin/

# Step 5: Verify
signal-cli --version

# Step 6: Update config
openclaw config set channels.signal.cliPath "/usr/local/bin/signal-cli"
```

---

### Sandbox Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| DOCKER_NOT_RUNNING | Start Docker daemon | Risky | Executes `systemctl start docker` |
| CONTAINER_OOM | Increase memory limit | Safe | Raises memory limit to 2GB |
| SANDBOX_TIMEOUT | Increase timeout | Safe | Raises execution timeout to 5 minutes |
| WORKSPACE_MOUNT_FAIL | Create workspace dir | Moderate | Creates and sets permissions on workspace |
| PERMISSION_DENIED | Fix ownership | Moderate | Chowns workspace to UID 1000 |

**Commands:**
```bash
# Auto-fix memory issues
python3 scripts/error-fixer.py --error CONTAINER_OOM --auto-fix

# Fix workspace permissions
python3 scripts/error-fixer.py --error WORKSPACE_MOUNT_FAIL --auto-fix
```

**CONTAINER_OOM Fix Changes:**
```yaml
# Before
sandbox:
  memory:
    limit: "512MB"

# After
sandbox:
  memory:
    limit: "2GB"
    swap: "4GB"
  monitoring:
    memory:
      enabled: true
      alertThreshold: 85
```

---

### Configuration Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| CONFIG_SCHEMA_INVALID | Auto-correct schema | Safe | Fixes common YAML/JSON syntax errors |
| MISSING_REQUIRED_FIELD | Add with defaults | Safe | Adds missing fields with default values |
| INVALID_VALUE_TYPE | Convert types | Safe | Converts strings to numbers, booleans, etc. |
| DEPRECATED_KEY | Migrate config | Safe | Renames deprecated keys to new format |
| CONFIG_PARSE_ERROR | Restore backup | Moderate | Restores last known good config |

**Commands:**
```bash
# Auto-fix config issues
python3 scripts/error-fixer.py --error CONFIG_SCHEMA_INVALID --auto-fix

# Migrate deprecated keys
python3 scripts/error-fixer.py --error DEPRECATED_KEY --auto-fix
```

**Type Conversion Examples:**
```yaml
# Before (INVALID_VALUE_TYPE)
gateway:
  port: "18789"           # String
  cors:
    enabled: "true"       # String

# After (auto-fixed)
gateway:
  port: 18789             # Number
  cors:
    enabled: true         # Boolean
```

---

### Installation Errors

| Error | Fix Recipe | Safety | What It Does |
|-------|-----------|--------|--------------|
| NODE_VERSION_OLD | Guide NVM install | Manual | Provides installation commands |
| PNPM_NOT_FOUND | Install pnpm | Moderate | Runs `npm install -g pnpm` |
| NPM_INSTALL_FAILED | Clear cache + retry | Moderate | Clears npm cache, retries install |
| PATH_NOT_SET | Add to PATH | Moderate | Adds npm bin to shell profile |
| DEPENDENCY_CONFLICT | Use legacy peer deps | Safe | Retries with `--legacy-peer-deps` |

**Commands:**
```bash
# Auto-fix pnpm missing
python3 scripts/error-fixer.py --error PNPM_NOT_FOUND --auto-fix

# Fix PATH
python3 scripts/error-fixer.py --error PATH_NOT_SET --auto-fix
```

**PATH_NOT_SET Fix Process:**
```bash
# Step 1: Detect shell
SHELL_NAME=$(basename "$SHELL")

# Step 2: Get npm bin path
NPM_BIN=$(npm bin -g)

# Step 3: Add to profile
if [ "$SHELL_NAME" = "bash" ]; then
  echo 'export PATH="'$NPM_BIN':$PATH"' >> ~/.bashrc
  source ~/.bashrc
elif [ "$SHELL_NAME" = "zsh" ]; then
  echo 'export PATH="'$NPM_BIN':$PATH"' >> ~/.zshrc
  source ~/.zshrc
fi

# Step 4: Verify
which openclaw
```

---

## Batch Auto-Fix

### Fix All Safe Issues
```bash
# Auto-fix everything marked as "Safe"
python3 scripts/error-fixer.py --fix-all-safe

# Expected output:
# ✓ Fixed: SANDBOX_TIMEOUT (increased to 300s)
# ✓ Fixed: INVALID_VALUE_TYPE (converted 3 fields)
# ✓ Fixed: DEPRECATED_KEY (migrated 5 keys)
# ⚠ Skipped: GATEWAY_TOKEN_MISMATCH (requires confirmation)
# ⚠ Skipped: DOCKER_NOT_RUNNING (risky operation)
```

### Fix by Category
```bash
# Fix all authentication issues
python3 scripts/error-fixer.py --category authentication --auto-fix-safe

# Fix all configuration issues
python3 scripts/error-fixer.py --category configuration --auto-fix-safe

# Fix all sandbox issues
python3 scripts/error-fixer.py --category sandbox --auto-fix-safe
```

### Fix with Confirmation
```bash
# Fix moderate-risk items with prompts
python3 scripts/error-fixer.py --auto-fix-moderate --interactive

# Example interaction:
# ? Fix EADDRINUSE by killing process 12345? (y/N): y
# ✓ Killed process 12345
# ✓ Port 18789 now available
# ? Fix WORKSPACE_MOUNT_FAIL by creating directory? (y/N): y
# ✓ Created /home/user/.openclaw/workspace
# ✓ Set permissions to 755
```

## Rollback Support

### Automatic Backups
```bash
# All fixes create backups
python3 scripts/error-fixer.py --error CONFIG_SCHEMA_INVALID --auto-fix

# Backup created at:
# ~/.openclaw/backups/config-20260208-075230.yaml
```

### Manual Rollback
```bash
# List backups
python3 scripts/error-fixer.py --list-backups

# Rollback to specific backup
python3 scripts/error-fixer.py --rollback config-20260208-075230

# Rollback last fix
python3 scripts/error-fixer.py --undo-last
```

## Fix Logging

### View Fix History
```bash
# Show all fixes applied
python3 scripts/error-fixer.py --history

# Example output:
# 2026-02-08 07:52:30 - Fixed: CONTAINER_OOM
#   Changed: sandbox.memory.limit "512MB" → "2GB"
#   Backup: backups/config-20260208-075230.yaml
#
# 2026-02-08 07:45:15 - Fixed: DEPRECATED_KEY
#   Migrated: ai.openai.key → ai.providers.openai.apiKey
#   Backup: backups/config-20260208-074515.yaml
```

## Custom Fix Recipes

### Create Custom Fix
```yaml
# custom-fixes.yaml
fixes:
  - error: CUSTOM_ERROR
    safety: moderate
    description: "Fix my custom error"
    steps:
      - action: config_set
        key: my.custom.setting
        value: "fixed"
      - action: restart
        service: gateway
```

### Load Custom Fixes
```bash
python3 scripts/error-fixer.py --load-recipes custom-fixes.yaml
```

## Safety Guardrails

### What Can Be Auto-Fixed
- ✓ Configuration changes
- ✓ Restarting services
- ✓ Installing packages (with confirmation)
- ✓ Fixing file permissions (with confirmation)
- ✓ Clearing caches

### What Cannot Be Auto-Fixed
- ✗ Modifying .env secrets
- ✗ Changing firewall rules
- ✗ Editing system files
- ✗ Account-level changes (billing, quotas)
- ✗ Data deletion

### Confirmation Required For
- ⚠ Killing processes
- ⚠ Installing system packages
- ⚠ Modifying file permissions
- ⚠ Regenerating tokens
- ⚠ Starting/stopping Docker

## Best Practices

1. **Always dry-run first**: Use `--dry-run` to preview changes
2. **Review backups**: Check backup before rollback
3. **Fix incrementally**: Don't batch-fix everything at once
4. **Test after fixing**: Run `openclaw doctor` after fixes
5. **Keep history**: Don't clear fix history logs
6. **Use safe fixes**: Only use `--auto-fix-safe` in automation
7. **Confirm risky**: Always review risky operations manually

## Related Files

- [Error Catalog](error-catalog.md) - All errors and fix availability
- [Diagnostic Commands](diagnostic-commands.md) - Manual fix commands
- [Troubleshooting Workflow](troubleshooting-workflow.md) - When to auto-fix vs manual

### references/channel-errors.md

# Channel Errors

Channel-specific troubleshooting for WhatsApp, Telegram, Discord, Slack, and Signal.

## WhatsApp Errors

### WHATSAPP_NOT_LINKED

**Symptoms:**
- "WhatsApp not linked" error
- QR code doesn't appear
- Phone scan succeeds but connection fails
- "Session invalid" messages

**Common Causes:**
- WhatsApp session expired
- Phone not connected to internet
- Multi-device limit reached (4 devices)
- Account banned/restricted

**Diagnostic Commands:**
```bash
# Check WhatsApp status
openclaw channels status whatsapp

# View session info
openclaw whatsapp session-info

# Test connection
openclaw whatsapp test-connection

# Generate new QR code
openclaw whatsapp qr-code
```

**Fix:**
```bash
# Re-link WhatsApp
openclaw whatsapp link

# Clear old session
openclaw whatsapp logout
rm -rf .openclaw/whatsapp-session
openclaw whatsapp link

# Check multi-device slots
# Open WhatsApp on phone → Linked Devices → Remove old devices

# If banned, contact WhatsApp support or use different number
```

**Auto-Fix Available:** No (requires phone interaction)

**Prevention:**
- Keep phone connected to internet
- Don't logout from gateway frequently
- Monitor session health: `openclaw whatsapp session-health`

---

### WHATSAPP_RATE_LIMIT

**Symptoms:**
- Messages delayed or not sent
- "Rate limit exceeded" warning
- WhatsApp API throttling

**Fix:**
```bash
# Reduce message rate
openclaw config set channels.whatsapp.rateLimit.messagesPerMinute 20

# Enable message queuing
openclaw config set channels.whatsapp.queueing.enabled true
```

---

## Telegram Errors

### TELEGRAM_WEBHOOK_FAIL

**Symptoms:**
- Webhook setup fails
- "Invalid webhook URL" error
- Messages not received
- Telegram API returns 400/401

**Common Causes:**
- Invalid bot token
- Webhook URL not HTTPS (if remote)
- Port not accessible from internet
- Bot token revoked

**Diagnostic Commands:**
```bash
# Check bot status
openclaw channels status telegram

# Test bot token
curl "https://api.telegram.org/bot<TOKEN>/getMe"

# View webhook info
openclaw telegram webhook-info

# Check current webhook
curl "https://api.telegram.org/bot<TOKEN>/getWebhookInfo"
```

**Fix:**
```bash
# Re-set webhook (local mode)
openclaw telegram set-webhook --mode local

# For remote setup (needs HTTPS)
openclaw telegram set-webhook --url https://yourdomain.com/webhook/telegram

# Delete and recreate webhook
openclaw telegram delete-webhook
openclaw telegram set-webhook

# Use polling instead (fallback)
openclaw config set channels.telegram.mode polling
openclaw restart
```

**Auto-Fix Available:** Partial

---

### TELEGRAM_BOT_BLOCKED

**Symptoms:**
- "Bot was blocked by user" errors
- Cannot send messages to specific users

**Fix:**
- Users must /start the bot again
- Cannot be fixed from gateway side

---

## Discord Errors

### DISCORD_INVALID_PERMS

**Symptoms:**
- "Missing permissions" errors
- Cannot send messages in channels
- Cannot read message history
- Slash commands not working

**Required Permissions:**
- Read Messages/View Channels
- Send Messages
- Embed Links
- Attach Files
- Read Message History
- Use Slash Commands
- Add Reactions

**Diagnostic Commands:**
```bash
# Check bot permissions
openclaw channels status discord

# List missing permissions
openclaw discord check-permissions

# View bot role
openclaw discord bot-info
```

**Fix:**
```bash
# Generate invite with correct permissions
openclaw discord generate-invite

# Or manually in Discord:
# 1. Server Settings → Roles → Bot Role
# 2. Enable required permissions
# 3. Ensure role is above other roles

# Re-invite bot with correct scopes
# https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=515396&scope=bot%20applications.commands
```

**Auto-Fix Available:** No (requires Discord admin)

---

### DISCORD_GATEWAY_ERROR

**Symptoms:**
- "Discord gateway connection failed"
- Bot appears offline
- Events not received

**Fix:**
```bash
# Check intents enabled in Discord Developer Portal
# Required: GUILD_MESSAGES, DIRECT_MESSAGES, MESSAGE_CONTENT

# Update config
openclaw config set channels.discord.intents '["GUILDS", "GUILD_MESSAGES", "DIRECT_MESSAGES", "MESSAGE_CONTENT"]'

# Restart connection
openclaw channels restart discord
```

---

## Slack Errors

### SLACK_BOLT_ERROR

**Symptoms:**
- Slack Bolt framework errors
- Events not received
- "Failed to verify request" errors

**Common Causes:**
- Incorrect signing secret
- Request timestamp too old
- Bolt app not initialized
- OAuth token expired

**Diagnostic Commands:**
```bash
# Check Slack connection
openclaw channels status slack

# Test signing secret
openclaw slack verify-signing-secret

# View app manifest
openclaw slack app-info
```

**Fix:**
```bash
# Update signing secret
openclaw config set channels.slack.signingSecret "your-secret"

# Refresh OAuth token
openclaw slack refresh-token

# Reinstall app
openclaw slack reinstall

# Check event subscriptions in Slack App dashboard
# Events API → Request URL should be: https://yourdomain.com/webhook/slack
```

**Auto-Fix Available:** Partial

---

### SLACK_SCOPE_MISSING

**Symptoms:**
- "Missing OAuth scope" errors
- Cannot call certain API methods

**Required Scopes:**
- chat:write
- channels:history
- groups:history
- im:history
- mpim:history
- users:read
- files:write

**Fix:**
```bash
# Regenerate OAuth token with correct scopes
# 1. Go to Slack App dashboard
# 2. OAuth & Permissions → Add scopes
# 3. Reinstall app to workspace
# 4. Update token in OpenClaw

openclaw config set channels.slack.botToken "xoxb-new-token"
openclaw channels restart slack
```

---

## Signal Errors

### SIGNAL_CLI_MISSING

**Symptoms:**
- "Signal CLI not found" error
- Command not in PATH
- Signal channel won't start

**Diagnostic Commands:**
```bash
# Check if signal-cli installed
which signal-cli
signal-cli --version

# Check PATH
echo $PATH
```

**Fix:**
```bash
# Install signal-cli (Linux)
wget https://github.com/AsamK/signal-cli/releases/download/v0.11.11/signal-cli-0.11.11-Linux.tar.gz
tar xf signal-cli-0.11.11-Linux.tar.gz -C /opt
sudo ln -sf /opt/signal-cli-0.11.11/bin/signal-cli /usr/local/bin/

# Install via package manager
# Debian/Ubuntu
sudo apt install signal-cli

# macOS
brew install signal-cli

# Verify installation
signal-cli --version

# Register with Signal
signal-cli -u +1234567890 register
signal-cli -u +1234567890 verify CODE

# Configure OpenClaw
openclaw config set channels.signal.phone "+1234567890"
openclaw channels start signal
```

**Auto-Fix Available:** Yes (can guide installation)

---

### SIGNAL_REGISTRATION_FAILED

**Symptoms:**
- Cannot register phone number
- "Rate limit exceeded" during registration
- Verification code not received

**Fix:**
```bash
# Wait 24h if rate limited

# Use voice verification
signal-cli -u +1234567890 register --voice

# Try different number

# Check phone number format (+country code)
```

---

## General Channel Debugging

### Channel Status Overview
```bash
# List all channels
openclaw channels list

# Check status
openclaw channels status --all

# Restart specific channel
openclaw channels restart whatsapp

# View channel logs
openclaw logs --channel telegram --last 30m
```

### Common Issues All Channels

**Channel Not Starting:**
```bash
# Check config
openclaw config validate

# Check token/credentials
openclaw config get channels.CHANNEL.token

# Review logs
openclaw logs --channel CHANNEL --level error

# Restart channel
openclaw channels restart CHANNEL
```

**Messages Not Received:**
```bash
# Check webhook/polling status
openclaw channels webhook-status CHANNEL

# Test connection
openclaw channels test CHANNEL

# Enable verbose logging
openclaw config set channels.CHANNEL.logging.level debug
openclaw channels restart CHANNEL
```

**Messages Not Sent:**
```bash
# Check rate limits
openclaw status --rate-limits

# Check message queue
openclaw queue status --channel CHANNEL

# Verify permissions
openclaw channels check-permissions CHANNEL
```

## Channel Configuration Template

```yaml
channels:
  whatsapp:
    enabled: true
    sessionPath: ".openclaw/whatsapp-session"
    rateLimit:
      messagesPerMinute: 20

  telegram:
    enabled: true
    botToken: "${TELEGRAM_BOT_TOKEN}"
    mode: "webhook"  # or "polling"
    webhookUrl: "https://yourdomain.com/webhook/telegram"

  discord:
    enabled: true
    botToken: "${DISCORD_BOT_TOKEN}"
    intents: ["GUILDS", "GUILD_MESSAGES", "MESSAGE_CONTENT"]

  slack:
    enabled: true
    botToken: "${SLACK_BOT_TOKEN}"
    signingSecret: "${SLACK_SIGNING_SECRET}"
    appToken: "${SLACK_APP_TOKEN}"

  signal:
    enabled: true
    phone: "${SIGNAL_PHONE}"
    cliPath: "/usr/local/bin/signal-cli"
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Configuration Errors](configuration-errors.md) - Config issues
- [Gateway Errors](gateway-errors.md) - Network issues

### references/clawhub-integration.md

# ClawHub Integration

Complete guide to using ClawHub - the OpenClaw skill registry with 5,700+ skills.

## Overview

ClawHub is the central registry for OpenClaw skills. It provides:
- **5,700+ skills** across categories (AI, automation, utilities, integrations)
- **Skill discovery** via search and recommendations
- **Version management** and automatic updates
- **Publishing platform** for custom skills
- **Quality ratings** and community reviews

## Basic Commands

### Search Skills

```bash
# Search by keyword
openclaw skills search "image generation"
openclaw skills search "pdf"
openclaw skills search "automation"

# Search by category
openclaw skills search --category ai
openclaw skills search --category utilities

# Filter by rating
openclaw skills search "image" --min-rating 4.0

# Show details
openclaw skills search "image" --detailed
```

**Example Output:**
```
Found 15 skills matching "image":

1. image-generator-pro (⭐ 4.8, 2.3K installs)
   Generate images with DALL-E, Stable Diffusion, Midjourney
   openclaw skills install image-generator-pro

2. image-optimizer (⭐ 4.5, 1.5K installs)
   Compress and optimize images (PNG, JPG, WebP)
   openclaw skills install image-optimizer

3. image-to-text (⭐ 4.3, 890 installs)
   OCR and text extraction from images
   openclaw skills install image-to-text
```

### Install Skills

```bash
# Install by name
openclaw skills install image-generator-pro

# Install specific version
openclaw skills install image-generator-pro@2.1.0

# Install multiple skills
openclaw skills install image-gen pdf-tools automation-helper

# Install from URL (private/custom)
openclaw skills install https://github.com/user/custom-skill.git

# Install with dependencies
openclaw skills install skill-name --with-deps
```

### List Installed Skills

```bash
# List all installed
openclaw skills list

# Show details
openclaw skills list --detailed

# Filter by category
openclaw skills list --category ai

# Show outdated skills
openclaw skills list --outdated
```

**Example Output:**
```
Installed Skills (12):

✓ image-generator-pro (v2.1.0)  - AI
✓ pdf-tools (v1.5.2)            - Utilities
✓ automation-helper (v3.0.1)    - Automation
⚠ web-scraper (v1.2.0 → v1.3.0) - Utilities [UPDATE AVAILABLE]
✗ broken-skill (v0.5.0)         - Error: missing dependency
```

### Update Skills

```bash
# Update all skills
openclaw skills update

# Update specific skill
openclaw skills update image-generator-pro

# Check for updates only
openclaw skills check-updates

# Update with changelog
openclaw skills update --show-changelog
```

### Uninstall Skills

```bash
# Uninstall skill
openclaw skills uninstall image-generator-pro

# Uninstall with cleanup
openclaw skills uninstall skill-name --clean

# Uninstall multiple
openclaw skills uninstall skill1 skill2 skill3
```

## Skill Information

### View Skill Details

```bash
# Show full details
openclaw skills info image-generator-pro

# Show README
openclaw skills readme image-generator-pro

# Show changelog
openclaw skills changelog image-generator-pro

# Show dependencies
openclaw skills deps image-generator-pro
```

**Example Output:**
```
Skill: image-generator-pro
Version: 2.1.0
Author: ClawHub Community
Rating: ⭐⭐⭐⭐⭐ (4.8/5.0, 2,340 installs)
Category: AI
License: MIT

Description:
Generate images using DALL-E 3, Stable Diffusion XL, or Midjourney.
Supports batch generation, style presets, and custom parameters.

Features:
- Multiple AI providers (DALL-E, SD, Midjourney)
- Style presets (realistic, anime, sketch, etc.)
- Batch generation
- Image editing and variations
- Custom resolution up to 4K

Requirements:
- OpenAI API key (for DALL-E)
- Stability API key (for SD)
- Midjourney API key (for MJ)

Installation:
openclaw skills install image-generator-pro
```

### Check Skill Health

```bash
# Validate installed skills
openclaw skills check

# Validate specific skill
openclaw skills check image-generator-pro

# Fix broken skills
openclaw skills doctor --fix
```

## Skill Discovery

### Browse by Category

```bash
# List categories
openclaw skills categories

# Browse category
openclaw skills browse --category ai
openclaw skills browse --category automation
openclaw skills browse --category utilities
openclaw skills browse --category integrations
```

**Categories:**
- **AI**: Language models, image generation, embeddings
- **Automation**: Workflows, schedulers, triggers
- **Utilities**: File tools, converters, formatters
- **Integrations**: Third-party APIs, webhooks
- **Communication**: Email, SMS, notifications
- **Data**: Databases, analytics, visualization
- **Security**: Encryption, auth, scanning
- **Developer**: Code tools, testing, deployment

### Popular Skills

```bash
# Most popular
openclaw skills popular --top 20

# Trending this week
openclaw skills trending

# Recently updated
openclaw skills recent
```

### Recommended Skills

```bash
# Auto-detect and recommend
openclaw skills recommend

# Recommend for specific channel
openclaw skills recommend --channel whatsapp

# Recommend for use case
openclaw skills recommend --use-case "customer support"
```

**Example Recommendations:**
```
Recommended Skills for WhatsApp:

Essential:
- whatsapp-media-handler - Handle images, videos, docs
- message-formatter - Rich formatting for messages
- qr-code-generator - Generate QR codes

Suggested:
- auto-responder - Automated responses
- translation-tool - Multi-language support
- analytics-tracker - Message analytics

Install all: openclaw skills install whatsapp-media-handler message-formatter qr-code-generator
```

## Publishing Skills

### Create Skill

```bash
# Generate skill template
openclaw skills create my-awesome-skill

# Interactive wizard
openclaw skills create --interactive
```

**Template Structure:**
```
my-awesome-skill/
├── SKILL.md           # Manifest
├── README.md          # Documentation
├── script.py          # Main script
├── config.yaml        # Configuration
├── requirements.txt   # Dependencies
└── tests/            # Tests
```

### Validate Skill

```bash
# Validate before publishing
openclaw skills validate my-awesome-skill/

# Test locally
openclaw skills test-local my-awesome-skill/
```

### Publish to ClawHub

```bash
# Login to ClawHub
openclaw skills login

# Publish skill
openclaw skills publish my-awesome-skill/

# Publish with version
openclaw skills publish my-awesome-skill/ --version 1.0.0

# Publish with changelog
openclaw skills publish my-awesome-skill/ --changelog "Initial release"
```

### Update Published Skill

```bash
# Publish update
openclaw skills publish my-awesome-skill/ --version 1.1.0

# Deprecate old version
openclaw skills deprecate my-awesome-skill@1.0.0

# Unpublish (use with caution)
openclaw skills unpublish my-awesome-skill
```

## Skill Management

### Sync with ClawHub

```bash
# Sync skill catalog
openclaw skills sync

# Force refresh cache
openclaw skills sync --force

# Sync specific category
openclaw skills sync --category ai
```

### Skill Configuration

```bash
# Configure skill
openclaw skills config image-gen set provider "dall-e"

# View skill config
openclaw skills config image-gen show

# Reset skill config
openclaw skills config image-gen reset
```

### Skill Execution

```bash
# Run skill manually
openclaw skills run image-gen --prompt "a cat"

# Run with parameters
openclaw skills run pdf-tools --input doc.pdf --output out.pdf

# Run in background
openclaw skills run long-task --async
```

## Advanced Usage

### Private Skill Registry

```bash
# Add private registry
openclaw skills registry add my-company https://skills.company.com

# Set default registry
openclaw skills registry use my-company

# Install from specific registry
openclaw skills install skill-name --registry my-company

# List registries
openclaw skills registry list
```

### Skill Dependencies

```bash
# Show dependency tree
openclaw skills deps image-gen --tree

# Install missing dependencies
openclaw skills install-deps image-gen

# Check for conflicts
openclaw skills check-conflicts
```

### Skill Versioning

```bash
# List versions
openclaw skills versions image-gen

# Install specific version
openclaw skills install image-gen@2.0.0

# Rollback to previous
openclaw skills rollback image-gen

# Pin version (prevent updates)
openclaw skills pin image-gen@2.0.0
```

## ClawHub API Integration

### Search API

```bash
# Search with filters
openclaw skills search "image" \
  --category ai \
  --min-rating 4.0 \
  --min-installs 100 \
  --sort-by popularity
```

### Automation

```bash
# Auto-install recommended skills
openclaw skills recommend --auto-install

# Schedule updates
openclaw skills update --schedule "0 2 * * *"  # 2 AM daily

# Backup skill list
openclaw skills list --json > skills-backup.json

# Restore from backup
openclaw skills install-from-list skills-backup.json
```

## Skill Quality Guidelines

### Rating System
- ⭐⭐⭐⭐⭐ (5.0) - Exceptional quality, well-maintained
- ⭐⭐⭐⭐ (4.0) - Good quality, recommended
- ⭐⭐⭐ (3.0) - Average, usable with minor issues
- ⭐⭐ (2.0) - Below average, use with caution
- ⭐ (1.0) - Poor quality, not recommended

### Quality Indicators
```bash
# Check skill quality
openclaw skills quality-check image-gen

Quality Report:
✓ Active maintenance (updated 2 weeks ago)
✓ High rating (4.8/5.0)
✓ Well documented
✓ Has tests
✓ Good community support (50+ reviews)
⚠ Large dependency tree (15 deps)
✗ No CI/CD configured
```

## Troubleshooting

### Installation Issues

```bash
# Clear cache
openclaw skills cache clear

# Reinstall skill
openclaw skills uninstall skill-name
openclaw skills install skill-name

# Install with verbose output
openclaw skills install skill-name --verbose
```

### Broken Skills

```bash
# Diagnose issues
openclaw skills doctor

# Fix broken dependencies
openclaw skills doctor --fix-deps

# Rebuild skill
openclaw skills rebuild skill-name
```

### Network Issues

```bash
# Use mirror registry
openclaw skills registry use mirror

# Offline mode (use cache)
openclaw skills list --offline

# Export/import for airgapped systems
openclaw skills export skill-name > skill.tar.gz
openclaw skills import skill.tar.gz
```

## Best Practices

1. **Regular Updates**: Run `openclaw skills update` weekly
2. **Pin Critical Skills**: Use `openclaw skills pin` for production
3. **Review Ratings**: Check ratings before installing
4. **Read Documentation**: Use `openclaw skills readme` before use
5. **Test Before Production**: Use `openclaw skills test-local`
6. **Monitor Dependencies**: Run `openclaw skills check-conflicts` regularly
7. **Backup Skill List**: Export installed skills periodically
8. **Use Recommendations**: Let system recommend relevant skills

## Popular Skills by Category

### AI & Machine Learning
- `image-generator-pro` - Multi-provider image generation
- `text-embeddings` - Generate text embeddings
- `sentiment-analyzer` - Sentiment analysis
- `translation-ai` - Neural machine translation

### Automation
- `workflow-builder` - Visual workflow automation
- `scheduler-pro` - Advanced task scheduling
- `auto-responder` - Smart auto-responses
- `batch-processor` - Batch operations

### Utilities
- `pdf-toolkit` - PDF manipulation
- `image-optimizer` - Image compression
- `file-converter` - Format conversion
- `qr-code-tools` - QR code generation/scanning

### Integrations
- `google-workspace` - Google Workspace integration
- `slack-connector` - Slack integration
- `github-integration` - GitHub automation
- `zapier-bridge` - Zapier compatibility

## Related Files

- [Error Catalog](error-catalog.md) - Skill-related errors
- [Diagnostic Commands](diagnostic-commands.md) - Skill commands
- [Auto-Fix Capabilities](auto-fix-capabilities.md) - Skill auto-fixes

### references/configuration-errors.md

# Configuration Errors

Complete guide to OpenClaw configuration validation and common config issues.

## Error Types

### CONFIG_SCHEMA_INVALID

**Symptoms:**
- "Configuration schema validation failed" error
- Gateway won't start
- Config file rejected
- Schema mismatch messages

**Common Causes:**
- Invalid YAML/JSON syntax
- Wrong data types
- Missing required fields
- Unknown configuration keys

**Diagnostic Commands:**
```bash
# Validate config
openclaw config validate

# Show schema
openclaw config schema

# Check syntax
yamllint ~/.openclaw/config.yaml
jsonlint ~/.openclaw/config.json

# View config with validation
openclaw config show --validate
```

**Fix:**
```bash
# Auto-fix common issues
openclaw config fix --auto

# Reset to defaults
openclaw config reset

# Merge with defaults (keeps your values)
openclaw config merge --with-defaults

# Validate specific section
openclaw config validate --section gateway
```

**Common Syntax Errors:**
```yaml
# Wrong: mixing tabs and spaces
gateway:
	port: 18789  # tab used
  host: "0.0.0.0"  # spaces used

# Correct: consistent indentation
gateway:
  port: 18789
  host: "0.0.0.0"

# Wrong: unquoted special characters
description: Hello: World

# Correct: quoted strings
description: "Hello: World"

# Wrong: invalid boolean
enabled: yes  # use true/false

# Correct: proper boolean
enabled: true
```

**Auto-Fix Available:** Yes

---

### MISSING_REQUIRED_FIELD

**Symptoms:**
- "Required field missing" error
- Config validation fails
- Gateway fails to start
- Feature doesn't work

**Required Fields:**
```yaml
# Minimum required config
gateway:
  port: 18789          # Required
  host: "0.0.0.0"      # Required

ai:
  defaultProvider: "openai"  # Required
  providers:
    openai:
      apiKey: "sk-..."       # Required if provider enabled

channels: {}  # Can be empty but must exist
```

**Diagnostic Commands:**
```bash
# List missing fields
openclaw config validate --show-missing

# Check specific section
openclaw config validate --section ai.providers.openai

# Show required fields
openclaw config schema --required-only
```

**Fix:**
```bash
# Add missing field
openclaw config set gateway.port 18789

# Set from environment variable
openclaw config set ai.openai.apiKey "${OPENAI_API_KEY}"

# Use interactive wizard
openclaw config wizard --missing-only

# Generate complete config from template
openclaw config init --template full
```

**Auto-Fix Available:** Partial (can add with default values)

---

### INVALID_VALUE_TYPE

**Symptoms:**
- "Invalid value type" error
- Type mismatch in config
- Number passed as string or vice versa
- Array expected but object provided

**Common Type Errors:**
```yaml
# Wrong: port as string
gateway:
  port: "18789"

# Correct: port as number
gateway:
  port: 18789

# Wrong: boolean as string
channels:
  whatsapp:
    enabled: "true"

# Correct: boolean as boolean
channels:
  whatsapp:
    enabled: true

# Wrong: array as single value
ai:
  providers: "openai"

# Correct: array of values
ai:
  providers: ["openai", "anthropic"]

# Wrong: object as string
sandbox:
  memory: "2GB"

# Correct: object with proper structure
sandbox:
  memory:
    limit: "2GB"
```

**Diagnostic Commands:**
```bash
# Show type errors
openclaw config validate --show-types

# Get expected type
openclaw config schema --field gateway.port

# Show example values
openclaw config examples --field ai.timeout
```

**Fix:**
```bash
# Auto-convert types
openclaw config fix --convert-types

# Set with correct type
openclaw config set gateway.port 18789 --type number
openclaw config set channels.whatsapp.enabled true --type boolean

# View and fix interactively
openclaw config edit --validate-on-save
```

**Auto-Fix Available:** Yes

---

### DEPRECATED_KEY

**Symptoms:**
- "Deprecated configuration key" warning
- Feature still works but warns
- Migration needed message

**Common Deprecated Keys:**
```yaml
# Deprecated (old v1.x format)
ai:
  openai:
    key: "sk-..."

# New (v2.x format)
ai:
  providers:
    openai:
      apiKey: "sk-..."

# Deprecated
gateway:
  apiPort: 18789

# New
gateway:
  port: 18789

# Deprecated
channels:
  telegram:
    polling: true

# New
channels:
  telegram:
    mode: "polling"
```

**Diagnostic Commands:**
```bash
# List deprecated keys
openclaw config validate --show-deprecated

# Show migration path
openclaw config migrate --dry-run

# View changelog
openclaw changelog --config-changes
```

**Fix:**
```bash
# Auto-migrate to new format
openclaw config migrate --backup

# Manually remove deprecated keys
openclaw config unset ai.openai.key
openclaw config set ai.providers.openai.apiKey "sk-..."

# Use migration wizard
openclaw config migrate --interactive
```

**Auto-Fix Available:** Yes

---

### CONFIG_PARSE_ERROR

**Symptoms:**
- "Cannot parse configuration file" error
- YAML/JSON syntax error
- Gateway won't start
- Config file corrupted

**Common Parse Errors:**
```yaml
# Missing closing quote
description: "Hello World

# Extra comma (JSON)
{"port": 18789,}

# Tab instead of spaces in YAML
gateway:
→port: 18789

# Duplicate keys
gateway:
  port: 18789
gateway:
  host: "0.0.0.0"

# Invalid character
gateway:
  port: 18789@
```

**Diagnostic Commands:**
```bash
# Parse and show errors
openclaw config parse ~/.openclaw/config.yaml

# Validate syntax only
yamllint ~/.openclaw/config.yaml

# Pretty-print to find issues
openclaw config show --format json | jq .
```

**Fix:**
```bash
# Restore from backup
openclaw config restore --from-backup

# Reset to last known good
openclaw config reset --keep-backup

# Fix syntax errors
openclaw config fix --syntax

# Edit with validation
openclaw config edit --validate-on-save

# If all else fails, start fresh
mv ~/.openclaw/config.yaml ~/.openclaw/config.yaml.broken
openclaw config init
```

**Auto-Fix Available:** No (manual syntax fixing needed)

---

### ENV_VAR_NOT_FOUND

**Symptoms:**
- "Environment variable not found" error
- Config references ${VAR} but VAR not set
- Substitution fails

**Example:**
```yaml
# Config references env var
ai:
  providers:
    openai:
      apiKey: "${OPENAI_API_KEY}"  # Error if not set
```

**Diagnostic Commands:**
```bash
# Check which env vars are referenced
openclaw config show --show-env-refs

# Validate env vars
openclaw config validate --check-env

# List missing vars
openclaw doctor --check-env
```

**Fix:**
```bash
# Set environment variable
export OPENAI_API_KEY="sk-..."

# Or add to .env file
echo "OPENAI_API_KEY=sk-..." >> .env

# Use direct value instead
openclaw config set ai.providers.openai.apiKey "sk-..." --no-env

# Set default for missing var
openclaw config set-default OPENAI_API_KEY "default-value"
```

**Auto-Fix Available:** Partial

---

## Configuration Best Practices

### File Structure
```yaml
# ~/.openclaw/config.yaml
gateway:
  port: 18789
  host: "0.0.0.0"
  cors:
    enabled: true
    origins: ["*"]

ai:
  defaultProvider: "openai"
  providers:
    openai:
      apiKey: "${OPENAI_API_KEY}"
      model: "gpt-4"
      timeout: 60000

    anthropic:
      apiKey: "${ANTHROPIC_API_KEY}"
      model: "claude-3-sonnet-20240229"

  retryStrategy:
    enabled: true
    maxRetries: 3

channels:
  whatsapp:
    enabled: true
    sessionPath: ".openclaw/whatsapp-session"

  telegram:
    enabled: true
    botToken: "${TELEGRAM_BOT_TOKEN}"
    mode: "webhook"

sandbox:
  enabled: true
  image: "python:3.11-slim"
  memory:
    limit: "2GB"
  timeout:
    execution: 300000
```

### Environment Variables (.env)
```bash
# .env file
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
TELEGRAM_BOT_TOKEN=...
DISCORD_BOT_TOKEN=...
SLACK_BOT_TOKEN=...
GATEWAY_TOKEN=...
```

### Configuration Management

```bash
# View current config
openclaw config show

# Edit config
openclaw config edit

# Set single value
openclaw config set gateway.port 18790

# Get single value
openclaw config get gateway.port

# Unset value (use default)
openclaw config unset gateway.cors.enabled

# Validate before applying
openclaw config validate

# Backup config
openclaw config backup

# Restore from backup
openclaw config restore

# Export config
openclaw config export --output config-backup.yaml

# Import config
openclaw config import --input config-backup.yaml
```

### Config Validation Workflow

```
1. Edit config file
   ↓
2. Validate syntax: openclaw config validate
   ↓
3. Check required fields: openclaw config validate --show-missing
   ↓
4. Fix type errors: openclaw config fix --convert-types
   ↓
5. Migrate deprecated: openclaw config migrate
   ↓
6. Test config: openclaw config test
   ↓
7. Apply: openclaw restart
```

### Schema Documentation

```bash
# View full schema
openclaw config schema

# Get field description
openclaw config schema --field gateway.port

# Show examples
openclaw config examples

# Export schema
openclaw config schema --format json > schema.json
```

## Common Configuration Patterns

### Multi-Provider Setup
```yaml
ai:
  defaultProvider: "openai"
  fallback:
    enabled: true
    providers: ["anthropic", "google"]

  providers:
    openai:
      apiKey: "${OPENAI_API_KEY}"
      priority: 1

    anthropic:
      apiKey: "${ANTHROPIC_API_KEY}"
      priority: 2

    google:
      apiKey: "${GOOGLE_API_KEY}"
      priority: 3
```

### High Availability Setup
```yaml
gateway:
  cluster:
    enabled: true
    instances: 3
    loadBalancing: "round-robin"

  healthCheck:
    enabled: true
    interval: 10000
    timeout: 5000
```

### Development vs Production
```yaml
# config.dev.yaml
sandbox:
  enabled: true
  network:
    enabled: true  # Allow network in dev

# config.prod.yaml
sandbox:
  enabled: true
  network:
    enabled: false  # Isolate in prod
  memory:
    limit: "4GB"    # More resources
```

```bash
# Use specific config
openclaw start --config config.prod.yaml
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Authentication Errors](authentication-errors.md) - Auth config
- [Channel Errors](channel-errors.md) - Channel config
- [Sandbox Errors](sandbox-errors.md) - Sandbox config

### references/diagnostic-commands.md

# Diagnostic Commands

Quick reference for all OpenClaw CLI diagnostic and troubleshooting commands.

## System Health

| Command | Description | Example Output |
|---------|-------------|----------------|
| `openclaw doctor` | Run comprehensive health check | Overall status + issues found |
| `openclaw doctor --full` | Extended diagnostics with all checks | Detailed component status |
| `openclaw doctor --check-auth` | Verify API authentication | Auth status per provider |
| `openclaw doctor --check-env` | Check environment variables | Missing/invalid env vars |
| `openclaw status` | Show gateway and service status | Running/stopped + uptime |
| `openclaw status --watch` | Monitor status continuously | Real-time status updates |
| `openclaw status --detailed` | Detailed status with metrics | CPU/memory/connections |

## Configuration

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw config show` | Display current configuration | Full config YAML |
| `openclaw config get <key>` | Get specific config value | `openclaw config get gateway.port` |
| `openclaw config set <key> <value>` | Set config value | `openclaw config set gateway.port 18790` |
| `openclaw config validate` | Validate configuration | Schema validation result |
| `openclaw config validate --show-missing` | List missing required fields | Required fields not set |
| `openclaw config schema` | Show config schema | Full schema with types |
| `openclaw config edit` | Open config in editor | Opens $EDITOR |
| `openclaw config reset` | Reset to defaults | Backup + restore defaults |
| `openclaw config migrate` | Migrate deprecated keys | Update to new format |

## Gateway Management

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw start` | Start gateway | Daemon mode |
| `openclaw start --foreground` | Start in foreground | Verbose output |
| `openclaw stop` | Stop gateway | Graceful shutdown |
| `openclaw restart` | Restart gateway | Stop + start |
| `openclaw status` | Check if running | PID + port + uptime |
| `openclaw logs` | View gateway logs | Recent log entries |
| `openclaw logs --follow` | Stream logs live | Continuous output |
| `openclaw logs --level error` | Filter by log level | Errors only |
| `openclaw logs --last 30m` | Logs from time period | Last 30 minutes |

## Channel Management

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw channels list` | List all channels | Status + config |
| `openclaw channels status` | Show channel status | Connected/disconnected |
| `openclaw channels status --all` | Status of all channels | All channels overview |
| `openclaw channels enable <name>` | Enable channel | `openclaw channels enable whatsapp` |
| `openclaw channels disable <name>` | Disable channel | `openclaw channels disable telegram` |
| `openclaw channels restart <name>` | Restart channel | Reconnect channel |
| `openclaw channels test <name>` | Test channel connection | Connection test result |

### WhatsApp Commands

| Command | Description |
|---------|-------------|
| `openclaw whatsapp link` | Link WhatsApp account |
| `openclaw whatsapp qr-code` | Show QR code for linking |
| `openclaw whatsapp logout` | Unlink WhatsApp |
| `openclaw whatsapp session-info` | Show session details |
| `openclaw whatsapp test-connection` | Test WhatsApp connection |

### Telegram Commands

| Command | Description |
|---------|-------------|
| `openclaw telegram set-webhook` | Configure webhook |
| `openclaw telegram delete-webhook` | Remove webhook |
| `openclaw telegram webhook-info` | Show webhook status |

### Discord Commands

| Command | Description |
|---------|-------------|
| `openclaw discord generate-invite` | Generate bot invite URL |
| `openclaw discord check-permissions` | Verify bot permissions |
| `openclaw discord bot-info` | Show bot details |

### Slack Commands

| Command | Description |
|---------|-------------|
| `openclaw slack verify-signing-secret` | Test signing secret |
| `openclaw slack refresh-token` | Refresh OAuth token |
| `openclaw slack reinstall` | Reinstall app |

## AI Provider Management

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw providers list` | List configured providers | All providers + status |
| `openclaw providers test <name>` | Test provider connection | `openclaw providers test openai` |
| `openclaw providers status` | Show provider health | Connected/rate limits |
| `openclaw quota show` | Display API quota usage | Usage per provider |
| `openclaw quota status` | Check quota limits | Remaining quota |

## Sandbox Management

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw sandbox stats` | Show sandbox metrics | CPU/memory/disk usage |
| `openclaw sandbox exec <cmd>` | Execute in sandbox | `openclaw sandbox exec -- python script.py` |
| `openclaw sandbox history` | Show execution history | Recent executions |
| `openclaw sandbox restart` | Restart sandbox container | Stop + start |

## Skill Management (ClawHub)

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw skills list` | List installed skills | Installed skills |
| `openclaw skills search <query>` | Search ClawHub | `openclaw skills search "image"` |
| `openclaw skills install <name>` | Install skill | `openclaw skills install image-gen` |
| `openclaw skills uninstall <name>` | Remove skill | `openclaw skills uninstall skill-name` |
| `openclaw skills update` | Update all skills | Check + update |
| `openclaw skills sync` | Sync with ClawHub | Refresh catalog |
| `openclaw skills check` | Verify skills | Validation status |

## Plugin Management

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw plugins list` | List installed plugins | All plugins |
| `openclaw plugins doctor` | Check plugin health | Validation + errors |
| `openclaw plugins reload <name>` | Reload plugin | Hot reload |

## Logging and Debugging

| Command | Description | Filters |
|---------|-------------|---------|
| `openclaw logs` | View all logs | Default: last 100 lines |
| `openclaw logs --follow` | Stream logs | Live updates |
| `openclaw logs --level <level>` | Filter by level | debug/info/warn/error |
| `openclaw logs --channel <name>` | Channel-specific logs | `--channel whatsapp` |
| `openclaw logs --filter <text>` | Text search | `--filter "401"` |
| `openclaw logs --last <time>` | Time period | `--last 1h`, `--last 30m` |
| `openclaw logs --json` | JSON output | Machine-readable |
| `openclaw logs --auth-only` | Auth logs only | Authentication events |
| `openclaw logs --sandbox-only` | Sandbox logs only | Execution logs |

## Performance Monitoring

| Command | Description | Output |
|---------|-------------|--------|
| `openclaw status --metrics` | Show performance metrics | CPU/mem/requests |
| `openclaw benchmark --provider <name>` | Test provider latency | Response times |
| `openclaw analytics --metric <name>` | View analytics | Usage statistics |
| `openclaw requests --status <status>` | List active requests | Pending/running/failed |

## Network Diagnostics

| Command | Description | Use Case |
|---------|-------------|----------|
| `openclaw status --provider-health` | Check provider connectivity | Network issues |
| `openclaw connections --active` | Show active connections | Connection debugging |
| `openclaw connections reset` | Reset all connections | Fix stuck connections |

## Cache Management

| Command | Description | Use Case |
|---------|-------------|----------|
| `openclaw cache clear` | Clear all caches | Fix stale data |
| `openclaw cache clear --auth` | Clear auth cache | Auth issues |
| `openclaw cache status` | Show cache stats | Cache size/hits |

## Backup and Restore

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw config backup` | Backup configuration | Creates timestamped backup |
| `openclaw config restore` | Restore from backup | Latest backup |
| `openclaw config export --output <file>` | Export config | `--output backup.yaml` |
| `openclaw config import --input <file>` | Import config | `--input backup.yaml` |

## Alerts and Notifications

| Command | Description | Example |
|---------|-------------|---------|
| `openclaw alerts list` | List configured alerts | All alerts |
| `openclaw alerts add --metric <metric>` | Create alert | `--metric quota --threshold 80` |
| `openclaw alerts remove <id>` | Delete alert | Alert ID |

## Version and Updates

| Command | Description | Output |
|---------|-------------|--------|
| `openclaw --version` | Show version | Current version |
| `openclaw version --check-updates` | Check for updates | Latest version available |
| `openclaw changelog` | View changelog | Recent changes |

## Diagnostic Workflow Examples

### Gateway Won't Start
```bash
# 1. Check what's running
openclaw status

# 2. Check port availability
lsof -i :18789

# 3. Review logs for errors
openclaw logs --level error --last 5m

# 4. Validate configuration
openclaw config validate

# 5. Run health check
openclaw doctor --full
```

### Authentication Issues
```bash
# 1. Check auth configuration
openclaw doctor --check-auth

# 2. Verify environment variables
openclaw doctor --check-env

# 3. Test provider connection
openclaw providers test openai

# 4. View auth-related logs
openclaw logs --auth-only --last 1h
```

### Channel Not Working
```bash
# 1. Check channel status
openclaw channels status whatsapp

# 2. Test channel connection
openclaw channels test whatsapp

# 3. View channel logs
openclaw logs --channel whatsapp --last 30m

# 4. Check permissions (Discord)
openclaw discord check-permissions

# 5. Restart channel
openclaw channels restart whatsapp
```

### Performance Issues
```bash
# 1. Check metrics
openclaw status --metrics

# 2. View active requests
openclaw requests --status pending

# 3. Check sandbox stats
openclaw sandbox stats

# 4. Benchmark providers
openclaw benchmark --provider openai --samples 10

# 5. Review rate limits
openclaw status --rate-limits
```

### Quota/Rate Limit Issues
```bash
# 1. Check quota status
openclaw quota show

# 2. View rate limit events
openclaw logs --filter "429" --last 24h

# 3. Check provider status
openclaw providers status

# 4. View usage analytics
openclaw analytics --metric quota --last 7d
```

## Quick Troubleshooting Commands

```bash
# All-in-one health check
openclaw doctor --full

# System overview
openclaw status --detailed

# Recent errors
openclaw logs --level error --last 1h

# Validate everything
openclaw config validate && \
openclaw channels status --all && \
openclaw providers status

# Full diagnostic report
openclaw doctor --full > diagnostic-report.txt
openclaw status --detailed >> diagnostic-report.txt
openclaw logs --last 1h >> diagnostic-report.txt
```

## Output Formats

Most commands support output formatting:

```bash
# JSON output
openclaw status --json

# YAML output
openclaw config show --format yaml

# Table output
openclaw channels list --format table

# Minimal output
openclaw status --quiet
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Troubleshooting Workflow](troubleshooting-workflow.md) - Decision trees
- [Auto-Fix Capabilities](auto-fix-capabilities.md) - Automated fixes

### references/error-catalog.md

# Error Catalog

Master index of all OpenClaw error types with diagnostic and fix information.

## Error Categories

| Code | Severity | Description | Auto-Fix |
|------|----------|-------------|----------|
| **Authentication Errors** |
| 401 | High | Unauthorized - Invalid or missing API key | Yes |
| INVALID_API_KEY | High | API key format invalid or not recognized | Yes |
| TOKEN_EXPIRED | Medium | Authentication token has expired | Yes |
| MISSING_ENV_VAR | High | Required environment variable not set | Partial |
| GATEWAY_TOKEN_MISMATCH | High | Gateway token doesn't match config | No |
| **Rate Limiting Errors** |
| 429 | Medium | Too many requests - rate limit exceeded | No |
| QUOTA_EXCEEDED | High | API quota limit reached | No |
| PROVIDER_THROTTLE | Medium | Provider-side throttling active | No |
| CONCURRENT_LIMIT | Medium | Too many concurrent requests | Yes |
| BURST_LIMIT | Low | Short-term burst limit exceeded | No |
| **Gateway Errors** |
| 502 | High | Bad gateway - upstream connection failed | Partial |
| EADDRINUSE | High | Port 18789 already in use | Yes |
| ECONNREFUSED | High | Connection refused by gateway | Partial |
| NETWORK_TIMEOUT | Medium | Network request timeout | No |
| DNS_RESOLUTION | Medium | Cannot resolve hostname | No |
| **Channel Errors** |
| WHATSAPP_NOT_LINKED | High | WhatsApp not linked to gateway | No |
| TELEGRAM_WEBHOOK_FAIL | High | Telegram webhook setup failed | Partial |
| DISCORD_INVALID_PERMS | Medium | Discord bot missing permissions | No |
| SLACK_BOLT_ERROR | Medium | Slack Bolt framework error | Partial |
| SIGNAL_CLI_MISSING | High | Signal CLI not installed | Yes |
| **Sandbox Errors** |
| DOCKER_NOT_RUNNING | High | Docker daemon not running | No |
| CONTAINER_OOM | High | Container out of memory | Partial |
| SANDBOX_TIMEOUT | Medium | Sandbox execution timeout | Yes |
| WORKSPACE_MOUNT_FAIL | High | Cannot mount workspace volume | No |
| PERMISSION_DENIED | High | Sandbox permission denied | Partial |
| **Configuration Errors** |
| CONFIG_SCHEMA_INVALID | High | Config doesn't match schema | Yes |
| MISSING_REQUIRED_FIELD | High | Required config field missing | Partial |
| INVALID_VALUE_TYPE | Medium | Config value has wrong type | Yes |
| DEPRECATED_KEY | Low | Using deprecated config key | Yes |
| CONFIG_PARSE_ERROR | High | Cannot parse config file | No |
| **Installation Errors** |
| NODE_VERSION_OLD | High | Node.js version < 22 required | No |
| PNPM_NOT_FOUND | High | pnpm not installed or not in PATH | No |
| NPM_INSTALL_FAILED | High | npm/pnpm install failed | Partial |
| PATH_NOT_SET | Medium | OpenClaw not in system PATH | Yes |
| DEPENDENCY_CONFLICT | Medium | Package dependency conflict | No |
| **Plugin Errors** |
| PLUGIN_LOAD_FAILED | High | Plugin failed to load | Partial |
| PLUGIN_INIT_ERROR | High | Plugin initialization error | No |
| PLUGIN_VERSION_MISMATCH | Medium | Plugin incompatible with OpenClaw version | No |
| PLUGIN_MISSING_DEPS | High | Plugin dependencies not installed | Yes |
| PLUGIN_CONFIG_INVALID | Medium | Plugin config invalid | Partial |
| **Skill Errors** |
| SKILL_NOT_FOUND | Medium | Requested skill not installed | Yes |
| SKILL_EXEC_TIMEOUT | Medium | Skill execution timeout | Yes |
| SKILL_MANIFEST_INVALID | High | Skill manifest parse error | No |
| CLAWHUB_UNREACHABLE | Medium | Cannot connect to ClawHub | No |
| SKILL_INSTALL_FAILED | High | Skill installation failed | Partial |
| **System Errors** |
| DISK_FULL | Critical | Disk space exhausted | No |
| MEMORY_EXHAUSTED | Critical | System out of memory | No |
| FILE_NOT_FOUND | Medium | Required file missing | Partial |
| PERMISSION_ERROR | High | File system permission denied | No |
| PROCESS_CRASH | Critical | OpenClaw process crashed | No |

## Severity Levels

- **Critical**: System cannot function, immediate action required
- **High**: Major functionality broken, needs urgent fix
- **Medium**: Partial functionality impaired, fix recommended
- **Low**: Minor issue, cosmetic or deprecated feature

## Auto-Fix Capabilities

- **Yes**: Fully automated fix available
- **Partial**: Some aspects can be auto-fixed, manual steps may be needed
- **No**: Requires manual intervention

## Usage

Use error-fixer.py to diagnose and fix:

```bash
# By error code
python3 scripts/error-fixer.py --error 401

# By category
python3 scripts/error-fixer.py --category authentication

# Auto-fix when available
python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix
```

See individual error category files for detailed diagnostics and fixes.

### references/gateway-errors.md

# Gateway Errors

Complete guide to diagnosing and fixing OpenClaw gateway networking issues.

## Error Types

### 502 Bad Gateway

**Symptoms:**
- HTTP 502 status from gateway
- "Bad gateway" or "upstream error" messages
- Channels cannot connect to gateway
- Intermittent connection failures

**Common Causes:**
- Gateway service crashed or not running
- Upstream AI provider unreachable
- Network connectivity issues
- Reverse proxy misconfiguration

**Diagnostic Ladder:**
```bash
# Step 1: Check if gateway is running
openclaw status

# Step 2: Test gateway port
curl http://localhost:18789/health

# Step 3: Check upstream connectivity
curl -I https://api.openai.com/v1/models

# Step 4: Review gateway logs
openclaw logs --level error --last 10m

# Step 5: Test with verbose output
openclaw start --verbose --foreground
```

**Fix:**
```bash
# If gateway not running
openclaw start

# If gateway crashed, restart
openclaw restart

# If upstream unreachable, check network
ping api.openai.com
traceroute api.openai.com

# If reverse proxy issue, check config
nginx -t  # For nginx
apache2ctl configtest  # For Apache

# If persistent, rebuild
openclaw rebuild
```

**Auto-Fix Available:** Partial (can restart gateway)

---

### EADDRINUSE

**Symptoms:**
- Error: "Address already in use"
- "Port 18789 is already in use"
- Gateway fails to start
- Cannot bind to port

**Common Causes:**
- Previous OpenClaw instance still running
- Another service using port 18789
- Zombie process holding port
- Docker container port conflict

**Diagnostic Commands:**
```bash
# Find what's using port 18789
lsof -i :18789              # Linux/macOS
netstat -ano | findstr 18789  # Windows

# Check for openclaw processes
ps aux | grep openclaw

# Check Docker containers
docker ps | grep 18789
```

**Fix:**
```bash
# Option 1: Kill process using port
kill $(lsof -t -i:18789)

# Option 2: Use different port
openclaw config set gateway.port 18790
openclaw restart

# Option 3: Stop all OpenClaw instances
openclaw stop --all
killall openclaw
openclaw start

# Option 4: Stop Docker containers
docker stop $(docker ps -q --filter "expose=18789")
```

**Auto-Fix Available:** Yes
```bash
python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix
```

---

### ECONNREFUSED

**Symptoms:**
- "Connection refused" error
- Cannot connect to localhost:18789
- Gateway appears running but unreachable
- Channel connections fail

**Common Causes:**
- Gateway bound to wrong interface (127.0.0.1 vs 0.0.0.0)
- Firewall blocking port 18789
- Gateway listening but not accepting connections
- SELinux/AppArmor blocking connections

**Diagnostic Commands:**
```bash
# Check gateway binding
netstat -tulpn | grep 18789
ss -tulpn | grep 18789

# Test local connection
curl http://127.0.0.1:18789/health
curl http://localhost:18789/health
curl http://0.0.0.0:18789/health

# Check firewall
sudo ufw status          # Linux
sudo firewall-cmd --list-all  # RHEL/CentOS

# Check if process listening
openclaw status --detailed
```

**Fix:**
```bash
# Bind to all interfaces
openclaw config set gateway.host "0.0.0.0"
openclaw restart

# Allow firewall
sudo ufw allow 18789/tcp          # Linux
sudo firewall-cmd --add-port=18789/tcp --permanent  # RHEL

# Disable SELinux temporarily (testing only)
sudo setenforce 0

# Check logs for binding errors
openclaw logs --filter="bind" --last 5m
```

**Auto-Fix Available:** Partial

---

### NETWORK_TIMEOUT

**Symptoms:**
- Requests time out waiting for response
- "Request timeout" errors
- Gateway slow to respond
- Channels report timeout

**Common Causes:**
- Slow AI provider response
- Network congestion
- Timeout setting too low
- Gateway under heavy load

**Diagnostic Commands:**
```bash
# Measure response times
time curl http://localhost:18789/health

# Check gateway load
openclaw status --metrics

# Test provider latency
openclaw benchmark --provider openai

# Monitor active requests
openclaw requests --status pending
```

**Fix:**
```bash
# Increase timeout
openclaw config set gateway.timeout.requestMs 60000
openclaw config set gateway.timeout.responseMs 120000

# Increase AI provider timeout
openclaw config set ai.timeout.requestMs 90000

# Enable request queuing
openclaw config set gateway.queueing.enabled true

# Reduce concurrent load
openclaw config set gateway.concurrency.max 50

# Scale gateway (if using cluster)
openclaw scale --instances 3
```

**Auto-Fix Available:** No (requires tuning)

---

### DNS_RESOLUTION

**Symptoms:**
- "Cannot resolve hostname" errors
- "getaddrinfo ENOTFOUND" messages
- Gateway cannot reach AI providers
- Network requests fail with DNS errors

**Common Causes:**
- DNS server unreachable
- /etc/resolv.conf misconfigured
- Corporate firewall blocking DNS
- VPN interfering with DNS

**Diagnostic Commands:**
```bash
# Test DNS resolution
nslookup api.openai.com
dig api.openai.com
host api.anthropic.com

# Check DNS config
cat /etc/resolv.conf

# Test with different DNS
nslookup api.openai.com 8.8.8.8
```

**Fix:**
```bash
# Use public DNS temporarily
openclaw config set gateway.dns.servers '["8.8.8.8", "1.1.1.1"]'

# Fix system DNS
echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf

# Use IP addresses (emergency only)
openclaw config set ai.openai.endpoint "https://13.107.21.200/v1"

# Check VPN/proxy
openclaw config set gateway.proxy.enabled false

# Flush DNS cache
sudo systemd-resolve --flush-caches  # Linux
sudo dscacheutil -flushcache         # macOS
ipconfig /flushdns                   # Windows
```

**Auto-Fix Available:** No (system-level issue)

---

## Gateway Health Monitoring

### Health Check Endpoint
```bash
# Basic health
curl http://localhost:18789/health

# Detailed status
curl http://localhost:18789/health/detailed

# Provider connectivity
curl http://localhost:18789/health/providers

# Expected response
{
  "status": "healthy",
  "uptime": 3600,
  "providers": {
    "openai": "connected",
    "anthropic": "connected"
  },
  "channels": {
    "whatsapp": "active",
    "telegram": "active"
  }
}
```

### Continuous Monitoring
```bash
# Watch health status
watch -n 5 'curl -s http://localhost:18789/health | jq'

# Monitor logs
openclaw logs --follow --level warn

# Set up alerts
openclaw alerts add --metric gateway_health --action restart
```

## Network Diagnostic Workflow

```
Gateway won't start?
├─ Check port 18789 in use? → Kill process or change port
├─ Check gateway process running? → Start gateway
└─ Check logs for errors → Review and fix

Gateway unreachable?
├─ Test localhost:18789/health → Fix binding/firewall
├─ Check if listening on 0.0.0.0 → Update config
└─ Check firewall/SELinux → Allow port

Requests timing out?
├─ Check gateway load → Scale or reduce concurrency
├─ Test provider latency → Increase timeout
└─ Monitor active requests → Enable queuing

Cannot reach providers?
├─ Test DNS resolution → Fix DNS config
├─ Check network connectivity → Fix routing/proxy
└─ Verify API endpoints → Update endpoints
```

## Performance Tuning

```yaml
gateway:
  port: 18789
  host: "0.0.0.0"

  timeout:
    requestMs: 60000
    responseMs: 120000
    keepAliveMs: 5000

  concurrency:
    max: 100
    perChannel: 20

  queueing:
    enabled: true
    maxSize: 1000

  monitoring:
    healthCheck: true
    metricsInterval: 10000
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Channel Errors](channel-errors.md) - Channel-specific issues
- [Diagnostic Commands](diagnostic-commands.md) - CLI reference
- [Installation Errors](installation-errors.md) - Setup issues

### references/installation-errors.md

# Installation Errors

Complete guide to OpenClaw installation and setup issues across all platforms.

## Error Types

### NODE_VERSION_OLD

**Symptoms:**
- "Node.js version 22 or higher required" error
- Installation fails with version check
- Features not working (using old syntax)
- npm/pnpm errors about unsupported version

**Diagnostic Commands:**
```bash
# Check Node.js version
node --version

# Check npm version
npm --version

# Check if nvm installed
nvm --version
```

**Fix:**

**Linux:**
```bash
# Using nvm (recommended)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
source ~/.bashrc
nvm install 22
nvm use 22
nvm alias default 22

# Using NodeSource repository
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt-get install -y nodejs

# Verify
node --version  # Should show v22.x.x
```

**macOS:**
```bash
# Using nvm
brew install nvm
nvm install 22
nvm use 22

# Or using Homebrew directly
brew install node@22
brew link --overwrite node@22

# Verify
node --version
```

**Windows:**
```powershell
# Download from nodejs.org
# Or use nvm-windows
choco install nvm
nvm install 22
nvm use 22

# Or use official installer
# https://nodejs.org/dist/v22.0.0/node-v22.0.0-x64.msi

# Verify
node --version
```

**Auto-Fix Available:** No (requires system-level install)

---

### PNPM_NOT_FOUND

**Symptoms:**
- "pnpm: command not found" error
- Installation script fails
- Cannot run OpenClaw commands

**Diagnostic Commands:**
```bash
# Check if pnpm installed
which pnpm
pnpm --version

# Check PATH
echo $PATH | tr ':' '\n' | grep pnpm
```

**Fix:**

**All Platforms:**
```bash
# Install pnpm via npm (recommended)
npm install -g pnpm

# Or via standalone script
curl -fsSL https://get.pnpm.io/install.sh | sh -

# Or via Homebrew (macOS)
brew install pnpm

# Or via Chocolatey (Windows)
choco install pnpm

# Verify
pnpm --version
```

**Fix PATH if needed:**
```bash
# Linux/macOS
echo 'export PATH="$HOME/.local/share/pnpm:$PATH"' >> ~/.bashrc
source ~/.bashrc

# Windows (PowerShell as Admin)
$env:Path += ";$env:LOCALAPPDATA\pnpm"
[Environment]::SetEnvironmentVariable("Path", $env:Path, "User")
```

**Auto-Fix Available:** No (requires package manager)

---

### NPM_INSTALL_FAILED

**Symptoms:**
- "npm install failed" or "pnpm install failed"
- Dependency resolution errors
- Network timeout during install
- Permission errors during install

**Common Causes:**
- Network connectivity issues
- Registry timeout
- Permission denied (installing globally without sudo)
- Disk space full
- Corrupted package cache

**Diagnostic Commands:**
```bash
# Check disk space
df -h

# Check npm registry
npm config get registry
ping registry.npmjs.org

# Check cache
npm cache verify
pnpm store status

# Test network
curl -I https://registry.npmjs.org
```

**Fix:**

**Network Issues:**
```bash
# Use different registry
npm config set registry https://registry.npmmirror.com  # China mirror
pnpm config set registry https://registry.npmmirror.com

# Increase timeout
npm config set timeout 60000
pnpm config set network-timeout 60000

# Use corporate proxy
npm config set proxy http://proxy.company.com:8080
npm config set https-proxy http://proxy.company.com:8080
```

**Permission Issues:**
```bash
# Fix npm permissions (Linux/macOS)
mkdir -p ~/.npm-global
npm config set prefix ~/.npm-global
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.profile
source ~/.profile

# Or use sudo (not recommended)
sudo npm install -g openclaw

# Fix ownership
sudo chown -R $USER:$USER ~/.npm
sudo chown -R $USER:$USER ~/.pnpm-store
```

**Cache Issues:**
```bash
# Clear npm cache
npm cache clean --force

# Clear pnpm cache
pnpm store prune

# Remove node_modules and retry
rm -rf node_modules package-lock.json
npm install
```

**Dependency Conflicts:**
```bash
# Use legacy peer deps
npm install --legacy-peer-deps

# Or force install
npm install --force

# For pnpm
pnpm install --no-strict-peer-dependencies
```

**Auto-Fix Available:** Partial

---

### PATH_NOT_SET

**Symptoms:**
- "openclaw: command not found" error
- Binary installed but not accessible
- Works in install directory but not globally

**Diagnostic Commands:**
```bash
# Check if openclaw exists
which openclaw
find / -name openclaw 2>/dev/null

# Check PATH
echo $PATH

# Check npm global bin path
npm bin -g
pnpm bin -g
```

**Fix:**

**Linux/macOS:**
```bash
# Add npm global bin to PATH
echo 'export PATH="$(npm bin -g):$PATH"' >> ~/.bashrc
source ~/.bashrc

# Or for pnpm
echo 'export PATH="$(pnpm bin -g):$PATH"' >> ~/.bashrc
source ~/.bashrc

# Or add specific path
echo 'export PATH="$HOME/.npm-global/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc

# For zsh users
echo 'export PATH="$(npm bin -g):$PATH"' >> ~/.zshrc
source ~/.zshrc
```

**Windows:**
```powershell
# Add to PATH (PowerShell as Admin)
$npmPath = npm bin -g
$env:Path += ";$npmPath"
[Environment]::SetEnvironmentVariable("Path", $env:Path, "User")

# Restart terminal
```

**Verify:**
```bash
# Should show path to openclaw
which openclaw

# Should work from any directory
cd ~
openclaw --version
```

**Auto-Fix Available:** Yes

---

### DEPENDENCY_CONFLICT

**Symptoms:**
- "Peer dependency conflict" errors
- "Could not resolve dependency" errors
- Version mismatch warnings
- Installation completes but features broken

**Diagnostic Commands:**
```bash
# Check for conflicts
npm ls
pnpm why <package-name>

# View dependency tree
npm list --depth=1
```

**Fix:**
```bash
# Update to compatible versions
pnpm update --latest

# Resolve conflicts
pnpm install --fix-lockfile

# Use overrides (package.json)
{
  "pnpm": {
    "overrides": {
      "problematic-package": "^2.0.0"
    }
  }
}

# Or dedupe
npm dedupe

# Clean install
rm -rf node_modules pnpm-lock.yaml
pnpm install
```

**Auto-Fix Available:** No (requires manual resolution)

---

## Platform-Specific Installation

### Linux (Ubuntu/Debian)

```bash
# Install prerequisites
sudo apt update
sudo apt install -y curl git build-essential

# Install Node.js 22
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs

# Install pnpm
npm install -g pnpm

# Install OpenClaw
pnpm install -g openclaw

# Verify
openclaw --version
openclaw doctor
```

### macOS

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Node.js
brew install node@22
brew link --overwrite node@22

# Install pnpm
brew install pnpm

# Install OpenClaw
pnpm install -g openclaw

# Verify
openclaw --version
openclaw doctor
```

### Windows

```powershell
# Install via Chocolatey (run as Administrator)
# Install Chocolatey first: https://chocolatey.org/install

# Install Node.js
choco install nodejs-lts --version=22.0.0

# Install pnpm
choco install pnpm

# Install OpenClaw
pnpm install -g openclaw

# Verify
openclaw --version
openclaw doctor
```

### Docker Installation

```bash
# Pull official image
docker pull openclaw/openclaw:latest

# Or build from source
git clone https://github.com/openclaw/openclaw.git
cd openclaw
docker build -t openclaw:local .

# Run container
docker run -d \
  --name openclaw \
  -p 18789:18789 \
  -v ~/.openclaw:/root/.openclaw \
  -e OPENAI_API_KEY=sk-... \
  openclaw/openclaw:latest

# Check status
docker logs openclaw
docker exec openclaw openclaw status
```

## Post-Installation Setup

### First-Time Configuration

```bash
# Run setup wizard
openclaw init

# Or manual setup
openclaw config init

# Set API keys
openclaw config set ai.providers.openai.apiKey "sk-..."
openclaw config set ai.providers.anthropic.apiKey "sk-ant-..."

# Enable channels
openclaw channels enable whatsapp
openclaw channels enable telegram

# Start gateway
openclaw start

# Verify installation
openclaw doctor
openclaw status
```

### Verify Installation

```bash
# Check all components
openclaw doctor --full

# Expected output:
# ✓ Node.js version (22.x.x)
# ✓ pnpm installed
# ✓ OpenClaw installed
# ✓ Configuration valid
# ✓ Gateway running (port 18789)
# ✓ AI providers configured
# ✓ Channels configured
```

## Common Installation Workflows

### Fresh Install
```bash
# 1. Install Node.js 22+
nvm install 22

# 2. Install pnpm
npm install -g pnpm

# 3. Install OpenClaw
pnpm install -g openclaw

# 4. Initialize
openclaw init

# 5. Configure
openclaw config wizard

# 6. Start
openclaw start
```

### Update/Upgrade
```bash
# Check current version
openclaw --version

# Update to latest
pnpm update -g openclaw

# Or reinstall
pnpm remove -g openclaw
pnpm install -g openclaw

# Migrate config if needed
openclaw config migrate

# Restart
openclaw restart
```

### Troubleshooting Failed Install
```bash
# 1. Clean everything
pnpm remove -g openclaw
rm -rf ~/.openclaw/cache
pnpm cache clean --force

# 2. Check prerequisites
node --version  # Must be 22+
pnpm --version

# 3. Fix permissions
sudo chown -R $USER:$USER ~/.npm
sudo chown -R $USER:$USER ~/.pnpm-store

# 4. Reinstall
pnpm install -g openclaw --force

# 5. Verify
openclaw doctor --verbose
```

## Development Installation

```bash
# Clone repository
git clone https://github.com/openclaw/openclaw.git
cd openclaw

# Install dependencies
pnpm install

# Build
pnpm build

# Link for local development
pnpm link --global

# Run in dev mode
pnpm dev

# Run tests
pnpm test
```

## Uninstallation

```bash
# Stop gateway
openclaw stop

# Uninstall package
pnpm remove -g openclaw

# Remove config (optional)
rm -rf ~/.openclaw

# Remove from PATH (if manually added)
# Edit ~/.bashrc and remove openclaw PATH entries
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Configuration Errors](configuration-errors.md) - Config setup
- [Gateway Errors](gateway-errors.md) - Post-install issues
- [Diagnostic Commands](diagnostic-commands.md) - Verification commands

### references/rate-limiting-errors.md

# Rate Limiting Errors

Guide to managing API rate limits, quotas, and throttling in OpenClaw.

## Error Types

### 429 Too Many Requests

**Symptoms:**
- HTTP 429 status code from AI provider
- "Rate limit exceeded" error messages
- Requests temporarily rejected
- Slow or failed responses

**Common Causes:**
- Exceeding provider's requests-per-minute (RPM) limit
- Exceeding tokens-per-minute (TPM) limit
- Too many concurrent requests
- Shared API key hitting aggregate limits

**Provider Limits:**
```
OpenAI (Free Tier):
- 3 RPM, 40,000 TPM (GPT-3.5)
- 3 RPM, 150,000 TPM (GPT-4)

OpenAI (Pay-as-you-go):
- 3,500 RPM, 90,000 TPM (GPT-3.5)
- 500 RPM, 30,000 TPM (GPT-4)

Anthropic (Free Tier):
- 5 RPM, 25,000 TPM

Anthropic (Pro):
- 1,000 RPM, 100,000 TPM

Google Gemini (Free):
- 15 RPM, 1M TPM

Google Gemini (Pro):
- 360 RPM, 4M TPM
```

**Diagnostic Commands:**
```bash
# Check current rate limit status
openclaw status --rate-limits

# View request history
openclaw logs --filter="429" --last=1h

# Show quota usage
openclaw quota show
```

**Fix with Retry Strategy:**
```bash
# Enable exponential backoff in config
openclaw config set ai.retryStrategy.enabled true
openclaw config set ai.retryStrategy.maxRetries 3
openclaw config set ai.retryStrategy.backoffMs 1000

# Set rate limit buffer
openclaw config set ai.rateLimiting.bufferPercent 20
```

**Manual Fix:**
```bash
# Wait for rate limit window to reset (usually 1 minute)
sleep 60

# Reduce concurrent requests
openclaw config set ai.concurrency.max 2

# Enable request queuing
openclaw config set ai.queueing.enabled true
```

**Auto-Fix Available:** No (requires waiting or config adjustment)

---

### QUOTA_EXCEEDED

**Symptoms:**
- "Quota exceeded" error
- All requests fail even after waiting
- Provider dashboard shows 100% usage
- Billing alerts received

**Common Causes:**
- Monthly quota exhausted
- Free tier limit reached
- Billing issue (payment failed)
- Trial period expired

**Diagnostic Commands:**
```bash
# Check quota status
openclaw quota status --provider openai

# View usage breakdown
openclaw quota breakdown --last-30-days

# Estimate remaining capacity
openclaw quota estimate
```

**Fix:**
```bash
# Option 1: Upgrade tier
# Visit provider dashboard and upgrade plan

# Option 2: Switch to fallback provider
openclaw config set ai.fallback.enabled true
openclaw config set ai.fallback.provider anthropic

# Option 3: Wait for quota reset
# Monthly quotas reset on billing cycle date

# Option 4: Add additional API key
openclaw config set ai.openai.apiKeys '["sk-key1", "sk-key2"]'
openclaw config set ai.keyRotation.enabled true
```

**Prevention:**
```bash
# Set quota alerts
openclaw config set ai.quotaAlerts.enabled true
openclaw config set ai.quotaAlerts.thresholds '[80, 90, 95]'

# Enable cost tracking
openclaw config set ai.costTracking.enabled true
openclaw config set ai.costTracking.maxDailyCost 10.00
```

**Auto-Fix Available:** No (requires billing action)

---

### PROVIDER_THROTTLE

**Symptoms:**
- Intermittent slowdowns
- Requests succeed but take longer
- Provider returns "throttling" messages
- Degraded service notices

**Common Causes:**
- Provider-side load balancing
- Regional capacity limits
- Account-level throttling
- Abuse detection false positive

**Diagnostic Commands:**
```bash
# Check provider status
openclaw status --provider-health

# Measure response times
openclaw benchmark --provider openai --samples 10

# View throttling events
openclaw logs --filter="throttle" --last=24h
```

**Fix:**
```bash
# Reduce request frequency
openclaw config set ai.rateLimiting.requestsPerMinute 30

# Add request delays
openclaw config set ai.rateLimiting.minDelayMs 100

# Use different region endpoint
openclaw config set ai.openai.endpoint "https://api.openai.com/v1"  # Try different region

# Spread load across time
openclaw config set ai.scheduling.spreadLoad true
```

**Auto-Fix Available:** No (provider-side issue)

---

### CONCURRENT_LIMIT

**Symptoms:**
- "Too many concurrent requests" error
- Some requests queued indefinitely
- Gateway connection pool exhausted

**Common Causes:**
- Exceeding max concurrent connections (usually 100)
- Long-running requests blocking pool
- No connection timeout set
- WebSocket connections not closing

**Diagnostic Commands:**
```bash
# Check active connections
openclaw status --connections

# View connection pool stats
openclaw debug --connection-pool

# List long-running requests
openclaw requests --status running --min-duration 30s
```

**Fix:**
```bash
# Reduce max concurrent
openclaw config set ai.concurrency.max 50

# Set request timeout
openclaw config set ai.timeout.requestMs 30000

# Enable connection reuse
openclaw config set ai.http.keepAlive true
openclaw config set ai.http.maxSockets 100

# Clear stuck connections
openclaw connections reset
```

**Auto-Fix Available:** Yes

---

### BURST_LIMIT

**Symptoms:**
- Rapid succession of requests fails
- First few requests succeed, rest fail
- "Burst limit exceeded" message
- Short-term rate limit hit

**Common Causes:**
- Too many requests in short window (e.g., 10 requests in 1 second)
- Webhook spam
- Batch processing without delays
- Message flood from channel

**Diagnostic Commands:**
```bash
# View request burst patterns
openclaw analytics --metric burst --window 1s

# Check webhook activity
openclaw webhooks stats --last 5m
```

**Fix:**
```bash
# Enable burst protection
openclaw config set ai.burstProtection.enabled true
openclaw config set ai.burstProtection.maxPerSecond 5

# Add inter-request delays
openclaw config set ai.rateLimiting.burstDelayMs 200

# Implement message queuing
openclaw config set channels.queueing.enabled true
openclaw config set channels.queueing.maxPerSecond 3
```

**Auto-Fix Available:** No (requires config tuning)

---

## Rate Limiting Best Practices

### Configuration Template
```yaml
ai:
  rateLimiting:
    enabled: true
    requestsPerMinute: 50
    tokensPerMinute: 80000
    bufferPercent: 20
    minDelayMs: 100

  retryStrategy:
    enabled: true
    maxRetries: 3
    backoffMs: 1000
    backoffMultiplier: 2
    jitter: true

  concurrency:
    max: 10
    perProvider: 5

  queueing:
    enabled: true
    maxQueueSize: 100
    priorityMode: "fifo"

  fallback:
    enabled: true
    providers: ["anthropic", "google"]
    switchOnQuota: true
```

### Monitoring Strategy
```bash
# Real-time monitoring
openclaw status --watch --interval 5

# Daily quota summary
openclaw quota summary --email daily

# Alert on threshold
openclaw alerts add --metric quota --threshold 80 --action notify
```

### Cost Management
```bash
# Set daily budget
openclaw config set ai.budget.daily 20.00

# Enable cost alerts
openclaw config set ai.costAlerts.enabled true

# Track per-channel costs
openclaw analytics --metric cost --group-by channel
```

## Retry Strategies

**Exponential Backoff:**
- Retry after 1s, 2s, 4s, 8s...
- Prevents thundering herd
- Recommended for 429 errors

**Jittered Backoff:**
- Add random delay (±25%)
- Spreads load
- Best for multiple clients

**Fixed Delay:**
- Constant delay between retries
- Simple, predictable
- Use for non-critical requests

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Diagnostic Commands](diagnostic-commands.md) - CLI reference
- [Configuration Errors](configuration-errors.md) - Config issues

### references/sandbox-errors.md

# Sandbox Errors

Guide to diagnosing and fixing Docker sandbox and code execution issues.

## Error Types

### DOCKER_NOT_RUNNING

**Symptoms:**
- "Cannot connect to Docker daemon" error
- "Is Docker running?" messages
- Sandbox initialization fails
- Code execution requests fail

**Common Causes:**
- Docker daemon not started
- User not in docker group
- Docker socket permission denied
- Docker Desktop not running (macOS/Windows)

**Diagnostic Commands:**
```bash
# Check Docker status
docker info
systemctl status docker  # Linux
docker version

# Check Docker socket
ls -la /var/run/docker.sock

# Test Docker access
docker ps
```

**Fix:**
```bash
# Start Docker daemon (Linux)
sudo systemctl start docker
sudo systemctl enable docker

# Start Docker Desktop (macOS/Windows)
# Launch Docker Desktop application

# Add user to docker group (Linux)
sudo usermod -aG docker $USER
newgrp docker

# Fix socket permissions
sudo chmod 666 /var/run/docker.sock

# Verify
docker run hello-world
```

**Auto-Fix Available:** No (requires system-level action)

---

### CONTAINER_OOM

**Symptoms:**
- "Container killed - out of memory" error
- Sandbox container exits with code 137
- Memory limit exceeded messages
- Code execution fails on large datasets

**Common Causes:**
- Memory limit too low (default: 512MB)
- Memory leak in user code
- Large file processing
- Inefficient algorithms

**Diagnostic Commands:**
```bash
# Check container memory usage
openclaw sandbox stats

# View killed containers
docker ps -a --filter "exited=137"

# Monitor memory usage
docker stats --no-stream

# Check logs
openclaw logs --sandbox --filter="OOM"
```

**Fix:**
```bash
# Increase memory limit
openclaw config set sandbox.memory.limit "2GB"

# Set swap limit
openclaw config set sandbox.memory.swap "4GB"

# Enable memory monitoring
openclaw config set sandbox.monitoring.memory.enabled true
openclaw config set sandbox.monitoring.memory.alertThreshold 80

# Restart with new limits
openclaw sandbox restart

# For specific execution
openclaw sandbox exec --memory 4GB -- python script.py
```

**Prevention:**
```yaml
sandbox:
  memory:
    limit: "2GB"
    swap: "4GB"
    reservation: "512MB"
  monitoring:
    enabled: true
    alertThreshold: 85
```

**Auto-Fix Available:** Partial (can increase limits)

---

### SANDBOX_TIMEOUT

**Symptoms:**
- "Execution timeout" error
- Code execution killed after time limit
- Long-running scripts terminated
- Timeout after 30s (default)

**Common Causes:**
- Timeout setting too low
- Infinite loops in code
- Slow external API calls
- Large data processing

**Diagnostic Commands:**
```bash
# Check current timeout
openclaw config get sandbox.timeout.execution

# View timed-out executions
openclaw sandbox history --filter timeout

# Monitor execution time
openclaw sandbox exec --verbose -- python script.py
```

**Fix:**
```bash
# Increase timeout
openclaw config set sandbox.timeout.execution 300000  # 5 minutes in ms

# Set per-execution timeout
openclaw sandbox exec --timeout 600 -- python long_script.py

# Disable timeout (dangerous, use with care)
openclaw config set sandbox.timeout.execution 0

# Enable execution streaming
openclaw config set sandbox.streaming.enabled true
```

**Configuration:**
```yaml
sandbox:
  timeout:
    execution: 300000    # 5 minutes
    startup: 30000       # 30 seconds
    shutdown: 10000      # 10 seconds
```

**Auto-Fix Available:** Yes (increases timeout)

---

### WORKSPACE_MOUNT_FAIL

**Symptoms:**
- "Failed to mount workspace" error
- Files not accessible in sandbox
- Volume mount permission denied
- Bind mount failed

**Common Causes:**
- Workspace directory doesn't exist
- Permission denied on workspace path
- SELinux blocking volume mounts
- Docker volume driver issue

**Diagnostic Commands:**
```bash
# Check workspace path
openclaw config get sandbox.workspace.path
ls -la $(openclaw config get sandbox.workspace.path)

# Test volume mount
docker run -v /path/to/workspace:/workspace alpine ls /workspace

# Check SELinux status
getenforce
```

**Fix:**
```bash
# Create workspace directory
mkdir -p ~/.openclaw/workspace
chmod 755 ~/.openclaw/workspace

# Set correct ownership
sudo chown -R $USER:$USER ~/.openclaw/workspace

# Update workspace path
openclaw config set sandbox.workspace.path "$HOME/.openclaw/workspace"

# SELinux: add context (Linux)
chcon -Rt svirt_sandbox_file_t ~/.openclaw/workspace

# Or disable SELinux temporarily (testing only)
sudo setenforce 0

# Use named volume instead
openclaw config set sandbox.workspace.type "volume"
openclaw config set sandbox.workspace.name "openclaw-workspace"
```

**Auto-Fix Available:** No (requires file system access)

---

### PERMISSION_DENIED

**Symptoms:**
- "Permission denied" in sandbox
- Cannot execute files
- Cannot write to workspace
- File operation fails

**Common Causes:**
- File ownership mismatch (host vs container user)
- Files not executable
- Read-only volume mount
- AppArmor/SELinux restrictions

**Diagnostic Commands:**
```bash
# Check file permissions
ls -la ~/.openclaw/workspace/

# Check container user
docker exec sandbox-container whoami
docker exec sandbox-container id

# Test permissions in container
openclaw sandbox exec -- ls -la /workspace
```

**Fix:**
```bash
# Match container UID (usually 1000)
openclaw config set sandbox.user.uid 1000
openclaw config set sandbox.user.gid 1000

# Make files executable
chmod +x ~/.openclaw/workspace/script.sh

# Fix ownership
sudo chown -R 1000:1000 ~/.openclaw/workspace/

# Use read-write mount
openclaw config set sandbox.workspace.readOnly false

# Run as root (not recommended, use with care)
openclaw config set sandbox.user.runAsRoot true
```

**Auto-Fix Available:** Partial

---

### IMAGE_PULL_FAILED

**Symptoms:**
- "Failed to pull Docker image" error
- Sandbox container won't start
- Network timeout during pull
- Authentication required for image

**Common Causes:**
- No internet connection
- Docker Hub rate limit
- Private image requires auth
- Image doesn't exist

**Diagnostic Commands:**
```bash
# Check current image
openclaw config get sandbox.image

# Try pulling manually
docker pull $(openclaw config get sandbox.image)

# Check Docker Hub rate limit
docker pull ratelimitpreview/test

# List available images
docker images
```

**Fix:**
```bash
# Use pre-pulled image
docker pull python:3.11-slim
openclaw config set sandbox.image "python:3.11-slim"

# Login to Docker Hub (for private images)
docker login

# Use local image
openclaw config set sandbox.image.pullPolicy "IfNotPresent"

# Set registry mirror (China/restricted networks)
openclaw config set sandbox.image.registry "mirror.gcr.io"

# Build custom image
cd ~/.openclaw/sandbox/
docker build -t openclaw-sandbox:latest .
openclaw config set sandbox.image "openclaw-sandbox:latest"
```

**Auto-Fix Available:** No (requires network/auth)

---

### CONTAINER_NETWORK_ERROR

**Symptoms:**
- Sandbox cannot access network
- DNS resolution fails in container
- Cannot download packages
- API calls timeout

**Fix:**
```bash
# Enable network access
openclaw config set sandbox.network.enabled true

# Set DNS servers
openclaw config set sandbox.network.dns '["8.8.8.8", "1.1.1.1"]'

# Use host network (bypass isolation)
openclaw config set sandbox.network.mode "host"

# Or bridge with custom network
docker network create openclaw-net
openclaw config set sandbox.network.name "openclaw-net"
```

---

## Sandbox Configuration

### Recommended Settings
```yaml
sandbox:
  enabled: true
  image: "python:3.11-slim"

  memory:
    limit: "2GB"
    swap: "4GB"

  cpu:
    limit: 2.0
    shares: 1024

  timeout:
    execution: 300000
    startup: 30000

  workspace:
    path: "$HOME/.openclaw/workspace"
    readOnly: false

  user:
    uid: 1000
    gid: 1000
    runAsRoot: false

  network:
    enabled: true
    mode: "bridge"
    dns: ["8.8.8.8", "1.1.1.1"]

  security:
    privileged: false
    capAdd: []
    capDrop: ["ALL"]
```

### Security Best Practices

1. **Never run as root** unless absolutely necessary
2. **Limit memory/CPU** to prevent resource exhaustion
3. **Drop capabilities** - remove unnecessary Linux capabilities
4. **Use read-only mounts** when possible
5. **Enable timeout** to prevent runaway processes
6. **Disable network** for untrusted code
7. **Use specific image tags** instead of :latest

### Resource Limits

```bash
# Set CPU limit (1.5 cores)
openclaw config set sandbox.cpu.limit 1.5

# Set memory limit
openclaw config set sandbox.memory.limit "1GB"

# Set disk I/O limit
openclaw config set sandbox.disk.readBps "100MB"
openclaw config set sandbox.disk.writeBps "50MB"

# Set max processes
openclaw config set sandbox.pids.limit 100
```

### Monitoring

```bash
# Real-time stats
openclaw sandbox stats --watch

# Resource usage history
openclaw sandbox metrics --last 1h

# Alert on high usage
openclaw alerts add --metric sandbox_memory --threshold 90 --action notify
```

## Docker Troubleshooting

### Docker Won't Start
```bash
# Check systemd service
sudo systemctl status docker
sudo journalctl -u docker -n 50

# Check disk space
df -h

# Check Docker root
docker info | grep "Docker Root Dir"

# Clean up space
docker system prune -a
```

### Container Keeps Crashing
```bash
# View container logs
docker logs <container_id>

# Inspect container
docker inspect <container_id>

# Check exit code
docker ps -a --filter "exited=1"

# Run interactively for debugging
docker run -it --rm python:3.11-slim /bin/bash
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Installation Errors](installation-errors.md) - Docker setup
- [Configuration Errors](configuration-errors.md) - Config issues
- [Diagnostic Commands](diagnostic-commands.md) - CLI reference

### references/troubleshooting-workflow.md

# Troubleshooting Workflow

Decision trees and diagnostic flows for common OpenClaw issues.

## Quick Diagnostic Decision Tree

```
OpenClaw Issue?
├─ Gateway won't start → See: Gateway Startup Flow
├─ Gateway unreachable → See: Gateway Connectivity Flow
├─ Channel not working → See: Channel Troubleshooting Flow
├─ AI provider errors → See: Provider Error Flow
├─ Sandbox failures → See: Sandbox Diagnostic Flow
└─ General slowness → See: Performance Diagnostic Flow
```

## 1. Gateway Startup Flow

**Problem: Gateway won't start**

```
1. Check if already running
   ├─ openclaw status
   ├─ If running → See: Gateway Connectivity Flow
   └─ If not running → Continue

2. Check port availability
   ├─ lsof -i :18789
   ├─ If port in use → Kill process or change port
   │  ├─ Auto-fix: python3 scripts/error-fixer.py --error EADDRINUSE --auto-fix
   │  └─ Manual: openclaw config set gateway.port 18790
   └─ If port free → Continue

3. Check Node.js version
   ├─ node --version
   ├─ If < 22 → Install Node.js 22+
   │  └─ See: Installation Errors > NODE_VERSION_OLD
   └─ If >= 22 → Continue

4. Validate configuration
   ├─ openclaw config validate
   ├─ If invalid → Fix config errors
   │  └─ Auto-fix: python3 scripts/error-fixer.py --category configuration --auto-fix
   └─ If valid → Continue

5. Check logs for errors
   ├─ openclaw logs --level error --last 10m
   ├─ If auth errors → See: Authentication Flow
   ├─ If config errors → See: Configuration Flow
   └─ If unknown → Run full diagnostic

6. Run full diagnostic
   └─ openclaw doctor --full
      └─ Follow recommendations

7. Last resort
   ├─ openclaw rebuild
   └─ openclaw start --verbose --foreground
```

**Common Resolutions:**
- 70% Port conflict (EADDRINUSE)
- 15% Configuration errors
- 10% Missing dependencies
- 5% Permission issues

---

## 2. Gateway Connectivity Flow

**Problem: Gateway running but unreachable**

```
1. Verify gateway is running
   ├─ openclaw status
   └─ If stopped → See: Gateway Startup Flow

2. Test local connectivity
   ├─ curl http://localhost:18789/health
   ├─ If fails → Check binding
   │  ├─ netstat -tulpn | grep 18789
   │  ├─ If bound to 127.0.0.1 only:
   │  │  ├─ openclaw config set gateway.host "0.0.0.0"
   │  │  └─ openclaw restart
   │  └─ If not listening → Check logs
   └─ If succeeds → Continue

3. Test from external IP
   ├─ curl http://<server-ip>:18789/health
   ├─ If fails → Check firewall
   │  ├─ sudo ufw allow 18789/tcp
   │  ├─ sudo firewall-cmd --add-port=18789/tcp --permanent
   │  └─ Check cloud security groups
   └─ If succeeds → Channel-specific issue

4. Check channel connections
   ├─ openclaw channels status --all
   └─ If channel fails → See: Channel Troubleshooting Flow

5. Test with verbose logging
   └─ openclaw logs --follow --level debug
```

**Common Resolutions:**
- 50% Firewall blocking port
- 30% Wrong host binding (127.0.0.1 vs 0.0.0.0)
- 15% Cloud security group rules
- 5% Network routing issues

---

## 3. Channel Troubleshooting Flow

**Problem: Channel not working**

```
1. Check channel status
   ├─ openclaw channels status <channel>
   ├─ If disabled → openclaw channels enable <channel>
   └─ If enabled → Continue

2. Check configuration
   ├─ openclaw config get channels.<channel>
   ├─ If missing token → Set token
   │  └─ openclaw config set channels.<channel>.token "..."
   └─ If configured → Continue

3. Test channel connection
   ├─ openclaw channels test <channel>
   └─ Branch by result:
      ├─ WhatsApp → See: WhatsApp Flow
      ├─ Telegram → See: Telegram Flow
      ├─ Discord → See: Discord Flow
      ├─ Slack → See: Slack Flow
      └─ Signal → See: Signal Flow

4. Check channel logs
   └─ openclaw logs --channel <channel> --last 30m
```

### WhatsApp Flow
```
1. Check link status
   ├─ openclaw whatsapp session-info
   └─ If not linked → openclaw whatsapp link

2. Check session validity
   ├─ If "Session invalid" → Re-link
   │  ├─ openclaw whatsapp logout
   │  ├─ rm -rf .openclaw/whatsapp-session
   │  └─ openclaw whatsapp link
   └─ If valid → Continue

3. Check phone connectivity
   ├─ Ensure phone has internet
   ├─ Check WhatsApp on phone is active
   └─ Verify not at 4-device limit

4. Test message send
   └─ Send test message from phone
```

### Telegram Flow
```
1. Verify bot token
   ├─ curl "https://api.telegram.org/bot<TOKEN>/getMe"
   └─ If fails → Get new token from @BotFather

2. Check webhook/polling mode
   ├─ openclaw config get channels.telegram.mode
   └─ If webhook:
      ├─ openclaw telegram webhook-info
      ├─ If failed → openclaw telegram set-webhook
      └─ If HTTPS error → Use polling mode
         └─ openclaw config set channels.telegram.mode polling

3. Test bot commands
   └─ Send /start to bot
```

### Discord Flow
```
1. Check bot permissions
   ├─ openclaw discord check-permissions
   └─ If missing → Regenerate invite
      └─ openclaw discord generate-invite

2. Verify intents
   ├─ Check Discord Developer Portal → Bot → Intents
   ├─ Enable: MESSAGE_CONTENT, GUILD_MESSAGES
   └─ Update config
      └─ openclaw config set channels.discord.intents '["GUILDS","GUILD_MESSAGES","MESSAGE_CONTENT"]'

3. Check bot online status
   └─ If offline → Check token + restart
```

### Slack Flow
```
1. Verify signing secret
   └─ openclaw slack verify-signing-secret

2. Check OAuth scopes
   ├─ View Slack App → OAuth & Permissions
   └─ Ensure: chat:write, channels:history, users:read

3. Refresh token
   └─ openclaw slack refresh-token

4. Check event subscriptions
   └─ Slack App → Event Subscriptions → Request URL
```

### Signal Flow
```
1. Check Signal CLI installed
   ├─ which signal-cli
   └─ If not found → Install
      └─ Auto-fix: python3 scripts/error-fixer.py --error SIGNAL_CLI_MISSING --auto-fix

2. Check registration
   ├─ signal-cli -u <phone> listIdentities
   └─ If not registered → Register
      ├─ signal-cli -u <phone> register
      └─ signal-cli -u <phone> verify <code>

3. Test send
   └─ signal-cli -u <phone> send -m "test" <recipient>
```

---

## 4. Provider Error Flow

**Problem: AI provider errors (401, 429, 502)**

```
1. Identify error code
   └─ Check logs: openclaw logs --filter "error" --last 1h

2. Branch by error:
   ├─ 401/403 → See: Authentication Flow
   ├─ 429 → See: Rate Limiting Flow
   ├─ 500/502/503 → See: Provider Outage Flow
   └─ Timeout → See: Timeout Flow

Authentication Flow (401/403):
├─ Check API key set
│  └─ openclaw config get ai.providers.<provider>.apiKey
├─ Validate key format
│  └─ Auto-fix: python3 scripts/error-fixer.py --error 401 --auto-fix
├─ Test provider directly
│  └─ openclaw providers test <provider>
└─ Check provider dashboard for key status

Rate Limiting Flow (429):
├─ Check current limits
│  └─ openclaw status --rate-limits
├─ Enable retry strategy
│  └─ Auto-fix: python3 scripts/error-fixer.py --error 429 --auto-fix
├─ Reduce request rate
│  └─ openclaw config set ai.rateLimiting.requestsPerMinute 30
└─ Enable fallback provider
   └─ openclaw config set ai.fallback.enabled true

Provider Outage Flow (500/502/503):
├─ Check provider status
│  └─ openclaw status --provider-health
├─ Check status page
│  ├─ OpenAI: status.openai.com
│  ├─ Anthropic: status.anthropic.com
│  └─ Google: status.cloud.google.com
└─ Enable fallback
   └─ openclaw config set ai.fallback.enabled true

Timeout Flow:
├─ Increase timeout
│  └─ openclaw config set ai.timeout.requestMs 90000
├─ Check network latency
│  └─ openclaw benchmark --provider <provider>
└─ Test with smaller request
```

---

## 5. Sandbox Diagnostic Flow

**Problem: Sandbox execution failures**

```
1. Check Docker running
   ├─ docker info
   └─ If not running → Start Docker
      ├─ systemctl start docker (Linux)
      └─ Launch Docker Desktop (macOS/Windows)

2. Check container status
   ├─ docker ps -a | grep openclaw
   └─ If exited:
      ├─ Check exit code
      │  ├─ 137 → OOM (out of memory)
      │  ├─ 143 → Timeout
      │  └─ Other → Check logs
      └─ View logs: docker logs <container>

3. Branch by error:
   ├─ OOM (137) → Increase memory
   │  └─ Auto-fix: python3 scripts/error-fixer.py --error CONTAINER_OOM --auto-fix
   ├─ Timeout (143) → Increase timeout
   │  └─ openclaw config set sandbox.timeout.execution 600000
   ├─ Permission denied → Fix workspace
   │  └─ Auto-fix: python3 scripts/error-fixer.py --error WORKSPACE_MOUNT_FAIL --auto-fix
   └─ Network error → Enable network
      └─ openclaw config set sandbox.network.enabled true

4. Test sandbox
   └─ openclaw sandbox exec -- python -c "print('test')"
```

---

## 6. Performance Diagnostic Flow

**Problem: Slow responses or high resource usage**

```
1. Check system metrics
   ├─ openclaw status --metrics
   └─ Identify bottleneck:
      ├─ High CPU → See: CPU Flow
      ├─ High Memory → See: Memory Flow
      └─ High I/O → See: I/O Flow

CPU Flow:
├─ Check active requests
│  └─ openclaw requests --status running
├─ Reduce concurrency
│  └─ openclaw config set gateway.concurrency.max 20
└─ Profile with verbose logging
   └─ openclaw logs --follow --level debug

Memory Flow:
├─ Check for memory leaks
│  └─ openclaw status --watch --interval 5
├─ Reduce sandbox memory
│  └─ openclaw config set sandbox.memory.limit "1GB"
└─ Clear caches
   └─ openclaw cache clear

I/O Flow:
├─ Check disk space
│  └─ df -h
├─ Clear old logs
│  └─ rm -rf ~/.openclaw/logs/*.old
└─ Optimize workspace
   └─ docker system prune -a

2. Benchmark providers
   └─ openclaw benchmark --provider openai --samples 10

3. Check network latency
   └─ ping api.openai.com

4. Enable request queuing
   └─ openclaw config set gateway.queueing.enabled true
```

---

## Priority Matrix

Use this to prioritize which issues to fix first:

| Priority | Issues | Fix Order |
|----------|--------|-----------|
| **Critical** | Gateway won't start, All channels down, Auth failed | Fix immediately |
| **High** | One channel down, Rate limits hit, Sandbox failing | Fix within 1 hour |
| **Medium** | Slow responses, Warnings in logs, Config deprecated | Fix within 1 day |
| **Low** | Minor optimizations, Non-critical warnings | Fix when convenient |

## Escalation Path

```
1. Self-Service
   ├─ Use error-fixer.py --auto-fix
   ├─ Follow decision trees above
   └─ Check references/*.md files

2. Automated Diagnosis
   ├─ python3 scripts/enhanced-doctor.py --deep
   └─ Review generated report

3. Community Support
   ├─ Search GitHub issues
   ├─ Check Discord/Slack community
   └─ Post issue with diagnostic report

4. Professional Support
   └─ Contact OpenClaw support with:
      ├─ openclaw doctor --full output
      ├─ Enhanced doctor report
      └─ Relevant logs
```

## Diagnostic Report Generation

```bash
# Generate comprehensive diagnostic report
cat > /tmp/openclaw-diagnostic.sh << 'EOF'
#!/bin/bash
echo "=== OpenClaw Diagnostic Report ===" > diagnostic-report.txt
echo "Generated: $(date)" >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- System Info ---" >> diagnostic-report.txt
uname -a >> diagnostic-report.txt
node --version >> diagnostic-report.txt
docker --version >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- OpenClaw Status ---" >> diagnostic-report.txt
openclaw status --detailed >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- Health Check ---" >> diagnostic-report.txt
openclaw doctor --full >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- Configuration ---" >> diagnostic-report.txt
openclaw config show >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- Recent Errors ---" >> diagnostic-report.txt
openclaw logs --level error --last 1h >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "--- Channel Status ---" >> diagnostic-report.txt
openclaw channels status --all >> diagnostic-report.txt
echo "" >> diagnostic-report.txt

echo "Report saved to: diagnostic-report.txt"
EOF

chmod +x /tmp/openclaw-diagnostic.sh
/tmp/openclaw-diagnostic.sh
```

## Related Files

- [Error Catalog](error-catalog.md) - All error types
- [Auto-Fix Capabilities](auto-fix-capabilities.md) - What can be auto-fixed
- [Diagnostic Commands](diagnostic-commands.md) - All CLI commands
- [Authentication Errors](authentication-errors.md) - Auth-specific flow
- [Gateway Errors](gateway-errors.md) - Gateway-specific flow
- [Channel Errors](channel-errors.md) - Channel-specific flows

### scripts/README-DOCTOR-PRO.md

# OpenClaw Doctor Pro - CLI Tools

Professional-grade diagnostic and management tools for OpenClaw AI Gateway.

## Scripts Overview

### 1. error-fixer.py (163 lines)
Error diagnosis and auto-fix CLI for OpenClaw.

**Usage:**
```bash
# Analyze log file
./error-fixer.py --input /path/to/openclaw.log

# Direct error code lookup
./error-fixer.py --error NOT_LINKED

# Read from stdin
tail -100 openclaw.log | ./error-fixer.py

# Auto-fix safe errors
./error-fixer.py --input openclaw.log --auto-fix

# Dry-run mode
./error-fixer.py --input openclaw.log --auto-fix --dry-run

# List errors by category
./error-fixer.py --category network

# JSON output
./error-fixer.py --error HTTP_500 --json
```

**Features:**
- Multi-layer error matching (exact code, regex, semantic)
- Auto-fix execution for safe recipes
- Rich panel output with severity badges
- Category filtering
- JSON output mode

---

### 2. skill-recommender.py (150 lines)
Smart ClawHub skill recommendations.

**Usage:**
```bash
# Auto-detect from config
./skill-recommender.py --auto-detect

# Filter by channel
./skill-recommender.py --channel whatsapp

# Search by use case
./skill-recommender.py --use-case calendar

# Combined search
./skill-recommender.py --channel telegram --use-case image

# Check for updates
./skill-recommender.py --check-updates

# Limit results
./skill-recommender.py --channel discord --top 5

# JSON output
./skill-recommender.py --auto-detect --json
```

**Features:**
- Channel-skill affinity scoring
- Use case keyword matching
- Verification and popularity scoring
- Update checker for installed skills
- Cache freshness indicators

---

### 3. self-updater.py (140 lines)
Self-update checker and executor.

**Usage:**
```bash
# Check status (default)
./self-updater.py

# Check with explicit flag
./self-updater.py --check

# Update everything
./self-updater.py --update

# Update docs only
./self-updater.py --update --docs-only

# Update skill cache only
./self-updater.py --update --skills-only

# JSON output
./self-updater.py --check --json
```

**Features:**
- OpenClaw version checking (npm)
- ClawHub CLI availability check
- Documentation reachability test
- Skill cache refresh
- Error pattern updates from docs

---

### 4. enhanced-doctor.py (182 lines)
Extended diagnostics CLI for OpenClaw.

**Usage:**
```bash
# Basic diagnostics
./enhanced-doctor.py

# Deep diagnostics with log analysis
./enhanced-doctor.py --deep

# JSON output
./enhanced-doctor.py --json

# Generate markdown report
./enhanced-doctor.py --report

# Combined
./enhanced-doctor.py --deep --json
```

**Checks:**
- System requirements (Node.js, pnpm, openclaw, git, docker)
- Network connectivity (Anthropic, OpenAI APIs)
- Gateway status (port 18789)
- Configuration validation
- Channel credentials
- Disk space (~/.openclaw)
- Recent errors (deep mode)

---

### 5. setup-wizard.py (176 lines)
Interactive onboarding wizard.

**Usage:**
```bash
# Interactive mode
./setup-wizard.py

# Check prerequisites only
./setup-wizard.py --check-only

# Non-interactive with pre-selection
./setup-wizard.py --non-interactive --provider anthropic --channel telegram --channel discord

# Pre-select provider
./setup-wizard.py --provider openai

# Pre-select channels
./setup-wizard.py --channel whatsapp --channel slack
```

**Features:**
- Prerequisite checking
- Automatic component installation
- Interactive channel selection
- AI provider configuration
- Config generation with backup
- Integration with openclaw doctor

**Supported Channels:**
whatsapp, telegram, discord, slack, signal, imessage, teams, matrix, google-chat, zalo, bluebubbles

**Supported Providers:**
anthropic, openai, gemini

---

## Library Modules

All scripts use shared modules from `scripts/lib/`:

- `clawhub_client.py` - ClawHub CLI wrapper with caching
- `config_analyzer.py` - Configuration validation
- `doc_fetcher.py` - Documentation fetcher
- `error_database.py` - Error pattern matching engine
- `error_parser.py` - Log and error text parser
- `fix_engine.py` - Auto-fix execution engine
- `recommendation_engine.py` - Skill recommendation system
- `setup_helpers.py` - Setup wizard helpers
- `system_checks.py` - System and environment checks
- `utils.py` - Shared utilities

---

## Installation

All scripts are executable and use the project's Python interpreter:

```bash
chmod +x scripts/*.py
```

---

## Requirements

- Python 3.10+
- Rich library (for CLI output)
- Click library (for CLI parsing)

Install dependencies:
```bash
pip install rich click
```

---

## File Organization

```
scripts/
├── error-fixer.py           # Error diagnosis & auto-fix
├── skill-recommender.py     # ClawHub skill recommendations
├── self-updater.py          # Self-update management
├── enhanced-doctor.py       # Extended diagnostics
├── setup-wizard.py          # Interactive setup
└── lib/
    ├── __init__.py
    ├── clawhub_client.py    # ClawHub API client
    ├── config_analyzer.py   # Config validation
    ├── doc_fetcher.py       # Docs fetcher
    ├── error_database.py    # Error patterns
    ├── error_parser.py      # Log parser
    ├── fix_engine.py        # Auto-fix engine
    ├── recommendation_engine.py
    ├── setup_helpers.py     # Setup utilities
    ├── system_checks.py     # System checks
    └── utils.py             # Shared utilities
```

---

## Data Files

Required data files in `data/`:

- `error-patterns.json` - Error code definitions
- `fix-recipes.json` - Auto-fix recipes
- `clawhub-cache.json` - Skill cache (auto-generated)

---

## Notes

- All scripts follow YAGNI, KISS, DRY principles
- Each script is under 200 lines
- Kebab-case filenames with descriptive names
- Proper error handling and user feedback
- Rich output for better UX
- JSON output mode for automation

### templates/error-report.md

# OpenClaw Error Diagnostic Report

**Generated:** {TIMESTAMP}
**OpenClaw Version:** {VERSION}
**Report ID:** {REPORT_ID}

---

## System Information

**Operating System:** {OS_NAME} {OS_VERSION}
**Architecture:** {ARCH}
**Node.js Version:** {NODE_VERSION}
**pnpm Version:** {PNPM_VERSION}
**Docker Version:** {DOCKER_VERSION}

**Gateway Status:** {GATEWAY_STATUS}
**Gateway Uptime:** {UPTIME}
**Gateway Port:** {PORT}
**Gateway PID:** {PID}

---

## Errors Detected

### Critical Errors ({CRITICAL_COUNT})

{CRITICAL_ERRORS_LIST}

### High Priority Errors ({HIGH_COUNT})

{HIGH_ERRORS_LIST}

### Medium Priority Errors ({MEDIUM_COUNT})

{MEDIUM_ERRORS_LIST}

### Warnings ({WARNING_COUNT})

{WARNINGS_LIST}

---

## Detailed Diagnosis

### Error 1: {ERROR_CODE}

**Severity:** {SEVERITY}
**Category:** {CATEGORY}
**First Occurred:** {FIRST_OCCURRENCE}
**Last Occurred:** {LAST_OCCURRENCE}
**Occurrence Count:** {COUNT}

**Description:**
{ERROR_DESCRIPTION}

**Root Cause Analysis:**
{ROOT_CAUSE}

**Impact:**
{IMPACT_DESCRIPTION}

**Evidence:**
```
{LOG_EXCERPT}
```

**Recommended Fixes:**
1. {FIX_STEP_1}
2. {FIX_STEP_2}
3. {FIX_STEP_3}

**Auto-Fix Available:** {AUTO_FIX_AVAILABLE}
**Auto-Fix Command:**
```bash
{AUTO_FIX_COMMAND}
```

---

### Error 2: {ERROR_CODE}

**Severity:** {SEVERITY}
**Category:** {CATEGORY}
**First Occurred:** {FIRST_OCCURRENCE}
**Last Occurred:** {LAST_OCCURRENCE}
**Occurrence Count:** {COUNT}

**Description:**
{ERROR_DESCRIPTION}

**Root Cause Analysis:**
{ROOT_CAUSE}

**Impact:**
{IMPACT_DESCRIPTION}

**Evidence:**
```
{LOG_EXCERPT}
```

**Recommended Fixes:**
1. {FIX_STEP_1}
2. {FIX_STEP_2}

**Auto-Fix Available:** {AUTO_FIX_AVAILABLE}
**Auto-Fix Command:**
```bash
{AUTO_FIX_COMMAND}
```

---

## Configuration Analysis

**Config File:** {CONFIG_PATH}
**Config Valid:** {CONFIG_VALID}
**Schema Version:** {SCHEMA_VERSION}

**Issues Found:**
- {CONFIG_ISSUE_1}
- {CONFIG_ISSUE_2}
- {CONFIG_ISSUE_3}

**Deprecated Keys:**
- {DEPRECATED_KEY_1} → {NEW_KEY_1}
- {DEPRECATED_KEY_2} → {NEW_KEY_2}

---

## Component Status

### Gateway
- Status: {GATEWAY_STATUS}
- Port: {GATEWAY_PORT}
- Host: {GATEWAY_HOST}
- Uptime: {GATEWAY_UPTIME}
- Health: {GATEWAY_HEALTH}

### AI Providers
- **OpenAI:** {OPENAI_STATUS} - {OPENAI_DETAILS}
- **Anthropic:** {ANTHROPIC_STATUS} - {ANTHROPIC_DETAILS}
- **Google:** {GOOGLE_STATUS} - {GOOGLE_DETAILS}

### Channels
- **WhatsApp:** {WHATSAPP_STATUS} - {WHATSAPP_DETAILS}
- **Telegram:** {TELEGRAM_STATUS} - {TELEGRAM_DETAILS}
- **Discord:** {DISCORD_STATUS} - {DISCORD_DETAILS}
- **Slack:** {SLACK_STATUS} - {SLACK_DETAILS}
- **Signal:** {SIGNAL_STATUS} - {SIGNAL_DETAILS}

### Sandbox
- Docker: {DOCKER_STATUS}
- Image: {SANDBOX_IMAGE}
- Memory Limit: {MEMORY_LIMIT}
- Timeout: {TIMEOUT}
- Status: {SANDBOX_STATUS}

---

## Performance Metrics

**Resource Usage:**
- CPU: {CPU_USAGE}%
- Memory: {MEMORY_USAGE}MB / {MEMORY_TOTAL}MB ({MEMORY_PERCENT}%)
- Disk: {DISK_USAGE}GB / {DISK_TOTAL}GB ({DISK_PERCENT}%)

**Request Statistics:**
- Active Requests: {ACTIVE_REQUESTS}
- Pending Requests: {PENDING_REQUESTS}
- Failed Requests (1h): {FAILED_REQUESTS}
- Average Response Time: {AVG_RESPONSE_TIME}ms

**Rate Limits:**
- Current RPM: {CURRENT_RPM} / {MAX_RPM}
- Current TPM: {CURRENT_TPM} / {MAX_TPM}
- Quota Used: {QUOTA_USED}% ({QUOTA_REMAINING} remaining)

---

## Recent Logs

### Last 20 Error Lines
```
{ERROR_LOGS}
```

### Last 10 Warning Lines
```
{WARNING_LOGS}
```

---

## Fix Priority Matrix

| Priority | Error | Impact | Auto-Fix | Command |
|----------|-------|--------|----------|---------|
| 1 | {ERROR_1} | {IMPACT_1} | {AUTO_FIX_1} | `{COMMAND_1}` |
| 2 | {ERROR_2} | {IMPACT_2} | {AUTO_FIX_2} | `{COMMAND_2}` |
| 3 | {ERROR_3} | {IMPACT_3} | {AUTO_FIX_3} | `{COMMAND_3}` |
| 4 | {ERROR_4} | {IMPACT_4} | {AUTO_FIX_4} | `{COMMAND_4}` |
| 5 | {ERROR_5} | {IMPACT_5} | {AUTO_FIX_5} | `{COMMAND_5}` |

---

## Recommended Actions

### Immediate (Fix Now)
1. {IMMEDIATE_ACTION_1}
2. {IMMEDIATE_ACTION_2}
3. {IMMEDIATE_ACTION_3}

### Short-term (Fix Within 24h)
1. {SHORT_TERM_ACTION_1}
2. {SHORT_TERM_ACTION_2}

### Long-term (Preventive)
1. {LONG_TERM_ACTION_1}
2. {LONG_TERM_ACTION_2}

---

## Auto-Fix Summary

**Total Auto-Fixable Errors:** {AUTO_FIX_COUNT}
**Safe Auto-Fixes:** {SAFE_COUNT}
**Moderate Auto-Fixes:** {MODERATE_COUNT} (require confirmation)
**Risky Auto-Fixes:** {RISKY_COUNT} (require manual review)

**Batch Fix Commands:**
```bash
# Fix all safe issues
python3 scripts/error-fixer.py --fix-all-safe

# Fix moderate issues with confirmation
python3 scripts/error-fixer.py --auto-fix-moderate --interactive

# View what would be fixed
python3 scripts/error-fixer.py --fix-all-safe --dry-run
```

---

## Next Steps

1. Review errors by priority (Critical → High → Medium)
2. Run auto-fix for safe issues: `python3 scripts/error-fixer.py --fix-all-safe`
3. Address manual fixes following reference guides
4. Re-run diagnostics: `python3 scripts/enhanced-doctor.py`
5. Monitor logs: `openclaw logs --follow --level error`

---

## Additional Resources

- [Error Catalog](../references/error-catalog.md) - All error types
- [Troubleshooting Workflow](../references/troubleshooting-workflow.md) - Decision trees
- [Auto-Fix Capabilities](../references/auto-fix-capabilities.md) - Fix details
- [Diagnostic Commands](../references/diagnostic-commands.md) - CLI reference

**Category-Specific Guides:**
- [Authentication Errors](../references/authentication-errors.md)
- [Rate Limiting Errors](../references/rate-limiting-errors.md)
- [Gateway Errors](../references/gateway-errors.md)
- [Channel Errors](../references/channel-errors.md)
- [Sandbox Errors](../references/sandbox-errors.md)
- [Configuration Errors](../references/configuration-errors.md)
- [Installation Errors](../references/installation-errors.md)

---

## Support Information

**Report Generated By:** OpenClaw Doctor Pro v{DOCTOR_VERSION}
**Report Location:** {REPORT_PATH}

For additional help:
- GitHub Issues: https://github.com/openclaw/openclaw/issues
- Community Discord: https://discord.gg/openclaw
- Documentation: https://docs.openclaw.io

**Share this report when seeking support.**

### templates/recommendation-report.md

# OpenClaw Skill Recommendation Report

**Generated:** {TIMESTAMP}
**Report ID:** {REPORT_ID}
**OpenClaw Version:** {VERSION}

---

## Configuration Summary

**Gateway Status:** {GATEWAY_STATUS}
**Installation Type:** {INSTALL_TYPE}
**Primary Use Case:** {USE_CASE}

**Enabled Channels:**
- {ENABLED_CHANNELS_LIST}

**Active AI Providers:**
- {ACTIVE_PROVIDERS_LIST}

**Sandbox Status:** {SANDBOX_STATUS}

---

## Channel Detection

### WhatsApp {WHATSAPP_STATUS}
{WHATSAPP_DETAILS}

**Recommended Skills:**
- `whatsapp-media-handler` - Handle images, videos, documents
- `message-formatter` - Rich text formatting
- `qr-code-generator` - Generate QR codes
- `auto-responder` - Automated message responses
- `translation-tool` - Multi-language support

### Telegram {TELEGRAM_STATUS}
{TELEGRAM_DETAILS}

**Recommended Skills:**
- `telegram-bot-ui` - Interactive keyboards and buttons
- `inline-query-handler` - Inline search functionality
- `poll-creator` - Create and manage polls
- `file-sharing` - Advanced file management
- `telegram-analytics` - Bot usage analytics

### Discord {DISCORD_STATUS}
{DISCORD_DETAILS}

**Recommended Skills:**
- `discord-embed-builder` - Rich embed messages
- `slash-commands-pro` - Advanced slash commands
- `role-manager` - Automated role assignment
- `moderation-tools` - Channel moderation
- `discord-voice` - Voice channel integration

### Slack {SLACK_STATUS}
{SLACK_DETAILS}

**Recommended Skills:**
- `slack-workflows` - Workflow automation
- `block-kit-builder` - Interactive messages
- `standup-bot` - Daily standups
- `slack-analytics` - Workspace insights
- `notification-manager` - Smart notifications

### Signal {SIGNAL_STATUS}
{SIGNAL_DETAILS}

**Recommended Skills:**
- `signal-groups` - Group management
- `signal-media` - Media handling
- `privacy-tools` - Enhanced privacy features

---

## Use Case Analysis

**Detected Use Cases:**
1. {USE_CASE_1}
2. {USE_CASE_2}
3. {USE_CASE_3}

### For {USE_CASE_1}

**Essential Skills:**
| Skill | Description | Rating | Installs |
|-------|-------------|--------|----------|
| {SKILL_1} | {DESC_1} | {RATING_1} | {INSTALLS_1} |
| {SKILL_2} | {DESC_2} | {RATING_2} | {INSTALLS_2} |
| {SKILL_3} | {DESC_3} | {RATING_3} | {INSTALLS_3} |

**Suggested Skills:**
| Skill | Description | Rating | Installs |
|-------|-------------|--------|----------|
| {SKILL_4} | {DESC_4} | {RATING_4} | {INSTALLS_4} |
| {SKILL_5} | {DESC_5} | {RATING_5} | {INSTALLS_5} |

---

## Category Recommendations

### AI & Machine Learning
{AI_SKILLS_RECOMMENDATION}

**Top Picks:**
- **image-generator-pro** (⭐ 4.8) - Multi-provider image generation
- **text-embeddings** (⭐ 4.6) - Text embedding generation
- **sentiment-analyzer** (⭐ 4.5) - Real-time sentiment analysis
- **translation-ai** (⭐ 4.7) - Neural machine translation

### Automation
{AUTOMATION_SKILLS_RECOMMENDATION}

**Top Picks:**
- **workflow-builder** (⭐ 4.7) - Visual workflow automation
- **scheduler-pro** (⭐ 4.6) - Advanced task scheduling
- **batch-processor** (⭐ 4.4) - Batch operations
- **trigger-manager** (⭐ 4.5) - Event-based triggers

### Utilities
{UTILITIES_SKILLS_RECOMMENDATION}

**Top Picks:**
- **pdf-toolkit** (⭐ 4.9) - Complete PDF manipulation
- **image-optimizer** (⭐ 4.7) - Image compression
- **file-converter** (⭐ 4.6) - Multi-format conversion
- **qr-code-tools** (⭐ 4.5) - QR generation/scanning

### Integrations
{INTEGRATIONS_SKILLS_RECOMMENDATION}

**Top Picks:**
- **google-workspace** (⭐ 4.6) - Google Workspace integration
- **github-integration** (⭐ 4.8) - GitHub automation
- **zapier-bridge** (⭐ 4.4) - Zapier compatibility
- **webhook-manager** (⭐ 4.5) - Webhook handling

---

## Install Commands

### Quick Install (Top Recommended)
```bash
openclaw skills install \
  whatsapp-media-handler \
  message-formatter \
  auto-responder \
  image-generator-pro \
  pdf-toolkit
```

### Essential Skills by Category

**AI Skills:**
```bash
openclaw skills install image-generator-pro text-embeddings sentiment-analyzer
```

**Automation Skills:**
```bash
openclaw skills install workflow-builder scheduler-pro trigger-manager
```

**Utility Skills:**
```bash
openclaw skills install pdf-toolkit image-optimizer file-converter
```

**Integration Skills:**
```bash
openclaw skills install google-workspace github-integration webhook-manager
```

### Full Installation (All Recommended)
```bash
openclaw skills install \
  whatsapp-media-handler message-formatter qr-code-generator auto-responder \
  translation-tool telegram-bot-ui inline-query-handler poll-creator \
  discord-embed-builder slack-workflows image-generator-pro text-embeddings \
  workflow-builder pdf-toolkit image-optimizer google-workspace
```

---

## Skill Compatibility Matrix

| Skill | WhatsApp | Telegram | Discord | Slack | Signal |
|-------|----------|----------|---------|-------|--------|
| whatsapp-media-handler | ✓ | - | - | - | - |
| telegram-bot-ui | - | ✓ | - | - | - |
| discord-embed-builder | - | - | ✓ | - | - |
| slack-workflows | - | - | - | ✓ | - |
| image-generator-pro | ✓ | ✓ | ✓ | ✓ | ✓ |
| pdf-toolkit | ✓ | ✓ | ✓ | ✓ | ✓ |
| auto-responder | ✓ | ✓ | ✓ | ✓ | ✓ |
| translation-tool | ✓ | ✓ | ✓ | ✓ | ✓ |

---

## Current Skills Analysis

### Installed Skills ({INSTALLED_COUNT})
{INSTALLED_SKILLS_LIST}

### Outdated Skills ({OUTDATED_COUNT})
{OUTDATED_SKILLS_LIST}

**Update Command:**
```bash
openclaw skills update
```

### Missing Dependencies ({MISSING_DEPS_COUNT})
{MISSING_DEPS_LIST}

**Fix Command:**
```bash
openclaw skills install-deps --all
```

---

## Popular Skills in Your Category

Based on similar OpenClaw configurations:

| Rank | Skill | Category | Rating | Users Like You |
|------|-------|----------|--------|----------------|
| 1 | {POPULAR_1} | {CAT_1} | {RATING_1} | {PERCENT_1}% |
| 2 | {POPULAR_2} | {CAT_2} | {RATING_2} | {PERCENT_2}% |
| 3 | {POPULAR_3} | {CAT_3} | {RATING_3} | {PERCENT_3}% |
| 4 | {POPULAR_4} | {CAT_4} | {RATING_4} | {PERCENT_4}% |
| 5 | {POPULAR_5} | {CAT_5} | {RATING_5} | {PERCENT_5}% |

---

## Trending Skills (This Week)

| Skill | Category | Rating | Growth |
|-------|----------|--------|--------|
| {TRENDING_1} | {TCAT_1} | {TRATING_1} | +{GROWTH_1}% |
| {TRENDING_2} | {TCAT_2} | {TRATING_2} | +{GROWTH_2}% |
| {TRENDING_3} | {TCAT_3} | {TRATING_3} | +{GROWTH_3}% |

---

## Skill Bundles

### Customer Support Bundle
Perfect for customer service automation:
```bash
openclaw skills install \
  auto-responder \
  sentiment-analyzer \
  translation-tool \
  ticket-manager \
  knowledge-base
```

**Estimated Setup Time:** 15 minutes
**Combined Rating:** ⭐ 4.6/5.0

### Content Creation Bundle
For content generation and management:
```bash
openclaw skills install \
  image-generator-pro \
  text-generator \
  pdf-toolkit \
  image-optimizer \
  watermark-tool
```

**Estimated Setup Time:** 10 minutes
**Combined Rating:** ⭐ 4.7/5.0

### Automation Bundle
Complete workflow automation:
```bash
openclaw skills install \
  workflow-builder \
  scheduler-pro \
  trigger-manager \
  webhook-manager \
  batch-processor
```

**Estimated Setup Time:** 20 minutes
**Combined Rating:** ⭐ 4.5/5.0

### Integration Bundle
Connect with external services:
```bash
openclaw skills install \
  google-workspace \
  github-integration \
  slack-connector \
  zapier-bridge \
  api-gateway
```

**Estimated Setup Time:** 25 minutes
**Combined Rating:** ⭐ 4.6/5.0

---

## Configuration Suggestions

### Recommended Config Updates

**For better skill performance:**
```yaml
skills:
  autoUpdate: true
  updateCheck: "daily"
  parallelExecution: true
  maxConcurrent: 5
```

**For enhanced features:**
```yaml
ai:
  providers:
    openai:
      model: "gpt-4"  # Better for complex skills

sandbox:
  memory:
    limit: "2GB"  # More memory for heavy skills
  timeout:
    execution: 300000  # 5 minutes for long tasks
```

---

## Estimated Resource Impact

### After Installing Recommended Skills

**Storage:**
- Current: {CURRENT_STORAGE}
- After Install: {ESTIMATED_STORAGE}
- Increase: +{STORAGE_INCREASE}

**Memory Usage:**
- Current: {CURRENT_MEMORY}
- Estimated Peak: {ESTIMATED_MEMORY}
- Increase: +{MEMORY_INCREASE}

**Startup Time:**
- Current: {CURRENT_STARTUP}s
- After Install: {ESTIMATED_STARTUP}s
- Increase: +{STARTUP_INCREASE}s

---

## Next Steps

1. **Review Recommendations**
   - Read skill descriptions
   - Check ratings and install counts
   - Review compatibility with your channels

2. **Install Essential Skills**
   ```bash
   openclaw skills install {TOP_3_SKILLS}
   ```

3. **Configure Skills**
   ```bash
   openclaw skills config {SKILL_NAME} show
   openclaw skills config {SKILL_NAME} set {KEY} {VALUE}
   ```

4. **Test Skills**
   ```bash
   openclaw skills run {SKILL_NAME} --help
   openclaw skills run {SKILL_NAME} {ARGS}
   ```

5. **Monitor Performance**
   ```bash
   openclaw status --metrics
   openclaw skills check
   ```

6. **Schedule Updates**
   ```bash
   # Check weekly for updates
   openclaw skills update --schedule "0 2 * * 0"
   ```

---

## Resources

### Skill Documentation
- [ClawHub Integration Guide](../references/clawhub-integration.md)
- [Skill Management Commands](../references/diagnostic-commands.md#skill-management-clawhub)

### Browse Skills
```bash
# Search by category
openclaw skills browse --category ai

# Search by keyword
openclaw skills search "automation"

# Popular skills
openclaw skills popular --top 20
```

### Get Updates
```bash
# Check for skill updates
openclaw skills check-updates

# Update all skills
openclaw skills update

# Update specific skill
openclaw skills update {SKILL_NAME}
```

---

## Support

**Report Generated By:** OpenClaw Doctor Pro v{DOCTOR_VERSION}
**Recommendation Engine:** v{ENGINE_VERSION}
**Report Location:** {REPORT_PATH}

For skill-specific help:
- Skill README: `openclaw skills readme {SKILL_NAME}`
- Skill Documentation: `openclaw skills info {SKILL_NAME}`
- ClawHub: https://hub.openclaw.io

**Keep this report for future reference.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phenixstar",
  "slug": "openclaw-doctor-pro",
  "displayName": "Oc",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770517310439,
    "commit": "https://github.com/openclaw/skills/commit/f72491181400da181650802ef2ede5553445e7fd"
  },
  "history": []
}
```

### data/complementary-skills.json

```json
{
  "version": "1.0.0",
  "updated": "2026-02-08",
  "relationships": [
    {
      "skill_slug": "openclaw-doctor-pro",
      "complements": [
        {
          "skill_slug": "debug-pro",
          "category": "diagnostics",
          "priority": "HIGH",
          "integration_type": "error_diagnosis",
          "reason": "Interactive debugging for complex errors",
          "benefit": "Step through code execution interactively",
          "trigger_conditions": ["auto_fix_failed", "complex_error"]
        },
        {
          "skill_slug": "docker-essentials",
          "category": "diagnostics",
          "priority": "HIGH",
          "integration_type": "container_diagnostics",
          "reason": "Container diagnostics for sandbox errors",
          "benefit": "Deep container inspection and troubleshooting",
          "trigger_conditions": ["sandbox_error", "container_timeout"]
        },
        {
          "skill_slug": "cognitive-memory",
          "category": "diagnostics",
          "priority": "HIGH",
          "integration_type": "pattern_tracking",
          "reason": "Track historical error patterns",
          "benefit": "Remember past fixes and solutions",
          "trigger_conditions": ["repeated_error", "learning_opportunity"]
        },
        {
          "skill_slug": "evolver",
          "category": "recovery",
          "priority": "HIGH",
          "integration_type": "fix_evolution",
          "reason": "Auto-evolve fix recipes based on success rates",
          "benefit": "Auto-refine recipes based on outcomes",
          "trigger_conditions": ["fix_applied", "success_rate_tracking"]
        },
        {
          "skill_slug": "workflow-builder",
          "category": "recovery",
          "priority": "HIGH",
          "integration_type": "recovery_workflows",
          "reason": "Build complex multi-step recovery workflows",
          "benefit": "Create reusable automated workflows",
          "trigger_conditions": ["multi_step_fix_needed", "conditional_logic"]
        },
        {
          "skill_slug": "multi-agent",
          "category": "recovery",
          "priority": "HIGH",
          "integration_type": "parallel_recovery",
          "reason": "Coordinate parallel recovery tasks",
          "benefit": "Run multiple diagnostics simultaneously",
          "trigger_conditions": ["multi_channel_error", "parallel_diagnostics"]
        },
        {
          "skill_slug": "registry-broker-skills",
          "category": "recommendations",
          "priority": "HIGH",
          "integration_type": "registry_integration",
          "reason": "Enhanced skill registry integration",
          "benefit": "Better skill discovery and management",
          "trigger_conditions": ["skill_search", "dependency_check"]
        },
        {
          "skill_slug": "github",
          "category": "integrations",
          "priority": "HIGH",
          "integration_type": "issue_tracking",
          "reason": "Auto-create GitHub issues for unresolved errors",
          "benefit": "Track unresolved errors as issues",
          "trigger_conditions": ["unresolved_error", "new_error_pattern"]
        },
        {
          "skill_slug": "slack-integration",
          "category": "integrations",
          "priority": "HIGH",
          "integration_type": "team_notifications",
          "reason": "Alert teams about critical errors",
          "benefit": "Alert team immediately on critical errors",
          "trigger_conditions": ["critical_error", "team_notification"]
        },
        {
          "skill_slug": "discord-bot",
          "category": "integrations",
          "priority": "HIGH",
          "integration_type": "community_support",
          "reason": "Community support channel notifications",
          "benefit": "Get help from OpenClaw community",
          "trigger_conditions": ["community_help_needed", "share_fix"]
        }
      ]
    }
  ],
  "categories": {
    "diagnostics": [
      "debug-pro",
      "docker-essentials",
      "cognitive-memory",
      "git-workflows",
      "cli-utilities",
      "data-analytics"
    ],
    "recovery": [
      "evolver",
      "workflow-builder",
      "multi-agent",
      "auto-responder",
      "backup-restore",
      "state-management",
      "resilience-patterns",
      "health-fitness"
    ],
    "recommendations": [
      "registry-broker-skills",
      "cognitive-memory",
      "data-analytics",
      "ab-testing",
      "benchmark-suite",
      "skill-testing"
    ],
    "integrations": [
      "github",
      "slack-integration",
      "discord-bot",
      "email-smtp",
      "webhook-relay",
      "ci-cd-pipeline",
      "gitlab"
    ]
  }
}
```

### data/error-patterns.json

```json
{
  "version": "1.0.0",
  "patterns": [
    {
      "id": "auth-001",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(unauthorized|invalid.*api.*key|authentication.*failed|401)",
      "severity": "critical",
      "title": "Authentication Failed",
      "description": "API key is missing, invalid, or expired",
      "causes": ["Invalid API key", "Expired token", "Wrong provider configured"],
      "fix_steps": ["Verify API key in openclaw.json", "Check environment variables", "Run: openclaw models auth setup-token"],
      "fix_recipe_id": "fix-auth-key",
      "related_codes": ["INVALID_REQUEST"],
      "doc_url": "https://docs.openclaw.ai/configuration/auth"
    },
    {
      "id": "auth-002",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(missing.*anthropic.*api.*key|ANTHROPIC_API_KEY.*not.*set|anthropic.*authentication)",
      "severity": "critical",
      "title": "Missing Anthropic API Key",
      "description": "ANTHROPIC_API_KEY environment variable is not set",
      "causes": ["Environment variable not set", "API key not configured in openclaw.json", "Wrong environment file loaded"],
      "fix_steps": ["Set ANTHROPIC_API_KEY environment variable", "Add key to .env file", "Run: openclaw models auth setup-token --provider anthropic"],
      "fix_recipe_id": "fix-auth-env",
      "related_codes": ["INVALID_REQUEST"],
      "doc_url": "https://docs.openclaw.ai/providers/anthropic"
    },
    {
      "id": "auth-003",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(missing.*openai.*api.*key|OPENAI_API_KEY.*not.*set|openai.*authentication)",
      "severity": "critical",
      "title": "Missing OpenAI API Key",
      "description": "OPENAI_API_KEY environment variable is not set",
      "causes": ["Environment variable not set", "API key not configured in openclaw.json", "Wrong environment file loaded"],
      "fix_steps": ["Set OPENAI_API_KEY environment variable", "Add key to .env file", "Run: openclaw models auth setup-token --provider openai"],
      "fix_recipe_id": "fix-auth-env",
      "related_codes": ["INVALID_REQUEST"],
      "doc_url": "https://docs.openclaw.ai/providers/openai"
    },
    {
      "id": "auth-004",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(token.*expired|jwt.*expired|session.*expired|expired.*credentials)",
      "severity": "high",
      "title": "Token Expired",
      "description": "Authentication token has expired and needs renewal",
      "causes": ["Token TTL exceeded", "Long-running session", "Clock skew"],
      "fix_steps": ["Refresh authentication token", "Re-authenticate with provider", "Run: openclaw models auth setup-token"],
      "fix_recipe_id": "fix-auth-key",
      "related_codes": ["TOKEN_EXPIRED"],
      "doc_url": "https://docs.openclaw.ai/configuration/auth"
    },
    {
      "id": "auth-005",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(provider.*auth.*fail|api.*provider.*unauthorized|provider.*credentials.*invalid)",
      "severity": "critical",
      "title": "Provider Authentication Failure",
      "description": "AI provider rejected authentication credentials",
      "causes": ["Invalid provider API key", "Provider account suspended", "IP restriction on API key", "Wrong API endpoint"],
      "fix_steps": ["Verify provider API key is valid", "Check provider account status", "Review IP whitelist settings", "Test API key directly with provider"],
      "fix_recipe_id": "fix-auth-key",
      "related_codes": ["PROVIDER_AUTH_FAILED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/providers"
    },
    {
      "id": "auth-006",
      "category": "authentication",
      "code": "403",
      "pattern": "(?i)(gateway.*token.*mismatch|invalid.*gateway.*token|gateway.*unauthorized)",
      "severity": "high",
      "title": "Gateway Token Mismatch",
      "description": "Gateway authentication token does not match configured value",
      "causes": ["Token mismatch between client and gateway", "Gateway token changed but not updated in channels", "Multiple gateway instances with different tokens"],
      "fix_steps": ["Verify GATEWAY_TOKEN in openclaw.json", "Update channel configurations with correct token", "Restart gateway after token change"],
      "fix_recipe_id": "fix-gateway-restart",
      "related_codes": ["FORBIDDEN"],
      "doc_url": "https://docs.openclaw.ai/gateway/security"
    },
    {
      "id": "auth-007",
      "category": "authentication",
      "code": "401",
      "pattern": "(?i)(api.*key.*revoked|credentials.*revoked|access.*revoked)",
      "severity": "critical",
      "title": "API Key Revoked",
      "description": "API key has been revoked by the provider",
      "causes": ["Manual key revocation", "Security incident", "Policy violation", "Billing issue"],
      "fix_steps": ["Generate new API key from provider dashboard", "Update openclaw.json with new key", "Run: openclaw models auth setup-token"],
      "fix_recipe_id": "fix-auth-key",
      "related_codes": ["INVALID_REQUEST"],
      "doc_url": "https://docs.openclaw.ai/configuration/auth"
    },
    {
      "id": "rate-001",
      "category": "rate-limiting",
      "code": "429",
      "pattern": "(?i)(rate.*limit.*exceed|too.*many.*requests|429|quota.*exceed)",
      "severity": "high",
      "title": "Rate Limit Exceeded",
      "description": "API request rate limit has been exceeded",
      "causes": ["Too many requests in short time", "Insufficient quota", "Shared rate limit across multiple instances"],
      "fix_steps": ["Wait before retrying", "Implement request throttling", "Increase rate limit with provider", "Distribute load across multiple API keys"],
      "fix_recipe_id": "fix-rate-wait",
      "related_codes": ["RATE_LIMITED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/rate-limits"
    },
    {
      "id": "rate-002",
      "category": "rate-limiting",
      "code": "429",
      "pattern": "(?i)(daily.*limit.*reach|quota.*exhausted|usage.*limit)",
      "severity": "critical",
      "title": "Daily Quota Exhausted",
      "description": "Daily API usage quota has been exhausted",
      "causes": ["High usage volume", "Quota tier too low", "Unexpected usage spike"],
      "fix_steps": ["Wait for quota reset (usually midnight UTC)", "Upgrade provider plan", "Monitor usage with openclaw stats", "Implement usage alerts"],
      "fix_recipe_id": "fix-rate-wait",
      "related_codes": ["QUOTA_EXCEEDED"],
      "doc_url": "https://docs.openclaw.ai/monitoring/usage"
    },
    {
      "id": "rate-003",
      "category": "rate-limiting",
      "code": "429",
      "pattern": "(?i)(concurrent.*request.*limit|max.*concurrent|parallel.*limit)",
      "severity": "medium",
      "title": "Concurrent Request Limit",
      "description": "Maximum concurrent requests limit exceeded",
      "causes": ["Too many parallel requests", "Agent spawning too many concurrent tasks", "Channel flooding"],
      "fix_steps": ["Reduce concurrent request limit in openclaw.json", "Implement request queuing", "Add rate limiting per channel"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["CONCURRENT_LIMIT"],
      "doc_url": "https://docs.openclaw.ai/configuration/performance"
    },
    {
      "id": "rate-004",
      "category": "rate-limiting",
      "code": "429",
      "pattern": "(?i)(provider.*throttling|provider.*rate.*limit|api.*throttled)",
      "severity": "high",
      "title": "Provider Throttling",
      "description": "AI provider is actively throttling requests",
      "causes": ["Provider-side rate limiting", "Account tier limitations", "Unusual traffic pattern detected"],
      "fix_steps": ["Implement exponential backoff", "Reduce request frequency", "Contact provider support", "Upgrade account tier"],
      "fix_recipe_id": "fix-rate-wait",
      "related_codes": ["PROVIDER_THROTTLED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/providers"
    },
    {
      "id": "rate-005",
      "category": "rate-limiting",
      "code": "429",
      "pattern": "(?i)(retry.*after|backoff|cooldown.*period)",
      "severity": "medium",
      "title": "Retry After Period",
      "description": "Request must wait for specified retry period",
      "causes": ["Recent rate limit violation", "Provider cooldown period", "Temporary throttling"],
      "fix_steps": ["Wait for Retry-After header duration", "Implement exponential backoff strategy", "Check openclaw logs for retry timing"],
      "fix_recipe_id": "fix-rate-wait",
      "related_codes": ["RETRY_AFTER"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/rate-limits"
    },
    {
      "id": "net-001",
      "category": "network",
      "code": "502",
      "pattern": "(?i)(502.*bad.*gateway|bad.*gateway|upstream.*error)",
      "severity": "high",
      "title": "Bad Gateway Error",
      "description": "Gateway received invalid response from upstream server",
      "causes": ["Provider API down", "Network routing issue", "Timeout from provider", "Proxy misconfiguration"],
      "fix_steps": ["Check provider status page", "Verify network connectivity", "Check openclaw gateway logs", "Test direct API access"],
      "fix_recipe_id": "fix-gateway-restart",
      "related_codes": ["BAD_GATEWAY"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/network"
    },
    {
      "id": "net-002",
      "category": "network",
      "code": "ETIMEDOUT",
      "pattern": "(?i)(connection.*timeout|ETIMEDOUT|request.*timeout|timed.*out)",
      "severity": "high",
      "title": "Connection Timeout",
      "description": "Network connection timed out before completing",
      "causes": ["Slow network connection", "Provider API latency", "Firewall blocking", "DNS resolution slow"],
      "fix_steps": ["Check internet connectivity", "Increase timeout in openclaw.json", "Verify firewall settings", "Test DNS resolution"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["TIMEOUT"],
      "doc_url": "https://docs.openclaw.ai/configuration/network"
    },
    {
      "id": "net-003",
      "category": "network",
      "code": "ENOTFOUND",
      "pattern": "(?i)(ENOTFOUND|dns.*resolution.*fail|host.*not.*found|name.*resolution)",
      "severity": "high",
      "title": "DNS Resolution Failed",
      "description": "Unable to resolve hostname to IP address",
      "causes": ["DNS server unreachable", "Invalid hostname", "Network configuration issue", "DNS cache poisoning"],
      "fix_steps": ["Check DNS server configuration", "Try alternative DNS (8.8.8.8)", "Flush DNS cache", "Verify hostname spelling"],
      "fix_recipe_id": "fix-network-dns",
      "related_codes": ["DNS_ERROR"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/network"
    },
    {
      "id": "net-004",
      "category": "network",
      "code": "ECONNREFUSED",
      "pattern": "(?i)(ECONNREFUSED|connection.*refused|refused.*to.*connect)",
      "severity": "critical",
      "title": "Connection Refused",
      "description": "Target server actively refused the connection",
      "causes": ["Service not running", "Wrong port number", "Firewall blocking", "Service crashed"],
      "fix_steps": ["Verify service is running", "Check port number in configuration", "Review firewall rules", "Check service logs"],
      "fix_recipe_id": "fix-gateway-restart",
      "related_codes": ["CONNECTION_REFUSED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/network"
    },
    {
      "id": "net-005",
      "category": "network",
      "code": "SSL_ERROR",
      "pattern": "(?i)(ssl.*error|tls.*handshake.*fail|certificate.*invalid|CERT_.*ERROR)",
      "severity": "high",
      "title": "SSL/TLS Error",
      "description": "SSL/TLS connection failed due to certificate or handshake issue",
      "causes": ["Invalid SSL certificate", "Expired certificate", "Certificate chain broken", "TLS version mismatch"],
      "fix_steps": ["Update system CA certificates", "Check certificate validity", "Verify TLS version support", "Disable SSL verification temporarily for testing (not production)"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["SSL_ERROR"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/ssl"
    },
    {
      "id": "net-006",
      "category": "network",
      "code": "PROXY_ERROR",
      "pattern": "(?i)(proxy.*error|proxy.*connect.*fail|proxy.*timeout|proxy.*auth)",
      "severity": "medium",
      "title": "Proxy Connection Issue",
      "description": "Failed to connect through configured proxy",
      "causes": ["Proxy server down", "Proxy authentication failed", "Proxy misconfiguration", "Proxy timeout"],
      "fix_steps": ["Verify proxy server is running", "Check proxy credentials", "Test direct connection (disable proxy)", "Review proxy configuration"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["PROXY_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/proxy"
    },
    {
      "id": "net-007",
      "category": "network",
      "code": "503",
      "pattern": "(?i)(503.*service.*unavailable|api.*endpoint.*unreachable|provider.*unavailable)",
      "severity": "critical",
      "title": "API Endpoint Unreachable",
      "description": "API endpoint is unavailable or unreachable",
      "causes": ["Provider maintenance", "Provider outage", "Network path blocked", "Load balancer issue"],
      "fix_steps": ["Check provider status page", "Wait and retry", "Verify network path to endpoint", "Switch to backup provider if configured"],
      "fix_recipe_id": "fix-gateway-restart",
      "related_codes": ["SERVICE_UNAVAILABLE"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/providers"
    },
    {
      "id": "cfg-001",
      "category": "configuration",
      "code": "CONFIG_ERROR",
      "pattern": "(?i)(invalid.*json|json.*parse.*error|malformed.*json|unexpected.*token)",
      "severity": "critical",
      "title": "Invalid JSON Configuration",
      "description": "Configuration file contains invalid JSON syntax",
      "causes": ["Missing comma", "Trailing comma", "Unclosed bracket", "Invalid escape sequence"],
      "fix_steps": ["Validate JSON with jsonlint", "Check for syntax errors in openclaw.json", "Run: openclaw doctor --fix", "Restore from backup if available"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["PARSE_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/format"
    },
    {
      "id": "cfg-002",
      "category": "configuration",
      "code": "CONFIG_ERROR",
      "pattern": "(?i)(missing.*required.*field|required.*property|field.*is.*required)",
      "severity": "high",
      "title": "Missing Required Configuration Field",
      "description": "Required configuration field is missing from openclaw.json",
      "causes": ["Incomplete configuration", "Corrupted config file", "Migration from old version"],
      "fix_steps": ["Review required fields in documentation", "Run: openclaw doctor", "Regenerate config with: openclaw init", "Check config schema"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["VALIDATION_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/schema"
    },
    {
      "id": "cfg-003",
      "category": "configuration",
      "code": "CONFIG_ERROR",
      "pattern": "(?i)(unknown.*channel|channel.*not.*found|invalid.*channel.*type)",
      "severity": "high",
      "title": "Unknown Channel Type",
      "description": "Configured channel type is not recognized",
      "causes": ["Typo in channel type", "Unsupported channel", "Missing channel plugin", "Wrong channel name"],
      "fix_steps": ["Check channel type spelling", "Verify supported channels: whatsapp, telegram, discord, slack", "Install required channel plugin", "Review channel configuration"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["UNKNOWN_CHANNEL"],
      "doc_url": "https://docs.openclaw.ai/channels/overview"
    },
    {
      "id": "cfg-004",
      "category": "configuration",
      "code": "CONFIG_ERROR",
      "pattern": "(?i)(invalid.*port|port.*out.*of.*range|port.*must.*be.*number)",
      "severity": "medium",
      "title": "Invalid Port Configuration",
      "description": "Configured port number is invalid",
      "causes": ["Port number not an integer", "Port out of range (1-65535)", "Reserved port number"],
      "fix_steps": ["Set port to valid range 1-65535", "Use port > 1024 for non-root", "Change to available port", "Update GATEWAY_PORT in openclaw.json"],
      "fix_recipe_id": "fix-port-change",
      "related_codes": ["INVALID_PORT"],
      "doc_url": "https://docs.openclaw.ai/configuration/gateway"
    },
    {
      "id": "cfg-005",
      "category": "configuration",
      "code": "SCHEMA_ERROR",
      "pattern": "(?i)(schema.*validation.*fail|validation.*error|does.*not.*match.*schema)",
      "severity": "high",
      "title": "Schema Validation Failed",
      "description": "Configuration does not match expected schema",
      "causes": ["Wrong data type", "Invalid value", "Missing nested property", "Extra unknown fields"],
      "fix_steps": ["Run: openclaw doctor --fix", "Compare with schema documentation", "Validate against JSON schema", "Check for deprecated fields"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["VALIDATION_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/schema"
    },
    {
      "id": "cfg-006",
      "category": "configuration",
      "code": "CONFIG_ERROR",
      "pattern": "(?i)(deprecated.*config|config.*key.*deprecated|obsolete.*setting)",
      "severity": "low",
      "title": "Deprecated Configuration Key",
      "description": "Configuration uses deprecated or obsolete keys",
      "causes": ["Old configuration format", "Migrated from previous version", "Outdated documentation"],
      "fix_steps": ["Review deprecation warnings", "Update to new configuration keys", "Run: openclaw doctor --fix", "Check migration guide"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["DEPRECATED"],
      "doc_url": "https://docs.openclaw.ai/migration"
    },
    {
      "id": "chan-001",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(whatsapp.*not.*link|whatsapp.*qr.*code|NOT_LINKED|scan.*qr.*code)",
      "severity": "high",
      "title": "WhatsApp Not Linked - QR Scan Required",
      "description": "WhatsApp channel requires QR code scanning to link device",
      "causes": ["New WhatsApp channel setup", "Session expired", "Device unlinked", "Credentials cleared"],
      "fix_steps": ["Run: openclaw channels whatsapp scan", "Scan QR code with WhatsApp mobile app", "Wait for connection confirmation", "Restart gateway after linking"],
      "fix_recipe_id": "fix-channel-whatsapp-relink",
      "related_codes": ["NOT_LINKED"],
      "doc_url": "https://docs.openclaw.ai/channels/whatsapp"
    },
    {
      "id": "chan-002",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(telegram.*invalid.*token|telegram.*bot.*token|telegram.*auth.*fail)",
      "severity": "critical",
      "title": "Telegram Invalid Bot Token",
      "description": "Telegram bot token is invalid or missing",
      "causes": ["Wrong bot token", "Token not set in configuration", "Bot deleted by BotFather", "Token revoked"],
      "fix_steps": ["Get valid token from @BotFather on Telegram", "Update TELEGRAM_BOT_TOKEN in openclaw.json", "Run: openclaw channels telegram setup", "Verify token format"],
      "fix_recipe_id": "fix-channel-telegram-token",
      "related_codes": ["INVALID_TOKEN"],
      "doc_url": "https://docs.openclaw.ai/channels/telegram"
    },
    {
      "id": "chan-003",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(discord.*bot.*permission|discord.*missing.*intent|discord.*unauthorized)",
      "severity": "high",
      "title": "Discord Bot Missing Permissions",
      "description": "Discord bot lacks required permissions or intents",
      "causes": ["Missing MESSAGE_CONTENT intent", "Insufficient bot permissions", "Bot not invited to server", "Role hierarchy issue"],
      "fix_steps": ["Enable MESSAGE_CONTENT intent in Discord Developer Portal", "Re-invite bot with correct permissions", "Check bot role permissions in server", "Verify bot token"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["PERMISSION_DENIED"],
      "doc_url": "https://docs.openclaw.ai/channels/discord"
    },
    {
      "id": "chan-004",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(slack.*bolt.*connection|slack.*socket.*mode|slack.*app.*token)",
      "severity": "high",
      "title": "Slack Bolt Connection Failed",
      "description": "Slack Bolt app failed to establish socket mode connection",
      "causes": ["Invalid app token", "Socket mode not enabled", "Missing bot token", "Network issue"],
      "fix_steps": ["Enable Socket Mode in Slack app settings", "Verify SLACK_APP_TOKEN and SLACK_BOT_TOKEN", "Check app installation in workspace", "Review app manifest scopes"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["CONNECTION_ERROR"],
      "doc_url": "https://docs.openclaw.ai/channels/slack"
    },
    {
      "id": "chan-005",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(signal.*cli.*missing|signal.*not.*install|signal.*daemon)",
      "severity": "critical",
      "title": "Signal CLI Not Installed",
      "description": "Signal channel requires signal-cli to be installed",
      "causes": ["signal-cli not installed", "signal-cli not in PATH", "signal-cli daemon not running"],
      "fix_steps": ["Install signal-cli: brew install signal-cli (macOS) or apt install signal-cli (Linux)", "Start signal-cli daemon", "Register phone number", "Link device"],
      "fix_recipe_id": "fix-openclaw-install",
      "related_codes": ["DEPENDENCY_MISSING"],
      "doc_url": "https://docs.openclaw.ai/channels/signal"
    },
    {
      "id": "chan-006",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(imessage.*macos.*only|imessage.*not.*supported|imessage.*platform)",
      "severity": "high",
      "title": "iMessage Channel macOS Only",
      "description": "iMessage channel is only supported on macOS",
      "causes": ["Running on non-macOS platform", "Messages app not available", "Not logged into iCloud"],
      "fix_steps": ["Use macOS device for iMessage channel", "Ensure Messages app is installed and configured", "Sign in to iCloud", "Enable iMessage in Settings"],
      "fix_recipe_id": null,
      "related_codes": ["PLATFORM_UNSUPPORTED"],
      "doc_url": "https://docs.openclaw.ai/channels/imessage"
    },
    {
      "id": "chan-007",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(teams.*plugin.*required|teams.*not.*install|teams.*missing)",
      "severity": "medium",
      "title": "Microsoft Teams Plugin Required",
      "description": "Teams channel requires additional plugin installation",
      "causes": ["Teams plugin not installed", "Plugin version incompatible", "Plugin not activated"],
      "fix_steps": ["Install Teams plugin: pnpm add @openclaw/channel-teams", "Enable plugin in openclaw.json", "Configure Teams app credentials", "Restart gateway"],
      "fix_recipe_id": "fix-openclaw-install",
      "related_codes": ["PLUGIN_MISSING"],
      "doc_url": "https://docs.openclaw.ai/channels/teams"
    },
    {
      "id": "chan-008",
      "category": "channel",
      "code": "CHANNEL_ERROR",
      "pattern": "(?i)(pairing.*code.*expired|pairing.*timeout|link.*code.*invalid)",
      "severity": "medium",
      "title": "Pairing Code Expired",
      "description": "Channel pairing code has expired or is invalid",
      "causes": ["Timeout waiting for pairing", "Code already used", "Code manually entered incorrectly"],
      "fix_steps": ["Generate new pairing code", "Complete pairing within time limit", "Verify code entry is correct", "Check for typos"],
      "fix_recipe_id": "fix-channel-whatsapp-relink",
      "related_codes": ["PAIRING_FAILED"],
      "doc_url": "https://docs.openclaw.ai/channels/pairing"
    },
    {
      "id": "box-001",
      "category": "sandbox",
      "code": "SANDBOX_ERROR",
      "pattern": "(?i)(docker.*not.*running|docker.*daemon.*not.*start|cannot.*connect.*docker)",
      "severity": "critical",
      "title": "Docker Not Running",
      "description": "Docker daemon is not running or accessible",
      "causes": ["Docker daemon stopped", "Docker not installed", "Permission denied to Docker socket", "Docker Desktop not started"],
      "fix_steps": ["Start Docker daemon: systemctl start docker (Linux) or Docker Desktop (macOS/Windows)", "Verify Docker installation: docker --version", "Check Docker socket permissions", "Add user to docker group"],
      "fix_recipe_id": "fix-docker-start",
      "related_codes": ["DOCKER_NOT_RUNNING"],
      "doc_url": "https://docs.openclaw.ai/sandbox/docker"
    },
    {
      "id": "box-002",
      "category": "sandbox",
      "code": "SANDBOX_ERROR",
      "pattern": "(?i)(container.*oom|out.*of.*memory|memory.*limit.*exceed|killed.*oom)",
      "severity": "high",
      "title": "Container Out of Memory",
      "description": "Sandbox container exceeded memory limit and was killed",
      "causes": ["Memory-intensive operation", "Memory limit too low", "Memory leak in agent code", "Large file processing"],
      "fix_steps": ["Increase container memory limit in openclaw.json", "Optimize agent code for memory usage", "Monitor memory with: docker stats", "Reset sandbox container"],
      "fix_recipe_id": "fix-sandbox-reset",
      "related_codes": ["OOM_KILLED"],
      "doc_url": "https://docs.openclaw.ai/sandbox/limits"
    },
    {
      "id": "box-003",
      "category": "sandbox",
      "code": "SANDBOX_ERROR",
      "pattern": "(?i)(sandbox.*timeout|execution.*timeout|container.*timeout)",
      "severity": "medium",
      "title": "Sandbox Execution Timeout",
      "description": "Sandbox operation exceeded time limit",
      "causes": ["Long-running operation", "Infinite loop in code", "Timeout value too low", "Network delay"],
      "fix_steps": ["Increase sandbox timeout in openclaw.json", "Optimize agent code execution", "Check for infinite loops", "Review operation complexity"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["TIMEOUT"],
      "doc_url": "https://docs.openclaw.ai/sandbox/timeouts"
    },
    {
      "id": "box-004",
      "category": "sandbox",
      "code": "SANDBOX_ERROR",
      "pattern": "(?i)(permission.*denied.*sandbox|sandbox.*access.*denied|container.*permission)",
      "severity": "high",
      "title": "Sandbox Permission Denied",
      "description": "Permission denied when accessing sandbox resources",
      "causes": ["File permission issue", "SELinux blocking", "Volume mount permission", "User namespace mapping"],
      "fix_steps": ["Check volume mount permissions", "Review SELinux policies", "Verify Docker user mapping", "Run: ls -la on workspace directory"],
      "fix_recipe_id": "fix-permissions-fix",
      "related_codes": ["PERMISSION_DENIED"],
      "doc_url": "https://docs.openclaw.ai/sandbox/permissions"
    },
    {
      "id": "box-005",
      "category": "sandbox",
      "code": "SANDBOX_ERROR",
      "pattern": "(?i)(workspace.*mount.*fail|volume.*mount.*error|bind.*mount.*fail)",
      "severity": "high",
      "title": "Workspace Mount Failed",
      "description": "Failed to mount workspace directory into sandbox",
      "causes": ["Directory doesn't exist", "Permission denied", "Path too long", "Special characters in path"],
      "fix_steps": ["Verify workspace directory exists", "Check directory permissions", "Avoid special characters in path", "Use absolute path"],
      "fix_recipe_id": "fix-permissions-fix",
      "related_codes": ["MOUNT_ERROR"],
      "doc_url": "https://docs.openclaw.ai/sandbox/workspace"
    },
    {
      "id": "inst-001",
      "category": "installation",
      "code": "INSTALL_ERROR",
      "pattern": "(?i)(node.*version.*too.*old|node.*version.*require|node.*22.*require)",
      "severity": "critical",
      "title": "Node.js Version Too Old",
      "description": "Node.js version is below required minimum (v22)",
      "causes": ["Old Node.js installation", "Using system Node.js", "Wrong Node.js version active"],
      "fix_steps": ["Install Node.js v22+: Use fnm or nvm", "Switch to correct version: fnm use 22", "Verify: node --version", "Update PATH if needed"],
      "fix_recipe_id": "fix-node-install",
      "related_codes": ["VERSION_MISMATCH"],
      "doc_url": "https://docs.openclaw.ai/installation/requirements"
    },
    {
      "id": "inst-002",
      "category": "installation",
      "code": "INSTALL_ERROR",
      "pattern": "(?i)(pnpm.*not.*found|pnpm.*command.*not.*found|pnpm.*missing)",
      "severity": "high",
      "title": "pnpm Not Installed",
      "description": "pnpm package manager is not installed",
      "causes": ["pnpm not installed globally", "pnpm not in PATH", "Using npm instead of pnpm"],
      "fix_steps": ["Install pnpm: npm install -g pnpm", "Or use: corepack enable pnpm", "Verify: pnpm --version", "Restart terminal"],
      "fix_recipe_id": "fix-pnpm-install",
      "related_codes": ["DEPENDENCY_MISSING"],
      "doc_url": "https://docs.openclaw.ai/installation/setup"
    },
    {
      "id": "inst-003",
      "category": "installation",
      "code": "INSTALL_ERROR",
      "pattern": "(?i)(openclaw.*not.*found|openclaw.*command.*not.*found|openclaw.*not.*install)",
      "severity": "critical",
      "title": "OpenClaw Not in PATH",
      "description": "openclaw command is not found in system PATH",
      "causes": ["openclaw not installed globally", "npm global bin not in PATH", "Installation failed", "Using wrong package manager"],
      "fix_steps": ["Install: npm install -g openclaw", "Add npm bin to PATH: export PATH=$PATH:$(npm bin -g)", "Verify: openclaw --version", "Restart terminal"],
      "fix_recipe_id": "fix-openclaw-install",
      "related_codes": ["COMMAND_NOT_FOUND"],
      "doc_url": "https://docs.openclaw.ai/installation"
    },
    {
      "id": "inst-004",
      "category": "installation",
      "code": "INSTALL_ERROR",
      "pattern": "(?i)(npm.*install.*fail|pnpm.*install.*error|dependency.*install.*fail)",
      "severity": "high",
      "title": "Dependency Installation Failed",
      "description": "Failed to install package dependencies",
      "causes": ["Network error", "Registry unreachable", "Dependency conflict", "Insufficient disk space"],
      "fix_steps": ["Clear cache: pnpm store prune", "Retry installation", "Check network connectivity", "Verify disk space", "Try: pnpm install --force"],
      "fix_recipe_id": "fix-openclaw-install",
      "related_codes": ["INSTALL_FAILED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/installation"
    },
    {
      "id": "inst-005",
      "category": "installation",
      "code": "INSTALL_ERROR",
      "pattern": "(?i)(git.*not.*found|git.*command.*not.*found|git.*missing)",
      "severity": "medium",
      "title": "Git Not Installed",
      "description": "Git version control system is not installed",
      "causes": ["Git not installed", "Git not in PATH", "Minimal system installation"],
      "fix_steps": ["Install Git: apt install git (Linux) or brew install git (macOS)", "Verify: git --version", "Add to PATH if needed"],
      "fix_recipe_id": null,
      "related_codes": ["DEPENDENCY_MISSING"],
      "doc_url": "https://docs.openclaw.ai/installation/requirements"
    },
    {
      "id": "port-001",
      "category": "port",
      "code": "EADDRINUSE",
      "pattern": "(?i)(EADDRINUSE|address.*already.*in.*use|port.*already.*bound)",
      "severity": "high",
      "title": "Port Already in Use",
      "description": "Configured port is already bound by another process",
      "causes": ["Another OpenClaw instance running", "Different service using port", "Previous process not terminated"],
      "fix_steps": ["Find process: lsof -i :PORT or netstat -ano | findstr :PORT", "Kill process or change port", "Update GATEWAY_PORT in openclaw.json", "Restart gateway"],
      "fix_recipe_id": "fix-port-kill",
      "related_codes": ["PORT_IN_USE"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/ports"
    },
    {
      "id": "port-002",
      "category": "port",
      "code": "PORT_ERROR",
      "pattern": "(?i)(port.*bind.*error|failed.*to.*bind|bind.*EADDRINUSE)",
      "severity": "high",
      "title": "Failed to Bind Port",
      "description": "Unable to bind to specified port",
      "causes": ["Port already in use", "Permission denied", "Invalid port number", "Network interface issue"],
      "fix_steps": ["Check port availability", "Use port > 1024 for non-root", "Verify port in range 1-65535", "Change to different port"],
      "fix_recipe_id": "fix-port-change",
      "related_codes": ["BIND_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/gateway"
    },
    {
      "id": "port-003",
      "category": "port",
      "code": "EACCES",
      "pattern": "(?i)(EACCES.*port|permission.*denied.*port|port.*1024.*root)",
      "severity": "medium",
      "title": "Permission Denied on Port",
      "description": "Insufficient permissions to bind to port (ports < 1024 require root)",
      "causes": ["Using privileged port without root", "Port < 1024", "SELinux policy blocking"],
      "fix_steps": ["Use port > 1024", "Run as root (not recommended)", "Use port forwarding: iptables", "Change GATEWAY_PORT in openclaw.json"],
      "fix_recipe_id": "fix-port-change",
      "related_codes": ["PERMISSION_DENIED"],
      "doc_url": "https://docs.openclaw.ai/configuration/gateway"
    },
    {
      "id": "perm-001",
      "category": "permission",
      "code": "EACCES",
      "pattern": "(?i)(EACCES|permission.*denied|access.*denied|operation.*not.*permitted)",
      "severity": "high",
      "title": "File Permission Denied",
      "description": "Insufficient permissions to access file or directory",
      "causes": ["Wrong file ownership", "Incorrect permissions", "SELinux blocking", "Read-only filesystem"],
      "fix_steps": ["Check file permissions: ls -la", "Fix ownership: chown user:group file", "Fix permissions: chmod 644 file", "Check SELinux status"],
      "fix_recipe_id": "fix-permissions-fix",
      "related_codes": ["PERMISSION_DENIED"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/permissions"
    },
    {
      "id": "perm-002",
      "category": "permission",
      "code": "EACCES",
      "pattern": "(?i)(credentials.*dir.*not.*writable|cannot.*write.*credentials|credentials.*permission)",
      "severity": "critical",
      "title": "Credentials Directory Not Writable",
      "description": "Unable to write to credentials directory",
      "causes": ["Directory doesn't exist", "Permission denied", "Read-only mount", "Disk full"],
      "fix_steps": ["Create directory: mkdir -p ~/.openclaw/credentials", "Fix permissions: chmod 700 ~/.openclaw/credentials", "Verify disk space: df -h", "Check directory ownership"],
      "fix_recipe_id": "fix-permissions-fix",
      "related_codes": ["WRITE_ERROR"],
      "doc_url": "https://docs.openclaw.ai/configuration/credentials"
    },
    {
      "id": "perm-003",
      "category": "permission",
      "code": "PERMISSION_ERROR",
      "pattern": "(?i)(SYSTEM_RUN_DENIED|exec.*not.*allowed|command.*execution.*denied)",
      "severity": "high",
      "title": "System Command Execution Denied",
      "description": "Agent attempted to run system command without approval",
      "causes": ["Auto-approval disabled", "Command not whitelisted", "Security policy blocking", "Sandbox restriction"],
      "fix_steps": ["Enable auto-approval for trusted commands in openclaw.json", "Approve command manually when prompted", "Review security policy", "Check sandbox permissions"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["EXEC_DENIED"],
      "doc_url": "https://docs.openclaw.ai/security/approvals"
    },
    {
      "id": "perm-004",
      "category": "permission",
      "code": "APPROVAL_ERROR",
      "pattern": "(?i)(approval.*required|exec.*approval.*need|user.*approval.*pending)",
      "severity": "medium",
      "title": "User Approval Required",
      "description": "Operation requires explicit user approval before proceeding",
      "causes": ["Sensitive operation", "Auto-approval not configured", "Security policy", "First-time command"],
      "fix_steps": ["Approve the operation when prompted", "Enable auto-approval for trusted operations", "Review approval settings in openclaw.json", "Whitelist command if appropriate"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["APPROVAL_REQUIRED"],
      "doc_url": "https://docs.openclaw.ai/security/approvals"
    },
    {
      "id": "api-001",
      "category": "api",
      "code": "AGENT_TIMEOUT",
      "pattern": "(?i)(AGENT_TIMEOUT|agent.*timeout|agent.*unresponsive|agent.*hang)",
      "severity": "high",
      "title": "Agent Execution Timeout",
      "description": "Agent failed to respond within timeout period",
      "causes": ["Long-running operation", "Agent stuck", "Provider API slow", "Infinite loop"],
      "fix_steps": ["Increase agent timeout in openclaw.json", "Check agent logs for errors", "Optimize agent code", "Review provider latency"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["TIMEOUT"],
      "doc_url": "https://docs.openclaw.ai/agents/timeouts"
    },
    {
      "id": "api-002",
      "category": "api",
      "code": "503",
      "pattern": "(?i)(UNAVAILABLE|service.*unavailable|temporarily.*unavailable|503)",
      "severity": "high",
      "title": "Service Temporarily Unavailable",
      "description": "API service is temporarily unavailable",
      "causes": ["Provider maintenance", "Server overload", "Temporary outage", "Rate limiting"],
      "fix_steps": ["Wait and retry", "Check provider status page", "Implement exponential backoff", "Use fallback provider if configured"],
      "fix_recipe_id": "fix-gateway-restart",
      "related_codes": ["SERVICE_UNAVAILABLE"],
      "doc_url": "https://docs.openclaw.ai/troubleshooting/availability"
    },
    {
      "id": "api-003",
      "category": "api",
      "code": "400",
      "pattern": "(?i)(INVALID_REQUEST|invalid.*request|bad.*request|400)",
      "severity": "medium",
      "title": "Invalid API Request",
      "description": "API request is malformed or invalid",
      "causes": ["Invalid parameters", "Wrong request format", "Missing required fields", "Invalid JSON"],
      "fix_steps": ["Review request parameters", "Check API documentation", "Validate request format", "Review agent code"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["BAD_REQUEST"],
      "doc_url": "https://docs.openclaw.ai/api/requests"
    },
    {
      "id": "api-004",
      "category": "api",
      "code": "404",
      "pattern": "(?i)(model.*not.*found|unknown.*model|invalid.*model|404.*model)",
      "severity": "high",
      "title": "Model Not Found",
      "description": "Requested AI model is not available or doesn't exist",
      "causes": ["Model name typo", "Model deprecated", "Wrong provider", "Model not in account tier"],
      "fix_steps": ["Verify model name", "Check available models: openclaw models list", "Update model in openclaw.json", "Verify provider access"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["NOT_FOUND"],
      "doc_url": "https://docs.openclaw.ai/models/overview"
    },
    {
      "id": "api-005",
      "category": "api",
      "code": "413",
      "pattern": "(?i)(context.*window.*exceed|token.*limit.*exceed|payload.*too.*large|413)",
      "severity": "medium",
      "title": "Context Window Exceeded",
      "description": "Request exceeds model's context window limit",
      "causes": ["Too many tokens in prompt", "Large conversation history", "Big file attachment", "Context accumulation"],
      "fix_steps": ["Reduce prompt length", "Clear conversation history", "Use model with larger context window", "Implement context pruning"],
      "fix_recipe_id": "fix-config-validate",
      "related_codes": ["PAYLOAD_TOO_LARGE"],
      "doc_url": "https://docs.openclaw.ai/models/context-limits"
    }
  ]
}
```

### data/fix-execution-history.json

```json
{
  "executions": [],
  "success_rates": {}
}
```

### data/fix-recipes.json

```json
{
  "version": "1.0.0",
  "recipes": [
    {
      "id": "fix-auth-key",
      "title": "Reset API Authentication",
      "safe_auto": false,
      "description": "Reconfigure API key for the provider",
      "steps": [
        {
          "type": "command",
          "command": "openclaw models auth setup-token --provider {provider}",
          "description": "Interactive API key setup"
        }
      ],
      "rollback": null,
      "requires_restart": true
    },
    {
      "id": "fix-auth-env",
      "title": "Configure Environment Variable",
      "safe_auto": true,
      "description": "Guide to set missing API key environment variable",
      "steps": [
        {
          "type": "info",
          "message": "Set the {env_var} environment variable with your API key",
          "description": "Environment variable configuration needed"
        },
        {
          "type": "info",
          "message": "Add to .env file: {env_var}=your-api-key-here",
          "description": "Add to .env file for persistence"
        },
        {
          "type": "info",
          "message": "Or export temporarily: export {env_var}=your-api-key-here",
          "description": "Temporary shell export"
        }
      ],
      "rollback": null,
      "requires_restart": true
    },
    {
      "id": "fix-rate-wait",
      "title": "Rate Limit Wait Strategy",
      "safe_auto": true,
      "description": "Wait and retry with exponential backoff",
      "steps": [
        {
          "type": "info",
          "message": "Rate limit exceeded. Implementing backoff strategy",
          "description": "Rate limiting detected"
        },
        {
          "type": "info",
          "message": "Wait for Retry-After header duration or implement exponential backoff",
          "description": "Backoff recommendation"
        },
        {
          "type": "info",
          "message": "Consider upgrading provider tier or distributing load",
          "description": "Long-term solution"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-port-change",
      "title": "Change Gateway Port",
      "safe_auto": true,
      "description": "Update gateway port to an available port",
      "steps": [
        {
          "type": "config",
          "file": "openclaw.json",
          "path": "gateway.port",
          "value": 3001,
          "description": "Change port to 3001 (or next available)"
        },
        {
          "type": "info",
          "message": "Port updated. Use ports > 1024 to avoid permission issues",
          "description": "Port change guidance"
        }
      ],
      "rollback": {
        "type": "config",
        "file": "openclaw.json",
        "path": "gateway.port",
        "value": "{original_port}"
      },
      "requires_restart": true
    },
    {
      "id": "fix-port-kill",
      "title": "Kill Process on Port",
      "safe_auto": false,
      "description": "Terminate process using the required port",
      "steps": [
        {
          "type": "command",
          "command": "lsof -ti :{port} | xargs kill -9",
          "description": "Kill process on port (Unix/Linux/macOS)",
          "platforms": ["linux", "darwin"]
        },
        {
          "type": "command",
          "command": "netstat -ano | findstr :{port} && taskkill /PID <PID> /F",
          "description": "Kill process on port (Windows)",
          "platforms": ["win32"]
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-config-validate",
      "title": "Validate and Fix Configuration",
      "safe_auto": true,
      "description": "Run configuration validation and auto-fix",
      "steps": [
        {
          "type": "command",
          "command": "openclaw doctor --fix",
          "description": "Validate and auto-fix configuration issues"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-config-reset",
      "title": "Reset Configuration",
      "safe_auto": false,
      "description": "Backup current config and reset to defaults",
      "steps": [
        {
          "type": "command",
          "command": "cp openclaw.json openclaw.json.backup",
          "description": "Backup current configuration"
        },
        {
          "type": "command",
          "command": "openclaw init --force",
          "description": "Regenerate default configuration"
        },
        {
          "type": "info",
          "message": "Configuration reset. Previous config saved as openclaw.json.backup",
          "description": "Reset confirmation"
        }
      ],
      "rollback": {
        "type": "command",
        "command": "mv openclaw.json.backup openclaw.json"
      },
      "requires_restart": true
    },
    {
      "id": "fix-channel-whatsapp-relink",
      "title": "Re-link WhatsApp Channel",
      "safe_auto": false,
      "description": "Scan QR code to re-link WhatsApp device",
      "steps": [
        {
          "type": "command",
          "command": "openclaw channels whatsapp scan",
          "description": "Display QR code for WhatsApp linking"
        },
        {
          "type": "info",
          "message": "Scan QR code with WhatsApp mobile app (Settings > Linked Devices)",
          "description": "User action required"
        }
      ],
      "rollback": null,
      "requires_restart": true
    },
    {
      "id": "fix-channel-telegram-token",
      "title": "Update Telegram Bot Token",
      "safe_auto": false,
      "description": "Configure new Telegram bot token",
      "steps": [
        {
          "type": "info",
          "message": "Get bot token from @BotFather on Telegram",
          "description": "Obtain token from BotFather"
        },
        {
          "type": "command",
          "command": "openclaw channels telegram setup",
          "description": "Interactive Telegram bot setup"
        }
      ],
      "rollback": null,
      "requires_restart": true
    },
    {
      "id": "fix-docker-start",
      "title": "Start Docker Daemon",
      "safe_auto": false,
      "description": "Start Docker daemon for sandbox functionality",
      "steps": [
        {
          "type": "command",
          "command": "systemctl start docker",
          "description": "Start Docker daemon (Linux systemd)",
          "platforms": ["linux"]
        },
        {
          "type": "command",
          "command": "open -a Docker",
          "description": "Start Docker Desktop (macOS)",
          "platforms": ["darwin"]
        },
        {
          "type": "info",
          "message": "Start Docker Desktop from Start Menu (Windows)",
          "description": "Manual start required (Windows)",
          "platforms": ["win32"]
        },
        {
          "type": "command",
          "command": "docker ps",
          "description": "Verify Docker is running"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-docker-pull",
      "title": "Pull OpenClaw Sandbox Image",
      "safe_auto": true,
      "description": "Download latest OpenClaw sandbox Docker image",
      "steps": [
        {
          "type": "command",
          "command": "docker pull openclaw/sandbox:latest",
          "description": "Pull sandbox image from registry"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-node-install",
      "title": "Install Node.js v22+",
      "safe_auto": false,
      "description": "Install compatible Node.js version using fnm",
      "steps": [
        {
          "type": "command",
          "command": "fnm install 22",
          "description": "Install Node.js v22 via fnm"
        },
        {
          "type": "command",
          "command": "fnm use 22",
          "description": "Switch to Node.js v22"
        },
        {
          "type": "command",
          "command": "node --version",
          "description": "Verify Node.js version"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-pnpm-install",
      "title": "Install pnpm Package Manager",
      "safe_auto": true,
      "description": "Install pnpm globally",
      "steps": [
        {
          "type": "command",
          "command": "npm install -g pnpm",
          "description": "Install pnpm via npm"
        },
        {
          "type": "command",
          "command": "pnpm --version",
          "description": "Verify pnpm installation"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-openclaw-install",
      "title": "Install OpenClaw CLI",
      "safe_auto": true,
      "description": "Install openclaw command globally",
      "steps": [
        {
          "type": "command",
          "command": "npm install -g openclaw",
          "description": "Install openclaw globally via npm"
        },
        {
          "type": "command",
          "command": "openclaw --version",
          "description": "Verify openclaw installation"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-openclaw-update",
      "title": "Update OpenClaw CLI",
      "safe_auto": true,
      "description": "Update openclaw to latest version",
      "steps": [
        {
          "type": "command",
          "command": "npm update -g openclaw",
          "description": "Update openclaw to latest version"
        },
        {
          "type": "command",
          "command": "openclaw --version",
          "description": "Verify updated version"
        }
      ],
      "rollback": null,
      "requires_restart": true
    },
    {
      "id": "fix-permissions-fix",
      "title": "Fix File Permissions",
      "safe_auto": true,
      "description": "Correct file and directory permissions",
      "steps": [
        {
          "type": "command",
          "command": "mkdir -p ~/.openclaw/credentials",
          "description": "Ensure credentials directory exists"
        },
        {
          "type": "command",
          "command": "chmod 700 ~/.openclaw/credentials",
          "description": "Set secure permissions on credentials directory"
        },
        {
          "type": "command",
          "command": "chmod 600 ~/.openclaw/credentials/*",
          "description": "Set secure permissions on credential files"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-gateway-restart",
      "title": "Restart Gateway",
      "safe_auto": false,
      "description": "Stop and restart OpenClaw gateway",
      "steps": [
        {
          "type": "command",
          "command": "openclaw gateway stop",
          "description": "Stop gateway gracefully"
        },
        {
          "type": "command",
          "command": "openclaw gateway start",
          "description": "Start gateway with current configuration"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-gateway-force",
      "title": "Force Gateway Restart",
      "safe_auto": false,
      "description": "Force kill and restart gateway",
      "steps": [
        {
          "type": "command",
          "command": "pkill -9 -f 'openclaw gateway'",
          "description": "Force kill gateway process",
          "platforms": ["linux", "darwin"]
        },
        {
          "type": "command",
          "command": "taskkill /F /IM openclaw.exe",
          "description": "Force kill gateway process (Windows)",
          "platforms": ["win32"]
        },
        {
          "type": "command",
          "command": "openclaw gateway start --force",
          "description": "Force start gateway"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-sandbox-reset",
      "title": "Reset Sandbox Container",
      "safe_auto": false,
      "description": "Remove and recreate sandbox container",
      "steps": [
        {
          "type": "command",
          "command": "docker stop openclaw-sandbox",
          "description": "Stop sandbox container"
        },
        {
          "type": "command",
          "command": "docker rm openclaw-sandbox",
          "description": "Remove sandbox container"
        },
        {
          "type": "command",
          "command": "openclaw sandbox init",
          "description": "Reinitialize sandbox"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-network-dns",
      "title": "DNS Configuration Guidance",
      "safe_auto": true,
      "description": "Suggest DNS troubleshooting steps",
      "steps": [
        {
          "type": "info",
          "message": "Try using Google DNS (8.8.8.8) or Cloudflare DNS (1.1.1.1)",
          "description": "Alternative DNS servers"
        },
        {
          "type": "command",
          "command": "ping -c 3 8.8.8.8",
          "description": "Test basic network connectivity",
          "platforms": ["linux", "darwin"]
        },
        {
          "type": "command",
          "command": "ping -n 3 8.8.8.8",
          "description": "Test basic network connectivity (Windows)",
          "platforms": ["win32"]
        },
        {
          "type": "info",
          "message": "Update /etc/resolv.conf or network settings to use alternative DNS",
          "description": "DNS configuration location"
        }
      ],
      "rollback": null,
      "requires_restart": false
    },
    {
      "id": "fix-disk-cleanup",
      "title": "Cleanup Old Logs",
      "safe_auto": false,
      "description": "Remove old log files to free disk space",
      "steps": [
        {
          "type": "command",
          "command": "find ~/.openclaw/logs -name '*.log' -mtime +30 -delete",
          "description": "Delete logs older than 30 days",
          "platforms": ["linux", "darwin"]
        },
        {
          "type": "command",
          "command": "docker system prune -f",
          "description": "Clean up Docker resources"
        },
        {
          "type": "command",
          "command": "du -sh ~/.openclaw",
          "description": "Check OpenClaw directory size",
          "platforms": ["linux", "darwin"]
        }
      ],
      "rollback": null,
      "requires_restart": false
    }
  ]
}
```

### data/integration-hooks.json

```json
{
  "version": "1.0.0",
  "hooks": {
    "diagnostic_enhancement": {
      "debug-pro": {
        "enabled": false,
        "trigger_on": ["auto_fix_failed", "complex_stack_trace"],
        "action": "suggest_interactive_debugging",
        "priority": "HIGH",
        "install_command": "openclaw skills install debug-pro"
      },
      "docker-essentials": {
        "enabled": false,
        "trigger_on": ["sandbox_error", "container_timeout"],
        "action": "run_container_diagnostics",
        "priority": "HIGH",
        "install_command": "openclaw skills install docker-essentials"
      },
      "cognitive-memory": {
        "enabled": false,
        "trigger_on": ["recurring_error"],
        "action": "search_error_history",
        "priority": "HIGH",
        "install_command": "openclaw skills install cognitive-memory"
      }
    },
    "recovery_automation": {
      "evolver": {
        "enabled": false,
        "trigger_on": ["fix_applied", "low_success_rate"],
        "action": "track_fix_success_rate",
        "priority": "HIGH",
        "install_command": "openclaw skills install evolver"
      },
      "workflow-builder": {
        "enabled": false,
        "trigger_on": ["multi_step_fix_needed"],
        "action": "suggest_workflow_creation",
        "priority": "HIGH",
        "install_command": "openclaw skills install workflow-builder"
      },
      "multi-agent": {
        "enabled": false,
        "trigger_on": ["multi_channel_error"],
        "action": "coordinate_parallel_diagnostics",
        "priority": "HIGH",
        "install_command": "openclaw skills install multi-agent"
      }
    },
    "notifications": {
      "github": {
        "enabled": false,
        "trigger_on": ["unresolved_error", "new_error_pattern"],
        "action": "create_github_issue",
        "priority": "HIGH",
        "install_command": "openclaw skills install github"
      },
      "slack-integration": {
        "enabled": false,
        "trigger_on": ["critical_error", "team_environment"],
        "action": "send_slack_alert",
        "priority": "HIGH",
        "install_command": "openclaw skills install slack-integration"
      },
      "discord-bot": {
        "enabled": false,
        "trigger_on": ["community_help_needed"],
        "action": "post_to_discord",
        "priority": "MEDIUM",
        "install_command": "openclaw skills install discord-bot"
      }
    }
  }
}
```

### requirements.txt

```text
click>=8.1.0
rich>=13.0.0
requests>=2.31.0
beautifulsoup4>=4.12.0
```

### scripts/enhanced-doctor.py

```python
#!/usr/bin/env python3
"""Extended diagnostics CLI for OpenClaw."""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scripts.lib.config_analyzer import ConfigAnalyzer
from scripts.lib.error_database import ErrorDatabase
from scripts.lib.error_parser import ErrorParser
from scripts.lib.system_checks import (
    check_disk_space,
    check_docker,
    check_network_connectivity,
    check_node_version,
    check_port_available,
    check_binary,
)
from scripts.lib.utils import DEFAULT_PORT, OPENCLAW_DIR, check_mark

console = Console()


@click.command()
@click.option("--json", "json_output", is_flag=True, help="Output as JSON")
@click.option("--report", is_flag=True, help="Generate full diagnostic report file")
@click.option("--deep", is_flag=True, help="Run deep diagnostics including log analysis")
def main(json_output, report, deep):
    """OpenClaw Extended Diagnostics Tool."""
    results = {"system": {}, "network": {}, "gateway": {}, "config": {}, "channels": {}, "disk": {}, "errors": []}

    # System requirements
    console.print("[bold]System Requirements:[/bold]")
    sys_table = Table(show_header=False)
    sys_table.add_column("Check", style="cyan")
    sys_table.add_column("Status")
    sys_table.add_column("Details")

    node_ok, node_ver = check_node_version()
    sys_table.add_row("Node.js (>=22)", check_mark(node_ok), node_ver)
    results["system"]["nodejs"] = {"ok": node_ok, "version": node_ver}

    for name, key in [("pnpm", "pnpm"), ("openclaw CLI", "openclaw"), ("clawhub CLI", "clawhub"), ("git", "git")]:
        ok = check_binary(key)
        sys_table.add_row(name, check_mark(ok), "Installed" if ok else "Not found")
        results["system"][key] = {"ok": ok}

    docker_ok, docker_msg = check_docker()
    sys_table.add_row("docker", check_mark(docker_ok), docker_msg)
    results["system"]["docker"] = {"ok": docker_ok, "message": docker_msg}

    console.print(sys_table)
    console.print()

    # Network
    console.print("[bold]Network Connectivity:[/bold]")
    net_table = Table(show_header=False)
    net_table.add_column("Endpoint", style="cyan")
    net_table.add_column("Status")

    for endpoint, key in [("api.anthropic.com:443", "anthropic"), ("api.openai.com:443", "openai")]:
        ok = check_network_connectivity(endpoint.split(":")[0])
        net_table.add_row(endpoint, check_mark(ok))
        results["network"][key] = ok

    console.print(net_table)
    console.print()

    # Gateway
    console.print("[bold]Gateway Status:[/bold]")
    gw_table = Table(show_header=False)
    gw_table.add_column("Check", style="cyan")
    gw_table.add_column("Status")
    gw_table.add_column("Details")

    port_used, port_msg = check_port_available(DEFAULT_PORT)
    gw_table.add_row(f"Port {DEFAULT_PORT}", check_mark(port_used), port_msg)
    results["gateway"]["port"] = {"used": port_used, "message": port_msg}

    console.print(gw_table)
    console.print()

    # Config
    console.print("[bold]Configuration:[/bold]")
    analyzer = ConfigAnalyzer()
    issues = analyzer.analyze()

    if issues:
        config_table = Table()
        config_table.add_column("Severity", style="yellow")
        config_table.add_column("Path", style="cyan")
        config_table.add_column("Message")

        for issue in issues[:10]:
            severity_color = "red" if issue.severity == "error" else "yellow"
            config_table.add_row(f"[{severity_color}]{issue.severity.upper()}[/{severity_color}]", issue.path, issue.message)

        console.print(config_table)
        results["config"]["issues"] = [{"severity": i.severity, "path": i.path, "message": i.message} for i in issues]
    else:
        console.print("[green]✓ Configuration valid[/green]")
        results["config"]["issues"] = []

    console.print()

    # Channels
    console.print("[bold]Channel Credentials:[/bold]")
    enabled_channels = analyzer.detect_channels()
    if enabled_channels:
        for channel in enabled_channels:
            console.print(f"[green]✓ {channel} enabled[/green]")
        results["channels"] = {ch: "enabled" for ch in enabled_channels}
    else:
        console.print("[yellow]No channels enabled[/yellow]")
        results["channels"] = {}
    console.print()

    # Disk
    console.print("[bold]Disk Space:[/bold]")
    total, used, free = check_disk_space(OPENCLAW_DIR)
    console.print(f"~/.openclaw: {free} GB free of {total} GB")
    results["disk"] = {"total_gb": total, "used_gb": used, "free_gb": free}
    console.print()

    # Deep diagnostics
    if deep:
        console.print("[bold]Deep Diagnostics (Log Analysis):[/bold]")
        log_files = list(OPENCLAW_DIR.glob("logs/*.log"))

        if log_files:
            parser = ErrorParser()
            all_errors = []

            for log_file in log_files[:3]:
                errors = parser.parse_log_file(log_file)
                all_errors.extend(errors[-10:])

            if all_errors:
                error_table = Table()
                error_table.add_column("Timestamp", style="dim")
                error_table.add_column("Code", style="red")
                error_table.add_column("Message")

                for err in all_errors[:20]:
                    msg = err.error_message[:60] + "..." if len(err.error_message) > 60 else err.error_message
                    error_table.add_row(err.timestamp or "N/A", err.error_code or "UNKNOWN", msg)

                console.print(error_table)
                results["errors"] = [{"timestamp": e.timestamp, "code": e.error_code, "message": e.error_message} for e in all_errors[:20]]
            else:
                console.print("[green]✓ No recent errors found[/green]")
        else:
            console.print("[yellow]No log files found[/yellow]")
        console.print()

    # Summary
    passed = sum([node_ok, check_binary("pnpm"), check_binary("openclaw"), check_binary("git"), port_used])
    warnings = 2 - sum([check_binary("clawhub"), docker_ok])
    failures = 6 - passed

    console.print(Panel(f"[bold]Summary:[/bold] {passed} passed, {warnings} warnings, {failures} failures", border_style="green" if failures == 0 else "yellow"))

    results["summary"] = {"passed": passed, "warnings": warnings, "failures": failures}

    if json_output:
        console.print_json(data=results)

    if report:
        print(f"# OpenClaw Diagnostic Report\n\n## Summary\n- Passed: {passed}\n- Warnings: {warnings}\n- Failures: {failures}\n")


if __name__ == "__main__":
    main()
```

### scripts/error-fixer.py

```python
#!/usr/bin/env python3
"""Error diagnosis and auto-fix CLI for OpenClaw."""
from __future__ import annotations

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console
from rich.panel import Panel

from scripts.lib.error_database import ErrorDatabase
from scripts.lib.error_parser import ErrorParser
from scripts.lib.fix_engine import FixEngine
from scripts.lib.notification_hooks import NotificationHooks
from scripts.lib.error_fixer_display import display_suggestions, display_integration_suggestions

console = Console()


def severity_badge(severity: str) -> str:
    """Return colored severity badge."""
    colors = {
        "critical": "[red bold]●[/red bold] CRITICAL",
        "high": "[red]●[/red] HIGH",
        "medium": "[yellow]●[/yellow] MEDIUM",
        "low": "[blue]●[/blue] LOW"
    }
    return colors.get(severity, severity.upper())


@click.command()
@click.option("--input", "input_file", type=click.Path(exists=True), help="Log file to analyze")
@click.option("--error", "error_code", help="Direct error code lookup")
@click.option("--auto-fix", is_flag=True, help="Execute safe auto-fixes")
@click.option("--dry-run", is_flag=True, help="Show what would be fixed without executing")
@click.option("--json", "json_output", is_flag=True, help="Output as JSON")
@click.option("--category", help="Filter by error category")
def main(input_file, error_code, auto_fix, dry_run, json_output, category):
    """OpenClaw Error Diagnosis and Auto-Fix Tool."""
    db = ErrorDatabase()
    parser = ErrorParser()
    fix_engine = FixEngine()

    # Category listing mode
    if category:
        patterns = db.get_by_category(category)
        if json_output:
            console.print_json(data=[{"code": p.code, "title": p.title, "severity": p.severity} for p in patterns])
        else:
            console.print(f"\n[bold]Errors in category: {category}[/bold]\n")
            for p in patterns:
                console.print(f"{severity_badge(p.severity)} {p.code}: {p.title}")
        return

    # Parse errors from source
    errors = []
    if error_code:
        patterns = db.match_exact_code(error_code)
        if not patterns:
            console.print(f"[red]Error code not found: {error_code}[/red]")
            sys.exit(1)
        errors = [(error_code, error_code, patterns)]
    else:
        parsed = parser.parse_log_file(Path(input_file)) if input_file else parser.parse_stdin()
        for pe in parsed:
            patterns = db.diagnose(pe.error_message, pe.error_code)
            if patterns:
                errors.append((pe.error_message, pe.error_code, patterns))

    if not errors:
        console.print("[yellow]No errors detected.[/yellow]")
        return

    # Output results
    if json_output:
        output_data = []
        for msg, code, patterns in errors:
            for p in patterns:
                output_data.append({
                    "code": p.code,
                    "severity": p.severity,
                    "title": p.title,
                    "description": p.description,
                    "causes": p.causes,
                    "fix_steps": p.fix_steps,
                    "auto_fixable": bool(p.fix_recipe_id and fix_engine.can_auto_fix(p.fix_recipe_id))
                })
        console.print_json(data=output_data)
        return

    # Rich panel output
    auto_fixable = 0
    manual_needed = 0

    for msg, code, patterns in errors:
        for p in patterns:
            # Build panel content
            content = []
            content.append(f"[bold]{severity_badge(p.severity)}[/bold]")
            content.append(f"\n{p.description}\n")

            if p.causes:
                content.append("[bold cyan]Possible Causes:[/bold cyan]")
                for cause in p.causes:
                    content.append(f"  • {cause}")
                content.append("")

            if p.fix_steps:
                content.append("[bold green]Fix Steps:[/bold green]")
                for i, step in enumerate(p.fix_steps, 1):
                    content.append(f"  {i}. {step}")
                content.append("")

            if p.fix_recipe_id and fix_engine.can_auto_fix(p.fix_recipe_id):
                content.append("[bold yellow]⚡ Auto-fix available[/bold yellow]")
                auto_fixable += 1
            else:
                manual_needed += 1

            if p.doc_url:
                content.append(f"\n[dim]Documentation: {p.doc_url}[/dim]")

            panel = Panel(
                "\n".join(content),
                title=f"[bold]{p.code}: {p.title}[/bold]",
                border_style="red" if p.severity in ["critical", "high"] else "yellow"
            )
            console.print(panel)

    # Summary
    console.print(f"\n[bold]Summary:[/bold] {len(errors)} errors found, {auto_fixable} auto-fixable, {manual_needed} need manual intervention\n")

    # Auto-fix execution
    if auto_fix and auto_fixable > 0:
        console.print("[bold yellow]Executing auto-fixes...[/bold yellow]\n")
        all_diag_suggestions = []
        all_recovery_suggestions = []
        all_notification_suggestions = []
        notification_hooks = NotificationHooks()

        for msg, code, patterns in errors:
            for p in patterns:
                if p.fix_recipe_id and fix_engine.can_auto_fix(p.fix_recipe_id):
                    result = fix_engine.execute(p.fix_recipe_id, dry_run=dry_run)
                    if result.success:
                        console.print(f"[green]✓[/green] {result.message}")
                    else:
                        console.print(f"[red]✗[/red] {result.message}")
                    for action in result.actions_taken:
                        console.print(f"  {action}")

                    # Collect suggestions
                    if result.diagnostic_suggestions:
                        all_diag_suggestions.extend(result.diagnostic_suggestions)
                    if result.recovery_suggestions:
                        all_recovery_suggestions.extend(result.recovery_suggestions)

                    # Check notification triggers
                    notif_context = {
                        "unresolved": not result.success,
                        "critical_error": "critical" in p.code.lower(),
                        "error_code": p.code,
                        "skill_suggestions_count": len(result.diagnostic_suggestions) + len(result.recovery_suggestions),
                        "resolution_unclear": len(result.needs_manual) > 0
                    }
                    notif_sug = notification_hooks.check_triggers(notif_context)
                    if notif_sug:
                        all_notification_suggestions.extend(notif_sug)

        # Display collected suggestions
        _show_all_suggestions(
            console, all_diag_suggestions,
            all_recovery_suggestions, all_notification_suggestions
        )


def _show_all_suggestions(console, diag, recovery, notif):
    """Display all suggestion panels."""
    if diag:
        display_suggestions(console, diag, "Diagnostic Suggestions",
                            "Consider these skills for deeper diagnostics:", "cyan")
    if recovery:
        display_suggestions(console, recovery, "Recovery Automation Suggestions",
                            "Consider these skills to improve recovery:", "yellow")
    if notif:
        display_integration_suggestions(console, notif, "Integration Suggestions",
                                        "Consider these integrations:", "blue")


if __name__ == "__main__":
    main()
```

### scripts/lib/__init__.py

```python
"""OpenClaw Doctor Pro - Library modules."""

# Note: File names use kebab-case but Python requires underscores for imports
# These files will be imported directly using importlib in the main scripts
```

### scripts/lib/clawhub_cache.py

```python
"""Cache management for ClawHub skill data."""
from __future__ import annotations

import time

from .utils import DATA_DIR, load_json, save_json

CACHE_FILE = DATA_DIR / "clawhub-cache.json"
CACHE_MAX_AGE = 86400  # 24 hours in seconds
CACHE_VERSION = "2.0.0"


def is_cache_fresh(cache_data: dict) -> bool:
    """Check if cache is less than 24 hours old."""
    if not cache_data or "timestamp" not in cache_data:
        return False
    cache_age = time.time() - cache_data["timestamp"]
    return cache_age < CACHE_MAX_AGE


def load_cache() -> dict:
    """Load local cache file."""
    try:
        if CACHE_FILE.exists():
            data = load_json(CACHE_FILE)
            return data if isinstance(data, dict) else {}
    except Exception:
        pass
    return {}


def enrich_cache_with_complementary(cache_data: dict) -> dict:
    """Enrich cache skills with complementary metadata.

    Args:
        cache_data: Raw cache data

    Returns:
        Enriched cache with complementary fields
    """
    comp_file = DATA_DIR / "complementary-skills.json"
    if not comp_file.exists():
        return cache_data

    comp_data = load_json(comp_file)
    if not comp_data:
        return cache_data

    # Build skill complementary mapping
    skill_map = {}

    for relationship in comp_data.get("relationships", []):
        for comp in relationship.get("complements", []):
            skill_slug = comp["skill_slug"]
            if skill_slug not in skill_map:
                skill_map[skill_slug] = {
                    "categories": [],
                    "priority": comp.get("priority", "MEDIUM"),
                    "integration_type": comp.get("integration_type", ""),
                    "complements": [],
                    "complemented_by": []
                }

            # Add category if not already present
            category = comp.get("category", "")
            if category and category not in skill_map[skill_slug]["categories"]:
                skill_map[skill_slug]["categories"].append(category)

            # Add bidirectional relationship
            base_skill = relationship.get("skill_slug", "")
            if base_skill:
                skill_map[skill_slug]["complements"].append(base_skill)

                # Add reverse relationship
                if base_skill not in skill_map:
                    skill_map[base_skill] = {
                        "categories": [],
                        "priority": "MEDIUM",
                        "integration_type": "",
                        "complements": [],
                        "complemented_by": []
                    }
                if skill_slug not in skill_map[base_skill]["complemented_by"]:
                    skill_map[base_skill]["complemented_by"].append(skill_slug)

    # Enrich skills in cache
    enriched_count = 0
    for skill in cache_data.get("skills", []):
        if skill["slug"] in skill_map:
            skill["complementary"] = skill_map[skill["slug"]]
            enriched_count += 1

    # Add metadata
    cache_data["version"] = CACHE_VERSION
    cache_data["metadata"] = {
        "total_skills": len(cache_data.get("skills", [])),
        "complementary_enriched": enriched_count,
        "last_enrichment": time.strftime("%Y-%m-%dT%H:%M:%SZ")
    }

    return cache_data


def save_cache(data: dict) -> dict:
    """Save cache file with enrichment and timestamp. Returns updated data."""
    enriched = enrich_cache_with_complementary(data)
    enriched["timestamp"] = time.time()
    save_json(CACHE_FILE, enriched)
    return enriched


def search_cache(cache_data: dict, query: str, limit: int) -> list[dict]:
    """Search cached skills by keyword matching.

    Args:
        cache_data: Loaded cache dict
        query: Search query
        limit: Maximum results

    Returns:
        Matching skill data dicts from cache
    """
    if "skills" not in cache_data:
        return []

    query_lower = query.lower()
    matches = []

    for skill_data in cache_data["skills"]:
        name = skill_data.get("name", "").lower()
        desc = skill_data.get("description", "").lower()
        tags = [t.lower() for t in skill_data.get("tags", [])]

        if (query_lower in name or
            query_lower in desc or
            any(query_lower in tag for tag in tags)):
            matches.append(skill_data)

    return matches[:limit]
```

### scripts/lib/clawhub_client.py

```python
"""ClawHub CLI wrapper for skill discovery."""
from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

from .utils import load_json, which_binary
from .clawhub_cache import load_cache, save_cache, search_cache


@dataclass
class SkillInfo:
    """Represents a ClawHub skill with metadata."""
    slug: str
    name: str
    description: str
    version: str
    author: str
    tags: list[str]
    downloads: int
    verified: bool
    updated_at: str | None


class ClawHubClient:
    """ClawHub CLI wrapper with local caching for skill discovery."""

    def __init__(self):
        """Initialize client and load cache if available."""
        self.cache_data = load_cache()

    def _run_clawhub(self, args: list[str]) -> dict | None:
        """Safe subprocess wrapper for clawhub CLI."""
        try:
            result = subprocess.run(
                ["clawhub"] + args,
                capture_output=True, text=True,
                timeout=30, check=False
            )
            if result.returncode == 0 and result.stdout.strip():
                return json.loads(result.stdout)
        except (subprocess.TimeoutExpired, json.JSONDecodeError, FileNotFoundError):
            pass
        return None

    def is_cli_available(self) -> bool:
        """Check if clawhub binary exists in PATH."""
        return which_binary("clawhub") is not None

    def _parse_skill_data(self, data: dict) -> SkillInfo:
        """Convert raw skill data to SkillInfo object."""
        return SkillInfo(
            slug=data.get("slug", ""),
            name=data.get("name", ""),
            description=data.get("description", ""),
            version=data.get("version", "0.0.0"),
            author=data.get("author", "unknown"),
            tags=data.get("tags", []),
            downloads=data.get("downloads", 0),
            verified=data.get("verified", False),
            updated_at=data.get("updated_at")
        )

    def search(self, query: str, limit: int = 20) -> list[SkillInfo]:
        """Search for skills using CLI or cache fallback."""
        if self.is_cli_available():
            result = self._run_clawhub(["search", query, "--json", "--limit", str(limit)])
            if result and "skills" in result:
                skills = [self._parse_skill_data(s) for s in result["skills"]]
                if skills:
                    self.cache_data["skills"] = result["skills"]
                    self.cache_data = save_cache(self.cache_data)
                return skills

        # Fallback to cache search
        matches = search_cache(self.cache_data, query, limit)
        return [self._parse_skill_data(s) for s in matches]

    def list_installed(self) -> list[SkillInfo]:
        """List installed skills from CLI or lock file."""
        if self.is_cli_available():
            result = self._run_clawhub(["list", "--json"])
            if result and "skills" in result:
                return [self._parse_skill_data(s) for s in result["skills"]]

        try:
            lock_file = Path.home() / ".clawhub" / "lock.json"
            if lock_file.exists():
                lock_data = load_json(lock_file)
                if "skills" in lock_data:
                    return [self._parse_skill_data(s) for s in lock_data["skills"]]
        except Exception:
            pass
        return []

    def get_skill_info(self, slug: str) -> SkillInfo | None:
        """Lookup skill information by slug."""
        if "skills" in self.cache_data:
            for skill_data in self.cache_data["skills"]:
                if skill_data.get("slug") == slug:
                    return self._parse_skill_data(skill_data)

        if self.is_cli_available():
            result = self._run_clawhub(["info", slug, "--json"])
            if result:
                return self._parse_skill_data(result)
        return None

    def refresh_cache(self) -> bool:
        """Refresh cache by fetching latest skills from registry."""
        if not self.is_cli_available():
            return False

        result = self._run_clawhub(["search", "", "--limit", "100", "--json"])
        if result and "skills" in result:
            self.cache_data["skills"] = result["skills"]
            self.cache_data = save_cache(self.cache_data)
            return True
        return False
```

### scripts/lib/complementary_skills.py

```python
"""Complementary skill mapping and scoring logic."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .utils import DATA_DIR, load_json


@dataclass
class ComplementarySkill:
    """Complementary skill metadata."""
    skill_slug: str
    category: str
    priority: str
    reason: str
    integration_type: str | None
    trigger_conditions: list[str]


class ComplementarySkillScorer:
    """Score and recommend complementary skills."""

    PRIORITY_SCORES = {
        "HIGH": 3.0,
        "MEDIUM": 1.5,
        "LOW": 0.5
    }

    def __init__(self):
        """Initialize with complementary skills data."""
        self.data = self._load_data()
        self.relationships = self._parse_relationships()

    def _load_data(self) -> dict:
        """Load complementary skills JSON."""
        path = DATA_DIR / "complementary-skills.json"
        data = load_json(path)
        return data if data else {"relationships": [], "categories": {}}

    def _parse_relationships(self) -> dict[str, list[ComplementarySkill]]:
        """Parse relationships into skill mapping."""
        mapping = {}
        for rel in self.data.get("relationships", []):
            skill_slug = rel.get("skill_slug", "")
            complements = []
            for comp in rel.get("complements", []):
                complements.append(ComplementarySkill(
                    skill_slug=comp.get("skill_slug", ""),
                    category=comp.get("category", ""),
                    priority=comp.get("priority", "LOW"),
                    reason=comp.get("reason", ""),
                    integration_type=comp.get("integration_type"),
                    trigger_conditions=comp.get("trigger_conditions", [])
                ))
            mapping[skill_slug] = complements
        return mapping

    def get_complementary(
        self,
        skill_slug: str
    ) -> list[ComplementarySkill]:
        """
        Get skills that complement given skill.

        Args:
            skill_slug: Skill to find complements for

        Returns:
            List of complementary skills
        """
        return self.relationships.get(skill_slug, [])

    def score_match(
        self,
        installed: list[str],
        candidate: str
    ) -> tuple[float, list[str]]:
        """
        Score candidate based on installed skills.

        Args:
            installed: List of installed skill slugs
            candidate: Candidate skill to score

        Returns:
            Tuple of (score, list of reasons)
        """
        score = 0.0
        reasons = []

        for installed_slug in installed:
            complements = self.get_complementary(installed_slug)
            for comp in complements:
                if comp.skill_slug == candidate:
                    bonus = self.PRIORITY_SCORES.get(comp.priority, 0.0)
                    score += bonus
                    reasons.append(
                        f"Complements {installed_slug} ({comp.priority})"
                    )

        return score, reasons

    def suggest_for_installed(
        self,
        installed: list[str],
        exclude_installed: bool = True
    ) -> list[tuple[str, float, list[str]]]:
        """
        Suggest skills based on installed skills.

        Args:
            installed: List of installed skill slugs
            exclude_installed: Filter out already installed skills

        Returns:
            List of (skill_slug, score, reasons) tuples
        """
        suggestions = {}

        for installed_slug in installed:
            complements = self.get_complementary(installed_slug)
            for comp in complements:
                if exclude_installed and comp.skill_slug in installed:
                    continue

                if comp.skill_slug not in suggestions:
                    suggestions[comp.skill_slug] = {
                        "score": 0.0,
                        "reasons": []
                    }

                bonus = self.PRIORITY_SCORES.get(comp.priority, 0.0)
                suggestions[comp.skill_slug]["score"] += bonus
                suggestions[comp.skill_slug]["reasons"].append(
                    f"Complements {installed_slug}: {comp.reason}"
                )

        # Convert to list and sort by score
        result = [
            (slug, data["score"], data["reasons"])
            for slug, data in suggestions.items()
        ]
        result.sort(key=lambda x: x[1], reverse=True)

        return result

    def get_category_skills(self, category: str) -> list[str]:
        """
        Get all skills in a category.

        Args:
            category: Category name

        Returns:
            List of skill slugs
        """
        return self.data.get("categories", {}).get(category, [])
```

### scripts/lib/config_analyzer.py

```python
"""OpenClaw configuration validator and analyzer."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .utils import get_config


@dataclass
class ConfigIssue:
    """Represents a configuration validation issue."""
    severity: str  # "error" | "warning" | "info"
    path: str  # JSON path like "gateway.port"
    message: str
    fix_hint: str | None


class ConfigAnalyzer:
    """OpenClaw configuration validator and analyzer."""

    def __init__(self):
        """Initialize analyzer and load config."""
        self.config = get_config()

    def analyze(self) -> list[ConfigIssue]:
        """Run all configuration checks.

        Returns:
            List of issues sorted by severity (errors first)
        """
        from .config_security_checks import check_security

        issues = []
        issues.extend(self._check_gateway(self.config))
        issues.extend(self._check_channels(self.config))
        issues.extend(self._check_agents(self.config))
        issues.extend(self._check_skills(self.config))
        issues.extend(self._check_plugins(self.config))
        issues.extend(check_security(self.config))

        severity_order = {"error": 0, "warning": 1, "info": 2}
        issues.sort(key=lambda x: severity_order.get(x.severity, 3))
        return issues

    def _check_gateway(self, config: dict) -> list[ConfigIssue]:
        """Validate gateway configuration section."""
        issues = []
        gateway = config.get("gateway", {})

        port = gateway.get("port")
        if port is not None:
            if not isinstance(port, int) or port < 1 or port > 65535:
                issues.append(ConfigIssue(
                    severity="error",
                    path="gateway.port",
                    message=f"Invalid port number: {port}",
                    fix_hint="Port must be between 1 and 65535"
                ))

        auth_mode = gateway.get("authMode")
        if not auth_mode:
            issues.append(ConfigIssue(
                severity="warning",
                path="gateway.authMode",
                message="Auth mode not set",
                fix_hint="Set authMode to 'token' or 'none' (not recommended for production)"
            ))

        bind = gateway.get("bind")
        if bind and not isinstance(bind, str):
            issues.append(ConfigIssue(
                severity="error",
                path="gateway.bind",
                message="Invalid bind address format",
                fix_hint="Bind address must be a string (e.g., '0.0.0.0' or '127.0.0.1')"
            ))

        return issues

    def _check_channels(self, config: dict) -> list[ConfigIssue]:
        """Validate channel configurations."""
        issues = []
        channels = config.get("channels", {})

        required_fields = {
            "telegram": ["token"],
            "discord": ["token"],
            "slack": ["token", "appToken"],
            "whatsapp": ["dmPolicy"]
        }

        for channel_name, required in required_fields.items():
            channel_config = channels.get(channel_name, {})
            enabled = channel_config.get("enabled", False)

            if enabled:
                for field in required:
                    if not channel_config.get(field):
                        issues.append(ConfigIssue(
                            severity="error",
                            path=f"channels.{channel_name}.{field}",
                            message=f"Missing required field '{field}' for enabled {channel_name} channel",
                            fix_hint=f"Add '{field}' to channels.{channel_name} configuration"
                        ))

        return issues

    def _check_agents(self, config: dict) -> list[ConfigIssue]:
        """Validate agent configuration."""
        issues = []
        agent = config.get("agent", {})

        model = agent.get("model")
        if not model:
            issues.append(ConfigIssue(
                severity="error",
                path="agent.model",
                message="No AI model configured",
                fix_hint="Set agent.model to a valid model name (e.g., 'gpt-4', 'claude-3')"
            ))

        workspace = agent.get("workspace")
        if workspace:
            workspace_path = Path(workspace).expanduser()
            if not workspace_path.exists():
                issues.append(ConfigIssue(
                    severity="warning",
                    path="agent.workspace",
                    message=f"Workspace directory does not exist: {workspace}",
                    fix_hint="Create the directory or update the path"
                ))

        sandbox = agent.get("sandboxMode")
        if sandbox and sandbox not in ["strict", "relaxed", "off"]:
            issues.append(ConfigIssue(
                severity="error",
                path="agent.sandboxMode",
                message=f"Invalid sandbox mode: {sandbox}",
                fix_hint="Must be 'strict', 'relaxed', or 'off'"
            ))

        return issues

    def _check_skills(self, config: dict) -> list[ConfigIssue]:
        """Validate skills configuration."""
        issues = []
        skills = config.get("skills", {})
        if not isinstance(skills, dict):
            issues.append(ConfigIssue(
                severity="error", path="skills",
                message="Skills configuration must be an object",
                fix_hint="Use {} for skills section"
            ))
        return issues

    def _check_plugins(self, config: dict) -> list[ConfigIssue]:
        """Validate plugins configuration."""
        issues = []
        plugins = config.get("plugins", [])
        if not isinstance(plugins, list):
            issues.append(ConfigIssue(
                severity="error", path="plugins",
                message="Plugins configuration must be an array",
                fix_hint="Use [] for plugins section"
            ))
        return issues

    def detect_channels(self) -> list[str]:
        """Detect enabled channel names."""
        channels = self.config.get("channels", {})
        return [name for name, cfg in channels.items() if cfg.get("enabled", False)]

    def detect_model(self) -> str | None:
        """Get configured AI model name."""
        return self.config.get("agent", {}).get("model")

    def get_config_path(self, path: str):
        """Access config value using dot-notation path."""
        from .config_security_checks import get_config_path
        return get_config_path(self.config, path)
```

### scripts/lib/config_security_checks.py

```python
"""Security audit checks for OpenClaw configuration."""
from __future__ import annotations

from typing import Any

from .config_analyzer import ConfigIssue


def check_security(config: dict) -> list[ConfigIssue]:
    """Run security audit checks on configuration.

    Args:
        config: Full OpenClaw config dict

    Returns:
        List of security-related issues
    """
    issues = []
    gateway = config.get("gateway", {})
    channels = config.get("channels", {})
    agent = config.get("agent", {})

    # Check for default auth token
    auth_token = gateway.get("authToken")
    if auth_token == "changeme":
        issues.append(ConfigIssue(
            severity="error",
            path="gateway.authToken",
            message="Using default auth token 'changeme'",
            fix_hint="Generate a secure random token for production use"
        ))

    # Check for open DM policy without restrictions
    for channel_name, channel_config in channels.items():
        dm_policy = channel_config.get("dmPolicy")
        allow_from = channel_config.get("allowFrom", [])

        if dm_policy == "open" and not allow_from:
            issues.append(ConfigIssue(
                severity="warning",
                path=f"channels.{channel_name}.dmPolicy",
                message=f"Channel {channel_name} has open DM policy without allowFrom restrictions",
                fix_hint="Add allowFrom list or change dmPolicy to 'whitelist'"
            ))

    # Check sandbox mode in production
    sandbox = agent.get("sandboxMode")
    if sandbox == "off":
        issues.append(ConfigIssue(
            severity="warning",
            path="agent.sandboxMode",
            message="Sandbox mode is disabled",
            fix_hint="Enable sandbox mode ('strict' or 'relaxed') for production environments"
        ))

    return issues


def get_config_path(config: dict, path: str) -> Any:
    """Access config value using dot-notation path.

    Args:
        config: Config dict to search
        path: Dot-separated path (e.g., 'gateway.port')

    Returns:
        Value at path or None if not found
    """
    parts = path.split(".")
    value = config

    for part in parts:
        if isinstance(value, dict):
            value = value.get(part)
        else:
            return None

    return value
```

### scripts/lib/diagnostic_integrations.py

```python
"""Diagnostic enhancement integration hooks."""
from __future__ import annotations

from dataclasses import dataclass

from .utils import DATA_DIR, load_json


@dataclass
class DiagnosticSuggestion:
    """Diagnostic skill suggestion metadata."""
    skill_slug: str
    skill_name: str
    category: str
    priority: str
    reason: str
    install_command: str
    documentation_url: str | None = None


class DiagnosticIntegrations:
    """Hook points for diagnostic enhancement skills."""

    def __init__(self):
        """Initialize with integration hooks data."""
        self.hooks = self._load_hooks()

    def _load_hooks(self) -> dict:
        """Load integration hooks JSON."""
        path = DATA_DIR / "integration-hooks.json"
        data = load_json(path)
        return data.get("hooks", {}) if data else {}

    def check_triggers(
        self,
        error_context: dict
    ) -> list[DiagnosticSuggestion]:
        """
        Check all diagnostic triggers and return suggestions.

        Args:
            error_context: Error context with trigger flags

        Returns:
            List of diagnostic suggestions
        """
        suggestions = []

        # Check diagnostic enhancement hooks
        diag_hooks = self.hooks.get("diagnostic_enhancement", {})
        suggestions.extend(self._check_category(
            diag_hooks, error_context, "diagnostic_enhancement"
        ))

        # Check recovery automation hooks
        recovery_hooks = self.hooks.get("recovery_automation", {})
        suggestions.extend(self._check_category(
            recovery_hooks, error_context, "recovery_automation"
        ))

        # Check notification hooks
        notify_hooks = self.hooks.get("notifications", {})
        suggestions.extend(self._check_category(
            notify_hooks, error_context, "notifications"
        ))

        return suggestions

    def _check_category(
        self,
        hooks: dict,
        context: dict,
        category: str
    ) -> list[DiagnosticSuggestion]:
        """Check hooks in a category."""
        suggestions = []

        for skill_slug, hook_config in hooks.items():
            if not hook_config.get("enabled", False):
                # Only suggest if hook is enabled
                continue

            trigger_on = hook_config.get("trigger_on", [])
            if self._should_trigger(trigger_on, context):
                suggestions.append(self._create_suggestion(
                    skill_slug, hook_config, category, context
                ))

        return suggestions

    def _should_trigger(
        self,
        trigger_conditions: list[str],
        context: dict
    ) -> bool:
        """Check if any trigger condition is met."""
        for condition in trigger_conditions:
            if context.get(condition, False):
                return True
        return False

    def _create_suggestion(
        self,
        skill_slug: str,
        hook_config: dict,
        category: str,
        context: dict
    ) -> DiagnosticSuggestion:
        """Create diagnostic suggestion from hook config."""
        # Generate human-readable skill name
        skill_name = skill_slug.replace("-", " ").title()

        # Generate reason based on trigger
        trigger_on = hook_config.get("trigger_on", [])
        matched_triggers = [
            t for t in trigger_on if context.get(t, False)
        ]
        reason = hook_config.get("description", "")
        if matched_triggers:
            reason = f"{reason} (Triggered by: {', '.join(matched_triggers)})"

        return DiagnosticSuggestion(
            skill_slug=skill_slug,
            skill_name=skill_name,
            category=category,
            priority=hook_config.get("priority", "MEDIUM"),
            reason=reason,
            install_command=hook_config.get(
                "install_command",
                f"openclaw skills install {skill_slug}"
            )
        )

    def check_specific_skill(
        self,
        skill_slug: str,
        category: str,
        error_context: dict
    ) -> DiagnosticSuggestion | None:
        """Check if a specific skill should be suggested.

        Args:
            skill_slug: Skill to check (e.g. "debug-pro")
            category: Hook category (e.g. "diagnostic_enhancement")
            error_context: Error context dict

        Returns:
            Suggestion or None
        """
        hooks = self.hooks.get(category, {})
        hook = hooks.get(skill_slug, {})
        trigger_on = hook.get("trigger_on", [])
        if self._should_trigger(trigger_on, error_context):
            return self._create_suggestion(
                skill_slug, hook, category, error_context
            )
        return None
```

### scripts/lib/doc_fetcher.py

```python
"""Documentation fetcher for OpenClaw error codes and references."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from .utils import DATA_DIR, save_json


class DocFetcher:
    """Fetch and update OpenClaw documentation references."""

    DOCS_BASE = "https://docs.openclaw.ai"
    ERROR_CODES_URL = f"{DOCS_BASE}/api/error-codes.json"

    def __init__(self):
        """Initialize doc fetcher."""
        self.error_patterns_file = DATA_DIR / "error-patterns.json"

    def check_reachability(self) -> bool:
        """
        Check if OpenClaw docs are reachable.

        Returns:
            True if docs can be reached
        """
        try:
            result = subprocess.run(
                ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", self.DOCS_BASE],
                capture_output=True,
                text=True,
                timeout=10,
                check=False
            )
            return result.stdout.strip() == "200"
        except Exception:
            return False

    def fetch_error_codes(self) -> dict | None:
        """
        Fetch latest error codes from docs.

        Returns:
            Error codes data or None if fetch failed
        """
        try:
            result = subprocess.run(
                ["curl", "-s", self.ERROR_CODES_URL],
                capture_output=True,
                text=True,
                timeout=30,
                check=False
            )

            if result.returncode == 0 and result.stdout.strip():
                return json.loads(result.stdout)
        except Exception:
            pass

        return None

    def update_error_patterns(self) -> tuple[bool, int]:
        """
        Update local error patterns with new codes from docs.

        Returns:
            Tuple of (success, new_codes_count)
        """
        # Load current patterns
        current_data = {}
        if self.error_patterns_file.exists():
            try:
                with open(self.error_patterns_file, 'r') as f:
                    current_data = json.load(f)
            except Exception:
                pass

        current_patterns = current_data.get("patterns", [])
        current_codes = {p.get("code") for p in current_patterns if p.get("code")}

        # Fetch latest from docs
        remote_data = self.fetch_error_codes()
        if not remote_data:
            return False, 0

        remote_patterns = remote_data.get("patterns", [])
        new_count = 0

        # Merge new patterns
        for pattern in remote_patterns:
            code = pattern.get("code")
            if code and code not in current_codes:
                current_patterns.append(pattern)
                current_codes.add(code)
                new_count += 1

        # Save updated patterns
        if new_count > 0:
            updated_data = {"patterns": current_patterns}
            if save_json(self.error_patterns_file, updated_data):
                return True, new_count

        return new_count == 0, new_count

    def get_version_info(self) -> dict:
        """
        Get current OpenClaw version information.

        Returns:
            Dict with version, latest, update_available
        """
        try:
            # Get current version
            result = subprocess.run(
                ["openclaw", "--version"],
                capture_output=True,
                text=True,
                timeout=5,
                check=False
            )

            current = "unknown"
            if result.returncode == 0:
                current = result.stdout.strip().split()[-1]

            # Get latest from npm
            result = subprocess.run(
                ["npm", "view", "openclaw", "version"],
                capture_output=True,
                text=True,
                timeout=10,
                check=False
            )

            latest = "unknown"
            if result.returncode == 0:
                latest = result.stdout.strip()

            return {
                "current": current,
                "latest": latest,
                "update_available": current != "unknown" and latest != "unknown" and current != latest
            }
        except Exception:
            return {
                "current": "unknown",
                "latest": "unknown",
                "update_available": False
            }
```

### scripts/lib/error_database.py

```python
"""Error pattern matching engine for OpenClaw diagnostics."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

from .utils import DATA_DIR, load_json


@dataclass
class ErrorPattern:
    """Structured error pattern with diagnostic metadata."""
    id: str
    category: str
    code: str
    pattern: str
    severity: str
    title: str
    description: str
    causes: list[str]
    fix_steps: list[str]
    fix_recipe_id: str
    related_codes: list[str]
    doc_url: str


class ErrorDatabase:
    """Multi-layer error pattern matching database."""

    def __init__(self):
        """Initialize and load error patterns from JSON."""
        self.patterns: list[ErrorPattern] = []
        self._load_patterns()

    def _load_patterns(self) -> None:
        """Load error patterns from data/error-patterns.json."""
        data = load_json(DATA_DIR / "error-patterns.json")
        if data:
            self.patterns = self._parse_patterns(data)

    def _parse_patterns(self, data: dict) -> list[ErrorPattern]:
        """
        Convert JSON data to ErrorPattern instances.

        Args:
            data: Loaded JSON dict with patterns key

        Returns:
            List of ErrorPattern instances
        """
        patterns = []
        for item in data.get("patterns", []):
            try:
                pattern = ErrorPattern(
                    id=item.get("id", ""),
                    category=item.get("category", ""),
                    code=item.get("code", ""),
                    pattern=item.get("pattern", ""),
                    severity=item.get("severity", "medium"),
                    title=item.get("title", ""),
                    description=item.get("description", ""),
                    causes=item.get("causes", []),
                    fix_steps=item.get("fix_steps", []),
                    fix_recipe_id=item.get("fix_recipe_id", ""),
                    related_codes=item.get("related_codes", []),
                    doc_url=item.get("doc_url", "")
                )
                patterns.append(pattern)
            except (KeyError, TypeError):
                continue
        return patterns

    def match_exact_code(self, code: str) -> list[ErrorPattern]:
        """
        Layer 1: Exact error code matching.

        Args:
            code: Error code to match

        Returns:
            List of matching ErrorPattern instances
        """
        code_upper = code.upper()
        return [p for p in self.patterns if p.code.upper() == code_upper]

    def match_regex(self, text: str) -> list[ErrorPattern]:
        """
        Layer 2: Regex pattern matching.

        Args:
            text: Text to search for pattern matches

        Returns:
            List of matching ErrorPattern instances
        """
        matches = []
        for pattern in self.patterns:
            if pattern.pattern:
                try:
                    if re.search(pattern.pattern, text, re.IGNORECASE):
                        matches.append(pattern)
                except re.error:
                    continue
        return matches

    def match_semantic(self, text: str) -> list[ErrorPattern]:
        """
        Layer 3: Keyword-based semantic matching.

        Args:
            text: Text to search for semantic matches

        Returns:
            List of matching ErrorPattern instances scored by relevance
        """
        text_lower = text.lower()
        words = set(re.findall(r'\w+', text_lower))

        scored_patterns = []
        for pattern in self.patterns:
            score = 0

            # Score against title
            title_words = set(re.findall(r'\w+', pattern.title.lower()))
            score += len(words & title_words) * 3

            # Score against description
            desc_words = set(re.findall(r'\w+', pattern.description.lower()))
            score += len(words & desc_words) * 2

            # Score against causes
            for cause in pattern.causes:
                cause_words = set(re.findall(r'\w+', cause.lower()))
                score += len(words & cause_words)

            if score > 0:
                scored_patterns.append((score, pattern))

        # Sort by score descending and return patterns
        scored_patterns.sort(key=lambda x: x[0], reverse=True)
        return [p for _, p in scored_patterns[:5]]  # Top 5 semantic matches

    def diagnose(self, text: str, code: str | None = None) -> list[ErrorPattern]:
        """
        Run all matching layers and return deduplicated results.

        Args:
            text: Error text to diagnose
            code: Optional error code for exact matching

        Returns:
            List of matching ErrorPattern instances sorted by severity
        """
        matches = []
        seen_ids = set()

        # Layer 1: Exact code match
        if code:
            for pattern in self.match_exact_code(code):
                if pattern.id not in seen_ids:
                    matches.append(pattern)
                    seen_ids.add(pattern.id)

        # Layer 2: Regex match
        for pattern in self.match_regex(text):
            if pattern.id not in seen_ids:
                matches.append(pattern)
                seen_ids.add(pattern.id)

        # Layer 3: Semantic match
        for pattern in self.match_semantic(text):
            if pattern.id not in seen_ids:
                matches.append(pattern)
                seen_ids.add(pattern.id)

        # Sort by severity
        severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        matches.sort(key=lambda p: severity_order.get(p.severity, 4))

        return matches

    def get_by_id(self, pattern_id: str) -> ErrorPattern | None:
        """Get pattern by ID."""
        for pattern in self.patterns:
            if pattern.id == pattern_id:
                return pattern
        return None

    def get_by_category(self, category: str) -> list[ErrorPattern]:
        """Get all patterns in a category."""
        return [p for p in self.patterns if p.category.lower() == category.lower()]

    def list_categories(self) -> list[str]:
        """Get list of unique categories."""
        return sorted(set(p.category for p in self.patterns))
```

### scripts/lib/error_extraction_helpers.py

```python
"""Helper functions for extracting error metadata from text."""
from __future__ import annotations

import re

TIMESTAMP_PATTERNS = [
    r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}',
    r'\[\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\]',
]


def extract_timestamp(line: str) -> str | None:
    """Extract timestamp from line.

    Args:
        line: Line text

    Returns:
        Timestamp string or None
    """
    for pattern in TIMESTAMP_PATTERNS:
        match = re.search(pattern, line)
        if match:
            return match.group(0)
    return None


def extract_error_code(text: str) -> str | None:
    """Extract error code from text.

    Common patterns:
    - NOT_LINKED, AGENT_TIMEOUT, CONFIG_INVALID
    - HTTP 404, HTTP 500

    Args:
        text: Text to search

    Returns:
        Error code or None
    """
    # OpenClaw style codes (CAPS_WITH_UNDERSCORES)
    code_match = re.search(r'\b([A-Z][A-Z_]{3,})\b', text)
    if code_match:
        return code_match.group(1)

    # HTTP status codes
    http_match = re.search(r'HTTP\s+([4-5]\d{2})', text, re.IGNORECASE)
    if http_match:
        return f"HTTP_{http_match.group(1)}"

    return None
```

### scripts/lib/error_fixer_display.py

```python
"""Display helpers for error-fixer CLI output."""
from __future__ import annotations

from rich.console import Console
from rich.panel import Panel


def display_suggestions(
    console: Console,
    suggestions: list,
    title: str,
    header: str,
    border_color: str
) -> None:
    """Display skill suggestions panel.

    Args:
        console: Rich console
        suggestions: List of suggestion objects with priority/reason/benefit/install_command
        title: Panel title
        header: Header text
        border_color: Panel border color
    """
    console.print("\n")
    content = []
    content.append(f"[bold {border_color}]{header}[/bold {border_color}]\n")

    for sug in suggestions:
        priority_color = "red" if sug.priority == "HIGH" else "yellow"
        content.append(
            f"[{priority_color} bold]🔧 {sug.skill_name}[/{priority_color} bold] "
            f"[{priority_color}]{sug.priority} PRIORITY[/{priority_color}]"
        )
        content.append(f"   Reason: {sug.reason}")
        content.append(f"   Benefit: {sug.benefit}")
        content.append(f"   [dim]Install: {sug.install_command}[/dim]\n")

    panel = Panel(
        "\n".join(content),
        title=f"[bold]{title}[/bold]",
        border_style=border_color
    )
    console.print(panel)


def display_integration_suggestions(
    console: Console,
    suggestions: list,
    title: str,
    header: str,
    border_color: str
) -> None:
    """Display integration suggestions panel.

    Args:
        console: Rich console
        suggestions: List of integration suggestion objects
        title: Panel title
        header: Header text
        border_color: Panel border color
    """
    console.print("\n")
    content = []
    content.append(f"[bold {border_color}]{header}[/bold {border_color}]\n")

    for sug in suggestions:
        priority_color = "red" if sug.priority == "HIGH" else "yellow"
        content.append(
            f"[{priority_color} bold]🐙 {sug.skill_name}[/{priority_color} bold] "
            f"[{priority_color}]{sug.priority} PRIORITY[/{priority_color}]"
        )
        content.append(f"   Reason: {sug.reason}")
        content.append(f"   Benefit: {sug.benefit}")
        content.append(f"   [dim]Install: {sug.install_command}[/dim]")
        if hasattr(sug, 'config_example') and sug.config_example:
            content.append(f"   [dim]Config: {sug.config_example}[/dim]")
        content.append("")

    panel = Panel(
        "\n".join(content),
        title=f"[bold]{title}[/bold]",
        border_style=border_color
    )
    console.print(panel)
```

### scripts/lib/error_parser.py

```python
"""Log and error text parser for OpenClaw diagnostics."""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from .error_extraction_helpers import extract_timestamp, extract_error_code


@dataclass
class ParsedError:
    """Structured parsed error with metadata."""
    raw_text: str
    error_code: str | None
    error_message: str
    source: str  # "log" | "stderr" | "json" | "stacktrace"
    line_number: int | None
    timestamp: str | None
    context_lines: list[str]


ERROR_PATTERNS = [
    r'(?i)(error|fatal|exception|failed|failure):\s*(.+)',
    r'(?i)(\w+Error):\s*(.+)',
    r'(?i)code:\s*([A-Z_]+)',
    r'(?i)HTTP\s+([4-5]\d{2})',
]


class ErrorParser:
    """Parser for extracting errors from logs and text."""

    def parse_log_file(self, path: Path) -> list[ParsedError]:
        """Parse log file for errors."""
        errors = []
        if not path.exists():
            return errors

        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()

            for i, line in enumerate(lines, start=1):
                error = self._detect_error_line(line, i)
                if error:
                    start = max(0, i - 3)
                    end = min(len(lines), i + 2)
                    error.context_lines = [lines[j].rstrip() for j in range(start, end)]
                    errors.append(error)
        except IOError:
            pass

        return errors

    def parse_text(self, text: str) -> list[ParsedError]:
        """Parse arbitrary text for errors."""
        errors = []
        lines = text.split('\n')

        for i, line in enumerate(lines, start=1):
            error = self._detect_error_line(line, i)
            if error:
                start = max(0, i - 3)
                end = min(len(lines), i + 2)
                error.context_lines = lines[start:end]
                errors.append(error)

        return errors

    def parse_json_error(self, text: str) -> ParsedError | None:
        """Parse OpenClaw JSON error format.

        Expected: {"code": "ERROR_CODE", "message": "...", "details": {...}}
        """
        try:
            data = json.loads(text)
            if isinstance(data, dict) and "code" in data and "message" in data:
                return ParsedError(
                    raw_text=text,
                    error_code=data.get("code"),
                    error_message=data.get("message", ""),
                    source="json",
                    line_number=None,
                    timestamp=data.get("timestamp"),
                    context_lines=[text]
                )
        except (json.JSONDecodeError, ValueError):
            pass
        return None

    def _detect_error_line(self, line: str, line_num: int) -> ParsedError | None:
        """Detect if line contains error using regex patterns."""
        line_stripped = line.strip()
        if not line_stripped:
            return None

        timestamp = extract_timestamp(line)

        for pattern in ERROR_PATTERNS:
            match = re.search(pattern, line)
            if match:
                error_code = extract_error_code(line)
                message = match.group(2) if len(match.groups()) >= 2 else match.group(0)

                return ParsedError(
                    raw_text=line_stripped,
                    error_code=error_code,
                    error_message=message.strip(),
                    source="log",
                    line_number=line_num,
                    timestamp=timestamp,
                    context_lines=[]
                )

        error_code = extract_error_code(line)
        if error_code:
            return ParsedError(
                raw_text=line_stripped,
                error_code=error_code,
                error_message=line_stripped,
                source="log",
                line_number=line_num,
                timestamp=timestamp,
                context_lines=[]
            )

        return None

    def parse_stdin(self) -> list[ParsedError]:
        """Parse errors from stdin."""
        text = sys.stdin.read()
        return self.parse_text(text)
```

### scripts/lib/fix_engine.py

```python
"""Auto-fix execution engine for OpenClaw diagnostics."""
from __future__ import annotations

import time
from dataclasses import dataclass, field

from .utils import DATA_DIR, load_json
from .fix_step_executor import execute_step
from .fix_execution_tracker import build_error_context, build_execution_metadata
from .diagnostic_integrations import DiagnosticIntegrations, DiagnosticSuggestion
from .recovery_integrations import RecoveryIntegrations, RecoverySuggestion


@dataclass
class FixRecipe:
    """Structured fix recipe with execution metadata."""
    id: str
    title: str
    safe_auto: bool
    description: str
    steps: list[dict]
    rollback: str | None
    requires_restart: bool


@dataclass
class FixResult:
    """Result of fix execution."""
    recipe_id: str
    success: bool
    message: str
    actions_taken: list[str]
    needs_manual: list[str]
    diagnostic_suggestions: list[DiagnosticSuggestion] = field(default_factory=list)
    recovery_suggestions: list[RecoverySuggestion] = field(default_factory=list)
    execution_metadata: dict = field(default_factory=dict)


class FixEngine:
    """Engine for executing automated fixes."""

    def __init__(self):
        """Initialize and load fix recipes from JSON."""
        self.recipes: dict[str, FixRecipe] = {}
        self.diag_integrations = DiagnosticIntegrations()
        self.recovery_integrations = RecoveryIntegrations()
        self._load_recipes()

    def _load_recipes(self) -> None:
        """Load fix recipes from data/fix-recipes.json."""
        data = load_json(DATA_DIR / "fix-recipes.json")
        if data:
            self.recipes = self._parse_recipes(data)

    def _parse_recipes(self, data: dict) -> dict[str, FixRecipe]:
        """Convert JSON data to FixRecipe instances."""
        recipes = {}
        for item in data.get("recipes", []):
            try:
                recipe = FixRecipe(
                    id=item.get("id", ""),
                    title=item.get("title", ""),
                    safe_auto=item.get("safe_auto", False),
                    description=item.get("description", ""),
                    steps=item.get("steps", []),
                    rollback=item.get("rollback"),
                    requires_restart=item.get("requires_restart", False)
                )
                recipes[recipe.id] = recipe
            except (KeyError, TypeError):
                continue
        return recipes

    def get_recipe(self, recipe_id: str) -> FixRecipe | None:
        """Get recipe by ID."""
        return self.recipes.get(recipe_id)

    def can_auto_fix(self, recipe_id: str) -> bool:
        """Check if recipe is safe for auto-execution."""
        recipe = self.get_recipe(recipe_id)
        return recipe.safe_auto if recipe else False

    def execute(
        self,
        recipe_id: str,
        dry_run: bool = False,
        params: dict | None = None
    ) -> FixResult:
        """Execute fix recipe.

        Args:
            recipe_id: Recipe ID to execute
            dry_run: If True, only describe actions without executing
            params: Parameter substitution dict

        Returns:
            FixResult with execution details
        """
        recipe = self.get_recipe(recipe_id)
        if not recipe:
            return FixResult(
                recipe_id=recipe_id, success=False,
                message=f"Recipe not found: {recipe_id}",
                actions_taken=[], needs_manual=[]
            )

        if params is None:
            params = {}

        # Track execution timing
        start_time = time.time()
        actions = []
        needs_manual = []
        steps_failed = 0

        for i, step in enumerate(recipe.steps, start=1):
            success, message = execute_step(step, dry_run, params)

            prefix = "[DRY RUN] " if dry_run else ""
            actions.append(f"{prefix}Step {i}: {message}")

            if not success:
                steps_failed += 1
                if not dry_run:
                    result = FixResult(
                        recipe_id=recipe_id, success=False,
                        message=f"Failed at step {i}: {message}",
                        actions_taken=actions, needs_manual=needs_manual
                    )
                    self._track_execution(recipe_id, result, start_time, params)
                    return result

        result = FixResult(
            recipe_id=recipe_id, success=True,
            message=f"Successfully executed {recipe.title}",
            actions_taken=actions, needs_manual=needs_manual
        )

        # Track execution and check triggers
        self._track_execution(recipe_id, result, start_time, params)

        return result

    def list_safe_recipes(self) -> list[FixRecipe]:
        """Get all recipes with safe_auto=True."""
        return [r for r in self.recipes.values() if r.safe_auto]

    def list_all_recipes(self) -> list[FixRecipe]:
        """Get all recipes."""
        return list(self.recipes.values())

    def _track_execution(
        self,
        recipe_id: str,
        result: FixResult,
        start_time: float,
        params: dict
    ) -> None:
        """Track execution and check integration triggers."""
        metadata = build_execution_metadata(
            start_time, result.actions_taken, result.needs_manual, params
        )
        result.execution_metadata = metadata

        # Track for evolver
        self.recovery_integrations.track_execution(
            recipe_id, result.success, metadata
        )

        # Build context and check triggers
        error_context = build_error_context(
            recipe_id, result.success,
            result.actions_taken, result.needs_manual, metadata
        )
        result.diagnostic_suggestions = self.diag_integrations.check_triggers(
            error_context
        )
        result.recovery_suggestions = self.recovery_integrations.check_triggers(
            error_context
        )
```

### scripts/lib/fix_execution_tracker.py

```python
"""Fix execution tracking and error context building."""
from __future__ import annotations

import time


def build_error_context(
    recipe_id: str,
    success: bool,
    actions_taken: list[str],
    needs_manual: list[str],
    metadata: dict
) -> dict:
    """Build error context dict for trigger checking.

    Args:
        recipe_id: Recipe ID that was executed
        success: Whether execution succeeded
        actions_taken: List of action descriptions
        needs_manual: List of manual steps needed
        metadata: Execution metadata

    Returns:
        Context dict with trigger flags
    """
    return {
        "recipe_id": recipe_id,
        "auto_fix_failed": not success,
        "manual_intervention_needed": len(needs_manual) > 0,
        "complex_stack_trace": False,
        "sandbox_error": "sandbox" in recipe_id.lower(),
        "container_timeout": "timeout" in recipe_id.lower(),
        "repeated_error": False,
        "learning_opportunity": not success,
        "fix_applied": success,
        "multi_step_fix_needed": len(actions_taken) > 3,
        "critical_error": not success and "critical" in recipe_id.lower(),
        "unresolved_error": not success,
        "steps_executed": metadata.get("steps_executed", 0),
        "needs_manual_count": metadata.get("needs_manual_count", 0),
        "config_context": metadata.get("config_context", {})
    }


def build_execution_metadata(
    start_time: float,
    actions_taken: list[str],
    needs_manual: list[str],
    params: dict
) -> dict:
    """Build execution metadata dict.

    Args:
        start_time: Execution start timestamp
        actions_taken: List of action descriptions
        needs_manual: List of manual steps
        params: Execution parameters

    Returns:
        Metadata dict
    """
    duration_ms = int((time.time() - start_time) * 1000)
    return {
        "duration_ms": duration_ms,
        "steps_executed": len(actions_taken),
        "needs_manual_count": len(needs_manual),
        "execution_mode": (
            "dry_run" if "[DRY RUN]" in str(actions_taken) else "auto"
        ),
        "config_context": params.get("config_context", {})
    }
```

### scripts/lib/fix_step_executor.py

```python
"""Step execution logic for the fix engine."""
from __future__ import annotations

from pathlib import Path

from .utils import run_command, get_config, save_json, CONFIG_FILE


def substitute_params(text: str, params: dict) -> str:
    """Replace {key} placeholders with values from params dict.

    Args:
        text: Text with {placeholder} markers
        params: Dict with replacement values

    Returns:
        Text with substitutions applied
    """
    for key, value in params.items():
        text = text.replace(f"{{{key}}}", str(value))
    return text


def execute_step(
    step: dict,
    dry_run: bool,
    params: dict
) -> tuple[bool, str]:
    """Execute a single recipe step.

    Args:
        step: Step dict with type and data
        dry_run: If True, only describe action
        params: Parameter substitution dict

    Returns:
        Tuple of (success, message)
    """
    step_type = step.get("type", "")

    if step_type == "command":
        return _execute_command_step(step, dry_run, params)
    elif step_type == "config_set":
        return _execute_config_set_step(step, dry_run, params)
    elif step_type == "file_op":
        return _execute_file_op_step(step, dry_run, params)
    elif step_type == "message":
        message = substitute_params(step.get("message", ""), params)
        return True, message
    else:
        return False, f"Unknown step type: {step_type}"


def _execute_command_step(step: dict, dry_run: bool, params: dict) -> tuple[bool, str]:
    """Execute a command step."""
    cmd = substitute_params(step.get("command", ""), params)

    if dry_run:
        return True, f"Would run: {cmd}"

    returncode, stdout, stderr = run_command(cmd.split())
    if returncode == 0:
        return True, f"Executed: {cmd}"
    else:
        return False, f"Command failed: {stderr}"


def _execute_config_set_step(step: dict, dry_run: bool, params: dict) -> tuple[bool, str]:
    """Execute a config_set step."""
    key = substitute_params(step.get("key", ""), params)
    value = substitute_params(step.get("value", ""), params)

    if dry_run:
        return True, f"Would set config {key}={value}"

    config = get_config() or {}
    keys = key.split(".")
    current = config
    for k in keys[:-1]:
        if k not in current:
            current[k] = {}
        current = current[k]
    current[keys[-1]] = value

    if save_json(CONFIG_FILE, config):
        return True, f"Set config {key}={value}"
    else:
        return False, "Failed to save config"


def _execute_file_op_step(step: dict, dry_run: bool, params: dict) -> tuple[bool, str]:
    """Execute a file operation step."""
    operation = step.get("operation", "")
    path = Path(substitute_params(step.get("path", ""), params))

    if dry_run:
        return True, f"Would perform file op: {operation} on {path}"

    try:
        if operation == "create":
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
            return True, f"Created file: {path}"
        elif operation == "delete":
            path.unlink(missing_ok=True)
            return True, f"Deleted file: {path}"
        elif operation == "mkdir":
            path.mkdir(parents=True, exist_ok=True)
            return True, f"Created directory: {path}"
        else:
            return False, f"Unknown file operation: {operation}"
    except Exception as e:
        return False, f"File operation failed: {e}"
```

### scripts/lib/notification_hooks.py

```python
"""Notification and integration skill hooks for OpenClaw Doctor Pro."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from .utils import DATA_DIR, load_json


@dataclass
class IntegrationSuggestion:
    """Suggestion for notification/integration skill."""
    skill_slug: str
    skill_name: str
    priority: str
    reason: str
    benefit: str
    install_command: str
    config_example: str | None = None


class NotificationHooks:
    """Manages notification and integration skill hooks."""

    def __init__(self):
        """Initialize notification hooks."""
        self.hooks = self._load_hooks()
        self.error_patterns = self._load_error_patterns()

    def _load_hooks(self) -> dict:
        """Load integration hooks configuration."""
        hooks_file = DATA_DIR / "integration-hooks.json"
        data = load_json(hooks_file) if hooks_file.exists() else {}
        return data.get("hooks", {}).get("notifications", {})

    def _load_error_patterns(self) -> dict:
        """Load known error patterns."""
        patterns_file = DATA_DIR / "error-patterns.json"
        return load_json(patterns_file) if patterns_file.exists() else {}

    def check_triggers(self, error_context: dict) -> list[IntegrationSuggestion]:
        """Check all notification triggers and return suggestions.

        Args:
            error_context: Context about error and fix attempt

        Returns:
            List of integration skill suggestions
        """
        suggestions = []

        github = self._check_github(error_context)
        if github:
            suggestions.append(github)

        slack = self._check_slack(error_context)
        if slack:
            suggestions.append(slack)

        discord = self._check_discord(error_context)
        if discord:
            suggestions.append(discord)

        return suggestions

    def _check_github(self, context: dict) -> IntegrationSuggestion | None:
        """Check if github integration should be suggested."""
        unresolved = context.get("unresolved", False)
        new_pattern = self._is_new_error_pattern(context)

        if not (unresolved or new_pattern):
            return None

        hook_config = self.hooks.get("github", {})
        reason = "Unresolved error pattern detected" if unresolved else "New error pattern detected"

        return IntegrationSuggestion(
            skill_slug="github",
            skill_name="github",
            priority=hook_config.get("priority", "HIGH"),
            reason=reason,
            benefit="Auto-report bugs to OpenClaw repo",
            install_command=hook_config.get("install_command", "openclaw skills install github"),
            config_example="Set GITHUB_TOKEN in .env"
        )

    def _check_slack(self, context: dict) -> IntegrationSuggestion | None:
        """Check if slack integration should be suggested."""
        critical = context.get("critical_error", False)
        team_env = self._detect_team_env()

        if not (critical and team_env):
            return None

        hook_config = self.hooks.get("slack-integration", {})

        return IntegrationSuggestion(
            skill_slug="slack-integration",
            skill_name="slack-integration",
            priority=hook_config.get("priority", "HIGH"),
            reason="Critical error in team environment",
            benefit="Alert team immediately",
            install_command=hook_config.get("install_command", "openclaw skills install slack-integration"),
            config_example="Set SLACK_WEBHOOK_URL in .env"
        )

    def _check_discord(self, context: dict) -> IntegrationSuggestion | None:
        """Check if discord integration should be suggested."""
        suggestion_count = context.get("skill_suggestions_count", 0)
        unclear = context.get("resolution_unclear", False)

        if not (suggestion_count >= 3 or unclear):
            return None

        hook_config = self.hooks.get("discord-bot", {})

        return IntegrationSuggestion(
            skill_slug="discord-bot",
            skill_name="discord-bot",
            priority=hook_config.get("priority", "MEDIUM"),
            reason="Community help may be beneficial",
            benefit="Get help from OpenClaw community",
            install_command=hook_config.get("install_command", "openclaw skills install discord-bot"),
            config_example="Join OpenClaw Discord server"
        )

    def _is_new_error_pattern(self, context: dict) -> bool:
        """Detect if error is a new pattern."""
        error_code = context.get("error_code")
        if not error_code:
            return False

        patterns = self.error_patterns.get("patterns", [])
        return not any(p.get("code") == error_code for p in patterns)

    def _detect_team_env(self) -> bool:
        """Detect if running in team environment."""
        # Check for .git directory
        git_dir = Path.cwd() / ".git"
        if git_dir.exists():
            return True

        # Check CI environment variables
        ci_vars = ["CI", "GITHUB_ACTIONS", "GITLAB_CI", "CIRCLECI"]
        if any(os.getenv(var) for var in ci_vars):
            return True

        return False
```

### scripts/lib/recommendation_engine.py

```python
"""Recommendation engine for ClawHub skills."""
from __future__ import annotations

from dataclasses import dataclass

from .clawhub_client import ClawHubClient, SkillInfo
from .config_analyzer import ConfigAnalyzer
from .complementary_skills import ComplementarySkillScorer
from .recommendation_scoring import score_skill


@dataclass
class Recommendation:
    """Skill recommendation with score and reason."""
    skill: SkillInfo
    score: float
    reasons: list[str]


class RecommendationEngine:
    """Smart skill recommendation system."""

    def __init__(self):
        """Initialize recommendation engine."""
        self.client = ClawHubClient()
        self.analyzer = ConfigAnalyzer()
        self.comp_scorer = ComplementarySkillScorer()

    def recommend(
        self,
        channel: str | None = None,
        use_case: str | None = None,
        top: int = 10
    ) -> list[Recommendation]:
        """
        Generate skill recommendations.

        Args:
            channel: Filter by channel name
            use_case: Use case keyword
            top: Maximum results

        Returns:
            List of ranked recommendations
        """
        # Build search query
        query_parts = []
        if channel:
            query_parts.append(channel)
        if use_case:
            query_parts.append(use_case)

        query = " ".join(query_parts) if query_parts else ""

        # Get installed skills for complementary scoring
        installed = [s.slug for s in self.client.list_installed()]

        # Search skills
        skills = self.client.search(query, limit=top * 2)

        # Score and filter
        recommendations = []
        for skill in skills:
            # Skip already installed skills
            if skill.slug in installed:
                continue

            score, reasons = score_skill(
                skill, channel, use_case, installed, self.comp_scorer
            )
            if score > 0:
                recommendations.append(Recommendation(
                    skill=skill,
                    score=score,
                    reasons=reasons
                ))

        # Sort by score descending
        recommendations.sort(key=lambda r: r.score, reverse=True)
        return recommendations[:top]

    def suggest_for_config(self) -> list[Recommendation]:
        """
        Auto-detect channels from config and recommend skills.

        Returns:
            Recommended skills for enabled channels
        """
        enabled_channels = self.analyzer.detect_channels()
        if not enabled_channels:
            return []

        all_recommendations = []
        seen_slugs = set()

        for channel in enabled_channels:
            recs = self.recommend(channel=channel, top=5)
            for rec in recs:
                if rec.skill.slug not in seen_slugs:
                    all_recommendations.append(rec)
                    seen_slugs.add(rec.skill.slug)

        # Re-sort by score
        all_recommendations.sort(key=lambda r: r.score, reverse=True)
        return all_recommendations[:10]

    def check_updates(self) -> list[tuple[SkillInfo, SkillInfo]]:
        """
        Check installed skills for updates.

        Returns:
            List of (installed_skill, latest_skill) tuples needing update
        """
        installed = self.client.list_installed()
        updates_available = []

        for installed_skill in installed:
            latest = self.client.get_skill_info(installed_skill.slug)
            if latest and latest.version != installed_skill.version:
                updates_available.append((installed_skill, latest))

        return updates_available

    def suggest_complementary(
        self,
        top: int = 10
    ) -> list[Recommendation]:
        """
        Suggest skills that complement installed skills.

        Args:
            top: Maximum results

        Returns:
            Recommended complementary skills
        """
        # Get installed skills
        installed = self.client.list_installed()
        installed_slugs = [s.slug for s in installed]

        if not installed_slugs:
            return []

        # Get complementary suggestions
        suggestions = self.comp_scorer.suggest_for_installed(
            installed_slugs, exclude_installed=True
        )

        # Convert to Recommendation objects
        recommendations = []
        for skill_slug, score, comp_reasons in suggestions[:top]:
            # Fetch skill info
            skill_info = self.client.get_skill_info(skill_slug)
            if skill_info:
                recommendations.append(Recommendation(
                    skill=skill_info,
                    score=score,
                    reasons=comp_reasons
                ))

        return recommendations
```

### scripts/lib/recommendation_scoring.py

```python
"""Scoring constants and logic for skill recommendations."""
from __future__ import annotations

from .clawhub_client import SkillInfo


# Channel-skill affinity mapping
CHANNEL_SKILLS = {
    "whatsapp": ["whatsapp-media", "whatsapp-status", "qr-code-gen"],
    "telegram": ["telegram-inline", "telegram-webhooks", "image-gen"],
    "discord": ["discord-voice", "discord-slash", "game-stats"],
    "slack": ["slack-workflows", "slack-apps", "jira-integration"],
    "signal": ["signal-groups", "privacy-tools"],
    "teams": ["teams-meetings", "sharepoint-integration"],
}

# Use case keywords
USE_CASE_KEYWORDS = {
    "calendar": ["calendar", "schedule", "meeting", "event", "reminder"],
    "image": ["image", "photo", "picture", "vision", "ocr", "generation"],
    "code": ["code", "github", "gitlab", "deploy", "ci/cd"],
    "automation": ["workflow", "automation", "task", "schedule"],
    "analytics": ["analytics", "metrics", "stats", "dashboard"],
}


def score_skill(
    skill: SkillInfo,
    channel: str | None,
    use_case: str | None,
    installed: list[str] | None = None,
    comp_scorer=None
) -> tuple[float, list[str]]:
    """Score skill relevance.

    Args:
        skill: Skill to score
        channel: Channel filter
        use_case: Use case filter
        installed: List of installed skill slugs
        comp_scorer: ComplementarySkillScorer instance

    Returns:
        Tuple of (score, reasons list)
    """
    score = 0.0
    reasons = []

    # Base score from verification and downloads
    if skill.verified:
        score += 2.0
        reasons.append("Verified skill")

    if skill.downloads > 1000:
        score += 1.0
        reasons.append("Popular (1000+ downloads)")
    elif skill.downloads > 100:
        score += 0.5

    # Channel affinity
    if channel:
        channel_lower = channel.lower()
        if channel_lower in CHANNEL_SKILLS:
            if any(s in skill.slug for s in CHANNEL_SKILLS[channel_lower]):
                score += 3.0
                reasons.append(f"Optimized for {channel}")

        if channel_lower in skill.name.lower() or channel_lower in skill.description.lower():
            score += 2.0
            reasons.append(f"Matches {channel} channel")

    # Use case matching
    if use_case:
        use_case_lower = use_case.lower()
        keywords = USE_CASE_KEYWORDS.get(use_case_lower, [use_case_lower])
        desc_lower = skill.description.lower()
        matches = sum(1 for kw in keywords if kw in desc_lower)
        if matches > 0:
            score += matches * 1.5
            reasons.append(f"Matches '{use_case}' use case")

    # Tag matching
    if skill.tags:
        if channel and channel.lower() in [t.lower() for t in skill.tags]:
            score += 1.0
        if use_case and use_case.lower() in [t.lower() for t in skill.tags]:
            score += 1.0

    # Complementary skill bonus
    if installed and comp_scorer:
        comp_score, comp_reasons = comp_scorer.score_match(
            installed, skill.slug
        )
        score += comp_score
        reasons.extend(comp_reasons)

    return score, reasons
```

### scripts/lib/recovery_integrations.py

```python
"""Recovery automation skill integration hooks for OpenClaw Doctor Pro."""
from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path

from .utils import DATA_DIR, load_json, save_json


HISTORY_FILE = DATA_DIR / "fix-execution-history.json"
MIN_ATTEMPTS_FOR_EVOLVER = 5
SUCCESS_RATE_THRESHOLD = 0.8
MULTI_STEP_THRESHOLD = 3
MULTI_CHANNEL_THRESHOLD = 2


@dataclass
class RecoverySuggestion:
    """Suggestion for recovery automation skill."""
    skill_slug: str
    skill_name: str
    priority: str
    reason: str
    benefit: str
    install_command: str


class RecoveryIntegrations:
    """Manages recovery automation skill integrations."""

    def __init__(self):
        """Initialize recovery integrations."""
        self.hooks = self._load_hooks()
        self.history = self._load_history()

    def _load_hooks(self) -> dict:
        """Load integration hooks configuration."""
        hooks_file = DATA_DIR / "integration-hooks.json"
        data = load_json(hooks_file) if hooks_file.exists() else {}
        return data.get("hooks", {}).get("recovery_automation", {})

    def _load_history(self) -> dict:
        """Load fix execution history."""
        if HISTORY_FILE.exists():
            return load_json(HISTORY_FILE)
        return {"executions": [], "success_rates": {}}

    def _save_history(self) -> None:
        """Save fix execution history."""
        save_json(HISTORY_FILE, self.history)

    def track_execution(
        self,
        recipe_id: str,
        success: bool,
        metadata: dict
    ) -> None:
        """Track fix execution for evolver analysis.

        Args:
            recipe_id: Fix recipe ID
            success: Whether fix succeeded
            metadata: Additional execution metadata
        """
        execution = {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "recipe_id": recipe_id,
            "success": success,
            **metadata
        }

        self.history["executions"].append(execution)
        self._update_success_rates(recipe_id, success)
        self._save_history()

    def _update_success_rates(self, recipe_id: str, success: bool) -> None:
        """Update success rate for recipe."""
        rates = self.history.get("success_rates", {})

        if recipe_id not in rates:
            rates[recipe_id] = {"total": 0, "success": 0, "rate": 0.0}

        rates[recipe_id]["total"] += 1
        if success:
            rates[recipe_id]["success"] += 1

        total = rates[recipe_id]["total"]
        successes = rates[recipe_id]["success"]
        rates[recipe_id]["rate"] = successes / total if total > 0 else 0.0

        self.history["success_rates"] = rates

    def calculate_success_rate(self, recipe_id: str) -> float:
        """Calculate success rate from history.

        Args:
            recipe_id: Fix recipe ID

        Returns:
            Success rate (0.0 to 1.0)
        """
        rates = self.history.get("success_rates", {})
        if recipe_id in rates:
            return rates[recipe_id]["rate"]
        return 1.0

    def check_triggers(self, fix_context: dict) -> list[RecoverySuggestion]:
        """Check all recovery triggers and return suggestions.

        Args:
            fix_context: Context about fix execution

        Returns:
            List of recovery skill suggestions
        """
        suggestions = []

        evolver = self._check_evolver(fix_context)
        if evolver:
            suggestions.append(evolver)

        workflow = self._check_workflow_builder(fix_context)
        if workflow:
            suggestions.append(workflow)

        multi_agent = self._check_multi_agent(fix_context)
        if multi_agent:
            suggestions.append(multi_agent)

        return suggestions

    def _check_evolver(self, context: dict) -> RecoverySuggestion | None:
        """Check if evolver should be suggested."""
        recipe_id = context.get("recipe_id")
        if not recipe_id:
            return None

        rates = self.history.get("success_rates", {})
        if recipe_id not in rates:
            return None

        stats = rates[recipe_id]
        if stats["total"] < MIN_ATTEMPTS_FOR_EVOLVER:
            return None

        if stats["rate"] >= SUCCESS_RATE_THRESHOLD:
            return None

        hook_config = self.hooks.get("evolver", {})
        return RecoverySuggestion(
            skill_slug="evolver",
            skill_name="evolver",
            priority=hook_config.get("priority", "HIGH"),
            reason=f"Fix success rate is {stats['rate']:.0%} ({stats['success']}/{stats['total']})",
            benefit="Auto-refine recipes based on outcomes",
            install_command=hook_config.get("install_command", "openclaw skills install evolver")
        )

    def _check_workflow_builder(self, context: dict) -> RecoverySuggestion | None:
        """Check if workflow-builder should be suggested."""
        steps_count = context.get("steps_executed", 0)
        manual_steps = context.get("needs_manual_count", 0)

        total_steps = steps_count + manual_steps
        if total_steps < MULTI_STEP_THRESHOLD:
            return None

        hook_config = self.hooks.get("workflow-builder", {})
        return RecoverySuggestion(
            skill_slug="workflow-builder",
            skill_name="workflow-builder",
            priority=hook_config.get("priority", "HIGH"),
            reason=f"Fix requires {total_steps} manual steps",
            benefit="Create reusable automated workflows",
            install_command=hook_config.get("install_command", "openclaw skills install workflow-builder")
        )

    def _check_multi_agent(self, context: dict) -> RecoverySuggestion | None:
        """Check if multi-agent should be suggested."""
        config_context = context.get("config_context", {})
        channels = config_context.get("channels_enabled", [])

        if len(channels) < MULTI_CHANNEL_THRESHOLD:
            return None

        hook_config = self.hooks.get("multi-agent", {})
        return RecoverySuggestion(
            skill_slug="multi-agent",
            skill_name="multi-agent",
            priority=hook_config.get("priority", "HIGH"),
            reason=f"Config has {len(channels)} channels enabled",
            benefit="Run multiple diagnostics simultaneously",
            install_command=hook_config.get("install_command", "openclaw skills install multi-agent")
        )
```

### scripts/lib/setup_helpers.py

```python
"""Helper functions for OpenClaw setup wizard."""
from __future__ import annotations

from pathlib import Path

from .utils import CONFIG_FILE, run_command, save_json, which_binary

AVAILABLE_CHANNELS = [
    "whatsapp", "telegram", "discord", "slack", "signal",
    "imessage", "teams", "matrix", "google-chat", "zalo", "bluebubbles"
]

AI_PROVIDERS = ["anthropic", "openai", "gemini"]


def install_pnpm() -> bool:
    """Install pnpm via npm."""
    code, _, _ = run_command(["npm", "install", "-g", "pnpm"], timeout=60)
    return code == 0


def install_openclaw() -> bool:
    """Install openclaw CLI via npm."""
    code, _, _ = run_command(["npm", "install", "-g", "openclaw"], timeout=120)
    return code == 0


def generate_config(channels: list[str], ai_config: dict) -> dict:
    """Generate openclaw.json configuration."""
    config = {
        "gateway": {
            "port": 18789,
            "bind": "0.0.0.0",
            "authMode": "token",
            "authToken": f"changeme-{hash(ai_config['api_key']) % 100000000:08d}"
        },
        "agent": {
            "model": ai_config["model"],
            "provider": ai_config["provider"],
            "workspace": str(Path.home() / "openclaw-workspace"),
            "sandboxMode": "relaxed"
        },
        "channels": {},
        "skills": {},
        "plugins": []
    }

    config["agent"][f"{ai_config['provider']}_api_key"] = ai_config["api_key"]

    for channel in channels:
        config["channels"][channel] = {
            "enabled": True,
            "dmPolicy": "whitelist",
            "allowFrom": []
        }

    return config


def save_config_with_backup(config: dict) -> bool:
    """Save config with backup of existing."""
    if CONFIG_FILE.exists():
        backup_file = CONFIG_FILE.with_suffix(".json.backup")
        try:
            import shutil
            shutil.copy2(CONFIG_FILE, backup_file)
        except Exception:
            pass

    return save_json(CONFIG_FILE, config)


def get_model_suggestion(provider: str) -> str:
    """Get default model for provider."""
    suggestions = {
        "anthropic": "claude-3-5-sonnet-20241022",
        "openai": "gpt-4o",
        "gemini": "gemini-2.0-flash-exp"
    }
    return suggestions.get(provider, "")
```

### scripts/lib/system_checks.py

```python
"""System and environment checks for OpenClaw diagnostics."""
from __future__ import annotations

import shutil
import socket
from pathlib import Path

from .utils import run_command, which_binary


def check_port_available(port: int) -> tuple[bool, str]:
    """Check if port is available."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex(('127.0.0.1', port))
            if result == 0:
                return True, "In use (OpenClaw running)"
            else:
                return False, "Available"
    except Exception as e:
        return False, f"Error: {e}"


def check_network_connectivity(host: str, port: int = 443) -> bool:
    """Check network connectivity to host."""
    try:
        socket.create_connection((host, port), timeout=5)
        return True
    except Exception:
        return False


def check_docker() -> tuple[bool, str]:
    """Check Docker availability."""
    if which_binary("docker"):
        code, stdout, stderr = run_command(["docker", "ps"], timeout=5)
        return code == 0, stdout if code == 0 else "Docker not running"
    return False, "Docker not installed"


def check_node_version() -> tuple[bool, str]:
    """Check Node.js version."""
    if not which_binary("node"):
        return False, "Not installed"

    code, stdout, stderr = run_command(["node", "--version"])
    if code != 0:
        return False, "Error checking version"

    version = stdout.strip().lstrip('v')
    try:
        major = int(version.split('.')[0])
        if major >= 22:
            return True, version
        else:
            return False, f"{version} (need >=22)"
    except Exception:
        return False, version


def check_disk_space(path: Path) -> tuple[int, int, int]:
    """
    Check disk space for path.

    Returns:
        Tuple of (total_gb, used_gb, free_gb)
    """
    try:
        stat = shutil.disk_usage(path)
        total_gb = stat.total // (1024 ** 3)
        used_gb = stat.used // (1024 ** 3)
        free_gb = stat.free // (1024 ** 3)
        return total_gb, used_gb, free_gb
    except Exception:
        return 0, 0, 0


def check_binary(name: str) -> bool:
    """Check if binary exists in PATH."""
    return which_binary(name) is not None
```

### scripts/lib/utils.py

```python
"""Shared utility functions for OpenClaw Doctor Pro."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel

# Path constants
OPENCLAW_DIR = Path.home() / ".openclaw"
CONFIG_FILE = OPENCLAW_DIR / "openclaw.json"
CREDENTIALS_DIR = OPENCLAW_DIR / "credentials"
DEFAULT_PORT = 18789

# Project paths
SKILL_DIR = Path(__file__).parent.parent.parent
DATA_DIR = SKILL_DIR / "data"
REFERENCES_DIR = SKILL_DIR / "references"

# Rich console instance
console = Console()


def check_mark(ok: bool) -> str:
    """Return green check mark if ok, red X otherwise."""
    return "[green]✓[/green]" if ok else "[red]✗[/red]"


def warn_mark() -> str:
    """Return yellow warning mark."""
    return "[yellow]⚠[/yellow]"


def load_json(path: Path) -> dict | None:
    """
    Safely load JSON file.

    Args:
        path: Path to JSON file

    Returns:
        Parsed JSON dict or None if error
    """
    try:
        if not path.exists():
            return None
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        console.print(f"[yellow]Warning: Failed to load {path}: {e}[/yellow]")
        return None


def save_json(path: Path, data: dict) -> bool:
    """
    Safely save JSON file.

    Args:
        path: Path to save JSON file
        data: Dictionary to save

    Returns:
        True if successful, False otherwise
    """
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        return True
    except (IOError, TypeError) as e:
        console.print(f"[red]Error: Failed to save {path}: {e}[/red]")
        return False


def get_config() -> dict | None:
    """
    Load OpenClaw configuration file.

    Returns:
        Configuration dict or None if not found
    """
    return load_json(CONFIG_FILE)


def run_command(cmd: list[str], timeout: int = 10) -> tuple[int, str, str]:
    """
    Execute command safely with timeout.

    Args:
        cmd: Command and arguments as list
        timeout: Timeout in seconds

    Returns:
        Tuple of (returncode, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", f"Command timed out after {timeout}s"
    except FileNotFoundError:
        return -1, "", f"Command not found: {cmd[0]}"
    except Exception as e:
        return -1, "", str(e)


def which_binary(name: str) -> str | None:
    """
    Find binary in PATH.

    Args:
        name: Binary name

    Returns:
        Full path to binary or None if not found
    """
    return shutil.which(name)


def format_panel(title: str, content: str, style: str = "blue") -> Panel:
    """
    Create Rich panel with formatted content.

    Args:
        title: Panel title
        content: Panel content
        style: Border style color

    Returns:
        Rich Panel instance
    """
    return Panel(content, title=title, border_style=style)
```

### scripts/self-updater.py

```python
#!/usr/bin/env python3
"""Self-update checker and executor for OpenClaw Doctor Pro."""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from scripts.lib.clawhub_client import ClawHubClient
from scripts.lib.doc_fetcher import DocFetcher
from scripts.lib.utils import which_binary

console = Console()


@click.command()
@click.option("--check", is_flag=True, help="Check what's outdated without updating")
@click.option("--update", is_flag=True, help="Fetch and apply updates")
@click.option("--docs-only", is_flag=True, help="Only update documentation references")
@click.option("--skills-only", is_flag=True, help="Only update skill cache")
@click.option("--json", "json_output", is_flag=True, help="Output as JSON")
def main(check, update, docs_only, skills_only, json_output):
    """OpenClaw Self-Update Management Tool."""
    doc_fetcher = DocFetcher()
    clawhub = ClawHubClient()

    # Check mode (default if no flags)
    if check or (not update and not docs_only and not skills_only):
        console.print("[bold]Checking for updates...[/bold]\n")

        status_data = {}

        # Check OpenClaw version
        version_info = doc_fetcher.get_version_info()
        status_data["openclaw"] = version_info

        # Check ClawHub CLI
        clawhub_available = which_binary("clawhub") is not None
        status_data["clawhub_cli"] = {"available": clawhub_available}

        # Check docs reachability
        docs_reachable = doc_fetcher.check_reachability()
        status_data["docs"] = {"reachable": docs_reachable}

        # Check cache freshness
        cache_fresh = clawhub._is_cache_fresh()
        status_data["cache"] = {"fresh": cache_fresh}

        if json_output:
            console.print_json(data=status_data)
            return

        # Display status table
        table = Table(title="Update Status", show_header=True)
        table.add_column("Component", style="cyan")
        table.add_column("Current", style="yellow")
        table.add_column("Latest", style="green")
        table.add_column("Status")

        # OpenClaw version
        update_badge = "[red]UPDATE AVAILABLE[/red]" if version_info["update_available"] else "[green]✓ Up to date[/green]"
        table.add_row(
            "OpenClaw",
            version_info["current"],
            version_info["latest"],
            update_badge
        )

        # ClawHub CLI
        cli_status = "[green]✓ Installed[/green]" if clawhub_available else "[red]✗ Not found[/red]"
        table.add_row("ClawHub CLI", "-", "-", cli_status)

        # Docs
        docs_status = "[green]✓ Reachable[/green]" if docs_reachable else "[yellow]⚠ Unreachable[/yellow]"
        table.add_row("Documentation", "-", "-", docs_status)

        # Cache
        cache_status = "[green]✓ Fresh[/green]" if cache_fresh else "[yellow]⚠ Stale[/yellow]"
        table.add_row("Skill Cache", "-", "-", cache_status)

        console.print(table)

        # Show update command if available
        if version_info["update_available"]:
            console.print("\n[bold yellow]To update OpenClaw:[/bold yellow]")
            console.print("  npm install -g openclaw@latest")

        return

    # Update mode
    if update or docs_only or skills_only:
        updates = []

        # Update docs
        if (update and not skills_only) or docs_only:
            console.print("[bold]Updating documentation...[/bold]")
            success, new_count = doc_fetcher.update_error_patterns()
            if success and new_count > 0:
                updates.append(f"Added {new_count} new error patterns from docs")
                console.print(f"[green]✓[/green] Added {new_count} new error patterns")
            elif success:
                console.print("[green]✓[/green] Documentation already up to date")
            else:
                console.print("[yellow]⚠[/yellow] Could not fetch documentation updates")

        # Update skill cache
        if (update and not docs_only) or skills_only:
            console.print("\n[bold]Refreshing skill cache...[/bold]")
            if clawhub.is_cli_available():
                if clawhub.refresh_cache():
                    updates.append("Refreshed ClawHub skill cache")
                    console.print("[green]✓[/green] Skill cache refreshed")
                else:
                    console.print("[yellow]⚠[/yellow] Could not refresh skill cache")
            else:
                console.print("[red]✗[/red] ClawHub CLI not available")

        # Update summary
        if updates:
            panel = Panel(
                "\n".join(f"• {u}" for u in updates),
                title="[bold green]Update Summary[/bold green]",
                border_style="green"
            )
            console.print("\n")
            console.print(panel)
        else:
            console.print("\n[yellow]No updates applied[/yellow]")


if __name__ == "__main__":
    main()
```

### scripts/setup-wizard.py

```python
#!/usr/bin/env python3
"""Interactive onboarding wizard for OpenClaw."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.table import Table

from scripts.lib.setup_helpers import (
    AI_PROVIDERS,
    AVAILABLE_CHANNELS,
    generate_config,
    get_model_suggestion,
    install_openclaw,
    install_pnpm,
    save_config_with_backup,
)
from scripts.lib.system_checks import check_binary, check_docker, check_node_version
from scripts.lib.utils import CONFIG_FILE, check_mark, run_command

console = Console()


def show_welcome():
    """Display welcome banner."""
    console.print(Panel(
        "[bold cyan]OpenClaw Interactive Setup\nSelf-hosted AI Gateway[/bold cyan]\n\nThis wizard will help you set up OpenClaw.",
        border_style="cyan"
    ))


def check_prerequisites() -> dict[str, bool]:
    """Check and display prerequisites."""
    console.print("\n[bold]Checking prerequisites...[/bold]\n")

    checks = {}
    table = Table(show_header=False)
    table.add_column("Requirement", style="cyan")
    table.add_column("Status")
    table.add_column("Action")

    node_ok, _ = check_node_version()
    checks["node"] = node_ok
    table.add_row("Node.js (>=22)", check_mark(node_ok), "" if node_ok else "Install via fnm")

    for name, key, action in [
        ("pnpm", "pnpm", "npm install -g pnpm"),
        ("openclaw CLI", "openclaw", "npm install -g openclaw"),
        ("git", "git", "git-scm.com"),
    ]:
        ok = check_binary(key)
        checks[key] = ok
        table.add_row(name, check_mark(ok), "" if ok else action)

    docker_ok, _ = check_docker()
    checks["docker"] = docker_ok
    table.add_row("docker (optional)", check_mark(docker_ok), "" if docker_ok else "docker.com")

    console.print(table)
    console.print()
    return checks


def select_channels(preselected: tuple = ()) -> list[str]:
    """Interactive channel selection."""
    if preselected:
        return list(preselected)

    console.print("\n[bold]Select channels (1,2,4 or Enter to skip):[/bold]")
    for i, ch in enumerate(AVAILABLE_CHANNELS, 1):
        console.print(f"  {i}. {ch}")

    selection = Prompt.ask("Channels", default="")
    if not selection:
        return []

    selected = []
    for num_str in selection.split(","):
        try:
            idx = int(num_str.strip()) - 1
            if 0 <= idx < len(AVAILABLE_CHANNELS):
                selected.append(AVAILABLE_CHANNELS[idx])
        except ValueError:
            pass

    return selected


def configure_ai_provider(provider: str | None = None) -> dict:
    """Configure AI provider."""
    console.print("\n[bold]Configure AI Provider:[/bold]")

    if not provider:
        for i, p in enumerate(AI_PROVIDERS, 1):
            console.print(f"  {i}. {p}")
        provider_idx = Prompt.ask("Select provider", choices=["1", "2", "3"], default="1")
        provider = AI_PROVIDERS[int(provider_idx) - 1]

    console.print(f"[cyan]Selected: {provider}[/cyan]")
    api_key = Prompt.ask(f"Enter {provider} API key", password=True)
    model = Prompt.ask("Model name", default=get_model_suggestion(provider))

    return {"provider": provider, "api_key": api_key, "model": model}


@click.command()
@click.option("--non-interactive", is_flag=True, help="Use defaults")
@click.option("--channel", multiple=True, help="Pre-select channels")
@click.option("--provider", type=click.Choice(AI_PROVIDERS), help="AI provider")
@click.option("--check-only", is_flag=True, help="Only check prerequisites")
def main(non_interactive, channel, provider, check_only):
    """OpenClaw Interactive Setup Wizard."""
    show_welcome()
    checks = check_prerequisites()

    if check_only:
        return

    if not non_interactive:
        if not checks.get("pnpm") and checks.get("node") and Confirm.ask("Install pnpm?"):
            console.print("Installing pnpm...")
            console.print("[green]✓ pnpm installed[/green]" if install_pnpm() else "[red]✗ Failed[/red]")

        if not checks.get("openclaw") and checks.get("node") and Confirm.ask("Install openclaw?"):
            console.print("Installing openclaw...")
            console.print("[green]✓ openclaw installed[/green]" if install_openclaw() else "[red]✗ Failed[/red]")

    if not check_binary("openclaw"):
        console.print("[red]Error: openclaw CLI required. Run: npm install -g openclaw[/red]")
        sys.exit(1)

    selected_channels = list(channel) if non_interactive or channel else select_channels(channel)

    if non_interactive:
        if not provider:
            console.print("[red]Error: --provider required in non-interactive mode[/red]")
            sys.exit(1)
        ai_config = {"provider": provider, "api_key": "your-api-key-here", "model": "default-model"}
    else:
        ai_config = configure_ai_provider(provider)

    console.print("\n[bold]Generating configuration...[/bold]")
    config = generate_config(selected_channels, ai_config)

    if save_config_with_backup(config):
        console.print(f"[green]✓ Config saved to {CONFIG_FILE}[/green]")
    else:
        console.print("[red]✗ Failed to save config[/red]")
        sys.exit(1)

    if check_binary("openclaw") and not non_interactive:
        console.print("\n[bold]Running openclaw doctor...[/bold]")
        run_command(["openclaw", "doctor"], timeout=30)

    steps = f"""[bold green]Setup Complete![/bold green]

1. Configure credentials in ~/.openclaw/credentials/
2. Start: openclaw start
3. Check: openclaw doctor
4. Explore: clawhub search <keyword>
5. Docs: https://docs.openclaw.ai

[bold]Enabled:[/bold] {', '.join(selected_channels) if selected_channels else 'None'}"""

    console.print(Panel(steps, border_style="green"))


if __name__ == "__main__":
    main()
```

### scripts/skill-recommender.py

```python
#!/usr/bin/env python3
"""Smart ClawHub skill recommendations for OpenClaw."""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import click
from rich.console import Console
from rich.table import Table

from scripts.lib.clawhub_client import ClawHubClient
from scripts.lib.config_analyzer import ConfigAnalyzer
from scripts.lib.recommendation_engine import RecommendationEngine

console = Console()


@click.command()
@click.option("--channel", help="Filter by channel (whatsapp, telegram, discord, slack, etc.)")
@click.option("--use-case", help="Use case keyword (e.g., 'calendar', 'image generation')")
@click.option("--top", default=10, help="Number of results")
@click.option("--check-updates", is_flag=True, help="Check installed skills for updates")
@click.option("--auto-detect", is_flag=True, help="Auto-detect channels from config and recommend")
@click.option("--json", "json_output", is_flag=True, help="Output as JSON")
def main(channel, use_case, top, check_updates, auto_detect, json_output):
    """ClawHub Skill Recommendation System."""
    engine = RecommendationEngine()
    client = ClawHubClient()

    # Check updates mode
    if check_updates:
        console.print("[bold]Checking for skill updates...[/bold]\n")
        updates = engine.check_updates()

        if not updates:
            console.print("[green]All skills are up to date![/green]")
            return

        if json_output:
            data = [
                {
                    "slug": inst.slug,
                    "current_version": inst.version,
                    "latest_version": latest.version
                }
                for inst, latest in updates
            ]
            console.print_json(data=data)
            return

        table = Table(title="Skills with Available Updates")
        table.add_column("Skill", style="cyan")
        table.add_column("Current", style="yellow")
        table.add_column("Latest", style="green")
        table.add_column("Update Command", style="dim")

        for inst, latest in updates:
            table.add_row(
                inst.name,
                inst.version,
                latest.version,
                f"clawhub update {inst.slug}"
            )

        console.print(table)
        return

    # Auto-detect mode
    if auto_detect:
        console.print("[bold]Auto-detecting channels and generating recommendations...[/bold]\n")
        recommendations = engine.suggest_for_config()
    else:
        # Manual search mode
        recommendations = engine.recommend(channel=channel, use_case=use_case, top=top)

    if not recommendations:
        console.print("[yellow]No recommendations found. Try different search criteria.[/yellow]")
        return

    # JSON output
    if json_output:
        data = [
            {
                "rank": i + 1,
                "slug": rec.skill.slug,
                "name": rec.skill.name,
                "score": rec.score,
                "description": rec.skill.description,
                "verified": rec.skill.verified,
                "downloads": rec.skill.downloads,
                "reasons": rec.reasons
            }
            for i, rec in enumerate(recommendations)
        ]
        console.print_json(data=data)
        return

    # Rich table output
    cache_status = "[green]fresh[/green]" if client._is_cache_fresh() else "[yellow]stale[/yellow]"
    table = Table(
        title=f"Recommended Skills (cache: {cache_status})",
        show_header=True,
        header_style="bold magenta"
    )

    table.add_column("Rank", justify="right", style="cyan", width=4)
    table.add_column("Skill", style="bold")
    table.add_column("Score", justify="right", style="yellow", width=6)
    table.add_column("Description")
    table.add_column("Install Command", style="dim")

    for i, rec in enumerate(recommendations, 1):
        verified_badge = " [green]✓[/green]" if rec.skill.verified else ""
        score_str = f"{rec.score:.1f}"

        # Truncate description
        desc = rec.skill.description
        if len(desc) > 50:
            desc = desc[:47] + "..."

        table.add_row(
            str(i),
            f"{rec.skill.name}{verified_badge}",
            score_str,
            desc,
            f"clawhub install {rec.skill.slug}"
        )

    console.print(table)

    # Show reasons for top 3
    if not json_output:
        console.print("\n[bold]Top Recommendations Reasoning:[/bold]")
        for i, rec in enumerate(recommendations[:3], 1):
            console.print(f"\n[cyan]{i}. {rec.skill.name}[/cyan] (score: {rec.score:.1f})")
            for reason in rec.reasons:
                console.print(f"   • {reason}")

    # Cache refresh hint
    if not client._is_cache_fresh():
        console.print("\n[dim]Hint: Run 'clawhub refresh' to update skill cache[/dim]")


if __name__ == "__main__":
    main()
```

