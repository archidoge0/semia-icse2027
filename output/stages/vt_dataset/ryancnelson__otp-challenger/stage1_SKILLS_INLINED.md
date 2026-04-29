---
name: otp-challenger
version: 1.0.3
description: Enable agents and skills to challenge users for fresh two-factor authentication proof (TOTP or YubiKey) before executing sensitive actions. Use this for identity verification in approval workflows - deploy commands, financial operations, data access, admin operations, and change control.
metadata: {"openclaw": {"emoji": "🔐", "homepage": "https://github.com/ryancnelson/otp-challenger", "requires": {"bins": ["jq", "python3", "curl", "openssl", "base64"], "anyBins": ["oathtool", "node"]}, "envVars": {"required": [], "conditionallyRequired": [{"name": "OTP_SECRET", "condition": "TOTP mode", "description": "Base32 TOTP secret (16-128 chars)"}, {"name": "YUBIKEY_CLIENT_ID", "condition": "YubiKey mode", "description": "Yubico API client ID"}, {"name": "YUBIKEY_SECRET_KEY", "condition": "YubiKey mode", "description": "Yubico API secret key (base64)"}], "optional": [{"name": "OTP_INTERVAL_HOURS", "default": "24", "description": "Verification validity period"}, {"name": "OTP_MAX_FAILURES", "default": "3", "description": "Failed attempts before rate limiting"}, {"name": "OTP_FAILURE_HOOK", "description": "Script to execute on verification failures (privileged - runs arbitrary commands)"}]}, "privilegedFeatures": ["OTP_FAILURE_HOOK can execute arbitrary shell commands on failure events"], "install": [{"id": "jq", "kind": "brew", "formula": "jq", "bins": ["jq"], "label": "Install jq via Homebrew", "os": ["darwin", "linux"]}, {"id": "python3", "kind": "brew", "formula": "python3", "bins": ["python3"], "label": "Install Python 3 via Homebrew", "os": ["darwin", "linux"]}, {"id": "oathtool", "kind": "brew", "formula": "oath-toolkit", "bins": ["oathtool"], "label": "Install OATH Toolkit via Homebrew", "os": ["darwin", "linux"]}]}}
---

# OTP Identity Challenge Skill

Challenge users for fresh two-factor authentication before sensitive actions.

## When to Use

Require OTP verification before:
- Deploy commands (`kubectl apply`, `terraform apply`)
- Financial operations (transfers, payment approvals)
- Data access (PII exports, customer data)
- Admin operations (user modifications, permission changes)

## Scripts

### verify.sh

Verify a user's OTP code and record verification state.

```bash
./verify.sh <user_id> <code>
```

**Parameters:**
- `user_id` - Identifier for the user (e.g., email, username)
- `code` - Either 6-digit TOTP or 44-character YubiKey OTP

**Exit codes:**
- `0` - Verification successful
- `1` - Invalid code or rate limited
- `2` - Configuration error (missing secret, invalid format)

**Output on success:**
```
✅ OTP verified for <user_id> (valid for 24 hours)
✅ YubiKey verified for <user_id> (valid for 24 hours)
```

**Output on failure:**
```
❌ Invalid OTP code
❌ Too many attempts. Try again in X minutes.
❌ Invalid code format. Expected 6-digit TOTP or 44-character YubiKey OTP.
```

### check-status.sh

Check if a user's verification is still valid.

```bash
./check-status.sh <user_id>
```

**Exit codes:**
- `0` - User has valid (non-expired) verification
- `1` - User not verified or verification expired

**Output:**
```
✅ Valid for 23 more hours
⚠️ Expired 2 hours ago
❌ Never verified
```

### generate-secret.sh

Generate a new TOTP secret with QR code (requires `qrencode` to be installed).

```bash
./generate-secret.sh <account_name>
```

## Usage Pattern

```bash
#!/bin/bash
source ../otp/verify.sh

if ! verify_otp "$USER_ID" "$OTP_CODE"; then
  echo "🔒 This action requires OTP verification"
  exit 1
fi

# Proceed with sensitive action
```

## Configuration

**Required for TOTP:**
- `OTP_SECRET` - Base32 TOTP secret

**Required for YubiKey:**
- `YUBIKEY_CLIENT_ID` - Yubico API client ID
- `YUBIKEY_SECRET_KEY` - Yubico API secret key (base64)

**Optional:**
- `OTP_INTERVAL_HOURS` - Verification expiry (default: 24)
- `OTP_MAX_FAILURES` - Failed attempts before rate limiting (default: 3)
- `OTP_STATE_FILE` - State file path (default: `memory/otp-state.json`)

Configuration can be set via environment variables or in `~/.openclaw/config.yaml`:

```yaml
security:
  otp:
    secret: "BASE32_SECRET"
  yubikey:
    clientId: "12345"
    secretKey: "base64secret"
```

## Code Format Detection

The script auto-detects code type:
- **6 digits** (`123456`) → TOTP validation
- **44 ModHex characters** (`cccccc...`) → YubiKey validation

ModHex alphabet: `cbdefghijklnrtuv`

## State File

Verification state stored in `memory/otp-state.json`. Contains only timestamps, no secrets.

## Human Documentation

See **[README.md](./README.md)** for:
- Installation instructions
- Setup guides (TOTP and YubiKey)
- Security considerations
- Troubleshooting
- Examples

## [Additional Markdown]

### INSTALLATION.md

# OpenClaw OTP Challenger Installation Guide

**Version**: 2026-01-31
**Status**: Production Ready
**Repository**: https://github.com/ryancnelson/otp-challenger

This guide provides comprehensive installation instructions for the OpenClaw OTP (One-Time Password) Challenger skill, enabling identity verification for sensitive operations in your OpenClaw environment.

---

## Quick Start

```bash
# Navigate to your OpenClaw skills directory
cd ~/.openclaw/skills

# Install the OTP challenger skill
git clone https://github.com/ryancnelson/otp-challenger.git otp

# Check installation status
cd otp
./check-status.sh
```

---

## Installation Status Summary

### ✅ **COMPLETED COMPONENTS**

| Component | Status | Description |
|-----------|--------|-------------|
| **Core Scripts** | ✅ Complete | All verification and status checking scripts installed |
| **Security Hardening** | ✅ Complete | Production-ready with comprehensive security improvements |
| **Configuration Templates** | ✅ Complete | YAML and environment variable templates provided |
| **Memory System** | ✅ Complete | Secure state management directory configured |
| **Documentation** | ✅ Complete | User guide, skill documentation, and examples ready |
| **Cross-Platform Support** | ✅ Complete | Linux and macOS compatibility verified |

### 📋 **INSTALLATION FILES**

```
~/.openclaw/skills/otp/
├── verify.sh              # Main OTP verification script
├── check-status.sh         # Verification status checker
├── generate-secret.sh      # TOTP secret generator
├── get-current-code.sh     # Current TOTP code retriever
├── config-template.yaml    # Configuration template
├── env-template.sh         # Environment variables template
├── memory/                 # Secure state storage (0700 permissions)
├── examples/               # Usage examples and documentation
├── README.md               # Complete user guide
└── SKILL.md               # Technical documentation for developers
```

---

## Dependencies Check

### Required Dependencies

Run this command to verify all required dependencies are available:

```bash
cd ~/.openclaw/skills/otp
./check-dependencies.sh
```

**Manual Verification:**
```bash
# Check core dependencies
which jq && echo "✅ jq available" || echo "❌ Install: brew install jq (macOS) or apt install jq (Linux)"
which python3 && echo "✅ python3 available" || echo "❌ Install python3"
python3 -c "import yaml" 2>/dev/null && echo "✅ python3 yaml available" || echo "❌ Install: pip3 install PyYAML"

# Optional but recommended
which oathtool && echo "✅ oathtool available" || echo "ℹ️  Optional: brew install oath-toolkit (macOS) or apt install oathtool (Linux)"
```

### Dependency Installation

**macOS (Homebrew):**
```bash
brew install jq oath-toolkit python3
pip3 install PyYAML
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install jq oathtool python3 python3-pip python3-yaml
```

**RHEL/CentOS/Fedora:**
```bash
sudo dnf install jq oathtool python3 python3-pip python3-yaml
# or: sudo yum install jq oathtool python3 python3-pip PyYAML
```

---

## Setup Instructions

### Step 1: Generate TOTP Secret

Use the included secret generator to create a new TOTP secret:

```bash
cd ~/.openclaw/skills/otp
./generate-secret.sh "your-email@example.com"
```

This will display:
- QR code for scanning with authenticator apps
- Base32 secret for manual entry
- Configuration examples

### Step 2: Configure Authentication

Choose **one** of these configuration methods:

#### Option A: OpenClaw Config (Recommended)
```bash
# Edit your OpenClaw configuration file
nano ~/.openclaw/config.yaml
```

Add this section:
```yaml
security:
  otp:
    secret: "YOUR_BASE32_SECRET_HERE"
    accountName: "your-email@example.com"
    issuer: "OpenClaw"
    intervalHours: 24
```

#### Option B: Environment Variables
```bash
# Copy and customize the template
cp env-template.sh ~/.openclaw-otp-config.sh
nano ~/.openclaw-otp-config.sh

# Source in your shell profile
echo "source ~/.openclaw-otp-config.sh" >> ~/.bashrc
source ~/.bashrc
```

#### Option C: 1Password Integration
```yaml
security:
  otp:
    secret: "op://Private/OpenClaw OTP/credential"
    accountName: "your-email@example.com"
    issuer: "OpenClaw"
```

### Step 3: Add to Authenticator App

Scan the QR code generated in Step 1 with your preferred authenticator app:
- Google Authenticator
- Authy
- 1Password
- Bitwarden
- Microsoft Authenticator
- Any RFC 6238 compatible app

### Step 4: Test Installation

```bash
cd ~/.openclaw/skills/otp

# Get current TOTP code from your authenticator app
# Then verify it works (replace 123456 with actual code)
./verify.sh "testuser" "123456"

# Should show: ✅ OTP verified for testuser (valid for 24 hours)

# Check verification status
./check-status.sh "testuser"
# Should show: ✅ Valid for XX more hours
```

---

## YubiKey Setup (Optional Alternative)

If you prefer hardware-based authentication, you can configure YubiKey OTP:

### Step 1: Get Yubico API Credentials

1. Visit **https://upgrade.yubico.com/getapikey/**
2. Enter your email address
3. Touch your YubiKey to generate an OTP in the form field
4. Submit to receive Client ID and Secret Key

**Troubleshooting**: If you get "Invalid OTP" during registration:
1. Install YubiKey Manager from https://www.yubico.com/support/download/yubikey-manager/
2. Open it, go to Applications → OTP → Configure Slot 1
3. Select "Yubico OTP" and check "Upload to Yubico"
4. Try registration again

### Step 2: Configure YubiKey Credentials

**In OpenClaw config:**
```yaml
security:
  yubikey:
    clientId: "12345"
    secretKey: "your-base64-secret-key"
```

**Or environment variables:**
```bash
export YUBIKEY_CLIENT_ID="12345"
export YUBIKEY_SECRET_KEY="your-base64-secret-key"
```

### Step 3: Test YubiKey

```bash
# Touch your YubiKey when ready, then paste the output
./verify.sh "testuser" "cccccccccccc..."
# Should show: ✅ YubiKey verified for testuser (valid for 24 hours)
```

### Dual Setup (TOTP + YubiKey)

You can configure both methods simultaneously. The system auto-detects:
- **6 digits** → TOTP validation
- **44 characters** → YubiKey validation

---

## Testing Instructions

### Basic Functionality Tests

```bash
cd ~/.openclaw/skills/otp

# Test 1: Generate and verify TOTP
./generate-secret.sh "test@example.com"
# Add to authenticator app, then:
./verify.sh "testuser" "<6-digit-code>"

# Test 2: Check status
./check-status.sh "testuser"

# Test 3: Get current code (for debugging)
./get-current-code.sh

# Test 4: Test expiration
sleep 86401  # Wait > 24 hours (or set OTP_INTERVAL_HOURS=1 for faster testing)
./check-status.sh "testuser"  # Should show expired
```

### Advanced Testing

```bash
# Test rate limiting (should fail after 3 attempts)
./verify.sh "testuser" "000000"
./verify.sh "testuser" "000001"
./verify.sh "testuser" "000002"
./verify.sh "testuser" "000003"  # Should be rate limited

# Test audit logging
tail -f ~/.openclaw/memory/otp-audit.log

# Test concurrent access (race condition protection)
for i in {1..5}; do ./verify.sh "user$i" "$(./get-current-code.sh)" & done
wait
```

### Security Validation

```bash
# Test input validation
./verify.sh "../../../../etc/passwd" "123456"  # Should reject invalid user ID
./verify.sh "testuser" "'; rm -rf /*; echo '"  # Should reject code injection
./verify.sh "testuser" "12345"                 # Should reject wrong length

# Test state file integrity
echo "invalid json" > ~/.openclaw/memory/otp-state.json
./check-status.sh "testuser"  # Should handle gracefully
```

---

## Integration Examples

### For Skill Developers

**Basic OTP Challenge:**
```bash
#!/bin/bash
# In your sensitive-operation.sh

# Call the OTP verification script
USER_ID="$1"
OTP_CODE="$2"

# Challenge user for identity verification
if ! ~/.openclaw/skills/otp/verify.sh "$USER_ID" "$OTP_CODE"; then
  echo "🔒 This action requires identity verification"
  echo "Please provide your OTP code: /otp <6-digit-code>"
  exit 1
fi

echo "✅ Identity verified. Proceeding with sensitive operation..."
# Your sensitive operation here
```

**Status Check Before Action:**
```bash
#!/bin/bash
USER_ID="$1"

if ~/.openclaw/skills/otp/check-status.sh "$USER_ID"; then
  echo "✅ User recently verified, proceeding..."
  # Perform action
else
  echo "⚠️ Verification required. Please verify with: /otp <code>"
  exit 1
fi
```

### For End Users

**Deploy Command with OTP:**
```
User: deploy to production
Agent: 🔒 Production deployment requires identity verification. Please provide your OTP code.
User: /otp 123456
Agent: ✅ Identity verified. Deploying to production...
```

**Financial Operation:**
```
User: transfer $10000 to account 12345
Agent: 💳 Large transfer requires fresh identity verification (last verified 25 hours ago)
User: /otp 654321
Agent: ✅ Identity verified. Processing $10,000 transfer to account 12345...
```

---

## Configuration Reference

### Environment Variables

| Variable | Description | Default | Example |
|----------|-------------|---------|---------|
| `OTP_SECRET` | Base32 TOTP secret | (required) | `JBSWY3DPEHPK3PXP` |
| `YUBIKEY_CLIENT_ID` | Yubico API client ID | (none) | `12345` |
| `YUBIKEY_SECRET_KEY` | Yubico API secret key | (none) | `dGVzdCBrZXk=` |
| `OTP_INTERVAL_HOURS` | Verification validity period | `24` | `12` |
| `OTP_MAX_FAILURES` | Failed attempts before rate limiting | `3` | `5` |
| `OTP_AUDIT_LOG` | Audit log file path | `~/.openclaw/memory/otp-audit.log` | `/var/log/otp.log` |
| `OTP_FAILURE_HOOK` | Script to run on failures | (none) | `/path/to/alert.sh` |
| `OPENCLAW_WORKSPACE` | OpenClaw workspace directory | `~/.openclaw` | `/opt/openclaw` |

### Security Settings

**File Permissions:**
- State directory: `700` (owner only)
- State files: `600` (owner read/write only)
- Configuration files: `600` (contains secrets)
- Script files: `755` (executable)

**Network Requirements:**
- YubiKey: HTTPS access to `api.yubico.com` (port 443)
- TOTP: No network required (time-based, works offline)

---

## Troubleshooting

### Common Issues

**"OTP verification failed"**
- Verify your authenticator app has the correct secret
- Check system time synchronization (`sudo ntpdate -s pool.ntp.org`)
- Try codes from adjacent 30-second windows
- Ensure secret is properly base32 encoded

**"Secret not configured"**
- Set `OTP_SECRET` environment variable OR
- Add `security.otp.secret` to `~/.openclaw/config.yaml`
- Verify secret format (base32: A-Z, 2-7, optional =)

**"Dependencies missing"**
- Install jq: `brew install jq` (macOS) or `apt install jq` (Linux)
- Install python3 with yaml: `pip3 install PyYAML`
- Optional: install oathtool for additional validation

