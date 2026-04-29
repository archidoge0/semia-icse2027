---
name: vps-openclaw-security-hardening
description: Production-ready security hardening for VPS running OpenClaw AI agents. Includes SSH hardening (custom port), firewall, audit logging, credential management, and intelligent alerting. Follows BSI IT-Grundschutz and NIST guidelines with minimal resource overhead.
version: 1.0.6
author: OpenClaw Community
homepage: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening
metadata:
  openclaw:
    emoji: 🛡️
    requires:
      bins: ["ssh", "ufw", "auditd", "systemctl", "apt-get"]
      optional: ["fail2ban"]
      os: ["ubuntu", "debian"]
    tags: ["security", "hardening", "vps", "audit", "monitoring", "firewall", "ssh", "fail2ban"]
    install: "SSH_PORT=4848 ./scripts/install.sh"
    verify: "./scripts/verify.sh"
    warning: "DO NOT use on machines with sensitive personal data. Use dedicated VPS only. Test in VM first."
---

# VPS Security Hardening for OpenClaw

Production-ready security hardening for AI agent deployments on VPS.

## ⚠️ CRITICAL WARNINGS

**DO NOT run OpenClaw on servers/machines with sensitive personal data.** Use a dedicated machine (VPS, bare-metal, or on-premise server dedicated to OpenClaw).

**Supported OS:** Ubuntu 20.04+, Debian 11+. Not for Windows (use WSL2) or macOS.

## ⚠️ Choose Your SSH Port First

**You must choose a custom SSH port (1024-65535) before installing.** This makes you conscious of the security decision.

```bash
# Choose your port (example: 4848)
export SSH_PORT=4848

# Install
cd ~/.openclaw/skills/vps-openclaw-security-hardening
sudo ./scripts/install.sh

# Verify
./scripts/verify.sh

# Test SSH (new terminal)
ssh -p ${SSH_PORT} root@your-vps-ip
```

## What It Does

| Layer | Protection | Implementation |
|-------|------------|----------------|
| **Network** | Firewall, SSH hardening | UFW, custom port (your choice), key-only |
| **System** | Auto-updates, monitoring | unattended-upgrades, auditd |
| **Secrets** | Credential management | Centralized .env, 600 permissions |
| **Monitoring** | Audit logging, alerting | Kernel-level audit, multi-channel alerts |

## Requirements

- **OS:** Ubuntu 20.04+ or Debian 11+ (Linux only)
- **NOT supported:** Windows (use WSL2), macOS
- Root access
- Existing SSH key authentication
- Alert channel (optional): Telegram, Discord, Slack, Email, or Webhook
- **Custom SSH port of your choice (1024-65535)**

## Security Changes

### SSH
- Port: 22 → ${SSH_PORT} (your choice, 1024-65535)
- Auth: Keys only (no passwords)
- Root login: Disabled
- Max retries: 3
- Fail2ban: Brute-force protection

### Firewall
- Default: Deny incoming
- Allow: Your chosen SSH port only

### Services
- CUPS (printing): Stopped & disabled
- Fail2ban: Intrusion detection enabled
- Auto-updates: Security patches automatic

### Monitoring
- Credential file access tracking
- SSH config change detection
- Privilege escalation alerts
- Daily security briefing

## Resource Usage

| Component | RAM | Disk |
|-----------|-----|------|
| Auditd | ~2 MB | 40 MB max |
| UFW | ~1 MB | Negligible |
| Scripts | ~5 MB | Negligible |
| **Total** | **<10 MB** | **<50 MB** |

## Files

- `scripts/install.sh` - Main installation
- `scripts/verify.sh` - Verify installation
- `scripts/rollback-ssh.sh` - Emergency rollback
- `scripts/critical-alert.sh` - Telegram alerts
- `scripts/daily-briefing.sh` - Daily reports
- `rules/audit.rules` - Audit configuration

## Documentation

See [README.md](README.md) for full documentation.

## License

MIT - See LICENSE file

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.6] - 2026-02-20

### Fixed
- **ClawHub Publication Issues**: Addressed VirusTotal scan concerns
  - fail2ban now marked as optional (was incorrectly listed as required)
  - Added missing cron scripts: `audit-log-monitor.sh`, `weekly-report.sh`
  - **SAFER rollback**: Only resets SSH port, keeps key-only authentication
    - Does NOT re-enable password authentication
    - Does NOT re-enable root login
  - Added explicit "test in VM first" warning

### Security
- Rollback script no longer degrades security posture
- Maintains defense-in-depth even during emergency recovery

## [1.0.5] - 2026-02-10

### Changed
- Removed specific company names from examples (kept generic "Cloud VPS")

## [1.0.4] - 2026-02-10

### Changed
- Clarified machine requirements: VPS, bare-metal, or on-premise servers are all acceptable
- As long as the machine is dedicated to OpenClaw and doesn't contain sensitive data

## [1.0.3] - 2026-02-10

### Added
- **CRITICAL WARNINGS**: Added prominent security warnings
  - DO NOT use on machines with sensitive personal data
  - OS support clearly documented (Ubuntu/Debian only)
  - Windows/macOS explicitly not supported
- **Fail2ban**: Intrusion detection and brute-force protection
- **CUPS**: Printing service automatically stopped and disabled
- **Service hardening**: Documentation of disabled services

### Security
- Defense-in-depth improvements with fail2ban
- Clear warnings about data isolation requirements

## [1.0.2] - 2026-02-10

### Changed
- Multi-channel alerting support (Telegram, Discord, Slack, Email, Webhook)
- Generic alert architecture replacing Telegram-only

## [1.0.1] - 2026-02-10

### Changed
- SSH port is now user-configurable (1024-65535) instead of hardcoded 6262
- Users must consciously choose their port via SSH_PORT environment variable
- Updated documentation with clear port selection guidance
- Added contributing section with contact information

## [1.0.0] - 2026-02-10

### Added
- Initial release of VPS Security Hardening skill
- SSH hardening: custom port (user-defined, 1024-65535), key-only auth, root disabled
- UFW firewall: default deny, SSH port only
- Auditd logging: credential monitoring, SSH config tracking
- Automatic updates via unattended-upgrades
- Telegram alerting for critical security events
- Daily security briefing with risk scoring
- Resource-conscious design (<30MB RAM, <50MB disk)
- Complete documentation and troubleshooting guide
- Verification and rollback scripts

