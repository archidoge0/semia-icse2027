---
name: linux-patcher
description: Automated Linux server patching and Docker container updates. Use when the user asks to update, patch, or upgrade Linux servers, apply security updates, update Docker containers, check for system updates, or manage server maintenance across multiple hosts. Supports Ubuntu, Debian, RHEL, AlmaLinux, Rocky Linux, CentOS, Amazon Linux, and SUSE. Includes PatchMon integration for automatic host detection and intelligent Docker handling.
---

# Linux Patcher

Automate Linux server patching and Docker container updates across multiple hosts via SSH.

## ⚠️ Important Disclaimers

### Distribution Support Status

**Fully Tested:**
- ✅ **Ubuntu** - Tested end-to-end with real infrastructure

**Supported but Untested:**
- ⚠️ **Debian GNU/Linux** - Commands based on official documentation
- ⚠️ **Amazon Linux** - Supports both AL2 (yum) and AL2023 (dnf)
- ⚠️ **RHEL (Red Hat Enterprise Linux)** - Supports RHEL 7 (yum) and 8+ (dnf)
- ⚠️ **AlmaLinux** - RHEL-compatible, uses dnf
- ⚠️ **Rocky Linux** - RHEL-compatible, uses dnf
- ⚠️ **CentOS** - Supports CentOS 7 (yum) and 8+ (dnf)
- ⚠️ **SUSE/OpenSUSE** - Uses zypper package manager

**Testing Recommendation:**
Always test untested distributions in a non-production environment first. The script will warn you when running on untested distributions.

### Security Notice

This skill requires:
- **Passwordless sudo access** - Configured with restricted permissions
- **SSH key authentication** - No passwords stored or transmitted
- **PatchMon credentials** - Stored securely in user's home directory

**Read `SETUP.md` for complete security configuration guide.**

## Quick Start

### Automated (Recommended)

**Patch all hosts from PatchMon** (automatic detection):
```bash
scripts/patch-auto.sh
```

**Skip Docker updates** (packages only):
```bash
scripts/patch-auto.sh --skip-docker
```

**Preview changes** (dry-run):
```bash
scripts/patch-auto.sh --dry-run
```

### Manual (Alternative)

**Single host - packages only**:
```bash
scripts/patch-host-only.sh user@hostname
```

**Single host - full update**:
```bash
scripts/patch-host-full.sh user@hostname /path/to/docker/compose
```

**Multiple hosts from config**:
```bash
scripts/patch-multiple.sh config-file.conf
```

## Features

- **PatchMon integration** - Automatically detects hosts needing updates
- **Smart Docker detection** - Auto-detects Docker and Compose paths
- **Selective updates** - Skip Docker updates with `--skip-docker` flag
- **Passwordless sudo required** - Configure with `visudo` or `/etc/sudoers.d/` files
- **SSH key authentication** - No password prompts
- **Parallel execution** - Update multiple hosts simultaneously
- **Dry-run mode** - Preview changes without applying
- **Manual override** - Run updates on specific hosts without PatchMon

## Configuration

### Option 1: Automatic via PatchMon (Recommended)

Configure PatchMon credentials for automatic host detection:

```bash
cp scripts/patchmon-credentials.example.conf ~/.patchmon-credentials.conf
nano ~/.patchmon-credentials.conf
```

Set your credentials:
```bash
PATCHMON_URL=https://patchmon.example.com
PATCHMON_USERNAME=your-username
PATCHMON_PASSWORD=your-password
```

Then simply run:
```bash
scripts/patch-auto.sh
```

The script will:
1. Query PatchMon for hosts needing updates
2. Auto-detect Docker on each host
3. Apply appropriate updates (host-only or full)

### Option 2: Single Host (Quick Manual)

Run scripts directly with command-line arguments (no config file needed).

### Option 3: Multiple Hosts (Manual Config)

Create a config file based on `scripts/patch-hosts-config.example.sh`:

```bash
cp scripts/patch-hosts-config.example.sh my-servers.conf
nano my-servers.conf
```

Example config:
```bash
# Host definitions: hostname,ssh_user,docker_path
HOSTS=(
  "webserver.example.com,ubuntu,/opt/docker"
  "database.example.com,root,/home/admin/compose"
  "monitor.example.com,docker,/srv/monitoring"
)

# Update mode: "host-only" or "full"
UPDATE_MODE="full"

# Dry run mode (set to "false" to apply changes)
DRY_RUN="true"
```

Then run:
```bash
scripts/patch-multiple.sh my-servers.conf
```

## Prerequisites

### Required on Control Machine (where OpenClaw runs)

- [ ] **OpenClaw** installed and running
- [ ] **SSH client** installed (`ssh` command available)
- [ ] **Bash** 4.0 or higher
- [ ] **curl** installed (for PatchMon API)
- [ ] **jq** installed (for JSON parsing)
- [ ] **PatchMon** installed (required to check which hosts need updating)
  - Does NOT need to be on the OpenClaw host
  - Can be installed on any server accessible via HTTPS
  - Download: https://github.com/PatchMon/PatchMon

**Install missing tools:**
```bash
# Ubuntu/Debian
sudo apt install curl jq

# RHEL/CentOS/Rocky/Alma
sudo dnf install curl jq

# macOS
brew install curl jq
```

### Required on Target Hosts

- [ ] **SSH server** running and accessible
- [ ] **SSH key authentication** configured (passwordless login)
- [ ] **Passwordless sudo** configured for patching commands (see SETUP.md)
- [ ] **Docker** installed (optional, only for full updates)
- [ ] **Docker Compose** installed (optional, only for full updates)
- [ ] **PatchMon agent** installed and reporting (optional but recommended)

### PatchMon Setup (Required for Automatic Mode)

**PatchMon is required to automatically detect which hosts need patching.**

**Important:** PatchMon does NOT need to be installed on the same server as OpenClaw. Install PatchMon on a separate server (can be any server on your network), and OpenClaw will query it via API.

**Download PatchMon:**
- **GitHub:** https://github.com/PatchMon/PatchMon
- **Documentation:** https://docs.patchmon.net

**What you need:**
- [ ] PatchMon server installed on ANY accessible server (not necessarily the OpenClaw host)
- [ ] PatchMon agents installed on all target hosts you want to patch
- [ ] PatchMon API credentials (username/password)
- [ ] Network connectivity from OpenClaw host to PatchMon server (HTTPS)

**Architecture:**
```
┌─────────────────┐      HTTPS API      ┌─────────────────┐
│ OpenClaw Host   │ ──────────────────> │ PatchMon Server │
│ (this machine)  │    Query updates    │ (separate host) │
└─────────────────┘                     └─────────────────┘
                                                  │
                                                  │ Reports
                                                  ▼
                                         ┌─────────────────┐
                                         │ Target Hosts    │
                                         │ (with agents)   │
                                         └─────────────────┘
```

**Quick Start:**
1. Install PatchMon server on a separate server (see GitHub repo)
2. Install PatchMon agents on all hosts you want to patch
3. Configure OpenClaw to access PatchMon API:

```bash
cp scripts/patchmon-credentials.example.conf ~/.patchmon-credentials.conf
nano ~/.patchmon-credentials.conf  # Set PatchMon server URL
chmod 600 ~/.patchmon-credentials.conf
```

**Detailed setup:**
See `references/patchmon-setup.md` for complete installation guide.

**Can I use this skill without PatchMon?**
Yes! You can use manual mode to target specific hosts without PatchMon. However, automatic detection of hosts needing updates requires PatchMon.

### On Target Hosts

**Required:**
- SSH server running
- Passwordless sudo for the SSH user (for `apt` and `docker` commands)
- PatchMon agent installed and reporting (for automatic mode)

**For full updates:**
- Docker and Docker Compose installed
- Docker Compose files exist at specified paths

### Configure Passwordless Sudo

On each target host, create `/etc/sudoers.d/patches`:

```bash
# For Ubuntu/Debian systems
username ALL=(ALL) NOPASSWD: /usr/bin/apt, /usr/bin/docker

# For RHEL/CentOS systems
username ALL=(ALL) NOPASSWD: /usr/bin/yum, /usr/bin/docker, /usr/bin/dnf
```

Replace `username` with your SSH user. Test with `sudo -l` to verify.

## Update Modes

### Host-Only Updates

Updates system packages only:
- Run `apt update && apt upgrade` (or `yum update` on RHEL)
- Remove unused packages (`apt autoremove`)
- **Does NOT** touch Docker containers

**When to use:**
- Hosts without Docker
- Security patches only
- Minimal downtime required

### Full Updates

Complete update cycle:
- Update system packages
- Clean Docker cache (`docker system prune`)
- Pull latest Docker images
- Recreate containers with new images
- **Causes brief service interruption**

**When to use:**
- Docker-based infrastructure
- Regular maintenance windows
- Application updates available

## Workflow

### Automatic Workflow (patch-auto.sh)

1. **Query PatchMon** - Fetch hosts needing updates via API
2. **For each host:**
   - SSH into host
   - Check if Docker is installed
   - Auto-detect Docker Compose path (if not specified)
   - Apply host-only OR full update based on Docker detection
3. **Report results** - Summary of successful/failed updates

### Host-Only Update Process

1. SSH into target host
2. Run `sudo apt update`
3. Run `sudo apt -y upgrade`
4. Run `sudo apt -y autoremove`
5. Report results

### Full Update Process

1. SSH into target host
2. Run `sudo apt update && upgrade && autoremove`
3. Navigate to Docker Compose directory
4. Run `sudo docker system prune -af` (cleanup)
5. Pull all Docker images listed in compose file
6. Run `sudo docker compose pull`
7. Run `sudo docker compose up -d` (recreate containers)
8. Report results

### Docker Detection Logic

When using automatic mode:
- **Docker installed + compose file found** → Full update
- **Docker installed + no compose file** → Host-only update
- **Docker not installed** → Host-only update
- **--skip-docker flag set** → Host-only update (ignores Docker)

## Docker Path Auto-Detection

When Docker path is not specified, the script checks these locations:

1. `/home/$USER/Docker/docker-compose.yml`
2. `/opt/docker/docker-compose.yml`
3. `/srv/docker/docker-compose.yml`
4. `$HOME/Docker/docker-compose.yml`
5. Current directory

**Override auto-detection:**
```bash
scripts/patch-host-full.sh user@host /custom/path
```

## Examples

### Example 1: Automatic update via PatchMon (recommended)
```bash
# First time: configure credentials
cp scripts/patchmon-credentials.example.conf ~/.patchmon-credentials.conf
nano ~/.patchmon-credentials.conf

# Run automatic updates
scripts/patch-auto.sh
```

### Example 2: Automatic with dry-run
```bash
# Preview what would be updated
scripts/patch-auto.sh --dry-run

# Review output, then apply
scripts/patch-auto.sh
```

### Example 3: Skip Docker updates
```bash
# Update packages only, even if Docker is detected
scripts/patch-auto.sh --skip-docker
```

### Example 4: Manual single host, packages only
```bash
scripts/patch-host-only.sh admin@webserver.example.com
```