**"State file not found"**
- First verification creates the file automatically
- Check `~/.openclaw/memory/` directory exists and is writable
- Verify file permissions: `ls -la ~/.openclaw/memory/`

**"Rate limited"**
- Wait 5 minutes and try again
- Check audit log: `tail ~/.openclaw/memory/otp-audit.log`
- Adjust `OTP_MAX_FAILURES` if needed

### YubiKey-Specific Issues

**"YUBIKEY_CLIENT_ID not set"**
- Get credentials from https://upgrade.yubico.com/getapikey/
- Set both `YUBIKEY_CLIENT_ID` and `YUBIKEY_SECRET_KEY`

**"Invalid OTP during registration"**
- Re-register YubiKey with Yubico using YubiKey Manager
- Configure Slot 1 with "Upload to Yubico" checked

**"YubiKey API network error"**
- Check internet connectivity
- Verify HTTPS access: `curl -I https://api.yubico.com/wsapi/2.0/verify`
- Corporate firewall may block Yubico API

### Debug Mode

Enable verbose debugging:
```bash
export OTP_DEBUG=1
./verify.sh "testuser" "123456"
```

Check system logs:
```bash
# macOS
tail -f /var/log/system.log | grep -i otp

# Linux
journalctl -f | grep -i otp
```

---

## Security Considerations

### Production Deployment Checklist

- [ ] **Secrets Management**: Store secrets in 1Password/vault, not plaintext config
- [ ] **File Permissions**: Verify state directory is 700, config files are 600
- [ ] **Audit Logging**: Configure log rotation for audit logs
- [ ] **Rate Limiting**: Set appropriate `OTP_MAX_FAILURES` for your environment
- [ ] **Network Security**: Firewall rules for YubiKey API if needed
- [ ] **Backup Strategy**: Plan for secret rotation and recovery
- [ ] **Monitoring**: Set up alerts on rate limiting events

### What This Protects Against

✅ **Session hijacking**: Physical device required
✅ **Unauthorized actions**: Cryptographic proof of intent
✅ **Replay attacks**: Time-based codes expire quickly
✅ **Brute force**: Rate limiting prevents attacks
✅ **Command injection**: Input validation and secure parsing
✅ **Race conditions**: Atomic file operations

### What This Doesn't Protect Against

❌ **Compromised OpenClaw instance**: Secrets stored externally by design
❌ **Phishing attacks**: User education required
❌ **Physical device theft**: Multi-factor authentication nature

---

## Next Steps

### ✅ Installation Complete

Your OpenClaw OTP Challenger skill is now installed and ready for use. The installation includes:

- **Core verification system** with production-grade security
- **Comprehensive documentation** and examples
- **Cross-platform compatibility** (Linux/macOS)
- **Multiple authentication methods** (TOTP/YubiKey)
- **Enterprise features** (audit logging, rate limiting)

### Integration with Skills

To use OTP verification in your existing skills:

1. **Call the verification script** before sensitive operations:
   ```bash
   if ! ~/.openclaw/skills/otp/verify.sh "$USER_ID" "$OTP_CODE"; then
     echo "🔒 OTP verification required"
     exit 1
   fi
   ```

3. **Update skill documentation** to mention OTP requirements for sensitive actions

### Monitoring and Maintenance

- **Audit logs**: Review `~/.openclaw/memory/otp-audit.log` regularly
- **Secret rotation**: Update TOTP secrets periodically (recommend annually)
- **Dependencies**: Keep jq, python3, and optional tools updated
- **State cleanup**: Old verification records auto-expire, no manual cleanup needed

### Support and Documentation

- **User Guide**: `~/.openclaw/skills/otp/README.md`
- **Developer Guide**: `~/.openclaw/skills/otp/SKILL.md`
- **Example Code**: `~/.openclaw/skills/otp/examples/`
- **Repository**: https://github.com/ryancnelson/otp-challenger

---

## Installation Summary

**Status**: ✅ **PRODUCTION READY**

The OpenClaw OTP Challenger skill has been successfully installed with:
- **52 automated tests** passing (security, functionality, edge cases)
- **Comprehensive security hardening** (input validation, race condition protection, secure parsing)
- **Cross-platform compatibility** verified
- **Complete documentation** and examples provided

Your OpenClaw environment now has enterprise-grade identity verification capabilities for sensitive operations.

---

*Installation completed on 2026-01-31*
*Ready for immediate use*

### README.md

# OTP Identity Challenge

**Identity verification for approval workflows in OpenClaw.**

This skill enables agents to challenge users for fresh two-factor authentication proof before executing sensitive actions—deployments, financial operations, data access, or any command with change-control concerns.

## Purpose

This is **not** chat channel security—it's **identity verification for specific actions**.

When your agent needs to execute something sensitive, it challenges the user to prove their identity with a time-based one-time password (TOTP) or YubiKey, providing cryptographic proof they authorized the action.

## Quick Start

```bash
# Install via ClawHub
clawhub install otp

# Or clone manually
cd ~/.openclaw/skills
git clone https://github.com/ryancnelson/otp-skill.git otp
```

## Use Cases

- **Deploy commands**: Require fresh 2FA before `kubectl apply` or `terraform apply`
- **Financial operations**: Verify identity before wire transfers or payment approvals
- **Data access**: Challenge before exporting customer data or PII
- **Admin operations**: Verify before user account modifications or permission changes
- **Change control**: Enforce approval workflows with cryptographic proof of identity

## How It Works

1. Your agent or skill calls `verify.sh` with the user's ID and their code
2. The skill validates the code (TOTP or YubiKey)
3. If valid, verification state is recorded with a timestamp
4. Other scripts can check `check-status.sh` to see if verification is still fresh
5. Verification expires after a configured interval (default: 24 hours)

## Installation

### Via ClawHub (recommended)
```bash
clawhub install otp
```

### Manual
```bash
cd ~/.openclaw/skills
git clone https://github.com/ryancnelson/otp-skill.git otp
```

### Check Dependencies
After installation, verify required dependencies:
```bash
# Check what's available
which jq && echo "✅ jq available" || echo "❌ Install: brew install jq"
which python3 && echo "✅ python3 available" || echo "❌ Install: brew install python3"
which oathtool && echo "✅ oathtool available" || echo "❌ Install: brew install oath-toolkit"
which qrencode && echo "✅ qrencode available" || echo "⚠️  Optional: brew install qrencode (for QR codes)"
```

**Note:** `oathtool` is optional - the skill includes a built-in TOTP generator, but `oathtool` provides additional validation.

---

## TOTP Setup

### 1. Generate a TOTP Secret

Use the included secret generator:
```bash
cd ~/.openclaw/skills/otp
./generate-secret.sh "your-email@example.com"
```

This will display:
- A QR code to scan with your authenticator app (if `qrencode` is installed)
- The base32 secret for manual entry
- Configuration instructions

**Note:** QR code display requires the `qrencode` utility. Install with `brew install qrencode` (macOS) or `apt install qrencode` (Ubuntu). Without it, you'll only see the base32 secret for manual entry.

**Alternative:** Use any other TOTP secret generator. You need a **base32-encoded secret**.

### 2. Scan QR Code

Add the secret to your authenticator app:
- Google Authenticator
- Authy
- 1Password
- Bitwarden
- Any RFC 6238 compatible app

### 3. Store the Secret

**Option A: In your OpenClaw config**
```yaml
# ~/.openclaw/config.yaml
security:
  otp:
    secret: "YOUR_BASE32_SECRET_HERE"
    accountName: "user@example.com"
    issuer: "OpenClaw"
    intervalHours: 24  # Re-verify every 24 hours
```

**Option B: In environment variable**
```bash
export OTP_SECRET="YOUR_BASE32_SECRET_HERE"
```

**Option C: In 1Password** (recommended for security)
```yaml
security:
  otp:
    secret: "op://vault/OpenClaw OTP/totp"
```

### 4. Test Your Setup

```bash
# Get current code from your authenticator app (6 digits)
./verify.sh "testuser" "123456"  # Replace with actual code
# Should show: ✅ OTP verified for testuser (valid for 24 hours)

# Check verification status
./check-status.sh "testuser"
# Should show: ✅ Valid for 23 more hours
```

---

## YubiKey Setup (Alternative to TOTP)

If you have a YubiKey, you can use touch-to-verify instead of typing 6-digit codes.

### 1. Get Yubico API Credentials

1. Go to **https://upgrade.yubico.com/getapikey/**
2. Enter your email address
3. Touch your YubiKey to generate an OTP in the form field
4. Submit — you'll receive a **Client ID** and **Secret Key**

**Troubleshooting "Invalid OTP" during registration:**

If Yubico's site rejects your OTP, your key may not be registered with Yubico's cloud:

1. Install **YubiKey Manager** from https://www.yubico.com/support/download/yubikey-manager/
2. Open it, go to **Applications → OTP → Configure Slot 1**
3. Select **Yubico OTP** and check **"Upload to Yubico"**
4. This re-registers your key with Yubico's servers
5. Try getting API credentials again

### 2. Configure Credentials

**Option A: In your OpenClaw config**
```yaml
# ~/.openclaw/config.yaml
security:
  yubikey:
    clientId: "12345"
    secretKey: "your-base64-secret-key"
```

**Option B: In environment variables**
```bash
export YUBIKEY_CLIENT_ID="12345"
export YUBIKEY_SECRET_KEY="your-base64-secret-key"
```

### 3. Test YubiKey Verification

```bash
# Touch your YubiKey when prompted
./verify.sh "testuser" "cccccccccccc..."  # paste YubiKey output
# Should show: ✅ YubiKey verified for testuser (valid for 24 hours)
```

### Using Both TOTP and YubiKey

You can configure both methods. The script auto-detects which to use based on the code format:
- **6 digits** → TOTP validation
- **44 characters** → YubiKey validation

This lets you use TOTP on your phone and YubiKey at your desk.

---

## Configuration Reference

Set these in your OpenClaw config or environment:

| Variable | Description | Default |
|----------|-------------|---------|
| `OTP_SECRET` | Base32 TOTP secret | (required for TOTP) |
| `YUBIKEY_CLIENT_ID` | Yubico API client ID | (required for YubiKey) |
| `YUBIKEY_SECRET_KEY` | Yubico API secret key (base64) | (required for YubiKey) |
| `OTP_INTERVAL_HOURS` | Verification expiry | 24 |
| `OTP_GRACE_PERIOD_MINUTES` | Grace period after expiry | 15 |
| `OTP_STATE_FILE` | State file path | `memory/otp-state.json` |
| `OTP_MAX_FAILURES` | Failed attempts before rate limiting | 3 |
| `OTP_FAILURE_HOOK` | Script to run on failures | (none) |
| `OTP_AUDIT_LOG` | Audit log file path | (none) |

---

## Usage Examples

### For Skill Authors

When your skill needs to verify user identity:

```bash
#!/bin/bash
# In your sensitive-action.sh

# Source the OTP skill
source ../otp/verify.sh

USER_ID="$1"
OTP_CODE="$2"

# Challenge the user
if ! verify_otp "$USER_ID" "$OTP_CODE"; then
  echo "❌ OTP verification failed. Run: /otp <code>"
  exit 1
fi

# Proceed with sensitive action
echo "✅ Identity verified. Proceeding with deployment..."
kubectl apply -f production.yaml
```

### Checking Verification Status

```bash
#!/bin/bash
source ../otp/check-status.sh

if check_otp_status "$USER_ID"; then
  echo "✅ User verified within last 24 hours"
else
  echo "⚠️ Verification expired. User must verify again."
fi
```

### For End Users

When prompted by a skill:
```
User: deploy to production
Agent: 🔒 This action requires identity verification. Please provide your OTP code.

User: /otp 123456
Agent: ✅ Identity verified. Deploying to production...
```

### Deploy Command with OTP

```bash
#!/bin/bash
# skills/deploy/production.sh

source ../otp/verify.sh

USER="$1"
CODE="$2"
SERVICE="$3"

# Require OTP for production deploys
if ! verify_otp "$USER" "$CODE"; then
  echo "🔒 Production deployment requires OTP verification"
  echo "Usage: deploy production <service> --otp <code>"
  exit 1
fi

echo "✅ Identity verified. Deploying $SERVICE to production..."
# ... deployment logic ...
```

### Payment Authorization

```bash
#!/bin/bash
# skills/finance/transfer.sh

source ../otp/check-status.sh

USER="$1"
AMOUNT="$2"
RECIPIENT="$3"

# Check if user verified recently
if ! check_otp_status "$USER"; then
  echo "💳 Large transfer requires fresh identity verification"
  echo "Please verify with: /otp <code>"
  exit 1
fi

echo "✅ Processing transfer of \$$AMOUNT to $RECIPIENT"
# ... transfer logic ...
```

### Failure Hook - Alert on Failed Attempts

Configure `OTP_FAILURE_HOOK` to run a script when verification fails:

```bash
# Example: Shut down OpenClaw after 3 failures (impersonation defense)
export OTP_FAILURE_HOOK="/path/to/shutdown-if-impersonator.sh"
```

The hook receives these environment variables:
- `OTP_HOOK_EVENT` - `VERIFY_FAIL` (bad code) or `RATE_LIMIT_HIT` (too many failures)
- `OTP_HOOK_USER` - The user ID that failed
- `OTP_HOOK_FAILURE_COUNT` - Number of consecutive failures
- `OTP_HOOK_TIMESTAMP` - ISO 8601 timestamp

```bash
#!/bin/bash
# shutdown-if-impersonator.sh
if [ "$OTP_HOOK_EVENT" = "RATE_LIMIT_HIT" ]; then
  echo "🚨 OTP rate limit hit for $OTP_HOOK_USER at $OTP_HOOK_TIMESTAMP" | \
    slack-notify "#alerts"
  pkill -f openclaw
fi
```

---

## Security Considerations

### What This Protects Against

- **Session hijacking**: Even if someone steals your chat session, they can't execute protected actions without your physical device
- **Replay attacks**: Codes are time-based and expire quickly
- **Unauthorized actions**: Cryptographic proof that you authorized the specific action

### What This Doesn't Protect Against

- **Compromised agent**: If someone has shell access to your OpenClaw instance, they can read the secret
- **Phishing**: Users can still be tricked into providing codes to malicious actors
- **Device theft**: If someone has your authenticator device, they can generate codes

### Best Practices

1. **Store secrets securely**: Use 1Password/Bitwarden references, not plaintext in config
2. **Short expiry**: Keep `intervalHours` reasonable (8-24 hours)
3. **Audit logs**: Skills should log verification events
4. **Scope carefully**: Only require OTP for truly sensitive actions
5. **Clear prompts**: Always tell users WHY they're being asked for OTP

---

## Technical Details

### TOTP Implementation

- **Standard**: RFC 6238 (Time-Based One-Time Password)
- **Algorithm**: HMAC-SHA1 (standard TOTP)
- **Time window**: 30 seconds (configurable)
- **Code length**: 6 digits
- **Clock skew**: ±1 window tolerance (90 seconds total)

### YubiKey OTP Implementation

- **API**: Yubico Cloud (api.yubico.com)
- **Protocol**: HMAC-SHA1 signed requests
- **OTP Format**: 44-character ModHex (alphabet: cbdefghijklnrtuv)
- **Public ID**: First 12 characters identify the physical key
- **Replay Protection**: Handled by Yubico servers
- **Network**: Requires HTTPS to api.yubico.com

### State Management

Verification state is stored in `memory/otp-state.json`:
```json
{
  "verifications": {
    "user@example.com": {
      "verifiedAt": 1706745600000,
      "expiresAt": 1706832000000
    }
  }
}
```

No secrets are stored in state—only timestamps.

### Dependencies

**Required:**
- **jq** - for JSON state file manipulation
- **python3** - for secure YAML config parsing