### Security
- Implements BSI IT-Grundschutz controls
- Follows NIST Cybersecurity Framework
- Defense-in-depth architecture

[1.0.5]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.5
[1.0.4]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.4
[1.0.3]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.3
[1.0.2]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.2
[1.0.1]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.1
[1.0.0]: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/releases/tag/v1.0.0

### README.md

# VPS Security Hardening for OpenClaw

A production-ready security hardening solution for VPS running OpenClaw AI agents. This skill provides defense-in-depth protection following BSI IT-Grundschutz and NIST guidelines.

## ⚠️ CRITICAL SECURITY WARNINGS

### 1. Dedicated Machine Only
**DO NOT run OpenClaw on a server/machine that contains sensitive personal data, financial information, or production workloads.**

- Use a **dedicated machine** specifically for OpenClaw
- Separate from your personal/work machines
- **Acceptable:**
  - Cloud VPS (any provider)
  - Dedicated bare-metal servers (on-premise or colocation)
  - On-premise servers (as long as dedicated to OpenClaw)
- **NOT recommended:**
  - Your personal laptop or desktop
  - Work machine with company data
  - Home server with family photos/documents
  - Shared server with other applications
  - Any machine containing sensitive personal or financial data

### 2. Operating System Support

| OS | Status | Notes |
|----|--------|-------|
| **Ubuntu 20.04+** | ✅ Fully supported | Primary target |
| **Debian 11+** | ✅ Supported | Tested |
| **Other Linux** | ⚠️ May work | Not tested |
| **macOS** | ❌ Not supported | Use Linux VM instead |
| **Windows** | ❌ Not supported | Use WSL2 + Ubuntu |

### 3. What This Tool Does NOT Protect Against

- Zero-day exploits in OpenClaw itself
- Compromised AI model providers
- Social engineering attacks
- Physical server access
- Network-level attacks (DDoS)

**This is a defense-in-depth tool, not a guarantee of security.**

---

## ⚠️ IMPORTANT: Choose Your SSH Port

**Before running the installer**, you must choose a custom SSH port (1024-65535). This is an intentional security decision you should make consciously.

```bash
# Example: Choose port 4848
export SSH_PORT=4848
sudo ./scripts/install.sh
```

**Why this matters:**
- Using the default port 22 makes you an easy target for automated attacks
- A custom port adds "security through obscurity" (not a substitute for good security, but raises the bar)
- You should choose a port that works with your network environment

**Test your chosen port first:**
```bash
# Make sure the port is available
ss -tulnp | grep ":${SSH_PORT} "
# Should return nothing (port not in use)
```

---

## Overview

This skill hardens your VPS in four layers:

1. **Network Security** — Firewall, SSH hardening, port obscurity
2. **System Security** — Auto-updates, intrusion detection, audit logging
3. **Secrets Management** — Centralized credentials, secure permissions
4. **Monitoring & Alerting** — Real-time alerts, daily briefings, risk scoring

## Installation

```bash
# Clone the skill
cd ~/.openclaw/skills
git clone https://github.com/openclaw/skills.git temp
cp -r temp/vps-openclaw-security-hardening/vps-openclaw-security-hardening ./
rm -rf temp

# Run installer
cd vps-openclaw-security-hardening
sudo ./scripts/install.sh
```

**⚠️ IMPORTANT:** Keep your current SSH session open until you've tested the new port!

## Quick Start

### Test SSH on New Port

```bash
# In a NEW terminal window:
ssh -p ${SSH_PORT} root@your-vps-ip
# (Replace ${SSH_PORT} with your chosen port, e.g., 4848)
```

If successful, you're done. If not, the installer shows rollback instructions.

### Configure Alerts (Optional)

Choose your preferred notification channel. The skill supports: **Telegram, Discord, Slack, Email, Webhook**

```bash
cp config/alerting.env.example config/alerting.env
nano config/alerting.env

# Fill in:
# TELEGRAM_BOT_TOKEN=your_bot_token
# TELEGRAM_CHAT_ID=your_chat_id
```

# Telegram: Get bot token from @BotFather, chat ID from @userinfobot
# Discord: Create webhook in server settings
# Slack: Create incoming webhook
# Email: Ensure mail/sendmail is configured
# Webhook: Any HTTP endpoint that accepts POST

## What Gets Installed

| Component | Purpose | Resource Usage |
|-----------|---------|----------------|
| UFW | Firewall | ~1 MB RAM |
| Auditd | System monitoring | ~2 MB RAM, 40 MB disk max |
| Unattended-upgrades | Auto-updates | ~20 MB RAM (periodic) |
| Custom scripts | Alerting & reporting | ~5 MB RAM |

**Total overhead: <30 MB RAM, <50 MB disk**

## Security Changes

### SSH Hardening

| Setting | Before | After |
|---------|--------|-------|
| Port | 22 | ${SSH_PORT} (your choice, 1024-65535) |
| Authentication | Password + Key | Key only |
| Root login | Yes | No |
| Max retries | Unlimited | 3 |
| Idle timeout | None | 10 min |
| Fail2ban | Not installed | Active (brute-force protection) |

### Firewall (UFW)

```
Default: DENY incoming
Default: ALLOW outgoing
ALLOW: ${SSH_PORT}/tcp (SSH - your chosen port)
```

### Services Hardened

| Service | Action | Reason |
|---------|--------|--------|
| **CUPS (printing)** | Stopped & disabled | Not needed on VPS |
| **SSH** | Port changed, key-only | Reduce attack surface |
| **Fail2ban** | Installed & enabled | Brute-force protection |
| **Auto-updates** | Enabled | Security patches |

### Audit Logging

Monitored:
- Credential files (.env)
- SSH keys and config
- Privilege escalation attempts
- Security repository changes
- User/group modifications

Log rotation: 8 MB × 5 files = 40 MB maximum

## Daily Operations

### View Security Events