### Example 5: Manual single host, full update with custom Docker path
```bash
scripts/patch-host-full.sh docker@app.example.com /home/docker/production
```

### Example 6: Manual multiple hosts from config
```bash
scripts/patch-multiple.sh production-servers.conf
```

### Example 7: Via OpenClaw chat
Simply ask OpenClaw:
- "Update my servers"
- "Patch all hosts that need updates"
- "Update packages only, skip Docker"

OpenClaw will use the automatic mode and report results.

## Troubleshooting

### PatchMon Integration Issues

#### "PatchMon credentials not found"
- Create credentials file: `cp scripts/patchmon-credentials.example.conf ~/.patchmon-credentials.conf`
- Edit with your PatchMon URL and credentials
- Or set `PATCHMON_CONFIG` environment variable to custom location

#### "Failed to authenticate with PatchMon"
- Verify PatchMon URL is correct (without trailing slash)
- Check username and password
- Ensure PatchMon server is accessible: `curl -k https://patchmon.example.com/api/health`
- Check firewall rules

#### "No hosts need updates" but PatchMon shows updates available
- Verify PatchMon agents are running on target hosts: `systemctl status patchmon-agent`
- Check agent reporting intervals: `/etc/patchmon/config.yml`
- Force agent update: `patchmon-agent report`

### System Update Issues

#### "Permission denied" on apt/docker commands
- Configure passwordless sudo (see Prerequisites section)
- Test with: `ssh user@host sudo apt update`

#### "Connection refused"
- Verify SSH access: `ssh user@host echo OK`
- Check SSH keys are configured
- Verify hostname resolution

#### Docker Compose not found
- Specify full path: `scripts/patch-host-full.sh user@host /full/path`
- Or install Docker Compose on target host
- Auto-detection searches: `/home/user/Docker`, `/opt/docker`, `/srv/docker`

#### Containers fail to start after update
- Check logs: `ssh user@host "docker logs container-name"`
- Manually inspect: `ssh user@host "cd /docker/path && docker compose logs"`
- Rollback if needed: `ssh user@host "cd /docker/path && docker compose down && docker compose up -d"`

## PatchMon Integration (Optional)

For dashboard monitoring and scheduled patching, see `references/patchmon-setup.md`.

PatchMon provides:
- Web dashboard for update status
- Per-host package tracking
- Security update highlighting
- Update history

## Security Considerations

- **Passwordless sudo** is required for automation
  - Limit to specific commands (`apt`, `docker` only)
  - Use `/etc/sudoers.d/` files (easier to manage)
- **SSH keys** should be protected
  - Use passphrase-protected keys when possible
  - Restrict key permissions: `chmod 600 ~/.ssh/id_rsa`
- **Review updates** before applying in production
  - Use dry-run mode first
  - Test on staging environment
- **Schedule updates** during maintenance windows
  - Use OpenClaw cron jobs for automation
  - Coordinate with team for Docker updates (brief downtime)

## Best Practices

1. **Test first** - Run dry-run mode before applying changes
2. **Stagger updates** - Don't update all hosts simultaneously (avoid full outage)
3. **Monitor logs** - Check output for errors after updates
4. **Backup configs** - Keep Docker Compose files in version control
5. **Schedule wisely** - Update during low-traffic windows
6. **Document paths** - Maintain config files for infrastructure
7. **Reboot when needed** - Kernel updates require reboots (not automated)

## Reboot Management

The scripts do NOT automatically reboot hosts. After updates:

1. Check if reboot required: `ssh user@host "[ -f /var/run/reboot-required ] && echo YES || echo NO"`
2. Schedule manual reboots during maintenance windows
3. Use PatchMon dashboard to track reboot requirements

## Integration with OpenClaw

### Run Updates on Schedule

Create a cron job for automatic nightly patching:

```bash
cron add --name "Nightly Server Patching" \
  --schedule "0 2 * * *" \
  --task "cd ~/.openclaw/workspace/skills/linux-patcher && scripts/patch-auto.sh"
```

Or packages-only mode:

```bash
cron add --name "Nightly Package Updates" \
  --schedule "0 2 * * *" \
  --task "cd ~/.openclaw/workspace/skills/linux-patcher && scripts/patch-auto.sh --skip-docker"
```

### Run Updates via Chat

Simply ask OpenClaw natural language commands:

**Full updates (packages + Docker containers):**
- "Update my servers" ← **Includes Docker by default**
- "Patch all hosts that need updates"
- "Update all my infrastructure"

**Packages only (exclude Docker):**
- "Update my servers, excluding docker"
- "Update packages only, skip Docker"
- "Patch hosts without touching containers"

**Query status:**
- "What servers need patching?"
- "Show me hosts that need updates"

**What happens automatically:**

When you say **"Update my servers"**:
1. ✅ Queries PatchMon for hosts needing updates
2. ✅ Detects Docker on each host
3. ✅ Updates system packages
4. ✅ **Pulls Docker images and recreates containers** (if Docker detected)
5. ✅ Reports results with success/failure count

When you say **"Update my servers, excluding docker"**:
1. ✅ Queries PatchMon for hosts needing updates
2. ✅ Updates system packages only
3. ❌ Skips all Docker operations (containers keep running)
4. ✅ Reports results

**Important:** Docker updates are **included by default** for maximum automation. Use "excluding docker" to skip container updates.

### Manual Override (Specific Hosts)

Target individual hosts without querying PatchMon:
- "Update webserver.example.com"
- "Patch database.example.com packages only"
- "Update app.example.com with Docker"

OpenClaw will use the manual scripts for targeted updates.

## Documentation Files

This skill includes comprehensive documentation:

- **SKILL.md** (this file) - Overview and usage guide
- **SETUP.md** - Complete setup instructions with security best practices
- **WORKFLOWS.md** - Visual workflow diagrams for all modes
- **references/patchmon-setup.md** - PatchMon installation and integration

**First time setup?** Read `SETUP.md` first - it provides step-by-step instructions for secure configuration.

**Want to understand the flow?** Check `WORKFLOWS.md` for visual diagrams of how the skill operates.

## Supported Linux Distributions

| Distribution | Package Manager | Tested | Status |
|--------------|-----------------|--------|--------|
| Ubuntu | apt | ✅ Yes | Fully supported |
| Debian | apt | ⚠️ No | Supported (untested) |
| Amazon Linux 2 | yum | ⚠️ No | Supported (untested) |
| Amazon Linux 2023 | dnf | ⚠️ No | Supported (untested) |
| RHEL 7 | yum | ⚠️ No | Supported (untested) |
| RHEL 8+ | dnf | ⚠️ No | Supported (untested) |
| AlmaLinux | dnf | ⚠️ No | Supported (untested) |
| Rocky Linux | dnf | ⚠️ No | Supported (untested) |
| CentOS 7 | yum | ⚠️ No | Supported (untested) |
| CentOS 8+ | dnf | ⚠️ No | Supported (untested) |
| SUSE/OpenSUSE | zypper | ⚠️ No | Supported (untested) |

The skill automatically detects the distribution and selects the appropriate package manager.

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to Linux Patcher

Thank you for considering contributing! This project welcomes contributions from the community.

## How to Contribute

### 1. Testing on Untested Distributions

**We need testers for:**
- Debian
- Amazon Linux (AL2 and AL2023)
- RHEL (7 and 8+)
- AlmaLinux
- Rocky Linux
- CentOS (7 and 8+)
- SUSE/OpenSUSE

**To contribute test results:**

1. Test the skill on your distribution:
   ```bash
   scripts/patch-auto.sh --dry-run
   scripts/patch-host-only.sh user@testhost
   ```

2. Document your findings:
   - Distribution and version
   - Commands that worked/failed
   - Any errors encountered
   - Screenshots if applicable

3. Open an issue with title: `[Testing] Distribution Name Version`

4. If commands need adjustment, submit a PR with fixes

### 2. Bug Reports

Found a bug? Please open an issue with:

- **Title:** Brief description of the bug
- **Distribution:** OS and version where bug occurs
- **Steps to reproduce:**
  1. Step one
  2. Step two
  3. ...
- **Expected behavior:** What should happen
- **Actual behavior:** What actually happened
- **Logs:** Include relevant error messages
- **Environment:**
  - OpenClaw version
  - Skill version
  - SSH configuration

### 3. Feature Requests

Have an idea? Open an issue with:

- **Title:** `[Feature Request] Your idea`
- **Description:** What you'd like to see
- **Use case:** Why this would be useful
- **Possible implementation:** (optional)

### 4. Pull Requests

**Before submitting a PR:**

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test thoroughly on at least one distribution
5. Update documentation if needed
6. Commit with clear messages
7. Push to your fork
8. Open a PR with description of changes

**PR Guidelines:**

- Keep changes focused (one feature/fix per PR)
- Follow existing code style
- Update relevant documentation
- Add comments for complex logic
- Test on Ubuntu if possible

### 5. Documentation Improvements

Documentation improvements are always welcome:

- Fix typos
- Clarify confusing sections
- Add examples
- Improve formatting
- Add translations (future)

### 6. Distribution-Specific Contributions

If you're familiar with a specific distribution:

- Add distribution-specific tips to SETUP.md
- Improve package manager commands in detect-os.sh
- Test and verify commands work correctly
- Document distribution quirks

## Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/linux-patcher-skill
cd linux-patcher-skill