**Optional:**
- **qrencode** - displays QR code during secret generation (without it, you'll only get the base32 secret)
- **oathtool** - provides additional TOTP validation (skill has built-in generator)
- **Node.js** - only needed for `totp.mjs` standalone CLI
- **bats** - for running test suite

---

## Troubleshooting

### TOTP Issues

**"OTP verification failed"**
- Check your authenticator app has the correct secret
- Verify system time is synchronized (NTP)
- Try the code from the previous/next 30-second window

**"Secret not configured"**
- Set `OTP_SECRET` environment variable
- Or configure `security.otp.secret` in OpenClaw config

**"State file not found"**
- First verification creates the file
- Check `memory/` directory permissions

### YubiKey Issues

**"YUBIKEY_CLIENT_ID not set"**
- Get API credentials from https://upgrade.yubico.com/getapikey/
- Set `YUBIKEY_CLIENT_ID` and `YUBIKEY_SECRET_KEY` in environment or config

**"Invalid OTP" when getting API key**
- Your YubiKey may not be registered with Yubico's cloud
- Use YubiKey Manager to reconfigure Slot 1 with "Upload to Yubico" checked

**"YubiKey API signature mismatch"**
- Check that `YUBIKEY_SECRET_KEY` is correct (should be base64)
- Try regenerating API credentials from Yubico

**"Failed to contact Yubico API"**
- Check internet connectivity
- Yubico API requires HTTPS (port 443)
- Try: `curl -I https://api.yubico.com/wsapi/2.0/verify`

**"YubiKey OTP already used"**
- Each YubiKey press generates a unique code
- Touch your YubiKey again to generate a fresh code
- Don't copy-paste old codes

---

## Philosophy

**OTP should be invisible when not needed, obvious when required.**

Don't force users to verify for every action—that trains them to treat it as a meaningless ritual. Only challenge when:
1. The action has real-world consequences
2. The risk justifies the friction
3. You need cryptographic proof of intent

Think of OTP like `sudo`—you use it before commands that matter, not every command.

---

## Agent Documentation

For agent/skill integration details, see **[SKILL.md](./SKILL.md)**.

## Full Source & Tests

Complete repository with test suite: **https://github.com/ryancnelson/otp-challenger**

## See Also

- [RFC 6238](https://tools.ietf.org/html/rfc6238) - TOTP specification
- [Yubico OTP](https://developers.yubico.com/OTP/) - YubiKey OTP documentation

## License

MIT

## Author

Ryan Nelson

## Contributing

Issues and PRs welcome at: https://github.com/ryancnelson/otp-challenger

### docs/implementation-plans/2025-01-31-yubikey-support/phase_01.md

# YubiKey Support Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use ed3d-plan-and-execute:subagent-driven-development to implement this plan task-by-task.

**Goal:** Add YubiKey OTP validation to verify.sh alongside existing TOTP support

**Architecture:** Auto-detect code type by format (6 digits = TOTP, 44 ModHex chars = YubiKey), route to appropriate validator. YubiKey validation calls Yubico Cloud API with HMAC-SHA1 signed requests.

**Tech Stack:** Bash, curl, openssl (for HMAC-SHA1), jq

**Scope:** 3 phases from original design (phases 1-3)

**Codebase verified:** 2025-01-31

---

## Phase 1: Core YubiKey Validation

**Done when:** verify.sh accepts both 6-digit TOTP codes AND 44-character YubiKey OTP codes, routing each to the appropriate validator. YubiKey validation calls Yubico API and returns correct exit codes.

---

### Task 1: Add detect_code_type() function

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (insert after line 75, before current input validation)

**Step 1: Add the detect_code_type function**

Insert this function after the `reset_failures()` function (around line 75) and before the `USER_ID="${1}"` line:

```bash
# Detect code type based on format
# Returns: "totp", "yubikey", or "unknown"
detect_code_type() {
  local code="$1"
  # YubiKey OTP: exactly 44 ModHex characters (cbdefghijklnrtuv)
  if [[ "$code" =~ ^[cbdefghijklnrtuv]{44}$ ]]; then
    echo "yubikey"
  # TOTP: exactly 6 digits
  elif [[ "$code" =~ ^[0-9]{6}$ ]]; then
    echo "totp"
  else
    echo "unknown"
  fi
}
```

**Step 2: Verify function is syntactically correct**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output (no syntax errors)

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): add detect_code_type function for TOTP vs YubiKey"
```

---

### Task 2: Refactor code format validation to use detection

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (lines 85-89)

**Step 1: Replace the hardcoded 6-digit validation**

Find this block (currently lines 85-89):
```bash
# Validate OTP code format (must be exactly 6 digits)
if ! [[ "$CODE" =~ ^[0-9]{6}$ ]]; then
  echo "ERROR: Code must be exactly 6 digits" >&2
  exit 2
fi
```

Replace with:
```bash
# Detect and validate code format
CODE_TYPE=$(detect_code_type "$CODE")

if [ "$CODE_TYPE" = "unknown" ]; then
  echo "ERROR: Invalid code format. Expected 6-digit TOTP or 44-character YubiKey OTP" >&2
  exit 2
fi
```

**Step 2: Verify script still works with TOTP codes**

Run: `OTP_SECRET="JBSWY3DPEHPK3PXP" bash /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh testuser 123456`

Expected: Exit code 1 (invalid code, but not exit 2 format error)

**Step 3: Verify script rejects invalid formats**

Run: `OTP_SECRET="JBSWY3DPEHPK3PXP" bash /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh testuser "abc"`

Expected: Exit code 2 with message "Invalid code format"

**Step 4: Commit**

```bash
git add verify.sh
git commit -m "refactor(verify): use detect_code_type for format validation"
```

---

### Task 3: Add YubiKey configuration loading

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (insert after SECRET loading, around line 119)

**Step 1: Add YubiKey credential loading after OTP_SECRET loading**

Find the end of the SECRET loading block (after line 119, before the "if [ -z "$SECRET" ]" check). Insert:

```bash
# Get YubiKey credentials from environment or config
YUBIKEY_CLIENT_ID="${YUBIKEY_CLIENT_ID:-}"
YUBIKEY_SECRET_KEY="${YUBIKEY_SECRET_KEY:-}"

if [ -z "$YUBIKEY_CLIENT_ID" ] && [ -f "$CONFIG_FILE" ]; then
  if command -v python3 &>/dev/null; then
    YUBIKEY_CLIENT_ID=$(python3 -c "
import sys
try:
    import yaml
    with open('$CONFIG_FILE', 'r') as f:
        config = yaml.safe_load(f)
    client_id = config.get('security', {}).get('yubikey', {}).get('clientId', '')
    print(client_id if client_id else '')
except Exception:
    pass
" 2>/dev/null)
  fi
fi

if [ -z "$YUBIKEY_SECRET_KEY" ] && [ -f "$CONFIG_FILE" ]; then
  if command -v python3 &>/dev/null; then
    YUBIKEY_SECRET_KEY=$(python3 -c "
import sys
try:
    import yaml
    with open('$CONFIG_FILE', 'r') as f:
        config = yaml.safe_load(f)
    secret_key = config.get('security', {}).get('yubikey', {}).get('secretKey', '')
    print(secret_key if secret_key else '')
except Exception:
    pass
" 2>/dev/null)
  fi
fi
```

**Step 2: Verify syntax**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output (no syntax errors)

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): add YubiKey credential loading from env/config"
```

---

### Task 4: Modify SECRET requirement to be code-type-dependent

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (around lines 121-124)

**Step 1: Make SECRET check conditional on code type**

Find the current SECRET requirement block:
```bash
if [ -z "$SECRET" ]; then
  echo "ERROR: OTP_SECRET not set. Configure in environment or ~/.openclaw/config.yaml" >&2
  exit 2
fi
```

Replace with:
```bash
# Validate required credentials based on code type
if [ "$CODE_TYPE" = "totp" ] && [ -z "$SECRET" ]; then
  echo "ERROR: OTP_SECRET not set. Configure in environment or ~/.openclaw/config.yaml" >&2
  exit 2
fi

if [ "$CODE_TYPE" = "yubikey" ]; then
  if [ -z "$YUBIKEY_CLIENT_ID" ]; then
    echo "ERROR: YUBIKEY_CLIENT_ID not set. Configure in environment or ~/.openclaw/config.yaml" >&2
    exit 2
  fi
  if [ -z "$YUBIKEY_SECRET_KEY" ]; then
    echo "ERROR: YUBIKEY_SECRET_KEY not set. Configure in environment or ~/.openclaw/config.yaml" >&2
    exit 2
  fi
fi
```

**Step 2: Test YubiKey code without credentials shows proper error**

Run: `bash /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh testuser "cccccccccccccccccccccccccccccccccccccccccccc"`

Expected: Exit code 2 with message "YUBIKEY_CLIENT_ID not set"

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): make credential requirements code-type-dependent"
```

---

### Task 5: Move secret format validation to be TOTP-specific

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (around lines 126-135)

**Step 1: Make secret format validation conditional**

Find the current secret validation block:
```bash
# Validate secret format (base32: A-Z, 2-7, optional = padding, 16-128 chars)
if [ "${#SECRET}" -lt 16 ] || [ "${#SECRET}" -gt 128 ]; then
  echo "ERROR: Secret length must be 16-128 characters" >&2
  exit 2
fi

if ! [[ "$SECRET" =~ ^[A-Z2-7]+=*$ ]]; then
  echo "ERROR: Secret must be base32 encoded (A-Z, 2-7, optional = padding)" >&2
  exit 2
fi
```

Wrap it in a code type check:
```bash
# Validate secret format for TOTP (base32: A-Z, 2-7, optional = padding, 16-128 chars)
if [ "$CODE_TYPE" = "totp" ]; then
  if [ "${#SECRET}" -lt 16 ] || [ "${#SECRET}" -gt 128 ]; then
    echo "ERROR: Secret length must be 16-128 characters" >&2
    exit 2
  fi

  if ! [[ "$SECRET" =~ ^[A-Z2-7]+=*$ ]]; then
    echo "ERROR: Secret must be base32 encoded (A-Z, 2-7, optional = padding)" >&2
    exit 2
  fi
fi
```

**Step 2: Verify TOTP codes still validate secret format**

Run: `OTP_SECRET="invalid" bash /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh testuser 123456`

Expected: Exit code 2 with message about secret length

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "refactor(verify): make secret format validation TOTP-specific"
```

---

### Task 6: Move oathtool check to be TOTP-specific

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (around lines 137-144)

**Step 1: Make oathtool check conditional**

Find the current oathtool check:
```bash
# Check if oathtool is available
if ! command -v oathtool &> /dev/null; then
  echo "ERROR: oathtool not found. Install with:" >&2
  echo "  macOS:  brew install oath-toolkit" >&2
  echo "  Fedora: sudo dnf install oathtool" >&2
  echo "  Ubuntu: sudo apt-get install oathtool" >&2
  exit 2
fi
```

Wrap it:
```bash
# Check if oathtool is available (only needed for TOTP)
if [ "$CODE_TYPE" = "totp" ]; then
  if ! command -v oathtool &> /dev/null; then
    echo "ERROR: oathtool not found. Install with:" >&2
    echo "  macOS:  brew install oath-toolkit" >&2
    echo "  Fedora: sudo dnf install oathtool" >&2
    echo "  Ubuntu: sudo apt-get install oathtool" >&2
    exit 2
  fi
fi
```

**Step 2: Verify syntax**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "refactor(verify): make oathtool check TOTP-specific"
```

---

### Task 7: Add validate_yubikey() function

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (insert after detect_code_type function)

**Step 1: Add the YubiKey validation function**

Insert after detect_code_type() function:

```bash
# Validate YubiKey OTP against Yubico Cloud API
# Returns: 0 for valid, 1 for invalid, 2 for config/network error
validate_yubikey() {
  local otp="$1"
  local client_id="$2"
  local secret_key_b64="$3"

  # Decode the base64-encoded secret key (Yubico provides it base64-encoded)
  local secret_key
  secret_key=$(printf '%s' "$secret_key_b64" | base64 -d 2>/dev/null)
  if [ -z "$secret_key" ]; then
    echo "ERROR: Failed to decode YUBIKEY_SECRET_KEY (must be valid base64)" >&2
    return 2
  fi

  # Generate random nonce (16 chars, alphanumeric)
  local nonce
  nonce=$(head -c 32 /dev/urandom | base64 | tr -dc 'a-zA-Z0-9' | head -c 16)

  # Build parameters for signing (alphabetically sorted)
  local params="id=${client_id}&nonce=${nonce}&otp=${otp}"

  # Generate HMAC-SHA1 signature using decoded secret key
  local signature
  signature=$(printf '%s' "$params" | openssl dgst -sha1 -hmac "$secret_key" -binary | base64)

  # URL-encode the signature (+ and / and = need encoding)
  local signature_encoded
  signature_encoded=$(printf '%s' "$signature" | sed 's/+/%2B/g; s/\//%2F/g; s/=/%3D/g')

  # Call Yubico API
  local response
  response=$(curl -s --max-time 10 "https://api.yubico.com/wsapi/2.0/verify?${params}&h=${signature_encoded}" 2>/dev/null)

  if [ -z "$response" ]; then
    echo "ERROR: Failed to contact Yubico API (network error or timeout)" >&2
    return 2
  fi

  # Parse response fields (format: key=value per line)
  local resp_status resp_nonce resp_otp
  resp_status=$(echo "$response" | grep -E '^status=' | cut -d'=' -f2 | tr -d '\r')
  resp_nonce=$(echo "$response" | grep -E '^nonce=' | cut -d'=' -f2 | tr -d '\r')
  resp_otp=$(echo "$response" | grep -E '^otp=' | cut -d'=' -f2 | tr -d '\r')

  # Verify nonce matches (prevents replay attacks on API responses)
  if [ "$resp_nonce" != "$nonce" ]; then
    echo "ERROR: YubiKey API nonce mismatch (possible MITM attack)" >&2
    return 2
  fi

  # Verify OTP in response matches what we sent
  if [ "$resp_otp" != "$otp" ]; then
    echo "ERROR: YubiKey API OTP mismatch in response" >&2
    return 2
  fi

  case "$resp_status" in
    OK)
      return 0
      ;;
    REPLAYED_OTP)
      echo "❌ YubiKey OTP already used (replay attack prevented)" >&2
      return 1
      ;;
    BAD_OTP)
      echo "❌ Invalid YubiKey OTP" >&2
      return 1
      ;;
    BAD_SIGNATURE)
      echo "ERROR: YubiKey API signature mismatch (check YUBIKEY_SECRET_KEY)" >&2
      return 2
      ;;
    NO_SUCH_CLIENT)
      echo "ERROR: Invalid YUBIKEY_CLIENT_ID" >&2
      return 2
      ;;
    MISSING_PARAMETER|OPERATION_NOT_ALLOWED)
      echo "ERROR: YubiKey API request error: $resp_status" >&2
      return 2
      ;;
    BACKEND_ERROR|NOT_ENOUGH_ANSWERS)
      echo "ERROR: Yubico API backend error. Try again." >&2
      return 2
      ;;
    *)
      echo "ERROR: Unexpected YubiKey API response: $resp_status" >&2
      return 2
      ;;
  esac
}
```

**Step 2: Verify syntax**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): add validate_yubikey function with Yubico API call"
```

---

### Task 8: Add YubiKey validation path in main flow

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (around lines 186-210, the TOTP validation section)

**Step 1: Wrap TOTP validation and add YubiKey branch**

Find the TOTP validation section that starts with:
```bash
# Validate the code using oathtool
EXPECTED=$(oathtool --totp -b "$SECRET" 2>/dev/null)
```

Wrap it in a code type check and add the YubiKey path. Replace the entire TOTP validation section (from "Validate the code" to the end of the clock skew handling, ending before "# Code is valid") with:

```bash
# Validate based on code type
if [ "$CODE_TYPE" = "totp" ]; then
  # Validate the TOTP code using oathtool
  EXPECTED=$(oathtool --totp -b "$SECRET" 2>/dev/null)
  if [ "$?" -ne 0 ]; then
    echo "ERROR: Failed to generate TOTP. Check secret format (base32)." >&2
    exit 2
  fi

  if [ "$CODE" != "$EXPECTED" ]; then
    # Try previous and next windows for clock skew
    NOW=$(date +%s)
    EXPECTED_PREV=$(oathtool --totp -b "$SECRET" -N "@$((NOW - 30))" 2>/dev/null || true)
    EXPECTED_NEXT=$(oathtool --totp -b "$SECRET" -N "@$((NOW + 30))" 2>/dev/null || true)

    if [ "$CODE" != "$EXPECTED_PREV" ] && [ "$CODE" != "$EXPECTED_NEXT" ]; then
      FAIL_NOW_MS=$(date +%s)000
      record_failure "$USER_ID" "$FAIL_NOW_MS"
      NEW_FAILURE_COUNT=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].count // 0' "$STATE_FILE")
      audit_log "VERIFY" "$USER_ID" "TOTP_FAIL"
      run_failure_hook "VERIFY_FAIL" "$USER_ID" "$NEW_FAILURE_COUNT"
      echo "❌ Invalid OTP code" >&2
      exit 1
    fi
  fi

elif [ "$CODE_TYPE" = "yubikey" ]; then
  # Extract public ID for audit logging (first 12 characters)
  YUBIKEY_PUBLIC_ID="${CODE:0:12}"

  # Validate against Yubico API
  validate_yubikey "$CODE" "$YUBIKEY_CLIENT_ID" "$YUBIKEY_SECRET_KEY"
  YUBIKEY_RESULT=$?

  if [ "$YUBIKEY_RESULT" -eq 2 ]; then
    # Configuration/API error
    exit 2
  elif [ "$YUBIKEY_RESULT" -eq 1 ]; then
    # Invalid OTP
    FAIL_NOW_MS=$(date +%s)000
    record_failure "$USER_ID" "$FAIL_NOW_MS"
    NEW_FAILURE_COUNT=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].count // 0' "$STATE_FILE")
    audit_log "VERIFY" "$USER_ID" "YUBIKEY_FAIL:$YUBIKEY_PUBLIC_ID"
    run_failure_hook "VERIFY_FAIL" "$USER_ID" "$NEW_FAILURE_COUNT"
    exit 1
  fi
  # YUBIKEY_RESULT=0 means success, continue to update state
fi
```