```bash
# Today's credential access
ausearch -ts today -k agent_credentials -i

# SSH changes this week
ausearch -ts this-week -k agent_ssh_config -i

# Failed privilege escalation
ausearch -k agent_privesc -i | grep "res=failed"

# All security events
ausearch -k agent_ -i
```

### Check System Status

```bash
./scripts/verify.sh
```

### Manual Daily Briefing

```bash
./scripts/daily-briefing.sh
```

## Alerting

### Critical Alerts (Immediate Notification)

Triggers:
- Credential file accessed
- SSH config modified
- Firewall disabled
- Audit daemon stopped
- Privilege escalation detected

### Daily Briefing (08:00 CET)

Includes:
- Security event summary
- Activity metrics
- Risk score (0-100)
- Recommended actions

### Risk Scoring

| Score | Level | Meaning |
|-------|-------|---------|
| 0-20 | 🟢 Low | Normal activity |
| 21-50 | 🟡 Medium | Some attention needed |
| 51-80 | 🟠 High | Review recommended |
| 81-100 | 🔴 Critical | Immediate action |

## Troubleshooting

### Can't connect via new SSH port

1. **Don't close your current terminal!**
2. Check: `ss -tulnp | grep "${SSH_PORT} "`
3. Test: `ssh -p ${SSH_PORT} root@ip`
4. If fails, rollback: `sudo ./scripts/rollback-ssh.sh`

### Too many alerts

Edit `config/alerting.env`:
```bash
ALERT_LEVEL=warning  # Only warning and above
IGNORE_PATTERNS="vim,nano"  # Exclude editors
```

### Audit logs growing too fast

Check what's being logged:
```bash
ausearch --start today --raw | aureport --file --summary
```

Reduce rules in `rules/audit.rules` if needed.

### Verify installation

```bash
./scripts/verify.sh
```

## Uninstallation

```bash
# Rollback SSH
./scripts/rollback-ssh.sh

# Disable firewall (careful!)
sudo ufw disable

# Stop auditd
sudo systemctl stop auditd
sudo systemctl disable auditd

# Remove cron jobs
sudo rm /etc/cron.d/agent-security
```

## Customization

### Change SSH Port

```bash
# Edit rules/audit.rules to monitor new port
# Edit scripts/install.sh (SSH_PORT variable)
# Re-run: sudo ./scripts/install.sh
```

### Add Custom Audit Rules

Edit `rules/audit.rules`:
```bash
# Monitor custom directory
-w /path/to/sensitive/dir -p rwxa -k my_custom_rule
```

Reload:
```bash
sudo auditctl -R rules/audit.rules
```

### Adjust Risk Scores

Edit `scripts/daily-briefing.sh`:
```bash
declare -A RISK_WEIGHTS=(
    ["credential_access"]=100
    ["your_event"]=50
)
```

## Architecture

```
┌─────────────────────────────────────────┐
│              User Layer                 │
│    (Multi-channel: Telegram, Discord,   │
│     Slack, Email, Webhook, CLI)         │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           OpenClaw Agent                │
│         (OpenClaw Agent)           │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           Audit/Monitor Layer           │
│  ┌─────────┐ ┌─────────┐ ┌──────────┐ │
│  │ auditd  │ │  UFW    │ │ cronjobs │ │
│  └─────────┘ └─────────┘ └──────────┘ │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           System Layer                  │
│  ┌─────────┐ ┌─────────┐ ┌──────────┐ │
│  │   SSH   │ │ Kernel  │ │ Files    │ │
│  └─────────┘ └─────────┘ └──────────┘ │
└─────────────────────────────────────────┘
```

## Security Framework Alignment

### BSI IT-Grundschutz

- ORP.4.A12 — Logging
- APP.3.3 — SSH
- OPS.1.1.5 — Patch Management
- DER.1.1 — Incident Response

### NIST Cybersecurity Framework

- Identify — Asset inventory
- Protect — SSH/UFW hardening
- Detect — Auditd monitoring
- Respond — Alerting system
- Recover — Backup/rollback

## Contributing

Contributions welcome! Whether you're fixing a bug, adding a feature, or improving documentation, your help is appreciated.

### Get in Contact

- **Marcus Grätsch** (Original Author): Reach out via GitHub issues or email
- **Issues**: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/issues
- **Pull Requests**: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening/pulls

### Areas for Improvement

- Additional audit rules
- More alerting channels (Slack, Discord, Email)
- Web dashboard for monitoring
- Machine learning anomaly detection
- Ansible/Puppet/Chef modules
- Support for additional operating systems
- Integration with other monitoring tools (Prometheus, Grafana)

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes
4. Test thoroughly in a safe environment
5. Submit a pull request with clear description

Please ensure your code follows the existing style and includes appropriate documentation.

## License

MIT License — See LICENSE file

**Disclaimer:** This is a security tool. Always test in non-production environments first. The authors are not responsible for any damage or data loss.

## Support

- **Documentation**: This README and docs/ directory

---

**Remember**: Security is a journey, not a destination. Review and update regularly.


## [Inlined Source Files]

### REMOTE.txt

```text
vps-openclaw-security-hardening: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening
```

### VERSION.txt

```text
vps-openclaw-security-hardening v1.0.6: https://github.com/MarcusGraetsch/vps-openclaw-security-hardening
```

### _meta.json

```json
{
  "owner": "marcusgraetsch",
  "slug": "vps-openclaw-security-hardening",
  "displayName": "Vps Openclaw Security Hardening",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1771587149174,
    "commit": "https://github.com/openclaw/skills/commit/4b7576f1aede11d236367e429af352a042d717d4"
  },
  "history": []
}
```

### scripts/audit-log-monitor.sh

```shell
#!/bin/bash
# Audit Log Monitor - Real-time monitoring of audit logs
# Called by cron every 5 minutes

LOG_FILE="/var/log/audit/audit.log"
ALERT_CONFIG="$(dirname "$0")/../config/alerting.env"

# Check if alerting is configured
if [ -f "$ALERT_CONFIG" ]; then
    source "$ALERT_CONFIG"
fi

# Monitor for critical events in last 5 minutes
CRITICAL_EVENTS=$(ausearch -ts recent -k agent_ -i 2>/dev/null | grep -E "(credential_access|ssh_config|privesc|firewall_disabled)" | head -20)

if [ -n "$CRITICAL_EVENTS" ]; then
    # Send alert if configured
    if [ -f "$(dirname "$0")/critical-alert.sh" ] && [ -n "$TELEGRAM_BOT_TOKEN" ]; then
        echo "$CRITICAL_EVENTS" | "$(dirname "$0")/critical-alert.sh"
    fi
fi

exit 0
```

