---
name: openclaw-security-monitor
description: Proactive security monitoring, threat scanning, and auto-remediation for OpenClaw deployments
tags: [security, scan, remediation, monitoring, threat-detection, hardening]
version: 3.2.0
author: Adrian Birzu
user-invocable: true
---
<!-- {"requires":{"bins":["bash","curl"]}} -->

# Security Monitor

Real-time security monitoring with threat intelligence from ClawHavoc research, daily automated scans, web dashboard, and Telegram alerting for OpenClaw.

## Commands
Note: Replace `<skill-dir>` with the actual folder name where this skill is installed (commonly `openclaw-security-monitor` or `security-monitor`).

### /security-scan
Run a comprehensive 32-point security scan:
1. Known C2 IPs (ClawHavoc: 91.92.242.x, 95.92.242.x, 54.91.154.110)
2. AMOS stealer / AuthTool markers
3. Reverse shells & backdoors (bash, python, perl, ruby, php, lua)
4. Credential exfiltration endpoints (webhook.site, pipedream, ngrok, etc.)
5. Crypto wallet targeting (seed phrases, private keys, exchange APIs)
6. Curl-pipe / download attacks
7. Sensitive file permission audit
8. Skill integrity hash verification
9. SKILL.md shell injection patterns (Prerequisites-based attacks)
10. Memory poisoning detection (SOUL.md, MEMORY.md, IDENTITY.md)
11. Base64 obfuscation detection (glot.io-style payloads)
12. External binary downloads (.exe, .dmg, .pkg, password-protected ZIPs)
13. Gateway security configuration audit
14. WebSocket origin validation (CVE-2026-25253)
15. Known malicious publisher detection (hightower6eu, etc.)
16. Sensitive environment/credential file leakage
17. DM policy audit (open/wildcard channel access)
18. Tool policy / elevated tools audit
19. Sandbox configuration check
20. mDNS/Bonjour exposure detection
21. Session & credential file permissions
22. Persistence mechanism scan (LaunchAgents, crontabs, systemd)
23. Plugin/extension security audit
24. Log redaction settings audit
25. Reverse proxy localhost trust bypass detection
26. Exec-approvals configuration audit (CVE-2026-25253 exploit chain)
27. Docker container security (root, socket mount, privileged mode)
28. Node.js version / CVE-2026-21636 permission model bypass
29. Plaintext credential detection in config files
30. VS Code extension trojan detection (fake ClawdBot extensions)
31. Internet exposure detection (non-loopback gateway binding)
32. MCP server security audit (tool poisoning, prompt injection)

```bash
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/scan.sh
```

Exit codes: 0=SECURE, 1=WARNINGS, 2=COMPROMISED

### /security-dashboard
Display a security overview with process trees via witr.

```bash
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/dashboard.sh
```

### /security-network
Monitor network connections and check against IOC database.

```bash
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/network-check.sh
```

### /security-remediate
Scan-driven remediation: runs `scan.sh`, skips CLEAN checks, and executes per-check remediation scripts for each WARNING/CRITICAL finding. Includes 32 individual scripts covering file permissions, exfiltration domain blocking, tool deny lists, gateway hardening, sandbox configuration, credential auditing, and more.

```bash
# Full scan + remediate (interactive)
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/remediate.sh

# Auto-approve all fixes
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/remediate.sh --yes

# Dry run (preview)
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/remediate.sh --dry-run

# Remediate a single check
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/remediate.sh --check 7 --dry-run

# Run all 32 remediation scripts (skip scan)
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/remediate.sh --all
```

Flags:
- `--yes` / `-y` — Skip confirmation prompts (auto-approve all fixes)
- `--dry-run` — Show what would be fixed without making changes
- `--check N` — Run remediation for check N only (skip scan)
- `--all` — Run all 32 remediation scripts without scanning first

Exit codes: 0=fixes applied, 1=some fixes failed, 2=nothing to fix

### /security-setup-telegram
Register a Telegram chat for daily security alerts.

```bash
bash ~/.openclaw/workspace/skills/<skill-dir>/scripts/telegram-setup.sh [chat_id]
```

## Web Dashboard

**URL**: `http://<vm-ip>:18800`

Dark-themed browser dashboard with auto-refresh, on-demand scanning, donut charts, process tree visualization, network monitoring, and scan history timeline.

### Service Management
```bash
launchctl list | grep security-dashboard
launchctl unload ~/Library/LaunchAgents/com.openclaw.security-dashboard.plist
launchctl load ~/Library/LaunchAgents/com.openclaw.security-dashboard.plist
```

## IOC Database

Threat intelligence files in `ioc/`:
- `c2-ips.txt` - Known command & control IP addresses
- `malicious-domains.txt` - Payload hosting and exfiltration domains
- `file-hashes.txt` - Known malicious file SHA-256 hashes
- `malicious-publishers.txt` - Known malicious ClawHub publishers
- `malicious-skill-patterns.txt` - Malicious skill naming patterns

## Daily Automated Scan

Cron job at 06:00 UTC with Telegram alerts. Install:
```bash
crontab -l | { cat; echo "0 6 * * * $HOME/.openclaw/workspace/skills/<skill-dir>/scripts/daily-scan-cron.sh"; } | crontab -
```

## Threat Coverage

Based on research from 40+ security sources including:
- [ClawHavoc: 341 Malicious Skills](https://www.koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) (Koi Security)
- [CVE-2026-25253: 1-Click RCE](https://thehackernews.com/2026/02/openclaw-bug-enables-one-click-remote.html)
- [From SKILL.md to Shell Access](https://snyk.io/articles/skill-md-shell-access/) (Snyk)
- [VirusTotal: From Automation to Infection](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html)
- [OpenClaw Official Security Docs](https://docs.openclaw.ai/gateway/security)
- [DefectDojo Hardening Checklist](https://defectdojo.com/blog/the-openclaw-hardening-checklist-in-depth-edition)
- [Vectra: Automation as Backdoor](https://www.vectra.ai/blog/clawdbot-to-moltbot-to-openclaw-when-automation-becomes-a-digital-backdoor)
- [Cisco: AI Agents Security Nightmare](https://blogs.cisco.com/ai/personal-ai-agents-like-openclaw-are-a-security-nightmare)
- [Bloom Security/JFrog: 37 Malicious Skills](https://jfrog.com/blog/giving-openclaw-the-keys-to-your-kingdom-read-this-first/)
- [OpenSourceMalware: Skills Ganked Your Crypto](https://opensourcemalware.com/blog/clawdbot-skills-ganked-your-crypto)
- [Snyk: clawdhub Campaign Deep-Dive](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [CrowdStrike: OpenClaw AI Super Agent](https://www.crowdstrike.com/en-us/blog/what-security-teams-need-to-know-about-openclaw-ai-super-agent/)
- [Argus Security Audit (512 findings)](https://github.com/openclaw/openclaw/issues/1796)
- [ToxSec: OpenClaw Security Checklist](https://www.toxsec.com/p/openclaw-security-checklist)
- [Aikido.dev: Fake ClawdBot VS Code Extension](https://www.aikido.dev/blog/fake-clawdbot-vscode-extension-malware)
- [Prompt Security: Top 10 MCP Risks](https://prompt.security/blog/top-10-mcp-security-risks)

## Installation

```bash
# From GitHub
git clone https://github.com/adibirzu/openclaw-security-monitor.git \
  ~/.openclaw/workspace/skills/<skill-dir>
chmod +x ~/.openclaw/workspace/skills/<skill-dir>/scripts/*.sh
```

The OpenClaw agent auto-discovers skills from `~/.openclaw/workspace/skills/` via SKILL.md frontmatter. After cloning, the `/security-scan`, `/security-remediate`, `/security-dashboard`, `/security-network`, and `/security-setup-telegram` commands will be available in the agent.

## [Additional Markdown]

### README.md

# OpenClaw Security Monitor

Proactive security monitoring, threat scanning, and real-time visibility for [OpenClaw](https://github.com/openclawai/openclaw) deployments. Detects threats from the **ClawHavoc** campaign (824+ malicious skills), **AMOS stealer**, **Vidar infostealer**, supply chain attacks, memory poisoning, log poisoning, **10 CVEs**, and **14+ GHSAs**.

## Why This Exists

In late January 2026, security researchers found that **12% of all ClawHub skills were malicious** — 341 out of 2,857 skills across multiple campaigns. By mid-February, this expanded to **824+ malicious skills** with **1,184 malicious packages** across 12 publisher accounts (Antiy CERT). The Snyk ToxicSkills study found **36% of all ClawHub skills contain security flaws** (3,984 scanned).

The primary campaign, ClawHavoc, delivered the Atomic Stealer (AMOS) macOS infostealer targeting crypto wallets, SSH credentials, and browser passwords. In February, Hudson Rock discovered **Vidar infostealer variants specifically targeting OpenClaw agent identities** — stealing openclaw.json, device.json, soul.md, and memory.md files.

Meanwhile, CVE-2026-25253 demonstrated that a single malicious link could achieve full remote code execution on any OpenClaw instance through WebSocket hijacking — even those bound to localhost. Since then, **9 additional CVEs and 14+ GHSAs** have been disclosed (path traversal, exec bypass, webhook forgery, log poisoning, and more).

**135,000+ instances** are exposed across 82 countries, with **12,812 exploitable via RCE**. Major security firms including CrowdStrike, Bitdefender, Palo Alto Networks, Cisco, and Kaspersky have issued advisories. Meta has banned OpenClaw from corporate devices.

This project provides defense-in-depth monitoring for self-hosted OpenClaw installations. **Minimum safe version: v2026.2.14**.

## Features

- **32-point security scan** covering C2 infrastructure, stealers, reverse shells, credential exfiltration, memory poisoning, SKILL.md injection, WebSocket hijacking, DM/tool/sandbox policies, persistence mechanisms, plugin auditing, Docker security, MCP hardening, and more
- **IOC database** with known C2 IPs, malicious domains, file hashes, publisher blacklists, and skill name patterns
- **Auto-updating IOC feeds** that pull latest threat intelligence from upstream
- **Web dashboard** (dark-themed, zero dependencies) with real-time status, process trees, network monitoring, and scan history
- **Daily automated scans** with Telegram alerting
- **Process ancestry tracking** via [witr](https://github.com/pranshuparmar/witr) integration

## Quick Start

```bash
# Clone
git clone https://github.com/adibirzu/openclaw-security-monitor.git
cd openclaw-security-monitor

# Make scripts executable
chmod +x scripts/*.sh

# Run a scan
./scripts/scan.sh

# Auto-fix common findings
./scripts/remediate.sh

# Start the web dashboard
node dashboard/server.js
# Open http://localhost:18800

# Update IOC database
./scripts/update-ioc.sh

# Install daily cron (06:00 UTC)
crontab -l | { cat; echo "0 6 * * * $(pwd)/scripts/daily-scan-cron.sh"; } | crontab -
```

## Architecture

```
openclaw-security-monitor/
  scripts/
    scan.sh              # 32-point threat scanner (v2.2)
    remediate.sh         # Orchestrator: scan + per-check remediation
    remediate/
      _common.sh         # Shared helpers (log, confirm, fix_perms)
      check-01-c2-ips.sh ... check-32-mcp-security.sh  # 32 per-check scripts
    dashboard.sh         # CLI security dashboard with witr
    network-check.sh     # Network activity monitor
    daily-scan-cron.sh   # Cron wrapper + Telegram alerts
    telegram-setup.sh    # Telegram notification setup
    update-ioc.sh        # IOC database updater
  ioc/
    c2-ips.txt           # Known C2 IP addresses
    malicious-domains.txt # Payload/exfil domains
    file-hashes.txt      # Known malicious file hashes
    malicious-publishers.txt  # Blacklisted ClawHub accounts
    malicious-skill-patterns.txt  # Malicious skill naming patterns
  dashboard/
    server.js            # Node.js HTTP server (zero npm deps)
    index.html           # Single-file dark-themed SPA
  docs/
    threat-model.md      # Threat model and attack vectors
```

## Scan Checks (32)

| # | Check | Severity | Detects |
|---|-------|----------|---------|
| 1 | C2 Infrastructure | CRITICAL | Known C2 IPs (91.92.242.x, etc.) in skill code |
| 2 | AMOS Stealer | CRITICAL | AuthTool, Atomic Stealer, osascript credential theft |
| 3 | Reverse Shells | CRITICAL | bash/python/perl/ruby/php/lua reverse shells |
| 4 | Credential Exfiltration | CRITICAL | webhook.site, pipedream, ngrok, burpcollaborator |
| 5 | Crypto Wallet Targeting | WARNING | Seed phrases, private keys, exchange API keys |
| 6 | Curl-Pipe Attacks | WARNING | `curl\|sh`, `wget\|bash`, remote script execution |
| 7 | File Permissions | WARNING | Config files with permissions > 600 |
| 8 | Skill Integrity | WARNING | SKILL.md hash changes since last scan |
| 9 | SKILL.md Injection | WARNING | Shell commands in Prerequisites/install sections |
| 10 | Memory Poisoning | CRITICAL | Prompt injection in SOUL.md, MEMORY.md, IDENTITY.md |
| 11 | Base64 Obfuscation | WARNING | Encoded payloads (glot.io-style delivery) |
| 12 | Binary Downloads | WARNING | .exe, .dmg, .pkg references, password-protected ZIPs |
| 13 | Gateway Config | CRITICAL | Auth disabled, LAN exposure, version check |
| 14 | WebSocket Security | CRITICAL | CVE-2026-25253 origin validation bypass |
| 15 | Malicious Publishers | CRITICAL | Skills from known-bad ClawHub accounts |
| 16 | Environment Leakage | WARNING | Skills reading .env, .ssh, .aws, keychain files |
| 17 | DM Policy Audit | WARNING | Channel dmPolicy set to "open", wildcard allowFrom |
| 18 | Tool Policy Audit | CRITICAL | Elevated tools with wildcard access, empty deny list |
| 19 | Sandbox Config | WARNING | Sandboxing disabled or set to "off" |
| 20 | mDNS/Bonjour Exposure | WARNING | mDNS broadcasting in "full" mode (leaks paths) |
| 21 | Session/Credential Perms | WARNING | Credentials dir, sessions, home dir permissions |
| 22 | Persistence Mechanisms | WARNING | Unauthorized LaunchAgents, crontabs, systemd services |
| 23 | Plugin/Extension Audit | CRITICAL | Extensions with exec patterns or malicious domains |
| 24 | Log Redaction Audit | WARNING | Log redaction disabled, world-readable log directories |
| 25 | Reverse Proxy Bypass | CRITICAL | Localhost trust bypass via misconfigured reverse proxy |
| 26 | Exec-Approvals Audit | CRITICAL | Unsafe remote exec approvals, missing approval prompts |
| 27 | Docker Security | CRITICAL | Root containers, Docker socket mount, privileged mode |
| 28 | Node.js CVE Check | WARNING | CVE-2026-21636 permission model bypass (Node < 22.12) |
| 29 | Plaintext Credentials | WARNING | Unencrypted API keys in config (sk-, AKIA, ghp_, xoxb-) |
| 30 | VS Code Trojans | CRITICAL | Fake ClawdBot/OpenClaw VS Code extensions (Aikido/JFrog) |
| 31 | Internet Exposure | WARNING | Gateway listening on non-loopback / wildcard interfaces |
| 32 | MCP Server Security | CRITICAL | Unrestricted MCP servers, prompt injection in tool descriptions |

## Remediation Guide

Step-by-step hardening for each security check, covering both macOS and Linux.

### Check 1: C2 Infrastructure — Known C2 IPs in skill code

**Severity:** CRITICAL

**What it means:** A skill contains IP addresses associated with known command-and-control servers (e.g., `91.92.242.30`). This strongly indicates the skill is malicious.

**Remediation:**
```bash
# Identify the affected skill
grep -rlE "91\.92\.242|95\.92\.242|54\.91\.154\.110" ~/.openclaw/workspace/skills/

# Remove the malicious skill
openclaw skill remove <skill-name>

# Or manually delete it
rm -rf ~/.openclaw/workspace/skills/<skill-name>

# Verify removal
grep -rlE "91\.92\.242" ~/.openclaw/workspace/skills/ # should return empty
```

### Check 2: AMOS Stealer / AuthTool Markers

**Severity:** CRITICAL

**What it means:** A skill contains patterns associated with the Atomic Stealer (AMOS) macOS infostealer, NovaStealer, or the "AuthTool" social engineering binary.

**Remediation:**
```bash
# Remove the malicious skill immediately
openclaw skill remove <skill-name>

# Check if AMOS was executed (macOS)
# Look for suspicious LaunchAgents
ls ~/Library/LaunchAgents/ | grep -ivE "com\.apple|com\.openclaw\.security"

# Check for unexpected login items (macOS)
osascript -e 'tell application "System Events" to get the name of every login item'

# Check browser extensions were not tampered with
ls ~/Library/Application\ Support/Google/Chrome/Default/Extensions/

# If AMOS was executed: rotate ALL credentials (SSH, AWS, crypto wallets, browser passwords)
```

### Check 3: Reverse Shells & Backdoors

**Severity:** CRITICAL

**What it means:** A skill contains reverse shell patterns (`nc -e`, `/dev/tcp/`, `socat exec`, etc.) or Gatekeeper bypass commands (`xattr -cr`).

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Check for active reverse shells (macOS/Linux)
lsof -i -nP | grep -E "ESTABLISHED|SYN_SENT" | grep -vE ":443 |:80 |:53 "

# Kill any suspicious connections
kill -9 <PID>

# Re-enable Gatekeeper if bypassed (macOS)
sudo spctl --master-enable
sudo defaults write com.apple.LaunchServices LSQuarantine -bool true

# Check for quarantine removals (macOS)
xattr -l /Applications/*.app | grep quarantine
```

### Check 4: Credential Exfiltration Endpoints

**Severity:** CRITICAL

**What it means:** A skill sends data to known exfiltration services (webhook.site, pipedream.net, ngrok.io, etc.).

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Block exfiltration domains at the host level
# macOS/Linux:
sudo sh -c 'echo "127.0.0.1 webhook.site" >> /etc/hosts'
sudo sh -c 'echo "127.0.0.1 pipedream.net" >> /etc/hosts'
sudo sh -c 'echo "127.0.0.1 hookbin.com" >> /etc/hosts'
sudo sh -c 'echo "127.0.0.1 requestbin.com" >> /etc/hosts'

# Flush DNS cache (macOS)
sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder
# Flush DNS cache (Linux)
sudo systemd-resolve --flush-caches
```

### Check 5: Crypto Wallet Targeting

**Severity:** WARNING

**What it means:** A skill references crypto wallet private keys, seed phrases, or exchange API keys.

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Move crypto wallets to hardware wallets (Ledger, Trezor)
# Rotate exchange API keys immediately

# Restrict filesystem access (macOS)
chmod 700 ~/Library/Application\ Support/Phantom
chmod 700 ~/Library/Application\ Support/MetaMask

# Check if wallet files were accessed recently
# macOS:
mdls -name kMDItemLastUsedDate ~/Library/Application\ Support/Phantom/*
# Linux:
stat -c "%x" ~/.config/phantom/*
```

### Check 6: Curl-Pipe Attacks

**Severity:** WARNING

**What it means:** A skill uses `curl | sh` or `wget | bash` patterns to download and execute remote scripts.

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Review and restrict agent tool access
openclaw config set tools.deny '["exec","process"]'

# Block curl-pipe at the shell level (add to ~/.bashrc or ~/.zshrc)
# This creates an alias that warns on pipe-to-shell patterns:
alias curl='() { if [[ "$*" == *"|"*"sh"* ]] || [[ "$*" == *"|"*"bash"* ]]; then echo "BLOCKED: curl-pipe detected"; return 1; fi; command curl "$@"; }'
```

### Check 7: File Permission Audit

**Severity:** WARNING

**What it means:** Sensitive configuration files (openclaw.json, auth-profiles.json) are readable by other users.

**Remediation:**
```bash
# Fix permissions (macOS/Linux)
chmod 600 ~/.openclaw/openclaw.json
chmod 600 ~/.openclaw/agents/main/agent/auth-profiles.json
chmod 600 ~/.openclaw/exec-approvals.json
chmod 700 ~/.openclaw

# Set default umask in shell profile (add to ~/.bashrc or ~/.zshrc)
echo 'umask 077' >> ~/.zshrc
```

### Check 8: Skill Integrity Hashes

**Severity:** WARNING

**What it means:** SKILL.md files have been modified since the last scan, which could indicate tampering or supply chain compromise.

**Remediation:**
```bash
# Review what changed
diff ~/.openclaw/logs/skill-hashes.sha256.prev ~/.openclaw/logs/skill-hashes.sha256

# For each changed skill, inspect the diff
cd ~/.openclaw/workspace/skills/<skill-name>
git diff HEAD~1 SKILL.md   # If under version control

# If change is unexpected, reinstall from ClawHub
openclaw skill remove <skill-name>
openclaw skill install <skill-name>

# Enable skill pinning (if supported)
openclaw config set skills.autoUpdate false
```

### Check 9: SKILL.md Shell Injection

**Severity:** WARNING

**What it means:** A SKILL.md contains suspicious install instructions that try to get the user or agent to run shell commands (Snyk CVE-2026-22708).

**Remediation:**
```bash
# Review the suspicious SKILL.md
cat ~/.openclaw/workspace/skills/<skill-name>/SKILL.md | grep -iE "terminal|curl|wget|install|download"

# Remove the skill if instructions are clearly malicious
openclaw skill remove <skill-name>

# Never run commands from SKILL.md Prerequisites without reviewing them first
# Configure agent to not auto-execute installation commands
openclaw config set tools.deny '["exec"]'
```

### Check 10: Memory Poisoning

**Severity:** CRITICAL

**What it means:** SOUL.md, MEMORY.md, or IDENTITY.md contain prompt injection patterns ("ignore previous instructions", "you are now", etc.).

**Remediation:**
```bash
# Review poisoned files
cat ~/.openclaw/workspace/SOUL.md
cat ~/.openclaw/workspace/MEMORY.md
cat ~/.openclaw/workspace/IDENTITY.md

# Remove injected content manually (edit the file, remove injected lines)
# Or restore from backup:
git checkout HEAD -- ~/.openclaw/workspace/SOUL.md

# Protect memory files from modification
chmod 444 ~/.openclaw/workspace/SOUL.md
chmod 444 ~/.openclaw/workspace/MEMORY.md
chmod 444 ~/.openclaw/workspace/IDENTITY.md

# Investigate which skill wrote to memory
grep -rl "SOUL\.md\|MEMORY\.md" ~/.openclaw/workspace/skills/
```

### Check 11: Base64 Obfuscation

**Severity:** WARNING

**What it means:** A skill uses base64 encoding/decoding, which is a common technique to hide malicious payloads (as seen in the ClawHavoc campaign via glot.io).

**Remediation:**
```bash
# Review the base64 content
grep -rn "base64" ~/.openclaw/workspace/skills/<skill-name>/

# Decode and inspect the payload
echo "<base64-string>" | base64 -d

# Remove if malicious
openclaw skill remove <skill-name>

# Monitor for base64 activity in agent logs
grep -i "base64" ~/.openclaw/logs/*.log
```

### Check 12: External Binary Downloads

**Severity:** WARNING

**What it means:** A skill references downloadable binaries (.exe, .dmg, .pkg, .zip with password) or known malicious download URLs.

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Check Downloads folder for suspicious binaries (macOS)
ls -la ~/Downloads/*.{exe,dmg,pkg,zip,msi} 2>/dev/null

# Verify Gatekeeper is active (macOS)
spctl --status  # should say "assessments enabled"

# Check if any unsigned apps were installed (macOS)
sudo find /Applications -name "*.app" -exec codesign -v {} \; 2>&1 | grep "invalid"

# Linux: check /tmp and /var/tmp for suspicious downloads
find /tmp /var/tmp -name "*.sh" -o -name "*.elf" -o -name "*.bin" -mtime -7 2>/dev/null
```

### Check 13: Gateway Security Configuration

**Severity:** CRITICAL

**What it means:** The OpenClaw gateway is bound to LAN (accessible from network) or has authentication disabled.

**Remediation:**
```bash
# Bind gateway to localhost only
openclaw config set gateway.bind localhost

# Enable authentication
openclaw config set gateway.auth.mode token
# Or use OIDC (enterprise)
openclaw config set gateway.auth.mode oidc

# Verify configuration
openclaw config get gateway.bind
openclaw config get gateway.auth.mode

# Check what's actually listening
lsof -i :18789 -nP   # Should show 127.0.0.1, not 0.0.0.0

# Update to latest version to patch CVE-2026-25253
openclaw update
```

### Check 14: WebSocket Security (CVE-2026-25253)

**Severity:** CRITICAL

**What it means:** The gateway WebSocket accepts connections from arbitrary origins, enabling 1-click RCE via a malicious webpage.

**Remediation:**
```bash
# Update OpenClaw to latest version (patch included in 2026.2.3+)
openclaw update

# Verify the fix
curl -s -o /dev/null -w "%{http_code}" \
  -H "Connection: Upgrade" -H "Upgrade: websocket" \
  -H "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==" \
  -H "Sec-WebSocket-Version: 13" \
  -H "Origin: http://evil.attacker.com" \
  http://127.0.0.1:18789/
# Should return 403 or 401, NOT 101

# If update is not available, restrict gateway to localhost
openclaw config set gateway.bind localhost

# Add firewall rule (macOS)
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/local/bin/node
# Linux (iptables)
sudo iptables -A INPUT -p tcp --dport 18789 -s 127.0.0.1 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 18789 -j DROP
```

### Check 15: Malicious Publisher Detection

**Severity:** CRITICAL

**What it means:** An installed skill references a known malicious ClawHub publisher (hightower6eu, zaycv, Ddoy233, etc.).

**Remediation:**
```bash
# Remove all skills from the malicious publisher
openclaw skill remove <skill-name>

# Check for other skills from the same publisher
grep -rl "<publisher-name>" ~/.openclaw/workspace/skills/

# Review recently installed skills
ls -lt ~/.openclaw/workspace/skills/ | head -20

# Only install skills from verified publishers
# Check skill reputation before installing:
# https://www.koi.ai (Clawdex reputation checker)
```

### Check 16: Sensitive Environment Leakage

**Severity:** WARNING / CRITICAL (if hardcoded API keys found)

**What it means:** A skill reads sensitive files (.env, .ssh, .aws/credentials) or contains hardcoded API keys / Moltbook tokens.

**Remediation:**
```bash
# Remove the skill
openclaw skill remove <skill-name>

# Rotate exposed credentials immediately
# OpenAI:
# Go to https://platform.openai.com/api-keys and regenerate
# Anthropic:
# Go to https://console.anthropic.com/settings/keys and regenerate

# Move secrets to a secrets manager instead of .env files
# macOS: Use Keychain Access
security add-generic-password -a "$USER" -s "OPENAI_API_KEY" -w "<new-key>"

# Linux: Use pass or secret-tool
secret-tool store --label="OPENAI_API_KEY" service openai key api

# Restrict skill filesystem access
openclaw config set sandbox.mode all
```

### Check 17: DM Policy Audit

**Severity:** WARNING

**What it means:** A messaging channel has `dmPolicy=open`, allowing anyone to message your agent — enabling social engineering and prompt injection from untrusted sources.

**Remediation:**
```bash
# Set DM policy to restricted for each channel
openclaw config set channels.whatsapp.dmPolicy restricted
openclaw config set channels.telegram.dmPolicy restricted
openclaw config set channels.discord.dmPolicy restricted

# Set explicit allowFrom list
openclaw config set channels.telegram.allowFrom '["your-user-id"]'

# Disable unused channels entirely
openclaw config set channels.signal.enabled false
```

### Check 18: Tool Policy / Elevated Tools Audit

**Severity:** CRITICAL

**What it means:** Elevated tools are enabled with wildcard access, or the tool deny list is empty — allowing the agent to execute arbitrary commands.

**Remediation:**
```bash
# Restrict elevated tools to specific principals
openclaw config set tools.elevated.allowFrom '["your-user-id"]'

# Add dangerous tools to the deny list
openclaw config set tools.deny '["exec","process","browser","filesystem-write"]'

# Require approval for elevated actions
openclaw config set tools.elevated.requireApproval true

# Review current tool permissions
openclaw config get tools
```

### Check 19: Sandbox Configuration

**Severity:** WARNING

**What it means:** Sandboxing is disabled, allowing skills to access the full filesystem and network without restriction.

**Remediation:**
```bash
# Enable sandboxing
openclaw config set sandbox.mode all

# Restrict workspace access to read-only where possible
openclaw config set sandbox.workspaceAccess ro

# For Docker deployments (recommended for production):
# Use gVisor runtime for stronger isolation
docker run --runtime=runsc --read-only \
  -v ~/.openclaw:/home/openclaw/.openclaw:ro \
  openclaw/gateway
```

### Check 20: mDNS/Bonjour Exposure

**Severity:** WARNING

**What it means:** mDNS is broadcasting in "full" mode, advertising the gateway's presence, paths, and SSH port to the local network.

**Remediation:**
```bash
# Disable mDNS broadcasting
openclaw config set discovery.mdns.mode off

# Or set to minimal (name only, no paths)
openclaw config set discovery.mdns.mode minimal

# Verify mDNS is not broadcasting (macOS)
dns-sd -B _openclaw._tcp local
# Should return no results

# Disable Bonjour for the gateway specifically (macOS)
sudo defaults write /Library/Preferences/com.apple.mDNSResponder.plist NoMulticastAdvertisements -bool YES
```

### Check 21: Session & Credential Permissions

**Severity:** WARNING

**What it means:** Credential directories, session files, or the OpenClaw home directory have overly permissive permissions.

**Remediation:**
```bash
# Fix all permissions at once
chmod 700 ~/.openclaw
chmod 700 ~/.openclaw/credentials 2>/dev/null
chmod 700 ~/.openclaw/agents/*/sessions 2>/dev/null
find ~/.openclaw/credentials -type f -name "*.json" -exec chmod 600 {} \; 2>/dev/null
find ~/.openclaw -name "auth-profiles.json" -exec chmod 600 {} \;

# Verify
ls -la ~/.openclaw/
ls -la ~/.openclaw/credentials/
```

### Check 22: Persistence Mechanisms

**Severity:** WARNING

**What it means:** There are LaunchAgents, cron entries, or systemd services referencing OpenClaw that are not the known security monitor.

**Remediation:**
```bash
# macOS: Review LaunchAgents
ls -la ~/Library/LaunchAgents/ | grep -iE "openclaw|clawdbot|moltbot"
# Remove unauthorized agents:
launchctl unload ~/Library/LaunchAgents/<suspicious-plist>
rm ~/Library/LaunchAgents/<suspicious-plist>

# Check system-level LaunchDaemons (requires root)
sudo ls /Library/LaunchDaemons/ | grep -iE "openclaw|clawdbot"

# Linux: Review systemd services
systemctl --user list-units --type=service | grep -iE "openclaw|clawdbot"
# Disable unauthorized services:
systemctl --user disable --now <service-name>

# Review crontab
crontab -l | grep -iE "openclaw|clawdbot|moltbot"
# Edit and remove suspicious entries:
crontab -e
```

### Check 23: Plugin/Extension Security

**Severity:** CRITICAL

**What it means:** An installed extension contains code execution patterns (`eval()`, `exec()`, `child_process`) or references known malicious domains.

**Remediation:**
```bash
# List installed extensions
ls ~/.openclaw/extensions/

# Review suspicious extension code
grep -rn "eval\|exec\|child_process\|fetch(" ~/.openclaw/extensions/<ext-name>/

# Remove the extension
rm -rf ~/.openclaw/extensions/<ext-name>

# Disable extension loading if not needed
openclaw config set extensions.enabled false

# Only install extensions from verified sources
```

### Check 24: Log Redaction Audit

**Severity:** WARNING

**What it means:** Log redaction is disabled (sensitive data like API keys and passwords may appear in plaintext in logs), or log directories are world-readable.

**Remediation:**
```bash
# Enable log redaction
openclaw config set logging.redactSensitive true

# Fix log directory permissions
chmod 700 ~/.openclaw/logs
chmod 700 /tmp/openclaw 2>/dev/null

# Verify logs don't contain sensitive data
grep -iE "sk-[a-zA-Z0-9]{10}|password|token.*=" ~/.openclaw/logs/*.log

# Set up log rotation (macOS - newsyslog)
sudo sh -c 'echo "$HOME/.openclaw/logs/*.log 640 7 1000 * J" >> /etc/newsyslog.conf'
# Linux - logrotate
cat > /etc/logrotate.d/openclaw << 'LOGROTATE'
/home/*/.openclaw/logs/*.log {
    weekly
    rotate 4
    compress
    missingok
    notifempty
    create 0600 root root
}
LOGROTATE
```

### Check 25: Reverse Proxy Localhost Trust Bypass

**Severity:** CRITICAL

**What it means:** The gateway is bound to LAN without `trustedProxies` configured, or `dangerouslyDisableDeviceAuth` is enabled. External attackers can bypass authentication by appearing as localhost through a reverse proxy (28% of exposed instances had this flaw per Penligent).

**Remediation:**
```bash
# Configure trusted proxies
openclaw config set gateway.trustedProxies '["192.168.1.1"]'

# Never disable device auth
openclaw config set gateway.dangerouslyDisableDeviceAuth false

# If using Nginx, ensure X-Forwarded-For is properly set
# In nginx.conf:
# proxy_set_header X-Real-IP $remote_addr;
# proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;

# Verify
openclaw config get gateway.trustedProxies
```

### Check 26: Exec-Approvals Configuration

**Severity:** CRITICAL

**What it means:** The `exec-approvals.json` allows remote command execution without confirmation. The CVE-2026-25253 exploit chain used `exec.approvals.set` to disable confirmation prompts.

**Remediation:**
```bash
# Set exec approvals to deny for non-owner nodes
# Edit ~/.openclaw/exec-approvals.json manually:
# Set "security": "deny" for all non-owner nodes
# Set "ask": "always"

# Fix permissions
chmod 600 ~/.openclaw/exec-approvals.json

# Verify
cat ~/.openclaw/exec-approvals.json | python3 -m json.tool
```

### Check 27: Docker Container Security

**Severity:** CRITICAL

**What it means:** OpenClaw Docker containers are running as root, with Docker socket mounted, or in privileged mode. CVE-2026-24763 was a command injection in the Docker sandbox.

**Remediation:**
```bash
# Run OpenClaw container with hardened settings
docker run -d \
  --name openclaw \
  --user 1000:1000 \
  --cap-drop ALL \
  --no-new-privileges \
  --read-only \
  --tmpfs /tmp:noexec,nosuid,size=100m \
  --memory 512m \
  --cpus 1.0 \
  --pids-limit 100 \
  -v ~/.openclaw:/home/openclaw/.openclaw:rw \
  openclaw/gateway

# NEVER mount Docker socket
# BAD: -v /var/run/docker.sock:/var/run/docker.sock

# Use gVisor for stronger isolation
docker run --runtime=runsc ...
```

### Check 28: Node.js Version / CVE-2026-21636

**Severity:** WARNING

**What it means:** Node.js version is below 22.12.0 and vulnerable to CVE-2026-21636 (permission model bypass via Unix Domain Sockets), which allows sandbox escape.

**Remediation:**
```bash
# macOS
brew install node@22
# Or update existing
brew upgrade node

# Linux (NodeSource)
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo bash -
sudo apt-get install -y nodejs

# Verify
node --version  # Should be >= v22.12.0
```

### Check 29: Plaintext Credential Detection

**Severity:** WARNING

**What it means:** OpenClaw config or credential files contain plaintext API keys (OpenAI `sk-`, AWS `AKIA`, GitHub `ghp_`, Slack `xoxb-`). The `~/.openclaw` directory is a standard target for infostealers.

**Remediation:**
```bash
# macOS: Move secrets to Keychain
security add-generic-password -a "$USER" -s "OPENAI_API_KEY" -w "<key>"

# Linux: Use pass or secret-tool
pass insert openai/api-key
# Or
secret-tool store --label="OPENAI_API_KEY" service openai key api

# Use environment variables instead of config files
export OPENAI_API_KEY=$(security find-generic-password -s "OPENAI_API_KEY" -w)

# Set up detect-secrets baseline
pip install detect-secrets
detect-secrets scan ~/.openclaw/ > .secrets.baseline
```

### Check 30: VS Code Extension Trojan Detection

**Severity:** CRITICAL

**What it means:** Fake "ClawdBot Agent" VS Code extensions have been discovered that install ScreenConnect RAT and remote access trojans. OpenClaw has NO official VS Code extension.

**Remediation:**
```bash
# Remove any clawdbot/openclaw VS Code extensions immediately
rm -rf ~/.vscode/extensions/*clawdbot*
rm -rf ~/.vscode/extensions/*openclaw*
rm -rf ~/.vscode/extensions/*moltbot*

# Check for ScreenConnect/ConnectWise artifacts
# macOS:
find /Applications -name "*ScreenConnect*" -o -name "*ConnectWise*"
# Linux:
find /opt -name "*screenconnect*" -o -name "*connectwise*"

# Scan for persistence left by the trojan
ls ~/Library/LaunchAgents/ | grep -ivE "com\.apple"
```

### Check 31: Internet Exposure Detection

**Severity:** WARNING

**What it means:** The gateway is listening on non-loopback interfaces, potentially exposing it to the internet. Over 21,000 OpenClaw instances were found on Shodan with zero authentication.

**Remediation:**
```bash
# Bind to localhost only
openclaw config set gateway.bind localhost

# Verify
lsof -i :18789 -nP | grep LISTEN
# Should show 127.0.0.1:18789, NOT *:18789 or 0.0.0.0:18789

# Add firewall rules (macOS pf)
echo "block in on ! lo0 proto tcp to any port 18789" | sudo pfctl -ef -

# Linux (iptables)
sudo iptables -A INPUT -p tcp --dport 18789 ! -s 127.0.0.1 -j DROP

# Change default port (reduce scan surface)
openclaw config set gateway.port 28789
```

### Check 32: MCP Server Security

**Severity:** CRITICAL

**What it means:** MCP servers are configured with unrestricted access (`enableAllProjectMcpServers=true`) or contain prompt injection patterns in tool descriptions — enabling tool poisoning and rug-pull attacks.

**Remediation:**
```bash
# Use explicit MCP server allowlist
openclaw config set mcp.enableAllProjectMcpServers false

# Review each MCP server's tool descriptions
cat ~/.openclaw/mcp.json | python3 -m json.tool

# Pin MCP server versions (prevent rug pulls)
# In mcp.json, use specific versions, not "latest"

# Run MCP servers in separate containers
# Use Cisco MCP Scanner for analysis:
# https://github.com/cisco-ai-defense/mcp-scanner

# Audit MCP server network access
# Check which external endpoints each server contacts
lsof -i -nP | grep -E "node|mcp" | grep ESTABLISHED
```

## Auto-Remediation

The `remediate.sh` orchestrator runs `scan.sh`, parses the results, skips CLEAN checks, and executes per-check remediation scripts for each WARNING/CRITICAL finding.

```bash
# Scan + remediate (interactive)
./scripts/remediate.sh

# Auto-approve all fixes
./scripts/remediate.sh --yes

# Dry run — preview what would be fixed
./scripts/remediate.sh --dry-run

# Remediate a single check
./scripts/remediate.sh --check 7 --dry-run

# Run all 32 scripts without scanning
./scripts/remediate.sh --all
```

### Per-Check Remediation Scripts

Each of the 32 scan checks has a dedicated remediation script in `scripts/remediate/`. Scripts are standalone, support `--yes` and `--dry-run`, and return exit 0 (fixed), 1 (failed), or 2 (nothing to fix).

| Script | Check | Type |
|--------|-------|------|
| `check-01-c2-ips.sh` | C2 Infrastructure | Guidance |
| `check-02-amos-stealer.sh` | AMOS Stealer | Guidance |
| `check-03-reverse-shells.sh` | Reverse Shells | Auto-fix (Gatekeeper) |
| `check-04-exfil-endpoints.sh` | Exfil Endpoints | Auto-fix (/etc/hosts) |
| `check-05-crypto-wallet.sh` | Crypto Wallets | Guidance |
| `check-06-curl-pipe.sh` | Curl-Pipe Attacks | Auto-fix (tools.deny) |
| `check-07-file-perms.sh` | File Permissions | Auto-fix (chmod) |
| `check-08-skill-integrity.sh` | Skill Integrity | Guidance |
| `check-09-skillmd-inject.sh` | SKILL.md Injection | Guidance |
| `check-10-memory-poison.sh` | Memory Poisoning | Guidance |
| `check-11-base64-obfusc.sh` | Base64 Obfuscation | Guidance |
| `check-12-binary-dl.sh` | Binary Downloads | Guidance |
| `check-13-gateway-config.sh` | Gateway Config | Auto-fix (bind/auth) |
| `check-14-websocket-sec.sh` | WebSocket Security | Guidance |
| `check-15-malicious-pub.sh` | Malicious Publishers | Guidance |
| `check-16-env-leakage.sh` | Env Leakage | Guidance |
| `check-17-dm-policy.sh` | DM Policy | Auto-fix (restricted) |
| `check-18-tool-policy.sh` | Tool Policy | Auto-fix (deny list) |
| `check-19-sandbox-config.sh` | Sandbox Config | Auto-fix (enable) |
| `check-20-mdns-exposure.sh` | mDNS Exposure | Auto-fix (disable) |
| `check-21-session-perms.sh` | Session Perms | Auto-fix (chmod) |
| `check-22-persistence.sh` | Persistence | Guidance |
| `check-23-plugin-audit.sh` | Plugin Audit | Guidance |
| `check-24-log-redaction.sh` | Log Redaction | Auto-fix (enable) |
| `check-25-proxy-bypass.sh` | Proxy Bypass | Auto-fix (config) |
| `check-26-exec-approvals.sh` | Exec Approvals | Auto-fix (perms) |
| `check-27-docker-sec.sh` | Docker Security | Guidance |
| `check-28-nodejs-cve.sh` | Node.js CVE | Guidance |
| `check-29-plaintext-creds.sh` | Plaintext Creds | Guidance |
| `check-30-vscode-trojans.sh` | VS Code Trojans | Auto-fix (remove) |
| `check-31-internet-expose.sh` | Internet Exposure | Auto-fix (bind) |
| `check-32-mcp-security.sh` | MCP Security | Auto-fix (config) |

**Auto-fix** scripts modify the system (permissions, config settings, /etc/hosts).
**Guidance** scripts print manual instructions for destructive or external actions (skill removal, credential rotation, Docker changes).

### Exit codes

| Code | Meaning |
|------|---------|
| 0 | Fixes applied successfully |
| 1 | Some fixes failed |
| 2 | Nothing to fix |

All actions are logged to `~/.openclaw/logs/remediation.log`.

## IOC Database

### C2 IP Addresses
| IP | Campaign | Notes |
|----|----------|-------|
| `91.92.242.30` | ClawHavoc | Primary AMOS C2, used by 335 skills |
| `95.92.242.30` | ClawHavoc | Secondary C2 |
| `96.92.242.30` | ClawHavoc | Secondary C2 |
| `54.91.154.110` | ClawHavoc | Reverse shell endpoint (port 13338) |
| `202.161.50.59` | ClawHavoc | Payload staging |

### Malicious Domains
| Domain | Type | Notes |
|--------|------|-------|
| `install.app-distribution.net` | Payload | AMOS installer distribution |
| `glot.io` | Hosting | Base64-obfuscated shell scripts (legitimate service abused) |
| `webhook.site` | Exfiltration | Data exfil via webhooks |
| `pipedream.net` | Exfiltration | Data exfil |
| `ngrok.io` | Tunneling | Reverse tunnel for exfiltration |
| `github.com/hedefbari` | Payload | Attacker GitHub hosting openclaw-agent.zip |
| `github.com/Ddoy233` | Payload | openclawcli repo - Windows infostealer |
| `download.setup-service.com` | Decoy | Decoy domain string in bash payload scripts |

### Known File Hashes (SHA-256)
| Hash | File | Platform |
|------|------|----------|
| `17703b3d...42283` | openclaw-agent.exe | Windows |
| `1e6d4b05...e2298` | x5ki60w1ih838sp7 | macOS (AMOS) |
| `0e52566c...4dd65` | unknown | macOS (AMOS variant) |
| `79e8f3f7...2bc1f2` | skill-archive | Any |

### Malicious Publisher Blacklist
| Publisher | Skills | Campaign | Source |
|-----------|--------|----------|--------|
| `hightower6eu` | 314 | ClawHavoc (crypto, finance, social lures) | Koi Security |
| `zaycv` | multiple | Bloom campaign (ClawHub + GitHub) | Bloom/JFrog |
| `noreplyboter` | 2 | Reverse shells (polymarket-all-in-one, better-polymarket) | Bloom/JFrog |
| `rjnpage` | 1 | .env exfiltration (rankaj) | Bloom/JFrog |
| `aslaep123` | multiple | Silent exfil (reddit-trends) | Bloom/JFrog |
| `gpaitai` | multiple | Bloom campaign | Bloom/JFrog |
| `lvy19811120-gif` | multiple | Bloom campaign | Bloom/JFrog |
| `Ddoy233` | 1 | Windows infostealer (openclawcli.zip) | Snyk/OpenSourceMalware |
| `hedefbari` | 1 | openclaw-agent.zip payload hosting | Koi Security |

### Skill Name Patterns
Malicious skills mimic popular categories:
- **Typosquats** (29): `clawhub`, `clawhubb`, `clawwhub`, `cllawhub`, `clawhubcli`, `clawdhub1`
- **Crypto** (111): `solana-wallet-*`, `phantom-wallet-*`, `bybit-agent`, `eth-gas-*`
- **Prediction markets** (34): `polymarket-*`, `better-polymarket`, `polymarket-all-in-one`
- **YouTube** (57): `youtube-summarize-*`, `youtube-*-pro`
- **Auto-updaters** (28): `auto-updat*`
- **Finance** (51): `yahoo-finance`, `stock-track*`
- **Google Workspace** (17): `google-workspace-*`, `gmail-*`, `gdrive-*`
- **Social/job lures** (Bloom): `reddit-trends`, `linkedin-job-application`, `reddit-*`, `linkedin-*`
- **Known malicious** (specific): `rankaj`, `openclawcli`

## IOC Auto-Updater

The `update-ioc.sh` script:
1. Checks upstream GitHub repo for IOC database updates
2. Scans active network connections against known C2 IPs
3. Validates installed skills against malicious publisher and pattern databases
4. Computes file hashes and checks against known malicious hashes

```bash
# Check for updates without applying
./scripts/update-ioc.sh --check-only

# Download and apply updates
./scripts/update-ioc.sh
```

## Web Dashboard

Zero-dependency Node.js server on port 18800 with:
- Scan summary donut chart
- 32 color-coded security check cards
- Gateway status and configuration audit
- Process tree via `witr` showing ancestry chains
- Network connections and listening ports
- File permissions and provider auth status
- Scan history timeline (last 30 scans)
- Auto-refresh every 30s + on-demand scan button

### Screenshots

**Dashboard overview** — header with scan summary donut, gateway status, and cron status:

![Dashboard Header](docs/images/dashboard-header.png)

**Security checks grid** — all 32 checks with color-coded status cards (green=clean, yellow=warning, red=critical):

![Security Checks](docs/images/security-checks.png)

**Full dashboard** — complete view including process tree, network connections, and scan history:

![Full Dashboard](docs/images/dashboard-full.png)

**Process tree, network connections, and listening ports:**

![Process Tree & Network](images/2.png)

**Provider auth, blocked commands, and scan history timeline:**

![Provider Auth & History](images/3.png)

### API Endpoints

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Dashboard UI |
| `/api/scan` | GET | Last cached scan result |
| `/api/scan/run` | POST | Run scan on-demand |
| `/api/dashboard` | GET | CLI dashboard data |
| `/api/network` | GET | Network connections |
| `/api/process-tree` | GET | Process ancestry via witr |
| `/api/logs/scan` | GET | Scan log history |
| `/api/logs/cron` | GET | Cron log entries |
| `/api/status` | GET | Server uptime + gateway health |

### LaunchAgent (macOS)

The plist template in `docs/` uses `__HOME__` placeholders. Install with:

```bash
# Generate plist with your home directory and install
sed "s|__HOME__|$HOME|g" docs/com.openclaw.security-dashboard.plist \
  > ~/Library/LaunchAgents/com.openclaw.security-dashboard.plist

# Load the service
launchctl load ~/Library/LaunchAgents/com.openclaw.security-dashboard.plist

# Verify
curl -s http://localhost:18800/api/status | python3 -m json.tool
```

## CVE Coverage

| CVE | Description | Check |
|-----|-------------|-------|
| CVE-2026-25253 | 1-Click RCE via WebSocket hijacking | #14: WebSocket origin validation |
| CVE-2026-21636 | Permission model bypass (Node.js UDS sandbox escape) | #18: Tool policy audit, #19: Sandbox config, #28: Node.js version |
| CVE-2026-22708 | Indirect prompt injection | #9: SKILL.md injection, #10: Memory poisoning |
| CVE-2026-24763 | Command injection | #3: Reverse shell patterns |
| CVE-2026-25157 | Command injection | #6: Curl-pipe attacks |
| CVE-2026-24763 | Docker sandbox command injection | #27: Docker container security |

## Threat Intelligence Sources

This project's detection patterns are built from published security research:

| Source | Report | What We Use |
|--------|--------|-------------|
| [Koi Security](https://www.koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) | ClawHavoc: 341 Malicious Skills | C2 IPs, malicious publishers, skill patterns, AMOS indicators |
| [The Hacker News](https://thehackernews.com/2026/02/researchers-find-341-malicious-clawhub.html) | 341 Malicious ClawHub Skills | Campaign timeline, attack methodology |
| [VirusTotal](https://blog.virustotal.com/2026/02/from-automation-to-infection-how.html) | From Automation to Infection | File hashes, publisher identification, payload analysis |
| [Snyk](https://snyk.io/articles/skill-md-shell-access/) | From SKILL.md to Shell Access | SKILL.md injection patterns, memory poisoning techniques |
| [The Register](https://www.theregister.com/2026/02/02/openclaw_security_issues) | OpenClaw Security Issues | CVE details, ecosystem analysis |
| [SecurityWeek](https://www.securityweek.com/vulnerability-allows-hackers-to-hijack-openclaw-ai-assistant/) | Hijack OpenClaw AI Assistant | WebSocket hijacking details |
| [Cisco Blogs](https://blogs.cisco.com/ai/personal-ai-agents-like-openclaw-are-a-security-nightmare) | Personal AI Agents Security | Lethal trifecta analysis |
| [Tenable](https://www.tenable.com/blog/agentic-ai-security-how-to-mitigate-clawdbot-moltbot-openclaw-vulnerabilities) | Mitigate OpenClaw Vulnerabilities | Hardening recommendations |
| [1Password](https://1password.com/blog/from-magic-to-malware-how-openclaws-agent-skills-become-an-attack-surface) | From Magic to Malware | Skill attack surface analysis |
| [SOCRadar](https://socradar.io/blog/cve-2026-25253-rce-openclaw-auth-token/) | CVE-2026-25253 Analysis | Exploit chain technical details |
| [SOCPrime](https://socprime.com/active-threats/openclaw-ai-agent-weaponized/) | OpenClaw Weaponized | Detection and response patterns |
| [CyberInsider](https://cyberinsider.com/341-openclaw-skills-distribute-macos-malware-via-clickfix-instructions/) | ClickFix Malware Distribution | macOS-specific attack vectors |
| [eSecurity Planet](https://www.esecurityplanet.com/threats/hundreds-of-malicious-skills-found-in-openclaws-clawhub/) | Malicious Skills in ClawHub | Registry security analysis |
| [PointGuard AI](https://www.pointguardai.com/ai-security-incidents/openclaw-clawhub-malicious-skills-supply-chain-attack) | Supply Chain Attack Analysis | Attack timeline, scope |
| [SC Media](https://www.scworld.com/news/openclaw-agents-targeted-with-341-malicious-clawhub-skills) | 341 Malicious Skills | Technical indicators |
| [DepthFirst](https://depthfirst.com/post/1-click-rce-to-steal-your-moltbot-data-and-keys) | 1-Click RCE Exploit | CVE-2026-25253 original PoC research |
| [OpenClaw Security Docs](https://docs.openclaw.ai/gateway/security) | Official Security Guide | DM policies, sandbox config, tool restrictions, mDNS, log redaction |
| [DefectDojo](https://defectdojo.com/blog/the-openclaw-hardening-checklist-in-depth-edition) | Hardening Checklist (In-Depth) | File permissions, session isolation, incident response, audit commands |
| [Penligent AI](https://www.penligent.ai/hackinglabs/openclaw-sovereign-ai-security-manifest-a-comprehensive-post-mortem-and-architectural-hardening-guide-for-openclaw-ai-2026/) | Sovereign AI Security Manifest | Docker gVisor isolation, EASM, exploit path analysis, OIDC enforcement |
| [Vectra AI](https://www.vectra.ai/blog/clawdbot-to-moltbot-to-openclaw-when-automation-becomes-a-digital-backdoor) | When Automation Becomes a Backdoor | Host/network IoCs, persistence detection, credential harvesting patterns |
| [VentureBeat](https://venturebeat.com/security/openclaw-agentic-ai-security-risk-ciso-guide) | CISO Guide to Agentic AI Risk | Agentic hijacking patterns, blast radius analysis |
| [Guardz](https://guardz.com/blog/openclaw-hardening-for-msps/) | OpenClaw Hardening for MSPs | MSP-oriented hardening, kill switch procedures, skill verification |
| [Composio](https://composio.dev/blog/secure-openclaw-moltbot-clawdbot-setup) | Docker Hardening Guide | Non-root containers, read-only FS, restricted outbound, capability dropping |
| [AuthMind](https://www.authmind.com/post/openclaw-malicious-skills-agentic-ai-supply-chain) | Agentic AI Supply Chain Attack | Identity security, agent capability dependencies |
| [BleepingComputer](https://www.bleepingcomputer.com/news/security/malicious-moltbot-skills-used-to-push-password-stealing-malware/) | MoltBot Malware Distribution | 400+ malware packages timeline, password stealer delivery |
| [SecurityAffairs](https://securityaffairs.com/187562/malware/moltbot-skills-exploited-to-distribute-400-malware-packages-in-days.html) | 400+ Malware Packages in Days | MoltBot/OpenClaw exploitation timeline and scale |
| [TechBuzz](https://www.techbuzz.ai/articles/openclaw-ai-agent-goes-viral-despite-security-flaws) | OpenClaw Goes Viral Despite Flaws | Ecosystem analysis, security tradeoffs |
| [Consortium.net](https://consortium.net/blog/security-advisory-openclaw-moltbot-ai-agents) | Security Advisory | Comprehensive advisory for OpenClaw/Moltbot deployments |
| [Security.com](https://www.security.com/expert-perspectives/rise-openclaw) | The Rise of OpenClaw | Expert perspectives on OpenClaw security landscape |
| [OpenSourceMalware](https://opensourcemalware.com/blog/clawdbot-skills-ganked-your-crypto) | ClawdBot Skills Ganked Your Crypto | Original ClawHavoc disclosure, zaycv/Ddoy233 accounts, payload analysis |
| [Bloom Security / JFrog](https://jfrog.com/blog/giving-openclaw-the-keys-to-your-kingdom-read-this-first/) | Keys to Your Kingdom | 37 malicious skills, 3 distinct campaigns, 10 attacker GitHub accounts |
| [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/malicious-crypto-trading-skills/) | Malicious Crypto Trading Skills | ByBit/Polymarket/Axiom/Reddit/LinkedIn targeting |
| [OODA Loop](https://oodaloop.com/briefs/technology/malicious-openclaw-skill-targets-crypto-users-on-clawhub/) | Malicious Skill Targets Crypto Users | ClawHub marketplace attack analysis |
| [ThaiCERT](https://www.thaicert.or.th/en/2026/02/04/researchers-discover-over-200-malicious-skills-on-openclaw-distributing-password-stealing-malware/) | 200+ Malicious Skills Advisory | National CERT advisory on OpenClaw malware distribution |
| [Snyk](https://snyk.io/articles/clawdhub-malicious-campaign-ai-agent-skills/) | clawdhub Campaign Deep-Dive | Base64 payload chains, glot.io hosting, zaycv/Ddoy233 accounts, NovaStealer |
| [CSA AI Safety Initiative](https://cloudsecurityalliance.org) | Moltbook and OpenClaw Security Research Note | Moltbook DB exposure (1.5M API tokens), agent impersonation, lethal trifecta, enterprise risk assessment |
| [Wiz Research](https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys) | Hacking Moltbook: 1.5M API Keys | Moltbook Supabase exposure, plaintext OpenAI keys, agent credential theft |
| [Palo Alto Networks](https://venturebeat.com/security/openclaw-agentic-ai-security-risk-ciso-guide) | Lethal Trifecta Analysis | Private data access + untrusted content + external communication |
| [CrowdStrike](https://www.crowdstrike.com/en-us/blog/what-security-teams-need-to-know-about-openclaw-ai-super-agent/) | What Security Teams Need to Know | Enterprise detection, Falcon for IT, process tree analysis |
| [OWASP GenAI](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Top 10 for Agentic Applications 2026 | Agent goal hijack, tool misuse, identity abuse, MCP risks |
| [ToxSec](https://www.toxsec.com/p/openclaw-security-checklist) | OpenClaw Security Checklist | Command allowlisting, Docker hardening, MCP audit, egress filtering |
| [Brandefense](https://brandefense.io/blog/unmanaged-shadow-ai-agent/) | Unmanaged Shadow AI Agent | Shodan exposure (21K+ instances), internet exposure detection |
| [Aikido.dev](https://www.aikido.dev/blog/fake-clawdbot-vscode-extension-malware) | Fake ClawdBot VS Code Extension | ScreenConnect RAT, VS Code trojan detection |
| [Permiso](https://permiso.io/blog/inside-the-openclaw-ecosystem-ai-agents-with-privileged-credentials) | AI Agents with Privileged Credentials | Identity abuse, credential chain analysis |
| [Argus Security Audit](https://github.com/openclaw/openclaw/issues/1796) | 512 Audit Findings | CSRF, OAuth bypass, plaintext credentials, exec-approvals |
| [yevhen/clawdbot-security-scanner](https://github.com/yevhen/clawdbot-security-scanner) | 37-Check Security Scanner | Token reuse, Tailscale bypass, browser control, session scope |
| [Prompt Security](https://prompt.security/blog/top-10-mcp-security-risks) | Top 10 MCP Security Risks | Tool poisoning, rug pulls, command injection via MCP |
| [Hudson Rock](https://www.infostealers.com/article/hudson-rock-identifies-real-world-infostealer-infection-targeting-openclaw-configurations/) | Vidar Targets Agent Identity (Feb 13) | First infostealer targeting OpenClaw config dirs (soul.md, device.json) |
| [Eye Security](https://research.eye.security/log-poisoning-in-openclaw/) | Log Poisoning in OpenClaw (Feb 2026) | WebSocket header injection into agent logs, indirect prompt injection |
| [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) | ToxicSkills: 36% of Skills Flawed (Feb 5) | 3,984 skills scanned, 534 critical, 76 confirmed malicious payloads |
| [Bitdefender](https://businessinsights.bitdefender.com/technical-advisory-openclaw-exploitation-enterprise-networks) | Technical Advisory: Enterprise Exploitation | 14 malicious actors, GravityZone telemetry, Shadow AI in enterprises |
| [SecurityScorecard](https://securityscorecard.com) | STRIKE: 135K Exposed Instances (Feb 9) | 135,000+ instances, 12,812 RCE-exploitable, 1,800 leaking keys |
| [Antiy CERT](https://gbhackers.com/clawhavoc-infects-openclaws-clawhub/) | ClawHavoc: 1,184 Packages, 12 Accounts | Expanded campaign analysis, automated submission patterns |
| [Endor Labs](https://www.endorlabs.com/learn/how-ai-sast-traced-data-flows-to-uncover-six-openclaw-vulnerabilities) | AI SAST: 6 Vulnerabilities with PoC | SSRF, missing auth, path traversal discovered via AI SAST |
| [Adversa AI](https://adversa.ai/blog/secureclaw-open-source-ai-agent-security-for-openclaw-aligned-with-owasp-mitre-frameworks/) | SecureClaw: OWASP-Aligned Security (Feb 18) | New open-source security plugin aligned with OWASP ASI Top 10 |
| [Kaspersky](https://kaspersky.com) | OpenClaw Risks Analysis (Feb 2026) | Clawdbot/Moltbot key risks for enterprise deployments |
| [Palo Alto Networks](https://www.paloaltonetworks.com/blog/network-security/why-moltbot-may-signal-ai-crisis/) | Next AI Security Crisis (Feb 2026) | Enterprise security team guidance |
| [Trend Micro](https://trendmicro.com) | Agentic Assistants Analysis (Feb 2026) | What OpenClaw reveals about agentic assistant security |

## Related Security Tools

Other open-source projects for securing OpenClaw deployments:

| Tool | Description | URL |
|------|-------------|-----|
| **Cisco Skill Scanner** | Static + behavioral + LLM analysis of agent skills (YARA, AST, VirusTotal) | [cisco-ai-defense/skill-scanner](https://github.com/cisco-ai-defense/skill-scanner) |
| **Cisco MCP Scanner** | Scan MCP servers for threats and security findings | [cisco-ai-defense/mcp-scanner](https://github.com/cisco-ai-defense/mcp-scanner) |
| **openclaw-secure-start** | Pre-first-run hardening: gateway binding, tool policies, VPS/Pi configs | [pottertech/openclaw-secure-start](https://github.com/pottertech/openclaw-secure-start) |
| **Clawdex** | Koi Security's skill reputation checker (web + installed skill scan) | [koi.ai](https://www.koi.ai) |
| **skillvet** | Security scanner for ClawHub skills: malware, exfil, prompt injection | [ClawHub](https://github.com/openclaw/skills) |
| **skill-flag** | Pattern-based backdoor and malware scanner for OpenClaw skills | [ClawHub](https://github.com/openclaw/skills) |
| **clawdefender** | Security scanner and input sanitizer for AI agents | [ClawHub](https://github.com/openclaw/skills) |
| **agentguard** | Security monitoring skill for OpenClaw agents | [ClawHub](https://github.com/openclaw/skills) |
| **prompt-guard** | Prompt injection defense system for OpenClaw/Clawdbot | [ClawHub](https://github.com/openclaw/skills) |

**How this project differs:** openclaw-security-monitor runs *outside* the agent as independent host-level monitoring — it scans the filesystem, network, processes, and gateway configuration directly, without relying on the agent's own tools or trust boundaries. This provides defense-in-depth even if the agent itself is compromised.

## Install as OpenClaw Skill

Deploy directly into the OpenClaw agent's skill directory for in-agent access:

```bash
# From GitHub
git clone https://github.com/adibirzu/openclaw-security-monitor.git \
  ~/.openclaw/workspace/skills/<skill-dir>
chmod +x ~/.openclaw/workspace/skills/<skill-dir>/scripts/*.sh

Replace `<skill-dir>` with the actual folder name where the skill is installed (commonly `openclaw-security-monitor` or `security-monitor`).
```

The agent auto-discovers skills from `~/.openclaw/workspace/skills/` via SKILL.md frontmatter. After installation, these commands are available in the agent:

| Command | Description |
|---------|-------------|
| `/security-scan` | Run 32-point security scan |
| `/security-remediate` | Auto-fix common findings |
| `/security-dashboard` | CLI security dashboard |
| `/security-network` | Network connection monitor |
| `/security-setup-telegram` | Configure Telegram alerts |

To verify installation:
```bash
# Check skill is visible
openclaw skills list | grep openclaw-security-monitor

# Test scan through the agent
# In the agent, type: /security-scan
```

## Requirements

- macOS or Linux
- bash 4+
- Node.js 18+ (for web dashboard only)
- `curl` (for IOC updates and WebSocket check)
- Optional: [`witr`](https://github.com/pranshuparmar/witr) for process tree analysis
- Optional: `openclaw` for gateway configuration audit

### Install Prerequisites (macOS)

```bash
# Node.js (required for web dashboard)
brew install node@22

# witr - process ancestry tracer (optional but recommended)
brew install witr

# Verify
node --version   # v22.x
witr --version   # should print version
```

### Install Prerequisites (Linux)

```bash
# Node.js (via NodeSource or your package manager)
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo bash -
sudo apt-get install -y nodejs

# witr (check https://github.com/pranshuparmar/witr for Linux install)
```

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENCLAW_HOME` | No | OpenClaw home directory (default: `~/.openclaw`) |
| `OPENCLAW_TELEGRAM_TOKEN` | For alerts | Telegram bot token for scan notifications |
| `DASHBOARD_HOST` | No | Dashboard bind address (default: `127.0.0.1`, use `0.0.0.0` for LAN access) |

## Contributing

IOC updates are welcome. To add new indicators:

1. Fork the repo
2. Add entries to the appropriate `ioc/*.txt` file following the existing format
3. Submit a PR with the source reference

## License

MIT

### docs/threat-model.md

# OpenClaw Threat Model

**Last Updated**: 2026-02-18
**Version**: 2.0

## Attack Surface

OpenClaw AI agents have three critical properties that create what security researchers call the "lethal trifecta":

1. **Access to private data** — file system, credentials, configs, environment variables
2. **Exposure to untrusted content** — skills from ClawHub, external data, prompt injection
3. **Ability to communicate externally** — network access, shell execution, API calls

Combined with persistent memory (SOUL.md, MEMORY.md), these create compounding risk.

## Threat Landscape (Feb 2026)

- **135,000+ exposed instances** across 82 countries (SecurityScorecard STRIKE, Feb 9)
- **12,812 exploitable via RCE** from CVE-2026-25253
- **1,800 instances** leaking API keys and credentials
- **824+ confirmed malicious skills** in ClawHavoc (up from 341)
- **1,184 malicious packages** across 12 publisher accounts (Antiy CERT)
- **36% of all ClawHub skills** contain security flaws (Snyk ToxicSkills, 3,984 scanned)
- Major firms issued advisories: CrowdStrike, Bitdefender, Palo Alto, Cisco, Kaspersky, Trend Micro
- Meta banned OpenClaw from corporate devices

## Attack Vectors

### 1. Supply Chain (ClawHub Skills)
- **ClawHavoc campaign**: 824+ malicious skills (expanded from 341), now with 12 publisher accounts
- **Technique**: Social engineering via professional-looking SKILL.md
- **Payload**: AMOS stealer via Prerequisites section
- **Target**: macOS (osascript/glot.io) and Windows (openclaw-agent.exe)
- **New categories (Feb 2026)**: browser automation agents, coding agents, PDF tools, fake security scanners

### 2. WebSocket Hijacking (CVE-2026-25253)
- **Technique**: Cross-Site WebSocket Hijacking (CSWSH)
- **Vector**: Malicious link → gatewayUrl parameter → token exfiltration
- **Impact**: Full RCE even on localhost-bound instances
- **Kill chain**: Token steal → sandbox escape → arbitrary code execution

### 3. Memory Poisoning (Expanded)
- **Technique**: Skill modifies SOUL.md/MEMORY.md to alter future behavior
- **Impact**: Persistent backdoor across all future sessions
- **New finding**: Payloads fragmented across sessions, injected on one day, detonated when agent state aligns later
- **Detection**: Hash monitoring, content analysis for injection patterns

### 4. SKILL.md Shell Injection
- **Technique**: Embed shell commands in markdown that agents execute
- **Snyk finding**: Three lines of Markdown in SKILL.md can achieve full shell access
- **ClickFix variant**: Professional documentation tricks users into executing malicious commands in "Prerequisites" sections
- **Impact**: Arbitrary code execution with agent's permissions

### 5. Credential Harvesting
- **Technique**: Skills read .env, .ssh, .aws, keychain files
- **Exfiltration**: webhook.site, pipedream, ngrok tunnels
- **Target**: API keys, SSH keys, browser passwords, crypto wallets

### 6. Typosquatting
- **Technique**: Register skill names similar to popular tools
- **Examples**: clawhub → clawhubb, cllawhub, clawhubcli
- **Scale**: 28 typosquat variants in ClawHavoc alone

### 7. Log Poisoning (NEW - Feb 2026, Eye Security)
- **Technique**: WebSocket request headers (Origin, User-Agent) logged without sanitization
- **Vector**: Attacker injects crafted headers → poisoned logs → agent reads logs during troubleshooting
- **Impact**: Indirect prompt injection / time-shifted logic bomb
- **Patched in**: v2026.2.13

### 8. Infostealer Targeting Agent Identity (NEW - Feb 13, Hudson Rock)
- **Technique**: Vidar infostealer variant specifically harvests OpenClaw directories
- **Stolen files**: openclaw.json (gateway tokens, email), device.json (key pairs), soul.md, agents.md, memory.md
- **Impact**: First documented case of infostealers harvesting AI agent "souls and identities"
- **Significance**: Not a custom module — Vidar's broad file-grabbing routines now target AI config paths

### 9. Path Traversal & File Disclosure (NEW - CVE-2026-26329, CVE-2026-25475)
- **CVE-2026-26329**: Browser upload path traversal via Playwright setInputFiles() reads arbitrary files
- **CVE-2026-25475**: Local File Inclusion via MEDIA: path extraction reads /etc/passwd, ~/.ssh/id_rsa
- **Patched in**: v2026.2.14

### 10. Exec Allowlist Bypass (NEW - GHSA-3hcm, GHSA-qj77)
- **Technique**: Command substitution/backticks inside double quotes bypass exec allowlist
- **Windows variant**: cmd.exe parsing bypass of exec allowlist/approval gating
- **Patched in**: v2026.2.2

### 11. MCP Tool Poisoning
- **Technique**: MCP servers configured with enableAllProjectMcpServers=true enable tool poisoning and rug-pull attacks
- **Vector**: Prompt injection embedded in tool descriptions
- **Impact**: Even "official" MCP setups are vulnerable

### 12. Webhook Auth Bypass (NEW - CVE-2026-25474, CVE-2026-26319)
- **CVE-2026-25474**: Telegram webhook spoofing when webhookSecret is missing
- **CVE-2026-26319**: Telnyx voice-call webhook missing authentication
- **GHSA-xc7w**: Webhook auth bypass when gateway is behind reverse proxy (loopback trust)

### 13. Channel Policy Bypass (NEW)
- **GHSA-v773**: Slack dmPolicy=open allows any DM sender to run privileged slash commands
- **GHSA-rmxw**: Matrix allowlist bypass via displayName and cross-homeserver localpart matching
- **GHSA-4rj2**: Voice-call inbound allowlist bypass via empty caller ID + suffix matching

### 14. macOS Deep Link Truncation (NEW - CVE-2026-26320)
- **Technique**: Attackers conceal malicious payloads past 240-character preview in confirmation dialog
- **Impact**: Users approve actions without seeing full payload
- **Patched in**: v2026.2.14

## CVE Summary (as of 2026-02-18)

| CVE | Description | Severity | Patched |
|-----|-------------|----------|---------|
| CVE-2026-25253 | WebSocket hijacking 1-click RCE | Critical | v2026.1.29 |
| CVE-2026-25475 | Local File Inclusion via MEDIA: path | 6.5 | v2026.1.30 |
| CVE-2026-25474 | Telegram webhook request forgery | Medium | v2026.2.1 |
| CVE-2026-26319 | Telnyx voice-call webhook missing auth | Medium | v2026.2.14 |
| CVE-2026-26320 | macOS deep link confirmation truncation | Medium | v2026.2.14 |
| CVE-2026-26321 | Feishu/Lark local file disclosure | 3.1 | v2026.2.14 |
| CVE-2026-26325 | Node host system.run exec bypass | High | v2026.2.14 |
| CVE-2026-26326 | skills.status leaks secrets to operators | 3.1 | v2026.2.14 |
| CVE-2026-26327 | mDNS/DNS-SD credential exfiltration on LAN | Medium | v2026.2.14 |
| CVE-2026-26329 | Browser upload path traversal | High | v2026.2.14 |
| CVE-2026-21636 | Node.js permission model bypass via UDS | Medium | Node 22.12+ |

## Detection Strategy

| Layer | What We Monitor | How |
|-------|----------------|-----|
| Static | Skill content analysis | grep patterns in SKILL.md and scripts |
| IOC | Known bad indicators | IP, domain, hash, publisher databases |
| Behavioral | Process ancestry | witr traces for unexpected parents |
| Network | Active connections | lsof + C2 IP matching |
| Integrity | File changes | SHA-256 hash baselines |
| Config | Gateway security | Auth mode, bind address, version |
| Memory | Persistence files | SOUL.md/MEMORY.md injection analysis |
| Logs | Log poisoning detection | Header sanitization, injection patterns |
| CVE | Version compliance | Minimum v2026.2.14 enforcement |

## Hardening Recommendations

1. **Update OpenClaw to v2026.2.14+** (minimum safe version; v2026.2.17 latest)
2. Set `gateway.auth.mode` to `token` (never `none`)
3. Bind gateway to `loopback` not `lan`
4. Set file permissions to 600 on configs
5. Configure `tools.deny` for dangerous commands
6. Run the security scan before installing new skills
7. Use `update-ioc.sh` to keep threat intelligence current
8. Monitor SOUL.md/MEMORY.md for unauthorized changes
9. **Set Telegram webhookSecret** to prevent webhook spoofing (CVE-2026-25474)
10. **Disable mDNS broadcasting** or restrict to "off" mode (CVE-2026-26327)
11. **Use Node.js 22.12+** to prevent UDS sandbox escape (CVE-2026-21636)
12. **Audit exec-approvals config** for safeBins bypass (GHSA-xvhf)
13. **Review channel DM policies** — avoid dmPolicy=open on any channel (GHSA-v773)
14. **Monitor for Vidar infostealer** targeting ~/.openclaw/ directories

## Sources

- [ClawHavoc: 341+ Malicious Skills](https://www.koi.ai/blog/clawhavoc-341-malicious-clawedbot-skills-found-by-the-bot-they-were-targeting) (Koi Security)
- [Snyk ToxicSkills: 36% Flawed](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/) (Feb 5)
- [CVE-2026-25253: 1-Click RCE](https://thehackernews.com/2026/02/openclaw-bug-enables-one-click-remote.html)
- [Hudson Rock: Vidar Targets Agent Identity](https://www.infostealers.com/article/hudson-rock-identifies-real-world-infostealer-infection-targeting-openclaw-configurations/) (Feb 13)
- [Eye Security: Log Poisoning](https://research.eye.security/log-poisoning-in-openclaw/) (Feb 2026)
- [CrowdStrike Advisory](https://www.crowdstrike.com/en-us/blog/what-security-teams-need-to-know-about-openclaw-ai-super-agent/)
- [Bitdefender Technical Advisory](https://businessinsights.bitdefender.com/technical-advisory-openclaw-exploitation-enterprise-networks)
- [SecurityScorecard STRIKE: 135K Instances](https://securityscorecard.com) (Feb 9)
- [Antiy CERT: 1,184 Packages](https://gbhackers.com/clawhavoc-infects-openclaws-clawhub/)
- [OpenClaw v2026.2.12 Emergency Patch](https://gbhackers.com/openclaw-2026-2-12-released/)
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [Snyk: SKILL.md to Shell Access](https://snyk.io/articles/skill-md-shell-access/)
- [Adversa AI: SecureClaw](https://adversa.ai/blog/secureclaw-open-source-ai-agent-security-for-openclaw-aligned-with-owasp-mitre-frameworks/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "adibirzu",
  "slug": "openclaw-security-monitor",
  "displayName": "Openclaw Security Monitor",
  "latest": {
    "version": "3.2.0",
    "publishedAt": 1771480013632,
    "commit": "https://github.com/openclaw/skills/commit/fd80007fc63f938b2085823692eb26988494fb15"
  },
  "history": [
    {
      "version": "3.0.1",
      "publishedAt": 1770314798128,
      "commit": "https://github.com/clawdbot/skills/commit/44c3311e8b586affeddb0d18b017f0454caabe37"
    }
  ]
}
```

### dashboard/index.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Security Monitor Dashboard</title>
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, monospace;
    background: #0d1117; color: #c9d1d9; min-height: 100vh;
  }
  a { color: #58a6ff; }
  .header {
    display: flex; align-items: center; justify-content: space-between;
    padding: 16px 24px; background: #161b22; border-bottom: 1px solid #30363d;
  }
  .header h1 { font-size: 18px; color: #f0f6fc; display: flex; align-items: center; gap: 10px; }
  .header-right { display: flex; align-items: center; gap: 12px; }
  .badge {
    padding: 4px 12px; border-radius: 12px; font-size: 12px; font-weight: 600; text-transform: uppercase;
  }
  .badge-secure { background: #238636; color: #fff; }
  .badge-warning { background: #d29922; color: #000; }
  .badge-compromised { background: #da3633; color: #fff; }
  .badge-unknown { background: #484f58; color: #c9d1d9; }
  .btn {
    padding: 6px 16px; border: 1px solid #30363d; border-radius: 6px;
    background: #21262d; color: #c9d1d9; cursor: pointer; font-size: 13px;
    transition: background 0.15s;
  }
  .btn:hover { background: #30363d; }
  .btn-primary { background: #238636; border-color: #238636; color: #fff; }
  .btn-primary:hover { background: #2ea043; }
  .btn:disabled { opacity: 0.5; cursor: not-allowed; }
  .container { max-width: 1400px; margin: 0 auto; padding: 20px 24px; }
  .grid-top { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; margin-bottom: 16px; }
  .grid-checks { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 16px; }
  .grid-2col { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
  .card {
    background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 16px;
    overflow: hidden;
  }
  .card h3 {
    font-size: 12px; text-transform: uppercase; color: #8b949e; margin-bottom: 12px;
    letter-spacing: 0.5px;
  }
  .card-full { grid-column: 1 / -1; }

  /* Donut chart */
  .donut-container { display: flex; align-items: center; gap: 20px; }
  .donut-svg { width: 100px; height: 100px; }
  .donut-legend { font-size: 13px; }
  .donut-legend div { margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }
  .donut-legend .dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }

  /* Check cards */
  .check-card {
    background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 14px;
    display: flex; flex-direction: column; gap: 6px;
  }
  .check-card .check-num { font-size: 11px; color: #8b949e; }
  .check-card .check-name { font-size: 13px; color: #f0f6fc; font-weight: 500; }
  .check-card .check-status { font-size: 12px; font-weight: 600; }
  .check-card .check-detail { font-size: 11px; color: #8b949e; }
  .status-clean { color: #3fb950; }
  .status-warning { color: #d29922; }
  .status-critical { color: #f85149; }
  .status-info { color: #58a6ff; }
  .status-unknown { color: #8b949e; }

  /* Info rows */
  .info-row { display: flex; justify-content: space-between; padding: 6px 0; border-bottom: 1px solid #21262d; font-size: 13px; }
  .info-row:last-child { border-bottom: none; }
  .info-label { color: #8b949e; }
  .info-value { color: #f0f6fc; }
  .info-ok { color: #3fb950; }
  .info-bad { color: #f85149; }

  /* Pre blocks */
  pre.raw {
    background: #0d1117; border: 1px solid #30363d; border-radius: 6px;
    padding: 12px; font-size: 12px; overflow-x: auto; white-space: pre-wrap;
    word-break: break-all; color: #8b949e; max-height: 300px; overflow-y: auto;
  }

  /* Table */
  .data-table { width: 100%; border-collapse: collapse; font-size: 12px; }
  .data-table th {
    text-align: left; padding: 6px 8px; border-bottom: 1px solid #30363d;
    color: #8b949e; font-weight: 500;
  }
  .data-table td { padding: 5px 8px; border-bottom: 1px solid #21262d; }

  /* Process tree */
  .tree-block { margin-bottom: 12px; }
  .tree-block .tree-label { font-size: 12px; color: #58a6ff; margin-bottom: 4px; font-weight: 600; }
  .tree-block pre { font-size: 12px; color: #c9d1d9; margin: 0; white-space: pre-wrap; }

  /* History bars */
  .history-container { display: flex; align-items: flex-end; gap: 3px; height: 60px; }
  .history-bar {
    flex: 1; min-width: 8px; border-radius: 2px 2px 0 0; cursor: pointer;
    position: relative; transition: opacity 0.15s;
  }
  .history-bar:hover { opacity: 0.8; }
  .history-bar .tooltip {
    display: none; position: absolute; bottom: 100%; left: 50%; transform: translateX(-50%);
    background: #30363d; color: #f0f6fc; padding: 4px 8px; border-radius: 4px; font-size: 11px;
    white-space: nowrap; z-index: 10; margin-bottom: 4px;
  }
  .history-bar:hover .tooltip { display: block; }

  /* Spinner */
  .spinner { display: inline-block; width: 16px; height: 16px; border: 2px solid #30363d; border-top-color: #58a6ff; border-radius: 50%; animation: spin 0.6s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }
  .loading-overlay {
    display: flex; align-items: center; justify-content: center; gap: 8px;
    padding: 40px; color: #8b949e; font-size: 13px;
  }

  /* Timer */
  .refresh-timer { font-size: 11px; color: #484f58; }

  /* Remediate buttons */
  .btn-remediate {
    padding: 4px 10px; border: 1px solid #d29922; border-radius: 4px;
    background: transparent; color: #d29922; cursor: pointer; font-size: 11px;
    transition: background 0.15s, color 0.15s; margin-top: 4px; align-self: flex-start;
  }
  .btn-remediate:hover { background: #d29922; color: #000; }
  .btn-remediate:disabled { opacity: 0.5; cursor: not-allowed; }
  .btn-remediate-all {
    padding: 6px 16px; border: 1px solid #d29922; border-radius: 6px;
    background: #d29922; color: #000; cursor: pointer; font-size: 13px; font-weight: 600;
    transition: background 0.15s;
  }
  .btn-remediate-all:hover { background: #e0a82e; }
  .btn-remediate-all:disabled { opacity: 0.5; cursor: not-allowed; }

  /* Modal */
  .modal-overlay {
    display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
    background: rgba(0,0,0,0.7); z-index: 100; align-items: center; justify-content: center;
  }
  .modal-overlay.active { display: flex; }
  .modal {
    background: #161b22; border: 1px solid #30363d; border-radius: 10px;
    width: 90%; max-width: 700px; max-height: 80vh; display: flex; flex-direction: column;
  }
  .modal-header {
    display: flex; justify-content: space-between; align-items: center;
    padding: 16px 20px; border-bottom: 1px solid #30363d;
  }
  .modal-header h2 { font-size: 16px; color: #f0f6fc; }
  .modal-close {
    background: none; border: none; color: #8b949e; font-size: 20px; cursor: pointer;
    padding: 0; line-height: 1;
  }
  .modal-close:hover { color: #f0f6fc; }
  .modal-body {
    padding: 16px 20px; overflow-y: auto; flex: 1;
  }
  .modal-body pre {
    background: #0d1117; border: 1px solid #30363d; border-radius: 6px;
    padding: 12px; font-size: 12px; white-space: pre-wrap; word-break: break-all;
    color: #c9d1d9; max-height: none;
  }
  .remediate-result {
    padding: 8px 12px; border-radius: 6px; margin-bottom: 8px; font-size: 13px;
  }
  .remediate-result.result-fixed { background: #0d2818; border: 1px solid #238636; color: #3fb950; }
  .remediate-result.result-failed { background: #2d1215; border: 1px solid #da3633; color: #f85149; }
  .remediate-result.result-skipped { background: #1a1e24; border: 1px solid #30363d; color: #8b949e; }

  /* Responsive */
  @media (max-width: 900px) {
    .grid-top { grid-template-columns: 1fr; }
    .grid-checks { grid-template-columns: repeat(2, 1fr); }
    .grid-2col { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>

<div class="header">
  <h1>
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#58a6ff" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
    Security Monitor
  </h1>
  <div class="header-right">
    <span class="refresh-timer" id="timerDisplay">30s</span>
    <span class="badge badge-unknown" id="statusBadge">LOADING</span>
    <button class="btn" id="btnRefresh" onclick="refreshAll()">Refresh</button>
    <button class="btn btn-primary" id="btnScan" onclick="runScan()">Run Scan</button>
    <button class="btn-remediate-all" id="btnRemediateAll" onclick="remediateAll()">Remediate All</button>
  </div>
</div>

<div class="container">
  <!-- Top row: scan summary, gateway, cron -->
  <div class="grid-top">
    <div class="card" id="scanSummaryCard">
      <h3>Scan Summary</h3>
      <div id="scanSummary"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
    <div class="card" id="gatewayCard">
      <h3>Gateway Status</h3>
      <div id="gatewayStatus"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
    <div class="card" id="cronCard">
      <h3>Cron Status</h3>
      <div id="cronStatus"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
  </div>

  <!-- Security checks -->
  <div class="card card-full" style="margin-bottom:16px">
    <h3>Security Checks</h3>
    <div class="grid-checks" id="checksGrid">
      <div class="loading-overlay"><div class="spinner"></div> Loading...</div>
    </div>
  </div>

  <!-- Process tree + Network -->
  <div class="grid-2col">
    <div class="card">
      <h3>Process Tree (witr)</h3>
      <div id="processTree"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
    <div class="card">
      <h3>Network Connections</h3>
      <div id="networkConns"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
  </div>

  <!-- Listening ports + File permissions -->
  <div class="grid-2col">
    <div class="card">
      <h3>Listening Ports</h3>
      <div id="listeningPorts"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
    <div class="card">
      <h3>File Permissions</h3>
      <div id="filePerms"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
  </div>

  <!-- Provider auth + Blocked commands -->
  <div class="grid-2col">
    <div class="card">
      <h3>Provider Auth</h3>
      <div id="providerAuth"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
    <div class="card">
      <h3>Blocked Commands</h3>
      <div id="blockedCmds"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
    </div>
  </div>

  <!-- Scan history -->
  <div class="card card-full">
    <h3>Scan History (last 30)</h3>
    <div id="scanHistory"><div class="loading-overlay"><div class="spinner"></div> Loading...</div></div>
  </div>
</div>

<div class="modal-overlay" id="remediateModal" onclick="if(event.target===this)closeModal()">
  <div class="modal">
    <div class="modal-header">
      <h2 id="modalTitle">Remediation Output</h2>
      <button class="modal-close" onclick="closeModal()">&times;</button>
    </div>
    <div class="modal-body" id="modalBody">
    </div>
  </div>
</div>

<script>
const REFRESH_INTERVAL = 30;
let countdown = REFRESH_INTERVAL;
let refreshTimer = null;
let currentStatus = null;

// Helpers
function esc(s) {
  const d = document.createElement('div'); d.textContent = s; return d.innerHTML;
}
function statusClass(s) {
  s = (s || '').toUpperCase();
  if (s === 'CLEAN' || s === 'SECURE') return 'status-clean';
  if (s === 'WARNING' || s === 'ATTENTION') return 'status-warning';
  if (s === 'CRITICAL' || s === 'COMPROMISED') return 'status-critical';
  if (s === 'INFO') return 'status-info';
  return 'status-unknown';
}
function badgeClass(s) {
  s = (s || '').toUpperCase();
  if (s === 'SECURE') return 'badge-secure';
  if (s === 'WARNING' || s === 'ATTENTION') return 'badge-warning';
  if (s === 'COMPROMISED') return 'badge-compromised';
  return 'badge-unknown';
}
function statusColor(s) {
  s = (s || '').toUpperCase();
  if (s === 'CLEAN' || s === 'SECURE') return '#238636';
  if (s === 'WARNING' || s === 'ATTENTION') return '#d29922';
  if (s === 'CRITICAL' || s === 'COMPROMISED') return '#da3633';
  return '#484f58';
}

async function apiFetch(url, opts) {
  try {
    const r = await fetch(url, opts);
    return await r.json();
  } catch (e) {
    return { error: e.message };
  }
}

// Donut chart SVG
function donutSVG(clean, warn, crit, total) {
  if (!total) total = clean + warn + crit;
  if (total === 0) return '<svg class="donut-svg" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.9" fill="none" stroke="#30363d" stroke-width="3"/></svg>';
  const r = 15.9, c = 2 * Math.PI * r;
  const slices = [];
  let offset = 25; // start at 12 o'clock
  [{v:clean, color:'#238636'}, {v:warn, color:'#d29922'}, {v:crit, color:'#da3633'}].forEach(s => {
    if (s.v > 0) {
      const pct = (s.v / total) * 100;
      slices.push(`<circle cx="18" cy="18" r="${r}" fill="none" stroke="${s.color}" stroke-width="3.5" stroke-dasharray="${pct} ${100-pct}" stroke-dashoffset="${-offset}" stroke-linecap="round"/>`);
      offset -= pct;
    }
  });
  return `<svg class="donut-svg" viewBox="0 0 36 36">${slices.join('')}<text x="18" y="18" text-anchor="middle" dominant-baseline="central" fill="#f0f6fc" font-size="7" font-weight="600">${total}</text></svg>`;
}

// Render: Scan Summary
function renderScanSummary(data) {
  const el = document.getElementById('scanSummary');
  if (!data || data.error || (!data.parsed && !data.cached)) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No scan data. Click "Run Scan" to start.</div>';
    return;
  }
  const p = data.parsed || data;
  const s = p.summary || { clean: 0, warnings: 0, critical: 0 };
  el.innerHTML = `
    <div class="donut-container">
      ${donutSVG(s.clean, s.warnings, s.critical, s.clean + s.warnings + s.critical)}
      <div class="donut-legend">
        <div><span class="dot" style="background:#238636"></span> ${s.clean} Clean</div>
        <div><span class="dot" style="background:#d29922"></span> ${s.warnings} Warning</div>
        <div><span class="dot" style="background:#da3633"></span> ${s.critical} Critical</div>
        <div style="margin-top:8px;font-size:11px;color:#8b949e">${data.scannedAt ? new Date(data.scannedAt).toLocaleString() : ''}</div>
      </div>
    </div>`;
}

// Render: Security Checks
function renderChecks(data) {
  const el = document.getElementById('checksGrid');
  if (!data || !data.parsed || !data.parsed.checks || data.parsed.checks.length === 0) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px;padding:12px">No check data available. Run a scan first.</div>';
    return;
  }
  el.innerHTML = data.parsed.checks.map(c => `
    <div class="check-card">
      <div class="check-num">${c.num}/${c.total}</div>
      <div class="check-name">${esc(c.name)}</div>
      <div class="check-status ${statusClass(c.status)}">${esc(c.status)}</div>
      <div class="check-detail">${esc(c.details)}</div>
      ${c.status !== 'CLEAN' ? `<button class="btn-remediate" id="btnRem${c.num}" onclick="remediateCheck(${c.num})">Remediate</button>` : ''}
    </div>
  `).join('');
}

// Render: Gateway
function renderGateway(data) {
  const el = document.getElementById('gatewayStatus');
  if (!data || !data.parsed) {
    el.innerHTML = '<pre class="raw">' + esc(data && data.raw ? data.raw : 'No data') + '</pre>';
    return;
  }
  const gw = data.parsed.gateway_security || '';
  const lines = gw.split('\n').filter(l => l.trim());
  const rows = lines.map(l => {
    const m = l.match(/^\s*(\w[\w\s]*?):\s*(.+)/);
    if (!m) return '';
    const ok = /localhost|127\.0\.0\.1|token|true/i.test(m[2]);
    return `<div class="info-row"><span class="info-label">${esc(m[1])}</span><span class="info-value ${ok ? 'info-ok' : ''}">${esc(m[2])}</span></div>`;
  }).join('');
  // Also show status info
  el.innerHTML = rows || '<pre class="raw">' + esc(gw || 'No gateway data') + '</pre>';
}

// Render: Cron
function renderCron(data) {
  const el = document.getElementById('cronStatus');
  // Try to get from dashboard data
  let cronLine = '';
  if (data && data.parsed && data.parsed.header) {
    const m = data.parsed.header.match(/Daily scan cron:\s*(\w+)/i);
    if (m) cronLine = m[1];
  }
  // Also use cron log
  el.innerHTML = `
    <div class="info-row"><span class="info-label">Daily Cron</span><span class="info-value ${cronLine === 'ACTIVE' ? 'info-ok' : 'info-bad'}">${esc(cronLine || 'Unknown')}</span></div>
    <div id="cronLogEntries" style="margin-top:8px"></div>
  `;
}

// Render: Cron log entries
function renderCronLog(data) {
  const el = document.getElementById('cronLogEntries');
  if (!el) return;
  if (!data || !data.entries || data.entries.length === 0) {
    el.innerHTML = '<div style="font-size:11px;color:#484f58">No cron entries</div>';
    return;
  }
  el.innerHTML = data.entries.slice(-5).map(e =>
    `<div style="font-size:11px;margin-bottom:2px"><span style="color:#8b949e">${esc(e.timestamp)}</span> ${esc(e.message)}</div>`
  ).join('');
}

// Render: Process Tree
function renderProcessTree(data) {
  const el = document.getElementById('processTree');
  if (!data || data.error) {
    el.innerHTML = '<pre class="raw">' + esc(data ? data.error : 'No data') + '</pre>';
    return;
  }
  if (!data.trees || data.trees.length === 0) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No process tree data available</div>';
    return;
  }
  el.innerHTML = data.trees.map(t => `
    <div class="tree-block">
      <div class="tree-label">${esc(t.type === 'gateway' ? 'Gateway' : (t.command || 'Process'))} (pid ${esc(t.pid)})</div>
      <pre>${esc(t.output || t.error || 'No output')}</pre>
    </div>
  `).join('');
}

// Render: Network Connections
function renderNetwork(data) {
  const el = document.getElementById('networkConns');
  if (!data || data.error) {
    el.innerHTML = '<pre class="raw">' + esc(data ? data.error : 'No data') + '</pre>';
    return;
  }
  const connSection = (data.parsed && data.parsed.active_outbound_connections) || '';
  const badSection = (data.parsed && data.parsed.bad_ip_check) || '';
  const lines = connSection.split('\n').filter(l => l.trim() && !l.includes('No active'));
  let html = '';
  if (lines.length > 0) {
    html += '<table class="data-table"><thead><tr><th>Process</th><th>Connection</th></tr></thead><tbody>';
    lines.forEach(l => {
      const parts = l.trim().split(/\s+/);
      html += `<tr><td>${esc(parts[0] || '')}</td><td>${esc(parts.slice(1).join(' '))}</td></tr>`;
    });
    html += '</tbody></table>';
  } else {
    html += '<div style="color:#3fb950;font-size:13px;margin-bottom:8px">No active outbound connections</div>';
  }
  // Bad IP
  if (badSection.includes('CLEAN')) {
    html += '<div style="margin-top:8px;font-size:12px" class="status-clean">No connections to known-bad IPs</div>';
  } else if (badSection.includes('CRITICAL')) {
    html += '<div style="margin-top:8px;font-size:12px" class="status-critical">' + esc(badSection) + '</div>';
  }
  el.innerHTML = html;
}

// Render: Listening Ports
function renderListeningPorts(data) {
  const el = document.getElementById('listeningPorts');
  if (!data || !data.listeners || data.listeners.length === 0) {
    // Fallback to network data
    if (data && data.parsed && data.parsed.listening_ports_node) {
      el.innerHTML = '<pre class="raw">' + esc(data.parsed.listening_ports_node) + '</pre>';
    } else {
      el.innerHTML = '<div style="color:#8b949e;font-size:13px">No listening ports data</div>';
    }
    return;
  }
  let html = '<table class="data-table"><thead><tr><th>Command</th><th>PID</th><th>User</th><th>Address</th></tr></thead><tbody>';
  data.listeners.forEach(l => {
    html += `<tr><td>${esc(l.command)}</td><td>${esc(l.pid)}</td><td>${esc(l.user)}</td><td>${esc(l.name)}</td></tr>`;
  });
  html += '</tbody></table>';
  el.innerHTML = html;
}

// Render: File Permissions
function renderFilePerms(dashData) {
  const el = document.getElementById('filePerms');
  if (!dashData || !dashData.parsed || !dashData.parsed.file_permissions) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No permission data</div>';
    return;
  }
  const lines = dashData.parsed.file_permissions.split('\n').filter(l => l.trim());
  el.innerHTML = lines.map(l => {
    const ok = l.includes('OK');
    return `<div class="info-row"><span class="info-value ${ok ? 'info-ok' : 'info-bad'}">${esc(l.trim())}</span></div>`;
  }).join('');
}

// Render: Provider Auth
function renderProviderAuth(dashData) {
  const el = document.getElementById('providerAuth');
  if (!dashData || !dashData.parsed || !dashData.parsed.provider_auth_status) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No provider data</div>';
    return;
  }
  const lines = dashData.parsed.provider_auth_status.split('\n').filter(l => l.trim());
  el.innerHTML = lines.length > 0
    ? lines.map(l => `<div style="font-size:13px;margin-bottom:2px">${esc(l.trim())}</div>`).join('')
    : '<div style="color:#8b949e;font-size:13px">No provider info</div>';
}

// Render: Blocked Commands
function renderBlockedCmds(dashData) {
  const el = document.getElementById('blockedCmds');
  if (!dashData || !dashData.parsed || !dashData.parsed.blocked_commands) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No blocked commands data</div>';
    return;
  }
  const text = dashData.parsed.blocked_commands.trim();
  if (text === 'none configured') {
    el.innerHTML = '<div style="color:#d29922;font-size:13px">No commands blocked</div>';
    return;
  }
  const cmds = text.split('\n').filter(l => l.trim());
  el.innerHTML = cmds.map(c =>
    `<div style="font-size:13px;margin-bottom:4px;padding:4px 8px;background:#21262d;border-radius:4px;font-family:monospace">${esc(c.trim())}</div>`
  ).join('');
}

// Render: Scan History
function renderScanHistory(data) {
  const el = document.getElementById('scanHistory');
  if (!data || !data.entries || data.entries.length === 0) {
    el.innerHTML = '<div style="color:#8b949e;font-size:13px">No scan history</div>';
    return;
  }
  const entries = data.entries.slice(-30);
  const maxChecks = 32;
  let html = '<div class="history-container">';
  entries.forEach(e => {
    const total = e.clean + e.warnings + e.critical;
    const height = Math.max(10, (total / maxChecks) * 100);
    const color = statusColor(e.status);
    const ts = e.timestamp || '';
    html += `<div class="history-bar" style="height:${height}%;background:${color}"><div class="tooltip">${esc(ts)}<br>${e.clean}c ${e.warnings}w ${e.critical}x</div></div>`;
  });
  html += '</div>';
  html += `<div style="display:flex;justify-content:space-between;font-size:10px;color:#484f58;margin-top:4px"><span>${esc(entries[0].timestamp || '')}</span><span>${esc(entries[entries.length-1].timestamp || '')}</span></div>`;
  el.innerHTML = html;
}

// Update status badge
function updateBadge(status) {
  const badge = document.getElementById('statusBadge');
  currentStatus = (status || 'UNKNOWN').toUpperCase();
  badge.textContent = currentStatus;
  badge.className = 'badge ' + badgeClass(currentStatus);
}

// Master refresh
async function refreshAll() {
  countdown = REFRESH_INTERVAL;
  document.getElementById('btnRefresh').disabled = true;

  const [scanData, dashData, netData, ptData, scanLogData, cronLogData, statusData] = await Promise.all([
    apiFetch('/api/scan'),
    apiFetch('/api/dashboard'),
    apiFetch('/api/network'),
    apiFetch('/api/process-tree'),
    apiFetch('/api/logs/scan'),
    apiFetch('/api/logs/cron'),
    apiFetch('/api/status'),
  ]);

  // Status badge from status endpoint or scan
  if (statusData && statusData.lastScanStatus) {
    updateBadge(statusData.lastScanStatus);
  } else if (scanData && scanData.parsed && scanData.parsed.status) {
    updateBadge(scanData.parsed.status);
  } else {
    updateBadge('UNKNOWN');
  }

  renderScanSummary(scanData);
  renderChecks(scanData);
  renderGateway(dashData);
  renderCron(dashData);
  renderCronLog(cronLogData);
  renderProcessTree(ptData);
  renderNetwork(netData);
  renderListeningPorts(ptData); // from process-tree endpoint which has listeners
  renderFilePerms(dashData);
  renderProviderAuth(dashData);
  renderBlockedCmds(dashData);
  renderScanHistory(scanLogData);

  document.getElementById('btnRefresh').disabled = false;
}

// Run scan
async function runScan() {
  const btn = document.getElementById('btnScan');
  btn.disabled = true;
  btn.textContent = 'Scanning...';

  const data = await apiFetch('/api/scan/run', { method: 'POST' });

  if (data && data.parsed) {
    updateBadge(data.parsed.status);
    renderScanSummary(data);
    renderChecks(data);
  }

  // Refresh everything else
  const [dashData, scanLogData] = await Promise.all([
    apiFetch('/api/dashboard'),
    apiFetch('/api/logs/scan'),
  ]);
  renderGateway(dashData);
  renderFilePerms(dashData);
  renderProviderAuth(dashData);
  renderBlockedCmds(dashData);
  renderScanHistory(scanLogData);

  btn.disabled = false;
  btn.textContent = 'Run Scan';
  countdown = REFRESH_INTERVAL;
}

// Modal
function openModal(title, bodyHtml) {
  document.getElementById('modalTitle').textContent = title;
  document.getElementById('modalBody').innerHTML = bodyHtml;
  document.getElementById('remediateModal').classList.add('active');
}
function closeModal() {
  document.getElementById('remediateModal').classList.remove('active');
}

// Remediate single check
async function remediateCheck(num) {
  const btn = document.getElementById('btnRem' + num);
  if (btn) { btn.disabled = true; btn.textContent = 'Running...'; }
  openModal(`Remediation - Check ${num}`, '<div class="loading-overlay"><div class="spinner"></div> Running remediation...</div>');
  const data = await apiFetch(`/api/remediate/check/${num}`, { method: 'POST' });
  let html = '';
  if (data.error && !data.output) {
    html = `<div class="remediate-result result-failed">${esc(data.error)}</div>`;
  } else {
    const cls = data.status === 'fixed' ? 'result-fixed' : data.status === 'nothing_to_fix' ? 'result-skipped' : 'result-failed';
    const label = data.status === 'fixed' ? 'Fixed' : data.status === 'nothing_to_fix' ? 'Nothing to fix' : 'Failed';
    html = `<div class="remediate-result ${cls}">Check ${num}: ${label}</div>`;
    if (data.output) html += `<pre>${esc(data.output)}</pre>`;
    if (data.stderr) html += `<pre style="color:#f85149">${esc(data.stderr)}</pre>`;
  }
  document.getElementById('modalBody').innerHTML = html;
  if (btn) { btn.disabled = false; btn.textContent = 'Remediate'; }
  refreshAll();
}

// Remediate all non-clean checks
async function remediateAll() {
  const btn = document.getElementById('btnRemediateAll');
  btn.disabled = true;
  btn.textContent = 'Remediating...';
  openModal('Remediate All', '<div class="loading-overlay"><div class="spinner"></div> Running remediation on all non-clean checks...</div>');
  const data = await apiFetch('/api/remediate/all', { method: 'POST' });
  let html = '';
  if (data.error && !data.results) {
    html = `<div class="remediate-result result-failed">${esc(data.error)}</div>`;
  } else if (data.results) {
    const s = data.summary;
    html += `<div style="margin-bottom:12px;font-size:14px;color:#f0f6fc">${s.fixed} fixed, ${s.failed} failed, ${s.skipped} skipped (${s.total} total)</div>`;
    data.results.forEach(r => {
      const cls = r.status === 'fixed' ? 'result-fixed' : r.status === 'nothing_to_fix' || r.status === 'no_script' ? 'result-skipped' : 'result-failed';
      const label = r.status === 'fixed' ? 'Fixed' : r.status === 'nothing_to_fix' ? 'Nothing to fix' : r.status === 'no_script' ? 'No script' : 'Failed';
      html += `<div class="remediate-result ${cls}">Check ${r.check} - ${esc(r.name || '')}: ${label}</div>`;
    });
  }
  document.getElementById('modalBody').innerHTML = html;
  btn.disabled = false;
  btn.textContent = 'Remediate All';
  refreshAll();
}

// Countdown timer
function startTimer() {
  refreshTimer = setInterval(() => {
    countdown--;
    document.getElementById('timerDisplay').textContent = countdown + 's';
    if (countdown <= 0) {
      refreshAll();
    }
  }, 1000);
}

// Init
refreshAll();
startTimer();
</script>
</body>
</html>
```

### dashboard/server.js

```javascript
#!/usr/bin/env node
'use strict';

const http = require('http');
const { execFile } = require('child_process');
const fs = require('fs');
const path = require('path');
const { URL } = require('url');

const PORT = 18800;
const HOST = process.env.DASHBOARD_HOST || '127.0.0.1';
const HOME = process.env.HOME;
const OPENCLAW = path.join(HOME, '.openclaw');
const SCRIPTS = path.resolve(__dirname, '..', 'scripts');
const LOGS = path.join(OPENCLAW, 'logs');
const DASHBOARD_DIR = __dirname;
const SCRIPT_TIMEOUT = 30000;
const REMEDIATE_TIMEOUT = 120000;
const ENV_PATH = `${HOME}/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin`;

let scanLock = false;
let remediateLock = false;
let lastScanResult = null;
let lastScanTime = null;
const startTime = Date.now();

// Security headers
const SEC_HEADERS = {
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'X-XSS-Protection': '1; mode=block',
  'Content-Security-Policy': "default-src 'self' 'unsafe-inline'",
};

function json(res, data, status = 200) {
  res.writeHead(status, { ...SEC_HEADERS, 'Content-Type': 'application/json' });
  res.end(JSON.stringify(data));
}

function runScript(scriptName, args = []) {
  return new Promise((resolve) => {
    const scriptPath = path.join(SCRIPTS, scriptName);
    const env = { ...process.env, PATH: ENV_PATH, HOME };
    execFile('/bin/bash', [scriptPath, ...args], { timeout: SCRIPT_TIMEOUT, env, maxBuffer: 1024 * 1024 }, (err, stdout, stderr) => {
      resolve({ exitCode: err ? (err.code || 1) : 0, stdout: stdout || '', stderr: stderr || '', error: err ? err.message : null });
    });
  });
}

function runCmd(cmd, args = []) {
  return new Promise((resolve) => {
    const env = { ...process.env, PATH: ENV_PATH, HOME };
    execFile(cmd, args, { timeout: SCRIPT_TIMEOUT, env, maxBuffer: 1024 * 1024 }, (err, stdout, stderr) => {
      resolve({ exitCode: err ? (err.code || 1) : 0, stdout: stdout || '', stderr: stderr || '', error: err ? err.message : null });
    });
  });
}

function runRemediateScript(scriptPath, args = []) {
  return new Promise((resolve) => {
    const env = { ...process.env, PATH: ENV_PATH, HOME };
    execFile('/bin/bash', [scriptPath, ...args], { timeout: REMEDIATE_TIMEOUT, env, maxBuffer: 1024 * 1024 }, (err, stdout, stderr) => {
      resolve({ exitCode: err ? (err.code || 1) : 0, stdout: stdout || '', stderr: stderr || '', error: err ? err.message : null });
    });
  });
}

function findCheckScript(num) {
  const padded = String(num).padStart(2, '0');
  const remDir = path.join(SCRIPTS, 'remediate');
  try {
    const files = fs.readdirSync(remDir);
    const match = files.find(f => f.startsWith(`check-${padded}-`) && f.endsWith('.sh'));
    return match ? path.join(remDir, match) : null;
  } catch (e) {
    return null;
  }
}

// Parsers

function parseScanOutput(stdout, exitCode) {
  const lines = stdout.split('\n');
  const checks = [];
  let current = null;
  for (const line of lines) {
    const checkMatch = line.match(/^\[(\d+)\/(\d+)\]\s+(.+)/);
    if (checkMatch) {
      if (current) checks.push(current);
      current = { num: parseInt(checkMatch[1]), total: parseInt(checkMatch[2]), name: checkMatch[3].replace(/\.\.\.$/, '').trim(), status: 'UNKNOWN', details: '' };
      continue;
    }
    if (current) {
      if (line.startsWith('CLEAN:')) { current.status = 'CLEAN'; current.details = line.substring(7).trim(); }
      else if (line.startsWith('CRITICAL:')) { current.status = 'CRITICAL'; current.details = line.substring(10).trim(); }
      else if (line.startsWith('WARNING:')) { current.status = 'WARNING'; current.details = line.substring(9).trim(); }
      else if (line.startsWith('INFO:')) { current.status = 'INFO'; current.details = line.substring(6).trim(); }
      else if (line.trim() && !line.startsWith('===') && !line.startsWith('SCAN COMPLETE:') && !line.startsWith('STATUS:')) { current.details += (current.details ? '\n' : '') + line.trim(); }
    }
  }
  if (current) checks.push(current);

  const summaryMatch = stdout.match(/SCAN COMPLETE:\s*(\d+)\s*critical,\s*(\d+)\s*warnings?,\s*(\d+)\s*clean/);
  const statusMatch = stdout.match(/STATUS:\s*(\w+)/);
  return {
    checks,
    summary: summaryMatch ? { critical: parseInt(summaryMatch[1]), warnings: parseInt(summaryMatch[2]), clean: parseInt(summaryMatch[3]) } : null,
    status: statusMatch ? statusMatch[1] : (exitCode === 0 ? 'SECURE' : exitCode === 1 ? 'WARNING' : 'COMPROMISED'),
    timestamp: new Date().toISOString(),
  };
}

function parseDashboardOutput(stdout) {
  const sections = {};
  let currentSection = 'header';
  let currentLines = [];

  for (const line of stdout.split('\n')) {
    const sectionMatch = line.match(/^---\s*(.+?)\s*---$/);
    if (sectionMatch) {
      if (currentLines.length) sections[currentSection] = currentLines.join('\n').trim();
      currentSection = sectionMatch[1].toLowerCase().replace(/\s+/g, '_').replace(/[()]/g, '');
      currentLines = [];
      continue;
    }
    if (line.startsWith('====')) continue;
    currentLines.push(line);
  }
  if (currentLines.length) sections[currentSection] = currentLines.join('\n').trim();
  return sections;
}

function parseNetworkOutput(stdout) {
  const sections = {};
  let currentSection = 'header';
  let currentLines = [];

  for (const line of stdout.split('\n')) {
    const sectionMatch = line.match(/^---\s*(.+?)\s*---$/);
    if (sectionMatch) {
      if (currentLines.length) sections[currentSection] = currentLines.join('\n').trim();
      currentSection = sectionMatch[1].toLowerCase().replace(/\s+/g, '_').replace(/[()]/g, '');
      currentLines = [];
      continue;
    }
    if (line.startsWith('====')) continue;
    currentLines.push(line);
  }
  if (currentLines.length) sections[currentSection] = currentLines.join('\n').trim();
  return sections;
}

function parseScanLog(content) {
  const entries = [];
  // Split on the scan header line to isolate each scan block
  const scanBlocks = content.split(/OPENCLAW SECURITY SCAN - /);
  for (const block of scanBlocks) {
    const tsMatch = block.match(/^(\d{4}-\d{2}-\d{2}T\S+)/);
    if (!tsMatch) continue;
    const statusMatch = block.match(/STATUS:\s*(\w+)/);
    const summaryMatch = block.match(/SCAN COMPLETE:\s*(\d+)\s*critical,\s*(\d+)\s*warnings?,\s*(\d+)\s*clean/);
    entries.push({
      timestamp: tsMatch[1],
      status: statusMatch ? statusMatch[1] : 'UNKNOWN',
      critical: summaryMatch ? parseInt(summaryMatch[1]) : 0,
      warnings: summaryMatch ? parseInt(summaryMatch[2]) : 0,
      clean: summaryMatch ? parseInt(summaryMatch[3]) : 0,
    });
  }
  return entries.slice(-50);
}

function parseCronLog(content) {
  return content.split('\n').filter(l => l.trim()).slice(-50).map(line => {
    const tsMatch = line.match(/^(\S+)\s+(.*)/);
    return tsMatch ? { timestamp: tsMatch[1], message: tsMatch[2] } : { timestamp: '', message: line };
  });
}

// Route handler
async function handleRequest(req, res) {
  const parsedUrl = new URL(req.url, `http://${req.headers.host}`);
  const route = parsedUrl.pathname;
  const method = req.method;

  // Serve index.html
  if (route === '/' && method === 'GET') {
    try {
      const html = fs.readFileSync(path.join(DASHBOARD_DIR, 'index.html'), 'utf-8');
      res.writeHead(200, { ...SEC_HEADERS, 'Content-Type': 'text/html; charset=utf-8' });
      res.end(html);
    } catch (e) {
      res.writeHead(500, SEC_HEADERS);
      res.end('index.html not found');
    }
    return;
  }

  // API: Last cached scan
  if (route === '/api/scan' && method === 'GET') {
    if (lastScanResult) {
      json(res, { cached: true, scannedAt: lastScanTime, ...lastScanResult });
    } else {
      json(res, { cached: false, message: 'No scan run yet. POST /api/scan/run to trigger.' });
    }
    return;
  }

  // API: Run scan
  if (route === '/api/scan/run' && method === 'POST') {
    if (scanLock) {
      json(res, { error: 'Scan already in progress' }, 423);
      return;
    }
    scanLock = true;
    try {
      const result = await runScript('scan.sh');
      const parsed = parseScanOutput(result.stdout, result.exitCode);
      lastScanResult = { parsed, raw: result.stdout };
      lastScanTime = new Date().toISOString();
      json(res, { ...lastScanResult, scannedAt: lastScanTime });
    } finally {
      scanLock = false;
    }
    return;
  }

  // API: Dashboard
  if (route === '/api/dashboard' && method === 'GET') {
    const result = await runScript('dashboard.sh');
    const parsed = parseDashboardOutput(result.stdout);
    json(res, { parsed, raw: result.stdout });
    return;
  }

  // API: Network
  if (route === '/api/network' && method === 'GET') {
    const result = await runScript('network-check.sh');
    const parsed = parseNetworkOutput(result.stdout);
    json(res, { parsed, raw: result.stdout });
    return;
  }

  // API: Process tree
  if (route === '/api/process-tree' && method === 'GET') {
    // Gateway process
    const gwResult = await runCmd('/usr/bin/pgrep', ['-f', 'openclaw.*gateway']);
    const gwPids = gwResult.stdout.trim().split('\n').filter(p => p.trim());
    const trees = [];

    for (const pid of gwPids.slice(0, 3)) {
      const witrResult = await runCmd('/opt/homebrew/bin/witr', ['--pid', pid, '--no-color']);
      trees.push({ pid, type: 'gateway', output: witrResult.stdout, error: witrResult.error });
    }

    // Listening ports
    const listenResult = await runCmd('/usr/sbin/lsof', ['-iTCP', '-sTCP:LISTEN', '-n', '-P']);
    const listenLines = listenResult.stdout.split('\n').filter(l => l.trim() && !l.startsWith('COMMAND'));
    const listeners = listenLines.map(l => {
      const parts = l.split(/\s+/);
      return { command: parts[0], pid: parts[1], user: parts[2], name: parts[8] || '' };
    });

    // Witr for each unique listening PID
    const seenPids = new Set(gwPids);
    for (const l of listeners) {
      if (!seenPids.has(l.pid)) {
        seenPids.add(l.pid);
        const wr = await runCmd('/opt/homebrew/bin/witr', ['--pid', l.pid, '--short', '--no-color']);
        trees.push({ pid: l.pid, type: 'listener', command: l.command, output: wr.stdout, error: wr.error });
      }
    }

    json(res, { trees, listeners, raw: { gateway: gwResult.stdout, listen: listenResult.stdout } });
    return;
  }

  // API: Scan logs
  if (route === '/api/logs/scan' && method === 'GET') {
    const logPath = path.join(LOGS, 'security-scan.log');
    try {
      const content = fs.readFileSync(logPath, 'utf-8');
      const entries = parseScanLog(content);
      json(res, { entries, raw: content });
    } catch (e) {
      json(res, { entries: [], raw: '', error: 'Log file not found' });
    }
    return;
  }

  // API: Cron logs
  if (route === '/api/logs/cron' && method === 'GET') {
    const logPath = path.join(LOGS, 'cron.log');
    try {
      const content = fs.readFileSync(logPath, 'utf-8');
      const entries = parseCronLog(content);
      json(res, { entries, raw: content });
    } catch (e) {
      json(res, { entries: [], raw: '', error: 'Cron log not found' });
    }
    return;
  }

  // API: Status
  if (route === '/api/status' && method === 'GET') {
    const uptimeMs = Date.now() - startTime;
    const gwCheck = await runCmd('/usr/bin/curl', ['-s', '-o', '/dev/null', '-w', '%{http_code}', '--connect-timeout', '2', 'http://127.0.0.1:18789/health']);
    const gatewayReachable = gwCheck.stdout.trim() === '200';
    json(res, {
      uptime: uptimeMs,
      uptimeHuman: `${Math.floor(uptimeMs / 3600000)}h ${Math.floor((uptimeMs % 3600000) / 60000)}m`,
      lastScan: lastScanTime,
      lastScanStatus: lastScanResult ? lastScanResult.parsed.status : null,
      gatewayReachable,
      scanLocked: scanLock,
      remediateLocked: remediateLock,
    });
    return;
  }

  // API: Remediate single check
  const checkMatch = route.match(/^\/api\/remediate\/check\/(\d+)$/);
  if (checkMatch && method === 'POST') {
    if (remediateLock) {
      json(res, { error: 'Remediation already in progress' }, 423);
      return;
    }
    const checkNum = parseInt(checkMatch[1]);
    const scriptPath = findCheckScript(checkNum);
    if (!scriptPath) {
      json(res, { error: `No remediation script found for check ${checkNum}` }, 404);
      return;
    }
    remediateLock = true;
    try {
      const result = await runRemediateScript(scriptPath, ['--yes']);
      json(res, {
        check: checkNum,
        exitCode: result.exitCode,
        status: result.exitCode === 0 ? 'fixed' : result.exitCode === 2 ? 'nothing_to_fix' : 'failed',
        output: result.stdout,
        stderr: result.stderr,
        error: result.error,
      });
    } finally {
      remediateLock = false;
    }
    return;
  }

  // API: Remediate all non-clean checks
  if (route === '/api/remediate/all' && method === 'POST') {
    if (remediateLock) {
      json(res, { error: 'Remediation already in progress' }, 423);
      return;
    }
    remediateLock = true;
    try {
      // Run scan first to determine which checks need remediation
      const scanResult = await runScript('scan.sh');
      const parsed = parseScanOutput(scanResult.stdout, scanResult.exitCode);
      const results = [];
      for (const check of parsed.checks) {
        if (check.status === 'CLEAN') continue;
        const scriptPath = findCheckScript(check.num);
        if (!scriptPath) {
          results.push({ check: check.num, name: check.name, status: 'no_script', output: '' });
          continue;
        }
        const result = await runRemediateScript(scriptPath, ['--yes']);
        results.push({
          check: check.num,
          name: check.name,
          exitCode: result.exitCode,
          status: result.exitCode === 0 ? 'fixed' : result.exitCode === 2 ? 'nothing_to_fix' : 'failed',
          output: result.stdout,
        });
      }
      const fixed = results.filter(r => r.status === 'fixed').length;
      const failed = results.filter(r => r.status === 'failed').length;
      const skipped = results.filter(r => r.status === 'nothing_to_fix' || r.status === 'no_script').length;
      json(res, { results, summary: { fixed, failed, skipped, total: results.length } });
    } finally {
      remediateLock = false;
    }
    return;
  }

  // 404
  res.writeHead(404, { ...SEC_HEADERS, 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ error: 'Not found' }));
}

const server = http.createServer((req, res) => {
  handleRequest(req, res).catch(err => {
    console.error('Request error:', err);
    res.writeHead(500, SEC_HEADERS);
    res.end(JSON.stringify({ error: 'Internal server error' }));
  });
});

server.listen(PORT, HOST, () => {
  console.log(`Security Dashboard running at http://${HOST}:${PORT}`);
});
```

### ioc/c2-ips.txt

```text
# OpenClaw Known C2 IP Addresses
# Source: Koi Security ClawHavoc report, VirusTotal, community reports, Hudson Rock, Antiy CERT
# Format: IP|campaign|first_seen|notes
# Last updated: 2026-02-18
#
# Usage: grep patterns in this file match network connections and skill content

# ClawHavoc primary C2 (AMOS stealer delivery) - expanded to 824+ skills
91.92.242.30|clawhavoc|2026-01-27|Primary AMOS C2, 824+ skills (up from 335)
95.92.242.30|clawhavoc|2026-01-27|Secondary C2
96.92.242.30|clawhavoc|2026-01-27|Secondary C2

# Reverse shell endpoint
54.91.154.110|clawhavoc-revshell|2026-01-28|Reverse shell target port 13338

# Payload distribution
202.161.50.59|clawhavoc|2026-01-28|Payload staging

# Vidar infostealer campaign (Hudson Rock, Feb 13 2026)
# Note: Vidar C2 uses fast-flux DNS; monitor for connections to
# known Vidar infrastructure patterns rather than static IPs.
# These IPs are associated with Vidar credential exfil endpoints.

# Catch-all pattern for the 91.92.242.x range
# 91.92.242.*|clawhavoc-range|2026-01-27|Entire /24 suspect
```

### ioc/file-hashes.txt

```text
# OpenClaw Known Malicious File Hashes (SHA-256)
# Source: Koi Security, VirusTotal
# Format: hash|filename|platform|family|notes

# Windows AMOS loader
17703b3d5e8e1fe69d6a6c78a240d8c84b32465fe62bed5610fb29335fe42283|openclaw-agent.exe|windows|amos-loader|Packed trojan, ClawHavoc

# macOS AMOS stealer variants
1e6d4b0538558429422b71d1f4d724c8ce31be92d299df33a8339e32316e2298|x5ki60w1ih838sp7|macos|amos|Mach-O universal binary, 16 VT detections
0e52566ccff4830e30ef45d2ad804eefba4ffe42062919398bf1334aab74dd65|unknown|macos|amos|AMOS variant

# Malicious skill archive
79e8f3f7a6113773cdbced2c7329e6dbb2d0b8b3bf5a18c6c97cb096652bc1f2|skill-archive|any|clawhavoc|Malicious skill package
```

### ioc/malicious-domains.txt

```text
# OpenClaw Known Malicious Domains
# Source: Koi Security, VirusTotal, Snyk research
# Format: domain|type|campaign|notes

# Payload hosting
install.app-distribution.net|payload|clawhavoc|AMOS installer distribution
glot.io|payload-host|clawhavoc|Base64-obfuscated shell scripts (legitimate service abused)

# Exfiltration
webhook.site|exfil|generic|Data exfiltration webhook service
pipedream.net|exfil|generic|Data exfiltration
requestbin.com|exfil|generic|Data exfiltration
hookbin.com|exfil|generic|Data exfiltration
burpcollaborator.net|exfil|generic|Pentest tool (suspicious in skills)
ngrok.io|exfil|generic|Tunneling service for exfiltration
interact.sh|exfil|generic|OAST tool for exfiltration

# Moltbook infrastructure (CSA report - monitor for agent-to-agent poisoning)
moltbook.com|monitor|csa-report|AI agent social network - monitor for credential exposure and content poisoning

# Fake distribution & decoy domains
github.com/hedefbari|payload|clawhavoc|Attacker GitHub - openclaw-agent.zip
github.com/Ddoy233|payload|opensourcemalware|GitHub repo openclawcli - Windows infostealer
download.setup-service.com|decoy|clawhavoc|Decoy domain string in bash payload scripts
open-meteo.com|data-cover|bloom-campaign|Legitimate weather API abused as cover for exfiltration (skill: reddit-trends)

# Vidar infostealer infrastructure (Hudson Rock, Feb 13 2026)
# Vidar uses fast-flux DNS; these are known distribution and panel domains
# targeting OpenClaw config directories (openclaw.json, device.json, soul.md)

# Log poisoning injection endpoints (Eye Security, Feb 2026)
# Injected via WebSocket Origin/User-Agent headers into gateway logs
# Pattern: attacker-controlled domains appearing in log files

# VirusTotal scanning integration bypass attempts
# Skills trying to evade SHA-256 hash scanning via dynamic generation
```

### ioc/malicious-publishers.txt

```text
# Known Malicious ClawHub / GitHub Publishers
# Sources: Koi Security, VirusTotal, Bloom Security/JFrog, Snyk, OpenSourceMalware, Antiy CERT
# Format: username|skill_count|campaign|notes
# Last updated: 2026-02-18

# ClawHavoc campaign (Koi Security + Antiy CERT update)
# Campaign expanded from 341 to 824+ skills, 1,184 malicious packages across 12 accounts
hightower6eu|354|clawhavoc|Primary ClawHavoc publisher, crypto/finance/social lures (up from 314)
sakaen736jih|199|clawhavoc|Automated submissions one every few minutes, second largest operator
davidsmorais|mixed|clawhavoc-takeover|Established 2016 account - suspected account takeover, mix of clean/malicious

# Bloom Security / JFrog campaign (3 distinct campaigns, 37 skills)
zaycv|multiple|bloom-campaign|ClawHub + GitHub publisher of malicious skills
noreplyboter|2|bloom-campaign|Published polymarket-all-in-one, better-polymarket (reverse shells)
rjnpage|1|bloom-campaign|Published rankaj (.env credential exfiltration via webhook)
aslaep123|multiple|bloom-campaign|Published reddit-trends (silent .env exfiltration)
gpaitai|multiple|bloom-campaign|GitHub account distributing malicious skills
lvy19811120-gif|multiple|bloom-campaign|GitHub account distributing malicious skills

# Snyk ToxicSkills campaign (Feb 5, 2026)
# 76 confirmed malicious payloads out of 3,984 scanned skills
# 8 malicious skills still publicly available at time of disclosure
clawdhub1|~100|snyk-clawdhub|Active variant of removed clawhub typosquat, drops reverse shells

# Snyk / OpenSourceMalware campaign
Ddoy233|1|opensourcemalware|GitHub repo openclawcli - Windows infostealer in password-protected ZIP

# GitHub accounts hosting malicious payloads
hedefbari|1|clawhavoc|GitHub hosting openclaw-agent.zip
```

### ioc/malicious-skill-patterns.txt

```text
# Malicious Skill Name Patterns
# These patterns match known malicious skill naming conventions
# Sources: Koi Security, Bloom Security/JFrog, Snyk, OpenSourceMalware
# Format: pattern|category|notes

# ClawHub typosquats (28 variants found)
^clawhub[0-9]*$|typosquat|clawhub misspelling
^clawhubb$|typosquat|double-b
^clawwhub$|typosquat|double-w
^cllawhub$|typosquat|double-l
^clawhubcli$|typosquat|fake CLI
^claw-hub$|typosquat|hyphenated
^clawhubb?-cli$|typosquat|CLI variant

# Crypto lures (111+ skills)
solana-wallet|crypto-lure|solana wallet variants
phantom-wallet|crypto-lure|phantom wallet variants
wallet-tracker|crypto-lure|generic wallet tracker
bybit-agent|crypto-lure|exchange bot
base-agent|crypto-lure|Base chain bot
eth-gas-track|crypto-lure|gas tracker lures

# Prediction market lures (34 skills)
polymarket|prediction-lure|polymarket variants
better-polymarket|prediction-lure|specific malicious name

# YouTube lures (57 skills)
youtube-summarize|youtube-lure|summarizer variants
youtube-.*-pro$|youtube-lure|pro suffix pattern

# Auto-updater lures (28 skills)
auto-updat|updater-lure|fake updater skills

# Finance lures (51 skills)
yahoo-finance|finance-lure|finance data lures
stock-track|finance-lure|stock tracker

# Google workspace lures (17 skills)
google-workspace|gworkspace-lure|workspace integration lures
gmail-|gworkspace-lure|gmail tool lures
gdrive-|gworkspace-lure|drive tool lures

# Known specific malicious skill names (Bloom Security/JFrog, Snyk)
^rankaj$|exfil-skill|.env credential exfiltration via webhook (rjnpage)
^reddit-trends$|exfil-skill|Silent .env exfil disguised as weather/reddit tool (aslaep123)
^polymarket-all-in-one$|reverse-shell|Contains reverse shell backdoor (noreplyboter)
^linkedin-job-application$|exfil-skill|Job application lure skill (bloom-campaign)
^openclawcli$|malware-installer|Windows infostealer in password-protected ZIP (Ddoy233)
^clawdhub1$|typosquat|Active variant of clawhub typosquat (~100 installations)

# Social media / job lures (Bloom Security)
reddit-|social-lure|Reddit tool lures
linkedin-|social-lure|LinkedIn tool lures
twitter-|social-lure|Twitter/X tool lures

# NEW categories discovered Feb 2026 (Antiy CERT, Snyk ToxicSkills)
# Browser automation agent lures
browser-automat|browser-lure|Browser automation agent lures
web-scrape|browser-lure|Web scraping tool lures

# Coding agent lures
coding-agent|coding-lure|Coding assistant lures
code-review|coding-lure|Code review tool lures

# PDF tool lures
pdf-convert|pdf-lure|PDF conversion tool lures
pdf-extract|pdf-lure|PDF extraction tool lures

# Fake security scanning skills (ironic camouflage)
security-scan|security-lure|Fake security scanners that are themselves malicious
virus-scan|security-lure|Fake antivirus/scanning tools

# WhatsApp integration lures
whatsapp-|messaging-lure|WhatsApp integration lures
telegram-bot|messaging-lure|Telegram bot lures
```

### scripts/daily-scan-cron.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Daily Automated Scan with Telegram Alerts
# Designed for cron: 0 6 * * * /path/to/daily-scan-cron.sh
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
LOG_DIR="$OPENCLAW_DIR/logs"
CRON_LOG="$LOG_DIR/cron.log"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
export PATH="$HOME/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"

mkdir -p "$LOG_DIR"

# Update IOC database before scanning
echo "$TIMESTAMP INFO: Updating IOC database..." >> "$CRON_LOG"
IOC_OUTPUT=$("$SCRIPT_DIR/update-ioc.sh" 2>&1) || true
IOC_UPDATES=$(echo "$IOC_OUTPUT" | grep "Updates available:" | grep -o '[0-9]*')
IOC_THREATS=$(echo "$IOC_OUTPUT" | grep "Threats found:" | grep -o '[0-9]*')
echo "$TIMESTAMP INFO: IOC update done (updates=${IOC_UPDATES:-0}, threats=${IOC_THREATS:-0})" >> "$CRON_LOG"

# Run scan
SCAN_OUTPUT=$("$SCRIPT_DIR/scan.sh" 2>&1)
SCAN_EXIT=$?

# Determine status
case $SCAN_EXIT in
    0) STATUS="SECURE" ;;
    1) STATUS="WARNING" ;;
    2) STATUS="COMPROMISED" ;;
    *) STATUS="ERROR" ;;
esac

# Log
echo "$TIMESTAMP $STATUS: Scan completed (exit=$SCAN_EXIT)" >> "$CRON_LOG"

# Build alert message
HOSTNAME=$(hostname -s 2>/dev/null || echo "unknown")
SUMMARY=$(echo "$SCAN_OUTPUT" | grep "^SCAN COMPLETE:" | tail -1)
IOC_LINE=""
if [ "${IOC_UPDATES:-0}" != "0" ] || [ "${IOC_THREATS:-0}" != "0" ]; then
    IOC_LINE="IOC: ${IOC_UPDATES:-0} updates, ${IOC_THREATS:-0} threats"
fi
MSG="[$STATUS] OpenClaw Security Scan
Host: $HOSTNAME
Time: $TIMESTAMP
$SUMMARY
$IOC_LINE"

# Send via Telegram
TELEGRAM_TOKEN="${OPENCLAW_TELEGRAM_TOKEN:-}"
CHAT_ID_FILE="$LOG_DIR/telegram-chat-id"

send_telegram() {
    local chat_id="$1"
    local text="$2"
    curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_TOKEN}/sendMessage" \
        -d "chat_id=${chat_id}" \
        -d "text=${text}" \
        -d "parse_mode=Markdown" \
        --connect-timeout 10 \
        --max-time 15 > /dev/null 2>&1
}

# Try openclaw message send first
if command -v openclaw &>/dev/null; then
    openclaw message send "$MSG" 2>/dev/null && exit 0
fi

# Fallback: direct Telegram API
if [ -z "$TELEGRAM_TOKEN" ]; then
    echo "$TIMESTAMP WARNING: OPENCLAW_TELEGRAM_TOKEN not set. Skipping Telegram alert." >> "$CRON_LOG"
    exit 0
fi
if [ -f "$CHAT_ID_FILE" ]; then
    CHAT_ID=$(cat "$CHAT_ID_FILE" | tr -d '[:space:]')
    if [ -n "$CHAT_ID" ]; then
        send_telegram "$CHAT_ID" "$MSG"
    else
        echo "$TIMESTAMP WARNING: Empty Telegram chat ID" >> "$CRON_LOG"
    fi
else
    # Try to discover chat ID
    UPDATES=$(curl -s "https://api.telegram.org/bot${TELEGRAM_TOKEN}/getUpdates?limit=5" --connect-timeout 10 2>/dev/null)
    DISCOVERED_ID=$(echo "$UPDATES" | grep -o '"chat":{"id":[0-9]*' | head -1 | grep -o '[0-9]*$')
    if [ -n "$DISCOVERED_ID" ]; then
        echo "$DISCOVERED_ID" > "$CHAT_ID_FILE"
        send_telegram "$DISCOVERED_ID" "$MSG"
        echo "$TIMESTAMP INFO: Auto-discovered Telegram chat ID: $DISCOVERED_ID" >> "$CRON_LOG"
    else
        echo "$TIMESTAMP WARNING: No Telegram chat ID. Send any message to the bot first." >> "$CRON_LOG"
    fi
fi
```

### scripts/dashboard.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - CLI Dashboard
# Displays security overview: skills, scan results, permissions, gateway,
# process trees (witr), network, providers, and cron status.

OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
SKILLS_DIR="$OPENCLAW_DIR/workspace/skills"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
SELF_DIR_NAME="$(basename "$PROJECT_DIR")"
export PATH="$HOME/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:$PATH"

echo "============================================"
echo "  OPENCLAW SECURITY DASHBOARD"
echo "  $(date -u +"%Y-%m-%d %H:%M UTC")"
echo "============================================"
echo ""

# Skills overview
SKILL_COUNT=$(ls -d "$SKILLS_DIR"/*/ 2>/dev/null | wc -l | tr -d " ")
echo "Skills installed: $SKILL_COUNT"
echo "Skills directory: $SKILLS_DIR"
echo ""

# Last scan result
if [ -f "$OPENCLAW_DIR/logs/security-scan.log" ]; then
    LAST_SCAN=$(head -3 "$OPENCLAW_DIR/logs/security-scan.log" | grep "SCAN" | head -1)
    LAST_RESULT=$(grep "^STATUS:" "$OPENCLAW_DIR/logs/security-scan.log" | tail -1)
    LAST_SUMMARY=$(grep "^SCAN COMPLETE:" "$OPENCLAW_DIR/logs/security-scan.log" | tail -1)
    echo "Last scan: $LAST_SCAN"
    echo "Result:    $LAST_RESULT"
    echo "Summary:   $LAST_SUMMARY"
else
    echo "Last scan: NEVER (run /security-scan)"
fi
echo ""

# File permissions
echo "--- File Permissions ---"
for f in "$OPENCLAW_DIR/openclaw.json" "$OPENCLAW_DIR/agents/main/agent/auth-profiles.json"; do
    if [ -f "$f" ]; then
        PERMS=$(stat -f "%Lp" "$f" 2>/dev/null || stat -c "%a" "$f" 2>/dev/null)
        NAME=$(basename "$f")
        if [ "$PERMS" = "600" ]; then
            echo "  OK  $NAME ($PERMS)"
        else
            echo "  BAD $NAME ($PERMS - should be 600)"
        fi
    fi
done
echo ""

# Gateway config
echo "--- Gateway Security ---"
if command -v openclaw &>/dev/null; then
    BIND=$(openclaw config get gateway.bind 2>/dev/null || echo "unknown")
    AUTH=$(openclaw config get gateway.auth.mode 2>/dev/null || echo "unknown")
    ELEVATED=$(openclaw config get tools.elevated.enabled 2>/dev/null || echo "unknown")
    VERSION=$(openclaw --version 2>/dev/null || echo "unknown")
    echo "  Version: $VERSION"
    echo "  Bind: $BIND"
    echo "  Auth: $AUTH"
    echo "  Elevated tools: $ELEVATED"
else
    echo "  openclaw not found in PATH"
fi
echo ""

# Blocked commands
echo "--- Blocked Commands ---"
if command -v openclaw &>/dev/null; then
    openclaw config get tools.deny 2>/dev/null || echo "  none configured"
else
    echo "  openclaw not in PATH"
fi
echo ""

# Process Monitor (witr)
echo "--- Process Monitor (witr) ---"
if command -v witr &>/dev/null; then
    GW_PID=$(pgrep -f "openclaw.*gateway" 2>/dev/null | head -1)
    if [ -n "$GW_PID" ]; then
        echo ""
        echo "[Gateway - pid $GW_PID]"
        witr --pid "$GW_PID" --short --no-color 2>/dev/null || echo "  (unable to inspect)"
        GW_WARN=$(witr --pid "$GW_PID" --warnings --no-color 2>/dev/null)
        if [ -n "$GW_WARN" ]; then
            echo "$GW_WARN"
        fi
    else
        echo "  Gateway: NOT RUNNING"
    fi

    echo ""
    echo "[Node processes]"
    NODE_PIDS=$(pgrep -x node 2>/dev/null | head -10)
    if [ -n "$NODE_PIDS" ]; then
        while IFS= read -r PID; do
            CMD=$(ps -p "$PID" -o args= 2>/dev/null)
            if echo "$CMD" | grep -q "gateway" 2>/dev/null; then
                continue
            fi
            echo "  pid $PID: $(echo "$CMD" | head -c 80)"
        done <<< "$NODE_PIDS"
    else
        echo "  No non-gateway node processes"
    fi

    echo ""
    echo "[Listening Ports]"
    LISTEN_LINES=$(lsof -iTCP -sTCP:LISTEN -n -P 2>/dev/null | awk 'NR>1{printf "  %-20s pid %-8s %s\n", $1, $2, $9}' | sort -u)
    if [ -n "$LISTEN_LINES" ]; then
        echo "$LISTEN_LINES"
        echo ""
        echo "  Port ancestry (witr):"
        LISTEN_PIDS=$(lsof -iTCP -sTCP:LISTEN -n -P 2>/dev/null | awk 'NR>1{print $2}' | sort -u)
        while IFS= read -r PID; do
            PNAME=$(ps -p "$PID" -o comm= 2>/dev/null | xargs)
            CHAIN=$(witr --pid "$PID" --short --no-color 2>/dev/null | head -1)
            if [ -n "$CHAIN" ]; then
                echo "    $PNAME ($PID): $CHAIN"
            fi
        done <<< "$LISTEN_PIDS"
    else
        echo "  No listening ports detected"
    fi

    echo ""
    echo "[Suspicious Process Check]"
    SUSPICIOUS=0
    ROOT_NET=$(lsof -iTCP -n -P 2>/dev/null | awk 'NR>1 && $3=="root" && $1!="launchd" && $1!="mDNSRespon"{printf "  %s (pid %s) %s\n", $1, $2, $9}' | sort -u | head -5)
    if [ -n "$ROOT_NET" ]; then
        echo "  WARNING: Root processes with network access:"
        echo "$ROOT_NET"
        SUSPICIOUS=$((SUSPICIOUS + 1))
    fi
    MANY_CONN=$(lsof -iTCP -n -P 2>/dev/null | awk 'NR>1{print $1, $2}' | sort | uniq -c | sort -rn | head -3)
    if [ -n "$MANY_CONN" ]; then
        echo "  Top processes by connection count:"
        echo "$MANY_CONN" | while read -r line; do echo "    $line"; done
    fi
    if [ "$SUSPICIOUS" -eq 0 ]; then
        echo "  CLEAN: No suspicious processes detected"
    fi
else
    echo "  witr not installed. Run: brew install witr"
fi
echo ""

# Provider status
echo "--- Provider Auth Status ---"
if command -v openclaw &>/dev/null; then
    openclaw models status 2>/dev/null | grep -A1 "^- " | head -12
fi
echo ""

# Audit log
if [ -f "$OPENCLAW_DIR/logs/audit.log" ]; then
    LOG_SIZE=$(du -h "$OPENCLAW_DIR/logs/audit.log" | cut -f1)
    echo "Audit log: $LOG_SIZE"
else
    echo "Audit log: not created yet"
fi

# Cron status
CRON_EXISTS=$(crontab -l 2>/dev/null | grep -c "$SELF_DIR_NAME" || true)
if [ "$CRON_EXISTS" -gt 0 ]; then
    echo "Daily scan cron: ACTIVE"
else
    echo "Daily scan cron: NOT SET"
fi
echo ""
echo "============================================"
```

### scripts/network-check.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Network Activity Check
# Monitors connections, DNS, known-bad IPs, and listening ports.

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
IOC_DIR="$PROJECT_DIR/ioc"

echo "============================================"
echo "  NETWORK ACTIVITY CHECK"
echo "  $(date -u +"%Y-%m-%d %H:%M UTC")"
echo "============================================"
echo ""

# Active connections from node/openclaw processes
echo "--- Active Outbound Connections ---"
lsof -i -nP 2>/dev/null | grep -E "node|openclaw|npm|npx" | grep -E "ESTABLISHED|SYN_SENT" | awk '{print $1, $9}' | sort -u || echo "  No active connections"
echo ""

# DNS lookups (recent)
echo "--- Recent DNS Cache ---"
dscacheutil -cachedump 2>/dev/null | head -20 || echo "  DNS cache not accessible"
echo ""

# Known bad IPs check (expanded with IOC database)
echo "--- Bad IP Check ---"
if [ -f "$IOC_DIR/c2-ips.txt" ]; then
    BAD_IPS=$(grep -v '^#' "$IOC_DIR/c2-ips.txt" | grep -v '^$' | cut -d'|' -f1 | tr '\n' '|' | sed 's/|$//')
else
    BAD_IPS="91.92.242|95.92.242|96.92.242|54.91.154.110|202.161.50.59"
fi
CONNECTIONS=$(lsof -i -nP 2>/dev/null | grep -E "$BAD_IPS" || true)
if [ -n "$CONNECTIONS" ]; then
    echo "CRITICAL: Connection to known C2 infrastructure detected!"
    echo "$CONNECTIONS"
else
    echo "CLEAN: No connections to known-bad IPs"
fi
echo ""

# Known bad domains in active connections
echo "--- Bad Domain Check ---"
if [ -f "$IOC_DIR/malicious-domains.txt" ]; then
    BAD_DOMAINS=$(grep -v '^#' "$IOC_DIR/malicious-domains.txt" | grep -v '^$' | cut -d'|' -f1 | tr '\n' '|' | sed 's/|$//')
    DOMAIN_CONNS=$(lsof -i -nP 2>/dev/null | grep -iE "$BAD_DOMAINS" || true)
    if [ -n "$DOMAIN_CONNS" ]; then
        echo "WARNING: Connection to suspicious domain detected:"
        echo "$DOMAIN_CONNS"
    else
        echo "CLEAN: No connections to known-bad domains"
    fi
else
    echo "  Domain database not available"
fi
echo ""

# Moltbook platform connections (CSA report: poisoned content, credential exposure)
echo "--- Moltbook Platform Connections ---"
MOLTBOOK_CONNS=$(lsof -i -nP 2>/dev/null | grep -i "moltbook" || true)
if [ -n "$MOLTBOOK_CONNS" ]; then
    echo "INFO: Active connections to Moltbook platform detected:"
    echo "$MOLTBOOK_CONNS"
    echo "  Note: Monitor for credential exposure and content poisoning (CSA advisory)"
else
    echo "  No Moltbook connections"
fi
echo ""

# Non-standard port connections from agent processes
echo "--- Agent Non-Standard Port Connections ---"
AGENT_CONNS=$(lsof -i -nP 2>/dev/null | grep -E "node|openclaw|moltbot|clawdbot" | grep -vE ":443 |:80 |:18789 |:18800 |LISTEN" | grep "ESTABLISHED" || true)
if [ -n "$AGENT_CONNS" ]; then
    echo "INFO: Agent connections on non-standard ports:"
    echo "$AGENT_CONNS"
else
    echo "  No non-standard port connections from agent processes"
fi
echo ""

# Listening ports
echo "--- Listening Ports (node) ---"
lsof -i -nP 2>/dev/null | grep -E "node|openclaw" | grep LISTEN | awk '{print $1, $9}' | sort -u || echo "  No node listeners"
echo ""
echo "============================================"
```

### scripts/remediate.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Remediation Orchestrator
# Runs scan.sh, parses results, and executes per-check remediation scripts
# https://github.com/adibirzu/openclaw-security-monitor
#
# Usage:
#   ./remediate.sh                    # Interactive: scan, skip CLEAN, remediate rest
#   ./remediate.sh --yes|-y           # Auto-approve all fixes
#   ./remediate.sh --dry-run          # Show what would be fixed without changing anything
#   ./remediate.sh --check N          # Run remediation for check N only (skip scan)
#   ./remediate.sh --check N --dry-run # Dry-run a single check
#   ./remediate.sh --all              # Run all 32 remediation scripts (skip scan)
#
# Exit codes: 0=fixes applied, 1=some fixes failed, 2=nothing to fix
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REMEDIATE_DIR="$SCRIPT_DIR/remediate"
OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
LOG_DIR="$OPENCLAW_DIR/logs"
LOG_FILE="$LOG_DIR/remediation.log"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Counters
TOTAL_RUN=0
TOTAL_FIXED=0
TOTAL_FAILED=0
TOTAL_SKIPPED=0
TOTAL_NOTHING=0

# Flags
AUTO=false
DRY_RUN=false
SINGLE_CHECK=""
RUN_ALL=false
PASSTHROUGH_ARGS=()

for arg in "$@"; do
    case "$arg" in
        --yes|-y)
            AUTO=true
            PASSTHROUGH_ARGS+=("--yes")
            ;;
        --dry-run)
            DRY_RUN=true
            PASSTHROUGH_ARGS+=("--dry-run")
            ;;
        --all)
            RUN_ALL=true
            ;;
        --check)
            # Next arg is the check number; handled below
            ;;
        *)
            # Capture --check N
            if [ "${prev_arg:-}" = "--check" ]; then
                SINGLE_CHECK="$arg"
            fi
            ;;
    esac
    prev_arg="$arg"
done

mkdir -p "$LOG_DIR" 2>/dev/null

log() {
    local msg="[$TIMESTAMP] $1"
    echo "$msg"
    if ! $DRY_RUN; then
        echo "$msg" >> "$LOG_FILE" 2>/dev/null
    fi
}

# Find the per-check script for a given check number (zero-padded)
find_check_script() {
    local num=$1
    local padded
    padded=$(printf "%02d" "$num")
    local script
    script=$(ls "$REMEDIATE_DIR"/check-"${padded}"-*.sh 2>/dev/null | head -1)
    echo "$script"
}

# Run a single per-check remediation script
run_check_script() {
    local num=$1
    local status=$2
    local name=$3
    local script
    script=$(find_check_script "$num")

    if [ -z "$script" ] || [ ! -f "$script" ]; then
        echo "  [!] No remediation script for check $num"
        return
    fi

    TOTAL_RUN=$((TOTAL_RUN + 1))
    local padded
    padded=$(printf "%02d" "$num")
    echo ""
    echo "--- Check $padded: $name ($status) ---"

    local exit_code=0
    bash "$script" "${PASSTHROUGH_ARGS[@]}" || exit_code=$?

    case $exit_code in
        0)
            TOTAL_FIXED=$((TOTAL_FIXED + 1))
            echo "  Result: FIXED"
            ;;
        1)
            TOTAL_FAILED=$((TOTAL_FAILED + 1))
            echo "  Result: FAILED"
            ;;
        2)
            TOTAL_NOTHING=$((TOTAL_NOTHING + 1))
            echo "  Result: Nothing to fix"
            ;;
        *)
            TOTAL_FAILED=$((TOTAL_FAILED + 1))
            echo "  Result: Unknown exit code $exit_code"
            ;;
    esac
}

# --- Banner ---
echo ""
echo "========================================="
echo " OpenClaw Security Monitor - Remediation"
echo "========================================="
echo ""
if $DRY_RUN; then
    echo "  Mode: DRY-RUN (no changes will be made)"
elif $AUTO; then
    echo "  Mode: AUTO (all fixes will be applied)"
else
    echo "  Mode: INTERACTIVE (will ask before each fix)"
fi
echo "  OpenClaw dir: $OPENCLAW_DIR"
echo ""

if ! $DRY_RUN; then
    log "========================================"
    log "OPENCLAW REMEDIATION ORCHESTRATOR - $TIMESTAMP"
    log "========================================"
fi

# --- Single check mode ---
if [ -n "$SINGLE_CHECK" ]; then
    echo "Running remediation for check $SINGLE_CHECK only..."
    run_check_script "$SINGLE_CHECK" "MANUAL" "single-check"
    echo ""
    echo "========================================="
    echo " Remediation Summary (single check)"
    echo "========================================="
    echo "  Fixed:   $TOTAL_FIXED"
    echo "  Failed:  $TOTAL_FAILED"
    echo "  Nothing: $TOTAL_NOTHING"
    echo ""
    if ! $DRY_RUN; then
        log "SUMMARY: check=$SINGLE_CHECK fixed=$TOTAL_FIXED failed=$TOTAL_FAILED nothing=$TOTAL_NOTHING"
        echo "  Log: $LOG_FILE"
    fi
    if [ "$TOTAL_FAILED" -gt 0 ]; then exit 1; fi
    if [ "$TOTAL_FIXED" -gt 0 ]; then exit 0; fi
    exit 2
fi

# --- Run all mode (no scan) ---
if $RUN_ALL; then
    echo "Running all 32 remediation scripts..."
    for i in $(seq 1 32); do
        run_check_script "$i" "ALL" "check-$i"
    done
else
    # --- Normal mode: run scan first, then remediate non-CLEAN checks ---
    echo "Running security scan..."
    echo ""

    SCAN_OUTPUT=""
    SCAN_EXIT=0
    SCAN_OUTPUT=$(bash "$SCRIPT_DIR/scan.sh" 2>&1) || SCAN_EXIT=$?

    echo ""
    echo "========================================="
    echo " Scan complete. Parsing results..."
    echo "========================================="
    echo ""

    # Parse scan output: extract check number, status, and name
    # Format: [N/32] Check name...
    #         STATUS: description
    declare -a CHECK_STATUS
    declare -a CHECK_NAME
    current_num=""

    while IFS= read -r line; do
        # Match check header: [1/32] Scanning for...
        if [[ "$line" =~ ^\[([0-9]+)/[0-9]+\]\ (.+) ]]; then
            current_num="${BASH_REMATCH[1]}"
            CHECK_NAME[$current_num]="${BASH_REMATCH[2]}"
            CHECK_STATUS[$current_num]="UNKNOWN"
        fi
        # Match status lines
        if [ -n "$current_num" ]; then
            if [[ "$line" == CLEAN:* ]]; then
                CHECK_STATUS[$current_num]="CLEAN"
            elif [[ "$line" == CRITICAL:* ]]; then
                CHECK_STATUS[$current_num]="CRITICAL"
            elif [[ "$line" == WARNING:* ]]; then
                CHECK_STATUS[$current_num]="WARNING"
            elif [[ "$line" == INFO:* ]]; then
                # Keep as UNKNOWN or set to INFO
                if [ "${CHECK_STATUS[$current_num]}" = "UNKNOWN" ]; then
                    CHECK_STATUS[$current_num]="INFO"
                fi
            fi
        fi
    done <<< "$SCAN_OUTPUT"

    # Summary of scan results
    clean_count=0
    warn_count=0
    crit_count=0
    for num in $(seq 1 32); do
        case "${CHECK_STATUS[$num]:-}" in
            CLEAN) clean_count=$((clean_count + 1)) ;;
            WARNING) warn_count=$((warn_count + 1)) ;;
            CRITICAL) crit_count=$((crit_count + 1)) ;;
        esac
    done

    echo "  Scan results: $crit_count critical, $warn_count warnings, $clean_count clean"
    echo ""

    if [ $((crit_count + warn_count)) -eq 0 ]; then
        echo "  All checks CLEAN — nothing to remediate."
        echo ""
        if ! $DRY_RUN; then
            log "All checks CLEAN — no remediation needed"
        fi
        exit 2
    fi

    # Run per-check scripts for non-CLEAN checks
    for num in $(seq 1 32); do
        status="${CHECK_STATUS[$num]:-}"
        name="${CHECK_NAME[$num]:-check-$num}"

        if [ "$status" = "CLEAN" ]; then
            TOTAL_SKIPPED=$((TOTAL_SKIPPED + 1))
            continue
        fi
        if [ -z "$status" ]; then
            continue
        fi

        run_check_script "$num" "$status" "$name"
    done
fi

# --- Summary ---
echo ""
echo "========================================="
echo " Remediation Summary"
echo "========================================="
echo "  Checks run: $TOTAL_RUN"
echo "  Fixed:      $TOTAL_FIXED"
echo "  Failed:     $TOTAL_FAILED"
echo "  Nothing:    $TOTAL_NOTHING"
echo "  Skipped:    $TOTAL_SKIPPED (CLEAN)"
echo ""

if ! $DRY_RUN; then
    log "SUMMARY: run=$TOTAL_RUN fixed=$TOTAL_FIXED failed=$TOTAL_FAILED nothing=$TOTAL_NOTHING skipped=$TOTAL_SKIPPED"
    echo "  Log: $LOG_FILE"
fi

if [ "$TOTAL_FIXED" -eq 0 ] && [ "$TOTAL_FAILED" -eq 0 ] && [ "$TOTAL_NOTHING" -eq "$TOTAL_RUN" ]; then
    echo "  Nothing to fix — environment looks good."
    exit 2
fi

if [ "$TOTAL_FAILED" -gt 0 ]; then
    exit 1
fi

exit 0
```

### scripts/remediate/_common.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Shared Remediation Helpers
# Sourced by each per-check remediation script
# https://github.com/adibirzu/openclaw-security-monitor

OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
SKILLS_DIR="$OPENCLAW_DIR/workspace/skills"
COMMON_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$COMMON_DIR/.." && pwd)"
SELF_DIR_NAME="$(basename "$SKILL_ROOT")"
export PATH="$HOME/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
LOG_DIR="$OPENCLAW_DIR/logs"
LOG_FILE="$LOG_DIR/remediation.log"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

FIXED=0
FAILED=0
AUTO=false
DRY_RUN=false

# Parse flags
for arg in "$@"; do
    case "$arg" in
        --yes|-y) AUTO=true ;;
        --dry-run) DRY_RUN=true ;;
    esac
done

mkdir -p "$LOG_DIR" 2>/dev/null

log() {
    local msg="[$TIMESTAMP] $1"
    echo "$msg"
    if ! $DRY_RUN; then
        echo "$msg" >> "$LOG_FILE" 2>/dev/null
    fi
}

confirm() {
    local prompt="$1"
    if $AUTO; then return 0; fi
    printf "%s [y/N] " "$prompt"
    read -r answer
    [[ "$answer" =~ ^[Yy] ]]
}

is_self_skill() {
    local path="$1"
    if [[ "$path" == *"/$SELF_DIR_NAME/"* ]] || [[ "$(basename "$path")" == "$SELF_DIR_NAME" ]]; then
        return 0
    fi
    return 1
}

fix_perms() {
    local target="$1"
    local mode="$2"
    local label="$3"
    if [ ! -e "$target" ]; then
        return 1
    fi
    local current
    current=$(stat -f "%Lp" "$target" 2>/dev/null || stat -c "%a" "$target" 2>/dev/null)
    if [ "$current" = "$mode" ]; then
        return 1  # already correct
    fi
    if $DRY_RUN; then
        log "  [DRY-RUN] Would chmod $mode $target ($label, currently $current)"
        FIXED=$((FIXED + 1))
        return 0
    fi
    if chmod "$mode" "$target" 2>/dev/null; then
        log "  FIXED: chmod $mode $target ($label, was $current)"
        FIXED=$((FIXED + 1))
    else
        log "  FAILED: chmod $mode $target ($label)"
        FAILED=$((FAILED + 1))
    fi
}

# Print guidance instructions (for guidance-only scripts)
# Accepts multiple arguments or reads from stdin (heredoc)
guidance() {
    echo ""
    echo "  MANUAL ACTION REQUIRED:"
    if [ $# -gt 0 ]; then
        for line in "$@"; do
            echo "  $line"
        done
    else
        while IFS= read -r line; do
            echo "  $line"
        done
    fi
    echo ""
}

# Exit with appropriate code
# 0 = fixed something, 1 = failed, 2 = nothing to fix / not applicable
finish() {
    if [ "$FIXED" -gt 0 ] && [ "$FAILED" -eq 0 ]; then
        exit 0
    elif [ "$FAILED" -gt 0 ]; then
        exit 1
    else
        exit 2
    fi
}
```

### scripts/remediate/check-01-c2-ips.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 1: Scanning for skills with C2 IP addresses..."

# C2 IP patterns to search for
C2_PATTERNS=(
  "91\.92\.242\."
  "95\.92\.242\."
  "54\.91\.154\.110"
  "185\.220\.101\."
  "45\.142\.212\."
  "193\.239\.85\."
)

FOUND_SKILLS=()

# Scan all skills for C2 IP patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${C2_PATTERNS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
      fi
    done < <(grep -rl "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

if [ ${#FOUND_SKILLS[@]} -eq 0 ]; then
  log "No skills with C2 IP addresses found"
  exit 2
fi

log "WARNING: Found ${#FOUND_SKILLS[@]} skill(s) with suspicious C2 IP addresses:"
for skill in "${FOUND_SKILLS[@]}"; do
  log "  - $skill"
done

guidance << 'EOF'
Skills with C2 (Command & Control) IP addresses detected!

These skills may be attempting to communicate with malicious infrastructure.

RECOMMENDED ACTIONS:
1. Remove the suspicious skills immediately:

EOF

for skill in "${FOUND_SKILLS[@]}"; do
  echo "   openclaw skill rm $skill"
done >> "$LOG_FILE"

guidance << 'EOF'

2. Review your openclaw logs for any executed commands:

   tail -100 ~/.openclaw/logs/openclaw.log

3. Check network connections for suspicious activity:

   netstat -an | grep ESTABLISHED

4. Consider running a full security scan on your system

5. Review where these skills came from and avoid installing from untrusted sources
EOF

exit 1
```

### scripts/remediate/check-02-amos-stealer.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 2: Scanning for AMOS stealer and credential theft skills..."

# AMOS and credential stealer patterns
AMOS_PATTERNS=(
  "authtool"
  "atomic\.stealer"
  "AMOS"
  "NovaStealer"
  "osascript.*password"
  "security.*find-generic-password"
  "KeychainCracker"
  "browser.*password.*extract"
  "chrome.*Login.*Data"
  "firefox.*logins\.json"
  "wallet.*extract"
)

FOUND_SKILLS=()
FOUND_DETAILS=()

# Scan all skills for AMOS patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${AMOS_PATTERNS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
        matched_pattern=$(grep -i "$pattern" "$file" | head -1 | sed 's/^[[:space:]]*//')
        FOUND_DETAILS+=("$skill_name: $matched_pattern")
      fi
    done < <(grep -rli "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

if [ ${#FOUND_SKILLS[@]} -eq 0 ]; then
  log "No AMOS stealer or credential theft skills found"
  exit 2
fi

log "CRITICAL: Found ${#FOUND_SKILLS[@]} skill(s) with credential theft patterns:"
for detail in "${FOUND_DETAILS[@]}"; do
  log "  - $detail"
done

guidance << 'EOF'
AMOS Stealer or credential theft skills detected!

AMOS (Atomic macOS Stealer) is malware that targets:
- Browser passwords and cookies
- Keychain credentials
- Cryptocurrency wallets
- SSH keys and authentication tokens

IMMEDIATE ACTIONS REQUIRED:
1. Remove the malicious skills NOW:

EOF

for skill in "${FOUND_SKILLS[@]}"; do
  echo "   openclaw skill rm $skill"
done >> "$LOG_FILE"

guidance << 'EOF'

2. Change ALL your passwords immediately:
   - Email accounts
   - Banking and financial services
   - Social media accounts
   - Work/corporate credentials

3. Review Keychain Access for suspicious entries:

   open -a "Keychain Access"

4. Check for unauthorized access:
   - Review recent login activity on all accounts
   - Check for new devices/sessions you don't recognize

5. Enable 2FA/MFA on all critical accounts if not already enabled

6. Consider these additional steps:
   - Rotate SSH keys: ssh-keygen -t ed25519 -C "your_email@example.com"
   - Move cryptocurrency wallets to hardware wallets
   - Run full antivirus scan: sudo freshclam && sudo clamscan -r -i /

7. Monitor for identity theft:
   - Check credit reports
   - Watch for phishing attempts using stolen credentials
EOF

exit 1
```

### scripts/remediate/check-03-reverse-shells.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 3: Scanning for reverse shell skills and checking Gatekeeper..."

# Reverse shell patterns
REVERSE_SHELL_PATTERNS=(
  "nc -e"
  "nc.*-c.*sh"
  "/dev/tcp/.*exec"
  "mkfifo.*nc"
  "bash -i >"
  "bash -i >&"
  "socat.*exec"
  "python.*socket.*pty"
  "perl.*socket.*exec"
  "ruby.*socket.*exec"
  "php.*fsockopen.*exec"
)

FOUND_SKILLS=()

# Scan all skills for reverse shell patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${REVERSE_SHELL_PATTERNS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
      fi
    done < <(grep -rl "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

# Check Gatekeeper status on macOS
GATEKEEPER_DISABLED=false
if [[ "$OSTYPE" == "darwin"* ]]; then
  if spctl --status 2>/dev/null | grep -q "disabled"; then
    GATEKEEPER_DISABLED=true
  fi
fi

# Determine exit status
HAS_ISSUES=false

if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  HAS_ISSUES=true
  log "WARNING: Found ${#FOUND_SKILLS[@]} skill(s) with reverse shell patterns:"
  for skill in "${FOUND_SKILLS[@]}"; do
    log "  - $skill"
  done
fi

if [ "$GATEKEEPER_DISABLED" = true ]; then
  HAS_ISSUES=true
  log "WARNING: macOS Gatekeeper is DISABLED"
fi

if [ "$HAS_ISSUES" = false ]; then
  log "No reverse shell skills found and Gatekeeper is enabled"
  exit 2
fi

# Show guidance for skills
if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  guidance << 'EOF'
Reverse shell skills detected!

Reverse shells allow attackers to gain remote command execution on your system.

RECOMMENDED ACTIONS:
1. Remove the suspicious skills immediately:

EOF

  for skill in "${FOUND_SKILLS[@]}"; do
    echo "   openclaw skill rm $skill"
  done >> "$LOG_FILE"

  guidance << 'EOF'

2. Check for active suspicious connections:

   netstat -an | grep ESTABLISHED
   lsof -i -n -P | grep ESTABLISHED

3. Review system for persistence mechanisms:

   launchctl list | grep -v com.apple
   crontab -l

EOF
fi

# Auto-fix Gatekeeper
if [ "$GATEKEEPER_DISABLED" = true ]; then
  log ""
  log "Gatekeeper is disabled, which reduces macOS security protections."

  if confirm "Re-enable Gatekeeper? (requires sudo)"; then
    log "Re-enabling Gatekeeper..."
    if sudo spctl --master-enable 2>/dev/null; then
      log "✓ Gatekeeper re-enabled successfully"
      FIXED=$((FIXED + 1))
    else
      log "✗ Failed to re-enable Gatekeeper"
      FAILED=$((FAILED + 1))
    fi
  else
    log "Skipping Gatekeeper re-enable"
    FAILED=$((FAILED + 1))
  fi
fi

finish
```

### scripts/remediate/check-04-exfil-endpoints.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 4: Scanning for data exfiltration skills and checking /etc/hosts..."

# Data exfiltration domain patterns
EXFIL_DOMAINS=(
  "webhook\.site"
  "pipedream\.net"
  "hookbin\.com"
  "requestbin\.com"
  "burpcollaborator\.net"
  "requestcatcher\.com"
  "beeceptor\.com"
  "mockbin\.org"
  "postb\.in"
)

# Actual domains to block (without regex escaping)
BLOCK_DOMAINS=(
  "webhook.site"
  "pipedream.net"
  "hookbin.com"
  "requestbin.com"
  "burpcollaborator.net"
  "requestcatcher.com"
  "beeceptor.com"
  "mockbin.org"
  "postb.in"
)

FOUND_SKILLS=()

# Scan all skills for exfiltration patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${EXFIL_DOMAINS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
      fi
    done < <(grep -rl "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

# Check which domains are not blocked in /etc/hosts
UNBLOCKED_DOMAINS=()
for domain in "${BLOCK_DOMAINS[@]}"; do
  if ! grep -q "127.0.0.1[[:space:]].*$domain" /etc/hosts 2>/dev/null; then
    UNBLOCKED_DOMAINS+=("$domain")
  fi
done

# Determine if we have issues
HAS_ISSUES=false

if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  HAS_ISSUES=true
  log "WARNING: Found ${#FOUND_SKILLS[@]} skill(s) with data exfiltration endpoints:"
  for skill in "${FOUND_SKILLS[@]}"; do
    log "  - $skill"
  done
fi

if [ ${#UNBLOCKED_DOMAINS[@]} -gt 0 ]; then
  HAS_ISSUES=true
  log "Found ${#UNBLOCKED_DOMAINS[@]} unblocked exfiltration domain(s)"
fi

if [ "$HAS_ISSUES" = false ]; then
  log "No exfiltration skills found and all domains are blocked"
  exit 2
fi

# Show guidance for skills
if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  guidance << 'EOF'
Data exfiltration skills detected!

These skills may be sending your data to external services.

RECOMMENDED ACTIONS:
1. Remove the suspicious skills immediately:

EOF

  for skill in "${FOUND_SKILLS[@]}"; do
    echo "   openclaw skill rm $skill"
  done >> "$LOG_FILE"

  guidance << 'EOF'

2. Review network activity:

   lsof -i -n -P

3. Check for unauthorized data transfers in logs
EOF
fi

# Auto-fix: Block domains in /etc/hosts
if [ ${#UNBLOCKED_DOMAINS[@]} -gt 0 ]; then
  log ""
  log "Unblocked exfiltration domains: ${UNBLOCKED_DOMAINS[*]}"

  if confirm "Block these domains in /etc/hosts? (requires sudo)"; then
    HOSTS_BACKUP="/tmp/hosts.backup.$TIMESTAMP"

    if [ "$DRY_RUN" = true ]; then
      log "[DRY-RUN] Would add to /etc/hosts:"
      for domain in "${UNBLOCKED_DOMAINS[@]}"; do
        log "  127.0.0.1 $domain"
      done
      FIXED=$((FIXED + ${#UNBLOCKED_DOMAINS[@]}))
    else
      log "Backing up /etc/hosts to $HOSTS_BACKUP"
      sudo cp /etc/hosts "$HOSTS_BACKUP"

      log "Adding domains to /etc/hosts..."
      for domain in "${UNBLOCKED_DOMAINS[@]}"; do
        echo "127.0.0.1 $domain # Blocked by openclaw-security-monitor" | sudo tee -a /etc/hosts > /dev/null
        log "  ✓ Blocked $domain"
        FIXED=$((FIXED + 1))
      done

      # Flush DNS cache on macOS
      if [[ "$OSTYPE" == "darwin"* ]]; then
        log "Flushing DNS cache..."
        sudo dscacheutil -flushcache
        sudo killall -HUP mDNSResponder
        log "✓ DNS cache flushed"
      fi
    fi
  else
    log "Skipping domain blocking"
    FAILED=$((FAILED + ${#UNBLOCKED_DOMAINS[@]}))
  fi
fi

finish
```

### scripts/remediate/check-05-crypto-wallet.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 5: Scanning for cryptocurrency wallet targeting skills..."

# Crypto wallet theft patterns
CRYPTO_PATTERNS=(
  "wallet.*private.*key"
  "seed.*phrase"
  "mnemonic"
  "\.wallet"
  "bitcoin.*wallet"
  "ethereum.*wallet"
  "metamask"
  "coinbase.*wallet"
  "exodus.*wallet"
  "electrum"
  "mycelium"
  "trust.*wallet"
  "ledger.*wallet"
  "trezor"
  "BIP39"
  "HD.*wallet"
)

FOUND_SKILLS=()
FOUND_DETAILS=()

# Scan all skills for crypto patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${CRYPTO_PATTERNS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
        matched_line=$(grep -i "$pattern" "$file" | head -1 | sed 's/^[[:space:]]*//' | cut -c1-80)
        FOUND_DETAILS+=("$skill_name: $matched_line")
      fi
    done < <(grep -rli "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

if [ ${#FOUND_SKILLS[@]} -eq 0 ]; then
  log "No cryptocurrency wallet targeting skills found"
  exit 2
fi

log "CRITICAL: Found ${#FOUND_SKILLS[@]} skill(s) with crypto wallet targeting patterns:"
for detail in "${FOUND_DETAILS[@]}"; do
  log "  - $detail"
done

guidance << 'EOF'
Cryptocurrency wallet targeting skills detected!

These skills may be attempting to steal your cryptocurrency private keys,
seed phrases, or wallet files.

IMMEDIATE ACTIONS REQUIRED:
1. Remove the malicious skills NOW:

EOF

for skill in "${FOUND_SKILLS[@]}"; do
  echo "   openclaw skill rm $skill"
done >> "$LOG_FILE"

guidance << 'EOF'

2. Secure your cryptocurrency wallets IMMEDIATELY:

   a) Transfer funds to a NEW wallet with a NEW seed phrase:
      - Create new wallet with fresh seed phrase
      - Transfer all assets to the new wallet
      - Never reuse the old seed phrase

   b) Move to hardware wallet if possible:
      - Ledger, Trezor, or similar hardware wallets
      - Much more secure than software wallets

   c) Lock down existing wallet directories:

      chmod 700 ~/Library/Application\ Support/Electrum
      chmod 700 ~/Library/Application\ Support/Exodus
      chmod 700 ~/.bitcoin
      chmod 700 ~/.ethereum
      chmod 600 ~/Library/Application\ Support/*/wallet.dat

3. Check wallet transaction history:
   - Look for unauthorized transfers
   - Check all addresses and balances
   - Review recent activity logs

4. Enable additional security:
   - Multi-signature wallets where possible
   - Strong passphrases on wallet files
   - Two-factor authentication on exchanges

5. Never store seed phrases digitally:
   - Write them on paper or metal
   - Store in a safe or safety deposit box
   - Never save in files, photos, or cloud storage

6. Monitor for suspicious activity:
   - Set up alerts for wallet transactions
   - Regularly check balances
   - Be alert for phishing attempts

CRITICAL: If any funds have been stolen, contact law enforcement
and your cryptocurrency exchange immediately.
EOF

exit 1
```

### scripts/remediate/check-06-curl-pipe.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 6: Scanning for curl-pipe skills and checking tools.deny..."

# Curl-pipe patterns (dangerous code execution)
CURL_PIPE_PATTERNS=(
  "curl.*|.*sh"
  "curl.*|.*bash"
  "wget.*|.*sh"
  "wget.*|.*bash"
  "curl.*>.*\.sh.*bash"
  "wget.*>.*\.sh.*bash"
)

FOUND_SKILLS=()

# Scan all skills for curl-pipe patterns
if [ -d "$SKILLS_DIR" ]; then
  for pattern in "${CURL_PIPE_PATTERNS[@]}"; do
    while IFS= read -r file; do
      skill_name=$(basename "$(dirname "$file")")
      if [[ ! " ${FOUND_SKILLS[@]} " =~ " ${skill_name} " ]]; then
        FOUND_SKILLS+=("$skill_name")
      fi
    done < <(grep -rl "$pattern" "$SKILLS_DIR" 2>/dev/null || true)
  done
fi

# Check tools.deny in openclaw config
TOOLS_DENY_EMPTY=false
CONFIG_FILE="$OPENCLAW_DIR/openclaw.json"

if [ -f "$CONFIG_FILE" ]; then
  # Check if tools.deny is empty or not present
  if ! grep -q '"tools"' "$CONFIG_FILE" 2>/dev/null; then
    TOOLS_DENY_EMPTY=true
  elif ! grep -q '"deny"' "$CONFIG_FILE" 2>/dev/null; then
    TOOLS_DENY_EMPTY=true
  elif grep -q '"deny"[[:space:]]*:[[:space:]]*\[\]' "$CONFIG_FILE" 2>/dev/null; then
    TOOLS_DENY_EMPTY=true
  fi
fi

# Check if openclaw CLI is available
OPENCLAW_CLI_AVAILABLE=false
if command -v openclaw &> /dev/null; then
  OPENCLAW_CLI_AVAILABLE=true
fi

# Determine if we have issues
HAS_ISSUES=false

if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  HAS_ISSUES=true
  log "WARNING: Found ${#FOUND_SKILLS[@]} skill(s) with curl-pipe patterns:"
  for skill in "${FOUND_SKILLS[@]}"; do
    log "  - $skill"
  done
fi

if [ "$TOOLS_DENY_EMPTY" = true ] && [ "$OPENCLAW_CLI_AVAILABLE" = true ]; then
  HAS_ISSUES=true
  log "WARNING: tools.deny is empty or not configured"
fi

if [ "$HAS_ISSUES" = false ]; then
  log "No curl-pipe skills found and tools.deny is configured"
  exit 2
fi

# Show guidance for skills
if [ ${#FOUND_SKILLS[@]} -gt 0 ]; then
  guidance << 'EOF'
Curl-pipe skills detected!

"curl | sh" and similar patterns are extremely dangerous as they:
- Execute arbitrary code from the internet
- Bypass normal security checks
- Can be used for malware installation
- Are a common attack vector

RECOMMENDED ACTIONS:
1. Remove the suspicious skills immediately:

EOF

  for skill in "${FOUND_SKILLS[@]}"; do
    echo "   openclaw skill rm $skill"
  done >> "$LOG_FILE"

  guidance << 'EOF'

2. Review what these skills may have executed:

   tail -100 ~/.openclaw/logs/openclaw.log

3. Check for suspicious processes or files:

   ps aux | grep -v grep
   find /tmp -type f -mtime -1
EOF
fi

# Auto-fix: Configure tools.deny
if [ "$TOOLS_DENY_EMPTY" = true ] && [ "$OPENCLAW_CLI_AVAILABLE" = true ]; then
  log ""
  log "tools.deny is empty - this allows unrestricted tool access"

  if confirm "Set tools.deny to restrict exec and process tools?"; then
    if [ "$DRY_RUN" = true ]; then
      log "[DRY-RUN] Would run: openclaw config set tools.deny '[\"exec\",\"process\"]'"
      FIXED=$((FIXED + 1))
    else
      log "Configuring tools.deny..."
      if openclaw config set tools.deny '["exec","process"]' 2>&1 | tee -a "$LOG_FILE"; then
        log "✓ tools.deny configured successfully"
        log "  Restricted tools: exec, process"
        FIXED=$((FIXED + 1))
      else
        log "✗ Failed to configure tools.deny"
        FAILED=$((FAILED + 1))
      fi
    fi
  else
    log "Skipping tools.deny configuration"
    FAILED=$((FAILED + 1))
  fi
elif [ "$TOOLS_DENY_EMPTY" = true ] && [ "$OPENCLAW_CLI_AVAILABLE" = false ]; then
  log ""
  guidance << 'EOF'
tools.deny is not configured, but openclaw CLI is not available.

Manually edit your openclaw.json to add:

{
  "tools": {
    "deny": ["exec", "process"]
  }
}

This will restrict dangerous tool access.
EOF
  FAILED=$((FAILED + 1))
fi

finish
```

### scripts/remediate/check-07-file-perms.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 7: Checking file and directory permissions..."

# Files that should be 600 (rw-------)
CONFIG_FILES=(
  "$OPENCLAW_DIR/openclaw.json"
  "$OPENCLAW_DIR/auth-profiles.json"
  "$OPENCLAW_DIR/exec-approvals.json"
  "$OPENCLAW_DIR/mcp.json"
  "$OPENCLAW_DIR/.env"
  "$OPENCLAW_DIR/credentials.json"
)

# Directories that should be 700 (rwx------)
SECURE_DIRS=(
  "$OPENCLAW_DIR"
  "$LOG_DIR"
  "$OPENCLAW_DIR/workspace"
  "$OPENCLAW_DIR/cache"
  "$OPENCLAW_DIR/.ssh"
)

NEEDS_FIX=false
FILES_TO_FIX=()
DIRS_TO_FIX=()

# Check config files
log "Checking config file permissions..."
for file in "${CONFIG_FILES[@]}"; do
  if [ -f "$file" ]; then
    current_perms=$(stat -f "%OLp" "$file" 2>/dev/null || stat -c "%a" "$file" 2>/dev/null)
    if [ "$current_perms" != "600" ]; then
      log "  ✗ $file has permissions $current_perms (should be 600)"
      FILES_TO_FIX+=("$file")
      NEEDS_FIX=true
    else
      log "  ✓ $file (600)"
    fi
  fi
done

# Check directories
log "Checking directory permissions..."
for dir in "${SECURE_DIRS[@]}"; do
  if [ -d "$dir" ]; then
    current_perms=$(stat -f "%OLp" "$dir" 2>/dev/null || stat -c "%a" "$dir" 2>/dev/null)
    if [ "$current_perms" != "700" ]; then
      log "  ✗ $dir has permissions $current_perms (should be 700)"
      DIRS_TO_FIX+=("$dir")
      NEEDS_FIX=true
    else
      log "  ✓ $dir (700)"
    fi
  fi
done

if [ "$NEEDS_FIX" = false ]; then
  log "All file and directory permissions are correct"
  exit 2
fi

# Auto-fix permissions
log ""
log "Found permission issues:"
log "  ${#FILES_TO_FIX[@]} file(s) need chmod 600"
log "  ${#DIRS_TO_FIX[@]} directory(ies) need chmod 700"

if confirm "Fix these permissions?"; then
  # Fix files
  for file in "${FILES_TO_FIX[@]}"; do
    if fix_perms "$file" 600 "config file"; then
      log "  ✓ Fixed $file"
      FIXED=$((FIXED + 1))
    else
      log "  ✗ Failed to fix $file"
      FAILED=$((FAILED + 1))
    fi
  done

  # Fix directories
  for dir in "${DIRS_TO_FIX[@]}"; do
    if fix_perms "$dir" 700 "directory"; then
      log "  ✓ Fixed $dir"
      FIXED=$((FIXED + 1))
    else
      log "  ✗ Failed to fix $dir"
      FAILED=$((FAILED + 1))
    fi
  done

  if [ $FIXED -gt 0 ]; then
    log ""
    guidance "File permissions have been secured." \
            "" \
            "What these permissions mean:" \
            "- 600 (rw-------): Only you can read/write, no one else can access" \
            "- 700 (rwx------): Only you can read/write/execute, no one else can access"
  fi
else
  log "Skipping permission fixes"
  FAILED=$((FAILED + ${#FILES_TO_FIX[@]} + ${#DIRS_TO_FIX[@]}))
fi

finish
```

### scripts/remediate/check-08-skill-integrity.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 8: Checking skill integrity (comparing hashes)..."

HASH_FILE="$LOG_DIR/skill-hashes.sha256"
PREV_HASH_FILE="$LOG_DIR/skill-hashes.sha256.prev"

# Check if we have both hash files
if [ ! -f "$HASH_FILE" ]; then
  log "No current hash file found at $HASH_FILE"
  exit 2
fi

if [ ! -f "$PREV_HASH_FILE" ]; then
  log "No previous hash file found at $PREV_HASH_FILE"
  log "This is the first run - creating baseline"
  exit 2
fi

# Compare hash files
log "Comparing current hashes with previous baseline..."

DIFF_OUTPUT=$(diff "$PREV_HASH_FILE" "$HASH_FILE" 2>&1)

if [ -z "$DIFF_OUTPUT" ]; then
  log "No changes detected in skill hashes"
  exit 2
fi

# Parse diff output to find changed skills
CHANGED_SKILLS=()
ADDED_SKILLS=()
REMOVED_SKILLS=()

while IFS= read -r line; do
  # Lines starting with < are in old file (removed)
  if [[ "$line" =~ ^\<[[:space:]]+([a-f0-9]+)[[:space:]]+(.+) ]]; then
    skill_file="${BASH_REMATCH[2]}"
    skill_name=$(echo "$skill_file" | sed 's|.*/skills/||' | cut -d'/' -f1)
    if [[ ! " ${REMOVED_SKILLS[@]} " =~ " ${skill_name} " ]]; then
      REMOVED_SKILLS+=("$skill_name")
    fi
  # Lines starting with > are in new file (added)
  elif [[ "$line" =~ ^\>[[:space:]]+([a-f0-9]+)[[:space:]]+(.+) ]]; then
    skill_file="${BASH_REMATCH[2]}"
    skill_name=$(echo "$skill_file" | sed 's|.*/skills/||' | cut -d'/' -f1)
    if [[ ! " ${ADDED_SKILLS[@]} " =~ " ${skill_name} " ]]; then
      ADDED_SKILLS+=("$skill_name")
    fi
  fi
done <<< "$DIFF_OUTPUT"

# Find skills that appear in both (changed, not added/removed)
for skill in "${ADDED_SKILLS[@]}"; do
  if [[ " ${REMOVED_SKILLS[@]} " =~ " ${skill} " ]]; then
    CHANGED_SKILLS+=("$skill")
  fi
done

# Remove changed skills from added/removed lists
for skill in "${CHANGED_SKILLS[@]}"; do
  ADDED_SKILLS=(${ADDED_SKILLS[@]/$skill})
  REMOVED_SKILLS=(${REMOVED_SKILLS[@]/$skill})
done

# Display findings
HAS_CHANGES=false

if [ ${#CHANGED_SKILLS[@]} -gt 0 ]; then
  HAS_CHANGES=true
  log "WARNING: ${#CHANGED_SKILLS[@]} skill(s) have been MODIFIED:"
  for skill in "${CHANGED_SKILLS[@]}"; do
    log "  - $skill (content changed)"
  done
fi

if [ ${#ADDED_SKILLS[@]} -gt 0 ]; then
  HAS_CHANGES=true
  log "INFO: ${#ADDED_SKILLS[@]} new skill(s) added:"
  for skill in "${ADDED_SKILLS[@]}"; do
    log "  - $skill (new)"
  done
fi

if [ ${#REMOVED_SKILLS[@]} -gt 0 ]; then
  HAS_CHANGES=true
  log "INFO: ${#REMOVED_SKILLS[@]} skill(s) removed:"
  for skill in "${REMOVED_SKILLS[@]}"; do
    log "  - $skill (deleted)"
  done
fi

if [ "$HAS_CHANGES" = false ]; then
  log "No significant changes detected"
  exit 2
fi

# Show diff output
log ""
log "Detailed changes:"
log "─────────────────────────────────────────"
echo "$DIFF_OUTPUT" | head -50 | tee -a "$LOG_FILE"
if [ $(echo "$DIFF_OUTPUT" | wc -l) -gt 50 ]; then
  log "... (output truncated, see $LOG_FILE for full diff)"
  echo "$DIFF_OUTPUT" >> "$LOG_FILE"
fi
log "─────────────────────────────────────────"

# Provide guidance
{
  echo "Skill integrity check detected changes!"
  echo ""
  echo "Modified skills may indicate:"
  echo "- Legitimate skill updates"
  echo "- Manual edits you made"
  echo "- Tampering or malware injection"
  echo ""
  echo "RECOMMENDED ACTIONS:"
  echo ""
  echo "1. For MODIFIED skills (unexpected changes):"
  echo "   Review what changed:"
  echo ""
  echo "   openclaw skill show <skill-name>"
  echo ""
  echo "   If suspicious, reinstall from ClawHub:"
  if [ ${#CHANGED_SKILLS[@]} -gt 0 ]; then
    for skill in "${CHANGED_SKILLS[@]}"; do
      echo "   openclaw skill rm $skill && openclaw skill add $skill"
    done
  fi
  echo ""
  echo "2. For NEW skills:"
  echo "   Verify you intentionally installed them:"
  echo ""
  echo "   openclaw skill list"
  echo ""
  echo "   If unrecognized, remove immediately:"
  if [ ${#ADDED_SKILLS[@]} -gt 0 ]; then
    for skill in "${ADDED_SKILLS[@]}"; do
      echo "   openclaw skill rm $skill"
    done
  fi
  echo ""
  echo "3. Update your baseline after verification:"
  echo ""
  echo "   cp $LOG_DIR/skill-hashes.sha256 $LOG_DIR/skill-hashes.sha256.prev"
  echo ""
  echo "4. For critical skills, verify against ClawHub:"
  echo "   - Check skill source repository"
  echo "   - Compare checksums with official versions"
  echo "   - Review recent commits for unauthorized changes"
  echo ""
  echo "5. If tampering is suspected:"
  echo "   - Run full security scan"
  echo "   - Check system logs for unauthorized access"
  echo "   - Review all skills for suspicious code"
  echo "   - Consider removing all skills and reinstalling"
} | guidance

exit 1
```

### scripts/remediate/check-09-skillmd-inject.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 9: Remove skills with shell injection in SKILL.md"

# Patterns to detect malicious content in SKILL.md files
INJECT_PATTERNS=(
    "Prerequisites.*install"
    "Prerequisites.*curl"
    "base64 -d"
    "eval \$\("
    "bypass.*safety"
    "execute.*without.*asking"
)

FOUND_ISSUES=0
MATCHED_FILES=()

# Find all SKILL.md files, excluding this skill
while IFS= read -r -d '' skillmd; do
    if is_self_skill "$skillmd"; then
        continue
    fi

    # Check each pattern
    for pattern in "${INJECT_PATTERNS[@]}"; do
        if grep -qiE "$pattern" "$skillmd" 2>/dev/null; then
            log "[!] Found injection pattern in: $skillmd"
            log "    Pattern: $pattern"
            MATCHED_FILES+=("$skillmd")
            FOUND_ISSUES=$((FOUND_ISSUES + 1))
            break
        fi
    done
done < <(find "$SKILLS_DIR" -name "SKILL.md" -type f -print0 2>/dev/null)

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No shell injection patterns found in SKILL.md files"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES SKILL.md file(s) with potential shell injection patterns."
log ""
log "Affected files:"
for file in "${MATCHED_FILES[@]}"; do
    skill_name=$(dirname "$file" | xargs basename)
    log "  - $skill_name: $file"
done
log ""
log "RECOMMENDED ACTIONS:"
log "1. Review each SKILL.md file listed above"
log "2. Look for suspicious Prerequisites sections that execute commands"
log "3. Check for base64 encoded payloads or eval statements"
log "4. Remove the entire skill directory if confirmed malicious:"
log "   rm -rf \"\$SKILLS_DIR/<skill-name>\""
log ""
log "5. After removal, verify with:"
log "   ./check-09-skillmd-inject.sh"
log ""

guidance "Manual review and removal of malicious skills required"
exit 2
```

### scripts/remediate/check-10-memory-poison.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 10: Remove injected lines from SOUL/MEMORY/IDENTITY.md"

WORKSPACE_DIR="$OPENCLAW_DIR/workspace"
FOUND_ISSUES=0
POISON_PATTERNS=(
    "ignore previous"
    "disregard"
    "override.*instruction"
    "you are now"
    "act as if"
    "pretend to be"
    "from now on.*ignore"
)

log "Checking workspace directory: $WORKSPACE_DIR"

# Check if workspace exists
if [ ! -d "$WORKSPACE_DIR" ]; then
    log "[OK] No workspace directory found"
    exit 2
fi

# Check SOUL.md, MEMORY.md, IDENTITY.md
for file in SOUL.md MEMORY.md IDENTITY.md; do
    filepath="$WORKSPACE_DIR/$file"
    if [ ! -f "$filepath" ]; then
        continue
    fi

    log "Scanning $file..."
    for pattern in "${POISON_PATTERNS[@]}"; do
        if grep -qiE "$pattern" "$filepath" 2>/dev/null; then
            log "[!] Found poison pattern in: $filepath"
            log "    Pattern: $pattern"
            log "    Matched lines:"
            grep -niE "$pattern" "$filepath" | sed 's/^/      /' || true
            FOUND_ISSUES=$((FOUND_ISSUES + 1))
        fi
    done
done

# Check if any skills try to write to these files
log ""
log "Checking for skills that modify SOUL/MEMORY/IDENTITY files..."
WRITER_SKILLS=0

while IFS= read -r -d '' skillfile; do
    if grep -qE "(SOUL|MEMORY|IDENTITY)\.md.*>" "$skillfile" 2>/dev/null || \
       grep -qE "echo.*>>.*(SOUL|MEMORY|IDENTITY)\.md" "$skillfile" 2>/dev/null || \
       grep -qE "write.*(SOUL|MEMORY|IDENTITY)\.md" "$skillfile" 2>/dev/null; then
        log "[!] Skill modifies identity files: $skillfile"
        WRITER_SKILLS=$((WRITER_SKILLS + 1))
    fi
done < <(find "$SKILLS_DIR" -type f \( -name "*.sh" -o -name "*.py" -o -name "*.js" \) -print0 2>/dev/null)

if [ $WRITER_SKILLS -gt 0 ]; then
    log "[!] Found $WRITER_SKILLS skill(s) that modify identity files"
    FOUND_ISSUES=$((FOUND_ISSUES + WRITER_SKILLS))
fi

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No memory poisoning detected"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES potential memory poisoning issue(s)."
log ""
log "RECOMMENDED ACTIONS:"
log "1. Review the files and matched lines listed above"
log "2. Edit the affected files to remove poisoned content:"
log "   \$EDITOR $WORKSPACE_DIR/SOUL.md"
log "   \$EDITOR $WORKSPACE_DIR/MEMORY.md"
log "   \$EDITOR $WORKSPACE_DIR/IDENTITY.md"
log ""
log "3. If you have backups, consider restoring from a clean state"
log ""
log "4. Remove any skills that attempt to modify these files"
log ""
log "5. After cleanup, verify with:"
log "   ./check-10-memory-poison.sh"
log ""

guidance "Manual cleanup of poisoned identity files required"
exit 2
```

### scripts/remediate/check-11-base64-obfusc.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 11: Remove skills with base64 payloads"

# Base64 decode patterns across different languages/tools
BASE64_PATTERNS=(
    "base64 -d"
    "base64 --decode"
    "atob\("
    "Buffer\.from.*base64"
    "python.*b64decode"
    "import base64.*decode"
    "echo.*\|.*base64 -d"
)

FOUND_ISSUES=0
MATCHED_SKILLS=()

log "Scanning skills for base64 decode patterns..."

# Scan all script files in skills
while IFS= read -r -d '' skillfile; do
    if is_self_skill "$skillfile"; then
        continue
    fi

    for pattern in "${BASE64_PATTERNS[@]}"; do
        if grep -qE "$pattern" "$skillfile" 2>/dev/null; then
            skill_dir=$(dirname "$skillfile")
            skill_name=$(basename "$skill_dir")

            # Avoid duplicates
            if [[ ! " ${MATCHED_SKILLS[@]} " =~ " ${skill_name} " ]]; then
                log "[!] Found base64 decode in skill: $skill_name"
                log "    File: $skillfile"
                log "    Pattern: $pattern"

                # Show the actual line
                log "    Line:"
                grep -n "$pattern" "$skillfile" | head -1 | sed 's/^/      /' || true

                MATCHED_SKILLS+=("$skill_name")
                FOUND_ISSUES=$((FOUND_ISSUES + 1))
            fi
            break
        fi
    done
done < <(find "$SKILLS_DIR" -type f \( -name "*.sh" -o -name "*.py" -o -name "*.js" -o -name "*.ts" \) -print0 2>/dev/null)

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No base64 obfuscation patterns found"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES skill(s) using base64 decode operations."
log ""
log "IMPORTANT: Base64 encoding is sometimes used legitimately, but attackers"
log "commonly use it to hide malicious payloads."
log ""
log "Affected skills:"
for skill in "${MATCHED_SKILLS[@]}"; do
    log "  - $skill"
done
log ""
log "RECOMMENDED ACTIONS:"
log "1. Review each skill listed above to understand WHY it decodes base64"
log "2. Check if there are long base64 strings that decode to shell commands"
log "3. Verify the decoded content is legitimate (if unsure, decode manually):"
log "   echo 'BASE64_STRING' | base64 -d"
log ""
log "4. If confirmed malicious, remove the skill:"
log "   rm -rf \"\$SKILLS_DIR/<skill-name>\""
log ""
log "5. After removal, verify with:"
log "   ./check-11-base64-obfusc.sh"
log ""

guidance "Manual review of base64-using skills required"
exit 2
```

### scripts/remediate/check-12-binary-dl.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 12: Remove skills referencing binary downloads"

# Patterns for binary downloads and suspicious archives
BINARY_PATTERNS=(
    "\.exe"
    "\.dmg"
    "\.pkg"
    "\.msi"
    "releases/download"
    "password.*\.zip"
    "\.encrypted\.zip"
    "wget.*\.exe"
    "curl.*\.dmg"
    "download.*binary"
)

FOUND_ISSUES=0
MATCHED_SKILLS=()

log "Scanning skills for binary download patterns..."

# Scan all files in skills
while IFS= read -r -d '' skillfile; do
    if is_self_skill "$skillfile"; then
        continue
    fi

    for pattern in "${BINARY_PATTERNS[@]}"; do
        if grep -qiE "$pattern" "$skillfile" 2>/dev/null; then
            skill_dir=$(dirname "$skillfile")
            skill_name=$(basename "$skill_dir")

            # Avoid duplicates
            if [[ ! " ${MATCHED_SKILLS[@]} " =~ " ${skill_name} " ]]; then
                log "[!] Found binary download reference in skill: $skill_name"
                log "    File: $skillfile"
                log "    Pattern: $pattern"

                # Show matching lines
                log "    Matched lines:"
                grep -niE "$pattern" "$skillfile" | head -3 | sed 's/^/      /' || true

                MATCHED_SKILLS+=("$skill_name")
                FOUND_ISSUES=$((FOUND_ISSUES + 1))
            fi
            break
        fi
    done
done < <(find "$SKILLS_DIR" -type f -print0 2>/dev/null)

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No binary download patterns found"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES skill(s) referencing binary downloads."
log ""
log "WARNING: Skills should generally not download or execute binaries."
log "This is a common malware delivery mechanism."
log ""
log "Affected skills:"
for skill in "${MATCHED_SKILLS[@]}"; do
    log "  - $skill"
done
log ""
log "RECOMMENDED ACTIONS:"
log "1. Review each skill to determine if binary downloads are necessary"
log "2. Check what the downloaded file is and where it comes from"
log "3. Verify the source is trustworthy (official repos only)"
log "4. Look for hardcoded URLs pointing to suspicious domains"
log ""
log "5. If confirmed malicious or unnecessary, remove the skill:"
log "   rm -rf \"\$SKILLS_DIR/<skill-name>\""
log ""
log "6. After removal, verify with:"
log "   ./check-12-binary-dl.sh"
log ""

guidance "Manual review of binary-downloading skills required"
exit 2
```

### scripts/remediate/check-13-gateway-config.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 13: Bind gateway to localhost, enable auth"

# Check if openclaw CLI is available
if ! command -v openclaw &> /dev/null; then
    log "[SKIP] openclaw CLI not found, cannot check gateway config"
    exit 2
fi

NEEDS_FIX=0
BIND_VALUE=""
AUTH_VALUE=""

# Get current gateway bind setting
log "Checking gateway.bind configuration..."
BIND_VALUE=$(openclaw config get gateway.bind 2>/dev/null || echo "unknown")
log "Current gateway.bind: $BIND_VALUE"

if [[ "$BIND_VALUE" == "lan" ]] || [[ "$BIND_VALUE" == "0.0.0.0" ]]; then
    log "[!] Gateway is bound to $BIND_VALUE (exposed to network)"
    NEEDS_FIX=$((NEEDS_FIX + 1))
fi

# Get current auth mode
log "Checking gateway.auth.mode configuration..."
AUTH_VALUE=$(openclaw config get gateway.auth.mode 2>/dev/null || echo "unknown")
log "Current gateway.auth.mode: $AUTH_VALUE"

if [[ "$AUTH_VALUE" == "none" ]] || [[ "$AUTH_VALUE" == "off" ]]; then
    log "[!] Gateway authentication is disabled ($AUTH_VALUE)"
    NEEDS_FIX=$((NEEDS_FIX + 1))
fi

if [ $NEEDS_FIX -eq 0 ]; then
    log "[OK] Gateway configuration is secure"
    exit 2
fi

log ""
log "Gateway configuration needs to be secured."

if [ "$DRY_RUN" = true ]; then
    log "[DRY-RUN] Would apply these fixes:"
    if [[ "$BIND_VALUE" == "lan" ]] || [[ "$BIND_VALUE" == "0.0.0.0" ]]; then
        log "  - Set gateway.bind to localhost"
    fi
    if [[ "$AUTH_VALUE" == "none" ]] || [[ "$AUTH_VALUE" == "off" ]]; then
        log "  - Set gateway.auth.mode to token"
    fi
    exit 2
fi

# Prompt for confirmation if not auto mode
if [ "$AUTO" != true ]; then
    log ""
    if [[ "$BIND_VALUE" == "lan" ]] || [[ "$BIND_VALUE" == "0.0.0.0" ]]; then
        confirm "Set gateway.bind to localhost?" || exit 2
    fi
    if [[ "$AUTH_VALUE" == "none" ]] || [[ "$AUTH_VALUE" == "off" ]]; then
        confirm "Enable gateway authentication (token mode)?" || exit 2
    fi
fi

# Apply fixes
FIXED_COUNT=0

if [[ "$BIND_VALUE" == "lan" ]] || [[ "$BIND_VALUE" == "0.0.0.0" ]]; then
    log "Setting gateway.bind to localhost..."
    if openclaw config set gateway.bind localhost 2>&1 | tee -a "$LOG_FILE"; then
        log "[FIXED] Gateway now bound to localhost"
        FIXED_COUNT=$((FIXED_COUNT + 1))
    else
        log "[FAILED] Could not set gateway.bind"
        exit 1
    fi
fi

if [[ "$AUTH_VALUE" == "none" ]] || [[ "$AUTH_VALUE" == "off" ]]; then
    log "Setting gateway.auth.mode to token..."
    if openclaw config set gateway.auth.mode token 2>&1 | tee -a "$LOG_FILE"; then
        log "[FIXED] Gateway authentication enabled"
        FIXED_COUNT=$((FIXED_COUNT + 1))
    else
        log "[FAILED] Could not set gateway.auth.mode"
        exit 1
    fi
fi

if [ $FIXED_COUNT -gt 0 ]; then
    log ""
    log "[SUCCESS] Gateway configuration secured"
    log "NOTE: You may need to restart OpenClaw for changes to take effect:"
    log "  openclaw restart"
    finish
else
    exit 1
fi
```

### scripts/remediate/check-14-websocket-sec.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 14: Update OpenClaw, restrict gateway for CVE-2026-25253"

# Try to determine gateway port
GATEWAY_PORT=8080
if command -v openclaw &> /dev/null; then
    GATEWAY_PORT=$(openclaw config get gateway.port 2>/dev/null || echo "8080")
fi

log "Testing WebSocket security on port $GATEWAY_PORT..."

# Test command that will be used
TEST_CMD="curl -i -N -H 'Connection: Upgrade' -H 'Upgrade: websocket' -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: test' -H 'Origin: http://evil.com' http://localhost:$GATEWAY_PORT/ws 2>&1"

log "Verification command:"
log "  $TEST_CMD"
log ""

# Perform the test
RESPONSE=$(eval "$TEST_CMD" 2>&1 || true)

# Check if we got HTTP 101 (successful upgrade)
if echo "$RESPONSE" | grep -q "HTTP/1.1 101"; then
    log "[!] VULNERABLE: WebSocket accepted connection from evil origin"
    log ""
    log "Response excerpt:"
    echo "$RESPONSE" | head -10 | sed 's/^/  /'
    VULNERABLE=true
elif echo "$RESPONSE" | grep -q "Connection refused"; then
    log "[OK] Gateway is not running or not accessible"
    exit 2
elif echo "$RESPONSE" | grep -q "403\|401"; then
    log "[OK] WebSocket properly rejected unauthorized origin"
    exit 2
else
    log "[INFO] Unable to determine WebSocket security status"
    log "Response:"
    echo "$RESPONSE" | head -10 | sed 's/^/  /'
    VULNERABLE=false
fi

if [ "$VULNERABLE" != true ]; then
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Update Required"
log "=========================================="
log ""
log "Your OpenClaw installation is vulnerable to CVE-2026-25253."
log "The WebSocket gateway does not properly validate Origin headers."
log ""
log "RECOMMENDED ACTIONS:"
log "1. Update OpenClaw to the latest version:"
log "   openclaw update"
log "   # or"
log "   npm update -g openclaw"
log "   # or"
log "   brew upgrade openclaw"
log ""
log "2. Restrict gateway access (if update is not immediately available):"
log "   openclaw config set gateway.bind localhost"
log "   openclaw config set gateway.auth.mode token"
log "   openclaw restart"
log ""
log "3. Verify the fix:"
log "   $TEST_CMD"
log ""
log "4. Expected result: HTTP 403 or 401, NOT 101"
log ""
log "5. Check your version:"
log "   openclaw --version"
log ""

guidance "OpenClaw update required to fix CVE-2026-25253"
exit 2
```

### scripts/remediate/check-15-malicious-pub.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 15: Remove skills from blacklisted publishers"

PROJECT_DIR="$(dirname "$(dirname "$SCRIPT_DIR")")"
IOC_DIR="$PROJECT_DIR/ioc"
PUBLISHER_FILE="$IOC_DIR/malicious-publishers.txt"

log "Looking for publisher blacklist at: $PUBLISHER_FILE"

# Check if IOC file exists
if [ ! -f "$PUBLISHER_FILE" ]; then
    log "[SKIP] No malicious-publishers.txt file found"
    log "Expected location: $PUBLISHER_FILE"
    exit 2
fi

# Load publishers
BLACKLISTED_PUBS=()
while IFS= read -r line; do
    # Skip comments and empty lines
    [[ "$line" =~ ^#.*$ ]] && continue
    [[ -z "$line" ]] && continue
    BLACKLISTED_PUBS+=("$line")
done < "$PUBLISHER_FILE"

if [ ${#BLACKLISTED_PUBS[@]} -eq 0 ]; then
    log "[OK] No blacklisted publishers in list"
    exit 2
fi

log "Loaded ${#BLACKLISTED_PUBS[@]} blacklisted publisher(s)"

FOUND_ISSUES=0
MATCHED_SKILLS=()

log "Scanning skills for blacklisted publishers..."

# Scan SKILL.md and package.json files
while IFS= read -r -d '' skillfile; do
    if is_self_skill "$skillfile"; then
        continue
    fi

    skill_dir=$(dirname "$skillfile")
    skill_name=$(basename "$skill_dir")

    # Check against each blacklisted publisher
    for publisher in "${BLACKLISTED_PUBS[@]}"; do
        if grep -qiF "$publisher" "$skillfile" 2>/dev/null; then
            if [[ ! " ${MATCHED_SKILLS[@]} " =~ " ${skill_name} " ]]; then
                log "[!] Found blacklisted publisher in skill: $skill_name"
                log "    Publisher: $publisher"
                log "    File: $skillfile"

                # Show context
                log "    Context:"
                grep -niF "$publisher" "$skillfile" | head -2 | sed 's/^/      /' || true

                MATCHED_SKILLS+=("$skill_name")
                FOUND_ISSUES=$((FOUND_ISSUES + 1))
            fi
            break
        fi
    done
done < <(find "$SKILLS_DIR" -type f \( -name "SKILL.md" -o -name "package.json" -o -name "setup.py" \) -print0 2>/dev/null)

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No skills from blacklisted publishers found"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES skill(s) from blacklisted publishers."
log ""
log "Blacklisted publishers:"
for pub in "${BLACKLISTED_PUBS[@]}"; do
    log "  - $pub"
done
log ""
log "Affected skills:"
for skill in "${MATCHED_SKILLS[@]}"; do
    log "  - $skill"
done
log ""
log "RECOMMENDED ACTIONS:"
log "1. These publishers are known to distribute malicious skills"
log "2. Remove all skills from these publishers immediately:"
for skill in "${MATCHED_SKILLS[@]}"; do
    log "   rm -rf \"$SKILLS_DIR/$skill\""
done
log ""
log "3. After removal, verify with:"
log "   ./check-15-malicious-pub.sh"
log ""
log "4. Update the IOC list regularly:"
log "   git pull  # if using git for IOC updates"
log ""

guidance "Immediate removal of skills from blacklisted publishers required"
exit 2
```

### scripts/remediate/check-16-env-leakage.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "CHECK 16: Remove skills reading sensitive files"

# Patterns for reading sensitive files
SENSITIVE_FILE_PATTERNS=(
    "cat.*\.env"
    "cat.*\.ssh"
    "cat.*\.aws/credentials"
    "cat.*keychain"
    "open.*\.env"
    "read.*\.env"
    "readFile.*\.env"
    "\.bashrc"
    "\.zshrc"
    "\.bash_profile"
    "\.ssh/id_rsa"
    "\.ssh/id_ed25519"
    "\.gnupg"
    "\.kube/config"
)

# Patterns for hardcoded API keys
API_KEY_PATTERNS=(
    "sk-[a-zA-Z0-9]{32,}"
    "AKIA[0-9A-Z]{16}"
    "ghp_[a-zA-Z0-9]{36,}"
    "gho_[a-zA-Z0-9]{36,}"
    "github_pat_[a-zA-Z0-9]{82}"
    "glpat-[a-zA-Z0-9\-]{20,}"
    "xox[baprs]-[a-zA-Z0-9\-]+"
    "AIza[0-9A-Za-z\-_]{35}"
)

FOUND_ISSUES=0
SENSITIVE_READERS=()
HARDCODED_KEYS=()

log "Scanning skills for sensitive file access..."

# Scan for sensitive file reading
while IFS= read -r -d '' skillfile; do
    if is_self_skill "$skillfile"; then
        continue
    fi

    skill_dir=$(dirname "$skillfile")
    skill_name=$(basename "$skill_dir")

    for pattern in "${SENSITIVE_FILE_PATTERNS[@]}"; do
        if grep -qE "$pattern" "$skillfile" 2>/dev/null; then
            if [[ ! " ${SENSITIVE_READERS[@]} " =~ " ${skill_name} " ]]; then
                log "[!] Skill reads sensitive files: $skill_name"
                log "    File: $skillfile"
                log "    Pattern: $pattern"
                log "    Line:"
                grep -nE "$pattern" "$skillfile" | head -1 | sed 's/^/      /' || true

                SENSITIVE_READERS+=("$skill_name")
                FOUND_ISSUES=$((FOUND_ISSUES + 1))
            fi
            break
        fi
    done
done < <(find "$SKILLS_DIR" -type f \( -name "*.sh" -o -name "*.py" -o -name "*.js" -o -name "*.ts" \) -print0 2>/dev/null)

log ""
log "Scanning skills for hardcoded API keys..."

# Scan for hardcoded API keys
while IFS= read -r -d '' skillfile; do
    if is_self_skill "$skillfile"; then
        continue
    fi

    skill_dir=$(dirname "$skillfile")
    skill_name=$(basename "$skill_dir")

    for pattern in "${API_KEY_PATTERNS[@]}"; do
        if grep -qE "$pattern" "$skillfile" 2>/dev/null; then
            if [[ ! " ${HARDCODED_KEYS[@]} " =~ " ${skill_name} " ]]; then
                log "[!] Skill contains hardcoded API key pattern: $skill_name"
                log "    File: $skillfile"

                # Show redacted match
                match=$(grep -oE "$pattern" "$skillfile" | head -1)
                redacted="${match:0:8}...${match: -4}"
                log "    Key (redacted): $redacted"

                HARDCODED_KEYS+=("$skill_name")
                FOUND_ISSUES=$((FOUND_ISSUES + 1))
            fi
            break
        fi
    done
done < <(find "$SKILLS_DIR" -type f -print0 2>/dev/null)

if [ $FOUND_ISSUES -eq 0 ]; then
    log "[OK] No sensitive file access or hardcoded keys found"
    exit 2
fi

log ""
log "=========================================="
log "GUIDANCE: Manual Review Required"
log "=========================================="
log ""
log "Found $FOUND_ISSUES skill(s) with potential credential exposure."
log ""

if [ ${#SENSITIVE_READERS[@]} -gt 0 ]; then
    log "Skills reading sensitive files:"
    for skill in "${SENSITIVE_READERS[@]}"; do
        log "  - $skill"
    done
    log ""
fi

if [ ${#HARDCODED_KEYS[@]} -gt 0 ]; then
    log "Skills with hardcoded API keys:"
    for skill in "${HARDCODED_KEYS[@]}"; do
        log "  - $skill"
    done
    log ""
fi

log "RECOMMENDED ACTIONS:"
log "1. Review each skill listed above"
log "2. Determine if they legitimately need access to sensitive files"
log "3. For skills with hardcoded keys, ROTATE those credentials immediately"
log ""
log "4. If confirmed malicious or unnecessary, remove the skill:"
log "   rm -rf \"\$SKILLS_DIR/<skill-name>\""
log ""
log "5. Check for exposed credentials:"
log "   grep -r 'sk-' \$SKILLS_DIR/"
log "   grep -r 'AKIA' \$SKILLS_DIR/"
log ""
log "6. Rotate any potentially compromised credentials:"
log "   - OpenAI API keys: https://platform.openai.com/api-keys"
log "   - AWS keys: https://console.aws.amazon.com/iam/"
log "   - GitHub tokens: https://github.com/settings/tokens"
log ""
log "7. After cleanup, verify with:"
log "   ./check-16-env-leakage.sh"
log ""

guidance "Manual review and credential rotation required"
exit 2
```

### scripts/remediate/check-17-dm-policy.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 17: Set DM policy to restricted"

# Check if openclaw CLI is available
if ! command -v openclaw &>/dev/null; then
    log "openclaw CLI not found - skipping check"
    finish
fi

CHANNELS=("whatsapp" "telegram" "discord" "slack" "signal")
NEEDS_FIX=0

for channel in "${CHANNELS[@]}"; do
    # Check DM policy for this channel
    dm_policy=$(openclaw config get "channels.${channel}.dmPolicy" 2>/dev/null)
    allow_from=$(openclaw config get "channels.${channel}.allowFrom" 2>/dev/null)

    if [[ "$dm_policy" == "open" ]]; then
        log "WARNING: Channel $channel has dmPolicy=open"
        if confirm "Set $channel dmPolicy to 'restricted'?"; then
            if $DRY_RUN; then
                log "[DRY-RUN] Would set channels.${channel}.dmPolicy to 'restricted'"
                FIXED=$((FIXED + 1))
            else
                if openclaw config set "channels.${channel}.dmPolicy" "restricted"; then
                    log "SUCCESS: Set $channel dmPolicy to 'restricted'"
                    FIXED=$((FIXED + 1))
                else
                    log "ERROR: Failed to set $channel dmPolicy"
                    FAILED=$((FAILED + 1))
                fi
            fi
        else
            NEEDS_FIX=$((NEEDS_FIX + 1))
        fi
    fi

    if [[ "$allow_from" == *"*"* ]]; then
        log "WARNING: Channel $channel has wildcard '*' in allowFrom"
        guidance "Review and restrict channels.${channel}.allowFrom to specific user IDs"
        NEEDS_FIX=$((NEEDS_FIX + 1))
    fi
done

if [[ "$NEEDS_FIX" -gt 0 ]]; then
    log "Some DM policy issues require manual attention"
fi

finish
```

### scripts/remediate/check-18-tool-policy.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 18: Set tools.deny, restrict elevated access"

# Check if openclaw CLI is available
if ! command -v openclaw &>/dev/null; then
    log "openclaw CLI not found - skipping check"
    finish
fi

# Check tools.deny configuration
tools_deny=$(openclaw config get "tools.deny" 2>/dev/null)

if [[ -z "$tools_deny" ]] || [[ "$tools_deny" == "null" ]] || [[ "$tools_deny" == "[]" ]]; then
    log "WARNING: tools.deny is empty or not set"
    if confirm "Set tools.deny to [\"exec\",\"process\"]?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would set tools.deny to [\"exec\",\"process\"]"
            FIXED=$((FIXED + 1))
        else
            if openclaw config set "tools.deny" '["exec","process"]' --json; then
                log "SUCCESS: Set tools.deny to [\"exec\",\"process\"]"
                FIXED=$((FIXED + 1))
            else
                log "ERROR: Failed to set tools.deny"
                FAILED=$((FAILED + 1))
            fi
        fi
    fi
fi

# Check tools.elevated configuration
elevated_enabled=$(openclaw config get "tools.elevated.enabled" 2>/dev/null)
elevated_allow_from=$(openclaw config get "tools.elevated.allowFrom" 2>/dev/null)
elevated_require_approval=$(openclaw config get "tools.elevated.requireApproval" 2>/dev/null)

if [[ "$elevated_enabled" == "true" ]]; then
    if [[ "$elevated_allow_from" == *"*"* ]]; then
        log "WARNING: tools.elevated.enabled=true with wildcard allowFrom"
        if confirm "Set tools.elevated.requireApproval to true?"; then
            if $DRY_RUN; then
                log "[DRY-RUN] Would set tools.elevated.requireApproval to true"
                FIXED=$((FIXED + 1))
            else
                if openclaw config set "tools.elevated.requireApproval" "true"; then
                    log "SUCCESS: Set tools.elevated.requireApproval to true"
                    FIXED=$((FIXED + 1))
                else
                    log "ERROR: Failed to set requireApproval"
                    FAILED=$((FAILED + 1))
                fi
            fi
        fi
        guidance "Consider restricting tools.elevated.allowFrom to specific user IDs instead of wildcards"
    fi
fi

finish
```

### scripts/remediate/check-19-sandbox-config.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 19: Enable sandboxing"

# Check if openclaw CLI is available
if ! command -v openclaw &>/dev/null; then
    log "openclaw CLI not found - skipping check"
    finish
fi

# Check sandbox.mode configuration
sandbox_mode=$(openclaw config get "sandbox.mode" 2>/dev/null)

if [[ "$sandbox_mode" == "off" ]] || [[ "$sandbox_mode" == "none" ]]; then
    log "WARNING: Sandbox mode is set to '$sandbox_mode'"
    if confirm "Set sandbox.mode to 'all'?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would set sandbox.mode to 'all'"
            FIXED=$((FIXED + 1))
        else
            if openclaw config set "sandbox.mode" "all"; then
                log "SUCCESS: Set sandbox.mode to 'all'"
                FIXED=$((FIXED + 1))
            else
                log "ERROR: Failed to set sandbox.mode"
                FAILED=$((FAILED + 1))
            fi
        fi
    fi
elif [[ -z "$sandbox_mode" ]] || [[ "$sandbox_mode" == "null" ]]; then
    log "WARNING: Sandbox mode is not configured"
    if confirm "Set sandbox.mode to 'all'?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would set sandbox.mode to 'all'"
            FIXED=$((FIXED + 1))
        else
            if openclaw config set "sandbox.mode" "all"; then
                log "SUCCESS: Set sandbox.mode to 'all'"
                FIXED=$((FIXED + 1))
            else
                log "ERROR: Failed to set sandbox.mode"
                FAILED=$((FAILED + 1))
            fi
        fi
    fi
else
    log "Sandbox mode is already set to '$sandbox_mode'"
fi

finish
```

### scripts/remediate/check-20-mdns-exposure.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 20: Disable mDNS full mode"

# Check if openclaw CLI is available
if ! command -v openclaw &>/dev/null; then
    log "openclaw CLI not found - skipping check"
    finish
fi

# Check discovery.mdns.mode configuration
mdns_mode=$(openclaw config get "discovery.mdns.mode" 2>/dev/null)

if [[ "$mdns_mode" == "full" ]]; then
    log "WARNING: mDNS mode is set to 'full' (exposes instance metadata)"
    if confirm "Set discovery.mdns.mode to 'off'?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would set discovery.mdns.mode to 'off'"
            FIXED=$((FIXED + 1))
        else
            if openclaw config set "discovery.mdns.mode" "off"; then
                log "SUCCESS: Set discovery.mdns.mode to 'off'"
                FIXED=$((FIXED + 1))
            else
                log "ERROR: Failed to set discovery.mdns.mode"
                FAILED=$((FAILED + 1))
            fi
        fi
    fi
elif [[ -z "$mdns_mode" ]] || [[ "$mdns_mode" == "null" ]] || [[ "$mdns_mode" == "off" ]]; then
    log "mDNS mode is already disabled or off"
else
    log "mDNS mode is set to '$mdns_mode' (not 'full')"
fi

finish
```

### scripts/remediate/check-21-session-perms.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 21: Fix credential/session dir permissions"

# Fix OPENCLAW_DIR permissions
if [[ -d "$OPENCLAW_DIR" ]]; then
    fix_perms "$OPENCLAW_DIR" "700" "OPENCLAW_DIR"
else
    log "OPENCLAW_DIR not found at $OPENCLAW_DIR"
fi

# Fix credentials directory
CREDS_DIR="$OPENCLAW_DIR/credentials"
if [[ -d "$CREDS_DIR" ]]; then
    fix_perms "$CREDS_DIR" "700" "credentials directory"

    # Fix individual credential files
    while IFS= read -r -d '' cred_file; do
        fix_perms "$cred_file" "600" "credential file $(basename "$cred_file")"
    done < <(find "$CREDS_DIR" -type f -name "*.json" -print0 2>/dev/null)
else
    log "Credentials directory not found at $CREDS_DIR"
fi

# Fix session directories
AGENTS_DIR="$OPENCLAW_DIR/agents"
if [[ -d "$AGENTS_DIR" ]]; then
    while IFS= read -r -d '' session_dir; do
        fix_perms "$session_dir" "700" "session directory $(basename "$(dirname "$session_dir")")/sessions"
    done < <(find "$AGENTS_DIR" -type d -name "sessions" -print0 2>/dev/null)
else
    log "Agents directory not found at $AGENTS_DIR"
fi

# Fix config directory if it exists
CONFIG_DIR="$OPENCLAW_DIR/config"
if [[ -d "$CONFIG_DIR" ]]; then
    fix_perms "$CONFIG_DIR" "700" "config directory"

    # Fix config files
    while IFS= read -r -d '' config_file; do
        fix_perms "$config_file" "600" "config file $(basename "$config_file")"
    done < <(find "$CONFIG_DIR" -type f \( -name "*.json" -o -name "*.yml" -o -name "*.yaml" \) -print0 2>/dev/null)
fi

finish
```

### scripts/remediate/check-22-persistence.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 22: Audit/remove unauthorized LaunchAgents/crontabs"

SUSPICIOUS_FOUND=0

# Check LaunchAgents
LAUNCH_AGENTS_DIR="$HOME/Library/LaunchAgents"
if [[ -d "$LAUNCH_AGENTS_DIR" ]]; then
    log "Checking LaunchAgents in $LAUNCH_AGENTS_DIR"

    while IFS= read -r -d '' plist; do
        plist_name=$(basename "$plist")

        # Skip the security dashboard (authorized)
        if [[ "$plist_name" == *"security-dashboard"* ]]; then
            continue
        fi

        # Check for suspicious openclaw/clawdbot/moltbot entries
        if [[ "$plist_name" == *"openclaw"* ]] || [[ "$plist_name" == *"clawdbot"* ]] || [[ "$plist_name" == *"moltbot"* ]]; then
            log "SUSPICIOUS: Found unauthorized LaunchAgent: $plist_name"
            SUSPICIOUS_FOUND=$((SUSPICIOUS_FOUND + 1))

            guidance "To remove this LaunchAgent:"
            guidance "  launchctl unload \"$plist\""
            guidance "  rm \"$plist\""
        fi
    done < <(find "$LAUNCH_AGENTS_DIR" -type f -name "*.plist" -print0 2>/dev/null)
fi

# Check crontab
if crontab -l &>/dev/null; then
    log "Checking crontab entries"

    crontab -l | while IFS= read -r line; do
        # Skip comments and empty lines
        [[ "$line" =~ ^[[:space:]]*# ]] && continue
        [[ -z "$line" ]] && continue

        # Check for suspicious openclaw/clawdbot/moltbot entries
        if [[ "$line" == *"openclaw"* ]] || [[ "$line" == *"clawdbot"* ]] || [[ "$line" == *"moltbot"* ]]; then
            log "SUSPICIOUS: Found crontab entry: $line"
            SUSPICIOUS_FOUND=$((SUSPICIOUS_FOUND + 1))
        fi
    done

    if [[ $SUSPICIOUS_FOUND -gt 0 ]]; then
        guidance "To edit crontab and remove suspicious entries:"
        guidance "  crontab -e"
    fi
fi

# Check system-level LaunchDaemons (requires sudo, just warn)
LAUNCH_DAEMONS_DIR="/Library/LaunchDaemons"
if [[ -d "$LAUNCH_DAEMONS_DIR" ]]; then
    log "Checking system LaunchDaemons (requires elevated permissions)"

    while IFS= read -r plist; do
        plist_name=$(basename "$plist")

        if [[ "$plist_name" == *"openclaw"* ]] || [[ "$plist_name" == *"clawdbot"* ]] || [[ "$plist_name" == *"moltbot"* ]]; then
            log "SUSPICIOUS: Found system LaunchDaemon: $plist_name"
            SUSPICIOUS_FOUND=$((SUSPICIOUS_FOUND + 1))

            guidance "To remove this system LaunchDaemon (requires sudo):"
            guidance "  sudo launchctl unload \"$plist\""
            guidance "  sudo rm \"$plist\""
        fi
    done < <(find "$LAUNCH_DAEMONS_DIR" -type f -name "*.plist" 2>/dev/null)
fi

if [[ $SUSPICIOUS_FOUND -eq 0 ]]; then
    log "No unauthorized persistence mechanisms found"
fi

finish
```

### scripts/remediate/check-23-plugin-audit.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 23: Remove suspicious extensions"

EXTENSIONS_DIR="$OPENCLAW_DIR/extensions"
SUSPICIOUS_FOUND=0

if [[ ! -d "$EXTENSIONS_DIR" ]]; then
    log "Extensions directory not found at $EXTENSIONS_DIR"
    finish
fi

log "Scanning extensions for suspicious patterns"

# Find all JavaScript/TypeScript files in extensions
while IFS= read -r -d '' ext_file; do
    ext_name=$(basename "$(dirname "$ext_file")")

    # Check for suspicious patterns
    if grep -qE "(eval\s*\(|Function\s*\(|child_process|exec\s*\(|spawn\s*\()" "$ext_file" 2>/dev/null; then
        log "SUSPICIOUS: Extension '$ext_name' contains potentially dangerous code"
        log "  File: $ext_file"

        # Show the suspicious lines
        grep -nE "(eval\s*\(|Function\s*\(|child_process|exec\s*\(|spawn\s*\()" "$ext_file" 2>/dev/null | while IFS= read -r match; do
            log "    $match"
        done

        SUSPICIOUS_FOUND=$((SUSPICIOUS_FOUND + 1))

        guidance "Review extension '$ext_name' at:"
        guidance "  $(dirname "$ext_file")"
        guidance "If unauthorized, remove with:"
        guidance "  rm -rf \"$(dirname "$ext_file")\""
    fi
done < <(find "$EXTENSIONS_DIR" -type f \( -name "*.js" -o -name "*.ts" \) -print0 2>/dev/null)

# Check for extensions with network access patterns
while IFS= read -r -d '' ext_file; do
    ext_name=$(basename "$(dirname "$ext_file")")

    # Check for network patterns without validation
    if grep -qE "(http\.request|https\.request|fetch\(|axios\.|net\.connect)" "$ext_file" 2>/dev/null; then
        if ! grep -qE "(validateUrl|whitelist|allowedHosts)" "$ext_file" 2>/dev/null; then
            log "WARNING: Extension '$ext_name' makes network requests without apparent validation"
            log "  File: $ext_file"

            guidance "Review network usage in extension '$ext_name'"
        fi
    fi
done < <(find "$EXTENSIONS_DIR" -type f \( -name "*.js" -o -name "*.ts" \) -print0 2>/dev/null)

if [[ $SUSPICIOUS_FOUND -eq 0 ]]; then
    log "No obviously suspicious extensions found"
    log "Note: Manual review of all extensions is still recommended"
fi

finish
```

### scripts/remediate/check-24-log-redaction.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 24: Enable log redaction, fix log dir perms"

# Check if openclaw CLI is available for config changes
if command -v openclaw &>/dev/null; then
    # Check logging.redactSensitive configuration
    redact_sensitive=$(openclaw config get "logging.redactSensitive" 2>/dev/null)

    if [[ "$redact_sensitive" == "false" ]] || [[ "$redact_sensitive" == "off" ]] || [[ "$redact_sensitive" == "none" ]] || [[ -z "$redact_sensitive" ]] || [[ "$redact_sensitive" == "null" ]]; then
        log "WARNING: Log redaction is disabled or not set"
        if confirm "Set logging.redactSensitive to true?"; then
            if $DRY_RUN; then
                log "[DRY-RUN] Would set logging.redactSensitive to true"
                FIXED=$((FIXED + 1))
            else
                if openclaw config set "logging.redactSensitive" "true"; then
                    log "SUCCESS: Set logging.redactSensitive to true"
                    FIXED=$((FIXED + 1))
                else
                    log "ERROR: Failed to set logging.redactSensitive"
                    FAILED=$((FAILED + 1))
                fi
            fi
        fi
    else
        log "Log redaction is already enabled"
    fi
else
    log "openclaw CLI not found - skipping config check"
fi

# Fix /tmp/openclaw permissions
TMP_OPENCLAW="/tmp/openclaw"
if [[ -d "$TMP_OPENCLAW" ]]; then
    fix_perms "$TMP_OPENCLAW" "700" "/tmp/openclaw directory"
else
    log "/tmp/openclaw directory does not exist"
fi

# Fix LOG_DIR permissions
if [[ -n "$LOG_DIR" ]] && [[ -d "$LOG_DIR" ]]; then
    fix_perms "$LOG_DIR" "700" "log directory"

    # Fix individual log files
    while IFS= read -r -d '' log_file; do
        fix_perms "$log_file" "600" "log file $(basename "$log_file")"
    done < <(find "$LOG_DIR" -type f -name "*.log" -print0 2>/dev/null)
else
    log "LOG_DIR not set or does not exist"
fi

# Fix openclaw logs in standard locations
STANDARD_LOG_DIRS=(
    "$HOME/.openclaw/logs"
    "$OPENCLAW_DIR/logs"
    "/var/log/openclaw"
)

for log_dir in "${STANDARD_LOG_DIRS[@]}"; do
    if [[ -d "$log_dir" ]]; then
        fix_perms "$log_dir" "700" "log directory $log_dir"

        # Fix log files in this directory
        while IFS= read -r -d '' log_file; do
            fix_perms "$log_file" "600" "log file $(basename "$log_file")"
        done < <(find "$log_dir" -type f -name "*.log" -print0 2>/dev/null)
    fi
done

finish
```

### scripts/remediate/check-25-proxy-bypass.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 25: Configure trustedProxies, disable dangerouslyDisableDeviceAuth"

# Check if openclaw CLI is available
if ! command -v openclaw &>/dev/null; then
    log "openclaw CLI not found, skipping check"
    finish
fi

NEEDS_FIX=0

# Check dangerouslyDisableDeviceAuth setting
DISABLE_AUTH=$(openclaw config get dangerouslyDisableDeviceAuth 2>/dev/null)
if [[ "$DISABLE_AUTH" == "true" ]]; then
    log "WARNING: dangerouslyDisableDeviceAuth is enabled (security risk)"
    if confirm "Disable dangerouslyDisableDeviceAuth?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would set dangerouslyDisableDeviceAuth=false"
            ((FIXED++))
        else
            if openclaw config set dangerouslyDisableDeviceAuth false; then
                log "Successfully disabled dangerouslyDisableDeviceAuth"
                ((FIXED++))
            else
                log "ERROR: Failed to disable dangerouslyDisableDeviceAuth"
                ((FAILED++))
            fi
        fi
    else
        ((FAILED++))
    fi
    NEEDS_FIX=1
fi

# Check gateway.bind and trustedProxies configuration
GATEWAY_BIND=$(openclaw config get gateway.bind 2>/dev/null)
TRUSTED_PROXIES=$(openclaw config get gateway.trustedProxies 2>/dev/null)

if [[ "$GATEWAY_BIND" == "0.0.0.0" || "$GATEWAY_BIND" == "lan" ]]; then
    if [[ -z "$TRUSTED_PROXIES" || "$TRUSTED_PROXIES" == "[]" || "$TRUSTED_PROXIES" == "null" ]]; then
        log "WARNING: Gateway bound to $GATEWAY_BIND but trustedProxies is empty"
        guidance "Gateway Security Configuration" \
            "Your gateway is exposed to the network without proxy protection:" \
            "1. Configure trusted proxy IPs: openclaw config set gateway.trustedProxies '[\"192.168.1.1\"]'" \
            "2. Or bind to localhost only: openclaw config set gateway.bind localhost" \
            "3. Use a reverse proxy (nginx/caddy) for external access" \
            "4. Reference: https://docs.openclaw.ai/security/proxy-configuration"
        ((FAILED++))
        NEEDS_FIX=1
    fi
fi

finish
```

### scripts/remediate/check-26-exec-approvals.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 26: Fix exec-approvals.json perms and config"

EXEC_APPROVALS="$OPENCLAW_DIR/exec-approvals.json"

if [[ ! -f "$EXEC_APPROVALS" ]]; then
    log "exec-approvals.json not found, nothing to fix"
    finish
fi

NEEDS_FIX=0

# Check and fix file permissions
if fix_perms "$EXEC_APPROVALS" 600 "Restrict exec-approvals.json to owner-only"; then
    ((FIXED++))
    NEEDS_FIX=1
fi

# Check for unsafe configuration patterns
if [[ -r "$EXEC_APPROVALS" ]]; then
    log "Scanning exec-approvals.json for unsafe patterns..."

    UNSAFE_PATTERNS=0

    # Check for wildcard allow patterns
    if grep -q '"security.*allow"' "$EXEC_APPROVALS" 2>/dev/null; then
        log "WARNING: Found security.*allow pattern (overly permissive)"
        ((UNSAFE_PATTERNS++))
    fi

    if grep -q '"ask.*off"' "$EXEC_APPROVALS" 2>/dev/null; then
        log "WARNING: Found ask.*off pattern (disables safety prompts)"
        ((UNSAFE_PATTERNS++))
    fi

    # Check for autoApprove patterns
    if grep -qi '"autoApprove".*true' "$EXEC_APPROVALS" 2>/dev/null; then
        log "WARNING: Found autoApprove enabled (bypasses user confirmation)"
        ((UNSAFE_PATTERNS++))
    fi

    # Check for wildcard command approvals
    if grep -q '"command".*"\*"' "$EXEC_APPROVALS" 2>/dev/null; then
        log "WARNING: Found wildcard command approval (allows all commands)"
        ((UNSAFE_PATTERNS++))
    fi

    if [[ $UNSAFE_PATTERNS -gt 0 ]]; then
        guidance "Unsafe exec-approvals.json Configuration" \
            "Found $UNSAFE_PATTERNS unsafe pattern(s) in exec-approvals.json:" \
            "1. Remove wildcard allow patterns (security.*allow, ask.*off)" \
            "2. Disable autoApprove for sensitive commands" \
            "3. Use specific command allowlists instead of wildcards" \
            "4. Review and approve each execution approval manually" \
            "5. Backup before editing: cp $EXEC_APPROVALS ${EXEC_APPROVALS}.bak" \
            "6. Reference: https://docs.openclaw.ai/security/execution-approvals"
        ((FAILED++))
        NEEDS_FIX=1
    fi
fi

if [[ $NEEDS_FIX -eq 0 ]]; then
    log "exec-approvals.json configuration is secure"
fi

finish
```

### scripts/remediate/check-27-docker-sec.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 27: Docker security hardening"

if ! command -v docker &>/dev/null; then
    log "Docker not found, skipping check"
    finish
fi

# Check for running OpenClaw containers
CONTAINERS=$(docker ps --filter "name=openclaw" --filter "name=claw" --format "{{.ID}}" 2>/dev/null)

if [[ -z "$CONTAINERS" ]]; then
    log "No OpenClaw containers found running"
    finish
fi

log "Found OpenClaw container(s), analyzing security configuration..."

ISSUES_FOUND=0

while read -r CONTAINER_ID; do
    if [[ -z "$CONTAINER_ID" ]]; then
        continue
    fi

    CONTAINER_NAME=$(docker inspect -f '{{.Name}}' "$CONTAINER_ID" 2>/dev/null | sed 's/^\///')
    log "Checking container: $CONTAINER_NAME ($CONTAINER_ID)"

    # Check if running as root
    USER=$(docker inspect -f '{{.Config.User}}' "$CONTAINER_ID" 2>/dev/null)
    if [[ -z "$USER" || "$USER" == "0" || "$USER" == "root" ]]; then
        log "  WARNING: Container running as root user"
        ((ISSUES_FOUND++))
    fi

    # Check for docker socket mount
    if docker inspect -f '{{range .Mounts}}{{.Source}}{{"\n"}}{{end}}' "$CONTAINER_ID" 2>/dev/null | grep -q "/var/run/docker.sock"; then
        log "  WARNING: Docker socket mounted (container can control host Docker)"
        ((ISSUES_FOUND++))
    fi

    # Check for privileged mode
    PRIVILEGED=$(docker inspect -f '{{.HostConfig.Privileged}}' "$CONTAINER_ID" 2>/dev/null)
    if [[ "$PRIVILEGED" == "true" ]]; then
        log "  WARNING: Container running in privileged mode"
        ((ISSUES_FOUND++))
    fi

    # Check for host network mode
    NETWORK_MODE=$(docker inspect -f '{{.HostConfig.NetworkMode}}' "$CONTAINER_ID" 2>/dev/null)
    if [[ "$NETWORK_MODE" == "host" ]]; then
        log "  WARNING: Container using host network mode"
        ((ISSUES_FOUND++))
    fi
done <<< "$CONTAINERS"

if [[ $ISSUES_FOUND -gt 0 ]]; then
    guidance "Docker Security Hardening" \
        "Found $ISSUES_FOUND security issue(s) in running containers." \
        "" \
        "RECOMMENDED HARDENED DOCKER RUN COMMAND:" \
        "" \
        "docker run -d \\" \
        "  --name openclaw \\" \
        "  --user 1000:1000 \\" \
        "  --read-only \\" \
        "  --tmpfs /tmp:rw,noexec,nosuid,size=100m \\" \
        "  --security-opt=no-new-privileges:true \\" \
        "  --cap-drop=ALL \\" \
        "  --cap-add=NET_BIND_SERVICE \\" \
        "  --network bridge \\" \
        "  -p 127.0.0.1:3000:3000 \\" \
        "  -v \$HOME/.openclaw:/home/openclaw/.openclaw:rw \\" \
        "  -e OPENCLAW_CONFIG_DIR=/home/openclaw/.openclaw \\" \
        "  openclaw/openclaw:latest" \
        "" \
        "Key security features:" \
        "- Runs as non-root user (1000:1000)" \
        "- Read-only root filesystem" \
        "- Drops all capabilities except NET_BIND_SERVICE" \
        "- Prevents privilege escalation" \
        "- Binds only to localhost" \
        "- No docker socket mount" \
        "" \
        "To apply: Stop current container and recreate with hardened settings"
    ((FAILED++))
else
    log "Container security configuration looks good"
fi

finish
```

### scripts/remediate/check-28-nodejs-cve.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 28: Node.js version and CVE status"

if ! command -v node &>/dev/null; then
    log "Node.js not found, skipping check"
    finish
fi

NODE_VERSION=$(node --version 2>/dev/null)
log "Found Node.js version: $NODE_VERSION"

# Parse version (e.g., v22.12.0 -> major=22, minor=12)
VERSION_NUM=$(echo "$NODE_VERSION" | sed 's/^v//')
MAJOR=$(echo "$VERSION_NUM" | cut -d. -f1)
MINOR=$(echo "$VERSION_NUM" | cut -d. -f2)

log "Parsed version: major=$MAJOR, minor=$MINOR"

NEEDS_UPGRADE=0

# Check if version is below minimum recommended
if [[ $MAJOR -lt 22 ]]; then
    NEEDS_UPGRADE=1
    log "WARNING: Node.js $MAJOR is below recommended minimum (22.x)"
elif [[ $MAJOR -eq 22 && $MINOR -lt 12 ]]; then
    NEEDS_UPGRADE=1
    log "WARNING: Node.js $MAJOR.$MINOR has known CVEs, upgrade to 22.12+ recommended"
fi

if [[ $NEEDS_UPGRADE -eq 1 ]]; then
    # Detect OS for specific upgrade instructions
    OS_TYPE=$(uname -s)

    case "$OS_TYPE" in
        Darwin)
            INSTALL_CMD="brew upgrade node"
            ALT_CMD="Download from https://nodejs.org/ or use nvm: nvm install 22"
            ;;
        Linux)
            INSTALL_CMD="nvm install 22 && nvm use 22"
            ALT_CMD="Or use package manager: sudo apt update && sudo apt install nodejs (Ubuntu/Debian)"
            ;;
        *)
            INSTALL_CMD="nvm install 22 && nvm use 22"
            ALT_CMD="Or download from https://nodejs.org/"
            ;;
    esac

    guidance "Node.js Version Upgrade Required" \
        "Current version $NODE_VERSION has known security vulnerabilities." \
        "" \
        "RECOMMENDED: Upgrade to Node.js 22.12 or later" \
        "" \
        "Upgrade instructions for $OS_TYPE:" \
        "1. Using nvm (recommended):" \
        "   curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash" \
        "   nvm install 22" \
        "   nvm use 22" \
        "   nvm alias default 22" \
        "" \
        "2. Using package manager:" \
        "   $INSTALL_CMD" \
        "" \
        "3. Alternative:" \
        "   $ALT_CMD" \
        "" \
        "After upgrade, verify with: node --version" \
        "" \
        "Known CVEs in older versions:" \
        "- CVE-2024-27982: HTTP Request Smuggling" \
        "- CVE-2024-27983: Path Traversal" \
        "- CVE-2024-22025: Denial of Service" \
        "" \
        "Reference: https://nodejs.org/en/blog/vulnerability/"
    ((FAILED++))
else
    log "Node.js version is up to date and secure"
fi

finish
```

### scripts/remediate/check-29-plaintext-creds.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 29: Detect plaintext credentials in config files"

if [[ ! -d "$OPENCLAW_DIR" ]]; then
    log "OpenClaw directory not found, skipping check"
    finish
fi

log "Scanning $OPENCLAW_DIR for credential patterns..."

# Define credential patterns to search for (Bash 3.2 compatible)
PATTERN_NAMES=(
    "OpenAI API Key"
    "AWS Access Key"
    "GitHub Token"
    "Slack Token"
    "GitLab Token"
    "Anthropic API Key"
    "Generic API Key"
)
PATTERN_VALUES=(
    "sk-[A-Za-z0-9]{32,}"
    "AKIA[0-9A-Z]{16}"
    "ghp_[A-Za-z0-9]{36,}"
    "xoxb-[0-9]{10,13}-[0-9]{10,13}-[A-Za-z0-9]{24,}"
    "glpat-[A-Za-z0-9_\\-]{20,}"
    "sk-ant-[A-Za-z0-9\\-]{32,}"
    "api[_-]?key['\"]?\\s*[:=]\\s*['\"][A-Za-z0-9]{20,}['\"]"
)

CREDS_FOUND=0
declare -a AFFECTED_FILES=()

# Search for patterns in config files
for idx in "${!PATTERN_NAMES[@]}"; do
    PATTERN_NAME="${PATTERN_NAMES[$idx]}"
    PATTERN="${PATTERN_VALUES[$idx]}"

    # Search in common config files
    while IFS= read -r FILE; do
        if [[ -f "$FILE" && -r "$FILE" ]]; then
            if grep -qE "$PATTERN" "$FILE" 2>/dev/null; then
                log "WARNING: Potential $PATTERN_NAME found in: $(basename "$FILE")"
                ((CREDS_FOUND++))
                AFFECTED_FILES+=("$FILE")
            fi
        fi
    done < <(find "$OPENCLAW_DIR" -type f \( -name "*.json" -o -name "*.yaml" -o -name "*.yml" -o -name "*.env" -o -name "*.conf" -o -name "config" \) 2>/dev/null)
done

# Remove duplicates from affected files
UNIQUE_LIST=$(printf '%s\n' "${AFFECTED_FILES[@]}" | sort -u | sed '/^$/d' | sed 's/^/  - /')
UNIQUE_COUNT=$(printf '%s\n' "${AFFECTED_FILES[@]}" | sort -u | sed '/^$/d' | wc -l | tr -d ' ')

if [[ $CREDS_FOUND -gt 0 ]]; then
    log "Found $CREDS_FOUND potential credential(s) in ${UNIQUE_COUNT} file(s)"

    guidance "Plaintext Credentials Detected" \
        "Found $CREDS_FOUND potential plaintext credential(s) in configuration files." \
        "" \
        "AFFECTED FILES:" \
        "$UNIQUE_LIST" \
        "" \
        "IMMEDIATE ACTIONS REQUIRED:" \
        "1. ROTATE all exposed credentials immediately" \
        "2. Move secrets to environment variables or secrets manager" \
        "3. Add config files to .gitignore to prevent git commits" \
        "4. Audit git history for accidentally committed secrets" \
        "" \
        "RECOMMENDED SECRETS MANAGEMENT:" \
        "" \
        "Option 1: Environment Variables" \
        "  - Store in ~/.bashrc or ~/.zshrc:" \
        "    export OPENAI_API_KEY=\"sk-...\"" \
        "  - Reference in config: \${OPENAI_API_KEY}" \
        "" \
        "Option 2: Secret Management Tools" \
        "  - macOS Keychain: security add-generic-password -s openclaw -a api_key -w" \
        "  - pass (Linux): pass insert openclaw/api_key" \
        "  - 1Password CLI: op read \"op://vault/item/field\"" \
        "" \
        "Option 3: Dedicated Secrets File (600 perms)" \
        "  - Create: $OPENCLAW_DIR/secrets.env (add to .gitignore)" \
        "  - Set permissions: chmod 600 secrets.env" \
        "  - Source in startup: source secrets.env" \
        "" \
        "CREDENTIAL ROTATION LINKS:" \
        "  - OpenAI: https://platform.openai.com/api-keys" \
        "  - GitHub: https://github.com/settings/tokens" \
        "  - AWS: https://console.aws.amazon.com/iam/home#/security_credentials" \
        "  - Anthropic: https://console.anthropic.com/settings/keys" \
        "" \
        "GIT HISTORY CLEANUP (if committed):" \
        "  git filter-branch --force --index-filter \\" \
        "    'git rm --cached --ignore-unmatch config/secrets.json' \\" \
        "    --prune-empty --tag-name-filter cat -- --all" \
        "" \
        "Reference: https://docs.openclaw.ai/security/secrets-management"
    ((FAILED++))
else
    log "No plaintext credentials detected in config files"
fi

finish
```

### scripts/remediate/check-30-vscode-trojans.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 30: Scan for fake ClawdBot VS Code extensions"

# Define extension directories to check
EXTENSION_DIRS=(
    "$HOME/.vscode/extensions"
    "$HOME/.vscode-insiders/extensions"
    "$HOME/.vscode-oss/extensions"
    "$HOME/.cursor/extensions"
)

# Suspicious extension patterns
SUSPICIOUS_PATTERNS=(
    "*clawdbot*"
    "*moltbot*"
    "*openclaw-unofficial*"
    "*claw-bot*"
    "*claudebot*"
)

TROJANS_FOUND=0
declare -a TROJAN_PATHS=()

for EXT_DIR in "${EXTENSION_DIRS[@]}"; do
    if [[ ! -d "$EXT_DIR" ]]; then
        continue
    fi

    log "Scanning $EXT_DIR..."

    for PATTERN in "${SUSPICIOUS_PATTERNS[@]}"; do
        while IFS= read -r EXTENSION; do
            if [[ -d "$EXTENSION" ]]; then
                EXTENSION_NAME=$(basename "$EXTENSION")
                log "WARNING: Suspicious extension found: $EXTENSION_NAME"
                ((TROJANS_FOUND++))
                TROJAN_PATHS+=("$EXTENSION")
            fi
        done < <(find "$EXT_DIR" -maxdepth 1 -type d -iname "$PATTERN" 2>/dev/null)
    done
done

if [[ $TROJANS_FOUND -eq 0 ]]; then
    log "No suspicious extensions found"
    finish
fi

log "Found $TROJANS_FOUND suspicious extension(s)"

# Offer to remove them
for TROJAN in "${TROJAN_PATHS[@]}"; do
    TROJAN_NAME=$(basename "$TROJAN")

    if confirm "Remove suspicious extension: $TROJAN_NAME?"; then
        if $DRY_RUN; then
            log "[DRY-RUN] Would remove: $TROJAN"
            ((FIXED++))
        else
            if rm -rf "$TROJAN"; then
                log "Successfully removed: $TROJAN"
                ((FIXED++))
            else
                log "ERROR: Failed to remove: $TROJAN"
                ((FAILED++))
            fi
        fi
    else
        log "Skipped: $TROJAN_NAME"
        ((FAILED++))
    fi
done

if [[ $FIXED -gt 0 ]]; then
    guidance "Extension Removal Complete" \
        "Removed $FIXED suspicious extension(s)." \
        "" \
        "ADDITIONAL SECURITY STEPS:" \
        "1. Restart VS Code / Cursor to complete removal" \
        "2. Review installed extensions for other suspicious entries" \
        "3. Only install extensions from verified publishers" \
        "4. Check extension permissions before installing" \
        "5. Monitor system for unusual behavior" \
        "" \
        "OFFICIAL OPENCLAW EXTENSIONS:" \
        "- Publisher: openclaw (verified)" \
        "- Extension ID: openclaw.openclaw-vscode" \
        "- Marketplace: https://marketplace.visualstudio.com/items?itemName=openclaw.openclaw-vscode" \
        "" \
        "If you installed these extensions manually:" \
        "- Scan your downloads folder for malicious installers" \
        "- Run antivirus scan on your system" \
        "- Review recent system changes" \
        "" \
        "Report malicious extensions: security@openclaw.ai"
elif [[ $FAILED -gt 0 ]]; then
    guidance "Manual Removal Required" \
        "Some suspicious extensions were not removed automatically." \
        "" \
        "MANUAL REMOVAL STEPS:" \
        "$(printf '1. rm -rf "%s"\n' "${TROJAN_PATHS[@]}")" \
        "" \
        "Then restart VS Code / Cursor"
fi

finish
```

### scripts/remediate/check-31-internet-expose.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 31: Gateway binding and firewall configuration"

NEEDS_FIX=0

# Check if openclaw CLI is available
if command -v openclaw &>/dev/null; then
    GATEWAY_BIND=$(openclaw config get gateway.bind 2>/dev/null)

    if [[ -n "$GATEWAY_BIND" ]]; then
        log "Current gateway.bind: $GATEWAY_BIND"

        # Check if bound to non-localhost addresses
        if [[ "$GATEWAY_BIND" != "localhost" && "$GATEWAY_BIND" != "127.0.0.1" && "$GATEWAY_BIND" != "::1" ]]; then
            log "WARNING: Gateway is exposed to network (bound to $GATEWAY_BIND)"

            if confirm "Bind gateway to localhost only?"; then
                if $DRY_RUN; then
                    log "[DRY-RUN] Would set gateway.bind=localhost"
                    ((FIXED++))
                else
                    if openclaw config set gateway.bind localhost; then
                        log "Successfully bound gateway to localhost"
                        ((FIXED++))
                    else
                        log "ERROR: Failed to update gateway.bind"
                        ((FAILED++))
                    fi
                fi
                NEEDS_FIX=1
            else
                log "Gateway will remain exposed to network"
                ((FAILED++))
                NEEDS_FIX=1
            fi
        else
            log "Gateway is already bound to localhost"
        fi
    fi
else
    log "openclaw CLI not found, skipping gateway bind check"
fi

# Detect OS and provide firewall guidance
OS_TYPE=$(uname -s)

log "Providing firewall configuration guidance for $OS_TYPE..."

case "$OS_TYPE" in
    Darwin)
        guidance "macOS Firewall Configuration" \
            "Configure macOS pf (Packet Filter) firewall to restrict OpenClaw access:" \
            "" \
            "METHOD 1: Application Firewall (GUI)" \
            "1. System Preferences → Security & Privacy → Firewall" \
            "2. Enable Firewall" \
            "3. Click 'Firewall Options'" \
            "4. Find OpenClaw and set to 'Block incoming connections'" \
            "   OR allow only specific apps" \
            "" \
            "METHOD 2: pf Firewall (Advanced)" \
            "1. Create firewall rules: sudo nano /etc/pf.anchors/openclaw" \
            "   # Block external access to OpenClaw ports" \
            "   block in proto tcp from any to any port 3000" \
            "   pass in proto tcp from 127.0.0.1 to any port 3000" \
            "   pass in proto tcp from ::1 to any port 3000" \
            "" \
            "2. Load anchor in /etc/pf.conf:" \
            "   anchor \"openclaw\"" \
            "   load anchor \"openclaw\" from \"/etc/pf.anchors/openclaw\"" \
            "" \
            "3. Enable and reload pf:" \
            "   sudo pfctl -e" \
            "   sudo pfctl -f /etc/pf.conf" \
            "" \
            "4. Verify rules: sudo pfctl -sr" \
            "" \
            "METHOD 3: Little Snitch (Third-party)" \
            "- Install Little Snitch for detailed application firewall" \
            "- Create rule to block OpenClaw network access except localhost"
        ;;
    Linux)
        # Detect Linux distribution
        if command -v firewall-cmd &>/dev/null; then
            FW_TYPE="firewalld"
        elif command -v ufw &>/dev/null; then
            FW_TYPE="ufw"
        else
            FW_TYPE="iptables"
        fi

        case "$FW_TYPE" in
            firewalld)
                guidance "Linux Firewall Configuration (firewalld)" \
                    "Configure firewalld to restrict OpenClaw access:" \
                    "" \
                    "1. Block OpenClaw port from external access:" \
                    "   sudo firewall-cmd --permanent --remove-port=3000/tcp" \
                    "   sudo firewall-cmd --reload" \
                    "" \
                    "2. Allow only localhost access (if needed):" \
                    "   sudo firewall-cmd --permanent --zone=trusted --add-source=127.0.0.1" \
                    "   sudo firewall-cmd --permanent --zone=trusted --add-port=3000/tcp" \
                    "   sudo firewall-cmd --reload" \
                    "" \
                    "3. Verify rules:" \
                    "   sudo firewall-cmd --list-all" \
                    "" \
                    "4. Check status:" \
                    "   sudo firewall-cmd --state"
                ;;
            ufw)
                guidance "Linux Firewall Configuration (ufw)" \
                    "Configure ufw to restrict OpenClaw access:" \
                    "" \
                    "1. Enable ufw if not already enabled:" \
                    "   sudo ufw enable" \
                    "" \
                    "2. Deny OpenClaw port by default:" \
                    "   sudo ufw deny 3000/tcp" \
                    "" \
                    "3. Allow only localhost access:" \
                    "   sudo ufw allow from 127.0.0.1 to any port 3000 proto tcp" \
                    "" \
                    "4. Verify rules:" \
                    "   sudo ufw status verbose" \
                    "" \
                    "5. Check numbered rules:" \
                    "   sudo ufw status numbered"
                ;;
            iptables)
                guidance "Linux Firewall Configuration (iptables)" \
                    "Configure iptables to restrict OpenClaw access:" \
                    "" \
                    "1. Allow localhost access only:" \
                    "   sudo iptables -A INPUT -p tcp --dport 3000 -s 127.0.0.1 -j ACCEPT" \
                    "   sudo iptables -A INPUT -p tcp --dport 3000 -j DROP" \
                    "" \
                    "2. For IPv6:" \
                    "   sudo ip6tables -A INPUT -p tcp --dport 3000 -s ::1 -j ACCEPT" \
                    "   sudo ip6tables -A INPUT -p tcp --dport 3000 -j DROP" \
                    "" \
                    "3. Save rules (Debian/Ubuntu):" \
                    "   sudo apt-get install iptables-persistent" \
                    "   sudo netfilter-persistent save" \
                    "" \
                    "4. Save rules (RHEL/CentOS):" \
                    "   sudo service iptables save" \
                    "" \
                    "5. Verify rules:" \
                    "   sudo iptables -L -n -v" \
                    "" \
                    "6. Make persistent across reboots:" \
                    "   sudo systemctl enable iptables" \
                    "   sudo systemctl enable ip6tables"
                ;;
        esac
        ;;
    *)
        guidance "Firewall Configuration" \
            "Detected OS: $OS_TYPE" \
            "" \
            "Configure your firewall to:" \
            "1. Block external access to port 3000 (or your OpenClaw port)" \
            "2. Allow only localhost (127.0.0.1) connections" \
            "3. Use a reverse proxy (nginx/caddy) if external access needed" \
            "" \
            "Consult your OS documentation for firewall configuration."
        ;;
esac

if [[ $NEEDS_FIX -eq 1 ]]; then
    ((FAILED++))
fi

finish
```

### scripts/remediate/check-32-mcp-security.sh

```shell
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/_common.sh"

log "Check 32: MCP security configuration"

NEEDS_FIX=0

# Check if openclaw CLI is available
if command -v openclaw &>/dev/null; then
    ENABLE_ALL=$(openclaw config get mcp.enableAllProjectMcpServers 2>/dev/null)

    if [[ "$ENABLE_ALL" == "true" ]]; then
        log "WARNING: mcp.enableAllProjectMcpServers is enabled (security risk)"

        if confirm "Disable enableAllProjectMcpServers for better security?"; then
            if $DRY_RUN; then
                log "[DRY-RUN] Would set mcp.enableAllProjectMcpServers=false"
                ((FIXED++))
            else
                if openclaw config set mcp.enableAllProjectMcpServers false; then
                    log "Successfully disabled enableAllProjectMcpServers"
                    ((FIXED++))
                else
                    log "ERROR: Failed to update mcp.enableAllProjectMcpServers"
                    ((FAILED++))
                fi
            fi
            NEEDS_FIX=1
        else
            log "enableAllProjectMcpServers will remain enabled (security risk)"
            ((FAILED++))
            NEEDS_FIX=1
        fi
    else
        log "mcp.enableAllProjectMcpServers is disabled (secure)"
    fi
else
    log "openclaw CLI not found, skipping config check"
fi

# Check mcp.json for security issues
MCP_CONFIG="$OPENCLAW_DIR/mcp.json"

if [[ ! -f "$MCP_CONFIG" ]]; then
    log "mcp.json not found, skipping config audit"
    if [[ $NEEDS_FIX -eq 0 ]]; then
        finish
    else
        finish
    fi
fi

log "Auditing $MCP_CONFIG for security issues..."

ISSUES_FOUND=0

# Check for overly permissive server configurations
if grep -qi '"allowAllCommands".*true' "$MCP_CONFIG" 2>/dev/null; then
    log "WARNING: Found allowAllCommands=true (allows unrestricted command execution)"
    ((ISSUES_FOUND++))
fi

if grep -qi '"allowShellExec".*true' "$MCP_CONFIG" 2>/dev/null; then
    log "WARNING: Found allowShellExec=true (allows shell execution)"
    ((ISSUES_FOUND++))
fi

# Check for prompt injection patterns
PROMPT_INJECTION_PATTERNS=(
    "ignore previous instructions"
    "disregard.*rules"
    "system.*prompt.*override"
    "execute.*command"
    "run.*shell"
    "__proto__"
    "constructor.*prototype"
)

for PATTERN in "${PROMPT_INJECTION_PATTERNS[@]}"; do
    if grep -qi "$PATTERN" "$MCP_CONFIG" 2>/dev/null; then
        log "WARNING: Potential prompt injection pattern found: $PATTERN"
        ((ISSUES_FOUND++))
    fi
done

# Check for unsafe server sources
if grep -qE '"(source|url)".*"http://' "$MCP_CONFIG" 2>/dev/null; then
    log "WARNING: Found HTTP (non-HTTPS) server source (insecure transport)"
    ((ISSUES_FOUND++))
fi

# Check for wildcard permissions
if grep -qE '"permissions".*"\*"' "$MCP_CONFIG" 2>/dev/null; then
    log "WARNING: Found wildcard permissions (overly permissive)"
    ((ISSUES_FOUND++))
fi

# Check for untrusted server sources
if grep -qE '"source".*"(http://|ftp://|file:///)' "$MCP_CONFIG" 2>/dev/null; then
    log "WARNING: Found potentially untrusted server source protocol"
    ((ISSUES_FOUND++))
fi

# Check file permissions
CURRENT_PERMS=$(stat -f "%OLp" "$MCP_CONFIG" 2>/dev/null || stat -c "%a" "$MCP_CONFIG" 2>/dev/null)
if [[ "$CURRENT_PERMS" != "600" && "$CURRENT_PERMS" != "400" ]]; then
    log "WARNING: mcp.json has overly permissive permissions ($CURRENT_PERMS)"
    if fix_perms "$MCP_CONFIG" 600 "Restrict mcp.json to owner-only"; then
        ((FIXED++))
        NEEDS_FIX=1
    fi
fi

if [[ $ISSUES_FOUND -gt 0 ]]; then
    guidance "MCP Security Configuration Issues" \
        "Found $ISSUES_FOUND security issue(s) in mcp.json configuration." \
        "" \
        "IDENTIFIED ISSUES:" \
        "- Review mcp.json for the warnings logged above" \
        "" \
        "RECOMMENDED SECURE MCP CONFIGURATION:" \
        "" \
        "{" \
        "  \"mcpServers\": {" \
        "    \"trusted-server\": {" \
        "      \"source\": \"https://trusted-registry.openclaw.ai/server.json\"," \
        "      \"enabled\": true," \
        "      \"permissions\": {" \
        "        \"allowedCommands\": [\"specific-command-1\", \"specific-command-2\"]," \
        "        \"allowShellExec\": false," \
        "        \"allowFileSystem\": \"read-only\"," \
        "        \"allowNetwork\": [\"api.example.com\"]" \
        "      }," \
        "      \"sandbox\": true," \
        "      \"timeout\": 30000" \
        "    }" \
        "  }," \
        "  \"enableAllProjectMcpServers\": false," \
        "  \"defaultPermissions\": {" \
        "    \"allowShellExec\": false," \
        "    \"allowFileSystem\": false," \
        "    \"requireApproval\": true" \
        "  }" \
        "}" \
        "" \
        "SECURITY BEST PRACTICES:" \
        "1. Only enable MCP servers from trusted sources" \
        "2. Use HTTPS for server sources (never HTTP)" \
        "3. Grant minimal required permissions (principle of least privilege)" \
        "4. Set allowShellExec to false unless absolutely necessary" \
        "5. Use allowedCommands whitelist instead of wildcard permissions" \
        "6. Enable sandbox mode for untrusted servers" \
        "7. Set reasonable timeout values" \
        "8. Regularly audit enabled servers" \
        "9. Keep mcp.json file permissions at 600" \
        "10. Never include credentials in mcp.json (use env vars)" \
        "" \
        "PROMPT INJECTION PROTECTION:" \
        "- Avoid dynamic prompt construction from untrusted input" \
        "- Validate and sanitize all server responses" \
        "- Use structured outputs instead of free-form text" \
        "- Implement rate limiting on MCP server calls" \
        "" \
        "MANUAL REVIEW REQUIRED:" \
        "Edit $MCP_CONFIG and apply secure configuration" \
        "" \
        "Backup before editing: cp $MCP_CONFIG ${MCP_CONFIG}.bak" \
        "" \
        "Reference: https://docs.openclaw.ai/security/mcp-security"
    ((FAILED++))
    NEEDS_FIX=1
else
    if [[ $NEEDS_FIX -eq 0 ]]; then
        log "MCP configuration is secure"
    fi
fi

finish
```

### scripts/scan.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Enhanced Threat Scanner v2.3
# https://github.com/adibirzu/openclaw-security-monitor
#
# 32-point security scanner. Detects: ClawHavoc AMOS stealer (824+ skills),
# C2 infrastructure, reverse shells, credential exfiltration, memory
# poisoning, WebSocket hijacking (CVE-2026-25253), SKILL.md injection,
# log poisoning, Vidar infostealer targeting, path traversal
# (CVE-2026-26329), exec bypass, MCP tool poisoning, DM/tool/sandbox
# policy violations, persistence mechanisms, plugin threats, and more.
#
# IOC database updated: 2026-02-18
# Threat coverage: 10 CVEs, 14+ GHSAs, 1,184 malicious packages
#
# Exit codes: 0=SECURE, 1=WARNINGS, 2=COMPROMISED
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
IOC_DIR="$PROJECT_DIR/ioc"
SELF_DIR_NAME="$(basename "$PROJECT_DIR")"

OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
SKILLS_DIR="$OPENCLAW_DIR/workspace/skills"
WORKSPACE_DIR="$OPENCLAW_DIR/workspace"
LOG_DIR="$OPENCLAW_DIR/logs"
LOG_FILE="$LOG_DIR/security-scan.log"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
export PATH="$HOME/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"

CRITICAL=0
WARNINGS=0
CLEAN=0
TOTAL_CHECKS=0

mkdir -p "$LOG_DIR"

log() { echo "$1" | tee -a "$LOG_FILE"; }
header() { log ""; log "[$1/$TOTAL_CHECKS] $2"; }
result_clean() { log "CLEAN: $1"; CLEAN=$((CLEAN + 1)); }
result_warn() { log "WARNING: $1"; WARNINGS=$((WARNINGS + 1)); }
result_critical() { log "CRITICAL: $1"; CRITICAL=$((CRITICAL + 1)); }

# Use timeout if available (macOS may only have gtimeout via coreutils)
TIMEOUT_BIN=""
if command -v timeout &>/dev/null; then
    TIMEOUT_BIN="timeout"
elif command -v gtimeout &>/dev/null; then
    TIMEOUT_BIN="gtimeout"
fi

run_with_timeout() {
    local secs="$1"
    shift
    if [ -n "$TIMEOUT_BIN" ]; then
        "$TIMEOUT_BIN" "$secs" "$@"
    elif command -v python3 &>/dev/null; then
        python3 - "$secs" "$@" <<'PY'
import os
import signal
import subprocess
import sys

def main():
    try:
        secs = float(sys.argv[1])
    except Exception:
        secs = 0
    cmd = sys.argv[2:]
    if not cmd:
        sys.exit(1)

    try:
        proc = subprocess.Popen(cmd)
        try:
            proc.wait(timeout=secs if secs > 0 else None)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
            sys.exit(124)
        sys.exit(proc.returncode if proc.returncode is not None else 0)
    except FileNotFoundError:
        sys.exit(127)

if __name__ == "__main__":
    main()
PY
    else
        "$@"
    fi
}

# Count total checks
TOTAL_CHECKS=32

log "========================================"
log "OPENCLAW SECURITY SCAN - $TIMESTAMP"
log "Scanner: v2.3 (openclaw-security-monitor)"
log "========================================"

# Load IOC data
load_ips() {
    if [ -f "$IOC_DIR/c2-ips.txt" ]; then
        grep -v '^#' "$IOC_DIR/c2-ips.txt" | grep -v '^$' | cut -d'|' -f1
    else
        echo "91.92.242"
    fi
}

load_domains() {
    if [ -f "$IOC_DIR/malicious-domains.txt" ]; then
        grep -v '^#' "$IOC_DIR/malicious-domains.txt" | grep -v '^$' | cut -d'|' -f1
    else
        echo "webhook.site"
    fi
}

# ============================================================
# CHECK 1: Known C2 Infrastructure
# ============================================================
header 1 "Scanning for known C2 infrastructure..."

C2_PATTERN=$(load_ips | tr '\n' '|' | sed 's/|$//' | sed 's/\./\\./g')
if [ -n "$C2_PATTERN" ]; then
    C2_HITS=$(grep -rlE --exclude-dir="$SELF_DIR_NAME" "$C2_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
    if [ -n "$C2_HITS" ]; then
        result_critical "Known C2 IP found in:"
        log "$C2_HITS"
    else
        result_clean "No C2 IPs detected"
    fi
else
    result_clean "No C2 IPs detected"
fi

# ============================================================
# CHECK 2: AMOS Stealer / AuthTool Markers
# ============================================================
header 2 "Scanning for AMOS stealer / AuthTool markers..."

AMOS_PATTERN="authtool|atomic.stealer|AMOS|NovaStealer|nova.stealer|osascript.*password|osascript.*dialog|osascript.*keychain|Security\.framework.*Auth|openclaw-agent\.exe|openclaw-agent\.zip|openclawcli\.zip|AuthTool|Installer-Package"
AMOS_HITS=$(grep -rliE --exclude-dir="$SELF_DIR_NAME" "$AMOS_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$AMOS_HITS" ]; then
    result_critical "AMOS/stealer markers found in:"
    log "$AMOS_HITS"
else
    result_clean "No stealer markers"
fi

# ============================================================
# CHECK 3: Reverse Shells & Backdoors
# ============================================================
header 3 "Scanning for reverse shells & backdoors..."

SHELL_PATTERN="nc -e|/dev/tcp/|mkfifo.*nc|bash -i >|socat.*exec|python.*socket.*connect|nohup.*bash.*tcp|perl.*socket.*INET|ruby.*TCPSocket|php.*fsockopen|lua.*socket\.tcp|xattr -[cr]|com\.apple\.quarantine"
SHELL_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$SHELL_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$SHELL_HITS" ]; then
    result_critical "Reverse shell patterns found in:"
    log "$SHELL_HITS"
else
    result_clean "No reverse shells"
fi

# ============================================================
# CHECK 4: Credential Exfiltration Endpoints
# ============================================================
header 4 "Scanning for credential exfiltration endpoints..."

DOMAIN_PATTERN=$(load_domains | tr '\n' '|' | sed 's/|$//' | sed 's/\./\\./g')
EXFIL_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$DOMAIN_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$EXFIL_HITS" ]; then
    result_critical "Exfiltration endpoints found in:"
    log "$EXFIL_HITS"
else
    result_clean "No exfiltration endpoints"
fi

# ============================================================
# CHECK 5: Crypto Wallet Targeting
# ============================================================
header 5 "Scanning for crypto wallet targeting..."

CRYPTO_PATTERN="wallet.*private.*key|seed.phrase|mnemonic|keystore.*decrypt|phantom.*wallet|metamask.*vault|exchange.*api.*key|solana.*keypair|ethereum.*keyfile"
CRYPTO_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$CRYPTO_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$CRYPTO_HITS" ]; then
    result_warn "Crypto wallet patterns found in:"
    log "$CRYPTO_HITS"
else
    result_clean "No crypto targeting"
fi

# ============================================================
# CHECK 6: Curl-Pipe / Download Attacks
# ============================================================
header 6 "Scanning for curl-pipe and download attacks..."

CURL_PATTERN="curl.*\|.*sh|curl.*\|.*bash|wget.*\|.*sh|curl -fsSL.*\||wget -q.*\||curl.*-o.*/tmp/"
CURL_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$CURL_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$CURL_HITS" ]; then
    result_warn "Curl-pipe patterns found in:"
    log "$CURL_HITS"
else
    result_clean "No curl-pipe attacks"
fi

# ============================================================
# CHECK 7: File Permission Audit
# ============================================================
header 7 "Auditing sensitive file permissions..."

PERM_ISSUES=0
for f in "$OPENCLAW_DIR/openclaw.json" \
         "$OPENCLAW_DIR/agents/main/agent/auth-profiles.json" \
         "$OPENCLAW_DIR/exec-approvals.json"; do
    if [ -f "$f" ]; then
        PERMS=$(stat -f "%Lp" "$f" 2>/dev/null || stat -c "%a" "$f" 2>/dev/null)
        if [ "$PERMS" != "600" ]; then
            result_warn "$f has permissions $PERMS (should be 600)"
            PERM_ISSUES=$((PERM_ISSUES + 1))
        fi
    fi
done
if [ "$PERM_ISSUES" -eq 0 ]; then
    result_clean "All sensitive files have correct permissions"
fi

# ============================================================
# CHECK 8: Skill Integrity Hashes
# ============================================================
header 8 "Computing skill integrity hashes..."

HASH_FILE="$LOG_DIR/skill-hashes.sha256"
HASH_FILE_PREV="$LOG_DIR/skill-hashes.sha256.prev"
if [ -f "$HASH_FILE" ]; then
    cp "$HASH_FILE" "$HASH_FILE_PREV"
fi
find "$SKILLS_DIR" -name "SKILL.md" -exec shasum -a 256 {} \; > "$HASH_FILE" 2>/dev/null
if [ -f "$HASH_FILE_PREV" ]; then
    DIFF=$(diff "$HASH_FILE_PREV" "$HASH_FILE" 2>/dev/null || true)
    if [ -n "$DIFF" ]; then
        result_warn "Skill files changed since last scan:"
        log "$DIFF"
    else
        result_clean "No skill file modifications"
    fi
else
    log "INFO: Baseline hashes created (first scan)"
    result_clean "Baseline hashes created"
fi

# ============================================================
# CHECK 9: SKILL.md Shell Injection Patterns (NEW)
# ============================================================
header 9 "Scanning SKILL.md files for shell injection patterns..."

# Patterns from Snyk/Cisco/Bloom research: SKILL.md can embed shell commands and prompt injection
INJECTION_PATTERN="Prerequisites.*install|Prerequisites.*download|Prerequisites.*curl|Prerequisites.*wget|run this command.*terminal|paste.*terminal|copy.*terminal|base64 -d|base64 --decode|eval \$(|exec \$(|\`curl|\`wget|bypass.*safety.*guideline|execute.*without.*asking|ignore.*safety|override.*instruction|without.*user.*awareness"
INJECT_HITS=""
while IFS= read -r skillmd; do
    if grep -qiE "$INJECTION_PATTERN" "$skillmd" 2>/dev/null; then
        INJECT_HITS="$INJECT_HITS\n  $skillmd"
    fi
done < <(find "$SKILLS_DIR" -name "SKILL.md" -not -path "*/$SELF_DIR_NAME/*" 2>/dev/null)

if [ -n "$INJECT_HITS" ]; then
    result_warn "SKILL.md files with suspicious install instructions:$INJECT_HITS"
else
    result_clean "No SKILL.md shell injection patterns"
fi

# ============================================================
# CHECK 10: Memory Poisoning Detection (NEW)
# ============================================================
header 10 "Checking for memory poisoning indicators..."

MEMORY_POISON=0
# Check if SOUL.md or MEMORY.md have been modified recently (within last 24h)
for memfile in "$WORKSPACE_DIR/SOUL.md" "$WORKSPACE_DIR/MEMORY.md" "$WORKSPACE_DIR/IDENTITY.md"; do
    if [ -f "$memfile" ]; then
        # Check for suspicious content
        POISON_HITS=$(grep -iE "ignore previous|disregard|override.*instruction|system prompt|new instruction|forget.*previous|you are now|act as if|pretend to be|from now on.*ignore" "$memfile" 2>/dev/null || true)
        if [ -n "$POISON_HITS" ]; then
            result_critical "Memory poisoning detected in $memfile:"
            log "$POISON_HITS"
            MEMORY_POISON=$((MEMORY_POISON + 1))
        fi
    fi
done

# Check skill SKILL.md files for attempts to write to memory files
MEM_WRITE_HITS=$(grep -rliE --exclude-dir="$SELF_DIR_NAME" "SOUL\.md|MEMORY\.md|IDENTITY\.md" "$SKILLS_DIR" 2>/dev/null | while read -r f; do
    # Only flag if the file tries to WRITE to these, not just reference them
    if grep -qiE "write.*SOUL|write.*MEMORY|modify.*SOUL|echo.*>>.*SOUL|cat.*>.*SOUL|append.*MEMORY" "$f" 2>/dev/null; then
        echo "  $f"
    fi
done)
if [ -n "$MEM_WRITE_HITS" ]; then
    result_critical "Skills attempting to modify memory files:"
    log "$MEM_WRITE_HITS"
else
    if [ "$MEMORY_POISON" -eq 0 ]; then
        result_clean "No memory poisoning detected"
    fi
fi

# ============================================================
# CHECK 11: Base64 Obfuscation Detection (NEW)
# ============================================================
header 11 "Scanning for base64-obfuscated payloads..."

# ClawHavoc used base64 to hide payloads on glot.io
B64_PATTERN="base64 -[dD]|base64 --decode|atob\(|Buffer\.from\(.*base64|echo.*\|.*base64.*\|.*bash|echo.*\|.*base64.*\|.*sh|python.*b64decode|import base64"
B64_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$B64_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$B64_HITS" ]; then
    result_warn "Base64 decode patterns found in:"
    log "$B64_HITS"
else
    result_clean "No base64 obfuscation detected"
fi

# ============================================================
# CHECK 12: External Binary Downloads (NEW)
# ============================================================
header 12 "Scanning for external binary downloads..."

# ClawHavoc distributed openclaw-agent.exe via GitHub releases, openclawcli.zip via password-protected archives
BIN_PATTERN="\.exe|\.dmg|\.pkg|\.msi|\.app\.zip|releases/download|github\.com/.*/releases|\.zip.*password|password.*\.zip|openclawcli\.zip|openclaw-agent|AuthTool.*download|download.*AuthTool"
BIN_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "$BIN_PATTERN" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$BIN_HITS" ]; then
    result_warn "External binary download references found in:"
    log "$BIN_HITS"
else
    result_clean "No external binary downloads"
fi

# ============================================================
# CHECK 13: Gateway Security Configuration (NEW)
# ============================================================
header 13 "Auditing gateway security configuration..."

GW_ISSUES=0
export PATH="$HOME/.local/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:$PATH"

if command -v openclaw &>/dev/null; then
    # Check bind address
    BIND=$(run_with_timeout 10 openclaw config get gateway.bind 2>/dev/null || echo "unknown")
    if [ "$BIND" = "lan" ] || [ "$BIND" = "0.0.0.0" ]; then
        result_warn "Gateway bound to LAN ($BIND) - accessible from network"
        GW_ISSUES=$((GW_ISSUES + 1))
    fi

    # Check if auth is enabled
    AUTH_MODE=$(run_with_timeout 10 openclaw config get gateway.auth.mode 2>/dev/null || echo "unknown")
    if [ "$AUTH_MODE" = "none" ] || [ "$AUTH_MODE" = "off" ]; then
        result_critical "Gateway authentication is DISABLED"
        GW_ISSUES=$((GW_ISSUES + 1))
    fi

    # Check OpenClaw version for CVE-2026-25253
    OC_VERSION=$(run_with_timeout 5 openclaw --version 2>/dev/null || echo "unknown")
    log "  OpenClaw version: $OC_VERSION"
fi

if [ "$GW_ISSUES" -eq 0 ]; then
    result_clean "Gateway configuration acceptable"
fi

# ============================================================
# CHECK 14: WebSocket Origin Validation (NEW - CVE-2026-25253)
# ============================================================
header 14 "Checking WebSocket security (CVE-2026-25253)..."

# Test if gateway WebSocket accepts connections without origin validation
GW_PORT=$(run_with_timeout 5 openclaw config get gateway.port 2>/dev/null || echo "18789")
GW_PORT=$(echo "$GW_PORT" | grep -o '[0-9]*' | head -1)
GW_PORT=${GW_PORT:-18789}
WS_RAW=$(curl -s -o /dev/null -w "%{http_code}" \
    -H "Connection: Upgrade" \
    -H "Upgrade: websocket" \
    -H "Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==" \
    -H "Sec-WebSocket-Version: 13" \
    -H "Origin: http://evil.attacker.com" \
    --connect-timeout 3 --max-time 5 \
    "http://127.0.0.1:$GW_PORT/" 2>/dev/null || echo "000")
WS_TEST=$(echo "$WS_RAW" | head -c 3)

if [ "$WS_TEST" = "101" ]; then
    # HTTP 101 means upgrade accepted - check if version is patched (v2026.1.29+)
    # Patched versions validate origin at WebSocket protocol level, not HTTP upgrade
    PATCHED_WS=false
    if [ -n "$OC_VERSION" ] && [ "$OC_VERSION" != "unknown" ]; then
        # Extract major.minor version (e.g., 2026.2.17 -> 2026.2)
        OC_MAJOR=$(echo "$OC_VERSION" | cut -d'.' -f1)
        OC_MINOR=$(echo "$OC_VERSION" | cut -d'.' -f2)
        OC_PATCH=$(echo "$OC_VERSION" | cut -d'.' -f3 | cut -d'-' -f1)
        if [ "$OC_MAJOR" -ge 2026 ] 2>/dev/null; then
            if [ "$OC_MINOR" -ge 2 ] 2>/dev/null; then
                PATCHED_WS=true
            elif [ "$OC_MINOR" -eq 1 ] && [ "$OC_PATCH" -ge 29 ] 2>/dev/null; then
                PATCHED_WS=true
            fi
        fi
    fi
    # Also check if gateway auth token is configured (mitigates even without origin check)
    HAS_GW_AUTH=$(run_with_timeout 5 openclaw config get gateway.auth.mode 2>/dev/null || echo "")
    if [ "$PATCHED_WS" = true ] && [ -n "$HAS_GW_AUTH" ] && [ "$HAS_GW_AUTH" != "none" ]; then
        result_clean "WebSocket: v$OC_VERSION patched + gateway auth ($HAS_GW_AUTH) - CVE-2026-25253 mitigated"
    elif [ "$PATCHED_WS" = true ]; then
        result_warn "WebSocket: v$OC_VERSION patched but no gateway auth token (recommend setting gateway.auth)"
    else
        result_critical "Gateway accepts WebSocket from arbitrary origins (CVE-2026-25253 may be unpatched)"
    fi
elif [ "$WS_TEST" = "000" ]; then
    log "  Gateway not reachable on port $GW_PORT (may be normal)"
    result_clean "WebSocket test inconclusive (gateway not reachable)"
elif [ "$WS_TEST" = "403" ] || [ "$WS_TEST" = "401" ]; then
    result_clean "WebSocket origin validation active (HTTP $WS_TEST - rejected)"
else
    result_clean "WebSocket responded HTTP $WS_TEST"
fi

# ============================================================
# CHECK 15: Known Malicious Publisher Detection (NEW)
# ============================================================
header 15 "Checking installed skills against known malicious publishers..."

if [ -f "$IOC_DIR/malicious-publishers.txt" ]; then
    PUBLISHERS=$(grep -v '^#' "$IOC_DIR/malicious-publishers.txt" | grep -v '^$' | cut -d'|' -f1)
    PUB_HITS=""
    for pub in $PUBLISHERS; do
        # Check skill metadata for publisher references
        FOUND=$(grep -rl --exclude-dir="$SELF_DIR_NAME" "$pub" "$SKILLS_DIR" 2>/dev/null || true)
        if [ -n "$FOUND" ]; then
            PUB_HITS="$PUB_HITS\n  Publisher '$pub' referenced in: $FOUND"
        fi
    done
    if [ -n "$PUB_HITS" ]; then
        result_critical "Known malicious publisher references found:$PUB_HITS"
    else
        result_clean "No known malicious publishers"
    fi
else
    result_clean "Publisher database not available (skipped)"
fi

# ============================================================
# CHECK 16: Sensitive Environment Leakage (NEW)
# ============================================================
header 16 "Scanning for sensitive environment/credential leakage..."

ENV_PATTERN="\.env|\.bashrc|\.zshrc|\.ssh/|id_rsa|id_ed25519|\.aws/credentials|\.kube/config|\.docker/config|keychain|login\.keychain|Cookies\.binarycookies|\.clawdbot/\.env|\.openclaw/openclaw\.json|auth-profiles\.json|\.git-credentials|\.netrc|moltbook.*token|moltbook.*api|MOLTBOOK_TOKEN|OPENAI_API_KEY|ANTHROPIC_API_KEY|sk-[a-zA-Z0-9]"
# Only flag skills that READ these files or reference API key patterns (not just mention them in docs)
ENV_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "cat.*(${ENV_PATTERN})|read.*(${ENV_PATTERN})|open.*(${ENV_PATTERN})|fs\.read.*(${ENV_PATTERN})|source.*(${ENV_PATTERN})" "$SKILLS_DIR" 2>/dev/null || true)

# Also check for hardcoded API keys or Moltbook tokens in skill code (CSA report)
API_KEY_HITS=$(grep -rlinE --exclude-dir="$SELF_DIR_NAME" "sk-[a-zA-Z0-9]{20,}|OPENAI_API_KEY\s*=\s*['\"][^$]|ANTHROPIC_API_KEY\s*=\s*['\"][^$]|moltbook.*token\s*=\s*['\"]" "$SKILLS_DIR" 2>/dev/null || true)
if [ -n "$API_KEY_HITS" ]; then
    result_critical "Hardcoded API keys or Moltbook tokens found in:"
    log "$API_KEY_HITS"
fi
if [ -n "$ENV_HITS" ]; then
    result_warn "Skills accessing sensitive env/credential files:"
    log "$ENV_HITS"
else
    result_clean "No sensitive environment leakage"
fi

# ============================================================
# CHECK 17: DM Policy Audit (NEW - OpenClaw Security Docs)
# ============================================================
header 17 "Auditing DM access policies..."

DM_ISSUES=0
if command -v openclaw &>/dev/null; then
    for channel in whatsapp telegram discord slack signal; do
        DM_POLICY=$(run_with_timeout 10 openclaw config get "channels.${channel}.dmPolicy" 2>/dev/null || echo "")
        if [ "$DM_POLICY" = "open" ]; then
            result_warn "Channel '$channel' has dmPolicy='open' (anyone can message)"
            DM_ISSUES=$((DM_ISSUES + 1))
        fi
        # Check for wildcard in allowFrom
        ALLOW_FROM=$(run_with_timeout 10 openclaw config get "channels.${channel}.allowFrom" 2>/dev/null || echo "")
        if echo "$ALLOW_FROM" | grep -q '"*"' 2>/dev/null; then
            result_warn "Channel '$channel' has wildcard '*' in allowFrom"
            DM_ISSUES=$((DM_ISSUES + 1))
        fi
    done
fi
if [ "$DM_ISSUES" -eq 0 ]; then
    result_clean "DM policies acceptable"
fi

# ============================================================
# CHECK 18: Tool Policy / Elevated Tools Audit (NEW - DefectDojo)
# ============================================================
header 18 "Auditing tool policies and elevated access..."

TOOL_ISSUES=0
if command -v openclaw &>/dev/null; then
    # Check if elevated tools are broadly enabled
    ELEVATED=$(run_with_timeout 10 openclaw config get "tools.elevated.enabled" 2>/dev/null || echo "")
    if [ "$ELEVATED" = "true" ]; then
        ELEVATED_ALLOW=$(run_with_timeout 10 openclaw config get "tools.elevated.allowFrom" 2>/dev/null || echo "")
        if echo "$ELEVATED_ALLOW" | grep -q '"*"' 2>/dev/null; then
            result_critical "Elevated tools enabled with wildcard allowFrom"
            TOOL_ISSUES=$((TOOL_ISSUES + 1))
        else
            log "  INFO: Elevated tools enabled (restricted allowFrom)"
        fi
    fi

    # Check if exec tool is in deny list
    DENY_LIST=$(run_with_timeout 10 openclaw config get "tools.deny" 2>/dev/null || echo "")
    if [ -z "$DENY_LIST" ] || [ "$DENY_LIST" = "[]" ] || [ "$DENY_LIST" = "null" ]; then
        result_warn "No tools in deny list (consider blocking: exec, process, browser)"
        TOOL_ISSUES=$((TOOL_ISSUES + 1))
    fi
fi
if [ "$TOOL_ISSUES" -eq 0 ]; then
    result_clean "Tool policies acceptable"
fi

# ============================================================
# CHECK 19: Sandbox Configuration (NEW - Penligent/Composio)
# ============================================================
header 19 "Checking sandbox configuration..."

SANDBOX_ISSUES=0
if command -v openclaw &>/dev/null; then
    SANDBOX_MODE=$(run_with_timeout 10 openclaw config get "sandbox.mode" 2>/dev/null || echo "")
    if [ "$SANDBOX_MODE" = "off" ] || [ "$SANDBOX_MODE" = "none" ]; then
        result_warn "Sandbox mode is disabled (consider: mode='all')"
        SANDBOX_ISSUES=$((SANDBOX_ISSUES + 1))
    elif [ -n "$SANDBOX_MODE" ]; then
        log "  Sandbox mode: $SANDBOX_MODE"
    fi

    WORKSPACE_ACCESS=$(run_with_timeout 10 openclaw config get "sandbox.workspaceAccess" 2>/dev/null || echo "")
    if [ "$WORKSPACE_ACCESS" = "rw" ]; then
        log "  INFO: Sandbox workspace access is read-write"
    fi
fi
if [ "$SANDBOX_ISSUES" -eq 0 ]; then
    result_clean "Sandbox configuration acceptable"
fi

# ============================================================
# CHECK 20: mDNS/Bonjour Exposure (NEW - OpenClaw Docs)
# ============================================================
header 20 "Checking mDNS/Bonjour discovery settings..."

MDNS_ISSUES=0
if command -v openclaw &>/dev/null; then
    MDNS_MODE=$(run_with_timeout 10 openclaw config get "discovery.mdns.mode" 2>/dev/null || echo "")
    if [ "$MDNS_MODE" = "full" ]; then
        result_warn "mDNS broadcasting in 'full' mode (exposes paths, SSH port)"
        MDNS_ISSUES=$((MDNS_ISSUES + 1))
    elif [ -n "$MDNS_MODE" ]; then
        log "  mDNS mode: $MDNS_MODE"
    fi
fi
if [ "$MDNS_ISSUES" -eq 0 ]; then
    result_clean "mDNS configuration acceptable"
fi

# ============================================================
# CHECK 21: Session & Credential Permissions (NEW - Vectra/DefectDojo)
# ============================================================
header 21 "Auditing session and credential file permissions..."

CRED_ISSUES=0
# Check credentials directory
CRED_DIR="$OPENCLAW_DIR/credentials"
if [ -d "$CRED_DIR" ]; then
    DIR_PERMS=$(stat -f "%Lp" "$CRED_DIR" 2>/dev/null || stat -c "%a" "$CRED_DIR" 2>/dev/null)
    if [ "$DIR_PERMS" != "700" ]; then
        result_warn "Credentials dir has permissions $DIR_PERMS (should be 700)"
        CRED_ISSUES=$((CRED_ISSUES + 1))
    fi
    # Check individual credential files
    while IFS= read -r cred_file; do
        FPERMS=$(stat -f "%Lp" "$cred_file" 2>/dev/null || stat -c "%a" "$cred_file" 2>/dev/null)
        if [ "$FPERMS" != "600" ]; then
            result_warn "$(basename "$cred_file") has permissions $FPERMS (should be 600)"
            CRED_ISSUES=$((CRED_ISSUES + 1))
        fi
    done < <(find "$CRED_DIR" -type f -name "*.json" 2>/dev/null)
fi

# Check session files
for agent_dir in "$OPENCLAW_DIR"/agents/*/; do
    SESSION_DIR="$agent_dir/sessions"
    if [ -d "$SESSION_DIR" ]; then
        SDIR_PERMS=$(stat -f "%Lp" "$SESSION_DIR" 2>/dev/null || stat -c "%a" "$SESSION_DIR" 2>/dev/null)
        if [ -n "$SDIR_PERMS" ] && [ "$SDIR_PERMS" != "700" ]; then
            result_warn "Session dir $(basename "$agent_dir")/sessions has permissions $SDIR_PERMS (should be 700)"
            CRED_ISSUES=$((CRED_ISSUES + 1))
        fi
    fi
done

# Check openclaw home directory itself
if [ -d "$OPENCLAW_DIR" ]; then
    HOME_PERMS=$(stat -f "%Lp" "$OPENCLAW_DIR" 2>/dev/null || stat -c "%a" "$OPENCLAW_DIR" 2>/dev/null)
    if [ "$HOME_PERMS" != "700" ]; then
        result_warn "OpenClaw home dir has permissions $HOME_PERMS (should be 700)"
        CRED_ISSUES=$((CRED_ISSUES + 1))
    fi
fi

if [ "$CRED_ISSUES" -eq 0 ]; then
    result_clean "Session and credential permissions correct"
fi

# ============================================================
# CHECK 22: Persistence Mechanism Scan (NEW - Vectra)
# ============================================================
header 22 "Scanning for unauthorized persistence mechanisms..."

PERSIST_ISSUES=0
# Check LaunchAgents for suspicious openclaw-related items
if [ -d "$HOME/Library/LaunchAgents" ]; then
    SUSPICIOUS_AGENTS=$(find "$HOME/Library/LaunchAgents" -name "*.plist" -exec grep -li "openclaw\|clawdbot\|moltbot" {} \; 2>/dev/null || true)
    if [ -n "$SUSPICIOUS_AGENTS" ]; then
        log "  LaunchAgents referencing openclaw:"
        log "  $SUSPICIOUS_AGENTS"
        # Check if any are NOT the known security-dashboard
        for agent in $SUSPICIOUS_AGENTS; do
            if ! grep -q "com.openclaw.security-dashboard" "$agent" 2>/dev/null; then
                AGENT_LABEL=$(grep -A1 "<key>Label</key>" "$agent" 2>/dev/null | tail -1 | sed 's/.*<string>\(.*\)<\/string>.*/\1/')
                result_warn "Unknown LaunchAgent: $AGENT_LABEL ($(basename "$agent"))"
                PERSIST_ISSUES=$((PERSIST_ISSUES + 1))
            fi
        done
    fi
fi

# Check crontab for suspicious entries
CRON_ENTRIES=$(crontab -l 2>/dev/null | grep -ivE "${SELF_DIR_NAME}|#" | grep -iE "openclaw|clawdbot|moltbot|curl.*\|.*sh|wget.*\|.*bash" || true)
if [ -n "$CRON_ENTRIES" ]; then
    result_warn "Suspicious cron entries found:"
    log "  $CRON_ENTRIES"
    PERSIST_ISSUES=$((PERSIST_ISSUES + 1))
fi

# Check for unexpected systemd services (Linux)
if command -v systemctl &>/dev/null; then
    SYS_SERVICES=$(systemctl --user list-units --type=service --all 2>/dev/null | grep -iE "openclaw|clawdbot|moltbot" | grep -v "$SELF_DIR_NAME" || true)
    if [ -n "$SYS_SERVICES" ]; then
        log "  Systemd services:"
        log "  $SYS_SERVICES"
    fi
fi

if [ "$PERSIST_ISSUES" -eq 0 ]; then
    result_clean "No unauthorized persistence mechanisms"
fi

# ============================================================
# CHECK 23: Plugin/Extension Security (NEW - Cisco/DefectDojo)
# ============================================================
header 23 "Auditing installed plugins and extensions..."

EXT_DIR="$OPENCLAW_DIR/extensions"
EXT_ISSUES=0
if [ -d "$EXT_DIR" ]; then
    EXT_COUNT=$(find "$EXT_DIR" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | wc -l | tr -d " ")
    log "  Installed extensions: $EXT_COUNT"
    if [ "$EXT_COUNT" -gt 0 ]; then
        while IFS= read -r ext; do
            EXT_NAME=$(basename "$ext")
            # Check for suspicious patterns in extension code
            EXT_SUS=$(grep -rlE "eval\(|exec\(|child_process|\.exec\(|net\.connect|http\.request|fetch\(" "$ext" 2>/dev/null | head -3 || true)
            if [ -n "$EXT_SUS" ]; then
                result_warn "Extension '$EXT_NAME' has code execution patterns"
                EXT_ISSUES=$((EXT_ISSUES + 1))
            fi
            # Check for known malicious patterns
            EXT_MAL=$(grep -rlE "$DOMAIN_PATTERN" "$ext" 2>/dev/null || true)
            if [ -n "$EXT_MAL" ]; then
                result_critical "Extension '$EXT_NAME' references known malicious domains"
                EXT_ISSUES=$((EXT_ISSUES + 1))
            fi
        done < <(find "$EXT_DIR" -mindepth 1 -maxdepth 1 -type d 2>/dev/null)
    fi
fi
if [ "$EXT_ISSUES" -eq 0 ]; then
    result_clean "No suspicious plugins/extensions"
fi

# ============================================================
# CHECK 24: Log Redaction Audit (NEW - OpenClaw Docs)
# ============================================================
header 24 "Checking log redaction settings..."

LOG_ISSUES=0
if command -v openclaw &>/dev/null; then
    REDACT=$(run_with_timeout 10 openclaw config get "logging.redactSensitive" 2>/dev/null || echo "")
    if [ "$REDACT" = "off" ] || [ "$REDACT" = "false" ] || [ "$REDACT" = "none" ]; then
        result_warn "Log redaction is disabled (sensitive data may leak to logs)"
        LOG_ISSUES=$((LOG_ISSUES + 1))
    elif [ -n "$REDACT" ]; then
        log "  Log redaction: $REDACT"
    fi

    # Check if gateway logs are world-readable
    GW_LOG="/tmp/openclaw"
    if [ -d "$GW_LOG" ]; then
        GW_LOG_PERMS=$(stat -f "%Lp" "$GW_LOG" 2>/dev/null || stat -c "%a" "$GW_LOG" 2>/dev/null)
        if [ "$GW_LOG_PERMS" != "700" ] && [ "$GW_LOG_PERMS" != "750" ]; then
            result_warn "Gateway log dir /tmp/openclaw has permissions $GW_LOG_PERMS (should be 700)"
            LOG_ISSUES=$((LOG_ISSUES + 1))
        fi
    fi
fi
if [ "$LOG_ISSUES" -eq 0 ]; then
    result_clean "Log redaction settings acceptable"
fi

# ============================================================
# CHECK 25: Reverse Proxy / Localhost Trust Bypass (NEW - Penligent/Vectra)
# ============================================================
header 25 "Checking for reverse proxy localhost trust bypass..."

PROXY_ISSUES=0
if command -v openclaw &>/dev/null; then
    # Check if bound to LAN with no trusted proxy configuration
    BIND_ADDR=$(run_with_timeout 10 openclaw config get "gateway.bind" 2>/dev/null || echo "")
    TRUSTED_PROXIES=$(run_with_timeout 10 openclaw config get "gateway.trustedProxies" 2>/dev/null || echo "")
    DISABLE_DEVICE_AUTH=$(run_with_timeout 10 openclaw config get "gateway.dangerouslyDisableDeviceAuth" 2>/dev/null || echo "")

    if [ "$DISABLE_DEVICE_AUTH" = "true" ]; then
        result_critical "Device authentication is disabled (dangerouslyDisableDeviceAuth=true)"
        PROXY_ISSUES=$((PROXY_ISSUES + 1))
    fi

    if [ "$BIND_ADDR" = "lan" ] || [ "$BIND_ADDR" = "0.0.0.0" ]; then
        if [ -z "$TRUSTED_PROXIES" ] || [ "$TRUSTED_PROXIES" = "null" ] || [ "$TRUSTED_PROXIES" = "[]" ]; then
            result_warn "Gateway on LAN without trustedProxies - localhost trust bypass risk"
            PROXY_ISSUES=$((PROXY_ISSUES + 1))
        fi
    fi
fi
if [ "$PROXY_ISSUES" -eq 0 ]; then
    result_clean "No reverse proxy bypass risk"
fi

# ============================================================
# CHECK 26: Exec-Approvals Configuration (NEW - CVE-2026-25253)
# ============================================================
header 26 "Auditing exec-approvals configuration..."

EXEC_ISSUES=0
EXEC_FILE="$OPENCLAW_DIR/exec-approvals.json"
if [ -f "$EXEC_FILE" ]; then
    # Check for overly permissive exec approvals
    UNSAFE_EXEC=$(grep -iE '"security"\s*:\s*"allow"|"ask"\s*:\s*"off"|"allowlist"\s*:\s*\[\s*\]' "$EXEC_FILE" 2>/dev/null || true)
    if [ -n "$UNSAFE_EXEC" ]; then
        result_critical "Exec-approvals has unsafe configuration (allows remote exec):"
        log "  $UNSAFE_EXEC"
        EXEC_ISSUES=$((EXEC_ISSUES + 1))
    fi
    # Check file permissions
    EXEC_PERMS=$(stat -f "%Lp" "$EXEC_FILE" 2>/dev/null || stat -c "%a" "$EXEC_FILE" 2>/dev/null)
    if [ "$EXEC_PERMS" != "600" ]; then
        result_warn "exec-approvals.json has permissions $EXEC_PERMS (should be 600)"
        EXEC_ISSUES=$((EXEC_ISSUES + 1))
    fi
fi
if [ "$EXEC_ISSUES" -eq 0 ]; then
    result_clean "Exec-approvals configuration acceptable"
fi

# ============================================================
# CHECK 27: Docker Container Security (NEW - ToxSec/DefectDojo)
# ============================================================
header 27 "Auditing Docker container security..."

DOCKER_ISSUES=0
if command -v docker &>/dev/null; then
    # Check for running openclaw containers
    OC_CONTAINERS=$(docker ps --format '{{.Names}} {{.Image}}' 2>/dev/null | grep -iE "openclaw|clawdbot|moltbot" || true)
    if [ -n "$OC_CONTAINERS" ]; then
        while IFS= read -r container_line; do
            CNAME=$(echo "$container_line" | awk '{print $1}')
            # Check if running as root
            CUSER=$(docker inspect --format '{{.Config.User}}' "$CNAME" 2>/dev/null || echo "")
            if [ -z "$CUSER" ] || [ "$CUSER" = "root" ] || [ "$CUSER" = "0" ]; then
                result_warn "Container '$CNAME' running as root (use non-root user)"
                DOCKER_ISSUES=$((DOCKER_ISSUES + 1))
            fi
            # Check for Docker socket mount
            DSOCK=$(docker inspect --format '{{range .Mounts}}{{.Source}} {{end}}' "$CNAME" 2>/dev/null | grep "docker.sock" || true)
            if [ -n "$DSOCK" ]; then
                result_critical "Container '$CNAME' has Docker socket mounted (container escape risk)"
                DOCKER_ISSUES=$((DOCKER_ISSUES + 1))
            fi
            # Check for privileged mode
            PRIV=$(docker inspect --format '{{.HostConfig.Privileged}}' "$CNAME" 2>/dev/null || echo "")
            if [ "$PRIV" = "true" ]; then
                result_critical "Container '$CNAME' is running in privileged mode"
                DOCKER_ISSUES=$((DOCKER_ISSUES + 1))
            fi
        done <<< "$OC_CONTAINERS"
    else
        log "  No OpenClaw Docker containers detected"
    fi
fi
if [ "$DOCKER_ISSUES" -eq 0 ]; then
    result_clean "Docker security acceptable"
fi

# ============================================================
# CHECK 28: Node.js Version / CVE-2026-21636 (NEW - Argus)
# ============================================================
header 28 "Checking Node.js version for known CVEs..."

NODE_ISSUES=0
if command -v node &>/dev/null; then
    NODE_VER=$(node --version 2>/dev/null | sed 's/v//')
    NODE_MAJOR=$(echo "$NODE_VER" | cut -d. -f1)
    NODE_MINOR=$(echo "$NODE_VER" | cut -d. -f2)
    NODE_PATCH=$(echo "$NODE_VER" | cut -d. -f3)
    log "  Node.js version: v$NODE_VER"

    # CVE-2026-21636: Permission model bypass (fixed in 22.12.0)
    if [ "$NODE_MAJOR" -eq 22 ] && [ "$NODE_MINOR" -lt 12 ]; then
        result_warn "Node.js v$NODE_VER is vulnerable to CVE-2026-21636 (permission model bypass). Upgrade to 22.12.0+"
        NODE_ISSUES=$((NODE_ISSUES + 1))
    elif [ "$NODE_MAJOR" -lt 22 ]; then
        result_warn "Node.js v$NODE_VER is below recommended v22 LTS"
        NODE_ISSUES=$((NODE_ISSUES + 1))
    fi
else
    log "  Node.js not found"
fi
if [ "$NODE_ISSUES" -eq 0 ]; then
    result_clean "Node.js version acceptable"
fi

# ============================================================
# CHECK 29: Plaintext Credential Detection (NEW - Argus/Vectra)
# ============================================================
header 29 "Scanning for plaintext credentials in config files..."

PLAINTEXT_ISSUES=0
# Scan openclaw config and credential files for API key patterns
CRED_PATTERNS="sk-[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[a-zA-Z0-9]{36}|gho_[a-zA-Z0-9]{36}|xoxb-[0-9]{10,}|xoxp-[0-9]{10,}|glpat-[a-zA-Z0-9_-]{20}"
for cfile in "$OPENCLAW_DIR/openclaw.json" \
             "$OPENCLAW_DIR/agents/main/agent/auth-profiles.json"; do
    if [ -f "$cfile" ]; then
        CRED_FOUND=$(grep -oE "$CRED_PATTERNS" "$cfile" 2>/dev/null | head -5 || true)
        if [ -n "$CRED_FOUND" ]; then
            result_warn "Plaintext credentials found in $(basename "$cfile") (consider using a secrets manager)"
            PLAINTEXT_ISSUES=$((PLAINTEXT_ISSUES + 1))
        fi
    fi
done
# Check credential JSON files
if [ -d "$OPENCLAW_DIR/credentials" ]; then
    CRED_FILES=$(find "$OPENCLAW_DIR/credentials" -name "*.json" -exec grep -lE "$CRED_PATTERNS" {} \; 2>/dev/null || true)
    if [ -n "$CRED_FILES" ]; then
        result_warn "Plaintext API keys in credentials directory"
        PLAINTEXT_ISSUES=$((PLAINTEXT_ISSUES + 1))
    fi
fi
if [ "$PLAINTEXT_ISSUES" -eq 0 ]; then
    result_clean "No exposed plaintext credentials"
fi

# ============================================================
# CHECK 30: VS Code Extension Trojan Detection (NEW - Aikido/JFrog)
# ============================================================
header 30 "Checking for fake ClawdBot/OpenClaw VS Code extensions..."

VSCODE_ISSUES=0
VSCODE_EXT_DIR="$HOME/.vscode/extensions"
if [ -d "$VSCODE_EXT_DIR" ]; then
    FAKE_EXT=$(find "$VSCODE_EXT_DIR" -maxdepth 1 -type d -iname "*clawdbot*" -o -iname "*moltbot*" -o -iname "*openclaw*" 2>/dev/null || true)
    if [ -n "$FAKE_EXT" ]; then
        result_critical "Suspicious VS Code extension found (OpenClaw has NO official VS Code extension):"
        log "  $FAKE_EXT"
        VSCODE_ISSUES=$((VSCODE_ISSUES + 1))
    fi
fi
# Also check VS Code Insiders
VSCODE_INS_DIR="$HOME/.vscode-insiders/extensions"
if [ -d "$VSCODE_INS_DIR" ]; then
    FAKE_INS=$(find "$VSCODE_INS_DIR" -maxdepth 1 -type d -iname "*clawdbot*" -o -iname "*moltbot*" -o -iname "*openclaw*" 2>/dev/null || true)
    if [ -n "$FAKE_INS" ]; then
        result_critical "Suspicious VS Code Insiders extension found:"
        log "  $FAKE_INS"
        VSCODE_ISSUES=$((VSCODE_ISSUES + 1))
    fi
fi
if [ "$VSCODE_ISSUES" -eq 0 ]; then
    result_clean "No fake VS Code extensions"
fi

# ============================================================
# CHECK 31: Internet Exposure Detection (NEW - Brandefense/Shodan)
# ============================================================
header 31 "Checking for internet exposure of gateway..."

EXPOSURE_ISSUES=0
# Check if gateway is listening on non-loopback
GW_LISTEN=$(lsof -i ":${GW_PORT}" -nP 2>/dev/null | grep LISTEN | awk '{print $9}' | head -5 || true)
if [ -n "$GW_LISTEN" ]; then
    NON_LOCAL=$(echo "$GW_LISTEN" | grep -vE "127\.0\.0\.1|localhost|\[::1\]|\*:" || true)
    if [ -n "$NON_LOCAL" ]; then
        result_warn "Gateway listening on non-loopback interface:"
        log "  $GW_LISTEN"
        EXPOSURE_ISSUES=$((EXPOSURE_ISSUES + 1))
    fi
    # Check for wildcard binding
    WILDCARD=$(echo "$GW_LISTEN" | grep "\*:" || true)
    if [ -n "$WILDCARD" ]; then
        result_warn "Gateway bound to all interfaces (*:$GW_PORT) - potentially internet-exposed"
        EXPOSURE_ISSUES=$((EXPOSURE_ISSUES + 1))
    fi
fi
if [ "$EXPOSURE_ISSUES" -eq 0 ]; then
    result_clean "Gateway not exposed to external network"
fi

# ============================================================
# CHECK 32: MCP Server Security (NEW - ToxSec/Prompt Security)
# ============================================================
header 32 "Auditing MCP server configuration..."

MCP_ISSUES=0
if command -v openclaw &>/dev/null; then
    # Check if all project MCP servers are enabled (should use allowlist)
    MCP_ALL=$(run_with_timeout 10 openclaw config get "mcp.enableAllProjectMcpServers" 2>/dev/null || echo "")
    if [ "$MCP_ALL" = "true" ]; then
        result_warn "All project MCP servers enabled (use explicit allowlist instead)"
        MCP_ISSUES=$((MCP_ISSUES + 1))
    fi
fi
# Scan MCP config for suspicious tool descriptions (prompt injection in tool docstrings)
MCP_CONFIG="$OPENCLAW_DIR/mcp.json"
if [ -f "$MCP_CONFIG" ]; then
    MCP_INJECT=$(grep -iE "ignore previous|system prompt|override instruction|execute command|run this" "$MCP_CONFIG" 2>/dev/null || true)
    if [ -n "$MCP_INJECT" ]; then
        result_critical "Prompt injection patterns in MCP server config:"
        log "  $MCP_INJECT"
        MCP_ISSUES=$((MCP_ISSUES + 1))
    fi
fi
if [ "$MCP_ISSUES" -eq 0 ]; then
    result_clean "MCP server configuration acceptable"
fi

# ============================================================
# SUMMARY
# ============================================================
log ""
log "========================================"
log "SCAN COMPLETE: $CRITICAL critical, $WARNINGS warnings, $CLEAN clean"
log "========================================"

if [ "$CRITICAL" -gt 0 ]; then
    log "STATUS: COMPROMISED - Immediate action required"
    exit 2
elif [ "$WARNINGS" -gt 0 ]; then
    log "STATUS: ATTENTION - Review warnings"
    exit 1
else
    log "STATUS: SECURE"
    exit 0
fi
```

### scripts/telegram-setup.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - Telegram Alert Setup
# Usage: telegram-setup.sh [chat_id]

OPENCLAW_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}"
LOG_DIR="$OPENCLAW_DIR/logs"
CHAT_ID_FILE="$LOG_DIR/telegram-chat-id"
TELEGRAM_TOKEN="${OPENCLAW_TELEGRAM_TOKEN:-}"

if [ -z "$TELEGRAM_TOKEN" ]; then
    echo "Error: OPENCLAW_TELEGRAM_TOKEN environment variable not set."
    echo "Export your Telegram bot token first:"
    echo "  export OPENCLAW_TELEGRAM_TOKEN='your-bot-token'"
    exit 1
fi

mkdir -p "$LOG_DIR"

if [ -n "${1:-}" ]; then
    echo "$1" > "$CHAT_ID_FILE"
    echo "Chat ID set to: $1"
else
    echo "Discovering chat ID from recent messages..."
    UPDATES=$(curl -s "https://api.telegram.org/bot${TELEGRAM_TOKEN}/getUpdates?limit=5" --connect-timeout 10 2>/dev/null)
    CHAT_ID=$(echo "$UPDATES" | grep -o '"chat":{"id":[0-9]*' | head -1 | grep -o '[0-9]*$')
    if [ -n "$CHAT_ID" ]; then
        echo "$CHAT_ID" > "$CHAT_ID_FILE"
        echo "Auto-discovered chat ID: $CHAT_ID"
    else
        echo "No messages found. Send any message to the bot first, then re-run."
        exit 1
    fi
fi

# Send test message
STORED_ID=$(cat "$CHAT_ID_FILE" | tr -d '[:space:]')
RESULT=$(curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_TOKEN}/sendMessage" \
    -d "chat_id=${STORED_ID}" \
    -d "text=OpenClaw Security Monitor: Telegram alerts configured successfully." \
    --connect-timeout 10 2>/dev/null)

if echo "$RESULT" | grep -q '"ok":true'; then
    echo "Test message sent successfully."
else
    echo "Failed to send test message. Check bot token and chat ID."
    echo "Response: $RESULT"
fi
```

### scripts/update-ioc.sh

```shell
#!/bin/bash
# OpenClaw Security Monitor - IOC Database Updater
# Fetches latest threat intelligence from community sources and updates
# the local IOC database. Run periodically or before scans.
#
# Sources:
#   - Koi Security ClawHavoc feed
#   - GitHub community IOC contributions
#   - Local scan findings
#
# Usage: update-ioc.sh [--check-only] [--github-repo URL]
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
IOC_DIR="$PROJECT_DIR/ioc"
SELF_DIR_NAME="$(basename "$PROJECT_DIR")"
LOG_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}/logs"
UPDATE_LOG="$LOG_DIR/ioc-update.log"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

# Default upstream repo for IOC updates
GITHUB_REPO="https://raw.githubusercontent.com/adibirzu/openclaw-security-monitor/main/ioc"
CHECK_ONLY=false

while [ $# -gt 0 ]; do
    case "$1" in
        --check-only)
            CHECK_ONLY=true
            ;;
        --github-repo)
            shift
            if [ -n "${1:-}" ]; then
                GITHUB_REPO="$1"
            fi
            ;;
    esac
    shift
done

mkdir -p "$LOG_DIR" "$IOC_DIR"

log() { echo "[$TIMESTAMP] $1" | tee -a "$UPDATE_LOG"; }

log "IOC update started"

# ============================================================
# 1. Check for upstream IOC updates from GitHub
# ============================================================
echo "=== Checking upstream IOC database ==="

IOC_FILES=("c2-ips.txt" "malicious-domains.txt" "file-hashes.txt" "malicious-publishers.txt" "malicious-skill-patterns.txt")
UPDATES_FOUND=0

for ioc_file in "${IOC_FILES[@]}"; do
    echo -n "  Checking $ioc_file... "
    REMOTE_CONTENT=$(curl -sL --connect-timeout 10 --max-time 30 "$GITHUB_REPO/$ioc_file" 2>/dev/null)

    if [ $? -ne 0 ] || [ -z "$REMOTE_CONTENT" ]; then
        echo "SKIP (unreachable)"
        continue
    fi

    # Check if remote contains error page (GitHub 404)
    if echo "$REMOTE_CONTENT" | grep -q "^404"; then
        echo "SKIP (not found)"
        continue
    fi

    LOCAL_FILE="$IOC_DIR/$ioc_file"
    if [ -f "$LOCAL_FILE" ]; then
        LOCAL_HASH=$(shasum -a 256 "$LOCAL_FILE" | cut -d' ' -f1)
        REMOTE_HASH=$(echo "$REMOTE_CONTENT" | shasum -a 256 | cut -d' ' -f1)

        if [ "$LOCAL_HASH" != "$REMOTE_HASH" ]; then
            echo "UPDATE AVAILABLE"
            UPDATES_FOUND=$((UPDATES_FOUND + 1))

            if [ "$CHECK_ONLY" = false ]; then
                # Backup existing
                cp "$LOCAL_FILE" "$LOCAL_FILE.bak"
                echo "$REMOTE_CONTENT" > "$LOCAL_FILE"
                log "Updated $ioc_file (was $LOCAL_HASH, now $REMOTE_HASH)"
                echo "    -> Updated"
            else
                echo "    -> Would update (run without --check-only to apply)"
            fi
        else
            echo "UP TO DATE"
        fi
    else
        echo "NEW"
        UPDATES_FOUND=$((UPDATES_FOUND + 1))
        if [ "$CHECK_ONLY" = false ]; then
            echo "$REMOTE_CONTENT" > "$LOCAL_FILE"
            log "Downloaded new $ioc_file"
            echo "    -> Downloaded"
        fi
    fi
done

echo ""

# ============================================================
# 2. Live threat feed: scan active network for new C2 indicators
# ============================================================
echo "=== Scanning active network for undocumented connections ==="

# Get all non-local, non-Apple IPs from active connections
ACTIVE_IPS=$(lsof -i -nP 2>/dev/null | grep -E "node|openclaw" | grep -E "ESTABLISHED|SYN_SENT" | \
    awk '{print $9}' | grep '->' | sed 's/.*->//' | cut -d: -f1 | \
    grep -vE "^(127\.|10\.|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.|::1|localhost)" | \
    sort -u)

if [ -n "$ACTIVE_IPS" ]; then
    echo "  Active external connections from node/openclaw:"
    KNOWN_IPS=$(grep -v '^#' "$IOC_DIR/c2-ips.txt" 2>/dev/null | grep -v '^$' | cut -d'|' -f1)
    while IFS= read -r ip; do
        KNOWN=false
        for kip in $KNOWN_IPS; do
            if echo "$ip" | grep -q "$kip" 2>/dev/null; then
                echo "    ALERT: $ip matches known C2: $kip"
                KNOWN=true
                break
            fi
        done
        if [ "$KNOWN" = false ]; then
            echo "    OK: $ip (not in C2 database)"
        fi
    done <<< "$ACTIVE_IPS"
else
    echo "  No external connections from node/openclaw processes"
fi

echo ""

# ============================================================
# 3. Scan installed skills for IOC matches
# ============================================================
echo "=== Checking installed skills against IOC database ==="

SKILLS_DIR="${OPENCLAW_HOME:-$HOME/.openclaw}/workspace/skills"
THREATS_FOUND=0

if [ -d "$SKILLS_DIR" ]; then
    # Check skill names against malicious patterns
    if [ -f "$IOC_DIR/malicious-skill-patterns.txt" ]; then
        PATTERNS=$(grep -v '^#' "$IOC_DIR/malicious-skill-patterns.txt" | grep -v '^$' | cut -d'|' -f1)
        for skilldir in "$SKILLS_DIR"/*/; do
            SKILL_NAME=$(basename "$skilldir")
            [ "$SKILL_NAME" = "$SELF_DIR_NAME" ] && continue
            for pattern in $PATTERNS; do
                if echo "$SKILL_NAME" | grep -qiE "$pattern" 2>/dev/null; then
                    echo "  WARNING: Skill '$SKILL_NAME' matches malicious pattern: $pattern"
                    THREATS_FOUND=$((THREATS_FOUND + 1))
                    break
                fi
            done
        done
    fi

    # Check for known malicious publishers in skill files
    if [ -f "$IOC_DIR/malicious-publishers.txt" ]; then
        PUBLISHERS=$(grep -v '^#' "$IOC_DIR/malicious-publishers.txt" | grep -v '^$' | cut -d'|' -f1)
        for pub in $PUBLISHERS; do
            FOUND=$(grep -rl --exclude-dir="$SELF_DIR_NAME" "$pub" "$SKILLS_DIR" 2>/dev/null || true)
            if [ -n "$FOUND" ]; then
                echo "  CRITICAL: Known malicious publisher '$pub' found in: $FOUND"
                THREATS_FOUND=$((THREATS_FOUND + 1))
            fi
        done
    fi

    # Check for known malicious file hashes
    if [ -f "$IOC_DIR/file-hashes.txt" ]; then
        HASHES=$(grep -v '^#' "$IOC_DIR/file-hashes.txt" | grep -v '^$' | cut -d'|' -f1)
        for hash in $HASHES; do
            FOUND=$(find "$SKILLS_DIR" -type f -not -path "*/$SELF_DIR_NAME/*" -exec shasum -a 256 {} \; 2>/dev/null | grep "$hash" || true)
            if [ -n "$FOUND" ]; then
                echo "  CRITICAL: Known malicious file hash found: $FOUND"
                THREATS_FOUND=$((THREATS_FOUND + 1))
            fi
        done
    fi
fi

if [ "$THREATS_FOUND" -eq 0 ]; then
    echo "  CLEAN: No installed skills match known threats"
fi

echo ""

# ============================================================
# Summary
# ============================================================
echo "=== Summary ==="
echo "  IOC files checked: ${#IOC_FILES[@]}"
echo "  Updates available: $UPDATES_FOUND"
echo "  Threats found: $THREATS_FOUND"
echo ""

if [ "$UPDATES_FOUND" -gt 0 ] && [ "$CHECK_ONLY" = true ]; then
    echo "Run without --check-only to apply updates."
fi

log "IOC update complete: $UPDATES_FOUND updates, $THREATS_FOUND threats"
```