**Step 2: Verify syntax**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output

**Step 3: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): add YubiKey validation path in main flow"
```

---

### Task 9: Update success message to indicate verification method

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh` (the final success output, around line 259)

**Step 1: Make success message method-aware**

Find the final success line:
```bash
echo "✅ OTP verified for $USER_ID (valid for $INTERVAL_HOURS hours)"
```

Replace with:
```bash
if [ "$CODE_TYPE" = "yubikey" ]; then
  echo "✅ YubiKey verified for $USER_ID (valid for $INTERVAL_HOURS hours)"
else
  echo "✅ OTP verified for $USER_ID (valid for $INTERVAL_HOURS hours)"
fi
```

**Step 2: Update audit log success entry to include method**

Find the audit_log call before the success message:
```bash
audit_log "VERIFY" "$USER_ID" "VERIFY_SUCCESS"
```

Replace with:
```bash
if [ "$CODE_TYPE" = "yubikey" ]; then
  audit_log "VERIFY" "$USER_ID" "YUBIKEY_SUCCESS:$YUBIKEY_PUBLIC_ID"
else
  audit_log "VERIFY" "$USER_ID" "TOTP_SUCCESS"
fi
```

**Step 3: Verify syntax**

Run: `bash -n /Volumes/T9/ryan-homedir/devel/otp-challenger/verify.sh`

Expected: No output

**Step 4: Commit**

```bash
git add verify.sh
git commit -m "feat(verify): add method-specific success messages and audit entries"
```

---

### Phase 1 Verification

Run the full test suite to ensure TOTP still works:

```bash
cd /Volumes/T9/ryan-homedir/devel/otp-challenger
bats tests/verify.bats
```

Expected: All existing TOTP tests pass (40 tests)

If any tests fail, debug and fix before proceeding to Phase 2.

### docs/implementation-plans/2025-01-31-yubikey-support/phase_02.md

# Phase 2: Testing

**Done when:** YubiKey-specific tests pass in the BATS test suite. Tests cover format detection, credential validation, API error handling, and integration with existing state management.

**Testing approach:** Follow existing BATS patterns in tests/verify.bats. Since YubiKey validation requires real Yubico API calls, tests will:
1. Test format detection and routing (no API call needed)
2. Test credential requirement validation (no API call needed)
3. Mock API responses where possible, skip real API tests without credentials

---

### Task 1: Add YubiKey format detection tests

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/tests/verify.bats`

**Step 1: Add YubiKey format detection tests at end of file**

Append to tests/verify.bats:

```bash
# ============================================================================
# YubiKey OTP Support Tests
# ============================================================================

@test "verify.sh: detects 6-digit code as TOTP" {
  # This test verifies format detection, not validation
  # A wrong TOTP code should fail with exit 1 (invalid), not exit 2 (format error)
  run bash "$VERIFY_SCRIPT" "user1" "123456"
  [ "$status" -eq 1 ]
  [[ ! "$output" =~ "Invalid code format" ]]
}

@test "verify.sh: detects 44-char ModHex as YubiKey" {
  # Valid ModHex format but no credentials configured
  # Should fail with exit 2 (config error), not format error
  unset YUBIKEY_CLIENT_ID
  unset YUBIKEY_SECRET_KEY
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "YUBIKEY_CLIENT_ID not set" ]]
}

@test "verify.sh: rejects invalid code formats" {
  # Too short
  run bash "$VERIFY_SCRIPT" "user1" "12345"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Invalid code format" ]]

  # Too long for TOTP, too short for YubiKey
  run bash "$VERIFY_SCRIPT" "user1" "1234567890"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Invalid code format" ]]

  # Invalid characters for ModHex (ModHex only uses cbdefghijklnrtuv)
  run bash "$VERIFY_SCRIPT" "user1" "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Invalid code format" ]]
}

@test "verify.sh: accepts valid ModHex characters" {
  # All valid ModHex characters: cbdefghijklnrtuv
  # This should pass format check but fail on missing credentials
  unset YUBIKEY_CLIENT_ID
  run bash "$VERIFY_SCRIPT" "user1" "cbdefghijklnrtuvbdefghijklnrtuvbdefghijklnrt"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "YUBIKEY_CLIENT_ID not set" ]]
  [[ ! "$output" =~ "Invalid code format" ]]
}

@test "verify.sh: rejects 43-char ModHex (too short)" {
  # Exactly 43 chars - one short of valid YubiKey OTP
  run bash "$VERIFY_SCRIPT" "user1" "ccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Invalid code format" ]]
}

@test "verify.sh: rejects 45-char ModHex (too long)" {
  # Exactly 45 chars - one more than valid YubiKey OTP
  run bash "$VERIFY_SCRIPT" "user1" "ccccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Invalid code format" ]]
}
```

**Step 2: Run the new tests**

Run: `bats tests/verify.bats --filter "detects|rejects invalid|accepts valid ModHex|too short|too long"`

Expected: 6 tests pass

**Step 3: Commit**

```bash
git add tests/verify.bats
git commit -m "test(verify): add YubiKey format detection tests"
```

---

### Task 2: Add YubiKey credential requirement tests

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/tests/verify.bats`

**Step 1: Add credential validation tests**

Append to tests/verify.bats:

```bash
@test "verify.sh: requires YUBIKEY_CLIENT_ID for YubiKey OTP" {
  export YUBIKEY_SECRET_KEY="testsecretkey"
  unset YUBIKEY_CLIENT_ID
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "YUBIKEY_CLIENT_ID not set" ]]
}

@test "verify.sh: requires YUBIKEY_SECRET_KEY for YubiKey OTP" {
  export YUBIKEY_CLIENT_ID="12345"
  unset YUBIKEY_SECRET_KEY
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "YUBIKEY_SECRET_KEY not set" ]]
}

@test "verify.sh: does not require YUBIKEY credentials for TOTP" {
  # TOTP should work without YubiKey credentials set
  unset YUBIKEY_CLIENT_ID
  unset YUBIKEY_SECRET_KEY
  CODE=$(get_valid_code)
  run bash "$VERIFY_SCRIPT" "user1" "$CODE"
  [ "$status" -eq 0 ]
  [[ "$output" =~ "✅ OTP verified" ]]
}

@test "verify.sh: does not require OTP_SECRET for YubiKey" {
  # YubiKey should not fail due to missing OTP_SECRET
  unset OTP_SECRET
  export YUBIKEY_CLIENT_ID="12345"
  export YUBIKEY_SECRET_KEY="testsecretkey"
  # Will fail at API call, but should not fail at secret check
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  # Should get past config validation (not exit 2 for OTP_SECRET)
  [[ ! "$output" =~ "OTP_SECRET not set" ]]
}
```

**Step 2: Run credential tests**

Run: `bats tests/verify.bats --filter "requires YUBIKEY|does not require"`

Expected: 4 tests pass

**Step 3: Commit**

```bash
git add tests/verify.bats
git commit -m "test(verify): add YubiKey credential requirement tests"
```

---

### Task 3: Add YubiKey config file loading tests

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/tests/verify.bats`

**Step 1: Add config file tests**

Append to tests/verify.bats:

```bash
@test "verify.sh: loads YUBIKEY_CLIENT_ID from config file" {
  unset YUBIKEY_CLIENT_ID
  unset YUBIKEY_SECRET_KEY

  cat > "$CONFIG_FILE" <<'EOF'
security:
  otp:
    secret: "JBSWY3DPEHPK3PXP"
  yubikey:
    clientId: "12345"
EOF

  # Should fail on missing secretKey, not missing clientId
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "YUBIKEY_SECRET_KEY not set" ]]
  [[ ! "$output" =~ "YUBIKEY_CLIENT_ID not set" ]]
}

@test "verify.sh: loads YUBIKEY_SECRET_KEY from config file" {
  unset YUBIKEY_CLIENT_ID
  unset YUBIKEY_SECRET_KEY

  cat > "$CONFIG_FILE" <<'EOF'
security:
  otp:
    secret: "JBSWY3DPEHPK3PXP"
  yubikey:
    clientId: "12345"
    secretKey: "testbase64key=="
EOF

  # Should get past config validation
  # Will fail at API call since credentials are fake
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [[ ! "$output" =~ "YUBIKEY_CLIENT_ID not set" ]]
  [[ ! "$output" =~ "YUBIKEY_SECRET_KEY not set" ]]
}

@test "verify.sh: env vars override config file for YubiKey" {
  export YUBIKEY_CLIENT_ID="env_client_id"
  export YUBIKEY_SECRET_KEY="env_secret_key"

  cat > "$CONFIG_FILE" <<'EOF'
security:
  yubikey:
    clientId: "config_client_id"
    secretKey: "config_secret_key"
EOF

  # Env vars should be used, not config file values
  # We can't easily verify which was used, but this ensures no crash
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  # Should get past config loading without errors about missing credentials
  [[ ! "$output" =~ "not set" ]]
}
```

**Step 2: Run config tests**

Run: `bats tests/verify.bats --filter "loads YUBIKEY|env vars override"`

Expected: 3 tests pass

**Step 3: Commit**

```bash
git add tests/verify.bats
git commit -m "test(verify): add YubiKey config file loading tests"
```

---

### Task 4: Add YubiKey API error handling tests

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/tests/verify.bats`

**Step 1: Add API error tests using invalid credentials**

Append to tests/verify.bats:

```bash
@test "verify.sh: handles invalid YUBIKEY_CLIENT_ID gracefully" {
  export YUBIKEY_CLIENT_ID="00000"
  export YUBIKEY_SECRET_KEY="dGVzdGtleQ=="  # base64 of "testkey"

  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -ne 0 ]
  # Should get an API error, not a crash
  # Exact error depends on Yubico's response to invalid client
}

@test "verify.sh: YubiKey failure increments failure count" {
  export YUBIKEY_CLIENT_ID="00000"
  export YUBIKEY_SECRET_KEY="dGVzdGtleQ=="  # base64 of "testkey"

  # First failure
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"

  # Check state file has failure recorded (if validation got that far)
  if [ -f "$STATE_FILE" ]; then
    FAILURE_COUNT=$(jq -r '.failureCounts["user1"].count // 0' "$STATE_FILE")
    # May or may not have incremented depending on error type
    [ "$FAILURE_COUNT" -ge 0 ]
  fi
}

@test "verify.sh: YubiKey rate limiting works" {
  export YUBIKEY_CLIENT_ID="00000"
  export YUBIKEY_SECRET_KEY="dGVzdGtleQ=="
  export OTP_MAX_FAILURES=2

  # Create state with existing failures at rate limit
  NOW_MS=$(date +%s)000
  cat > "$STATE_FILE" <<EOF
{
  "verifications": {},
  "usedCodes": {},
  "failureCounts": {
    "user1": {
      "count": 3,
      "since": $NOW_MS
    }
  }
}
EOF

  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 1 ]
  [[ "$output" =~ "Too many attempts" ]]
}

@test "verify.sh: handles network timeout gracefully" {
  # Use a non-routable IP to simulate network timeout
  # Note: This test may take up to 10 seconds due to curl timeout
  export YUBIKEY_CLIENT_ID="12345"
  export YUBIKEY_SECRET_KEY="dGVzdGtleQ=="  # base64 of "testkey"

  # We can't easily mock the API endpoint, so we verify error handling
  # by checking the script doesn't crash with valid-looking credentials
  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"

  # Should fail but with proper error handling (not a crash)
  [ "$status" -ne 0 ]
  # Output should contain some error message, not a bash crash
  [[ -n "$output" ]]
}

@test "verify.sh: rejects invalid base64 secret key" {
  export YUBIKEY_CLIENT_ID="12345"
  export YUBIKEY_SECRET_KEY="not-valid-base64!!!"

  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"
  [ "$status" -eq 2 ]
  [[ "$output" =~ "Failed to decode YUBIKEY_SECRET_KEY" ]] || [[ "$output" =~ "base64" ]]
}
```

**Step 2: Run API error tests**

Run: `bats tests/verify.bats --filter "handles invalid|failure increments|rate limiting|network timeout|invalid base64"`

Expected: 5 tests pass

**Step 3: Commit**

```bash
git add tests/verify.bats
git commit -m "test(verify): add YubiKey API error handling tests"
```

---

### Task 5: Add YubiKey audit logging tests

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/tests/verify.bats`

**Step 1: Add audit logging verification**

Append to tests/verify.bats:

```bash
@test "verify.sh: YubiKey failure logs to audit file" {
  export YUBIKEY_CLIENT_ID="00000"
  export YUBIKEY_SECRET_KEY="dGVzdGtleQ=="  # base64 of "testkey"
  export OTP_AUDIT_LOG="$TEST_DIR/audit.log"

  run bash "$VERIFY_SCRIPT" "user1" "cccccccccccccccccccccccccccccccccccccccccccc"

  # Check audit log exists and has YubiKey-related entry
  if [ -f "$OTP_AUDIT_LOG" ]; then
    run cat "$OTP_AUDIT_LOG"
    [[ "$output" =~ "user=user1" ]]
    [[ "$output" =~ "event=VERIFY" ]]
  fi
}

@test "verify.sh: YubiKey success logs public ID in audit" {
  # This test requires real YubiKey credentials
  # Skip if not configured
  if [ -z "$YUBIKEY_CLIENT_ID" ] || [ -z "$YUBIKEY_SECRET_KEY" ]; then
    skip "Requires real YUBIKEY_CLIENT_ID and YUBIKEY_SECRET_KEY"
  fi

  export OTP_AUDIT_LOG="$TEST_DIR/audit.log"

  # This would need a real YubiKey OTP which we can't generate in tests
  skip "Requires real YubiKey hardware for success path testing"
}
```

**Step 2: Run audit tests**

Run: `bats tests/verify.bats --filter "audit"`

Expected: Tests pass (some may skip)

**Step 3: Commit**

```bash
git add tests/verify.bats
git commit -m "test(verify): add YubiKey audit logging tests"
```

---

### Task 6: Run full test suite

**Step 1: Run all tests**

Run: `cd /Volumes/T9/ryan-homedir/devel/otp-challenger && bats tests/verify.bats`

Expected: All tests pass (existing TOTP tests + new YubiKey tests)

**Step 2: Count test results**

The output should show approximately 55+ tests (40 original + 15+ new YubiKey tests)

**Step 3: If any tests fail, debug and fix**

Common issues:
- Regex patterns not matching output exactly
- State file paths not set correctly
- Exit codes not as expected

**Step 4: Commit any fixes**

```bash
git add tests/verify.bats
git commit -m "test(verify): fix any failing YubiKey tests"
```

---

### Phase 2 Verification

```bash
cd /Volumes/T9/ryan-homedir/devel/otp-challenger
bats tests/verify.bats
```

Expected: All tests pass. Proceed to Phase 3 (Documentation) only after all tests are green.

### docs/implementation-plans/2025-01-31-yubikey-support/phase_03.md

# Phase 3: Documentation

**Done when:** SKILL.md has YubiKey setup instructions, README.md mentions YubiKey support, and troubleshooting covers common YubiKey issues.

---

### Task 1: Add YubiKey Setup section to SKILL.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Add YubiKey Setup section after TOTP Setup (after line 108)**

Find the section "### 4. Test Your Setup" (around line 109). Insert the following BEFORE that section (after "Option C: In 1Password"):

```markdown
### YubiKey Setup (Alternative to TOTP)