### scripts/critical-alert.sh

```shell
#!/bin/bash
# Critical Security Alerting for OpenClaw
# Usage: ./critical-alert.sh <severity> <event> <details>
# Or pipe from ausearch: ausearch -ts today -k agent_credentials | ./critical-alert.sh
# Supports: telegram, discord, slack, webhook, email

set -euo pipefail

# Configuration
CONFIG_FILE="$(dirname "$0")/../config/alerting.env"

# Load config if exists
if [[ -f "$CONFIG_FILE" ]]; then
    source "$CONFIG_FILE"
fi

# Default values (fallback)
ALERT_CHANNEL="${ALERT_CHANNEL:-telegram}"
ALERT_LEVEL="${ALERT_LEVEL:-critical}"
TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN:-}"
TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID:-}"
DISCORD_WEBHOOK_URL="${DISCORD_WEBHOOK_URL:-}"
SLACK_WEBHOOK_URL="${SLACK_WEBHOOK_URL:-}"
WEBHOOK_URL="${WEBHOOK_URL:-}"
EMAIL_TO="${EMAIL_TO:-}"

# Icons
ICON_CRITICAL="🚨"
ICON_WARNING="⚠️"
ICON_INFO="ℹ️"

log_local() {
    local msg="$1"
    local logfile="/var/log/agent-security-alerts.log"
    echo "[$(date -Iseconds)] $msg" >> "$logfile"
}

send_telegram() {
    local message="$1"
    
    if [[ -z "$TELEGRAM_BOT_TOKEN" || -z "$TELEGRAM_CHAT_ID" ]]; then
        log_local "Telegram not configured"
        return 1
    fi
    
    curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
        -d "chat_id=${TELEGRAM_CHAT_ID}" \
        -d "parse_mode=Markdown" \
        -d "text=${message}" \
        --max-time 10 \
        > /dev/null 2>&1 || {
        log_local "Failed to send Telegram alert"
        return 1
    }
}

send_discord() {
    local message="$1"
    
    if [[ -z "$DISCORD_WEBHOOK_URL" ]]; then
        log_local "Discord not configured"
        return 1
    fi
    
    curl -s -X POST "$DISCORD_WEBHOOK_URL" \
        -H "Content-Type: application/json" \
        -d "{\"content\": \"$message\"}" \
        --max-time 10 \
        > /dev/null 2>&1 || {
        log_local "Failed to send Discord alert"
        return 1
    }
}

send_slack() {
    local message="$1"
    
    if [[ -z "$SLACK_WEBHOOK_URL" ]]; then
        log_local "Slack not configured"
        return 1
    fi
    
    curl -s -X POST "$SLACK_WEBHOOK_URL" \
        -H "Content-Type: application/json" \
        -d "{\"text\": \"$message\"}" \
        --max-time 10 \
        > /dev/null 2>&1 || {
        log_local "Failed to send Slack alert"
        return 1
    }
}

send_webhook() {
    local message="$1"
    
    if [[ -z "$WEBHOOK_URL" ]]; then
        log_local "Webhook not configured"
        return 1
    fi
    
    local method="${WEBHOOK_METHOD:-POST}"
    
    curl -s -X "$method" "$WEBHOOK_URL" \
        -H "Content-Type: application/json" \
        -d "{\"alert\": \"$message\", \"timestamp\": \"$(date -Iseconds)\"}" \
        --max-time 10 \
        > /dev/null 2>&1 || {
        log_local "Failed to send webhook alert"
        return 1
    }
}

send_email() {
    local message="$1"
    
    if [[ -z "$EMAIL_TO" ]]; then
        log_local "Email not configured"
        return 1
    fi
    
    echo "$message" | mail -s "Security Alert" "$EMAIL_TO" 2>/dev/null || {
        log_local "Failed to send email alert"
        return 1
    }
}

send_alert() {
    local message="$1"
    
    # Always log locally
    echo "$message" >> /var/log/agent-security-alerts.log
    
    # Send via configured channel
    case "$ALERT_CHANNEL" in
        telegram)
            send_telegram "$message"
            ;;
        discord)
            send_discord "$message"
            ;;
        slack)
            send_slack "$message"
            ;;
        webhook)
            send_webhook "$message"
            ;;
        email)
            send_email "$message"
            ;;
        *)
            log_local "Unknown alert channel: $ALERT_CHANNEL"
            ;;
    esac
}

format_alert() {
    local severity="$1"
    local event="$2"
    local details="${3:-}"
    local timestamp
    timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    
    local icon="$ICON_INFO"
    [[ "$severity" == "WARNING" ]] && icon="$ICON_WARNING"
    [[ "$severity" == "CRITICAL" ]] && icon="$ICON_CRITICAL"
    
    cat << EOF
${icon} SECURITY ALERT: ${severity}

Event: ${event}
Time: ${timestamp}
Host: $(hostname)

${details}

Action Required:
Check logs: ausearch -ts today -k agent_${event// /_} | tail -20

_Agent Security Monitor_
EOF
}

# Main alerting logic
main() {
    # Check if piped input
    if [[ ! -t 0 ]]; then
        # Process piped audit events
        local event_data
        event_data=$(cat)
        
        # Parse audit event (simplified)
        if echo "$event_data" | grep -q "type=PATH.*name=.*\.env"; then
            send_alert "$(format_alert "CRITICAL" "Credential Access" "$(echo "$event_data" | head -5)")"
        elif echo "$event_data" | grep -q "type=PATH.*sshd_config"; then
            send_alert "$(format_alert "CRITICAL" "SSH Config Modified" "$(echo "$event_data" | head -5)")"
        elif echo "$event_data" | grep -q "type=SYSCALL.*setuid"; then
            send_alert "$(format_alert "WARNING" "Privilege Escalation" "$(echo "$event_data" | head -5)")"
        fi
        
        exit 0
    fi
    
    # CLI usage
    if [[ $# -lt 2 ]]; then
        echo "Usage: $0 <severity> <event> [details]"
        echo "   or: ausearch -ts today -k agent_credentials | $0"
        echo ""
        echo "Configure alerting channel in: $CONFIG_FILE"
        echo "Supported channels: telegram, discord, slack, webhook, email"
        exit 1
    fi
    
    local severity="$1"
    local event="$2"
    local details="${3:-No additional details}"
    
    # Filter by configured level
    if [[ "$ALERT_LEVEL" == "critical" && "$severity" != "CRITICAL" ]]; then
        log_local "Filtered: $severity $event (level=$ALERT_LEVEL)"
        exit 0
    fi
    
    local message
    message=$(format_alert "$severity" "$event" "$details")
    
    send_alert "$message"
    log_local "Alert sent via $ALERT_CHANNEL: $severity $event"
}

# Example usage
if [[ "${1:-}" == "--test" ]]; then
    echo "Testing alert system via $ALERT_CHANNEL..."
    format_alert "CRITICAL" "Test Alert" "This is a test of the agent security alerting system."
    exit 0
fi

main "$@"
```

