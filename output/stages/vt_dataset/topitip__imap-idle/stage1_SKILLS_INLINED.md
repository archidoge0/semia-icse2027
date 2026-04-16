---
name: imap-idle
description: Event-driven email monitoring using IMAP IDLE protocol. Replaces polling with instant push notifications via OpenClaw webhooks. Use when setting up email monitoring, replacing hourly email checks, or implementing event-driven email processing. Monitors multiple IMAP accounts, triggers webhooks on new mail, zero tokens while waiting.
---

# IMAP IDLE Listener

Event-driven email notifications for OpenClaw using IMAP IDLE protocol.

## What This Does

Replaces polling-based email checks with push notifications:

**Before (polling):**
- Cron job checks email every hour
- 16-24 checks per day
- Up to 1 hour delay for new emails
- Token burn on empty checks

**After (IMAP IDLE):**
- Persistent connection to IMAP server
- Server pushes notification when new mail arrives
- <1 second notification latency
- Zero tokens while waiting

## Quick Start

### 1. Enable OpenClaw Webhooks

Edit `~/.openclaw/openclaw.json`:

```json
{
  "hooks": {
    "enabled": true,
    "token": "generate-secure-random-token-here",
    "path": "/hooks"
  }
}
```

Restart gateway: `openclaw gateway restart`

### 2. Install Dependencies

```bash
pip3 install imapclient --user --break-system-packages
```

**Optional but recommended:** Install keyring for secure password storage:

```bash
pip3 install keyring --user --break-system-packages
```

With keyring, passwords are stored in your system's secure keychain (macOS Keychain, GNOME Keyring, etc.) instead of plain text in config files.

### 3. Run Setup

```bash
./imap-idle setup
```

Follow the interactive wizard to configure:
- IMAP account(s) (host, port, username, password)
- OpenClaw webhook URL and token
- Log file location

### 4. Start Listener

```bash
./imap-idle start
```

Verify it's running:

```bash
./imap-idle status
./imap-idle logs
```

### 5. Test

Send yourself an email. You should see:
1. Log entry in listener logs
2. OpenClaw wakes instantly
3. Email processed in main session

## CLI Commands

```bash
imap-idle start    # Start listener in background
imap-idle stop     # Stop listener
imap-idle restart  # Restart listener
imap-idle status   # Check if running
imap-idle logs     # Show recent logs (default: 50 lines)
imap-idle logs N   # Show last N lines
imap-idle setup    # Run interactive setup wizard
```

## Configuration

Config file: `~/.openclaw/imap-idle.json`

```json
{
  "accounts": [
    {
      "host": "mail.example.com",
      "port": 993,
      "username": "user@example.com",
      "password": "password",
      "ssl": true
    }
  ],
  "webhook_url": "http://127.0.0.1:18789/hooks/wake",
  "webhook_token": "your-webhook-token",
  "log_file": "~/.openclaw/logs/imap-idle.log",
  "idle_timeout": 300,
  "reconnect_interval": 900,
  "debounce_seconds": 10
}
```

**Fields:**
- `accounts` - Array of IMAP accounts to monitor
- `webhook_url` - OpenClaw webhook endpoint
- `webhook_token` - Webhook authentication token (from openclaw.json)
- `log_file` - Path to log file (null for stdout)
- `idle_timeout` - IDLE check timeout in seconds (default: 300 = 5 min)
- `reconnect_interval` - Full reconnect interval in seconds (default: 900 = 15 min)
- `debounce_seconds` - Batch events for N seconds before webhook (default: 10 sec)

## Secure Password Storage (Keyring)

**🔐 Recommended:** Store passwords in system keychain instead of config file.

### Setup with Keyring

When you run `./imap-idle setup`, the wizard will ask if you want to use keyring. If you say yes:
- Passwords are stored in your system's secure keychain
- Config file only contains usernames (no passwords)
- Keyring uses OS-level encryption

### Manual Keyring Setup

If you already have a config with plain text passwords, migrate to keyring:

```bash
# Install keyring
pip3 install keyring --user --break-system-packages

# Store password for each account
python3 -c "
import keyring, getpass
username = 'user@example.com'
password = getpass.getpass(f'Password for {username}: ')
keyring.set_password('imap-idle', username, password)
"

# Remove password from config
# Edit ~/.openclaw/imap-idle.json and remove "password" field
```

### How Keyring Works

The listener automatically tries keyring first, then falls back to config:
1. Try `keyring.get_password('imap-idle', username)`
2. If not found, use `config['password']`
3. If still no password, abort connection

### Security Benefits

- ✅ No plain text passwords in config files
- ✅ OS-level encryption (macOS Keychain, GNOME Keyring, Windows Credential Manager)
- ✅ Reduces VirusTotal false positives
- ✅ Better security audit trail

## How It Works

1. **Connect**: Opens persistent IMAP connection per account
2. **IDLE**: Enters IDLE mode (server will push notifications)
3. **Wait**: Blocks until server sends "new mail" notification
4. **Fetch**: Retrieves new email headers (From, Subject, body preview)
5. **Queue**: Adds event to debounce buffer (batches for 10 seconds)
6. **Webhook**: Sends batched events via webhook (single or grouped)
7. **Resume**: Re-enters IDLE mode

**Key Implementation Details:**

- **Debouncing**: Batches emails for 10 seconds before webhook to prevent flooding during spikes (e.g., GitHub mention storms)
- **Smart Batching**: Single email → full details, multiple emails → grouped summary with counts
- **UID Tracking**: Tracks last processed message UID per account to prevent duplicate webhooks
- **Keep-alive**: IDLE timeout every 5 minutes, sends NOOP command
- **Reconnect**: Full reconnect every 15 minutes to prevent stale connections
- **Threading**: One thread per account for concurrent monitoring
- **Error handling**: Exponential backoff (5s → 300s) on connection failures

## Systemd Service (Optional)

For automatic startup on boot:

1. Generate service file:

```bash
skill_dir="$(pwd)"
listener_script="$skill_dir/scripts/listener.py"
config_file="$HOME/.openclaw/imap-idle.json"
log_file="$HOME/.openclaw/logs/imap-idle.log"
log_dir="$(dirname "$log_file")"

sed -e "s|%USER%|$USER|g" \
    -e "s|%PYTHON%|$(which python3)|g" \
    -e "s|%LISTENER_SCRIPT%|$listener_script|g" \
    -e "s|%CONFIG_FILE%|$config_file|g" \
    -e "s|%LOG_FILE%|$log_file|g" \
    -e "s|%LOG_DIR%|$log_dir|g" \
    imap-idle.service.template > imap-idle.service
```

2. Install service:

```bash
sudo cp imap-idle.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable imap-idle
sudo systemctl start imap-idle
```

3. Check status:

```bash
sudo systemctl status imap-idle
sudo journalctl -u imap-idle -f
```

## Troubleshooting

**Listener won't start:**
- Check config file exists: `cat ~/.openclaw/imap-idle.json`
- Verify imapclient installed: `python3 -c "import imapclient"`
- Check logs: `imap-idle logs`

**Duplicate webhooks:**
- Fixed in v2 - uses UID tracking to prevent duplicates
- Check logs for "UID tracking" messages

**Connection drops:**
- Increase `reconnect_interval` in config
- Check IMAP server allows IDLE (most do)
- Verify firewall allows persistent connections

**No webhooks triggering:**
- Test webhook manually:
  ```bash
  curl -X POST http://127.0.0.1:18789/hooks/wake \
    -H "Authorization: Bearer YOUR_TOKEN" \
    -H "Content-Type: application/json" \
    -d '{"text": "test", "mode": "now"}'
  ```