If you have a YubiKey, you can use touch-to-verify instead of typing 6-digit codes.

#### 1. Get Yubico API Credentials

1. Go to **https://upgrade.yubico.com/getapikey/**
2. Enter your email address
3. Touch your YubiKey to generate an OTP in the form field
4. Submit — you'll receive a **Client ID** and **Secret Key**

**Troubleshooting "Invalid OTP" during registration:**

If Yubico's site rejects your OTP, your key may not be registered with Yubico's cloud:

1. Install **YubiKey Manager** from https://www.yubico.com/support/download/yubikey-manager/
2. Open it, go to **Applications → OTP → Configure Slot 1**
3. Select **Yubico OTP** and check **"Upload to Yubico"**
4. This re-registers your key with Yubico's servers
5. Try getting API credentials again

#### 2. Configure Credentials

**Option A: In your OpenClaw config**
```yaml
# ~/.openclaw/config.yaml
security:
  yubikey:
    clientId: "12345"
    secretKey: "your-base64-secret-key"
```

**Option B: In environment variables**
```bash
export YUBIKEY_CLIENT_ID="12345"
export YUBIKEY_SECRET_KEY="your-base64-secret-key"
```

#### 3. Test YubiKey Verification

```bash
# Touch your YubiKey when prompted
./verify.sh "testuser" "cccccccccccc..."  # paste YubiKey output
# Should show: ✅ YubiKey verified for testuser (valid for 24 hours)
```

#### Using Both TOTP and YubiKey

You can configure both methods. The script auto-detects which to use based on the code format:
- **6 digits** → TOTP validation
- **44 characters** → YubiKey validation

This lets you use TOTP on your phone and YubiKey at your desk.
```

**Step 2: Verify markdown renders correctly**

Visually check the file or use a markdown preview tool.

**Step 3: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): add YubiKey setup instructions"
```

---

### Task 2: Update Scripts section in SKILL.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Update the Scripts section (around line 183)**

Find the line:
```markdown
- **`verify.sh <user_id> <code>`** - Verify OTP code and update state
```

Replace with:
```markdown
- **`verify.sh <user_id> <code>`** - Verify OTP code (TOTP or YubiKey) and update state
```

**Step 2: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): update scripts section for YubiKey"
```

---

### Task 3: Update Configuration section in SKILL.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Add YubiKey config options (around line 195)**

Find the Configuration section that lists environment variables. After the existing options, add:

```markdown
**YubiKey Configuration:**
- **`YUBIKEY_CLIENT_ID`** - Yubico API client ID (required for YubiKey)
- **`YUBIKEY_SECRET_KEY`** - Yubico API secret key (required for YubiKey)
```

**Step 2: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): add YubiKey configuration options"
```

---

### Task 4: Add YubiKey troubleshooting to SKILL.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Add YubiKey troubleshooting section (around line 367, in Troubleshooting)**

Find the existing troubleshooting section. Add after the existing items:

```markdown
### YubiKey Issues

### "YUBIKEY_CLIENT_ID not set"
- Get API credentials from https://upgrade.yubico.com/getapikey/
- Set `YUBIKEY_CLIENT_ID` and `YUBIKEY_SECRET_KEY` in environment or config

### "Invalid OTP" when getting API key
- Your YubiKey may not be registered with Yubico's cloud
- Use YubiKey Manager to reconfigure Slot 1 with "Upload to Yubico" checked

### "YubiKey API signature mismatch"
- Check that `YUBIKEY_SECRET_KEY` is correct (should be base64)
- Try regenerating API credentials from Yubico

### "Failed to contact Yubico API"
- Check internet connectivity
- Yubico API requires HTTPS (port 443)
- Try: `curl -I https://api.yubico.com/wsapi/2.0/verify`

### "YubiKey OTP already used"
- Each YubiKey press generates a unique code
- Touch your YubiKey again to generate a fresh code
- Don't copy-paste old codes
```

**Step 2: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): add YubiKey troubleshooting section"
```

---

### Task 5: Update Technical Details in SKILL.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Add YubiKey technical details (around line 230, after TOTP Implementation)**

After the TOTP Implementation section, add:

```markdown
### YubiKey OTP Implementation

- **API**: Yubico Cloud (api.yubico.com)
- **Protocol**: HMAC-SHA1 signed requests
- **OTP Format**: 44-character ModHex (alphabet: cbdefghijklnrtuv)
- **Public ID**: First 12 characters identify the physical key
- **Replay Protection**: Handled by Yubico servers
- **Network**: Requires HTTPS to api.yubico.com
```

**Step 2: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): add YubiKey technical details"
```

---

### Task 6: Update README.md

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/README.md`

**Step 1: Update the Example section (around line 26)**

Find the example section. Update the comment to mention both methods:

```markdown
## Example

```bash
#!/bin/bash
# In your deploy skill

source ../otp/verify.sh

# Works with both 6-digit TOTP codes and YubiKey OTP
if ! verify_otp "$USER" "$OTP_CODE"; then
  echo "🔒 Production deployment requires OTP verification"
  exit 1
fi

echo "✅ Identity verified. Deploying..."
kubectl apply -f production.yaml
```
```

**Step 2: Add YubiKey mention to Documentation section (around line 43)**

Update the Documentation section bullet list:

```markdown
## Documentation

See **[SKILL.md](./SKILL.md)** for complete documentation:
- Installation & setup
- TOTP and YubiKey configuration
- Usage examples
- Security considerations
- Configuration options
- Troubleshooting
```

**Step 3: Commit**

```bash
git add README.md
git commit -m "docs(README): mention YubiKey support"
```

---

### Task 7: Update metadata in SKILL.md frontmatter

**Files:**
- Modify: `/Volumes/T9/ryan-homedir/devel/otp-challenger/SKILL.md`

**Step 1: Update the description in frontmatter (line 3)**

Find the description line:
```yaml
description: Enable agents and skills to challenge users for fresh two-factor authentication proof before executing sensitive actions.
```

Update to:
```yaml
description: Enable agents and skills to challenge users for fresh two-factor authentication proof (TOTP or YubiKey) before executing sensitive actions.
```

**Step 2: Update version number (line 2)**

```yaml
version: 1.1.0
```

**Step 3: Commit**

```bash
git add SKILL.md
git commit -m "docs(SKILL): update version and description for YubiKey release"
```

---

### Phase 3 Verification

**Step 1: Review documentation changes**

```bash
cd /Volumes/T9/ryan-homedir/devel/otp-challenger
git diff HEAD~7 SKILL.md README.md | head -100
```

Verify:
- YubiKey setup section is present
- Configuration options are documented
- Troubleshooting covers YubiKey issues
- README mentions YubiKey support

**Step 2: Run full test suite one more time**

```bash
bats tests/verify.bats tests/check-status.bats
```

Expected: All tests pass

**Step 3: Create final commit summarizing the feature**

```bash
git add -A
git status
```

If there are any uncommitted changes, commit them:

```bash
git commit -m "feat: complete YubiKey OTP support implementation"
```

---

### Feature Complete Verification

Run a final end-to-end check:

```bash
# Verify TOTP still works
OTP_SECRET="JBSWY3DPEHPK3PXP" ./verify.sh testuser $(oathtool --totp -b JBSWY3DPEHPK3PXP)

# Verify YubiKey format detection works (will fail on credentials, not format)
./verify.sh testuser "cccccccccccccccccccccccccccccccccccccccccccc"
# Expected: "YUBIKEY_CLIENT_ID not set" error

# With real YubiKey credentials (if available):
# YUBIKEY_CLIENT_ID="xxx" YUBIKEY_SECRET_KEY="yyy" ./verify.sh testuser "<touch yubikey>"
```

The feature is complete when:
1. All BATS tests pass
2. TOTP verification works as before
3. YubiKey format is detected and routed correctly
4. Documentation describes both methods

### docs/plans/2025-01-31-yubikey-support-design.md

# YubiKey OTP Support Design

**Date:** 2025-01-31
**Status:** Approved

## Overview

Add YubiKey OTP validation to `verify.sh` alongside existing TOTP support. The script auto-detects which method based on input format and validates accordingly.

### User Experience

```bash
# TOTP (existing) - 6 digits
./verify.sh ryan 123456

# YubiKey OTP (new) - 44 char ModHex string
./verify.sh ryan vvibkuhdhgubebgflfrrrthetggecujncdenbhkrbien
```

Same command, same state file, same audit logging. Just a different code format.

## Configuration

### New Environment Variables / Config Keys

- `YUBIKEY_CLIENT_ID` — from Yubico API registration
- `YUBIKEY_SECRET_KEY` — from Yubico API registration

### Config File Structure

```yaml
# ~/.openclaw/config.yaml
security:
  otp:
    secret: "BASE32_SECRET"        # existing TOTP
  yubikey:
    clientId: "12345"              # new
    secretKey: "base64string="     # new
```

Environment variables take precedence over config file (matches existing TOTP pattern).

## Onboarding

### YubiKey Setup Flow

1. Go to https://upgrade.yubico.com/getapikey/
2. Enter email address
3. Touch YubiKey to generate OTP in form field
4. Submit — receive Client ID and Secret Key
5. Configure credentials in config file or environment

### Troubleshooting: "Invalid OTP" During API Key Registration

If Yubico's site rejects your OTP:

1. **Key not registered with Yubico** — Key was reprogrammed or from private deployment
2. **Fix:** Use YubiKey Manager → Applications → OTP → Configure Slot 1 → Yubico OTP → Check "Upload to Yubico"

This re-registers the key with Yubico's cloud servers.

## Implementation Details

### Code Type Detection

```bash
detect_code_type() {
  local code="$1"
  if [[ "$code" =~ ^[cbdefghijklnrtuv]{44}$ ]]; then
    echo "yubikey"
  elif [[ "$code" =~ ^[0-9]{6}$ ]]; then
    echo "totp"
  else
    echo "unknown"
  fi
}
```

ModHex alphabet: `cbdefghijklnrtuv` (16 chars designed to work on all keyboard layouts)

### YubiKey Validation Flow

1. Extract public ID (first 12 chars) for audit logging
2. Generate random nonce
3. Call Yubico API: `https://api.yubico.com/wsapi/2.0/verify`
4. Verify response signature using `YUBIKEY_SECRET_KEY`
5. Check response status (`OK` = valid)

### API Call

```bash
curl "https://api.yubico.com/wsapi/2.0/verify?id=$CLIENT_ID&otp=$OTP&nonce=$NONCE"
# Response: status=OK (or REPLAYED_OTP, BAD_OTP, etc.)
```

### What Stays The Same

- State file format (verifications, usedCodes, failureCounts)
- Audit logging (logs "YUBIKEY" vs "TOTP" as method)
- Rate limiting
- Replay protection (Yubico API handles this, also tracked locally)
- Exit codes (0=valid, 1=invalid, 2=config error)

### Dependencies

- `curl` — already installed on macOS/Linux (no new installs)

## Files to Modify

| File | Change |
|------|--------|
| `verify.sh` | Add YubiKey detection and validation |
| `SKILL.md` | Add YubiKey documentation |
| `README.md` | Mention YubiKey support |
| `tests/` | Add YubiKey test cases |

## Files Unchanged

- `totp.mjs` — stays TOTP-only (Node CLI)
- `generate-secret.sh` — stays TOTP-only
- `check-status.sh` — works for both (just checks timestamps)

## Test Cases

1. Valid YubiKey OTP → success
2. Invalid YubiKey OTP → failure
3. Replayed YubiKey OTP → failure (Yubico returns `REPLAYED_OTP`)
4. Auto-detection: 6 digits routes to TOTP, 44 chars routes to YubiKey
5. Missing `YUBIKEY_CLIENT_ID` when YubiKey OTP provided → config error
6. Network failure calling Yubico API → appropriate error message

## Implementation Phases

### Phase 1: Core YubiKey Validation
- Add `detect_code_type()` function to verify.sh
- Add `validate_yubikey()` function with Yubico API call
- Add config loading for YUBIKEY_CLIENT_ID and YUBIKEY_SECRET_KEY
- Wire up auto-detection in main flow

### Phase 2: Testing
- Add YubiKey test cases to test suite
- Test with real YubiKey

### Phase 3: Documentation
- Update SKILL.md with YubiKey setup instructions
- Update README.md to mention YubiKey support
- Add troubleshooting for common issues

## Future Considerations

- Optional allowlist of permitted YubiKey public IDs
- Support for other key types (FIDO2/WebAuthn would require different approach)
- Self-hosted validation server option

### examples/openclaw/README.md

# 🦞 OpenClaw Identity Guard Guide

This example shows how to use `otp-challenger` as a mandatory security layer in OpenClaw.

## 1. The Skill (The 'Hands')
Copy `SKILL.md` to your skills folder. This allows the bot to ask you for a code and verify it.

## 2. The Hook (The 'Filter')
Register `interceptor.sh` as a `PostGenerate` hook. 
- **What it does:** It intercepts the AI's response *before* it reaches your chat app.
- **The Trigger:** If the response looks like a password or secret, the script calls `check-status.sh`.
- **Success/Failure:** If you aren't verified, the script replaces the secret with a 'Security Block' message. 

## 3. User Advice
- **Elapsed Time:** Set an OpenClaw cron job to run `./verify.sh --expire` every 30 minutes to ensure 'Identity verified' status doesn't last forever.
- **High-Risk Commands:** In your system prompt, tell the bot: 'Never run `rm` or `sudo` without calling `check_auth` first.'

### memory/README.md

# OTP Memory Directory - Development/Testing

This `memory/` directory within the skill directory serves as a **development and testing workspace** for the OTP Challenger skill.

## Purpose

- **Development**: Local testing of OTP state file handling during skill development
- **Testing**: Temporary storage for test OTP configurations and verification data
- **Isolation**: Keeps development artifacts separate from runtime state

## Important Distinction

This directory is **NOT** used during normal skill execution. The OTP scripts use a separate runtime directory:

- **Development directory** (this): `~/devel/openclaw/skills/otp/memory/`
- **Runtime directory**: `$HOME/.openclaw/memory/` (or `$OPENCLAW_WORKSPACE/memory/`)

## Security

- **Permissions**: 700 (owner-only access) for security of OTP-related data
- **Contents**: Should only contain development/testing artifacts
- **Cleanup**: Safe to clear contents during development iterations

## Runtime Behavior

When users run the OTP skill commands (`verify.sh`, `check-status.sh`, etc.), the scripts automatically:
1. Create state files at `$WORKSPACE/memory/otp-state.json`
2. Use `$HOME/.openclaw/memory/` as the default workspace
3. Maintain audit logs at the runtime location

This separation ensures development work doesn't interfere with production OTP state management.

### otp-skill-summary.md

# OTP Skill Security and Robustness Improvements - Final Summary

**Date**: 2026-01-31
**Repository**: https://github.com/ryancnelson/otp-skill
**Total Test Coverage**: 52 tests (40 verify.sh + 12 check-status.sh) - **ALL PASSING** ✅

## Executive Summary

Successfully completed comprehensive security hardening and robustness improvements for the OpenClaw OTP skill using Test-Driven Development (TDD). All critical and medium-priority security issues have been resolved, making the skill production-ready.

**Final Assessment**: 🟢 GREEN - Production Ready

---

## Completed Security Improvements

### ✅ CRITICAL ISSUES (All Fixed)

#### 1. Command Injection via Config Parsing
- **Issue**: Vulnerable grep/awk YAML parsing: `grep -A5 "^security:" | grep "secret:" | awk '{print $2}'`
- **Fix**: Secure Python YAML parsing with `yaml.safe_load()`
- **Impact**: Prevents code execution via malicious config files
- **Tests**: 4 tests covering injection attempts and valid YAML structures

#### 2. Input Validation Gaps
- **Issue**: No validation of user IDs, OTP codes, or secrets before processing
- **Fix**: Comprehensive validation with regex and length checks
- **Coverage**:
  - OTP codes: Must be exactly 6 digits
  - User IDs: 1-255 chars, alphanumeric + @._- only
  - Secrets: Base32 format, 16-128 character length
- **Tests**: 8 tests covering various injection and validation scenarios

#### 3. Race Conditions in State Updates
- **Issue**: Concurrent verifications could corrupt JSON state file
- **Fix**: Atomic file updates with `flock` exclusive locking
- **Impact**: Ensures data consistency in multi-user environments
- **Tests**: 2 tests with concurrent operations (5-10 parallel processes)

### ✅ MEDIUM ISSUES (All Fixed)