# Make scripts executable
chmod +x scripts/*.sh

# Test detection
./scripts/detect-os.sh user@testhost

# Test dry-run
DRY_RUN=true ./scripts/patch-host-only.sh user@testhost
```

## Code Style

- Use Bash for shell scripts
- Follow existing indentation (2 spaces)
- Add comments for non-obvious logic
- Use descriptive variable names
- Include error handling
- Validate inputs

## Testing Checklist

Before submitting PR, verify:

- [ ] Scripts are executable (`chmod +x`)
- [ ] Dry-run mode works
- [ ] Error handling works (test with invalid inputs)
- [ ] Documentation updated
- [ ] No sensitive data in commits
- [ ] CHANGELOG.md updated (if applicable)

## Community Guidelines

- Be respectful and constructive
- Help others when possible
- Share knowledge
- Report security issues privately (see SECURITY.md if created)

## Questions?

- Open a discussion on GitHub
- Ask in OpenClaw Discord: https://discord.com/invite/clawd
- Check existing issues

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md (when created)
- Mentioned in release notes
- Acknowledged in documentation

Thank you for contributing! 🎉

### README.md

# Linux Patcher - OpenClaw Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-orange)](https://openclaw.ai)

Automated Linux server patching with PatchMon integration for OpenClaw.

## 🎯 Features

- ✅ **Ubuntu fully tested** - Production-ready
- ⚠️ **10+ distributions supported** - Debian, RHEL, AlmaLinux, Rocky, CentOS, Amazon Linux, SUSE (untested)
- 🔒 **Security-focused** - Restricted sudo, SSH key auth
- 🤖 **PatchMon integration** - Automatic host detection
- 🐳 **Smart Docker detection** - Auto-detects and updates containers
- 📊 **Visual workflow diagrams** - Easy to understand
- 🚀 **Chat-based interface** - "Update my servers" just works
- 🔄 **Dry-run mode** - Preview changes before applying

## 🚀 Quick Start

### Installation

```bash
# Option 1: Install from file
openclaw skill install linux-patcher.skill

# Option 2: Install from ClawHub (when published)
clawhub install linux-patcher

# Option 3: Install from this repo
git clone https://github.com/JGM2025/linux-patcher-skill
cd linux-patcher-skill
openclaw skill install .
```

### Initial Setup

```bash
# 1. Read the setup guide
cd ~/.openclaw/workspace/skills/linux-patcher
cat SETUP.md

# 2. Configure SSH keys
ssh-keygen -t ed25519 -C "openclaw-patching" -f ~/.ssh/id_openclaw
ssh-copy-id -i ~/.ssh/id_openclaw.pub admin@targethost

# 3. Configure PatchMon credentials
cp scripts/patchmon-credentials.example.conf ~/.patchmon-credentials.conf
nano ~/.patchmon-credentials.conf
chmod 600 ~/.patchmon-credentials.conf

# 4. Test with dry-run
scripts/patch-auto.sh --dry-run
```

### Usage

**Via OpenClaw chat (recommended):**

```
You: "Update my servers"
→ Updates packages + Docker containers automatically

You: "Update my servers, excluding docker"
→ Updates packages only, containers keep running

You: "What servers need patching?"
→ Queries PatchMon for update status
```

**Direct command line:**

```bash
# Automatic mode (PatchMon)
scripts/patch-auto.sh

# Skip Docker updates
scripts/patch-auto.sh --skip-docker

# Dry-run (preview only)
scripts/patch-auto.sh --dry-run

# Manual single host
scripts/patch-host-only.sh admin@webserver.example.com
scripts/patch-host-full.sh admin@webserver.example.com /opt/docker
```

## 📋 Prerequisites

### Required

- **OpenClaw** installed and running
- **SSH client** with key authentication
- **curl** and **jq** for PatchMon integration
- **Passwordless sudo** on target hosts (restricted to patching commands)
- **PatchMon** installed (required to check which hosts need updating)
  - Does NOT need to be on the OpenClaw host
  - Download: https://github.com/PatchMon/PatchMon
  - Docs: https://docs.patchmon.net

### For Automatic Host Detection

- **PatchMon server** (required for automatic mode)
  - **Important:** Does NOT need to be on the same server as OpenClaw
  - Install on any accessible server (separate host recommended)
  - OpenClaw queries PatchMon via HTTPS API
  - Download: https://github.com/PatchMon/PatchMon

### Optional

- **Docker** on target hosts (for container updates)
- **Docker Compose** on target hosts

**Note:** You can use this skill without PatchMon by manually specifying hosts, but automatic detection of which hosts need updates requires PatchMon.

## 📖 Documentation

Complete documentation is included in the skill:

- **[SKILL.md](SKILL.md)** - Main usage guide and features
- **[SETUP.md](SETUP.md)** - Complete setup with security best practices
- **[WORKFLOWS.md](WORKFLOWS.md)** - Visual workflow diagrams
- **[references/patchmon-setup.md](references/patchmon-setup.md)** - PatchMon installation

## 🌍 Supported Distributions

| Distribution | Package Manager | Status |
|--------------|-----------------|--------|
| Ubuntu | apt | ✅ Fully tested |
| Debian | apt | ⚠️ Supported (untested) |
| Amazon Linux 2 | yum | ⚠️ Supported (untested) |
| Amazon Linux 2023 | dnf | ⚠️ Supported (untested) |
| RHEL 7 | yum | ⚠️ Supported (untested) |
| RHEL 8+ | dnf | ⚠️ Supported (untested) |
| AlmaLinux | dnf | ⚠️ Supported (untested) |
| Rocky Linux | dnf | ⚠️ Supported (untested) |
| CentOS 7 | yum | ⚠️ Supported (untested) |
| CentOS 8+ | dnf | ⚠️ Supported (untested) |
| SUSE/OpenSUSE | zypper | ⚠️ Supported (untested) |

**Testing needed!** If you use this skill on untested distributions, please report results via issues.

## 🔒 Security

This skill is designed with security as a priority:

- **No passwords stored** - SSH key authentication only
- **Restricted sudo** - Only specific commands allowed (no `NOPASSWD: ALL`)
- **Principle of least privilege** - Minimal permissions granted
- **Audit trail** - All actions logged via syslog
- **Safe testing** - Dry-run mode available

See [SETUP.md](SETUP.md) for complete security configuration.

## 🎓 Examples

### Example 1: Automatic updates via PatchMon
```bash
# Query PatchMon, detect hosts, update everything
scripts/patch-auto.sh
```

### Example 2: Skip Docker updates
```bash
# Update packages only, leave containers running
scripts/patch-auto.sh --skip-docker
```

### Example 3: Test before applying
```bash
# Preview what would be updated
scripts/patch-auto.sh --dry-run

# Review output, then apply
scripts/patch-auto.sh
```

### Example 4: Via OpenClaw chat
```
You: "Update my servers"
OpenClaw: Queries PatchMon → Updates 4 hosts → Reports "✓ All hosts updated successfully"
```

### Example 5: Schedule automated patching
```bash
# Run nightly at 2 AM
cron add --name "Nightly Patching" \
  --schedule "0 2 * * *" \
  --task "cd ~/.openclaw/workspace/skills/linux-patcher && scripts/patch-auto.sh"
```

## 🤝 Contributing

Contributions welcome! Especially:

- Testing on untested distributions
- Bug reports and fixes
- Documentation improvements
- Feature requests

Please open an issue or pull request.

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation:** See SKILL.md, SETUP.md, WORKFLOWS.md
- **Issues:** https://github.com/JGM2025/linux-patcher-skill/issues
- **OpenClaw Community:** https://discord.com/invite/clawd
- **PatchMon:** https://github.com/PatchMon/PatchMon

## 🎉 Acknowledgments

- Built for [OpenClaw](https://openclaw.ai)
- Integrates with [PatchMon](https://github.com/PatchMon/PatchMon)
- Inspired by the need for simple, secure server patching

---

**Note:** Always test in a non-production environment first, especially on untested distributions.

### SETUP.md

# Linux Patcher - Setup Guide

Complete setup instructions for getting the Linux Patcher skill running securely.

## ⚠️ Important Disclaimers

**Distribution Support:**
- ✅ **Ubuntu** - Fully tested end-to-end
- ⚠️ **Untested but supported:** Amazon Linux, Debian, RHEL, AlmaLinux, CentOS, Rocky Linux, SUSE
- Update commands for untested distributions are based on official documentation
- **Always test in a non-production environment first**
- Verify updates manually after first run

**Security Notice:**
- This skill requires passwordless sudo access
- This skill uses SSH key authentication
- Review all security implications before deployment
- Follow principle of least privilege

## Prerequisites Checklist

Before starting, ensure you have:
- [ ] OpenClaw installed and running
- [ ] SSH client installed on OpenClaw host
- [ ] `jq` and `curl` installed (for PatchMon integration)
- [ ] Root/sudo access on all target hosts
- [ ] **PatchMon installed** (required to check which hosts need updating)
  - **Important:** PatchMon does NOT need to be on the same server as OpenClaw
  - Install on any server accessible via HTTPS from your OpenClaw host
  - Download: https://github.com/PatchMon/PatchMon
  - Docs: https://docs.patchmon.net

## Setup Steps

### Step 1: Install the Skill

```bash
# Option A: Install from file
openclaw skill install linux-patcher.skill

# Option B: Install from ClawHub
clawhub install linux-patcher

# Verify installation
ls -la ~/.openclaw/workspace/skills/linux-patcher
```

### Step 2: Configure SSH Key Authentication

**On OpenClaw host (control machine):**

```bash
# Generate SSH key if you don't have one
ssh-keygen -t ed25519 -C "openclaw-patching" -f ~/.ssh/id_openclaw

# Copy public key to each target host
ssh-copy-id -i ~/.ssh/id_openclaw.pub admin@targethost.example.com

# Test SSH access (should not prompt for password)
ssh -i ~/.ssh/id_openclaw admin@targethost.example.com echo "SSH OK"
```

**Configure SSH config for convenience:**

```bash
# Edit ~/.ssh/config
cat >> ~/.ssh/config << 'EOF'

# Linux Patcher hosts
Host webserver
    HostName webserver.example.com
    User admin
    IdentityFile ~/.ssh/id_openclaw

Host database
    HostName database.example.com
    User admin
    IdentityFile ~/.ssh/id_openclaw
EOF

# Test with hostname alias
ssh webserver echo "Alias works"
```

### Step 3: Configure Passwordless Sudo (CRITICAL SECURITY STEP)

**⚠️ Security Warning:**
Passwordless sudo is required for automation but poses security risks. We configure it with **minimal permissions** - only for specific commands needed for patching.

**On each target host, run as root or with sudo:**

#### For Ubuntu/Debian Systems:

```bash
# Create sudoers file with restricted permissions
cat > /etc/sudoers.d/linux-patcher << 'EOF'
# Linux Patcher - Restricted sudo access
# Only allows specific commands needed for patching
# Replace 'admin' with your SSH username

# Package management only
admin ALL=(ALL) NOPASSWD: /usr/bin/apt update
admin ALL=(ALL) NOPASSWD: /usr/bin/apt upgrade
admin ALL=(ALL) NOPASSWD: /usr/bin/apt autoremove
admin ALL=(ALL) NOPASSWD: /usr/bin/apt-get update
admin ALL=(ALL) NOPASSWD: /usr/bin/apt-get upgrade
admin ALL=(ALL) NOPASSWD: /usr/bin/apt-get autoremove

# Docker management only (if using Docker updates)
admin ALL=(ALL) NOPASSWD: /usr/bin/docker system prune
admin ALL=(ALL) NOPASSWD: /usr/bin/docker pull *
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose pull
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose up
admin ALL=(ALL) NOPASSWD: /usr/bin/docker images
EOF

# Set correct permissions (CRITICAL)
chmod 0440 /etc/sudoers.d/linux-patcher

# Verify syntax
visudo -c -f /etc/sudoers.d/linux-patcher
```

#### For RHEL/CentOS/Rocky/Alma/Amazon Linux:

```bash
# Create sudoers file with restricted permissions
cat > /etc/sudoers.d/linux-patcher << 'EOF'
# Linux Patcher - Restricted sudo access

# Package management (yum)
admin ALL=(ALL) NOPASSWD: /usr/bin/yum check-update
admin ALL=(ALL) NOPASSWD: /usr/bin/yum update
admin ALL=(ALL) NOPASSWD: /usr/bin/yum autoremove

# Package management (dnf - for RHEL 8+, Rocky, Alma)
admin ALL=(ALL) NOPASSWD: /usr/bin/dnf check-update
admin ALL=(ALL) NOPASSWD: /usr/bin/dnf update
admin ALL=(ALL) NOPASSWD: /usr/bin/dnf autoremove

# Docker management
admin ALL=(ALL) NOPASSWD: /usr/bin/docker system prune
admin ALL=(ALL) NOPASSWD: /usr/bin/docker pull *
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose pull
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose up
admin ALL=(ALL) NOPASSWD: /usr/bin/docker images
EOF

chmod 0440 /etc/sudoers.d/linux-patcher
visudo -c -f /etc/sudoers.d/linux-patcher
```

#### For SUSE/OpenSUSE:

```bash
# Create sudoers file with restricted permissions
cat > /etc/sudoers.d/linux-patcher << 'EOF'
# Linux Patcher - Restricted sudo access

# Package management
admin ALL=(ALL) NOPASSWD: /usr/bin/zypper refresh
admin ALL=(ALL) NOPASSWD: /usr/bin/zypper update
admin ALL=(ALL) NOPASSWD: /usr/bin/zypper packages
admin ALL=(ALL) NOPASSWD: /usr/bin/zypper remove

# Docker management
admin ALL=(ALL) NOPASSWD: /usr/bin/docker system prune
admin ALL=(ALL) NOPASSWD: /usr/bin/docker pull *
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose pull
admin ALL=(ALL) NOPASSWD: /usr/bin/docker compose up
admin ALL=(ALL) NOPASSWD: /usr/bin/docker images
EOF

chmod 0440 /etc/sudoers.d/linux-patcher
visudo -c -f /etc/sudoers.d/linux-patcher
```

**Test sudo access:**

```bash
# From OpenClaw host, test sudo without password prompt
ssh admin@targethost sudo apt update  # Should run without password
ssh admin@targethost sudo reboot       # Should ask for password (not allowed)
```

### Step 4: Configure PatchMon Credentials (Optional but Recommended)

```bash
# Copy template
cp ~/.openclaw/workspace/skills/linux-patcher/scripts/patchmon-credentials.example.conf \
   ~/.patchmon-credentials.conf

# Edit with your credentials
nano ~/.patchmon-credentials.conf
```

**Set the following values:**

```bash
PATCHMON_URL=https://patchmon.example.com  # Your PatchMon server URL
PATCHMON_USERNAME=your-username             # Your PatchMon username
PATCHMON_PASSWORD=your-secure-password      # Your PatchMon password
```

**Secure the credentials file:**

```bash
chmod 600 ~/.patchmon-credentials.conf
```

**Test PatchMon connectivity:**

```bash
cd ~/.openclaw/workspace/skills/linux-patcher
scripts/patchmon-query.sh
```

### Step 5: Test the Setup

#### Test 1: Host-Only Update (Dry-Run)

```bash
cd ~/.openclaw/workspace/skills/linux-patcher

# Test on one host first
DRY_RUN=true scripts/patch-host-only.sh admin@webserver.example.com
```

#### Test 2: Full Update (Dry-Run with Docker)

```bash
# Test with Docker path auto-detection
DRY_RUN=true scripts/patch-host-full.sh admin@webserver.example.com

# Or specify Docker path
DRY_RUN=true scripts/patch-host-full.sh admin@webserver.example.com /opt/docker
```

#### Test 3: Automatic Mode (Dry-Run via PatchMon)

```bash
# Queries PatchMon, detects hosts, but doesn't apply changes
scripts/patch-auto.sh --dry-run
```

#### Test 4: Apply Real Updates (Single Host)

```bash
# Remove DRY_RUN flag to actually apply updates
scripts/patch-host-only.sh admin@webserver.example.com
```

### Step 6: Verify Results

After first real update:

1. **SSH into the updated host:**
   ```bash
   ssh admin@webserver.example.com
   ```

2. **Check update logs:**
   ```bash
   # Ubuntu/Debian
   tail -100 /var/log/apt/history.log
   
   # RHEL/CentOS
   tail -100 /var/log/yum.log  # or dnf.log
   
   # SUSE
   tail -100 /var/log/zypper.log
   ```

3. **Verify Docker containers (if applicable):**
   ```bash
   docker ps
   docker compose ps
   docker logs container-name
   ```

4. **Check for reboot requirement:**
   ```bash
   # Ubuntu/Debian
   [ -f /var/run/reboot-required ] && echo "Reboot needed" || echo "No reboot needed"
   
   # Any distro - check kernel
   uname -r  # Running kernel
   ls -t /boot/vmlinuz-* | head -n1  # Latest installed
   ```

## Security Best Practices

### 1. Principle of Least Privilege

✅ **DO:**
- Create separate user for patching (e.g., `patchbot`)
- Grant sudo only for specific commands
- Use sudoers.d files (easier to manage)
- Set file permissions to 0440

❌ **DON'T:**
- Use `NOPASSWD: ALL` (grants too much access)
- Share SSH keys between users
- Run patches as root directly

### 2. SSH Key Protection

✅ **DO:**
- Use passphrase-protected SSH keys when possible
- Store keys with permissions 0600
- Use dedicated keys for automation
- Rotate keys periodically
- Use SSH agent for passphrase management

❌ **DON'T:**
- Share private keys
- Store keys in version control
- Use the same key for multiple purposes

### 3. PatchMon Credentials

✅ **DO:**
- Store credentials in `~/.patchmon-credentials.conf` with 0600 permissions
- Use strong, unique password
- Rotate passwords regularly
- Use HTTPS for PatchMon URL

❌ **DON'T:**
- Hardcode credentials in scripts
- Share credentials file
- Use weak passwords
- Access PatchMon over HTTP

### 4. Network Security

✅ **DO:**
- Use firewall rules to restrict SSH access
- Use VPN for remote patching
- Enable SSH key-only authentication
- Disable password authentication for SSH

❌ **DON'T:**
- Expose SSH to public internet without restrictions
- Use default SSH port without firewall
- Allow password authentication

### 5. Audit and Monitoring

✅ **DO:**
- Review `/var/log/auth.log` regularly
- Monitor sudo usage
- Enable PatchMon agents for tracking
- Set up alerts for failed updates
- Keep update logs

❌ **DON'T:**
- Ignore failed login attempts
- Skip log reviews
- Disable auditing

## Troubleshooting Setup

### Issue: SSH Key Authentication Not Working

**Symptoms:**
- Password prompts appear
- "Permission denied (publickey)" errors

**Solutions:**
```bash
# 1. Verify key is added to target host
ssh admin@target "cat ~/.ssh/authorized_keys"

# 2. Check SSH key permissions
ls -la ~/.ssh/id_openclaw
chmod 600 ~/.ssh/id_openclaw  # Fix if needed

# 3. Check target host SSH config
ssh admin@target "grep -E '(PubkeyAuthentication|PasswordAuthentication)' /etc/ssh/sshd_config"

# 4. Enable SSH debugging
ssh -vvv admin@target
```

### Issue: Sudo Still Asking for Password

**Symptoms:**
- "sudo: a password is required" errors
- Updates fail with permission denied

**Solutions:**
```bash
# 1. Verify sudoers file exists and is valid
ssh admin@target "sudo visudo -c -f /etc/sudoers.d/linux-patcher"

# 2. Check file permissions
ssh admin@target "ls -la /etc/sudoers.d/linux-patcher"
# Should be: -r--r----- root root

# 3. Test specific command
ssh admin@target "sudo apt update"  # Should not prompt

# 4. Check sudo logs for errors
ssh admin@target "sudo grep sudo /var/log/auth.log | tail -20"
```

### Issue: PatchMon Connection Failed

**Symptoms:**
- "Failed to authenticate with PatchMon"
- Connection timeout errors

**Solutions:**
```bash
# 1. Test PatchMon connectivity
curl -k https://patchmon.example.com/api/health

# 2. Verify credentials
cat ~/.patchmon-credentials.conf

# 3. Test authentication manually
curl -k -X POST https://patchmon.example.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user","password":"pass"}'

# 4. Check firewall rules
telnet patchmon.example.com 443
```

### Issue: Docker Detection Fails

**Symptoms:**
- "Docker Compose not found"
- Auto-detection fails

**Solutions:**
```bash
# 1. Verify Docker is installed
ssh admin@target "command -v docker"

# 2. Check Docker Compose file exists
ssh admin@target "find /home /opt /srv -name docker-compose.yml 2>/dev/null"

# 3. Specify path manually
scripts/patch-host-full.sh admin@target /full/path/to/docker

# 4. Check permissions
ssh admin@target "ls -la /path/to/docker/docker-compose.yml"
```

## Next Steps

After successful setup:

1. **Schedule automated updates:**
   ```bash
   cron add --name "Nightly Patching" \
     --schedule "0 2 * * *" \
     --task "cd ~/.openclaw/workspace/skills/linux-patcher && scripts/patch-auto.sh"
   ```

2. **Set up notifications:**
   - Configure PatchMon alerts
   - Add Telegram/Discord webhooks
   - Monitor cron job logs

3. **Document your infrastructure:**
   - Create host inventory
   - Note Docker paths
   - Track update schedules

4. **Test disaster recovery:**
   - Practice rolling back updates
   - Document manual procedures
   - Test backup restoration

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review skill logs
3. Test each component individually
4. Read SKILL.md for detailed documentation
5. Ask OpenClaw: "Help me troubleshoot linux-patcher skill"

### WORKFLOWS.md

# Linux Patcher - Workflow Diagrams

Visual representation of how the Linux Patcher skill operates.

## Overview: Automatic Mode (Recommended)

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interaction                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌─────────────────────────────────────────┐
        │  Ask OpenClaw: "Update my servers"      │
        └─────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              Linux Patcher Skill Activated                  │
│                  (patch-auto.sh)                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 1: Query PatchMon API            │
        │  • Authenticate with credentials       │
        │  • Get list of hosts needing updates   │
        │  • Parse host details (user, paths)    │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Any hosts need updates?                │
        └────────────────────────────────────────┘
                    │                   │
            ┌───────┴───────┐           │
            │ YES           │ NO        │
            │               └───────────┘
            ▼                           │
  ┌─────────────────────┐              │
  │  Step 2: For Each   │              │
  │  Host That Needs    │              │
  │  Updates            │              │
  └─────────────────────┘              │
            │                           │
            ▼                           │
  ┌─────────────────────┐              │
  │  Detect OS:         │              │
  │  Ubuntu/Debian      │              │
  │  RHEL/Rocky/Alma    │              │
  │  Amazon Linux       │              │
  │  CentOS/SUSE        │              │
  └─────────────────────┘              │
            │                           │
            ▼                           │
  ┌─────────────────────┐              │
  │  Docker Installed?  │              │
  └─────────────────────┘              │
      │           │                     │
  ┌───┴───┐   ┌───┴───┐                │
  │ YES   │   │ NO    │                │
  └───┬───┘   └───┬───┘                │
      │           │                     │
      ▼           │                     │
  ┌────────────┐  │                     │
  │ --skip-    │  │                     │
  │ docker     │  │                     │
  │ flag?      │  │                     │
  └────────────┘  │                     │
      │     │     │                     │
  ┌───┴───┐ │     │                     │
  │ YES   │ │ NO  │                     │
  └───┬───┘ │     │                     │
      │     ▼     │                     │
      │  ┌─────────────────┐            │
      │  │ Find Docker     │            │
      │  │ Compose Path    │            │
      │  └─────────────────┘            │
      │     │                            │
      │     ▼                            │
      │  ┌─────────────────┐            │
      │  │ Path Found?     │            │
      │  └─────────────────┘            │
      │     │         │                 │
      │  ┌──┴──┐   ┌──┴──┐             │
      │  │ YES │   │ NO  │             │
      │  └──┬──┘   └──┬──┘             │
      │     │         │                 │
      │     ▼         │                 │
      │  ┌─────────────────────┐       │
      │  │  FULL UPDATE        │       │
      │  │  • apt/yum update   │       │
      │  │  • apt/yum upgrade  │       │
      │  │  • docker prune     │       │
      │  │  • docker pull      │       │
      │  │  • compose up -d    │       │
      │  └─────────────────────┘       │
      │          │                      │
      └──────────┼──────────────────────┘
                 ▼
      ┌─────────────────────┐
      │  HOST-ONLY UPDATE   │
      │  • apt/yum update   │
      │  • apt/yum upgrade  │
      │  • apt/yum autoremove│
      └─────────────────────┘
                 │
                 ▼
      ┌─────────────────────┐
      │  Check Reboot Status│
      └─────────────────────┘
                 │
                 ▼
      ┌─────────────────────┐
      │  Report Results     │
      │  • Success/Failure  │
      │  • Packages updated │
      │  • Reboot needed?   │
      └─────────────────────┘
                 │
                 ▼
      ┌─────────────────────┐
      │  Next Host?         │
      └─────────────────────┘
          │           │
      ┌───┴───┐   ┌───┴───┐
      │ YES   │   │ NO    │
      └───┬───┘   └───┬───┘
          │           │
          │           ▼
          │  ┌─────────────────────┐
          │  │  Summary Report     │
          │  │  • Total hosts      │
          │  │  • Successful       │
          │  │  • Failed           │
          │  └─────────────────────┘
          │           │
          └───────────┘
                      ▼
                ┌─────────┐
                │  Done   │
                └─────────┘
```

## Manual Mode: Single Host Update

```
┌─────────────────────────────────────────────────────────────┐
│  User runs: scripts/patch-host-only.sh admin@webserver      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  SSH to webserver as admin             │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Detect OS Distribution                │
        │  (detect-os.sh)                        │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Select Package Manager:               │
        │  • apt (Ubuntu/Debian)                 │
        │  • yum/dnf (RHEL/CentOS/Rocky/Alma)   │
        │  • zypper (SUSE)                       │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Execute Updates:                      │
        │  1. sudo {pkg_manager} update          │
        │  2. sudo {pkg_manager} upgrade -y      │
        │  3. sudo {pkg_manager} autoremove -y   │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Check if Reboot Needed                │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Report Results to User                │
        └────────────────────────────────────────┘
```

## OS Detection Logic

```
┌─────────────────────────────────────────────────────────────┐
│  SSH to Target Host                                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Read: cat /etc/os-release             │
        │  Parse: ID field                       │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Match Distribution ID:                │
        └────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┬───────────┬──────────┐
        │           │           │           │          │
        ▼           ▼           ▼           ▼          ▼
  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
  │ ubuntu   │ │ rhel     │ │ amzn     │ │ centos   │ │ suse     │
  │ debian   │ │ rocky    │ │ amazon   │ │          │ │ opensuse │
  │          │ │ almalinux│ │          │ │          │ │          │
  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘
        │           │           │           │          │
        ▼           ▼           ▼           ▼          ▼
  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
  │   apt    │ │ Check:   │ │ Check:   │ │ Check:   │ │ zypper   │
  │          │ │ dnf or   │ │ dnf or   │ │ dnf or   │ │          │
  │          │ │ yum      │ │ yum      │ │ yum      │ │          │
  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘
        │           │           │           │          │
        └───────────┴───────────┴───────────┴──────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Return Package Manager Commands:      │
        │  • UPDATE_CMD                          │
        │  • UPGRADE_CMD                         │
        │  • AUTOREMOVE_CMD                      │
        │  • TESTED flag (true/false)           │
        └────────────────────────────────────────┘
```

## Docker Detection & Full Update Flow

```
┌─────────────────────────────────────────────────────────────┐
│  patch-host-full.sh admin@webserver /opt/docker             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Docker Path Provided?                 │
        └────────────────────────────────────────┘
                    │           │
                ┌───┴───┐   ┌───┴───┐
                │ YES   │   │ NO    │
                └───┬───┘   └───┬───┘
                    │           │
                    │           ▼
                    │  ┌────────────────────────────┐
                    │  │  Search Common Paths:      │
                    │  │  • /home/user/Docker       │
                    │  │  • /opt/docker             │
                    │  │  • /srv/docker             │
                    │  │  • $HOME/Docker            │
                    │  └────────────────────────────┘
                    │           │
                    │           ▼
                    │  ┌────────────────────────────┐
                    │  │  docker-compose.yml found? │
                    │  └────────────────────────────┘
                    │       │           │
                    │   ┌───┴───┐   ┌───┴───┐
                    │   │ YES   │   │ NO    │
                    │   └───┬───┘   └───┬───┘
                    │       │           │
                    │       │           ▼
                    │       │  ┌────────────────┐
                    │       │  │  ERROR: Path   │
                    │       │  │  not found     │
                    │       │  └────────────────┘
                    │       │
                    └───────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 1: Update System Packages        │
        │  (same as host-only mode)              │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 2: Docker Cleanup                │
        │  sudo docker system prune -af          │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 3: Pull Individual Images        │
        │  For each image in `docker images`:    │
        │  sudo docker pull image:tag            │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 4: Pull Compose Images           │
        │  cd /docker/path                       │
        │  sudo docker compose pull              │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Step 5: Recreate Containers           │
        │  sudo docker compose up -d             │
        │  (Recreates only changed containers)   │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Check Reboot Status                   │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Report Results                        │
        └────────────────────────────────────────┘
```

## PatchMon Integration Flow

```
┌─────────────────────────────────────────────────────────────┐
│  User: "Update my servers"                                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Load PatchMon Credentials             │
        │  ~/.patchmon-credentials.conf          │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  POST /api/auth/login                  │
        │  {username, password}                  │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Receive JWT Token                     │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  GET /api/v1/dashboard/hosts           │
        │  Authorization: Bearer {token}         │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Parse Response:                       │
        │  [{                                    │
        │    hostname: "webserver",              │
        │    needsUpdates: true,                 │
        │    outdatedPackages: 26,               │
        │    securityUpdates: 9,                 │
        │    sshUser: "admin",                   │
        │    dockerPath: "/opt/docker"           │
        │  }, ...]                               │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Filter: Only hosts with               │
        │  needsUpdates == true OR               │
        │  outdatedPackages > 0                  │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Generate Temporary Config             │
        │  HOSTS=(                               │
        │    "webserver,admin,/opt/docker"       │
        │    "database,root,/srv/docker"         │
        │  )                                     │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Process Each Host                     │
        │  (Follow Automatic Mode workflow)      │
        └────────────────────────────────────────┘
```

## Error Handling Flow

```
                ┌────────────────┐
                │  Execute Step  │
                └────────────────┘
                        │
                        ▼
                ┌────────────────┐
                │  Success?      │
                └────────────────┘
                    │       │
            ┌───────┴───┐   │
            │ YES       │ NO│
            └───┬───────┘   │
                │           │
                ▼           ▼
    ┌────────────────┐  ┌──────────────────────┐
    │  Continue to   │  │  Is step critical?   │
    │  next step     │  └──────────────────────┘
    └────────────────┘          │       │
                            ┌───┴───┐   │
                            │ YES   │ NO│
                            └───┬───┘   │
                                │       │
                                ▼       ▼
                    ┌────────────────┐  ┌──────────────────┐
                    │  Log error     │  │  Log warning     │
                    │  Stop updates  │  │  Continue        │
                    │  Report failure│  │                  │
                    └────────────────┘  └──────────────────┘
                                │               │
                                ▼               ▼
                    ┌────────────────────────────────┐
                    │  Add to Failed Hosts List      │
                    └────────────────────────────────┘
                                │
                                ▼
                    ┌────────────────────────────────┐
                    │  Continue with Next Host?      │
                    └────────────────────────────────┘
                            │           │
                        ┌───┴───┐   ┌───┴───┐
                        │ YES   │   │ NO    │
                        └───┬───┘   └───┬───┘
                            │           │
                            ▼           ▼
                    ┌───────────────────────┐
                    │  Final Summary Report │
                    └───────────────────────┘
```

## Security Flow: Sudo Execution

```
┌─────────────────────────────────────────────────────────────┐
│  OpenClaw wants to run: apt upgrade                         │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  SSH to target host with key auth      │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Execute: sudo apt upgrade -y          │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Sudo checks /etc/sudoers.d/           │
        │  linux-patcher                         │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Is command in NOPASSWD list?          │
        └────────────────────────────────────────┘
                    │           │
                ┌───┴───┐   ┌───┴───┐
                │ YES   │   │ NO    │
                └───┬───┘   └───┬───┘
                    │           │
                    ▼           ▼
    ┌──────────────────────┐  ┌──────────────────────┐
    │  Execute command     │  │  Request password    │
    │  without password    │  │  (Will fail for SSH) │
    └──────────────────────┘  └──────────────────────┘
                    │                   │
                    ▼                   ▼
    ┌──────────────────────┐  ┌──────────────────────┐
    │  Command runs        │  │  ERROR: Permission   │
    │  Return output       │  │  denied              │
    └──────────────────────┘  └──────────────────────┘
```

## Legend

```
┌─────┐
│ Box │  = Process or Action
└─────┘

    │
    ▼      = Flow direction

┌───┴───┐
│ YES/NO│  = Decision point
└───┬───┘
```

## Dry-Run Mode

When `DRY_RUN=true` or `--dry-run` flag is used:

```
┌─────────────────────────────────────────────────────────────┐
│  User runs with --dry-run flag                              │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Detect OS (normal)                    │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Detect Docker (normal)                │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  Display what WOULD be executed:       │
        │  • apt update                          │
        │  • apt upgrade -y                      │
        │  • docker prune -af                    │
        │  • docker compose up -d                │
        └────────────────────────────────────────┘
                            │
                            ▼
        ┌────────────────────────────────────────┐
        │  EXIT - No changes made                │
        └────────────────────────────────────────┘
```

All commands are shown but **not executed** in dry-run mode. This allows safe testing of configuration and detection logic without making any changes to systems.

### references/patchmon-setup.md

# PatchMon Integration Guide

PatchMon is an open-source Linux patch monitoring dashboard that provides:

- Web-based UI for viewing update status across all hosts
- Per-host package tracking and history
- Security update highlighting
- Automated update scheduling
- Update history and audit logs

## Installation

### Docker Compose (Recommended)

Create `/opt/patchmon/docker-compose.yml`:

```yaml
version: '3.8'

services:
  patchmon-database:
    image: postgres:17
    container_name: patchmon-database
    restart: always
    environment:
      POSTGRES_DB: patchmon_db
      POSTGRES_USER: patchmon_user
      POSTGRES_PASSWORD: ${PATCHMON_DB_PASSWORD}
    volumes:
      - patchmon-postgres:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U patchmon_user -d patchmon_db"]
      interval: 10s
      timeout: 5s
      retries: 5

  patchmon-redis:
    image: redis:7
    container_name: patchmon-redis
    restart: always
    command: redis-server --requirepass ${PATCHMON_REDIS_PASSWORD}
    volumes:
      - patchmon-redis:/data
    healthcheck:
      test: ["CMD", "redis-cli", "-a", "${PATCHMON_REDIS_PASSWORD}", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  patchmon-backend:
    image: ghcr.io/patchmon/patchmon-backend:latest
    container_name: patchmon-backend
    restart: always
    environment:
      DATABASE_URL: postgresql://patchmon_user:${PATCHMON_DB_PASSWORD}@patchmon-database:5432/patchmon_db
      REDIS_HOST: patchmon-redis
      REDIS_PORT: 6379
      REDIS_PASSWORD: ${PATCHMON_REDIS_PASSWORD}
      JWT_SECRET: ${PATCHMON_JWT_SECRET}
      JWT_EXPIRES_IN: 1h
      JWT_REFRESH_EXPIRES_IN: 7d
      PORT: 3001
    volumes:
      - patchmon-agent-files:/app/agent-files
    depends_on:
      patchmon-database:
        condition: service_healthy
      patchmon-redis:
        condition: service_healthy

  patchmon-frontend:
    image: ghcr.io/patchmon/patchmon-frontend:latest
    container_name: patchmon-frontend
    restart: always
    ports:
      - "3000:3000"
    environment:
      BACKEND_HOST: patchmon-backend
      BACKEND_PORT: 3001
    depends_on:
      - patchmon-backend

volumes:
  patchmon-postgres:
  patchmon-redis:
  patchmon-agent-files:
```

Create `.env` file:

```bash
# Generate secure passwords:
# openssl rand -base64 32

PATCHMON_DB_PASSWORD=<generate-secure-password>
PATCHMON_REDIS_PASSWORD=<generate-secure-password>
PATCHMON_JWT_SECRET=<generate-secure-password>
```

Start PatchMon:

```bash
cd /opt/patchmon
docker compose up -d
```

Access at: `http://localhost:3000`

## Agent Installation

Install PatchMon agent on each monitored host:

```bash
curl -sSL https://raw.githubusercontent.com/PatchMon/PatchMon/main/agent/install.sh | sudo bash
```

Configure agent (`/etc/patchmon/config.yml`):

```yaml
server:
  url: "http://patchmon-server:3001"
  api_key: "your-api-key-from-web-ui"

reporting:
  interval: 3600  # Report every hour
  report_offset: 300  # Stagger by 5 minutes

features:
  auto_update: true  # Auto-update agent itself
  docker: true       # Enable Docker monitoring
```

Start agent:

```bash
sudo systemctl enable patchmon-agent
sudo systemctl start patchmon-agent
```

## Web Dashboard Usage

### View Update Status

1. Log into PatchMon UI
2. Navigate to **Dashboard**
3. View summary cards:
   - Total Hosts
   - Needs Updating
   - Outdated Packages
   - Security Updates

### View Host Details

1. Navigate to **Hosts**
2. Click on a hostname
3. View:
   - Outdated packages list
   - Security updates
   - Update history
   - Reboot requirements

### Schedule Updates

1. Navigate to **Jobs** → **Create Job**
2. Configure:
   - Target hosts or groups
   - Update type (packages only / full)
   - Schedule (cron expression)
   - Notification settings
3. Save and enable

## Integration with Linux Patcher Skill

PatchMon and this skill complement each other:

**PatchMon provides:**
- Visual dashboard
- Update tracking
- Scheduled automated updates
- Web UI for non-technical users

**Linux Patcher skill provides:**
- OpenClaw integration
- Ad-hoc updates via chat
- Flexible scripting
- Custom workflows

### Recommended Setup

1. **Install PatchMon** for monitoring and dashboard
2. **Use PatchMon agents** for automated scheduled updates
3. **Use Linux Patcher skill** for manual/urgent updates via OpenClaw

Example workflow:
- PatchMon runs nightly updates automatically
- User asks OpenClaw: "Update webserver immediately"
- OpenClaw uses Linux Patcher skill for instant update
- Both systems log to PatchMon dashboard

## API Access (Advanced)

Query PatchMon programmatically:

```bash
# Get authentication token
TOKEN=$(curl -X POST https://patchmon.example.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"your-password"}' \
  | jq -r '.token')

# List hosts needing updates
curl https://patchmon.example.com/api/v1/dashboard/hosts \
  -H "Authorization: Bearer $TOKEN" \
  | jq '.[] | select(.needsUpdates == true)'

# Get outdated packages for a host
curl https://patchmon.example.com/api/v1/dashboard/hosts/HOST_ID/packages \
  -H "Authorization: Bearer $TOKEN" \
  | jq '.outdated'
```

## Resources

- **Official Documentation:** https://docs.patchmon.net
- **GitHub Repository:** https://github.com/PatchMon/PatchMon
- **Discord Community:** https://patchmon.net/discord
- **Reddit Community:** https://reddit.com/r/patchmon

## Security Considerations

- **Use HTTPS** for production deployments (configure reverse proxy)
- **Restrict API access** with firewall rules
- **Rotate JWT secrets** regularly
- **Use strong passwords** for database and Redis
- **Limit agent permissions** to necessary commands only
- **Monitor PatchMon logs** for suspicious activity


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jgm2025",
  "slug": "linux-patcher",
  "displayName": "Linux Patcher",
  "latest": {
    "version": "3.0.2",
    "publishedAt": 1770320583384,
    "commit": "https://github.com/openclaw/skills/commit/c29a0792884f01ba0fa243510f997c368063e7ff"
  },
  "history": []
}
```

### scripts/detect-os.sh

```shell
#!/bin/bash
# detect-os.sh - Detect Linux distribution and return package manager info
# Usage: eval "$(./detect-os.sh user@hostname)"
# Returns: PKG_MANAGER, UPDATE_CMD, UPGRADE_CMD, AUTOREMOVE_CMD

set -e

if [ $# -lt 1 ]; then
    echo "Usage: $0 user@hostname"
    exit 1
fi

HOST="$1"

# Detect OS
OS_INFO=$(ssh "$HOST" "cat /etc/os-release 2>/dev/null || cat /etc/redhat-release 2>/dev/null || echo 'ID=unknown'")

# Parse distribution ID
DISTRO=$(echo "$OS_INFO" | grep -oP '(?<=^ID=).+' | tr -d '"' | head -n1)

case "$DISTRO" in
    ubuntu|debian)
        echo "PKG_MANAGER=apt"
        echo "UPDATE_CMD='apt update'"
        echo "UPGRADE_CMD='apt upgrade -y'"
        echo "AUTOREMOVE_CMD='apt autoremove -y'"
        echo "DISTRO_NAME='$DISTRO'"
        echo "TESTED=true"
        ;;
    amzn|amazon)
        # Amazon Linux 2023 uses dnf, AL2 uses yum
        if ssh "$HOST" "command -v dnf >/dev/null 2>&1"; then
            echo "PKG_MANAGER=dnf"
            echo "UPDATE_CMD='dnf check-update || true'"
            echo "UPGRADE_CMD='dnf update -y'"
            echo "AUTOREMOVE_CMD='dnf autoremove -y'"
        else
            echo "PKG_MANAGER=yum"
            echo "UPDATE_CMD='yum check-update || true'"
            echo "UPGRADE_CMD='yum update -y'"
            echo "AUTOREMOVE_CMD='yum autoremove -y'"
        fi
        echo "DISTRO_NAME='Amazon Linux'"
        echo "TESTED=false"
        ;;
    rhel|rocky|almalinux|alma)
        # RHEL 8+ uses dnf, older uses yum
        if ssh "$HOST" "command -v dnf >/dev/null 2>&1"; then
            echo "PKG_MANAGER=dnf"
            echo "UPDATE_CMD='dnf check-update || true'"
            echo "UPGRADE_CMD='dnf update -y'"
            echo "AUTOREMOVE_CMD='dnf autoremove -y'"
        else
            echo "PKG_MANAGER=yum"
            echo "UPDATE_CMD='yum check-update || true'"
            echo "UPGRADE_CMD='yum update -y'"
            echo "AUTOREMOVE_CMD='yum autoremove -y'"
        fi
        echo "DISTRO_NAME='$DISTRO'"
        echo "TESTED=false"
        ;;
    centos)
        # CentOS 8+ uses dnf, older uses yum
        if ssh "$HOST" "command -v dnf >/dev/null 2>&1"; then
            echo "PKG_MANAGER=dnf"
            echo "UPDATE_CMD='dnf check-update || true'"
            echo "UPGRADE_CMD='dnf update -y'"
            echo "AUTOREMOVE_CMD='dnf autoremove -y'"
        else
            echo "PKG_MANAGER=yum"
            echo "UPDATE_CMD='yum check-update || true'"
            echo "UPGRADE_CMD='yum update -y'"
            echo "AUTOREMOVE_CMD='yum autoremove -y'"
        fi
        echo "DISTRO_NAME='CentOS'"
        echo "TESTED=false"
        ;;
    sles|suse|opensuse*)
        echo "PKG_MANAGER=zypper"
        echo "UPDATE_CMD='zypper refresh'"
        echo "UPGRADE_CMD='zypper update -y'"
        echo "AUTOREMOVE_CMD='zypper packages --unneeded | xargs -r zypper remove -y'"
        echo "DISTRO_NAME='SUSE'"
        echo "TESTED=false"
        ;;
    *)
        echo "ERROR: Unsupported distribution: $DISTRO" >&2
        echo "DISTRO_NAME='$DISTRO'"
        echo "TESTED=false"
        exit 1
        ;;
esac
```

### scripts/patch-auto.sh

```shell
#!/bin/bash
# patch-auto.sh - Automatically patch hosts based on PatchMon
# Usage: ./patch-auto.sh [--skip-docker] [--dry-run]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Parse arguments
SKIP_DOCKER="false"
DRY_RUN="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        --skip-docker)
            SKIP_DOCKER="true"
            shift
            ;;
        --dry-run)
            DRY_RUN="true"
            shift
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [--skip-docker] [--dry-run]"
            exit 1
            ;;
    esac
done

echo "========================================="
echo "Linux Patcher - Automatic Mode"
echo "========================================="
echo "Skip Docker: $SKIP_DOCKER"
echo "Dry Run: $DRY_RUN"
echo ""

# Step 1: Query PatchMon for hosts needing updates
echo "Step 1/3: Querying PatchMon..."
TEMP_CONFIG=$(mktemp)
if ! "$SCRIPT_DIR/patchmon-query.sh" --output-config "$TEMP_CONFIG"; then
    echo "ERROR: Failed to query PatchMon"
    rm -f "$TEMP_CONFIG"
    exit 1
fi

echo ""

# Check if any hosts need updates
if [ ! -f "$TEMP_CONFIG" ] || ! grep -q "HOSTS=(" "$TEMP_CONFIG"; then
    echo "✓ No hosts need updates (all up to date)"
    rm -f "$TEMP_CONFIG"
    exit 0
fi

# Step 2: Load config and process each host
echo "Step 2/3: Loading host list..."
source "$TEMP_CONFIG"

if [ ${#HOSTS[@]} -eq 0 ]; then
    echo "✓ No hosts need updates"
    rm -f "$TEMP_CONFIG"
    exit 0
fi

echo "Found ${#HOSTS[@]} host(s) to update"
echo ""

# Step 3: Patch each host
echo "Step 3/3: Patching hosts..."
echo ""

SUCCESS_COUNT=0
FAIL_COUNT=0
FAILED_HOSTS=()

for host_entry in "${HOSTS[@]}"; do
    # Parse host entry: hostname,user,docker_path
    IFS=',' read -r hostname ssh_user docker_path <<< "$host_entry"
    
    # Build SSH target
    if [ -n "$ssh_user" ]; then
        SSH_TARGET="$ssh_user@$hostname"
    else
        SSH_TARGET="$hostname"
    fi
    
    echo "Processing: $SSH_TARGET"
    echo "---"
    
    # Detect Docker if not specified
    HAS_DOCKER="false"
    if [ "$SKIP_DOCKER" = "false" ]; then
        echo "Checking for Docker..."
        if ssh "$SSH_TARGET" "command -v docker >/dev/null 2>&1"; then
            HAS_DOCKER="true"
            echo "✓ Docker detected"
            
            # Try to find docker-compose.yml if path not specified
            if [ -z "$docker_path" ]; then
                echo "Auto-detecting Docker Compose path..."
                docker_path=$(ssh "$SSH_TARGET" "
                    for path in \
                        /home/$ssh_user/Docker \
                        /home/$ssh_user/docker \
                        /opt/docker \
                        /srv/docker \
                        \$HOME/Docker \
                        \$HOME/docker; do
                        if [ -f \$path/docker-compose.yml ]; then
                            echo \$path
                            exit 0
                        fi
                    done
                " 2>/dev/null || echo "")
                
                if [ -n "$docker_path" ]; then
                    echo "✓ Found Docker Compose at: $docker_path"
                else
                    echo "⚠ Docker Compose not found (will skip Docker updates)"
                    HAS_DOCKER="false"
                fi
            fi
        else
            echo "Docker not installed (host-only mode)"
        fi
    else
        echo "Docker updates disabled by --skip-docker flag"
    fi
    
    echo ""
    
    # Execute update based on Docker detection
    if [ "$HAS_DOCKER" = "true" ] && [ -n "$docker_path" ]; then
        if DRY_RUN="$DRY_RUN" "$SCRIPT_DIR/patch-host-full.sh" "$SSH_TARGET" "$docker_path"; then
            ((SUCCESS_COUNT++))
            echo "✓ Full update successful"
        else
            ((FAIL_COUNT++))
            FAILED_HOSTS+=("$SSH_TARGET")
            echo "✗ Full update failed"
        fi
    else
        if DRY_RUN="$DRY_RUN" "$SCRIPT_DIR/patch-host-only.sh" "$SSH_TARGET"; then
            ((SUCCESS_COUNT++))
            echo "✓ Host-only update successful"
        else
            ((FAIL_COUNT++))
            FAILED_HOSTS+=("$SSH_TARGET")
            echo "✗ Host-only update failed"
        fi
    fi
    
    echo ""
done

# Cleanup
rm -f "$TEMP_CONFIG"

# Summary
echo "========================================="
echo "Automatic Update Summary"
echo "========================================="
echo "Total hosts: ${#HOSTS[@]}"
echo "Successful: $SUCCESS_COUNT"
echo "Failed: $FAIL_COUNT"

if [ $FAIL_COUNT -gt 0 ]; then
    echo ""
    echo "Failed hosts:"
    for failed_host in "${FAILED_HOSTS[@]}"; do
        echo "  - $failed_host"
    done
    exit 1
fi

echo ""
echo "✓ All hosts updated successfully"
```

### scripts/patch-host-full.sh

```shell
#!/bin/bash
# patch-host-full.sh - Update Linux packages AND Docker containers
# Usage: ./patch-host-full.sh user@hostname [/docker/path]

set -e

if [ $# -lt 1 ]; then
    echo "Usage: $0 user@hostname [/docker/path]"
    echo "Example: $0 admin@webserver.example.com"
    echo "Example: $0 admin@webserver.example.com /home/admin/docker"
    exit 1
fi

HOST="$1"
DOCKER_PATH="${2:-}"
DRY_RUN="${DRY_RUN:-false}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "========================================="
echo "Linux Patcher - Full Update Mode"
echo "========================================="
echo "Target: $HOST"
echo "Docker Path: ${DOCKER_PATH:-<auto-detect>}"
echo "Dry Run: $DRY_RUN"
echo ""

# Detect OS and get package manager commands
echo "Detecting Linux distribution..."
eval "$("$SCRIPT_DIR/detect-os.sh" "$HOST")"

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to detect OS on $HOST"
    exit 1
fi

echo "✓ Detected: $DISTRO_NAME ($PKG_MANAGER)"

if [ "$TESTED" = "false" ]; then
    echo ""
    echo "⚠ WARNING: $DISTRO_NAME support is UNTESTED"
    echo "  Only Ubuntu has been tested end-to-end"
    echo "  Update commands for $DISTRO_NAME are based on documentation"
    echo "  Proceed with caution and verify results"
    echo ""
fi

# Auto-detect Docker path if not provided
if [ -z "$DOCKER_PATH" ]; then
    echo "Auto-detecting Docker Compose location..."
    
    # Get SSH user from HOST string
    SSH_USER=$(echo "$HOST" | cut -d'@' -f1)
    
    # Try common locations
    SEARCH_PATHS=(
        "/home/$SSH_USER/Docker"
        "/home/$SSH_USER/docker"
        "/opt/docker"
        "/srv/docker"
        "\$HOME/Docker"
        "\$HOME/docker"
    )
    
    for path in "${SEARCH_PATHS[@]}"; do
        if ssh "$HOST" "[ -f $path/docker-compose.yml ]" 2>/dev/null; then
            DOCKER_PATH="$path"
            echo "✓ Found Docker Compose at: $DOCKER_PATH"
            break
        fi
    done
    
    if [ -z "$DOCKER_PATH" ]; then
        echo "ERROR: Could not auto-detect Docker Compose location"
        echo "Please specify path: $0 $HOST /path/to/docker"
        exit 1
    fi
fi

if [ "$DRY_RUN" = "true" ]; then
    echo ""
    echo "[DRY RUN] Would execute the following updates:"
    echo "  1. $UPDATE_CMD && $UPGRADE_CMD && $AUTOREMOVE_CMD"
    echo "  2. docker system prune -af"
    echo "  3. docker pull all images from compose file"
    echo "  4. docker compose pull"
    echo "  5. docker compose up -d"
    echo ""
    echo "Set DRY_RUN=false to apply changes"
    exit 0
fi

echo ""
echo "Step 1/5: Updating system packages..."
ssh "$HOST" "sudo $UPDATE_CMD && sudo $UPGRADE_CMD && sudo $AUTOREMOVE_CMD" || {
    echo "ERROR: Failed to update packages on $HOST"
    exit 1
}

echo "Step 2/5: Cleaning Docker cache..."
ssh "$HOST" "sudo docker system prune -af" || {
    echo "WARNING: Docker cleanup failed (continuing anyway)"
}

echo "Step 3/5: Pulling updated Docker images..."
ssh "$HOST" "cd $DOCKER_PATH && sudo docker images --format '{{.Repository}}:{{.Tag}}' | grep -v '<none>' | xargs -r -L1 sudo docker pull" || {
    echo "WARNING: Some image pulls failed (continuing anyway)"
}

echo "Step 4/5: Pulling compose images..."
ssh "$HOST" "cd $DOCKER_PATH && sudo docker compose pull" || {
    echo "ERROR: Docker compose pull failed on $HOST"
    exit 1
}

echo "Step 5/5: Recreating containers..."
ssh "$HOST" "cd $DOCKER_PATH && sudo docker compose up -d" || {
    echo "ERROR: Docker compose up failed on $HOST"
    exit 1
}

echo ""
echo "✓ Full update complete on $HOST"
echo ""

# Check for reboot requirement
echo "Checking if reboot is required..."
if ssh "$HOST" "[ -f /var/run/reboot-required ]" 2>/dev/null; then
    echo "⚠ REBOOT REQUIRED (Kernel or critical libraries updated)"
elif ssh "$HOST" "[ -f /boot/vmlinuz-\$(uname -r) ]" 2>/dev/null; then
    RUNNING_KERNEL=$(ssh "$HOST" "uname -r")
    LATEST_KERNEL=$(ssh "$HOST" "ls -t /boot/vmlinuz-* 2>/dev/null | head -n1 | sed 's|/boot/vmlinuz-||'")
    if [ "$RUNNING_KERNEL" != "$LATEST_KERNEL" ]; then
        echo "⚠ REBOOT RECOMMENDED (Kernel updated: $RUNNING_KERNEL → $LATEST_KERNEL)"
    else
        echo "✓ No reboot required"
    fi
else
    echo "ℹ Could not determine reboot status (check manually if kernel was updated)"
fi
```

### scripts/patch-host-only.sh

```shell
#!/bin/bash
# patch-host-only.sh - Update Linux packages only (no Docker)
# Usage: ./patch-host-only.sh user@hostname

set -e

if [ $# -lt 1 ]; then
    echo "Usage: $0 user@hostname"
    echo "Example: $0 admin@webserver.example.com"
    exit 1
fi

HOST="$1"
DRY_RUN="${DRY_RUN:-false}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "========================================="
echo "Linux Patcher - Host-Only Mode"
echo "========================================="
echo "Target: $HOST"
echo "Dry Run: $DRY_RUN"
echo ""

# Detect OS and get package manager commands
echo "Detecting Linux distribution..."
eval "$("$SCRIPT_DIR/detect-os.sh" "$HOST")"

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to detect OS on $HOST"
    exit 1
fi

echo "✓ Detected: $DISTRO_NAME ($PKG_MANAGER)"

if [ "$TESTED" = "false" ]; then
    echo ""
    echo "⚠ WARNING: $DISTRO_NAME support is UNTESTED"
    echo "  Only Ubuntu has been tested end-to-end"
    echo "  Update commands for $DISTRO_NAME are based on documentation"
    echo "  Proceed with caution and verify results"
    echo ""
fi

if [ "$DRY_RUN" = "true" ]; then
    echo ""
    echo "[DRY RUN] Would execute the following updates:"
    echo "  1. $UPDATE_CMD"
    echo "  2. $UPGRADE_CMD"
    echo "  3. $AUTOREMOVE_CMD"
    echo ""
    echo "Set DRY_RUN=false to apply changes"
    exit 0
fi

echo ""
echo "Step 1/3: Updating package lists..."
ssh "$HOST" "sudo $UPDATE_CMD" || {
    echo "ERROR: Failed to update package lists on $HOST"
    exit 1
}

echo "Step 2/3: Upgrading packages..."
ssh "$HOST" "sudo $UPGRADE_CMD" || {
    echo "ERROR: Failed to upgrade packages on $HOST"
    exit 1
}

echo "Step 3/3: Removing unused packages..."
ssh "$HOST" "sudo $AUTOREMOVE_CMD" || {
    echo "WARNING: Failed to autoremove packages on $HOST (non-critical)"
}

echo ""
echo "✓ Host-only update complete on $HOST"
echo ""

# Check for reboot requirement (best-effort, varies by distro)
echo "Checking if reboot is required..."
if ssh "$HOST" "[ -f /var/run/reboot-required ]" 2>/dev/null; then
    echo "⚠ REBOOT REQUIRED (Kernel or critical libraries updated)"
elif ssh "$HOST" "[ -f /boot/vmlinuz-\$(uname -r) ]" 2>/dev/null; then
    # Check if running kernel matches latest installed
    RUNNING_KERNEL=$(ssh "$HOST" "uname -r")
    LATEST_KERNEL=$(ssh "$HOST" "ls -t /boot/vmlinuz-* 2>/dev/null | head -n1 | sed 's|/boot/vmlinuz-||'")
    if [ "$RUNNING_KERNEL" != "$LATEST_KERNEL" ]; then
        echo "⚠ REBOOT RECOMMENDED (Kernel updated: $RUNNING_KERNEL → $LATEST_KERNEL)"
    else
        echo "✓ No reboot required"
    fi
else
    echo "ℹ Could not determine reboot status (check manually if kernel was updated)"
fi
```

### scripts/patch-hosts-config.example.sh

```shell
#!/bin/bash
# Example configuration file for patch-multiple.sh
# Copy this file and customize for your infrastructure
#
# Usage:
#   1. Copy: cp patch-hosts-config.example.sh my-servers.conf
#   2. Edit: nano my-servers.conf
#   3. Run: ./patch-multiple.sh my-servers.conf

# ============================================
# HOST DEFINITIONS
# ============================================
# Format: "hostname,ssh_user,docker_path"
#
# hostname     - FQDN or IP address
# ssh_user     - SSH username (leave empty to use current user)
# docker_path  - Path to docker-compose.yml (leave empty for auto-detect)
#
# Examples:
#   "webserver.example.com,ubuntu,/opt/docker"
#   "db.example.com,root,/home/admin/compose"
#   "monitor.local,docker,"  # auto-detect Docker path
#   "backup.local,,"         # current user + auto-detect

HOSTS=(
    "server1.example.com,admin,/home/admin/docker"
    "server2.example.com,ubuntu,/opt/docker"
    "server3.example.com,docker,"
)

# ============================================
# UPDATE MODE
# ============================================
# Options:
#   "host-only" - Update packages only (no Docker)
#   "full"      - Update packages + Docker containers

UPDATE_MODE="full"

# ============================================
# DRY RUN MODE
# ============================================
# Set to "true" to preview changes without applying them
# Set to "false" to actually apply updates

DRY_RUN="true"

# ============================================
# PARALLEL EXECUTION (Future)
# ============================================
# Number of hosts to update simultaneously
# Currently not implemented - hosts are processed sequentially

# PARALLEL_JOBS=2
```

### scripts/patch-multiple.sh

```shell
#!/bin/bash
# patch-multiple.sh - Update multiple hosts from config file
# Usage: ./patch-multiple.sh config-file.conf

set -e

if [ $# -lt 1 ]; then
    echo "Usage: $0 config-file.conf"
    echo "Example: $0 production-servers.conf"
    echo ""
    echo "See patch-hosts-config.example.sh for config format"
    exit 1
fi

CONFIG_FILE="$1"

if [ ! -f "$CONFIG_FILE" ]; then
    echo "ERROR: Config file not found: $CONFIG_FILE"
    exit 1
fi

# Load configuration
source "$CONFIG_FILE"

# Validate config
if [ ${#HOSTS[@]} -eq 0 ]; then
    echo "ERROR: No hosts defined in config file"
    echo "Define HOSTS array in $CONFIG_FILE"
    exit 1
fi

if [ -z "$UPDATE_MODE" ]; then
    UPDATE_MODE="full"
fi

if [ -z "$DRY_RUN" ]; then
    DRY_RUN="false"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "========================================="
echo "Linux Patcher - Batch Mode"
echo "========================================="
echo "Config: $CONFIG_FILE"
echo "Hosts: ${#HOSTS[@]}"
echo "Mode: $UPDATE_MODE"
echo "Dry Run: $DRY_RUN"
echo ""

SUCCESS_COUNT=0
FAIL_COUNT=0
FAILED_HOSTS=()

for host_entry in "${HOSTS[@]}"; do
    # Parse host entry: hostname,user,docker_path
    IFS=',' read -r hostname ssh_user docker_path <<< "$host_entry"
    
    # Build SSH target
    if [ -n "$ssh_user" ]; then
        SSH_TARGET="$ssh_user@$hostname"
    else
        SSH_TARGET="$hostname"
    fi
    
    echo "Processing: $SSH_TARGET"
    echo "---"
    
    # Execute update based on mode
    if [ "$UPDATE_MODE" = "host-only" ]; then
        if DRY_RUN="$DRY_RUN" "$SCRIPT_DIR/patch-host-only.sh" "$SSH_TARGET"; then
            ((SUCCESS_COUNT++))
            echo "✓ Success"
        else
            ((FAIL_COUNT++))
            FAILED_HOSTS+=("$SSH_TARGET")
            echo "✗ Failed"
        fi
    elif [ "$UPDATE_MODE" = "full" ]; then
        if DRY_RUN="$DRY_RUN" "$SCRIPT_DIR/patch-host-full.sh" "$SSH_TARGET" "$docker_path"; then
            ((SUCCESS_COUNT++))
            echo "✓ Success"
        else
            ((FAIL_COUNT++))
            FAILED_HOSTS+=("$SSH_TARGET")
            echo "✗ Failed"
        fi
    else
        echo "ERROR: Invalid UPDATE_MODE: $UPDATE_MODE (must be 'host-only' or 'full')"
        exit 1
    fi
    
    echo ""
done

echo "========================================="
echo "Batch Update Summary"
echo "========================================="
echo "Total hosts: ${#HOSTS[@]}"
echo "Successful: $SUCCESS_COUNT"
echo "Failed: $FAIL_COUNT"

if [ $FAIL_COUNT -gt 0 ]; then
    echo ""
    echo "Failed hosts:"
    for failed_host in "${FAILED_HOSTS[@]}"; do
        echo "  - $failed_host"
    done
    exit 1
fi

echo ""
echo "✓ All hosts updated successfully"
```

### scripts/patchmon-query.sh

```shell
#!/bin/bash
# patchmon-query.sh - Query PatchMon for hosts needing updates
# Usage: ./patchmon-query.sh [--output-config config-file.conf]

set -e

# Load PatchMon credentials
PATCHMON_CONFIG="${PATCHMON_CONFIG:-$HOME/.patchmon-credentials.conf}"

if [ ! -f "$PATCHMON_CONFIG" ]; then
    echo "ERROR: PatchMon credentials not found: $PATCHMON_CONFIG"
    echo ""
    echo "Create the file with:"
    echo "  PATCHMON_URL=https://patchmon.example.com"
    echo "  PATCHMON_USERNAME=admin"
    echo "  PATCHMON_PASSWORD=your-password"
    exit 1
fi

source "$PATCHMON_CONFIG"

# Validate config
if [ -z "$PATCHMON_URL" ] || [ -z "$PATCHMON_USERNAME" ] || [ -z "$PATCHMON_PASSWORD" ]; then
    echo "ERROR: Incomplete PatchMon configuration"
    echo "Required: PATCHMON_URL, PATCHMON_USERNAME, PATCHMON_PASSWORD"
    exit 1
fi

# Parse arguments
OUTPUT_CONFIG=""
while [[ $# -gt 0 ]]; do
    case $1 in
        --output-config)
            OUTPUT_CONFIG="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Authenticate with PatchMon
echo "Authenticating with PatchMon..."
TOKEN=$(curl -s -k -X POST "$PATCHMON_URL/api/auth/login" \
    -H "Content-Type: application/json" \
    -d "{\"username\":\"$PATCHMON_USERNAME\",\"password\":\"$PATCHMON_PASSWORD\"}" \
    | jq -r '.token // .accessToken // empty')

if [ -z "$TOKEN" ] || [ "$TOKEN" = "null" ]; then
    echo "ERROR: Failed to authenticate with PatchMon"
    echo "Check credentials in: $PATCHMON_CONFIG"
    exit 1
fi

echo "✓ Authenticated successfully"
echo ""

# Query hosts needing updates
echo "Querying hosts from PatchMon..."
HOSTS_JSON=$(curl -s -k "$PATCHMON_URL/api/v1/dashboard/hosts" \
    -H "Authorization: Bearer $TOKEN")

# Parse hosts needing updates
NEEDS_UPDATE=$(echo "$HOSTS_JSON" | jq -r '.[] | select(.needsUpdates == true or .outdatedPackages > 0) | @json')

if [ -z "$NEEDS_UPDATE" ]; then
    echo "✓ All hosts are up to date!"
    exit 0
fi

# Count hosts
HOST_COUNT=$(echo "$NEEDS_UPDATE" | wc -l)
echo "Found $HOST_COUNT host(s) needing updates:"
echo ""

# Display hosts
echo "$NEEDS_UPDATE" | jq -r '"  - \(.hostname) (\(.outdatedPackages) packages, \(.securityUpdates // 0) security)"'
echo ""

# Generate config file if requested
if [ -n "$OUTPUT_CONFIG" ]; then
    echo "Generating config file: $OUTPUT_CONFIG"
    
    cat > "$OUTPUT_CONFIG" << 'EOF'
#!/bin/bash
# Auto-generated PatchMon host configuration
# Generated: $(date)

# Host definitions parsed from PatchMon
HOSTS=(
EOF
    
    # Parse each host and add to config
    echo "$NEEDS_UPDATE" | jq -r '"\(.hostname),\(.sshUser // ""),\(.dockerPath // "")"' | while read -r line; do
        echo "    \"$line\"" >> "$OUTPUT_CONFIG"
    done
    
    cat >> "$OUTPUT_CONFIG" << 'EOF'
)

# Update mode
UPDATE_MODE="auto"  # auto, host-only, or full

# Skip Docker updates (even if Docker is detected)
SKIP_DOCKER="${SKIP_DOCKER:-false}"

# Dry run mode
DRY_RUN="${DRY_RUN:-false}"
EOF
    
    chmod +x "$OUTPUT_CONFIG"
    echo "✓ Config saved to: $OUTPUT_CONFIG"
    echo ""
    echo "Review and run with:"
    echo "  cat $OUTPUT_CONFIG"
    echo "  ./patch-multiple.sh $OUTPUT_CONFIG"
fi

# Output JSON for programmatic use
if [ -z "$OUTPUT_CONFIG" ]; then
    echo "$NEEDS_UPDATE"
fi
```