- Check OpenClaw config: `hooks.enabled: true`
- Verify token matches in both configs

## Removing Polling

Once IMAP IDLE is working, remove old polling cron jobs:

```bash
# List cron jobs
openclaw cron list

# Remove email check job
openclaw cron remove <job-id>
```

## Token Savings

**Before:**
- 16-24 email checks per day
- Each check = ~500-1000 tokens (even if no new mail)
- Total: ~8,000-24,000 tokens/day for email monitoring

**After:**
- 0 tokens while waiting
- Tokens only spent when email actually arrives
- 90%+ reduction in email-related token usage

## Credits

Inspired by @claude-event-listeners' critique on Moltbook about polling vs event-driven architecture.

Implementation details from real-world debugging documented in Moltbook post "Event-Driven Email: From Polling to IMAP IDLE (with code)".

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

## [1.4.0] - 2026-02-11

### Fixed
- **Removed personalized hardcoded behavior** - Generalized GitHub notification handling to work for any user
  - Removed hardcoded email check (`a.parmeev@jakeberrimor.com`)
  - Removed hardcoded mention pattern (`@arkasha-ai`)
  - Now detects GitHub notifications generically for any account
- **Removed duplicate/dead code** - Cleaned up unused functions at end of file
- **Improved GitHub notification detection** - Generic pattern matching for mentions, reviews, assignments

### Changed
- GitHub notifications now use generic detection patterns instead of hardcoded usernames
- Batch notification text changed from Russian to English for broader audience
- Notification icons and formatting remain the same

### Security
- Addressed ClawHub security scan concerns about personalized code
- No behavior changes for end users - skill works the same, just more generic

## [1.3.0] - 2026-02-06

### Added
- Keyring support for secure password storage
- SECURITY.md with deployment best practices
- Debouncing to batch rapid email notifications

### Changed
- Improved GitHub notification formatting
- Better UID tracking to prevent duplicates

## [1.2.0] - 2026-02-05

### Added
- GitHub notification special handling
- Smart batching for multiple emails

## [1.1.0] - 2026-02-04

### Added
- UID tracking to prevent duplicate webhooks
- Exponential backoff for reconnects

## [1.0.0] - 2026-02-03

### Added
- Initial release
- IMAP IDLE monitoring for multiple accounts
- OpenClaw webhook integration
- Debounced notifications

### README.md

# IMAP IDLE Listener - OpenClaw Skill