### scripts/daily-briefing.sh

```shell
#!/bin/bash
# Daily Security Briefing for OpenClaw
# Run via cron: 0 8 * * * root /path/to/daily-briefing.sh

set -euo pipefail

CONFIG_FILE="$(dirname "$0")/../config/alerting.env"
[[ -f "$CONFIG_FILE" ]] && source "$CONFIG_FILE"

TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN:-}"
TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID:-}"

# Risk scoring weights
declare -A RISK_WEIGHTS=(
    ["credential_access"]=100
    ["ssh_config_change"]=90
    ["privilege_escalation"]=95
    ["failed_login"]=30
    ["permission_change"]=20
    ["firewall_change"]=80
    ["audit_tamper"]=100
    ["normal_activity"]=5
)

generate_report() {
    local date
    date=$(date '+%Y-%m-%d')
    
    # Collect metrics
    local cred_access
    cred_access=$(ausearch -ts today -k agent_credentials 2>/dev/null | grep -c 'type=PATH' || echo 0)
    
    local ssh_changes
    ssh_changes=$(ausearch -ts today -k agent_ssh_config 2>/dev/null | grep -c 'type=PATH' || echo 0)
    
    local failed_logins
    failed_logins=$(grep "Failed password" /var/log/auth.log 2>/dev/null | wc -l || echo 0)
    
    local successful_logins
    successful_logins=$(grep "Accepted publickey" /var/log/auth.log 2>/dev/null | wc -l || echo 0)
    
    local priv_esc
    priv_esc=$(ausearch -ts today -k agent_privesc 2>/dev/null | grep -c 'type=SYSCALL' || echo 0)
    
    local file_changes
    file_changes=$(ausearch -ts today -k agent_home 2>/dev/null | grep -c 'type=PATH' || echo 0)
    
    # Calculate risk score
    local risk_score=0
    ((risk_score += cred_access * RISK_WEIGHTS["credential_access"]))
    ((risk_score += ssh_changes * RISK_WEIGHTS["ssh_config_change"]))
    ((risk_score += failed_logins * RISK_WEIGHTS["failed_login"]))
    ((risk_score += priv_esc * RISK_WEIGHTS["privilege_escalation"]))
    
    # Normalize to 0-100 scale
    risk_score=$((risk_score > 100 ? 100 : risk_score))
    
    # Determine risk level
    local risk_level="🟢 LOW"
    [[ $risk_score -ge 30 ]] && risk_level="🟡 MEDIUM"
    [[ $risk_score -ge 60 ]] && risk_level="🟠 HIGH"
    [[ $risk_score -ge 80 ]] && risk_level="🔴 CRITICAL"
    
    # Generate briefing
    cat <> EOF
📊 *DAILY SECURITY BRIEFING*
*Date:* ${date}
*Status:* ${risk_level}

━━━━━━━━━━━━━━━━━━━━━━━
🛡️ *SECURITY SUMMARY*
━━━━━━━━━━━━━━━━━━━━━━━
🔐 Credential Access: ${cred_access}
📝 SSH Config Changes: ${ssh_changes}
🔑 SSH Keys Accessed: $(ausearch -ts today -k agent_ssh_keys 2>/dev/null | grep -c 'type=PATH' || echo 0)
🚪 Successful Logins: ${successful_logins}
🚫 Failed Logins: ${failed_logins}
🧱 Firewall Changes: $(ausearch -ts today -k agent_firewall 2>/dev/null | grep -c 'type=PATH' || echo 0)

━━━━━━━━━━━━━━━━━━━━━━━
⚡ *ACTIVITY SUMMARY*
━━━━━━━━━━━━━━━━━━━━━━━
🤖 Agent Directory Changes: ${file_changes}
⚠️ Privilege Escalation Attempts: ${priv_esc}
📁 Security Repo Changes: $(ausearch -ts today -k agent_security_repo 2>/dev/null | grep -c 'type=PATH' || echo 0)

━━━━━━━━━━━━━━━━━━━━━━━
📈 *RISK ASSESSMENT*
━━━━━━━━━━━━━━━━━━━━━━━
Score: ${risk_score}/100
Level: ${risk_level}

━━━━━━━━━━━━━━━━━━━━━━━
✅ *RECOMMENDED ACTIONS*
━━━━━━━━━━━━━━━━━━━━━━━
EOF
    
    # Add recommendations based on findings
    if [[ $cred_access -gt 0 ]]; then
        echo "⚠️ Review credential access: \`ausearch -ts today -k agent_credentials\`"
    fi
    
    if [[ $ssh_changes -gt 0 ]]; then
        echo "⚠️ Verify SSH changes: \`ausearch -ts today -k agent_ssh_config\`"
    fi
    
    if [[ $failed_logins -gt 5 ]]; then
        echo "⚠️ Multiple failed logins detected - check for brute force"
    fi
    
    if [[ $risk_score -lt 20 ]]; then
        echo "✓ All systems nominal. No action required."
    fi
    
    echo ""
    echo "_Next briefing: Tomorrow 08:00 CET_"
}

send_briefing() {
    local report
    report=$(generate_report)
    
    if [[ -z "$TELEGRAM_BOT_TOKEN" || -z "$TELEGRAM_CHAT_ID" ]]; then
        echo "$report" > /var/log/agent-daily-briefing.log
        echo "Briefing logged to /var/log/agent-daily-briefing.log (Telegram not configured)"
        return 0
    fi
    
    curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
        -d "chat_id=${TELEGRAM_CHAT_ID}" \
        -d "parse_mode=Markdown" \
        -d "text=${report}" \
        --max-time 30 \
        > /dev/null 2>&1 || {
        echo "$report" > /var/log/agent-daily-briefing.log
        echo "Failed to send Telegram, logged locally"
        return 1
    }
    
    echo "Briefing sent successfully"
}

# Main
main() {
    # Save to local log regardless
    generate_report > /var/log/agent-daily-briefing.log
    
    # Send via Telegram if configured
    if [[ -n "$TELEGRAM_BOT_TOKEN" && -n "$TELEGRAM_CHAT_ID" ]]; then
        send_briefing
    else
        cat /var/log/agent-daily-briefing.log
        echo ""
        echo "To enable Telegram delivery, configure $CONFIG_FILE"
    fi
}

main "$@"
```