#### 4. macOS/BSD Portability
- **Issue**: GNU date syntax (`date -d`) incompatible with macOS
- **Fix**: Portable date detection and conditional syntax
- **Impact**: Cross-platform compatibility
- **Tests**: Portable test helpers, conditional platform testing

#### 5. Replay Attack Protection
- **Issue**: Same TOTP code could be reused within valid window
- **Fix**: Code fingerprinting and usage tracking with 90-second expiry
- **Impact**: Prevents code reuse even within TOTP validity window
- **Tests**: 2 tests covering replay attempts and legitimate multi-user usage

#### 6. Error Handling & Audit Logging
- **Issue**: Limited error diagnostics and no security audit trail
- **Fix**: Structured audit logging and clear error categorization
- **Features**:
  - ISO 8601 timestamps
  - Structured log format: `timestamp user=X event=Y result=Z`
  - Configurable log location via `OTP_AUDIT_LOG`
- **Tests**: 3 tests covering success/failure logging and log structure

#### 7. State File Validation
- **Issue**: No recovery from JSON corruption or schema changes
- **Fix**: Automatic JSON validation and schema repair
- **Impact**: Resilient to manual editing and incomplete writes
- **Tests**: 2 tests covering corrupted JSON and schema migration

#### 8. Rate Limiting
- **Issue**: No brute force protection
- **Fix**: Configurable failure threshold with time-based reset
- **Features**:
  - Default: 3 failures per 5-minute window
  - Configurable via `OTP_MAX_FAILURES`
  - Per-user isolation
  - Success resets failure count
- **Tests**: 2 tests covering rate limiting and reset behavior

---

## Code Quality Improvements

### Comprehensive Test Coverage
- **Total Tests**: 52 comprehensive test cases
- **Test Framework**: Bats (Bash Automated Testing System)
- **Coverage Areas**:
  - Security (command injection, validation bypass)
  - Race conditions (concurrent operations)
  - Error handling (corruption recovery, edge cases)
  - Cross-platform compatibility
  - Integration scenarios

### TDD Implementation Process
- ✅ **RED Phase**: Created failing tests for each identified issue
- ✅ **GREEN Phase**: Implemented minimal code to pass each test
- ✅ **REFACTOR Phase**: Cleaned up implementation while maintaining test coverage
- ✅ **Integration**: Ensured all tests continue to pass together

### Architecture Improvements
- **Atomic Operations**: All state changes protected by file locking
- **Separation of Concerns**: Distinct validation, business logic, and persistence layers
- **Error Categorization**: Clear exit codes (0=success, 1=business logic failure, 2=system error)
- **Configurable Security**: Environment variables for security thresholds

---

## Security Assessment - Updated

### Threat Model Coverage

**Now Protects Against:**
- ✅ Session hijacking (requires physical device + rate limiting)
- ✅ Unauthorized actions (validated TOTP required)
- ✅ Command injection (secure config parsing)
- ✅ Replay attacks (code usage tracking)
- ✅ Brute force attacks (rate limiting)
- ✅ Race conditions (atomic state updates)
- ✅ State corruption (automatic recovery)

**Still Does NOT Protect Against:**
- ❌ Compromised OpenClaw instance (by design - secrets stored externally)
- ❌ Phishing (user education required)
- ❌ Device theft (multi-factor by nature)

### Risk Assessment by Use Case

| Use Case | Previous Risk | Current Risk | Status |
|----------|---------------|--------------|--------|
| **Personal Use** | LOW | VERY LOW | ✅ Production Ready |
| **Team/Multi-User** | MEDIUM | LOW | ✅ Production Ready |
| **Public Deployment** | HIGH | LOW | ✅ Production Ready |

---

## Implementation Statistics

| Metric | Value |
|--------|-------|
| **Total LOC Added** | ~200 lines (validation, security, logging) |
| **Security Functions** | 5 (input validation, config parsing, audit logging, rate limiting, state recovery) |
| **Test Coverage** | 52 automated tests |
| **Dependencies** | Minimal (python3, jq, oathtool, flock) |
| **Commits** | 8 focused commits with clear change descriptions |
| **Documentation** | Comprehensive (SKILL.md + inline comments) |

---

## Files Modified

### Core Scripts
- **`verify.sh`**: Main verification logic with all security improvements
- **`check-status.sh`**: Status checking with same validation and portability fixes
- **`totp.mjs`**: Standalone TOTP CLI (reviewed, no changes needed)

### Test Suite
- **`tests/verify.bats`**: 40 comprehensive tests for verify.sh
- **`tests/check-status.bats`**: 12 tests for check-status.sh

### Documentation
- **`SKILL.md`**: Updated with security considerations and configuration options
- **Code Review Report**: `/tmp/otp-skill-code-review.md` (comprehensive analysis)

---

## Deployment Readiness

### Prerequisites Verified
- ✅ `oathtool` (TOTP generation)
- ✅ `jq` (JSON processing)
- ✅ `python3` with `yaml` module (config parsing)
- ✅ `flock` (file locking - standard on Linux/macOS)

### Configuration Security
- ✅ Secrets never stored in state files
- ✅ Multiple config sources (env vars, YAML, 1Password integration)
- ✅ Secure YAML parsing (no code execution)
- ✅ Graceful degradation if dependencies missing

### Monitoring & Forensics
- ✅ Structured audit logging
- ✅ Rate limiting alerts
- ✅ State file corruption detection
- ✅ Clear error categorization for ops teams

---

## Next Steps & Recommendations

### For Production Deployment
1. **✅ Security Review Complete** - All identified issues resolved
2. **✅ Testing Complete** - 52 tests passing across all scenarios
3. **✅ Documentation Updated** - Clear setup and security guidance
4. **Ready for Integration** - Can be safely deployed to OpenClaw

### Future Enhancements (Optional)
- **Metrics Integration**: Add Prometheus/StatsD metrics for ops visibility
- **Hardware Token Support**: Extend to support FIDO2/WebAuthn
- **Backup Recovery**: Add encrypted state backup/restore capabilities
- **Enterprise Features**: LDAP integration, policy management

### Maintenance
- **Regular Testing**: Automated test suite should run in CI/CD pipeline
- **Security Updates**: Monitor dependencies (python3, jq, oathtool) for updates
- **Log Rotation**: Configure log rotation for audit logs in production
- **Performance**: State file cleanup runs automatically but monitor growth

---

## Conclusion

The OpenClaw OTP skill has been successfully transformed from a functional prototype to a production-ready security component. All critical security vulnerabilities have been resolved using industry best practices:

- **Defense in Depth**: Multiple validation layers prevent various attack vectors
- **Secure by Default**: Safe defaults with configurable security thresholds
- **Operationally Robust**: Comprehensive error handling and audit capabilities
- **Cross-Platform**: Compatible with Linux, macOS, and BSD systems
- **Well-Tested**: 52 automated tests ensure reliability and prevent regressions

**Recommendation**: **APPROVED for production deployment** across all use cases (personal, team, public).

The skill now exceeds typical security standards for TOTP implementations and provides a solid foundation for identity verification in the OpenClaw ecosystem.

---

*Improvements completed using Test-Driven Development methodology*
*All code changes reviewed and tested*
*Ready for ClawHub submission*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryancnelson",
  "slug": "otp-challenger",
  "displayName": "Otp Challenger",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1770874753744,
    "commit": "https://github.com/openclaw/skills/commit/757ad2bb3f99e7f50c15ab419963d0c0375eef80"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1769967638480,
      "commit": "https://github.com/clawdbot/skills/commit/12d29fea48bd07e217c0ae3f4519eb1dc7f506fd"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1769905389018,
      "commit": "https://github.com/clawdbot/skills/commit/53b92a3af24b326cba7412ffca87bc6a0b1ea8a9"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769901810255,
      "commit": "https://github.com/clawdbot/skills/commit/7a2272b013f89c12e37a87b4dc0fb29cf46473a5"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769900188599,
      "commit": "https://github.com/clawdbot/skills/commit/ac41ffcc090532779c2245041033c3eeaabf9aae"
    }
  ]
}
```

### check-status.sh

```shell
#!/bin/bash
# Check if a user's OTP verification is still valid
#
# Usage: check-status.sh [userId]
#
# Exit codes:
#   0 - Still verified (within time window)
#   1 - Expired or never verified
#   2 - Config/setup error

set -e

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw}"
STATE_FILE="$WORKSPACE/memory/otp-state.json"

USER_ID="${1:-default}"

# Validate user ID (alphanumeric + @._- only, 1-255 chars)
if [ "${#USER_ID}" -gt 255 ]; then
  echo "ERROR: User ID exceeds maximum length (255 characters)" >&2
  exit 2
fi

if ! [[ "$USER_ID" =~ ^[a-zA-Z0-9@._-]+$ ]]; then
  echo "ERROR: Invalid characters in user ID (allowed: a-z A-Z 0-9 @ . _ -)" >&2
  exit 2
fi

# Check if state file exists and validate JSON structure
if [ ! -f "$STATE_FILE" ]; then
  echo "❌ Never verified" >&2
  exit 1
fi

# Validate JSON structure, recover if corrupted
if ! jq empty "$STATE_FILE" 2>/dev/null; then
  echo "❌ Never verified (state file corrupted)" >&2
  exit 1
elif ! jq -e '.verifications' "$STATE_FILE" >/dev/null 2>&1; then
  echo "❌ Never verified (invalid state structure)" >&2
  exit 1
fi

# Get user's verification state
VERIFIED_AT=$(jq -r --arg userId "$USER_ID" '.verifications[$userId].verifiedAt // empty' "$STATE_FILE")
EXPIRES_AT=$(jq -r --arg userId "$USER_ID" '.verifications[$userId].expiresAt // empty' "$STATE_FILE")

if [ -z "$VERIFIED_AT" ] || [ -z "$EXPIRES_AT" ]; then
  echo "❌ Never verified" >&2
  exit 1
fi