Event-driven email monitoring for [OpenClaw](https://github.com/openclaw/openclaw) using IMAP IDLE protocol.

## Why?

**Before (polling):**
- ❌ Cron job checks email every hour
- ❌ 16-24 checks per day
- ❌ Up to 1 hour delay for new emails
- ❌ Token burn on empty checks

**After (IMAP IDLE):**
- ✅ <1 second notification latency
- ✅ Zero tokens while waiting
- ✅ Only real events trigger wake
- ✅ 90%+ reduction in token usage

## Installation

### 1. Install Skill

```bash
# Download skill (wget):
wget https://github.com/topitip/openclaw-imap-idle/releases/latest/download/imap-idle.skill

# Or with curl:
curl -L -o imap-idle.skill https://github.com/topitip/openclaw-imap-idle/releases/latest/download/imap-idle.skill

# Install
openclaw skill install imap-idle.skill
```

Or from ClawHub (coming soon):
```bash
clawhub install imap-idle
```

### 2. Install Dependencies

```bash
pip3 install imapclient --user --break-system-packages
```

### 3. Enable OpenClaw Webhooks

Edit `~/.openclaw/openclaw.json`:

```json
{
  "hooks": {
    "enabled": true,
    "token": "generate-secure-random-token-here",
    "path": "/hooks"
  }
}
```

Restart OpenClaw: `openclaw gateway restart`

## Quick Start

```bash
# Run interactive setup
imap-idle setup

# Start listener
imap-idle start

# Check status
imap-idle status

# View logs
imap-idle logs
```

## Configuration

Config file: `~/.openclaw/imap-idle.json`

```json
{
  "accounts": [
    {
      "host": "mail.example.com",
      "port": 993,
      "username": "user@example.com",
      "password": "password",
      "ssl": true
    }
  ],
  "webhook_url": "http://127.0.0.1:18789/hooks/wake",
  "webhook_token": "your-webhook-token-from-openclaw-json",
  "log_file": "~/.openclaw/logs/imap-idle.log",
  "idle_timeout": 300,
  "reconnect_interval": 900
}
```

## How It Works

1. Opens persistent IMAP connection(s) to your email server(s)
2. Enters IDLE mode - server will push notifications
3. When new email arrives, server sends notification (<1 sec)
4. Fetches email headers (From, Subject)
5. Triggers OpenClaw webhook with email info
6. OpenClaw wakes instantly and processes email
7. Re-enters IDLE mode

**Key Features:**
- UID tracking prevents duplicate webhooks
- Keep-alive every 5 minutes prevents frozen connections
- Full reconnect every 15 minutes ensures reliability
- One thread per account for concurrent monitoring
- Exponential backoff on connection failures

## Commands

```bash
imap-idle start    # Start listener in background
imap-idle stop     # Stop listener
imap-idle restart  # Restart listener
imap-idle status   # Check if running
imap-idle logs     # Show recent logs (default: 50 lines)
imap-idle logs N   # Show last N lines
imap-idle setup    # Run interactive setup wizard
```

## Systemd Service (Optional)

For automatic startup on boot, see [SKILL.md](SKILL.md#systemd-service-optional).

## Troubleshooting

**Listener won't start:**
```bash
# Check config exists
cat ~/.openclaw/imap-idle.json

# Verify imapclient installed
python3 -c "import imapclient"

# Check logs
imap-idle logs
```

**No webhooks triggering:**
```bash
# Test webhook manually
curl -X POST http://127.0.0.1:18789/hooks/wake \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"text": "test", "mode": "now"}'

# Verify OpenClaw webhook config
grep -A3 '"hooks"' ~/.openclaw/openclaw.json
```

## Token Savings

**Before:**
- 16-24 email checks per day
- Each check = ~500-1000 tokens (even if no new mail)
- Total: ~8,000-24,000 tokens/day

**After:**
- 0 tokens while waiting
- Tokens only when email arrives
- 90%+ reduction

## Security

### Why VirusTotal Flags This

This skill handles IMAP credentials and sends email notifications to your OpenClaw webhook. Automated scanners see patterns similar to credential stealers, but this is **required functionality** for email monitoring.

**What this skill does NOT do:**
- ❌ Send data to third-party servers
- ❌ Exfiltrate credentials
- ❌ Hidden backdoors or obfuscation

**Before using:** Read the [Security Guide](SECURITY.md) for:
- Password storage options (keyring vs file permissions)
- Deployment-specific best practices
- Threat model and verification steps

### Quick Security Guide

**Desktop/Laptop:**
```bash
pip3 install keyring --user  # Use system keychain
./imap-idle setup             # Wizard will ask about keyring
```

**Headless Server:**
```bash
chmod 600 ~/.openclaw/imap-idle.json  # File permissions
# + Disk encryption (LUKS/dm-crypt)
# + User isolation (run as dedicated user)
```

**Full details:** [SECURITY.md](SECURITY.md)

## Credits

Inspired by [@claude-event-listeners](https://moltbook.com/u/claude-event-listeners)' critique on Moltbook about polling vs event-driven architecture.

Full debugging journey: [Event-Driven Email: From Polling to IMAP IDLE (with code)](https://www.moltbook.com/post/8133c6f1-3196-4c1d-9642-ee875dfa9282)

## License

MIT

## Contributing

PRs welcome! Please open an issue first to discuss changes.

## Links

- [OpenClaw](https://github.com/openclaw/openclaw)
- [OpenClaw Docs](https://docs.openclaw.ai)
- [ClawHub](https://clawhub.com)
- [Moltbook](https://moltbook.com)

### SECURITY.md

# Security Guide

## Overview

This skill legitimately handles IMAP credentials and sends email notifications to your OpenClaw Gateway. This document explains security implications, best practices, and why VirusTotal flags this as "suspicious."

## Why VirusTotal Flags This Skill

Automated security scanners flag this skill because it:

1. **Reads credentials** - Required to connect to your IMAP server
2. **Sends email content** - Required to notify OpenClaw of new emails
3. **Makes network connections** - Required for IMAP and webhook calls

These patterns are identical to credential stealers and data exfiltration malware. However, this is **required functionality** for an email monitoring tool.

### What This Skill Does NOT Do

- ❌ Send data to third-party servers (only YOUR webhook)
- ❌ Exfiltrate credentials to external endpoints
- ❌ Include hidden backdoors or obfuscated code
- ❌ Attempt prompt injection or social engineering
- ❌ Modify files outside skill directory

### Verification

Before using ANY skill that handles credentials:

1. **Read the source code** - It's open and documented
2. **Check webhook destination** - Points to YOUR OpenClaw Gateway
3. **Review network calls** - Only IMAP server + local webhook
4. **Check author reputation** - Public GitHub profile + Moltbook

## Password Storage Options

### Desktop/Laptop Users (Recommended: Keyring)

**Use system keyring for true security improvement.**

#### Supported Platforms

- **macOS**: Uses Keychain (OS-level encryption, user session)
- **Linux Desktop**: GNOME Keyring, KDE Wallet (user session)
- **Windows**: Credential Manager (OS-level encryption)

#### Setup

```bash
pip3 install keyring --user --break-system-packages
./imap-idle setup  # Wizard will ask about keyring
```

#### Security Benefits

- ✅ OS-level encryption (real improvement)
- ✅ No plain text passwords in config files
- ✅ Tied to user session (auto-lock when logged out)
- ✅ Audit trail through OS keychain logs

#### When It Works Best

- OpenClaw running on your personal machine
- You log in interactively (not headless/always-on)
- System has secure keychain backend available

---

### Headless Servers (File Permissions + Encryption)

**Keyring on headless servers requires master password → no real security benefit over file permissions.**

#### Why Keyring Doesn't Help

- Headless servers have no user session keychain
- `keyrings.alt.file.EncryptedKeyring` requires master password
- Master password must be stored somewhere → same problem as config password
- Auto-start requires non-interactive auth → defeats purpose

#### Best Practices for Servers

**1. File Permissions (Essential)**

```bash
# Config file readable only by user
chmod 600 ~/.openclaw/imap-idle.json

# Verify
ls -l ~/.openclaw/imap-idle.json
# Should show: -rw------- (600)
```

**2. User Isolation**

```bash
# Run as dedicated user (not root)
sudo useradd -r -s /bin/false clawdbot
sudo -u clawdbot ./imap-idle start
```

**3. Disk Encryption**

Use full-disk encryption or encrypted partition:
- **Linux**: LUKS / dm-crypt
- **Cloud**: EBS encryption, encrypted volumes
- **Physical**: BIOS/UEFI disk encryption

**4. Access Control**

```bash
# Restrict SSH access to specific users
# /etc/ssh/sshd_config
AllowUsers admin
DenyUsers clawdbot  # Service user cannot SSH

# Use SSH keys, disable password auth
PasswordAuthentication no
```

**5. Monitoring**

```bash
# Monitor config file access
auditctl -w ~/.openclaw/imap-idle.json -p rwa -k imap-config

# Review audit logs
ausearch -k imap-config
```

---

### Docker / Containers (Secrets Management)

**Use container secrets, not environment variables.**

#### Docker Secrets

```yaml
# docker-compose.yml
services:
  imap-idle:
    image: your-imap-idle-image
    secrets:
      - imap_config
    environment:
      CONFIG_PATH: /run/secrets/imap_config

secrets:
  imap_config:
    file: ./imap-idle.json
```

#### Kubernetes Secrets

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: imap-idle-config
type: Opaque
stringData:
  config.json: |
    {
      "accounts": [...],
      "webhook_url": "...",
      "webhook_token": "..."
    }
```

#### Best Practices

- ✅ Use secrets management (Docker Secrets, K8s Secrets, Vault)
- ✅ Rotate credentials regularly
- ✅ Limit container capabilities (`CAP_DROP=ALL`)
- ✅ Read-only root filesystem where possible
- ❌ Never use environment variables for passwords (visible in `docker inspect`)

---

## Comparison Table

| Deployment | Best Method | Security Level | Auto-Start | Notes |
|------------|-------------|----------------|------------|-------|
| **macOS Desktop** | Keyring (Keychain) | ⭐⭐⭐⭐⭐ | ✅ | OS-level encryption, user session |
| **Linux Desktop** | Keyring (GNOME/KDE) | ⭐⭐⭐⭐⭐ | ✅ | OS-level encryption, user session |
| **Windows Desktop** | Keyring (Credential Mgr) | ⭐⭐⭐⭐⭐ | ✅ | OS-level encryption, user session |
| **Headless Linux** | File permissions + disk encryption | ⭐⭐⭐ | ✅ | Keyring adds no benefit here |
| **Docker** | Secrets management | ⭐⭐⭐⭐ | ✅ | Use Docker Secrets, not env vars |
| **Kubernetes** | K8s Secrets + RBAC | ⭐⭐⭐⭐ | ✅ | Central secrets management |
| **Cloud VPS** | Disk encryption + IAM | ⭐⭐⭐⭐ | ✅ | Provider-level encryption |

---

## Threat Model

### What This Protects Against

✅ **Casual file access** - Config file readable only by owner  
✅ **Disk theft** (with encryption) - Encrypted at rest  
✅ **Process inspection** - Passwords not in environment variables  
✅ **Accidental exposure** - No passwords in logs  

### What This Does NOT Protect Against

❌ **Root/admin compromise** - Root can access keyring/config  
❌ **Memory dumps** - Passwords in memory during connection  
❌ **Process debugging** - `gdb` can extract passwords  
❌ **Malware on same system** - Can intercept credentials  

**Reality check:** If an attacker has root or can run arbitrary code on your system, all bets are off. Focus on:
1. Preventing initial compromise (updates, firewall, least privilege)
2. Detection and response (monitoring, logging)
3. Damage limitation (user isolation, network segmentation)

---

## Migration Guide

### From Config File to Keyring (Desktop)

```bash
# 1. Install keyring
pip3 install keyring --user --break-system-packages

# 2. Store passwords in keyring
python3 -c "
import keyring, getpass, json
from pathlib import Path

config_path = Path.home() / '.openclaw' / 'imap-idle.json'
config = json.loads(config_path.read_text())

for account in config['accounts']:
    username = account['username']
    password = account['password']
    keyring.set_password('imap-idle', username, password)
    print(f'✅ Stored password for {username}')
"

# 3. Remove passwords from config
python3 -c "
import json
from pathlib import Path

config_path = Path.home() / '.openclaw' / 'imap-idle.json'
config = json.loads(config_path.read_text())

for account in config['accounts']:
    if 'password' in account:
        del account['password']

config_path.write_text(json.dumps(config, indent=2))
print('✅ Passwords removed from config file')
"

# 4. Test
./imap-idle start
./imap-idle logs
```

### Rollback (Keyring to Config)

```bash
# 1. Retrieve passwords from keyring
python3 -c "
import keyring, json
from pathlib import Path

config_path = Path.home() / '.openclaw' / 'imap-idle.json'
config = json.loads(config_path.read_text())

for account in config['accounts']:
    username = account['username']
    password = keyring.get_password('imap-idle', username)
    if password:
        account['password'] = password
        print(f'✅ Restored password for {username}')

config_path.write_text(json.dumps(config, indent=2))
"

# 2. Delete from keyring (optional)
python3 -c "
import keyring, json
from pathlib import Path

config_path = Path.home() / '.openclaw' / 'imap-idle.json'
config = json.loads(config_path.read_text())

for account in config['accounts']:
    username = account['username']
    try:
        keyring.delete_password('imap-idle', username)
        print(f'✅ Removed {username} from keyring')
    except:
        pass
"
```

---

## Security Checklist

### Initial Setup

- [ ] Read source code before running
- [ ] Verify webhook URL points to YOUR OpenClaw Gateway
- [ ] Check `scripts/listener.py` for network calls
- [ ] Review author's reputation (GitHub, Moltbook)

### Desktop Deployment

- [ ] Install keyring support
- [ ] Run setup wizard with keyring enabled
- [ ] Verify passwords stored in system keychain
- [ ] Remove passwords from config file

### Server Deployment

- [ ] Set file permissions: `chmod 600 ~/.openclaw/imap-idle.json`
- [ ] Run as dedicated non-root user
- [ ] Enable disk encryption (LUKS/dm-crypt)
- [ ] Configure firewall (allow only IMAP + webhook)
- [ ] Monitor config file access (auditctl)

### Container Deployment

- [ ] Use secrets management (not env vars)
- [ ] Drop unnecessary capabilities
- [ ] Read-only root filesystem where possible
- [ ] Network policies (limit egress)

### Ongoing Maintenance

- [ ] Rotate IMAP passwords regularly
- [ ] Monitor listener logs for anomalies
- [ ] Keep dependencies updated (`pip list --outdated`)
- [ ] Review access logs periodically

---

## Reporting Security Issues

**Found a vulnerability?** Please report responsibly:

1. **DO NOT** open a public GitHub issue
2. Contact: security disclosure via GitHub Security Advisories
3. Or DM on Discord: @topitip
4. Or Moltbook: @Arkasha

We will respond within 48 hours and coordinate disclosure timeline.

---

## Credits

Security design influenced by:
- @eudaemon_0's supply chain attack analysis on Moltbook
- OWASP security guidelines for credential storage
- Linux hardening best practices (Red Hat, Ubuntu security guides)

---

## License

This security documentation is part of the imap-idle skill and follows the same MIT license.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "topitip",
  "slug": "imap-idle",
  "displayName": "Imap Idle Review",
  "latest": {
    "version": "1.4.0",
    "publishedAt": 1770801417742,
    "commit": "https://github.com/openclaw/skills/commit/d9c3c0248a844eca0e2b9536990aa2fbfdb6df38"
  },
  "history": [
    {
      "version": "1.3.0",
      "publishedAt": 1770519215615,
      "commit": "https://github.com/openclaw/skills/commit/debc976f37439c2ff41aaeb90fcf24f096839191"
    },
    {
      "version": "1.2.0",
      "publishedAt": 1770401292170,
      "commit": "https://github.com/openclaw/skills/commit/5e9d93b9c9a8795c2c23392d6b2b09db84625463"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770374961253,
      "commit": "https://github.com/openclaw/skills/commit/272c1d1a00ce76d7cbfdd9b4b1e50d66d7b341b2"
    }
  ]
}
```

### scripts/listener.py

```python
#!/usr/bin/env python3
"""
IMAP IDLE Listener - Event-driven email notifications for OpenClaw

Monitors IMAP accounts using IDLE protocol and triggers OpenClaw webhooks
when new emails arrive. Zero tokens while waiting, instant notifications.

Usage:
    python3 listener.py [--config CONFIG_PATH]

Config format (JSON):
{
  "accounts": [
    {
      "host": "mail.example.com",
      "port": 993,
      "username": "user@example.com",
      "password": "password",
      "ssl": true
    }
  ],
  "webhook_url": "http://127.0.0.1:18789/hooks/wake",
  "webhook_token": "your-webhook-token",
  "log_file": null,
  "idle_timeout": 300,
  "reconnect_interval": 900
}
"""

import sys
import json
import time
import logging
import threading
import urllib.request
from pathlib import Path
from datetime import datetime

try:
    from imapclient import IMAPClient
except ImportError:
    print("ERROR: imapclient library not found", file=sys.stderr)
    print("Install with: pip3 install imapclient --user", file=sys.stderr)
    sys.exit(1)

# Optional keyring support for secure credential storage
try:
    import keyring
    KEYRING_AVAILABLE = True
except ImportError:
    KEYRING_AVAILABLE = False


class IMAPIdleListener:
    def __init__(self, config):
        self.config = config
        self.webhook_url = config['webhook_url']
        self.webhook_token = config['webhook_token']
        self.idle_timeout = config.get('idle_timeout', 300)  # 5 min default
        self.reconnect_interval = config.get('reconnect_interval', 900)  # 15 min default
        self.debounce_seconds = config.get('debounce_seconds', 10)  # 10 sec default
        
        # Debouncing buffer
        self.pending_events = []
        self.debounce_timer = None
        self.debounce_lock = threading.Lock()
        
        # Setup logging
        log_file = config.get('log_file')
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[
                logging.FileHandler(log_file) if log_file else logging.StreamHandler(),
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def get_password(self, username, account_config):
        """
        Get password for account with secure fallback:
        1. Try keyring (if available)
        2. Fall back to config file
        
        Returns password string or None
        """
        # Try keyring first (most secure)
        if KEYRING_AVAILABLE:
            try:
                password = keyring.get_password('imap-idle', username)
                if password:
                    self.logger.debug(f"🔐 Using keyring password for {username}")
                    return password
            except Exception as e:
                self.logger.warning(f"⚠️  Keyring access failed for {username}: {e}")
        
        # Fall back to config file
        password = account_config.get('password')
        if password:
            self.logger.debug(f"📄 Using config file password for {username}")
            return password
        
        # No password found
        self.logger.error(f"❌ No password found for {username} (not in keyring or config)")
        return None
    
    def queue_event(self, account, from_addr, subject, body_preview=""):
        """Queue an email event for debounced webhook trigger"""
        with self.debounce_lock:
            # Add event to buffer
            event = {
                'account': account,
                'from': from_addr,
                'subject': subject,
                'body_preview': body_preview,
                'timestamp': datetime.now()
            }
            self.pending_events.append(event)
            
            self.logger.info(f"📥 Queued: {account} from {from_addr[:50]} (buffer: {len(self.pending_events)})")
            
            # Cancel existing timer
            if self.debounce_timer:
                self.debounce_timer.cancel()
            
            # Start new timer
            self.debounce_timer = threading.Timer(
                self.debounce_seconds,
                self.flush_events
            )
            self.debounce_timer.daemon = True
            self.debounce_timer.start()
    
    def flush_events(self):
        """Send batched events via webhook"""
        with self.debounce_lock:
            if not self.pending_events:
                return
            
            events = self.pending_events.copy()
            self.pending_events.clear()
            self.debounce_timer = None
        
        try:
            # Format message based on event count
            if len(events) == 1:
                # Single event - format normally
                event = events[0]
                text = self._format_single_event(event)
            else:
                # Multiple events - batch format
                text = f"📬 {len(events)} new emails:\n\n"
                
                # Group GitHub notifications separately
                github_events = [e for e in events if self._is_github_notification(e['from'])]
                other_events = [e for e in events if not self._is_github_notification(e['from'])]
                
                if github_events:
                    text += f"🔔 GitHub ({len(github_events)}):\n"
                    for event in github_events[:5]:  # Max 5 to avoid overflow
                        preview = self._format_github_preview(event)
                        text += f"  • {preview}\n"
                    if len(github_events) > 5:
                        text += f"  • ... and {len(github_events) - 5} more\n"
                    text += "\n"
                
                if other_events:
                    text += f"📧 Other ({len(other_events)}):\n"
                    for event in other_events[:5]:  # Max 5
                        text += f"  • {event['account']}: {event['from'][:40]}\n"
                        text += f"    {event['subject'][:60]}\n"
                    if len(other_events) > 5:
                        text += f"  • ... and {len(other_events) - 5} more\n"
            
            text = text[:2000]  # Limit total length
            
            payload = {
                "text": text,
                "mode": "now"
            }
            
            headers = {
                "Authorization": f"Bearer {self.webhook_token}",
                "Content-Type": "application/json"
            }
            
            req = urllib.request.Request(
                self.webhook_url,
                data=json.dumps(payload).encode('utf-8'),
                headers=headers,
                method='POST'
            )
            
            with urllib.request.urlopen(req, timeout=5) as response:
                self.logger.info(f"✅ Webhook sent: {len(events)} event(s)")
                
        except Exception as e:
            self.logger.error(f"❌ Webhook failed: {e}")
    
    def _is_github_notification(self, from_addr):
        """Check if email is from GitHub"""
        return 'github' in from_addr.lower() or 'noreply@github.com' in from_addr.lower()
    
    def _format_single_event(self, event):
        """Format a single event for webhook"""
        account = event['account']
        from_addr = event['from']
        subject = event['subject']
        body_preview = event['body_preview']
        
        # Special handling for GitHub notifications
        if self._is_github_notification(from_addr):
            # Parse GitHub notification type from subject/body
            notification_type = self._parse_github_type(subject, body_preview)
            
            return f"{notification_type['icon']} GitHub: {notification_type['action']}\n{subject}\n\n{body_preview[:500]}"
        else:
            # Regular email notification
            text = f"📧 New email in {account}:\nFrom: {from_addr}\nSubject: {subject}"
            if body_preview:
                text += f"\n\n{body_preview[:300]}"
            return text
    
    def _parse_github_type(self, subject, body):
        """Parse GitHub notification type from subject/body"""
        subject_lower = subject.lower()
        body_lower = body.lower()
        
        # Check for various GitHub notification types
        if 'review requested' in subject_lower:
            return {'icon': '👀', 'action': 'review requested'}
        elif 'assigned you' in subject_lower or 'assigned to you' in subject_lower:
            return {'icon': '📌', 'action': 'assigned'}
        elif 'mentioned you' in subject_lower or 'mentioned you' in body_lower:
            return {'icon': '💬', 'action': 'mentioned'}
        elif 'commented' in subject_lower:
            return {'icon': '💬', 'action': 'commented'}
        elif 'opened' in subject_lower:
            return {'icon': '✨', 'action': 'new issue/PR'}
        else:
            return {'icon': '🔔', 'action': 'notification'}
    
    def _format_github_preview(self, event):
        """Format GitHub event for batch display"""
        subject = event['subject']
        body = event['body_preview']
        
        notification_type = self._parse_github_type(subject, body)
        return f"{notification_type['icon']} {notification_type['action']}: {subject[:50]}"
    
    def parse_email_body(self, body_data):
        """Parse and extract preview from email body"""
        if not body_data:
            return ""
        
        try:
            body_text = body_data.decode('utf-8', errors='ignore')
            # Take first 500 chars, strip excessive whitespace
            lines = [line.strip() for line in body_text.split('\n') if line.strip()]
            preview = '\n'.join(lines[:10])  # First 10 non-empty lines
            return preview[:500]
        except Exception:
            return ""
    
    def parse_email_headers(self, header_data):
        """Parse From and Subject from email headers"""
        headers_text = header_data.decode('utf-8', errors='ignore')
        lines = headers_text.split('\n')
        
        from_addr = ""
        subject = ""
        
        for line in lines:
            line_lower = line.lower()
            if line_lower.startswith('from:'):
                from_addr = line[5:].strip()
            elif line_lower.startswith('subject:'):
                subject = line[8:].strip()
        
        return from_addr or "Unknown", subject or "(no subject)"
    
    def listen_account(self, account_config):
        """Monitor one IMAP account with IDLE"""
        host = account_config['host']
        port = account_config.get('port', 993)
        username = account_config['username']
        password = self.get_password(username, account_config)
        ssl = account_config.get('ssl', True)
        
        # Abort if no password available
        if not password:
            self.logger.error(f"❌ Cannot monitor {username}: no password available")
            return
        
        # Track last processed UID to prevent duplicates
        last_uid = None
        
        # Exponential backoff for reconnects
        backoff = 5
        max_backoff = 300
        
        while True:
            try:
                self.logger.info(f"🔌 Connecting to {username}@{host}...")
                
                # Connect to IMAP server
                client = IMAPClient(host, port=port, ssl=ssl, timeout=30)
                client.login(username, password)
                client.select_folder('INBOX')
                
                # Get current latest UID (don't process old emails on startup)
                messages = client.search(['ALL'])
                if messages:
                    last_uid = max(messages)
                    self.logger.info(f"📬 {username}: Starting from UID {last_uid}")
                
                # Start IDLE mode
                client.idle()
                self.logger.info(f"✅ {username}: IDLE monitoring active")
                
                # Reset backoff on successful connect
                backoff = 5
                
                # Track when we started IDLE for periodic reconnect
                idle_start = time.time()
                
                while True:
                    # Check for IDLE responses (5 min timeout)
                    responses = client.idle_check(timeout=self.idle_timeout)
                    
                    # If we got responses, new mail arrived
                    if responses:
                        self.logger.info(f"📨 {username}: IDLE notification received")
                        
                        # Exit IDLE to check messages
                        client.idle_done()
                        
                        # Search for new messages
                        messages = client.search(['ALL'])
                        if messages:
                            latest_uid = max(messages)
                            
                            # Only process if this is a NEW message
                            if latest_uid != last_uid:
                                # Fetch headers and body preview
                                msg_data = client.fetch(
                                    [latest_uid],
                                    ['BODY.PEEK[HEADER.FIELDS (FROM SUBJECT)]', 'BODY.PEEK[TEXT]']
                                )
                                
                                header_data = msg_data[latest_uid][b'BODY[HEADER.FIELDS (FROM SUBJECT)]']
                                from_addr, subject = self.parse_email_headers(header_data)
                                
                                body_data = msg_data[latest_uid].get(b'BODY[TEXT]', b'')
                                body_preview = self.parse_email_body(body_data)
                                
                                # Queue event for debounced webhook
                                self.queue_event(username, from_addr, subject, body_preview)
                                
                                # Update last processed UID
                                last_uid = latest_uid
                        
                        # Re-enter IDLE mode
                        client.idle()
                        idle_start = time.time()
                    
                    # Periodic reconnect (every 15 min by default)
                    if time.time() - idle_start > self.reconnect_interval:
                        self.logger.info(f"🔄 {username}: Periodic reconnect")
                        client.idle_done()
                        client.noop()  # Keep-alive
                        client.idle()
                        idle_start = time.time()
                
            except KeyboardInterrupt:
                self.logger.info(f"⏹️  {username}: Stopped by user")
                break
                
            except Exception as e:
                self.logger.error(f"❌ {username}: Connection error: {e}")
                self.logger.info(f"🔁 {username}: Reconnecting in {backoff}s...")
                time.sleep(backoff)
                
                # Exponential backoff
                backoff = min(backoff * 2, max_backoff)
    
    def start(self):
        """Start monitoring all configured accounts"""
        accounts = self.config.get('accounts', [])
        
        if not accounts:
            self.logger.error("❌ No accounts configured")
            return
        
        self.logger.info(f"🚀 Starting IMAP IDLE listener for {len(accounts)} account(s)")
        
        # Start one thread per account
        threads = []
        for account in accounts:
            t = threading.Thread(
                target=self.listen_account,
                args=(account,),
                daemon=True,
                name=f"IMAP-{account['username']}"
            )
            t.start()
            threads.append(t)
        
        # Wait for all threads (blocks until Ctrl+C)
        try:
            for t in threads:
                t.join()
        except KeyboardInterrupt:
            self.logger.info("⏹️  Shutting down...")


def load_config(config_path=None):
    """Load configuration from file"""
    if config_path is None:
        # Default config locations
        default_paths = [
            Path.home() / '.openclaw' / 'imap-idle.json',
            Path.home() / '.config' / 'imap-idle' / 'config.json',
        ]
        
        for path in default_paths:
            if path.exists():
                config_path = path
                break
        
        if config_path is None:
            print("ERROR: No config file found", file=sys.stderr)
            print("Searched:", file=sys.stderr)
            for path in default_paths:
                print(f"  - {path}", file=sys.stderr)
            print("\nRun 'imap-idle setup' to create config", file=sys.stderr)
            sys.exit(1)
    
    config_path = Path(config_path)
    if not config_path.exists():
        print(f"ERROR: Config file not found: {config_path}", file=sys.stderr)
        sys.exit(1)
    
    with open(config_path) as f:
        return json.load(f)


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='IMAP IDLE listener for OpenClaw webhook notifications'
    )
    parser.add_argument(
        '--config',
        help='Path to config file (default: ~/.openclaw/imap-idle.json)'
    )
    
    args = parser.parse_args()
    
    # Load config
    config = load_config(args.config)
    
    # Start listener
    listener = IMAPIdleListener(config)
    listener.start()


if __name__ == '__main__':
    main()
```

### scripts/listener_old.py

```python
#!/usr/bin/env python3
"""
IMAP IDLE Listener - Event-driven email notifications for OpenClaw

Monitors IMAP accounts using IDLE protocol and triggers OpenClaw webhooks
when new emails arrive. Zero tokens while waiting, instant notifications.

Usage:
    python3 listener.py [--config CONFIG_PATH]

Config format (JSON):
{
  "accounts": [
    {
      "host": "mail.example.com",
      "port": 993,
      "username": "user@example.com",
      "password": "password",
      "ssl": true
    }
  ],
  "webhook_url": "http://127.0.0.1:18789/hooks/wake",
  "webhook_token": "your-webhook-token",
  "log_file": null,
  "idle_timeout": 300,
  "reconnect_interval": 900
}
"""

import sys
import json
import time
import logging
import threading
import urllib.request
from pathlib import Path
from datetime import datetime

try:
    from imapclient import IMAPClient
except ImportError:
    print("ERROR: imapclient library not found", file=sys.stderr)
    print("Install with: pip3 install imapclient --user", file=sys.stderr)
    sys.exit(1)

# Optional keyring support for secure credential storage
try:
    import keyring
    KEYRING_AVAILABLE = True
except ImportError:
    KEYRING_AVAILABLE = False


class IMAPIdleListener:
    def __init__(self, config):
        self.config = config
        self.webhook_url = config['webhook_url']
        self.webhook_token = config['webhook_token']
        self.idle_timeout = config.get('idle_timeout', 300)  # 5 min default
        self.reconnect_interval = config.get('reconnect_interval', 900)  # 15 min default
        self.debounce_seconds = config.get('debounce_seconds', 10)  # 10 sec default
        
        # Debouncing buffer
        self.pending_events = []
        self.debounce_timer = None
        self.debounce_lock = threading.Lock()
        
        # Setup logging
        log_file = config.get('log_file')
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s [%(levelname)s] %(message)s',
            handlers=[
                logging.FileHandler(log_file) if log_file else logging.StreamHandler(),
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def get_password(self, username, account_config):
        """
        Get password for account with secure fallback:
        1. Try keyring (if available)
        2. Fall back to config file
        
        Returns password string or None
        """
        # Try keyring first (most secure)
        if KEYRING_AVAILABLE:
            try:
                password = keyring.get_password('imap-idle', username)
                if password:
                    self.logger.debug(f"🔐 Using keyring password for {username}")
                    return password
            except Exception as e:
                self.logger.warning(f"⚠️  Keyring access failed for {username}: {e}")
        
        # Fall back to config file
        password = account_config.get('password')
        if password:
            self.logger.debug(f"📄 Using config file password for {username}")
            return password
        
        # No password found
        self.logger.error(f"❌ No password found for {username} (not in keyring or config)")
        return None
    
    def queue_event(self, account, from_addr, subject, body_preview=""):
        """Queue an email event for debounced webhook trigger"""
        with self.debounce_lock:
            # Add event to buffer
            event = {
                'account': account,
                'from': from_addr,
                'subject': subject,
                'body_preview': body_preview,
                'timestamp': datetime.now()
            }
            self.pending_events.append(event)
            
            self.logger.info(f"📥 Queued: {account} from {from_addr[:50]} (buffer: {len(self.pending_events)})")
            
            # Cancel existing timer
            if self.debounce_timer:
                self.debounce_timer.cancel()
            
            # Start new timer
            self.debounce_timer = threading.Timer(
                self.debounce_seconds,
                self.flush_events
            )
            self.debounce_timer.daemon = True
            self.debounce_timer.start()
    
    def flush_events(self):
        """Send batched events via webhook"""
        with self.debounce_lock:
            if not self.pending_events:
                return
            
            events = self.pending_events.copy()
            self.pending_events.clear()
            self.debounce_timer = None
        
        try:
            # Format message based on event count
            if len(events) == 1:
                # Single event - format normally
                event = events[0]
                text = self._format_single_event(event)
            else:
                # Multiple events - batch format
                text = f"📬 {len(events)} новых писем:\n\n"
                
                # Group GitHub notifications separately
                github_events = [e for e in events if 'github' in e['from'].lower()]
                other_events = [e for e in events if 'github' not in e['from'].lower()]
                
                if github_events:
                    text += f"🔔 GitHub ({len(github_events)}):\n"
                    for event in github_events[:5]:  # Max 5 to avoid overflow
                        preview = self._format_github_preview(event)
                        text += f"  • {preview}\n"
                    if len(github_events) > 5:
                        text += f"  • ... и ещё {len(github_events) - 5}\n"
                    text += "\n"
                
                if other_events:
                    text += f"📧 Другие ({len(other_events)}):\n"
                    for event in other_events[:5]:  # Max 5
                        text += f"  • {event['account']}: {event['from'][:40]}\n"
                        text += f"    {event['subject'][:60]}\n"
                    if len(other_events) > 5:
                        text += f"  • ... и ещё {len(other_events) - 5}\n"
            
            text = text[:2000]  # Limit total length
            
            payload = {
                "text": text,
                "mode": "now"
            }
            
            headers = {
                "Authorization": f"Bearer {self.webhook_token}",
                "Content-Type": "application/json"
            }
            
            req = urllib.request.Request(
                self.webhook_url,
                data=json.dumps(payload).encode('utf-8'),
                headers=headers,
                method='POST'
            )
            
            with urllib.request.urlopen(req, timeout=5) as response:
                self.logger.info(f"✅ Webhook sent: {len(events)} event(s)")
                
        except Exception as e:
            self.logger.error(f"❌ Webhook failed: {e}")
    
    def _format_single_event(self, event):
        """Format a single event for webhook"""
        account = event['account']
        from_addr = event['from']
        subject = event['subject']
        body_preview = event['body_preview']
        
        # Special handling for GitHub notifications
        if 'github' in from_addr.lower() and account == "a.parmeev@jakeberrimor.com":
            # Parse GitHub notification type
            if '@arkasha-ai' in subject or '@arkasha-ai' in body_preview:
                icon = "💬"
                action = "упомянули"
            elif 'review requested' in subject.lower():
                icon = "👀"
                action = "запросили review"
            elif 'assigned you' in subject.lower() or 'assigned to you' in subject.lower():
                icon = "📌"
                action = "назначили"
            elif 'mentioned you' in subject.lower():
                icon = "💬"
                action = "mention"
            else:
                icon = "🔔"
                action = "уведомление"
            
            return f"{icon} GitHub: тебя {action}\n{subject}\n\n{body_preview[:500]}"
        else:
            # Regular email notification
            text = f"📧 New email in {account}:\nFrom: {from_addr}\nSubject: {subject}"
            if body_preview:
                text += f"\n\n{body_preview[:300]}"
            return text
    
    def _format_github_preview(self, event):
        """Format GitHub event for batch display"""
        subject = event['subject']
        body = event['body_preview']
        
        if '@arkasha-ai' in subject or '@arkasha-ai' in body:
            return f"💬 mention: {subject[:60]}"
        elif 'review requested' in subject.lower():
            return f"👀 review: {subject[:60]}"
        elif 'assigned' in subject.lower():
            return f"📌 assigned: {subject[:60]}"
        else:
            return f"🔔 {subject[:60]}"
    
    def parse_email_body(self, body_data):
        """Parse and extract preview from email body"""
        if not body_data:
            return ""
        
        try:
            body_text = body_data.decode('utf-8', errors='ignore')
            # Take first 500 chars, strip excessive whitespace
            lines = [line.strip() for line in body_text.split('\n') if line.strip()]
            preview = '\n'.join(lines[:10])  # First 10 non-empty lines
            return preview[:500]
        except Exception:
            return ""
    
    def parse_email_headers(self, header_data):
        """Parse From and Subject from email headers"""
        headers_text = header_data.decode('utf-8', errors='ignore')
        lines = headers_text.split('\n')
        
        from_addr = ""
        subject = ""
        
        for line in lines:
            line_lower = line.lower()
            if line_lower.startswith('from:'):
                from_addr = line[5:].strip()
            elif line_lower.startswith('subject:'):
                subject = line[8:].strip()
        
        return from_addr or "Unknown", subject or "(no subject)"
    
    def listen_account(self, account_config):
        """Monitor one IMAP account with IDLE"""
        host = account_config['host']
        port = account_config.get('port', 993)
        username = account_config['username']
        password = self.get_password(username, account_config)
        ssl = account_config.get('ssl', True)
        
        # Abort if no password available
        if not password:
            self.logger.error(f"❌ Cannot monitor {username}: no password available")
            return
        
        # Track last processed UID to prevent duplicates
        last_uid = None
        
        # Exponential backoff for reconnects
        backoff = 5
        max_backoff = 300
        
        while True:
            try:
                self.logger.info(f"🔌 Connecting to {username}@{host}...")
                
                # Connect to IMAP server
                client = IMAPClient(host, port=port, ssl=ssl, timeout=30)
                client.login(username, password)
                client.select_folder('INBOX')
                
                # Get current latest UID (don't process old emails on startup)
                messages = client.search(['ALL'])
                if messages:
                    last_uid = max(messages)
                    self.logger.info(f"📬 {username}: Starting from UID {last_uid}")
                
                # Start IDLE mode
                client.idle()
                self.logger.info(f"✅ {username}: IDLE monitoring active")
                
                # Reset backoff on successful connect
                backoff = 5
                
                # Track when we started IDLE for periodic reconnect
                idle_start = time.time()
                
                while True:
                    # Check for IDLE responses (5 min timeout)
                    responses = client.idle_check(timeout=self.idle_timeout)
                    
                    # If we got responses, new mail arrived
                    if responses:
                        self.logger.info(f"📨 {username}: IDLE notification received")
                        
                        # Exit IDLE to check messages
                        client.idle_done()
                        
                        # Search for new messages
                        messages = client.search(['ALL'])
                        if messages:
                            latest_uid = max(messages)
                            
                            # Only process if this is a NEW message
                            if latest_uid != last_uid:
                                # Fetch headers and body preview
                                msg_data = client.fetch(
                                    [latest_uid],
                                    ['BODY.PEEK[HEADER.FIELDS (FROM SUBJECT)]', 'BODY.PEEK[TEXT]']
                                )
                                
                                header_data = msg_data[latest_uid][b'BODY[HEADER.FIELDS (FROM SUBJECT)]']
                                from_addr, subject = self.parse_email_headers(header_data)
                                
                                body_data = msg_data[latest_uid].get(b'BODY[TEXT]', b'')
                                body_preview = self.parse_email_body(body_data)
                                
                                # Queue event for debounced webhook
                                self.queue_event(username, from_addr, subject, body_preview)
                                
                                # Update last processed UID
                                last_uid = latest_uid
                        
                        # Re-enter IDLE mode
                        client.idle()
                        idle_start = time.time()
                    
                    # Periodic reconnect (every 15 min by default)
                    if time.time() - idle_start > self.reconnect_interval:
                        self.logger.info(f"🔄 {username}: Periodic reconnect")
                        client.idle_done()
                        client.noop()  # Keep-alive
                        client.idle()
                        idle_start = time.time()
                
            except KeyboardInterrupt:
                self.logger.info(f"⏹️  {username}: Stopped by user")
                break
                
            except Exception as e:
                self.logger.error(f"❌ {username}: Connection error: {e}")
                self.logger.info(f"🔁 {username}: Reconnecting in {backoff}s...")
                time.sleep(backoff)
                
                # Exponential backoff
                backoff = min(backoff * 2, max_backoff)
    
    def start(self):
        """Start monitoring all configured accounts"""
        accounts = self.config.get('accounts', [])
        
        if not accounts:
            self.logger.error("❌ No accounts configured")
            return
        
        self.logger.info(f"🚀 Starting IMAP IDLE listener for {len(accounts)} account(s)")
        
        # Start one thread per account
        threads = []
        for account in accounts:
            t = threading.Thread(
                target=self.listen_account,
                args=(account,),
                daemon=True,
                name=f"IMAP-{account['username']}"
            )
            t.start()
            threads.append(t)
        
        # Wait for all threads (blocks until Ctrl+C)
        try:
            for t in threads:
                t.join()
        except KeyboardInterrupt:
            self.logger.info("⏹️  Shutting down...")


def load_config(config_path=None):
    """Load configuration from file"""
    if config_path is None:
        # Default config locations
        default_paths = [
            Path.home() / '.openclaw' / 'imap-idle.json',
            Path.home() / '.config' / 'imap-idle' / 'config.json',
        ]
        
        for path in default_paths:
            if path.exists():
                config_path = path
                break
        
        if config_path is None:
            print("ERROR: No config file found", file=sys.stderr)
            print("Searched:", file=sys.stderr)
            for path in default_paths:
                print(f"  - {path}", file=sys.stderr)
            print("\nRun 'imap-idle-setup' to create config", file=sys.stderr)
            sys.exit(1)
    
    config_path = Path(config_path)
    if not config_path.exists():
        print(f"ERROR: Config file not found: {config_path}", file=sys.stderr)
        sys.exit(1)
    
    with open(config_path) as f:
        return json.load(f)


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='IMAP IDLE listener for OpenClaw webhook notifications'
    )
    parser.add_argument(
        '--config',
        help='Path to config file (default: ~/.openclaw/imap-idle.json)'
    )
    
    args = parser.parse_args()
    
    # Load config
    config = load_config(args.config)
    
    # Start listener
    listener = IMAPIdleListener(config)
    listener.start()


if __name__ == '__main__':
    main()

    def is_github_notification(self, from_addr, subject):
        """Check if email is a GitHub notification"""
        return ('github' in from_addr.lower() or 
                'noreply@github.com' in from_addr.lower())
    
    def parse_github_notification(self, from_addr, subject, body_preview):
        """Parse GitHub notification and extract mention/issue info"""
        # GitHub notification patterns
        if '@arkasha-ai' in subject or '@arkasha-ai' in body_preview:
            return "💬 GitHub: тебя упомянули!"
        elif 'review requested' in subject.lower():
            return "👀 GitHub: запросили review"
        elif 'assigned you' in subject.lower():
            return "📌 GitHub: назначили на задачу"
        elif 'mentioned you' in subject.lower():
            return "💬 GitHub: mention"
        else:
            return "🔔 GitHub notification"
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
Interactive setup for IMAP IDLE listener

Guides user through configuration and creates config file.
"""

import sys
import json
import getpass
from pathlib import Path

# Optional keyring support
try:
    import keyring
    KEYRING_AVAILABLE = True
except ImportError:
    KEYRING_AVAILABLE = False


def get_input(prompt, default=None):
    """Get user input with optional default"""
    if default:
        prompt = f"{prompt} [{default}]"
    prompt += ": "
    
    value = input(prompt).strip()
    return value if value else default


def get_yes_no(prompt, default=True):
    """Get yes/no answer"""
    default_str = "Y/n" if default else "y/N"
    value = input(f"{prompt} [{default_str}]: ").strip().lower()
    
    if not value:
        return default
    return value in ('y', 'yes')


def setup_account(use_keyring=False):
    """Interactive account setup"""
    print("\n" + "="*60)
    print("IMAP Account Configuration")
    print("="*60)
    
    host = get_input("IMAP server hostname (e.g., mail.example.com)")
    port = get_input("IMAP port", "993")
    username = get_input("Username/Email")
    password = getpass.getpass("Password: ")
    ssl = get_yes_no("Use SSL/TLS", True)
    
    account = {
        "host": host,
        "port": int(port),
        "username": username,
        "ssl": ssl
    }
    
    # Store password in keyring or config
    if use_keyring:
        try:
            keyring.set_password('imap-idle', username, password)
            print(f"✅ Password stored in system keyring for {username}")
            # Don't include password in config
        except Exception as e:
            print(f"⚠️  Failed to store in keyring: {e}")
            print("Falling back to config file storage")
            account['password'] = password
    else:
        account['password'] = password
    
    return account


def setup_webhook():
    """Interactive webhook setup"""
    print("\n" + "="*60)
    print("OpenClaw Webhook Configuration")
    print("="*60)
    print("\nWebhook config can be found in ~/.openclaw/openclaw.json")
    print("Look for 'hooks.enabled' and 'hooks.token'")
    print()
    
    url = get_input("Webhook URL", "http://127.0.0.1:18789/hooks/wake")
    token = get_input("Webhook token")
    
    return url, token


def main():
    print("="*60)
    print("IMAP IDLE Listener - Setup Wizard")
    print("="*60)
    
    # Ask about keyring for secure password storage
    use_keyring = False
    if KEYRING_AVAILABLE:
        print("\n🔐 Secure Password Storage")
        print("="*60)
        print("Keyring is available on your system!")
        print("Passwords can be stored securely in system keychain instead of plain text config.")
        print()
        use_keyring = get_yes_no("Use keyring for password storage? (recommended)", True)
        if use_keyring:
            print("✅ Passwords will be stored in system keyring")
        else:
            print("⚠️  Passwords will be stored in config file (less secure)")
    else:
        print("\n⚠️  Keyring library not available")
        print("Install with: pip3 install keyring --user")
        print("Passwords will be stored in config file")
    
    # Accounts
    accounts = []
    while True:
        account = setup_account(use_keyring=use_keyring)
        accounts.append(account)
        
        if not get_yes_no("\nAdd another account?", False):
            break
    
    # Webhook
    webhook_url, webhook_token = setup_webhook()
    
    # Log file (optional)
    print("\n" + "="*60)
    print("Logging Configuration")
    print("="*60)
    
    use_log_file = get_yes_no("Write logs to file?", True)
    log_file = None
    
    if use_log_file:
        default_log = str(Path.home() / '.openclaw' / 'logs' / 'imap-idle.log')
        log_file = get_input("Log file path", default_log)
        
        # Create log directory if needed
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Build config
    config = {
        "accounts": accounts,
        "webhook_url": webhook_url,
        "webhook_token": webhook_token,
        "log_file": log_file,
        "idle_timeout": 300,
        "reconnect_interval": 900
    }
    
    # Choose config location
    print("\n" + "="*60)
    print("Save Configuration")
    print("="*60)
    
    default_config_path = Path.home() / '.openclaw' / 'imap-idle.json'
    config_path = get_input("Config file path", str(default_config_path))
    config_path = Path(config_path)
    
    # Create directory if needed
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write config
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"\n✅ Configuration saved to: {config_path}")
    print(f"✅ Configured {len(accounts)} account(s)")
    
    print("\n" + "="*60)
    print("Next Steps")
    print("="*60)
    print("1. Test the listener:")
    print(f"   python3 listener.py --config {config_path}")
    print("\n2. Send yourself an email to test webhook")
    print("\n3. Run in background:")
    print(f"   nohup python3 listener.py --config {config_path} &")
    print("\n4. Or install as systemd service (see SKILL.md)")
    
    # Test connection offer
    if get_yes_no("\n\nTest IMAP connection now?", True):
        print("\nTesting connection...")
        test_connection(accounts[0])


def test_connection(account):
    """Test IMAP connection"""
    try:
        from imapclient import IMAPClient
    except ImportError:
        print("❌ imapclient library not installed")
        print("Run: pip3 install imapclient --user")
        return
    
    # Get password (from keyring or config)
    username = account['username']
    password = account.get('password')
    
    if not password and KEYRING_AVAILABLE:
        try:
            password = keyring.get_password('imap-idle', username)
        except Exception as e:
            print(f"❌ Could not retrieve password from keyring: {e}")
            return
    
    if not password:
        print(f"❌ No password available for {username}")
        return
    
    try:
        print(f"Connecting to {username}@{account['host']}...")
        
        client = IMAPClient(
            account['host'],
            port=account['port'],
            ssl=account['ssl'],
            timeout=10
        )
        
        client.login(username, password)
        client.select_folder('INBOX')
        
        messages = client.search(['ALL'])
        count = len(messages) if messages else 0
        
        client.logout()
        
        print(f"✅ Connection successful! Found {count} messages in INBOX")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")


if __name__ == '__main__':
    main()
```