### scripts/install.sh

```shell
#!/bin/bash
# VPS Security Hardening - Main Installation Script
# Usage: ./install.sh [--alerting]

set -euo pipefail

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_FILE="/tmp/vps-security-install.log"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log() {
    echo -e "${GREEN}[$(date +%H:%M:%S)]${NC} $1" | tee -a "$LOG_FILE"
}

warn() {
    echo -e "${YELLOW}[WARNING]${NC} $1" | tee -a "$LOG_FILE"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1" | tee -a "$LOG_FILE"
    exit 1
}

check_root() {
    if [[ $EUID -ne 0 ]]; then
        error "This script must be run as root"
    fi
}

check_os() {
    if [[ ! -f /etc/os-release ]]; then
        error "Cannot detect OS"
    fi
    
    source /etc/os-release
    if [[ "$ID" != "ubuntu" && "$ID" != "debian" ]]; then
        warn "This script is designed for Ubuntu/Debian. Proceed with caution."
        read -p "Continue anyway? (y/N) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    fi
}

backup_configs() {
    log "Creating backups..."
    
    BACKUP_DIR="/root/.openclaw/security-backups/$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$BACKUP_DIR"
    
    cp /etc/ssh/sshd_config "$BACKUP_DIR/" 2>/dev/null || true
    cp /etc/ufw/before.rules "$BACKUP_DIR/" 2>/dev/null || true
    cp /etc/audit/auditd.conf "$BACKUP_DIR/" 2>/dev/null || true
    
    echo "$BACKUP_DIR" > /tmp/vps-security-backup-dir
    log "Backups saved to: $BACKUP_DIR"
}

install_packages() {
    log "Installing required packages..."
    
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    
    PACKAGES="ufw auditd audispd-plugins unattended-upgrades fail2ban"
    
    for pkg in $PACKAGES; do
        if dpkg -l | grep -q "^ii  $pkg "; then
            log "  $pkg already installed"
        else
            log "  Installing $pkg..."
            apt-get install -y -qq "$pkg" || warn "Failed to install $pkg"
        fi
    done
    
    # Enable fail2ban for SSH protection
    systemctl enable fail2ban 2>/dev/null || warn "Could not enable fail2ban"
    systemctl start fail2ban 2>/dev/null || warn "Could not start fail2ban"
}

configure_ssh() {
    log "Configuring SSH..."
    
    SSH_PORT=${SSH_PORT:-6262}
    
    # Backup current config
    cp /etc/ssh/sshd_config /etc/ssh/sshd_config.bak.$(date +%s)
    
    # Add new settings (don't replace, append for safety)
    cat <> /etc/ssh/sshd_config

# Security hardening (added by vps-security-hardening)
Port $SSH_PORT
PermitRootLogin no
PasswordAuthentication no
MaxAuthTries 3
ClientAliveInterval 300
ClientAliveCountMax 2
X11Forwarding no
EOF
    
    # Test config
    if /usr/sbin/sshd -t; then
        systemctl restart sshd
        log "  SSH configured on port $SSH_PORT"
        log "  ⚠️  IMPORTANT: Test connection before closing this session!"
        log "     ssh -p $SSH_PORT root@<your-ip>"
    else
        error "SSH config test failed. Rolling back..."
        cp /etc/ssh/sshd_config.bak.* /etc/ssh/sshd_config
    fi
}

configure_ufw() {
    log "Configuring UFW firewall..."
    
    # Reset to safe defaults
    ufw --force reset
    ufw default deny incoming
    ufw default allow outgoing
    
    # Allow SSH on new port
    ufw allow ${SSH_PORT:-6262}/tcp comment 'SSH hardened'
    
    # Enable (will prompt if run interactively)
    ufw --force enable
    
    log "  UFW enabled, SSH on port ${SSH_PORT:-6262} allowed"
}

configure_auditd() {
    log "Configuring auditd..."
    
    # Install rules
    cp "$SKILL_DIR/rules/audit.rules" /etc/audit/rules.d/agent-security.rules
    
    # Set log limits
    sed -i 's/^max_log_file = .*/max_log_file = 8/' /etc/audit/auditd.conf
    sed -i 's/^num_logs = .*/num_logs = 5/' /etc/audit/auditd.conf
    
    # Restart
    systemctl enable auditd
    systemctl restart auditd
    
    # Load rules
    /usr/sbin/auditctl -R /etc/audit/rules.d/agent-security.rules 2>/dev/null || \
        warn "Some audit rules already exist, continuing..."
    
    log "  Auditd configured with 8MB × 5 logs max"
}

disable_unnecessary_services() {
    log "Disabling unnecessary services..."
    
    # CUPS (printing) - not needed on VPS
    if systemctl is-active --quiet cups 2>/dev/null; then
        systemctl stop cups 2>/dev/null || true
        systemctl disable cups 2>/dev/null || true
        log "  CUPS (printing) stopped and disabled"
    fi
    
    # Other potentially unnecessary services
    # (users can customize this section)
    
    log "  Unnecessary services disabled"
}

configure_autoupdates() {
    log "Configuring automatic updates..."
    
    systemctl enable unattended-upgrades
    systemctl start unattended-upgrades
    
    log "  Automatic updates enabled"
}

setup_cron() {
    log "Setting up cron jobs..."
    
    cat > /etc/cron.d/agent-security <> 'EOF'
# VPS Security Hardening - Automated Tasks

# Daily briefing at 08:00
0 8 * * * root $SKILL_DIR/scripts/daily-briefing.sh

# Log size check every 6 hours
0 */6 * * * root $SKILL_DIR/scripts/audit-log-monitor.sh

# Weekly security report (Sundays)
0 9 * * 0 root $SKILL_DIR/scripts/weekly-report.sh
EOF
    
    chmod 644 /etc/cron.d/agent-security
    log "  Cron jobs installed"
}

verify_installation() {
    log "Verifying installation..."
    
    echo ""
    echo "=== VERIFICATION REPORT ==="
    echo ""
    
    # SSH
    echo -n "SSH on port ${SSH_PORT:-6262}: "
    if ss -tulnp | grep -q ':${SSH_PORT:-6262}.*sshd'; then
        echo -e "${GREEN}✓ OK${NC}"
    else
        echo -e "${RED}✗ FAILED${NC}"
    fi
    
    # UFW
    echo -n "UFW active: "
    if ufw status | grep -q "Status: active"; then
        echo -e "${GREEN}✓ OK${NC}"
    else
        echo -e "${RED}✗ FAILED${NC}"
    fi
    
    # Auditd
    echo -n "Auditd running: "
    if systemctl is-active --quiet auditd; then
        echo -e "${GREEN}✓ OK${NC}"
    else
        echo -e "${RED}✗ FAILED${NC}"
    fi
    
    # Auto-updates
    echo -n "Auto-updates: "
    if systemctl is-active --quiet unattended-upgrades; then
        echo -e "${GREEN}✓ OK${NC}"
    else
        echo -e "${RED}✗ FAILED${NC}"
    fi
    
    echo ""
    echo "==========================="
}

show_summary() {
    echo ""
    echo "╔════════════════════════════════════════════════╗"
    echo "║   VPS SECURITY HARDENING COMPLETE              ║"
    echo "╚════════════════════════════════════════════════╝"
    echo ""
    echo "Next steps:"
    echo "  1. 🧪 TEST SSH: ssh -p ${SSH_PORT:-6262} root@<your-ip>"
    echo "  2. 📋 Review:   $SKILL_DIR/docs/SECURITY.md"
    echo "  3. 🚨 Alerts:   Edit $SKILL_DIR/config/alerting.env"
    echo ""
    echo "⚠️  KEEP THIS SESSION OPEN until SSH test succeeds!"
    echo ""
    echo "Backup location: $(cat /tmp/vps-security-backup-dir 2>/dev/null || echo 'Unknown')"
    echo "Log file: $LOG_FILE"
    echo ""
}

# Main
main() {
    echo "╔════════════════════════════════════════════════╗"
    echo "║   VPS SECURITY HARDENING INSTALLER             ║"
    echo "║   For OpenClaw AI Agents                       ║"
    echo "╚════════════════════════════════════════════════╝"
    echo ""
    
    check_root
    check_os
    backup_configs
    install_packages
    disable_unnecessary_services
    configure_ssh
    configure_ufw
    configure_auditd
    configure_autoupdates
    setup_cron
    verify_installation
    show_summary
}

main "$@"
```