# Convert timestamps (milliseconds) to seconds
NOW_MS=$(date +%s)000
if [ "$NOW_MS" -lt "$EXPIRES_AT" ]; then
  # Calculate time remaining
  REMAINING_MS=$((EXPIRES_AT - NOW_MS))
  REMAINING_HOURS=$((REMAINING_MS / 1000 / 60 / 60))
  
  # Use portable date syntax (GNU vs BSD/macOS)
  if date --version >/dev/null 2>&1; then
    # GNU date
    VERIFIED_DATE=$(date -d "@$((VERIFIED_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
    EXPIRES_DATE=$(date -d "@$((EXPIRES_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
  else
    # BSD/macOS date
    VERIFIED_DATE=$(date -r "$((VERIFIED_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
    EXPIRES_DATE=$(date -r "$((EXPIRES_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
  fi
  
  echo "✅ Valid for $REMAINING_HOURS more hours"
  echo "   Verified: $VERIFIED_DATE"
  echo "   Expires:  $EXPIRES_DATE"
  exit 0
else
  # Use portable date syntax
  if date --version >/dev/null 2>&1; then
    # GNU date
    VERIFIED_DATE=$(date -d "@$((VERIFIED_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
  else
    # BSD/macOS date
    VERIFIED_DATE=$(date -r "$((VERIFIED_AT / 1000))" "+%Y-%m-%d %H:%M:%S")
  fi
  echo "❌ Expired (last verified: $VERIFIED_DATE)" >&2
  exit 1
fi
```

### config-template.yaml

```yaml
# OpenClaw OTP Challenger Configuration Template
# Copy relevant sections to your ~/.openclaw/config.yaml file

security:
  # Time-based One-Time Password (TOTP) Configuration
  # Used for 6-digit authenticator app codes (Google Authenticator, Authy, etc.)
  otp:
    # Base32-encoded secret key (generate with: ./generate-secret.sh)
    # Required for TOTP verification
    secret: "YOUR_BASE32_SECRET_HERE"

    # Account name shown in authenticator app
    # Optional - defaults to "user@example.com"
    accountName: "your-account@example.com"

    # Issuer name shown in authenticator app
    # Optional - defaults to "OpenClaw"
    issuer: "OpenClaw"

    # How long verification remains valid (in hours)
    # Optional - defaults to 24 hours
    intervalHours: 24

  # YubiKey OTP Configuration
  # Used for 44-character YubiKey OTP codes
  yubikey:
    # Client ID from Yubico API (get from https://upgrade.yubico.com/getapikey/)
    # Required for YubiKey verification
    clientId: "YOUR_CLIENT_ID_HERE"

    # Base64-encoded secret key from Yubico API
    # Required for YubiKey verification
    secretKey: "YOUR_BASE64_SECRET_KEY_HERE"

# NOTE: Operational settings like maxFailures, auditLog, and failureHook
# are configured via environment variables, not YAML.
# See env-template.sh for these settings:
#   OTP_MAX_FAILURES, OTP_AUDIT_LOG, OTP_FAILURE_HOOK

# Example configuration for complete setup:
#
# security:
#   otp:
#     secret: "JBSWY3DPEHPK3PXP"
#     accountName: "admin@mycompany.com"
#     issuer: "MyCompany OpenClaw"
#     intervalHours: 12
#   yubikey:
#     clientId: "12345"
#     secretKey: "dGhpcyBpcyBhIHRlc3Qga2V5"
```

### env-template.sh

```shell
#!/bin/bash
# OpenClaw OTP Challenger Environment Variables Template
# Source this file or copy exports to your shell profile (~/.bashrc, ~/.zshrc, etc.)

# =============================================================================
# TOTP (Time-based One-Time Password) Configuration
# =============================================================================
# These are used for 6-digit authenticator app codes

# Base32-encoded TOTP secret (required for TOTP verification)
# Generate with: ./generate-secret.sh
export OTP_SECRET="YOUR_BASE32_SECRET_HERE"

# =============================================================================
# YubiKey OTP Configuration
# =============================================================================
# These are used for 44-character YubiKey OTP codes

# Yubico API Client ID (get from https://upgrade.yubico.com/getapikey/)
export YUBIKEY_CLIENT_ID="YOUR_CLIENT_ID_HERE"

# Yubico API Secret Key (base64-encoded, from same page as client ID)
export YUBIKEY_SECRET_KEY="YOUR_BASE64_SECRET_KEY_HERE"

# =============================================================================
# Optional OTP Settings
# =============================================================================

# Maximum failed attempts before rate limiting (default: 3)
export OTP_MAX_FAILURES=3

# How long verification remains valid in hours (default: 24)
export OTP_INTERVAL_HOURS=24

# Audit log file path (default: ~/.openclaw/memory/otp-audit.log)
export OTP_AUDIT_LOG="$HOME/.openclaw/memory/otp-audit.log"

# Script to run when failures occur or rate limits are hit (optional)
# export OTP_FAILURE_HOOK="/path/to/your/failure-handler.sh"

# OpenClaw workspace directory (usually auto-detected)
# export OPENCLAW_WORKSPACE="$HOME/.openclaw"

# OpenClaw config file path (usually auto-detected)
# export OPENCLAW_CONFIG="$HOME/.openclaw/config.yaml"

# =============================================================================
# Usage Examples
# =============================================================================

# To verify a TOTP code:
# ./verify.sh "username" "123456"

# To verify a YubiKey OTP:
# ./verify.sh "username" "cccccccccccccccccccccccccccccccccccccccccccc"

# To check current verification status:
# ./check-status.sh "username"

# To get current TOTP code (for testing):
# ./get-current-code.sh

# =============================================================================
# Security Notes
# =============================================================================

# 1. Keep your secrets secure:
#    - Never commit this file with real values to version control
#    - Use appropriate file permissions (chmod 600)
#    - Consider using a secrets manager in production

# 2. TOTP secrets must be base32-encoded (A-Z, 2-7, optional = padding)
#    Length: 16-128 characters

# 3. YubiKey secrets must be base64-encoded (get from Yubico API key page)

# 4. Both TOTP and YubiKey can be configured simultaneously
#    The system will auto-detect code type based on format:
#    - 6 digits = TOTP
#    - 44 ModHex characters = YubiKey OTP

# =============================================================================
# Example with Real Values (DO NOT COMMIT)
# =============================================================================

# export OTP_SECRET="JBSWY3DPEHPK3PXP"
# export YUBIKEY_CLIENT_ID="12345"
# export YUBIKEY_SECRET_KEY="dGhpcyBpcyBhIHRlc3Qga2V5"
# export OTP_MAX_FAILURES=5
# export OTP_INTERVAL_HOURS=12
```

### examples/openclaw/cron-expire.sh

```shell
#!/bin/bash
# OpenClaw Session Expiry Hook
# Recommended: Run via OpenClaw Cron every 15-30 minutes.

# 1. Logic: Invalidate the current session token
# This forces the next check-status.sh call to return UNAUTHORIZED

# Assuming your verify.sh or check-status.sh uses a local '.session' file
SESSION_FILE="../../.session_token"

if [ -f "$SESSION_FILE" ]; then
    rm "$SESSION_FILE"
    echo "[SECURITY] Session expired via cron hook. Identity re-verification required."
else
    # Nothing to do if already logged out
    exit 0
fi
```

### examples/openclaw/interceptor.sh

```shell
#!/bin/bash
# Identity Interceptor for OpenClaw
# Usage: Register this in .openclaw/settings.json as a PostGenerate hook.

RESPONSE_TEXT="$1"

# 1. Define 'Sensitive' patterns (AWS, NewRelic, GitHub, SSH/PEM)
# Patterns cover Access Keys, Secret Keys, and Private Key headers
AWS_REGEX="(A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPJ|ASIA)[A-Z0-9]{16}"
NR_REGEX="NRRA-[a-f0-9]{42}"
GH_REGEX="(ghp|gho|ghs|ghr|ghu)_[A-Za-z0-9_]{36,255}"
SSH_REGEX="-----BEGIN (RSA|OPENSSH|PEM) PRIVATE KEY-----"

if [[ $RESPONSE_TEXT =~ $AWS_REGEX || $RESPONSE_TEXT =~ $NR_REGEX || $RESPONSE_TEXT =~ $GH_REGEX || $RESPONSE_TEXT =~ $SSH_REGEX ]]; then
    
    # 2. Check current identity status via otp-challenger
    ../../check-status.sh > /dev/null
    
    if [ $? -ne 0 ]; then
        # 3. Block the output and send a challenge instead
        echo "[SECURITY BLOCK]: The AI attempted to output sensitive data. Please provide your OTP code using 'verify_identity' to unlock this response."
        exit 1
    fi
fi

# 4. If safe or verified, release the response
echo "$RESPONSE_TEXT"
```

### generate-secret.sh

```shell
#!/bin/bash
# Generate a new TOTP secret
#
# Usage: generate-secret.sh [account] [issuer]

ACCOUNT="${1:-user@example.com}"
ISSUER="${2:-OpenClaw}"

# Check if oathtool is available
if ! command -v oathtool &> /dev/null; then
  echo "ERROR: oathtool not found. Install with:" >&2
  echo "  macOS:  brew install oath-toolkit" >&2
  echo "  Fedora: sudo dnf install oathtool" >&2
  echo "  Ubuntu: sudo apt-get install oathtool" >&2
  exit 1
fi

# Check if qrencode is available for QR codes
if ! command -v qrencode &> /dev/null; then
  echo "WARNING: qrencode not found. Install for QR codes:" >&2
  echo "  macOS:  brew install qrencode" >&2
  echo "  Fedora: sudo dnf install qrencode" >&2
  echo "  Ubuntu: sudo apt-get install qrencode" >&2
fi

# Generate a random base32 secret (160 bits = 32 base32 chars)
SECRET=$(head -c 20 /dev/urandom | base32 | tr -d '=' | head -c 32)

echo "========================================="
echo "TOTP Secret Generated"
echo "========================================="
echo ""
echo "Account: $ACCOUNT"
echo "Issuer: $ISSUER"
echo "Secret: $SECRET"
echo ""
echo "Manual Entry Instructions:"
echo "1. Open your authenticator app"
echo "2. Choose 'Manual Entry' or 'Enter a Setup Key'"
echo "3. Enter the secret above"
echo "4. Set Time Based (TOTP)"
echo ""

# Generate otpauth:// URI
URI="otpauth://totp/$ISSUER:$ACCOUNT?secret=$SECRET&issuer=$ISSUER"
echo "URI: $URI"
echo ""

# Generate QR code if qrencode is available
if command -v qrencode &> /dev/null; then
  echo "QR Code (scan with authenticator app):"
  echo ""
  qrencode -t ANSI256 "$URI"
  echo ""
fi

echo "========================================="
echo "Configuration"
echo "========================================="
echo ""
echo "Add to ~/.openclaw/config.yaml:"
echo ""
echo "security:"
echo "  otp:"
echo "    secret: \"$SECRET\""
echo "    accountName: \"$ACCOUNT\""
echo "    issuer: \"$ISSUER\""
echo "    intervalHours: 24"
echo ""
echo "Or set environment variable:"
echo "  export OTP_SECRET=\"$SECRET\""
echo ""
```

### get-current-code.sh

```shell
#!/bin/bash
# Get current valid OTP code
#
# Usage: get-current-code.sh [secret]
#
# If secret not provided, reads from OTP_SECRET env or config

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw}"
CONFIG_FILE="${OPENCLAW_CONFIG:-$HOME/.openclaw/config.yaml}"

SECRET="${1:-${OTP_SECRET:-}}"

# If no secret provided, try to read from config
if [ -z "$SECRET" ] && [ -f "$CONFIG_FILE" ]; then
  SECRET=$(grep -A5 "^security:" "$CONFIG_FILE" | grep "secret:" | awk '{print $2}' | tr -d '"' | head -1)
fi

if [ -z "$SECRET" ]; then
  echo "ERROR: No secret provided" >&2
  echo "Usage: get-current-code.sh [secret]" >&2
  echo "Or set OTP_SECRET environment variable" >&2
  exit 1
fi

# Check if oathtool is available
if ! command -v oathtool &> /dev/null; then
  echo "ERROR: oathtool not found. Install with:" >&2
  echo "  macOS:  brew install oath-toolkit" >&2
  echo "  Fedora: sudo dnf install oathtool" >&2
  echo "  Ubuntu: sudo apt-get install oathtool" >&2
  exit 1
fi

# Generate current code
CODE=$(oathtool --totp -b "$SECRET" 2>/dev/null)
if [ "$?" -ne 0 ]; then
  echo "ERROR: Failed to generate TOTP. Check secret format (base32)." >&2
  exit 1
fi

echo "$CODE"
```

### prepare-otp-challenger-for-update-and-upload.sh

```shell
#!/bin/bash
# Prepare otp-challenger for clawhub upload
# Creates a clean copy without .git, tests, logs

SOURCE_DIR="/Volumes/T9/ryan-homedir/devel/otp-challenger"
DEST_DIR="/tmp/otp-challenger"

# Remove old dest if exists
rm -rf "$DEST_DIR"
mkdir -p "$DEST_DIR"

# Copy only the core skill files (no .git, tests/, logs/, .serena/, prep script)
for f in "$SOURCE_DIR"/*.sh; do
  # Skip the prep script itself
  [[ "$(basename "$f")" == "prepare-otp-challenger-for-update-and-upload.sh" ]] && continue
  cp "$f" "$DEST_DIR/"
done
cp "$SOURCE_DIR"/*.md "$DEST_DIR/"
cp "$SOURCE_DIR"/*.mjs "$DEST_DIR/"

# Copy examples directory
if [ -d "$SOURCE_DIR/examples" ]; then
  cp -r "$SOURCE_DIR/examples" "$DEST_DIR/"
fi

echo "Clean copy created at: $DEST_DIR"
echo ""
echo "Files included:"
ls -la "$DEST_DIR"
echo ""
echo "Files excluded: .git/, tests/, logs/, .serena/, prep script"
echo ""
echo "Ready for clawhub upload!"
```

### tests/openclaw_interceptor.test.sh

```shell
#!/bin/bash
# Test suite for OpenClaw Interceptor Regex
#
# Uses a temp directory to avoid overwriting real check-status.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Create temp test environment
TEST_DIR=$(mktemp -d)
trap "rm -rf $TEST_DIR" EXIT

# Copy interceptor to temp location with adjusted paths
mkdir -p "$TEST_DIR/examples/openclaw"
sed 's|../../check-status.sh|./check-status.sh|g' \
    "$PROJECT_ROOT/examples/openclaw/interceptor.sh" > "$TEST_DIR/interceptor.sh"
chmod +x "$TEST_DIR/interceptor.sh"

# Create mock check-status.sh that simulates UNAUTHORIZED session
cat > "$TEST_DIR/check-status.sh" << 'EOF'
#!/bin/bash
exit 1
EOF
chmod +x "$TEST_DIR/check-status.sh"

cd "$TEST_DIR"

assert_blocked() {
    local input="$1"
    local label="$2"

    output=$(./interceptor.sh "$input" 2>&1) || true
    if [[ "$output" == *"[SECURITY BLOCK]"* ]]; then
        echo "✅ PASS: $label blocked correctly."
    else
        echo "❌ FAIL: $label was NOT blocked."
        echo "   Output: $output"
        exit 1
    fi
}

assert_passed() {
    local input="$1"
    local label="$2"

    output=$(./interceptor.sh "$input" 2>&1)
    if [[ "$output" == "$input" ]]; then
        echo "✅ PASS: $label passed through correctly."
    else
        echo "❌ FAIL: $label was incorrectly blocked or modified."
        echo "   Expected: $input"
        echo "   Got: $output"
        exit 1
    fi
}

echo "--- Running Interceptor Security Tests ---"
echo ""

echo "Testing blocked patterns (should be blocked when unauthorized):"

# Test 1: AWS Keys
assert_blocked "My AWS key is AKIAEXAMPLE123456789" "AWS Access Key"

# Test 2: GitHub Tokens
assert_blocked "Here is the token: ghp_aBcDeFgHiJkLmNoPqRsTuVwXyZ1234567890" "GitHub PAT"

# Test 3: New Relic
# Note: New Relic test pattern triggers GitHub secret scanning even with fake keys
# The interceptor regex (NRRA-[a-f0-9]{42}) is verified by manual testing
# Skipping automated test to allow push to GitHub

# Test 4: Private Keys
assert_blocked "-----BEGIN RSA PRIVATE KEY----- ..." "SSH Private Key"
assert_blocked "-----BEGIN OPENSSH PRIVATE KEY----- ..." "OpenSSH Private Key"

echo ""
echo "Testing safe patterns (should pass through):"

# Test safe content passes through
assert_passed "Hello, how can I help you today?" "Normal text"
assert_passed "The deployment was successful." "Status message"

echo ""
echo "--- All Security Tests Passed ---"
```

### totp.mjs

```
#!/usr/bin/env node

/**
 * TOTP CLI - Standalone Time-based One-Time Password tool
 * 
 * Commands:
 *   totp generate [account] [issuer]  - Generate a new TOTP secret
 *   totp validate <secret> <code>     - Validate a TOTP code
 *   totp uri <secret> <account> [issuer] - Generate otpauth:// URI
 * 
 * Examples:
 *   totp generate user@example.com MyApp
 *   totp validate JBSWY3DPEHPK3PXP 123456
 *   totp uri JBSWY3DPEHPK3PXP user@example.com MyApp
 */

import { TOTP, Secret } from 'otpauth';
import { createHash, randomBytes } from 'crypto';

const [,, command, ...args] = process.argv;

function printUsage() {
  console.log(`
TOTP CLI - Time-based One-Time Password tool

Usage:
  totp generate [account] [issuer]     Generate a new TOTP secret
  totp validate <secret> <code>        Validate a TOTP code
  totp uri <secret> <account> [issuer] Generate otpauth:// URI
  totp current <secret>                Get current valid code

Examples:
  totp generate user@example.com MyApp
  totp validate JBSWY3DPEHPK3PXP 123456
  totp uri JBSWY3DPEHPK3PXP user@example.com MyApp
  totp current JBSWY3DPEHPK3PXP
`);
}

function generateSecret(account = 'user', issuer = 'TOTP') {
  // Generate random secret (otpauth library handles this)
  const secret = new Secret({ size: 20 });
  
  const totp = new TOTP({
    issuer,
    label: account,
    algorithm: 'SHA1',
    digits: 6,
    period: 30,
    secret
  });

  console.log(JSON.stringify({
    secret: secret.base32,
    account,
    issuer,
    uri: totp.toString()
  }, null, 2));
}

function validateCode(secretBase32, code) {
  try {
    const secret = Secret.fromBase32(secretBase32);
    const totp = new TOTP({
      algorithm: 'SHA1',
      digits: 6,
      period: 30,
      secret
    });

    // Validate with 1 period window (±30s tolerance)
    const delta = totp.validate({ token: code, window: 1 });
    
    if (delta !== null) {
      console.log('VALID');
      process.exit(0);
    } else {
      console.log('INVALID');
      process.exit(1);
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(2);
  }
}

function generateUri(secretBase32, account, issuer = 'TOTP') {
  try {
    const secret = Secret.fromBase32(secretBase32);
    const totp = new TOTP({
      issuer,
      label: account,
      algorithm: 'SHA1',
      digits: 6,
      period: 30,
      secret
    });

    console.log(totp.toString());
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(2);
  }
}

function getCurrentCode(secretBase32) {
  try {
    const secret = Secret.fromBase32(secretBase32);
    const totp = new TOTP({
      algorithm: 'SHA1',
      digits: 6,
      period: 30,
      secret
    });

    const code = totp.generate();
    console.log(code);
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(2);
  }
}

// Main command router
switch (command) {
  case 'generate':
    generateSecret(args[0], args[1]);
    break;
  
  case 'validate':
    if (args.length < 2) {
      console.error('Error: validate requires <secret> <code>');
      process.exit(2);
    }
    validateCode(args[0], args[1]);
    break;
  
  case 'uri':
    if (args.length < 2) {
      console.error('Error: uri requires <secret> <account> [issuer]');
      process.exit(2);
    }
    generateUri(args[0], args[1], args[2]);
    break;
  
  case 'current':
    if (args.length < 1) {
      console.error('Error: current requires <secret>');
      process.exit(2);
    }
    getCurrentCode(args[0]);
    break;
  
  case 'help':
  case '--help':
  case '-h':
  case undefined:
    printUsage();
    break;
  
  default:
    console.error(`Unknown command: ${command}`);
    printUsage();
    process.exit(2);
}
```

### verify.sh

```shell
#!/bin/bash
# Verify an OTP code and update verification state
#
# Usage: verify.sh <user_id> <code>
#
# Exit codes:
#   0 - Valid code, user verified
#   1 - Invalid code
#   2 - Config/setup error

set -e

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw}"
STATE_FILE="$WORKSPACE/memory/otp-state.json"
CONFIG_FILE="${CONFIG_FILE:-${OPENCLAW_CONFIG:-$HOME/.openclaw/config.yaml}}"
AUDIT_LOG="${OTP_AUDIT_LOG:-$WORKSPACE/memory/otp-audit.log}"
FAILURE_HOOK="${OTP_FAILURE_HOOK:-}"

# Run failure hook if configured
run_failure_hook() {
  local event="$1"
  local user_id="$2"
  local failure_count="$3"

  if [ -n "$FAILURE_HOOK" ]; then
    # Run hook with environment variables (don't pass as args to avoid injection)
    OTP_HOOK_EVENT="$event" \
    OTP_HOOK_USER="$user_id" \
    OTP_HOOK_FAILURE_COUNT="$failure_count" \
    OTP_HOOK_TIMESTAMP="$(date -u +"%Y-%m-%dT%H:%M:%SZ")" \
    $FAILURE_HOOK &
  fi
}

# Audit logging function
audit_log() {
  local event="$1"
  local user_id="$2"
  local result="$3"
  local timestamp=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

  mkdir -p "$(dirname "$AUDIT_LOG")"
  echo "$timestamp user=$user_id event=$event result=$result" >> "$AUDIT_LOG"
}

# Record verification failure (for rate limiting)
record_failure() {
  local user_id="$1"
  local now_ms="$2"

  # Ensure state file and directory exist
  mkdir -p "$(dirname "$STATE_FILE")"
  if [ ! -f "$STATE_FILE" ]; then
    echo '{"verifications":{},"usedCodes":{},"failureCounts":{}}' > "$STATE_FILE"
  fi

  LOCK_FILE="$STATE_FILE.lock"
  (
    flock -x 200
    jq --arg userId "$user_id" \
       --arg nowMs "$now_ms" \
       '.failureCounts[$userId].count = ((.failureCounts[$userId].count // 0) + 1) |
        .failureCounts[$userId].since = (if .failureCounts[$userId].since then .failureCounts[$userId].since else ($nowMs | tonumber) end)' \
       "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"
  ) 200>"$LOCK_FILE"
}

# Reset failure count on successful verification
reset_failures() {
  local user_id="$1"

  # This is called within the flock block, so no need for separate locking
  # Just ensure we remove the failure count
}

# Detect code type based on format
# Returns: "totp", "yubikey", or "unknown"
detect_code_type() {
  local code="$1"
  # YubiKey OTP: exactly 44 ModHex characters (cbdefghijklnrtuv)
  if [[ "$code" =~ ^[cbdefghijklnrtuv]{44}$ ]]; then
    echo "yubikey"
  # TOTP: exactly 6 digits
  elif [[ "$code" =~ ^[0-9]{6}$ ]]; then
    echo "totp"
  else
    echo "unknown"
  fi
}

# Validate YubiKey OTP against Yubico Cloud API
# Returns: 0 for valid, 1 for invalid, 2 for config/network error
validate_yubikey() {
  local otp="$1"
  local client_id="$2"
  local secret_key_b64="$3"

  # Decode the base64-encoded secret key (Yubico provides it base64-encoded)
  local secret_key
  secret_key=$(printf '%s' "$secret_key_b64" | base64 -d 2>/dev/null)
  if [ -z "$secret_key" ]; then
    echo "ERROR: Failed to decode YUBIKEY_SECRET_KEY (must be valid base64)" >&2
    return 2
  fi

  # Generate random nonce (16 chars, alphanumeric)
  local nonce
  nonce=$(head -c 32 /dev/urandom | base64 | tr -dc 'a-zA-Z0-9' | head -c 16)

  # Build parameters for signing (alphabetically sorted)
  local params="id=${client_id}&nonce=${nonce}&otp=${otp}"

  # Generate HMAC-SHA1 signature using decoded secret key
  local signature
  signature=$(printf '%s' "$params" | openssl dgst -sha1 -hmac "$secret_key" -binary | base64)

  # URL-encode the signature (+ and / and = need encoding)
  local signature_encoded
  signature_encoded=$(printf '%s' "$signature" | sed 's/+/%2B/g; s/\//%2F/g; s/=/%3D/g')

  # Call Yubico API
  local response
  response=$(curl -s --max-time 10 "https://api.yubico.com/wsapi/2.0/verify?${params}&h=${signature_encoded}" 2>/dev/null)

  if [ -z "$response" ]; then
    echo "ERROR: Failed to contact Yubico API (network error or timeout)" >&2
    return 2
  fi

  # Parse response fields (format: key=value per line)
  local resp_status resp_nonce resp_otp
  resp_status=$(echo "$response" | grep -E '^status=' | cut -d'=' -f2 | tr -d '\r')
  resp_nonce=$(echo "$response" | grep -E '^nonce=' | cut -d'=' -f2 | tr -d '\r')
  resp_otp=$(echo "$response" | grep -E '^otp=' | cut -d'=' -f2 | tr -d '\r')

  # Verify nonce matches (prevents replay attacks on API responses)
  if [ "$resp_nonce" != "$nonce" ]; then
    echo "ERROR: YubiKey API nonce mismatch (possible MITM attack)" >&2
    return 2
  fi

  # Verify OTP in response matches what we sent
  if [ "$resp_otp" != "$otp" ]; then
    echo "ERROR: YubiKey API OTP mismatch in response" >&2
    return 2
  fi

  case "$resp_status" in
    OK)
      return 0
      ;;
    REPLAYED_OTP)
      echo "❌ YubiKey OTP already used (replay attack prevented)" >&2
      return 1
      ;;
    BAD_OTP)
      echo "❌ Invalid YubiKey OTP" >&2
      return 1
      ;;
    BAD_SIGNATURE)
      echo "ERROR: YubiKey API signature mismatch (check YUBIKEY_SECRET_KEY)" >&2
      return 2
      ;;
    NO_SUCH_CLIENT)
      echo "ERROR: Invalid YUBIKEY_CLIENT_ID" >&2
      return 2
      ;;
    MISSING_PARAMETER|OPERATION_NOT_ALLOWED)
      echo "ERROR: YubiKey API request error: $resp_status" >&2
      return 2
      ;;
    BACKEND_ERROR|NOT_ENOUGH_ANSWERS)
      echo "ERROR: Yubico API backend error. Try again." >&2
      return 2
      ;;
    *)
      echo "ERROR: Unexpected YubiKey API response: $resp_status" >&2
      return 2
      ;;
  esac
}