### scripts/rollback-ssh.sh

```shell
#!/bin/bash
# Emergency SSH Rollback Script - SAFE VERSION
# Usage: ./rollback-ssh.sh
# Only resets SSH port to 22, keeps key-only authentication

set -euo pipefail

RED='\033[0;31m'
YELLOW='\033[1;33m'
GREEN='\033[0;32m'
NC='\033[0m'

echo -e "${RED}╔════════════════════════════════════════════════╗${NC}"
echo -e "${RED}║   EMERGENCY SSH PORT ROLLBACK (SAFE)           ║${NC}"
echo -e "${RED}╚════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${YELLOW}WARNING:${NC} This will:"
echo "  1. Restore SSH to port 22"
echo "  2. KEEP key-only authentication (passwords stay disabled)"
echo "  3. KEEP root login disabled"
echo ""
echo "This is safer than full rollback but still reduces security."
echo ""

read -p "Are you sure? Type 'ROLLBACK' to confirm: " confirm
if [[ "$confirm" != "ROLLBACK" ]]; then
    echo "Cancelled."
    exit 1
fi

echo ""
echo "Creating backup of current config..."
cp /etc/ssh/sshd_config /etc/ssh/sshd_config.rollback.$(date +%s)

echo "Resetting SSH port to 22 (keeping key-only auth)..."

# Only remove Port setting, keep everything else
sed -i '/^Port /d' /etc/ssh/sshd_config

# Add Port 22
if ! grep -q "^Port 22" /etc/ssh/sshd_config; then
    echo "Port 22" >> /etc/ssh/sshd_config
fi

echo "Testing configuration..."
if /usr/sbin/sshd -t; then
    echo -e "${GREEN}✓ Config valid${NC}"
else
    echo -e "${RED}✗ Config test failed!${NC}"
    echo "Restoring from backup..."
    cp /etc/ssh/sshd_config.bak.* /etc/ssh/sshd_config 2>/dev/null || true
    exit 1
fi

echo "Restarting SSH..."
systemctl restart sshd

echo "Updating firewall..."
ufw allow 22/tcp comment 'SSH port rollback' || true

echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║   PORT ROLLBACK COMPLETE                       ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════╝${NC}"
echo ""
echo "SSH is now accessible on port 22."
echo "Key-only authentication is still REQUIRED."
echo ""
echo "Test with: ssh -p 22 root@your-server-ip"
echo ""
echo "To re-harden: SSH_PORT=your_port ./scripts/install.sh"
echo "Backup saved to: /etc/ssh/sshd_config.rollback.*"
```