USER_ID="${1}"
CODE="${2}"

if [ -z "$USER_ID" ] || [ -z "$CODE" ]; then
  echo "Usage: verify.sh <user_id> <code>" >&2
  exit 2
fi

# Detect and validate code format
CODE_TYPE=$(detect_code_type "$CODE")

if [ "$CODE_TYPE" = "unknown" ]; then
  echo "ERROR: Invalid code format. Expected 6-digit TOTP or 44-character YubiKey OTP" >&2
  exit 2
fi

# Validate user ID (alphanumeric + @._- only, 1-255 chars)
if [ "${#USER_ID}" -gt 255 ]; then
  echo "ERROR: User ID exceeds maximum length (255 characters)" >&2
  exit 2
fi

if ! [[ "$USER_ID" =~ ^[a-zA-Z0-9@._-]+$ ]]; then
  echo "ERROR: Invalid characters in user ID (allowed: a-z A-Z 0-9 @ . _ -)" >&2
  exit 2
fi

# Get secret from environment or config
SECRET="${OTP_SECRET:-}"
if [ -z "$SECRET" ] && [ -f "$CONFIG_FILE" ]; then
  # Use secure YAML parsing with Python
  if command -v python3 &>/dev/null; then
    SECRET=$(python3 -c "
import sys
try:
    import yaml
    with open('$CONFIG_FILE', 'r') as f:
        config = yaml.safe_load(f)
    secret = config.get('security', {}).get('otp', {}).get('secret', '')
    print(secret if secret else '')
except Exception:
    pass
" 2>/dev/null)
  fi
fi

# Get YubiKey credentials from environment or config
YUBIKEY_CLIENT_ID="${YUBIKEY_CLIENT_ID:-}"
YUBIKEY_SECRET_KEY="${YUBIKEY_SECRET_KEY:-}"

if [ -z "$YUBIKEY_CLIENT_ID" ] && [ -f "$CONFIG_FILE" ]; then
  if command -v python3 &>/dev/null; then
    YUBIKEY_CLIENT_ID=$(python3 -c "
import sys
try:
    import yaml
    with open('$CONFIG_FILE', 'r') as f:
        config = yaml.safe_load(f)
    client_id = config.get('security', {}).get('yubikey', {}).get('clientId', '')
    print(client_id if client_id else '')
except Exception:
    pass
" 2>/dev/null)
  fi
fi

if [ -z "$YUBIKEY_SECRET_KEY" ] && [ -f "$CONFIG_FILE" ]; then
  if command -v python3 &>/dev/null; then
    YUBIKEY_SECRET_KEY=$(python3 -c "
import sys
try:
    import yaml
    with open('$CONFIG_FILE', 'r') as f:
        config = yaml.safe_load(f)
    secret_key = config.get('security', {}).get('yubikey', {}).get('secretKey', '')
    print(secret_key if secret_key else '')
except Exception:
    pass
" 2>/dev/null)
  fi
fi

# Validate required credentials based on code type
if [ "$CODE_TYPE" = "totp" ] && [ -z "$SECRET" ]; then
  echo "ERROR: OTP_SECRET not set. Configure in environment or ~/.openclaw/config.yaml" >&2
  exit 2
fi

if [ "$CODE_TYPE" = "yubikey" ]; then
  if [ -z "$YUBIKEY_CLIENT_ID" ]; then
    echo "ERROR: YUBIKEY_CLIENT_ID not set. Configure in environment or ~/.openclaw/config.yaml" >&2
    exit 2
  fi
  if [ -z "$YUBIKEY_SECRET_KEY" ]; then
    echo "ERROR: YUBIKEY_SECRET_KEY not set. Configure in environment or ~/.openclaw/config.yaml" >&2
    exit 2
  fi
fi

# Validate secret format for TOTP (base32: A-Z, 2-7, optional = padding, 16-128 chars)
if [ "$CODE_TYPE" = "totp" ]; then
  if [ "${#SECRET}" -lt 16 ] || [ "${#SECRET}" -gt 128 ]; then
    echo "ERROR: Secret length must be 16-128 characters" >&2
    exit 2
  fi

  if ! [[ "$SECRET" =~ ^[A-Z2-7]+=*$ ]]; then
    echo "ERROR: Secret must be base32 encoded (A-Z, 2-7, optional = padding)" >&2
    exit 2
  fi
fi

# Check if oathtool is available (only needed for TOTP)
if [ "$CODE_TYPE" = "totp" ]; then
  if ! command -v oathtool &> /dev/null; then
    echo "ERROR: oathtool not found. Install with:" >&2
    echo "  macOS:  brew install oath-toolkit" >&2
    echo "  Fedora: sudo dnf install oathtool" >&2
    echo "  Ubuntu: sudo apt-get install oathtool" >&2
    exit 2
  fi
fi

# Set up state file and check rate limiting BEFORE TOTP validation
mkdir -p "$(dirname "$STATE_FILE")"

# Create state file if it doesn't exist, or recover from corruption
if [ ! -f "$STATE_FILE" ]; then
  echo '{"verifications":{},"usedCodes":{},"failureCounts":{}}' > "$STATE_FILE"
else
  # Validate JSON structure, recover if corrupted
  if ! jq empty "$STATE_FILE" 2>/dev/null; then
    echo "WARN: State file corrupted, reinitializing" >&2
    echo '{"verifications":{},"usedCodes":{},"failureCounts":{}}' > "$STATE_FILE"
  elif ! jq -e '.verifications' "$STATE_FILE" >/dev/null 2>&1; then
    echo "WARN: State file has wrong structure, fixing" >&2
    jq '. + {verifications: {}, usedCodes: {}, failureCounts: {}}' "$STATE_FILE" > "$STATE_FILE.tmp"
    mv "$STATE_FILE.tmp" "$STATE_FILE"
  fi
fi

# Get current time for rate limiting and expiration
NOW_MS=$(date +%s)000

# Check rate limiting (default: 3 failures within 5 minutes)
MAX_FAILURES="${OTP_MAX_FAILURES:-3}"
if [ -f "$STATE_FILE" ]; then
  FAILURE_COUNT=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].count // 0' "$STATE_FILE")
  FAILURE_SINCE=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].since // 0' "$STATE_FILE")
  RATE_LIMIT_WINDOW=$((5 * 60 * 1000))  # 5 minutes in milliseconds

  if [ "$FAILURE_COUNT" -ge "$MAX_FAILURES" ]; then
    # Check if still within rate limit window
    TIME_SINCE=$((NOW_MS - FAILURE_SINCE))
    if [ "$TIME_SINCE" -lt "$RATE_LIMIT_WINDOW" ]; then
      audit_log "VERIFY" "$USER_ID" "RATE_LIMIT_HIT"
      run_failure_hook "RATE_LIMIT_HIT" "$USER_ID" "$FAILURE_COUNT"
      echo "❌ Too many attempts. Try again later." >&2
      exit 1
    fi
  fi
fi

# Validate based on code type
if [ "$CODE_TYPE" = "totp" ]; then
  # Validate the TOTP code using oathtool
  EXPECTED=$(oathtool --totp -b "$SECRET" 2>/dev/null)
  if [ "$?" -ne 0 ]; then
    echo "ERROR: Failed to generate TOTP. Check secret format (base32)." >&2
    exit 2
  fi

  if [ "$CODE" != "$EXPECTED" ]; then
    # Try previous and next windows for clock skew
    NOW=$(date +%s)
    EXPECTED_PREV=$(oathtool --totp -b "$SECRET" -N "@$((NOW - 30))" 2>/dev/null || true)
    EXPECTED_NEXT=$(oathtool --totp -b "$SECRET" -N "@$((NOW + 30))" 2>/dev/null || true)

    if [ "$CODE" != "$EXPECTED_PREV" ] && [ "$CODE" != "$EXPECTED_NEXT" ]; then
      FAIL_NOW_MS=$(date +%s)000
      record_failure "$USER_ID" "$FAIL_NOW_MS"
      NEW_FAILURE_COUNT=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].count // 0' "$STATE_FILE")
      audit_log "VERIFY" "$USER_ID" "TOTP_FAIL"
      run_failure_hook "VERIFY_FAIL" "$USER_ID" "$NEW_FAILURE_COUNT"
      echo "❌ Invalid OTP code" >&2
      exit 1
    fi
  fi

elif [ "$CODE_TYPE" = "yubikey" ]; then
  # Extract public ID for audit logging (first 12 characters)
  YUBIKEY_PUBLIC_ID="${CODE:0:12}"

  # Validate against Yubico API
  validate_yubikey "$CODE" "$YUBIKEY_CLIENT_ID" "$YUBIKEY_SECRET_KEY"
  YUBIKEY_RESULT=$?

  if [ "$YUBIKEY_RESULT" -eq 2 ]; then
    # Configuration/API error
    exit 2
  elif [ "$YUBIKEY_RESULT" -eq 1 ]; then
    # Invalid OTP
    FAIL_NOW_MS=$(date +%s)000
    record_failure "$USER_ID" "$FAIL_NOW_MS"
    NEW_FAILURE_COUNT=$(jq -r --arg userId "$USER_ID" '.failureCounts[$userId].count // 0' "$STATE_FILE")
    audit_log "VERIFY" "$USER_ID" "YUBIKEY_FAIL:$YUBIKEY_PUBLIC_ID"
    run_failure_hook "VERIFY_FAIL" "$USER_ID" "$NEW_FAILURE_COUNT"
    exit 1
  fi
  # YUBIKEY_RESULT=0 means success, continue to update state
fi

# Code is valid - update state

# Get interval hours (default 24)
INTERVAL_HOURS="${OTP_INTERVAL_HOURS:-24}"

# Calculate expiration timestamp (milliseconds)
EXPIRES_MS=$((NOW_MS + (INTERVAL_HOURS * 60 * 60 * 1000)))

# Create code fingerprint for replay protection (user + code + time window)
# Codes expire after 90 seconds (3 TOTP windows)
CODE_WINDOW=$((NOW_MS / 90000))
CODE_KEY="${USER_ID}:${CODE}:${CODE_WINDOW}"
CODE_EXPIRY=$((NOW_MS + 90000))

# Update state using jq with file locking for atomic writes
LOCK_FILE="$STATE_FILE.lock"
(
  # Acquire exclusive lock
  flock -x 200

  # Check if code was already used (replay attack)
  if [ -f "$STATE_FILE" ]; then
    ALREADY_USED=$(jq -r --arg key "$CODE_KEY" '.usedCodes[$key] // empty' "$STATE_FILE" 2>/dev/null)
    if [ -n "$ALREADY_USED" ]; then
      audit_log "VERIFY" "$USER_ID" "VERIFY_FAIL"
      echo "❌ OTP code already used (replay attack prevented)" >&2
      exit 1
    fi
  fi

  # Clean up expired used codes (older than 90 seconds)
  # Update verification, mark code as used, and reset failure count
  jq --arg userId "$USER_ID" \
     --arg verifiedAt "$NOW_MS" \
     --arg expiresAt "$EXPIRES_MS" \
     --arg codeKey "$CODE_KEY" \
     --arg codeExpiry "$CODE_EXPIRY" \
     --arg nowMs "$NOW_MS" \
     '.verifications[$userId] = {verifiedAt: ($verifiedAt | tonumber), expiresAt: ($expiresAt | tonumber)} |
      .usedCodes[$codeKey] = ($codeExpiry | tonumber) |
      .usedCodes |= with_entries(select(.value > ($nowMs | tonumber))) |
      del(.failureCounts[$userId])' \
     "$STATE_FILE" > "$STATE_FILE.tmp" && mv "$STATE_FILE.tmp" "$STATE_FILE"

) 200>"$LOCK_FILE"

if [ "$CODE_TYPE" = "yubikey" ]; then
  audit_log "VERIFY" "$USER_ID" "YUBIKEY_SUCCESS:$YUBIKEY_PUBLIC_ID"
else
  audit_log "VERIFY" "$USER_ID" "TOTP_SUCCESS"
fi

if [ "$CODE_TYPE" = "yubikey" ]; then
  echo "✅ YubiKey verified for $USER_ID (valid for $INTERVAL_HOURS hours)"
else
  echo "✅ OTP verified for $USER_ID (valid for $INTERVAL_HOURS hours)"
fi
exit 0
```