### scripts/verify.sh

```shell
#!/bin/bash
# Verify VPS Security Hardening Installation
# Usage: ./verify.sh

set -euo pipefail

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

PASS=0
FAIL=0
WARN=0

check() {
    local name="$1"
    local command="$2"
    
    if eval "$command" > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC} $name"
        ((PASS++))
        return 0
    else
        echo -e "${RED}✗${NC} $name"
        ((FAIL++))
        return 1
    fi
}

warn() {
    local name="$1"
    echo -e "${YELLOW}⚠${NC} $name"
    ((WARN++))
}

echo "╔════════════════════════════════════════════════╗"
echo "║   VPS SECURITY HARDENING VERIFICATION          ║"
echo "╚════════════════════════════════════════════════╝"
echo ""

echo "=== SSH CONFIGURATION ==="
SSH_PORT=${SSH_PORT:-$(grep "^Port " /etc/ssh/sshd_config | tail -1 | awk '{print $2}')}
SSH_PORT=${SSH_PORT:-22}
check "SSH running on port $SSH_PORT" "ss -tulnp | grep -q ':$SSH_PORT.*sshd'"
check "Password authentication disabled" "grep -q 'PasswordAuthentication no' /etc/ssh/sshd_config"
check "Root login disabled" "grep -q 'PermitRootLogin no' /etc/ssh/sshd_config"
check "Max auth tries configured" "grep -q 'MaxAuthTries' /etc/ssh/sshd_config"

echo ""
echo "=== FIREWALL (UFW) ==="
check "UFW installed" "which ufw"
check "UFW active" "ufw status | grep -q 'Status: active'"
check "UFW allows SSH port" "ufw status | grep -q 'SSH hardened'"
check "UFW denies incoming by default" "ufw status verbose | grep -q 'Default: deny (incoming)'"

echo ""
echo "=== AUDIT LOGGING ==="
check "Auditd installed" "which auditd"
check "Auditd running" "systemctl is-active --quiet auditd"
check "Audit rules loaded" "auditctl -l | grep -q agent_home"
check "Custom rules file exists" "test -f /etc/audit/rules.d/agent-security.rules"

echo ""
echo "=== AUTO-UPDATES ==="
check "Unattended-upgrades installed" "which unattended-upgrade"
check "Unattended-upgrades running" "systemctl is-active --quiet unattended-upgrades"

echo ""
echo "=== FAIL2BAN ==="
check "Fail2ban installed" "which fail2ban-server"
check "Fail2ban running" "systemctl is-active --quiet fail2ban"

echo ""
echo "=== CREDENTIAL SECURITY ==="
# Check credential file permissions (customize paths as needed)
CRED_PATHS=(
    "/root/.openclaw/.env"
    "/root/.env"
)
CRED_SECURE=0
for path in "${CRED_PATHS[@]}"; do
    if [[ -f "$path" ]]; then
        perms=$(stat -c "%a" "$path" 2>/dev/null || echo "000")
        if [[ "$perms" == "600" ]]; then
            ((CRED_SECURE++))
        fi
    fi
done

if [[ $CRED_SECURE -gt 0 ]]; then
    check "Credential file permissions (600)" "true"
else
    warn "No credential files found with secure permissions (600)"
fi

echo ""
echo "=== CRON JOBS ==="
check "Security cron installed" "test -f /etc/cron.d/agent-security"

echo ""
echo "=== RESOURCE USAGE ==="
AUDIT_SIZE=$(du -sm /var/log/audit/ 2>/dev/null | cut -f1)
if [[ $AUDIT_SIZE -lt 100 ]]; then
    check "Audit log size (${AUDIT_SIZE}MB)" "true"
else
    warn "Audit log size large (${AUDIT_SIZE}MB)"
fi

echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║   VERIFICATION COMPLETE                        ║"
echo "╚════════════════════════════════════════════════╝"
echo ""
echo "Results: ${GREEN}$PASS passed${NC}, ${RED}$FAIL failed${NC}, ${YELLOW}$WARN warnings${NC}"
echo ""

if [[ $FAIL -eq 0 ]]; then
    echo -e "${GREEN}✓ All critical checks passed!${NC}"
    exit 0
else
    echo -e "${RED}✗ Some checks failed. Review output above.${NC}"
    exit 1
fi
```

### scripts/weekly-report.sh

```shell
#!/bin/bash
# Weekly Security Report - Comprehensive weekly summary
# Called by cron weekly

REPORT_FILE="/tmp/weekly-security-report.txt"
ALERT_CONFIG="$(dirname "$0")/../config/alerting.env"

echo "Weekly Security Report - $(date '+%Y-%m-%d')" > "$REPORT_FILE"
echo "==============================================" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Summary of week's events
echo "Security Events This Week:" >> "$REPORT_FILE"
echo "-------------------------" >> "$REPORT_FILE"
ausearch -ts this-week -k agent_ -i 2>/dev/null | tail -50 >> "$REPORT_FILE"

echo "" >> "$REPORT_FILE"
echo "Failed SSH Attempts:" >> "$REPORT_FILE"
echo "-------------------" >> "$REPORT_FILE"
grep "Failed password" /var/log/auth.log 2>/dev/null | tail -20 >> "$REPORT_FILE" || echo "No failed attempts logged" >> "$REPORT_FILE"

echo "" >> "$REPORT_FILE"
echo "UFW Status:" >> "$REPORT_FILE"
echo "----------" >> "$REPORT_FILE"
sudo ufw status numbered 2>/dev/null >> "$REPORT_FILE" || echo "UFW not active" >> "$REPORT_FILE"

# Send report if configured
if [ -f "$ALERT_CONFIG" ]; then
    source "$ALERT_CONFIG"
    if [ -n "$TELEGRAM_BOT_TOKEN" ] && [ -n "$TELEGRAM_CHAT_ID" ]; then
        curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
            -d chat_id="${TELEGRAM_CHAT_ID}" \
            -d text="$(cat $REPORT_FILE | head -100)" \
            -d parse_mode="HTML" 2>/dev/null
    fi
fi

rm -f "$REPORT_FILE"
exit 0
```

