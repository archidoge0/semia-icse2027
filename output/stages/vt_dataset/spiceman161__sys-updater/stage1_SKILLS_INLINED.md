---
name: sys-updater
description: System package maintenance for Ubuntu (apt), npm, brew, and OpenClaw skills. Conservative workflow with 2-day quarantine for non-security updates, automatic security updates, and scheduled reviews with web search for bug assessment.
metadata:
  {
    "openclaw":
      {
        "emoji": "🔄",
        "os": ["linux"],
        "requires": { "bins": ["apt-get", "npm", "brew", "clawhub"] },
      },
  }
---

# System Updater (sys-updater)

Comprehensive system maintenance automation for Ubuntu hosts with support for apt, npm, brew, and OpenClaw skills.

## Features

- **APT (Ubuntu)**: Daily update check, automatic security updates, 2-day quarantine for non-security packages
- **NPM**: Global package tracking with web search review for bugs before upgrade
- **Brew**: Package tracking with same conservative workflow as npm
- **OpenClaw Skills**: Immediate auto-update without quarantine
- **Scheduled Reports**: Daily Telegram reports at 09:00 MSK
- **Bug Review**: Automatic web search for package issues before applying updates

## Workflow

### Daily (06:00 MSK)
```
run_6am:
├── apt: update, security upgrades, simulate, track non-security
├── npm/brew: check outdated, add to tracking
└── skills: auto-update immediately (no quarantine)
```

### Report (09:00 MSK)
- Summary of all package managers
- Planned updates for next day
- Blocked packages with reasons

### T+2 Days (Review)
- Web search for bugs/regressions in tracked packages
- Mark as planned or blocked based on findings

### T+3 Days (Upgrade)
- Apply planned npm/brew upgrades
- Send completion report

## State Files

- `state/apt/last_run.json` — Last run results
- `state/apt/tracked.json` — APT packages being tracked
- `state/apt/npm_tracked.json` — NPM packages
- `state/apt/brew_tracked.json` — Brew packages
- `state/logs/apt_maint.log` — Daily logs (10-day rotation)

## Manual Commands

```bash
# Daily maintenance (runs automatically)
./scripts/apt_maint.py run_6am

# Generate report
./scripts/apt_maint.py report_9am

# Check npm/brew only
./scripts/pkg_maint.py check

# Review packages (after 2 days)
./scripts/pkg_maint.py review

# Apply planned upgrades
./scripts/pkg_maint.py upgrade

# Update skills only
./scripts/pkg_maint.py skills
```

## Configuration

Environment variables:
- `SYS_UPDATER_BASE_DIR` — Base directory (default: ~/clawd/sys-updater)
- `SYS_UPDATER_STATE_DIR` — State files location
- `SYS_UPDATER_LOG_DIR` — Log files location

## Cron Jobs

Requires 4 cron jobs:
1. `run_6am` — Daily 06:00 MSK (apt + check npm/brew + auto skills)
2. `report_9am` — Daily 09:00 MSK (Telegram report)
3. `review_2d` — T+2 days 09:00 MSK (web search bugs)
4. `upgrade_3d` — T+3 days 06:00 MSK (apply planned)

## Conservative Design

- **Security updates**: Applied automatically via unattended-upgrade
- **Non-security**: 2-day observation period with bug research
- **User control**: Can block any package with reason
- **Safety**: Dry-run simulation before any apt upgrade

## Requirements

- Ubuntu with apt
- Node.js + npm (for npm packages)
- Homebrew (for brew packages)
- OpenClaw with clawhub CLI
- sudo access for specific apt commands (see below)

## Sudoers Configuration

For unattended operation, grant the running user passwordless sudo for specific apt commands only. **Do not add the user to full sudoers.**

Create file `/etc/sudoers.d/sys-updater`:

```bash
# Allow sys-updater to run apt maintenance commands without password
# Replace 'username' with your actual username
username ALL=(root) NOPASSWD: /usr/bin/apt-get update
username ALL=(root) NOPASSWD: /usr/bin/apt-get -s upgrade
username ALL=(root) NOPASSWD: /usr/bin/unattended-upgrade -d
```

Set secure permissions:
```bash
sudo chmod 440 /etc/sudoers.d/sys-updater
sudo visudo -c  # Verify syntax is valid
```

### Required Commands Explained

| Command | Purpose |
|---------|---------|
| `apt-get update` | Refresh package lists |
| `apt-get -s upgrade` | Simulate upgrade (dry-run, no actual changes) |
| `unattended-upgrade -d` | Apply security updates automatically |

### Security Notes

- Only these 3 specific commands are allowed
- No `apt-get upgrade` without `-s` (simulation only for tracking)
- No `apt-get dist-upgrade` or `autoremove`
- No package installation/removal through sudo
- NPM and brew do not require sudo (user installs)

## [Additional Markdown]

### CLAUDE.md

# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

sys-updater is a system maintenance automation tool for Ubuntu hosts. It runs safe daily maintenance (security updates + upgrade simulations), tracks pending non-security updates for manual review, and generates Telegram reports in Russian.

**Design philosophy:** Conservative and safe. Security updates are applied automatically via `unattended-upgrade`, but non-security upgrades are never applied automatically—only tracked and reported.

## Commands

```bash
# Run 6am maintenance (apt update, security updates, simulation, track packages)
python3 scripts/apt_maint.py run_6am

# Generate 9am report (reads state from last run)
python3 scripts/apt_maint.py report_9am
```

No external dependencies—uses only Python stdlib. Requires sudo NOPASSWD for apt-get and unattended-upgrade.

## Architecture

Single-file implementation: `scripts/apt_maint.py` (~245 lines)

**Two-phase daily workflow:**
1. `run_6am` - Executes maintenance, saves state to JSON
2. `report_9am` - Renders human-readable Telegram report from saved state

**State files** (default: `state/apt/`):
- `last_run.json` - Results from latest run (RunResult dataclass)
- `tracked.json` - Package tracking metadata (firstSeenAt, reviewedAt, planned, blocked, note)

Override state directory via `SYS_UPDATER_STATE_DIR` environment variable.

**Key constraints:**
- No full-upgrade/dist-upgrade
- No autoremove
- Non-security upgrades are informational only (tracked but not applied)

### README.md

# sys-updater

System maintenance automation for Ubuntu hosts. Runs safe daily maintenance (security updates + upgrade simulations), tracks pending non-security updates for manual review, and generates Telegram reports in Russian.

## Philosophy

**Conservative and safe.** Security updates are applied automatically via `unattended-upgrade`, but non-security upgrades are never applied automatically—only tracked and reported.

## Quick Start

```bash
# Run 6am maintenance (apt update, security updates, simulation, track packages)
python3 scripts/apt_maint.py run_6am

# Generate 9am report (reads state from last run)
python3 scripts/apt_maint.py report_9am

# Dry-run mode (test without executing sudo commands)
python3 scripts/apt_maint.py run_6am --dry-run

# Verbose mode (also log to console)
python3 scripts/apt_maint.py run_6am --verbose
```

## Requirements

- Python 3.10+ (stdlib only, no dependencies)
- Ubuntu with `unattended-upgrades` installed
- Sudo NOPASSWD for apt-get and unattended-upgrade (see [docs/sudoers.md](docs/sudoers.md))

## Directory Structure

```
sys-updater/
├── scripts/
│   └── apt_maint.py      # Main script (~300 lines)
├── state/
│   ├── apt/
│   │   ├── last_run.json # Results from latest run
│   │   └── tracked.json  # Package tracking metadata
│   └── logs/
│       ├── apt_maint.log          # Current log file
│       ├── apt_maint.log.YYYY-MM-DD # Rotated daily (UTC midnight), kept 10 days
│       └── cron.log              # Optional: stdout/stderr redirection
├── docs/                  # Documentation
├── CLAUDE.md             # Instructions for Claude Code
└── README.md
```

## Schedule

Default intended schedule (Europe/Moscow):
- **06:00 MSK** — `run_6am` (apt update + unattended-upgrade + simulation + tracking)
- **09:00 MSK** — `report_9am` (renders Telegram report from saved state)

In this setup, scheduling is typically done via **OpenClaw cron jobs** (see `openclaw cron list`).

## Documentation

- [How it Works](docs/how-it-works.md) - Architecture and workflow
- [Scheduling](docs/scheduling.md) - Cron setup
- [Sudoers Setup](docs/sudoers.md) - Required permissions
- [State Files](docs/state-files.md) - JSON schema reference
- [Logging](docs/logging.md) - Log format and location
- [Operations](docs/operations.md) - Disable, rollback, troubleshooting
- [Extending](docs/extending.md) - Adding providers (brew/npm/etc)

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `SYS_UPDATER_BASE_DIR` | `/home/moltuser/clawd/sys-updater` | Base directory |
| `SYS_UPDATER_STATE_DIR` | `$BASE_DIR/state/apt` | State files location |
| `SYS_UPDATER_LOG_DIR` | `$BASE_DIR/state/logs` | Log files location |

## License

Internal tool, not for distribution.

### docs/extending.md

# Extending sys-updater

sys-updater is designed for apt on Ubuntu, but the architecture can be extended to other package managers.

## Adding a New Provider

### 1. Create a new script

```
scripts/
├── apt_maint.py      # existing
├── brew_maint.py     # new: Homebrew
├── npm_maint.py      # new: npm global packages
└── ...
```

### 2. Follow the same pattern

Each provider should implement:

```python
def run_6am() -> ProviderResult:
    """Execute maintenance, save state."""
    pass

def render_report() -> str:
    """Generate human-readable report."""
    pass
```

### 3. State file convention

```
state/
├── apt/
│   ├── last_run.json
│   └── tracked.json
├── brew/
│   ├── last_run.json
│   └── tracked.json
├── npm/
│   ├── last_run.json
│   └── tracked.json
└── logs/
    └── *.log
```

## Example: Homebrew Provider

```python
# scripts/brew_maint.py

def run_6am() -> RunResult:
    # 1. brew update
    sh(["brew", "update"])

    # 2. brew upgrade (dry-run)
    cp = sh(["brew", "upgrade", "--dry-run"], check=False)

    # 3. List outdated
    outdated = sh(["brew", "outdated", "--json"])

    # 4. Save state
    save_json(STATE_DIR / "brew" / "last_run.json", result.__dict__)

    return result
```

## Example: npm Global Packages

```python
# scripts/npm_maint.py

def run_6am() -> RunResult:
    # 1. Check outdated
    cp = sh(["npm", "outdated", "-g", "--json"], check=False)

    # 2. Parse and track
    outdated = json.loads(cp.stdout) if cp.stdout else {}

    # 3. Save state
    save_json(STATE_DIR / "npm" / "last_run.json", result.__dict__)

    return result
```

## Future Providers

Potential providers to add:

| Provider | Use case |
|----------|----------|
| `brew` | macOS Homebrew packages |
| `npm` | Node.js global packages |
| `pip` | Python system packages |
| `snap` | Ubuntu Snap packages |
| `flatpak` | Flatpak applications |
| `docker` | Docker image updates |
| `openclaw` | OpenClaw model updates |
| `claude` | Claude Code updates |

## Unified Report

A future `report_all.py` could aggregate all providers:

```python
def render_unified_report():
    providers = ["apt", "brew", "npm"]
    sections = []

    for p in providers:
        state = load_json(STATE_DIR / p / "last_run.json", None)
        if state:
            sections.append(render_provider_section(p, state))

    return "\n\n".join(sections)
```

## Contributing

When adding a provider:

1. Keep it conservative (no auto-apply for non-security)
2. Use the same state file schema where possible
3. Add logging following the same pattern
4. Update CLAUDE.md with new commands
5. Add documentation in docs/

### docs/how-it-works.md

# How sys-updater Works

## Overview

sys-updater is a two-phase daily workflow for safe system maintenance:

1. **06:00 MSK** - `run_6am`: Execute maintenance, save state
2. **09:00 MSK** - `report_9am`: Generate human-readable report from saved state

## Architecture

Single-file implementation: `scripts/apt_maint.py` (~300 lines, Python stdlib only)

```
┌─────────────────────────────────────────────────────────────────┐
│                        run_6am (06:00 MSK)                      │
├─────────────────────────────────────────────────────────────────┤
│  1. apt-get update          → refresh package lists            │
│  2. unattended-upgrade -d   → apply security updates           │
│  3. apt-get -s upgrade      → simulate (dry-run) full upgrade  │
│  4. apt list --upgradable   → list pending non-security pkgs   │
│  5. save state              → last_run.json, tracked.json      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
                    state/apt/last_run.json
                    state/apt/tracked.json
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                       report_9am (09:00)                        │
├─────────────────────────────────────────────────────────────────┤
│  1. load state files                                            │
│  2. render Telegram report (Russian)                            │
│  3. print to stdout (caller sends to Telegram)                  │
└─────────────────────────────────────────────────────────────────┘
```

## Key Constraints

| Constraint | Rationale |
|------------|-----------|
| No `dist-upgrade` / `full-upgrade` | Could break system with major version changes |
| No `autoremove` | Could remove packages needed by other software |
| Non-security upgrades NOT applied | Require manual review before applying |
| Security updates via `unattended-upgrade` | Official Ubuntu mechanism, well-tested |

## RunResult Dataclass

The core data structure saved after each run:

```python
@dataclass
class RunResult:
    ranAt: str              # ISO timestamp
    aptUpdateOk: bool       # apt-get update succeeded
    unattendedOk: bool      # unattended-upgrade succeeded
    simulatedOk: bool       # apt-get -s upgrade succeeded
    updatedPackages: list   # packages updated (from apt history)
    plannedApplied: list    # reserved for future (manual apply)
    securityNote: str|None  # last line from unattended-upgrade
    upgradable: list        # pending non-security packages
    simulateSummary: str    # e.g. "5 upgraded, 0 newly installed..."
```

## Package Tracking

`tracked.json` maintains metadata for each non-security package.

**Automatic cleanup:** Packages that are no longer upgradable (already upgraded or removed from repos) are automatically removed from tracking, unless they are marked as `blocked` or `planned` (indicating admin made a decision about them).

```json
{
  "createdAt": "2024-01-15T06:00:00Z",
  "items": {
    "package-name": {
      "firstSeenAt": "2024-01-15T06:00:00Z",
      "reviewedAt": null,
      "planned": false,
      "blocked": false,
      "note": null
    }
  }
}
```

- **firstSeenAt**: When package first appeared as upgradable
- **reviewedAt**: When admin reviewed (null = not reviewed)
- **planned**: Mark for future upgrade (informational only)
- **blocked**: Block from planned upgrades (known issues)
- **note**: Admin notes (e.g., "wait for v2.1 bug fix")

### docs/logging.md

# Logging

## Location

Logs are stored in `state/logs/` (configurable via `SYS_UPDATER_LOG_DIR`).

```
state/logs/
├── apt_maint.log           # Current day's log
├── apt_maint.log.2024-01-14 # Previous days (rotated)
├── apt_maint.log.2024-01-13
└── ...
```

## Rotation

- **Rotation**: Daily at midnight UTC
- **Retention**: 10 days (configurable in code: `backupCount=10`)
- **Handler**: `TimedRotatingFileHandler` from Python stdlib

## Log Format

```
2024-01-15T06:00:05Z [INFO] === run_6am START ===
2024-01-15T06:00:05Z [INFO] State files: last_run=/path/to/last_run.json, tracked=/path/to/tracked.json
2024-01-15T06:00:05Z [INFO] Running: sudo apt-get update
2024-01-15T06:00:12Z [INFO] apt-get update: OK
2024-01-15T06:00:12Z [INFO] Running: sudo unattended-upgrade -d
2024-01-15T06:00:45Z [INFO] unattended-upgrade: OK (rc=0)
...
2024-01-15T06:01:02Z [INFO] === run_6am END (success) ===
```

Format: `%(asctime)s [%(levelname)s] %(message)s`

## What is Logged

| Event | Level | Example |
|-------|-------|---------|
| Phase start/end | INFO | `=== run_6am START ===` |
| Command execution | INFO | `Running: sudo apt-get update` |
| Command result | INFO/ERROR | `apt-get update: OK` or `FAILED (...)` |
| State file paths | INFO | `State files: last_run=..., tracked=...` |
| Package counts | INFO | `Upgradable packages found: 5` |
| Tracking summary | INFO | `Tracking summary: planned=2, blocked=1` |
| Unhandled exceptions | ERROR | Full traceback |

## What is NOT Logged

- Passwords or authentication tokens
- Telegram bot tokens or session strings
- Full command output (only summaries)
- Environment variables containing secrets

## Console Logging (Verbose Mode)

Use `--verbose` / `-v` to also log to stderr:

```bash
python3 scripts/apt_maint.py run_6am --verbose
```

Console output uses simplified format: `[LEVEL] message`

## Viewing Logs

```bash
# Recent entries
tail -100 state/logs/apt_maint.log

# Follow in real-time
tail -f state/logs/apt_maint.log

# Search for errors
grep ERROR state/logs/apt_maint.log*

# Last run summary
grep -A 20 "run_6am START" state/logs/apt_maint.log | tail -25
```

## Cron Logs

Cron output (stdout/stderr not captured by the logging system) goes to `state/logs/cron.log` if configured in crontab with redirection.

### docs/operations.md

# Operations

## Disable sys-updater

### Temporary (one day)

Comment out cron entries:

```bash
crontab -e
# Comment the lines with #
```

### Permanent

```bash
# Remove cron entries
crontab -e  # Delete sys-updater lines

# Or if using systemd
sudo systemctl disable --now sys-updater-6am.timer
```

## Rollback / Recovery

### If a security update broke something

1. Check what was updated:
   ```bash
   cat state/apt/last_run.json | jq '.updatedPackages'
   # Or check apt history
   cat /var/log/apt/history.log | tail -100
   ```

2. Downgrade specific package:
   ```bash
   # Find available versions
   apt-cache policy <package-name>

   # Install specific version
   sudo apt-get install <package-name>=<version>
   ```

3. Block the package from future updates:
   ```bash
   sudo apt-mark hold <package-name>
   ```

### If state files are corrupted

```bash
# Backup corrupted files
mv state/apt/last_run.json state/apt/last_run.json.bak
mv state/apt/tracked.json state/apt/tracked.json.bak

# Re-run to regenerate
python3 scripts/apt_maint.py run_6am
```

## Command-Line Options

```bash
# Dry-run mode: simulate without executing sudo commands
python3 scripts/apt_maint.py run_6am --dry-run
python3 scripts/apt_maint.py run_6am -n

# Verbose mode: also log to console (stderr)
python3 scripts/apt_maint.py run_6am --verbose
python3 scripts/apt_maint.py run_6am -v

# Combine both
python3 scripts/apt_maint.py run_6am -n -v
```

## Troubleshooting

### "Another instance is running"

A lock file prevents parallel `run_6am` executions:

```bash
# Check if another instance is running
cat state/apt/.run_6am.lock

# If stale (process doesn't exist), remove manually
rm state/apt/.run_6am.lock
```

### "No data" in report

The 06:00 run hasn't executed or failed. Check:

```bash
# Check logs
tail -50 state/logs/apt_maint.log

# Check if state file exists
ls -la state/apt/

# Manual run
python3 scripts/apt_maint.py run_6am
```

### Sudo password prompt

Sudoers not configured. See [sudoers.md](sudoers.md).

### unattended-upgrade fails

```bash
# Check unattended-upgrades status
sudo unattended-upgrade -d -v

# Check configuration
cat /etc/apt/apt.conf.d/50unattended-upgrades
```

### Package stuck in "tracked"

Edit `tracked.json` manually:

```bash
vim state/apt/tracked.json
# Set reviewedAt to current timestamp, or blocked: true
```

## Maintenance Commands

```bash
# View current state
cat state/apt/last_run.json | python3 -m json.tool
cat state/apt/tracked.json | python3 -m json.tool

# Count pending packages
cat state/apt/tracked.json | jq '.items | length'

# List blocked packages
cat state/apt/tracked.json | jq '.items | to_entries | map(select(.value.blocked)) | .[].key'

# Clear old tracking (reset)
rm state/apt/tracked.json
python3 scripts/apt_maint.py run_6am
```

### docs/scheduling.md

# Scheduling

## Scheduling Options

### Option A (recommended here): OpenClaw cron

This repo is usually scheduled by OpenClaw cron jobs (timezone set to Europe/Moscow in the job):
- 06:00 MSK → `scripts/apt_maint.py run_6am`
- 09:00 MSK → `scripts/apt_maint.py report_9am`

Check:
```bash
openclaw cron list
openclaw cron runs --id <jobId>
```

### Option B: System crontab

Add to crontab (`crontab -e` as moltuser):

```cron
# sys-updater: daily maintenance at 06:00 MSK (03:00 UTC)
0 3 * * * /usr/bin/python3 /home/moltuser/clawd/sys-updater/scripts/apt_maint.py run_6am >> /home/moltuser/clawd/sys-updater/state/logs/cron.log 2>&1

# sys-updater: daily report at 09:00 MSK (06:00 UTC)
# Note: actual Telegram sending is handled by the caller (e.g., OpenClaw cron job)
0 6 * * * /usr/bin/python3 /home/moltuser/clawd/sys-updater/scripts/apt_maint.py report_9am >> /home/moltuser/clawd/sys-updater/state/logs/cron.log 2>&1
```

## Alternative: Systemd Timer

Create `/etc/systemd/system/sys-updater-6am.service`:

```ini
[Unit]
Description=sys-updater 6am maintenance
After=network-online.target

[Service]
Type=oneshot
User=moltuser
ExecStart=/usr/bin/python3 /home/moltuser/clawd/sys-updater/scripts/apt_maint.py run_6am
```

Create `/etc/systemd/system/sys-updater-6am.timer`:

```ini
[Unit]
Description=Run sys-updater daily at 06:00 UTC

[Timer]
OnCalendar=*-*-* 06:00:00 UTC
Persistent=true

[Install]
WantedBy=timers.target
```

Enable:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now sys-updater-6am.timer
```

## Manual Execution

```bash
# Test run_6am (requires sudo permissions)
python3 scripts/apt_maint.py run_6am

# Test report_9am (no sudo needed, reads state files)
python3 scripts/apt_maint.py report_9am
```

### docs/state-files.md

# State Files

All state is stored in JSON files under `state/apt/` (configurable via `SYS_UPDATER_STATE_DIR`).

## last_run.json

Results from the most recent `run_6am` execution.

```json
{
  "ranAt": "2024-01-15T06:00:05Z",
  "aptUpdateOk": true,
  "unattendedOk": true,
  "simulatedOk": true,
  "updatedPackages": ["openssl", "libssl3"],
  "plannedApplied": [],
  "securityNote": "All upgrades installed",
  "upgradable": ["nodejs", "npm", "docker-ce"],
  "simulateSummary": "3 upgraded, 0 newly installed, 0 to remove and 0 not upgraded."
}
```

| Field | Type | Description |
|-------|------|-------------|
| `ranAt` | string | ISO 8601 timestamp (UTC) |
| `aptUpdateOk` | bool | `apt-get update` succeeded |
| `unattendedOk` | bool | `unattended-upgrade` succeeded |
| `simulatedOk` | bool | `apt-get -s upgrade` succeeded |
| `updatedPackages` | string[] | Packages updated (from apt history) |
| `plannedApplied` | string[] | Reserved for future manual apply feature |
| `securityNote` | string? | Last line from unattended-upgrade output |
| `upgradable` | string[] | Pending non-security packages |
| `simulateSummary` | string | Summary line from simulation |

## tracked.json

Long-term tracking metadata for non-security packages.

```json
{
  "createdAt": "2024-01-10T06:00:00Z",
  "items": {
    "nodejs": {
      "firstSeenAt": "2024-01-10T06:00:00Z",
      "reviewedAt": "2024-01-12T10:30:00Z",
      "planned": true,
      "blocked": false,
      "note": "Reviewed changelog, safe to upgrade"
    },
    "docker-ce": {
      "firstSeenAt": "2024-01-14T06:00:00Z",
      "reviewedAt": null,
      "planned": false,
      "blocked": false,
      "note": null
    },
    "php8.1": {
      "firstSeenAt": "2024-01-08T06:00:00Z",
      "reviewedAt": "2024-01-09T11:00:00Z",
      "planned": false,
      "blocked": true,
      "note": "Known regression in 8.1.27, wait for 8.1.28"
    }
  }
}
```

| Field | Type | Description |
|-------|------|-------------|
| `createdAt` | string | When tracking file was created |
| `items` | object | Map of package name → metadata |
| `items.*.firstSeenAt` | string | When package first appeared as upgradable |
| `items.*.reviewedAt` | string? | When admin reviewed (null = not reviewed) |
| `items.*.planned` | bool | Marked for future upgrade |
| `items.*.blocked` | bool | Blocked due to known issues |
| `items.*.note` | string? | Admin notes |

## Manual Editing

You can edit `tracked.json` manually to:

- Mark packages as reviewed: set `reviewedAt` to current timestamp
- Plan upgrades: set `planned: true`
- Block risky packages: set `blocked: true`, add `note`

Example workflow:

```bash
# Edit tracked.json
vim state/apt/tracked.json

# Re-run report to see changes
python3 scripts/apt_maint.py report_9am
```

### docs/sudoers.md

# Sudoers Setup

sys-updater requires passwordless sudo for specific apt commands.

## Required Commands

```
/usr/bin/apt-get update
/usr/bin/apt-get -s upgrade
/usr/sbin/unattended-upgrade -d
```

## Configuration

Create `/etc/sudoers.d/sys-updater`:

```sudoers
# sys-updater: allow moltuser to run apt maintenance without password
moltuser ALL=(ALL) NOPASSWD: /usr/bin/apt-get update
moltuser ALL=(ALL) NOPASSWD: /usr/bin/apt-get -s upgrade
moltuser ALL=(ALL) NOPASSWD: /usr/sbin/unattended-upgrade -d
```

Apply:

```bash
sudo visudo -f /etc/sudoers.d/sys-updater
# Paste the content above, save
sudo chmod 440 /etc/sudoers.d/sys-updater
```

## Verify

```bash
# Should run without password prompt
sudo -n apt-get update
sudo -n apt-get -s upgrade
sudo -n unattended-upgrade -d
```

## Security Notes

- Only simulation (`-s`) is allowed for upgrade, not actual upgrade
- `unattended-upgrade` is the official Ubuntu security update mechanism
- No `apt-get install`, `remove`, or `autoremove` permissions granted
- Logs do **not** store full stdout/stderr of apt commands (only summaries) and never capture passwords/tokens

## Troubleshooting

If you see "sudo: a password is required":

1. Check file permissions: `ls -la /etc/sudoers.d/sys-updater`
2. Validate syntax: `sudo visudo -c -f /etc/sudoers.d/sys-updater`
3. Ensure no conflicting rules in `/etc/sudoers` or other files in `/etc/sudoers.d/`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spiceman161",
  "slug": "sys-updater",
  "displayName": "Sys Updater",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771495574756,
    "commit": "https://github.com/openclaw/skills/commit/22ae51ad86576436f783b46dedbc835a146a2cd5"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770559828754,
      "commit": "https://github.com/openclaw/skills/commit/87cb4f0be03c1d277419ba58994c139a885c2103"
    }
  ]
}
```

### scripts/apt_maint.py

```python
#!/usr/bin/env python3
"""Apt maintenance helper for the OpenClaw host (sys-updater).

Modes:
- run_6am: sudo apt-get update; sudo unattended-upgrade; sudo apt-get -s upgrade; snapshot upgradable pkgs.
- report_9am: render a human report from last run state.

Conservative by design:
- No full-upgrade/dist-upgrade
- No autoremove
- Non-security upgrades are NOT applied automatically (planned list is informational)
"""

from __future__ import annotations

import argparse
import fcntl
import json
import logging
import logging.handlers
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

# === Constants ===
DEFAULT_TIMEOUT = 600  # 10 minutes for long-running commands like unattended-upgrade
APT_HISTORY_HOURS = 24  # Only consider upgrades from last N hours

# === Directories ===
BASE_DIR = Path(os.getenv("SYS_UPDATER_BASE_DIR", "/home/moltuser/clawd/sys-updater"))
STATE_DIR = Path(os.getenv("SYS_UPDATER_STATE_DIR", BASE_DIR / "state" / "apt"))
LOG_DIR = Path(os.getenv("SYS_UPDATER_LOG_DIR", BASE_DIR / "state" / "logs"))
LOCK_FILE = STATE_DIR / ".run_6am.lock"

LAST_RUN_PATH = STATE_DIR / "last_run.json"
TRACK_PATH = STATE_DIR / "tracked.json"

# === Logging setup: daily rotation, keep 10 days ===
LOG_FILE = LOG_DIR / "apt_maint.log"

# Global state
_dry_run = False
_verbose = False


def _ensure_directories() -> None:
    """Create required directories and verify write permissions."""
    for d in (STATE_DIR, LOG_DIR):
        d.mkdir(parents=True, exist_ok=True)
        # Verify write permission
        test_file = d / ".write_test"
        try:
            test_file.write_text("test")
            test_file.unlink()
        except PermissionError:
            raise PermissionError(f"No write permission for directory: {d}")


def _setup_logging(verbose: bool = False) -> logging.Logger:
    """Configure file logging with daily rotation (10 days retention).

    Args:
        verbose: If True, also log to console (stderr).
    """
    logger = logging.getLogger("sys_updater")

    # Clear existing handlers to allow reconfiguration
    logger.handlers.clear()
    logger.setLevel(logging.DEBUG)

    # File handler: daily rotation, 10 days
    file_handler = logging.handlers.TimedRotatingFileHandler(
        LOG_FILE,
        when="midnight",
        interval=1,
        backupCount=10,
        encoding="utf-8",
        utc=True,
    )
    file_handler.suffix = "%Y-%m-%d"
    file_formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%dT%H:%M:%SZ",
    )
    file_handler.setFormatter(file_formatter)
    logger.addHandler(file_handler)

    # Console handler (if verbose)
    if verbose:
        console_handler = logging.StreamHandler(sys.stderr)
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter("[%(levelname)s] %(message)s")
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

    return logger


# Initialize with file-only logging; reconfigure if --verbose
_ensure_directories()
log = _setup_logging(verbose=False)


def sh(
    cmd: list[str],
    *,
    check: bool = True,
    timeout: int = DEFAULT_TIMEOUT,
) -> subprocess.CompletedProcess[str]:
    """Run a shell command with timeout.

    Args:
        cmd: Command and arguments.
        check: Raise on non-zero exit code.
        timeout: Timeout in seconds (default 600s = 10min).

    Returns:
        CompletedProcess with stdout/stderr captured.

    Raises:
        subprocess.TimeoutExpired: If command exceeds timeout.
        subprocess.CalledProcessError: If check=True and command fails.
    """
    global _dry_run
    if _dry_run and cmd[0] == "sudo":
        log.info("[DRY-RUN] Would execute: %s", " ".join(cmd))
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
    return subprocess.run(cmd, text=True, capture_output=True, check=check, timeout=timeout)


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def sudo_cmd(args: list[str]) -> list[str]:
    return ["sudo", "-n", *args]


@dataclass
class RunResult:
    ranAt: str
    aptUpdateOk: bool
    unattendedOk: bool
    simulatedOk: bool
    updatedPackages: list[str]
    # plannedApplied is reserved for future (when we actually apply planned non-security upgrades)
    plannedApplied: list[str]
    securityNote: str | None
    upgradable: list[str]
    simulateSummary: str


def parse_apt_upgrade_simulation(output: str) -> str:
    m = re.search(r"\d+ upgraded, \d+ newly installed, \d+ to remove and \d+ not upgraded\.", output)
    if m:
        return m.group(0)
    lines = output.strip().splitlines()
    return lines[-1] if lines else ""


def list_upgradable() -> list[str]:
    """List upgradable packages using apt directly (no bash wrapper)."""
    # Use apt list directly, suppressing the warning about CLI stability
    env = os.environ.copy()
    env["LANG"] = "C.UTF-8"
    cp = subprocess.run(
        ["apt", "list", "--upgradable"],
        text=True,
        capture_output=True,
        check=True,
        env=env,
        timeout=60,
    )
    pkgs: list[str] = []
    for line in cp.stdout.splitlines():
        if not line or line.startswith("Listing"):
            continue
        # Format: "package/repo version [upgradable from: old_version]"
        name = line.split("/")[0].strip()
        if name:
            pkgs.append(name)
    return sorted(set(pkgs))


def parse_recent_upgrades_from_history(hours: int = APT_HISTORY_HOURS) -> list[str]:
    """Parse apt history.log for packages upgraded in the last N hours.

    Args:
        hours: Only consider upgrades from the last N hours.

    Returns:
        List of package names that were upgraded recently.
    """
    p = Path("/var/log/apt/history.log")
    if not p.exists():
        return []
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except PermissionError:
        return []

    cutoff = now_utc() - timedelta(hours=hours)
    upgraded: list[str] = []

    # Parse history.log blocks
    # Format:
    # Start-Date: 2024-01-15  06:00:05
    # Commandline: ...
    # Upgrade: pkg1:arch (old -> new), pkg2:arch (old -> new)
    # End-Date: ...

    current_date: datetime | None = None
    for line in text.splitlines():
        if line.startswith("Start-Date:"):
            # Parse: "Start-Date: 2024-01-15  06:00:05"
            date_str = line.replace("Start-Date:", "").strip()
            try:
                # Handle double spaces in date format
                date_str = re.sub(r"\s+", " ", date_str)
                current_date = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
                current_date = current_date.replace(tzinfo=timezone.utc)
            except ValueError:
                current_date = None
        elif line.startswith("Upgrade:") and current_date and current_date >= cutoff:
            # Parse: "Upgrade: pkg1:arch (1.0 -> 2.0), pkg2:arch (1.0 -> 2.0)"
            items = line.replace("Upgrade:", "").split(",")
            for it in items:
                # Extract package name before the colon (arch separator)
                name = it.strip().split(":")[0].split()[0]
                if name:
                    upgraded.append(name)

    return sorted(set(upgraded))


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        log.warning("Failed to load %s: %s; using default", path, e)
        return default


def save_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


class LockFile:
    """Context manager for exclusive file locking (prevents parallel runs)."""

    def __init__(self, path: Path):
        self.path = path
        self.fd: int | None = None

    def __enter__(self) -> "LockFile":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.fd = os.open(str(self.path), os.O_CREAT | os.O_RDWR)
        try:
            fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            os.close(self.fd)
            raise RuntimeError(f"Another instance is running (lock: {self.path})")
        # Write PID for debugging
        os.ftruncate(self.fd, 0)
        os.write(self.fd, f"{os.getpid()}\n".encode())
        return self

    def __exit__(self, *args: Any) -> None:
        if self.fd is not None:
            fcntl.flock(self.fd, fcntl.LOCK_UN)
            os.close(self.fd)
            try:
                self.path.unlink()
            except OSError:
                pass


def extract_last_line(text: str | None) -> str | None:
    """Safely extract the last non-empty line from text."""
    if not text:
        return None
    lines = text.strip().splitlines()
    return lines[-1] if lines else None


def run_6am() -> RunResult:
    ran_at = now_iso()
    log.info("=== run_6am START ===")
    log.info("State files: last_run=%s, tracked=%s", LAST_RUN_PATH, TRACK_PATH)

    apt_update_ok = True
    try:
        log.info("Running: sudo apt-get update")
        sh(sudo_cmd(["apt-get", "update"]), check=True, timeout=300)
        log.info("apt-get update: OK")
    except subprocess.TimeoutExpired:
        apt_update_ok = False
        log.error("apt-get update: TIMEOUT (300s)")
    except Exception as e:
        apt_update_ok = False
        log.error("apt-get update: FAILED (%s)", e)

    unattended_ok = True
    security_note: str | None = None
    try:
        log.info("Running: sudo unattended-upgrade -d")
        cp = sh(sudo_cmd(["unattended-upgrade", "-d"]), check=False, timeout=DEFAULT_TIMEOUT)
        unattended_ok = cp.returncode == 0
        security_note = extract_last_line(cp.stdout)
        log.info("unattended-upgrade: %s (rc=%d)", "OK" if unattended_ok else "FAIL", cp.returncode)
    except subprocess.TimeoutExpired:
        unattended_ok = False
        log.error("unattended-upgrade: TIMEOUT (%ds)", DEFAULT_TIMEOUT)
    except Exception as e:
        unattended_ok = False
        log.error("unattended-upgrade: FAILED (%s)", e)

    simulated_ok = True
    sim_summary = ""
    try:
        log.info("Running: sudo apt-get -s upgrade (simulation)")
        cp = sh(sudo_cmd(["apt-get", "-s", "upgrade"]), check=False, timeout=120)
        simulated_ok = cp.returncode == 0
        sim_summary = parse_apt_upgrade_simulation((cp.stdout or "") + "\n" + (cp.stderr or ""))
        log.info("apt-get -s upgrade: %s; summary=%s", "OK" if simulated_ok else "FAIL", sim_summary)
    except subprocess.TimeoutExpired:
        simulated_ok = False
        log.error("apt-get -s upgrade: TIMEOUT (120s)")
    except Exception as e:
        simulated_ok = False
        log.error("apt-get -s upgrade: FAILED (%s)", e)

    upgradable: list[str] = []
    try:
        upgradable = list_upgradable()
        log.info("Upgradable packages found: %d", len(upgradable))
    except subprocess.TimeoutExpired:
        log.error("list_upgradable: TIMEOUT")
    except Exception as e:
        log.error("list_upgradable: FAILED (%s)", e)

    updated_pkgs = parse_recent_upgrades_from_history(hours=APT_HISTORY_HOURS)
    log.info("Recently updated packages (last %dh): %d", APT_HISTORY_HOURS, len(updated_pkgs))

    result = RunResult(
        ranAt=ran_at,
        aptUpdateOk=apt_update_ok,
        unattendedOk=unattended_ok,
        simulatedOk=simulated_ok,
        updatedPackages=updated_pkgs,
        plannedApplied=[],
        securityNote=security_note,
        upgradable=upgradable,
        simulateSummary=sim_summary,
    )
    save_json(LAST_RUN_PATH, result.__dict__)
    log.info("Saved last_run.json")

    # Load and update tracked packages
    tracked = load_json(TRACK_PATH, {"createdAt": ran_at, "items": {}})
    items: dict[str, Any] = tracked.get("items") or {}

    # Track new packages
    new_tracked = 0
    for pkg in upgradable:
        if pkg not in items:
            new_tracked += 1
            items[pkg] = {
                "firstSeenAt": ran_at,
                "reviewedAt": None,
                "planned": False,
                "blocked": False,
                "note": None,
            }

    # Cleanup: remove packages no longer upgradable (unless blocked/planned)
    upgradable_set = set(upgradable)
    removed = 0
    to_remove = []
    for pkg, meta in items.items():
        if pkg not in upgradable_set:
            # Keep if blocked or planned (user made a decision)
            if not meta.get("blocked") and not meta.get("planned"):
                to_remove.append(pkg)
    for pkg in to_remove:
        del items[pkg]
        removed += 1

    if removed > 0:
        log.info("Cleanup: removed %d packages no longer upgradable", removed)

    tracked["items"] = items
    save_json(TRACK_PATH, tracked)
    log.info("Updated tracked.json: %d new, %d removed, %d total", new_tracked, removed, len(items))

    # Log summary of planned/blocked decisions
    planned_count = sum(1 for m in items.values() if m.get("planned") and not m.get("blocked"))
    blocked_count = sum(1 for m in items.values() if m.get("blocked"))
    log.info("Tracking summary: planned=%d, blocked=%d", planned_count, blocked_count)

    # Run pkg_maint.py for npm/brew checks
    try:
        log.info("Running: pkg_maint.py for npm/brew checks")
        pkg_maint_path = Path(__file__).parent / "pkg_maint.py"
        if pkg_maint_path.exists():
            cp = subprocess.run(
                ["python3", str(pkg_maint_path)],
                capture_output=True, text=True, timeout=120
            )
            if cp.returncode == 0:
                log.info("pkg_maint.py: OK")
            else:
                log.warning("pkg_maint.py: rc=%d, err=%s", cp.returncode, cp.stderr[:200])
        else:
            log.warning("pkg_maint.py not found at %s", pkg_maint_path)
    except Exception as e:
        log.error("pkg_maint.py failed: %s", e)

    log.info("=== run_6am END (success) ===")
    return result


def render_report(now_msk_label: str = "09:00 MSK") -> str:
    log.info("=== report_9am START ===")
    log.info("Reading state files: last_run=%s, tracked=%s", LAST_RUN_PATH, TRACK_PATH)
    last = load_json(LAST_RUN_PATH, None)
    tracked = load_json(TRACK_PATH, {"items": {}})

    if not last:
        log.warning("No last_run.json found")
        log.info("=== report_9am END ===")
        return "🕘 Отчёт (09:00 MSK)\n\n⚠️ Нет данных: задача 06:00 ещё не запускалась или не смогла сохранить состояние."

    updated = last.get("updatedPackages") or []
    applied_planned = last.get("plannedApplied") or []
    sim = last.get("simulateSummary") or ""

    items: dict[str, Any] = (tracked.get("items") or {})

    tracked_pkgs = sorted([p for p, meta in items.items() if not meta.get("reviewedAt") and not meta.get("blocked")])
    planned_pkgs = sorted([p for p, meta in items.items() if meta.get("planned") and not meta.get("blocked")])
    blocked_pkgs = sorted([p for p, meta in items.items() if meta.get("blocked")])

    def fmt_list(pkgs: list[str], max_n: int = 25) -> str:
        if not pkgs:
            return "—"
        if len(pkgs) <= max_n:
            return ", ".join(pkgs)
        return ", ".join(pkgs[:max_n]) + f" …(+{len(pkgs)-max_n})"

    lines: list[str] = []

    lines.append(f"🕘 Отчёт ({now_msk_label})")
    lines.append("")

    lines.append("⚙️ Сегодня в 06:00:")
    lines.append(f"- apt update: {'OK' if last.get('aptUpdateOk') else 'FAIL'}")
    lines.append(f"- security updates (unattended-upgrade): {'OK' if last.get('unattendedOk') else 'FAIL'}")
    lines.append(f"- симуляция upgrade: {'OK' if last.get('simulatedOk') else 'FAIL'}; {sim}")
    lines.append(f"- обновилось (любые apt апдейты): {fmt_list(updated)}")
    lines.append("")

    lines.append("✅ Сегодня применено (из запланированного):")
    lines.append(f"- apt (non-security planned): {fmt_list(applied_planned)}")
    lines.append("")

    lines.append("🔎 Отслеживаем (не-security):")
    lines.append(f"- кандидаты: {fmt_list(tracked_pkgs)}")
    if blocked_pkgs:
        lines.append(f"- ⚠️ заблокировано из-за багов/рисков: {fmt_list(blocked_pkgs)}")
    lines.append("")

    lines.append("📅 Запланировано на завтра 06:00:")
    lines.append("- security updates + симуляция (всегда)")
    lines.append(f"- apt (non-security planned): {fmt_list(planned_pkgs)}")

    # Add npm/brew sections
    npm_tracked = load_json(STATE_DIR / "npm_tracked.json", {"items": {}})
    brew_tracked = load_json(STATE_DIR / "brew_tracked.json", {"items": {}})
    
    npm_items = npm_tracked.get("items", {})
    brew_items = brew_tracked.get("items", {})
    
    npm_outdated = [k for k, v in npm_items.items() if not v.get("blocked")]
    brew_outdated = [k for k, v in brew_items.items() if not v.get("blocked")]
    npm_blocked = [k for k, v in npm_items.items() if v.get("blocked")]
    brew_blocked = [k for k, v in brew_items.items() if v.get("blocked")]
    
    if npm_items or brew_items:
        lines.append("")
        lines.append("📦 Другие пакетные менеджеры:")
        
        if npm_items:
            lines.append(f"- npm global outdated: {fmt_list(npm_outdated, max_n=5)}")
            if npm_blocked:
                lines.append(f"  ⚠️ npm blocked: {fmt_list(npm_blocked, max_n=3)}")
        
        if brew_items:
            lines.append(f"- brew outdated: {fmt_list(brew_outdated, max_n=5)}")
            if brew_blocked:
                lines.append(f"  ⚠️ brew blocked: {fmt_list(brew_blocked, max_n=3)}")
    
    # Add skills section
    rc, stdout, stderr = subprocess.run(
        ["clawhub", "list"], capture_output=True, text=True, timeout=30
    ).returncode, "", ""
    if rc == 0:
        lines.append("")
        lines.append("🧩 OpenClaw Skills:")
        lines.append("- Автообновление при каждом запуске (без карантина)")
        result = subprocess.run(
            ["clawhub", "list"], capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout:
            skill_count = len([l for l in result.stdout.strip().split('\n') if l.strip()])
            lines.append(f"- Установлено: {skill_count} скиллов")

    log.info("Report generated: updated=%d, tracked=%d, planned=%d, blocked=%d",
             len(updated), len(tracked_pkgs), len(planned_pkgs), len(blocked_pkgs))
    log.info("=== report_9am END ===")
    return "\n".join(lines)


def main() -> int:
    global _dry_run, _verbose, log

    ap = argparse.ArgumentParser(
        description="Apt maintenance helper for sys-updater.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 apt_maint.py run_6am           # Run daily maintenance
  python3 apt_maint.py run_6am --dry-run # Simulate without executing sudo commands
  python3 apt_maint.py report_9am        # Generate Telegram report
  python3 apt_maint.py report_9am -v     # Generate report with verbose logging
""",
    )
    ap.add_argument("mode", choices=["run_6am", "report_9am"], help="Operation mode")
    ap.add_argument(
        "--dry-run", "-n",
        action="store_true",
        help="Don't execute sudo commands, just log what would happen",
    )
    ap.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Also log to console (stderr)",
    )
    args = ap.parse_args()

    _dry_run = args.dry_run
    _verbose = args.verbose

    # Reconfigure logging if verbose requested
    if _verbose:
        log = _setup_logging(verbose=True)

    if _dry_run:
        log.info("DRY-RUN mode enabled: sudo commands will be skipped")

    exit_code = 0
    try:
        if args.mode == "run_6am":
            with LockFile(LOCK_FILE):
                run_6am()
        elif args.mode == "report_9am":
            print(render_report())
        else:
            log.error("Unknown mode: %s", args.mode)
            exit_code = 2
    except RuntimeError as e:
        # LockFile error (another instance running)
        log.error("%s", e)
        print(f"Error: {e}", file=sys.stderr)
        exit_code = 1
    except Exception as e:
        log.exception("Unhandled exception in mode=%s: %s", args.mode, e)
        exit_code = 1

    if exit_code != 0:
        log.error("Exiting with code %d", exit_code)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/pkg_maint.py

```python
#!/usr/bin/env python3
"""Package manager maintenance helper for OpenClaw host (sys-updater extension).

Extends apt_maint.py to support npm and brew package managers with
the same conservative workflow: track -> review after 2 days -> upgrade.

Modes:
- check: Update tracked state (run during run_6am)
- review: Review packages for bugs/risks (manual or cron after 2 days)
- upgrade: Apply planned upgrades (manual or auto after review)

Conservative by design:
- Non-security upgrades are tracked for 2 days before auto-upgrade
- User can block packages with known bugs
- Security updates (not typical for npm/brew) would need manual handling
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

# === Directories (same as apt_maint.py) ===
BASE_DIR = Path(os.getenv("SYS_UPDATER_BASE_DIR", "/home/moltuser/clawd/sys-updater"))
STATE_DIR = Path(os.getenv("SYS_UPDATER_STATE_DIR", BASE_DIR / "state" / "apt"))
LOG_DIR = Path(os.getenv("SYS_UPDATER_LOG_DIR", BASE_DIR / "state" / "logs"))

NPM_TRACK_PATH = STATE_DIR / "npm_tracked.json"
BREW_TRACK_PATH = STATE_DIR / "brew_tracked.json"

REVIEW_DAYS = 2  # Same as apt policy

# ClawHub / OpenClaw skills - update immediately without quarantine
SKILLS_WORKDIR = Path(os.getenv("CLAWHUB_WORKDIR", "/home/moltuser/clawd"))
SKILLS_DIR = SKILLS_WORKDIR / "skills"

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger("pkg_maint")


def sh(cmd: list[str], check: bool = False, timeout: int = 60) -> tuple[int, str, str]:
    """Run command, return (returncode, stdout, stderr)."""
    try:
        result = subprocess.run(
            cmd, text=True, capture_output=True, check=check, timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr
    except FileNotFoundError:
        return 127, "", f"Command not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return -1, "", "Command timed out"


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def parse_iso(ts: str) -> datetime:
    """Parse ISO timestamp string to datetime."""
    ts = ts.replace("Z", "+00:00")
    return datetime.fromisoformat(ts)


def check_npm() -> dict[str, Any]:
    """Check for outdated npm global packages."""
    result = {"installed": False, "outdated": []}
    
    rc, _, _ = sh(["npm", "--version"])
    if rc != 0:
        return result
    
    result["installed"] = True
    rc, stdout, stderr = sh(["npm", "outdated", "-g", "--json", "--depth=0"], timeout=30)
    
    if rc not in (0, 1):
        log.warning("npm outdated failed: %s", stderr)
        return result
    
    try:
        data = json.loads(stdout) if stdout else {}
        for pkg, info in data.items():
            result["outdated"].append({
                "name": pkg,
                "current": info.get("current", "?"),
                "wanted": info.get("wanted", "?"),
                "latest": info.get("latest", "?"),
                "location": info.get("location", "global"),
            })
    except json.JSONDecodeError:
        log.warning("Failed to parse npm outdated output")
    
    return result


def check_brew() -> dict[str, Any]:
    """Check for outdated brew packages."""
    result = {"installed": False, "outdated": []}
    
    rc, _, _ = sh(["brew", "--version"])
    if rc != 0:
        return result
    
    result["installed"] = True
    rc, stdout, stderr = sh(["brew", "outdated", "--json"], timeout=30)
    
    if rc != 0:
        log.warning("brew outdated failed: %s", stderr)
        return result
    
    try:
        data = json.loads(stdout) if stdout else {}
        for pkg in data.get("formulae", []):
            result["outdated"].append({
                "name": pkg.get("name"),
                "current": pkg.get("installed_versions", ["?"])[0],
                "latest": pkg.get("current_version", "?"),
                "type": "formula",
            })
        for pkg in data.get("casks", []):
            result["outdated"].append({
                "name": pkg.get("name"),
                "current": pkg.get("installed_versions", ["?"])[0],
                "latest": pkg.get("current_version", "?"),
                "type": "cask",
            })
    except json.JSONDecodeError:
        log.warning("Failed to parse brew outdated output")
    
    return result


def check_skills() -> dict[str, Any]:
    """Check for outdated ClawHub/OpenClaw skills and update immediately."""
    result = {"installed": False, "checked": [], "updated": [], "failed": []}
    
    # Check clawhub is available
    rc, _, _ = sh(["clawhub", "--version"])
    if rc != 0:
        log.debug("clawhub not available")
        return result
    
    result["installed"] = True
    
    # Get list of installed skills
    rc, stdout, stderr = sh(["clawhub", "list", "--json"], timeout=30)
    if rc != 0:
        log.warning("clawhub list failed: %s", stderr)
        return result
    
    try:
        skills = json.loads(stdout) if stdout else []
    except json.JSONDecodeError:
        log.warning("Failed to parse clawhub list output")
        return result
    
    if not skills:
        log.info("No skills installed")
        return result
    
    # Check each skill for updates
    for skill in skills:
        slug = skill.get("slug") or skill.get("name")
        if not slug:
            continue
        
        result["checked"].append(slug)
        current_version = skill.get("version", "?")
        
        log.info("Checking skill: %s (current: %s)", slug, current_version)
        
        # Try to update (clawhub update will skip if already latest)
        rc, stdout, stderr = sh(["clawhub", "update", slug], timeout=120)
        
        if rc == 0:
            # Check if actually updated by looking for upgrade message
            if "upgraded" in stdout.lower() or "updated" in stdout.lower():
                log.info("Updated skill: %s", slug)
                result["updated"].append({
                    "name": slug,
                    "previous": current_version,
                    "status": "updated"
                })
            else:
                log.debug("Skill %s already up to date", slug)
        else:
            log.error("Failed to update skill %s: %s", slug, stderr[:200])
            result["failed"].append({"name": slug, "error": stderr[:200]})
    
    return result


def upgrade_skills(dry_run: bool = False) -> str:
    """Upgrade all skills immediately (no quarantine for skills)."""
    log.info("=== SKILLS UPGRADE START (dry_run=%s) ===", dry_run)
    
    if dry_run:
        # clawhub doesn't support --dry-run, just list skills
        rc, stdout, stderr = sh(["clawhub", "list"], timeout=60)
        if rc != 0:
            return f"❌ clawhub list failed: {stderr[:200]}"
        
        lines = ["🔍 Skills (dry-run not supported by clawhub):"]
        lines.append("Will check and update all installed skills")
        lines.append("\nInstalled skills:")
        lines.append(stdout if stdout else "No skills found")
        return "\n".join(lines)
    
    # Real update
    result = check_skills()
    
    lines = ["📦 Обновление скиллов OpenClaw:"]
    
    if result["updated"]:
        lines.append(f"✅ Обновлено: {len(result['updated'])}")
        for skill in result["updated"]:
            lines.append(f"   - {skill['name']}")
    
    if result["failed"]:
        lines.append(f"❌ Ошибки: {len(result['failed'])}")
        for skill in result["failed"]:
            lines.append(f"   - {skill['name']}: {skill['error'][:80]}")
    
    if not result["updated"] and not result["failed"]:
        lines.append("✓ Все скиллы актуальны")
    
    log.info("Skills: checked=%d, updated=%d, failed=%d",
             len(result["checked"]), len(result["updated"]), len(result["failed"]))
    log.info("=== SKILLS UPGRADE END ===")
    return "\n".join(lines)


def load_tracked(path: Path) -> dict:
    """Load tracked packages state."""
    if path.exists():
        try:
            with open(path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            log.warning("Failed to load %s: %s", path, e)
    return {"items": {}, "lastCheck": None, "createdAt": now_iso()}


def save_tracked(path: Path, data: dict) -> None:
    """Save tracked packages state."""
    try:
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
    except IOError as e:
        log.error("Failed to save %s: %s", path, e)


def update_tracked(
    tracked: dict,
    current_outdated: list[dict],
    manager: str
) -> tuple[dict, int, int]:
    """Update tracked packages with current state. Returns (tracked, new_count, removed_count)."""
    items = tracked.get("items", {})
    now = now_iso()
    new_count = 0
    
    # Mark packages no longer outdated
    current_names = {p["name"] for p in current_outdated}
    to_remove = []
    for name in list(items.keys()):
        if name not in current_names:
            # Keep if blocked or planned (user made a decision)
            if not items[name].get("blocked") and not items[name].get("planned"):
                to_remove.append(name)
    
    for name in to_remove:
        del items[name]
        log.info("Removed %s from tracking (no longer outdated)", name)
    
    # Add/update outdated packages
    for pkg in current_outdated:
        name = pkg["name"]
        if name not in items:
            new_count += 1
            items[name] = {
                "firstSeenAt": now,
                "reviewedAt": None,
                "planned": False,
                "blocked": False,
                "note": None,
            }
            log.info("Added %s to tracking (first seen)", name)
        
        items[name]["currentVersion"] = pkg.get("current", "?")
        items[name]["latestVersion"] = pkg.get("latest", pkg.get("wanted", "?"))
        items[name]["type"] = pkg.get("type", "package")
        items[name]["manager"] = manager
    
    tracked["items"] = items
    tracked["lastCheck"] = now
    return tracked, new_count, len(to_remove)


def is_due_for_review(item: dict, days: int = REVIEW_DAYS) -> bool:
    """Check if package is due for review (firstSeenAt + days has passed)."""
    first_seen = item.get("firstSeenAt")
    if not first_seen:
        return False
    
    try:
        first_dt = parse_iso(first_seen)
        cutoff = first_dt + timedelta(days=days)
        return now_utc() >= cutoff
    except (ValueError, TypeError):
        return False


def check_mode() -> None:
    """Run check mode: update tracked state."""
    log.info("=== CHECK MODE START ===")
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    
    # Check npm
    log.info("Checking npm packages...")
    npm_result = check_npm()
    npm_tracked = load_tracked(NPM_TRACK_PATH)
    npm_tracked, npm_new, npm_removed = update_tracked(npm_tracked, npm_result["outdated"], "npm")
    save_tracked(NPM_TRACK_PATH, npm_tracked)
    log.info("NPM: %d outdated (%d new, %d removed)", 
             len(npm_result["outdated"]), npm_new, npm_removed)
    
    # Check brew
    log.info("Checking brew packages...")
    brew_result = check_brew()
    brew_tracked = load_tracked(BREW_TRACK_PATH)
    brew_tracked, brew_new, brew_removed = update_tracked(brew_tracked, brew_result["outdated"], "brew")
    save_tracked(BREW_TRACK_PATH, brew_tracked)
    log.info("Brew: %d outdated (%d new, %d removed)", 
             len(brew_result["outdated"]), brew_new, brew_removed)
    
    # Summary
    planned_count = sum(1 for v in npm_tracked.get("items", {}).values() if v.get("planned"))
    planned_count += sum(1 for v in brew_tracked.get("items", {}).values() if v.get("planned"))
    blocked_count = sum(1 for v in npm_tracked.get("items", {}).values() if v.get("blocked"))
    blocked_count += sum(1 for v in brew_tracked.get("items", {}).values() if v.get("blocked"))
    
    log.info("Summary: planned=%d, blocked=%d", planned_count, blocked_count)
    
    # Update skills immediately (no quarantine for skills)
    log.info("Updating OpenClaw skills...")
    skills_result = check_skills()
    if skills_result["installed"]:
        log.info("Skills: checked=%d, updated=%d, failed=%d",
                 len(skills_result["checked"]), len(skills_result["updated"]), len(skills_result["failed"]))
    else:
        log.info("clawhub not available, skipping skills")
    
    log.info("=== CHECK MODE END ===")


def review_mode() -> str:
    """Review packages due for review (2+ days old). Web search for bugs."""
    log.info("=== REVIEW MODE START ===")
    
    npm_tracked = load_tracked(NPM_TRACK_PATH)
    brew_tracked = load_tracked(BREW_TRACK_PATH)
    
    review_list = []
    
    # Find npm packages due for review
    for name, meta in npm_tracked.get("items", {}).items():
        if meta.get("reviewedAt") or meta.get("blocked") or meta.get("planned"):
            continue
        if is_due_for_review(meta):
            review_list.append({
                "name": name,
                "manager": "npm",
                "current": meta.get("currentVersion", "?"),
                "latest": meta.get("latestVersion", "?"),
                "firstSeen": meta.get("firstSeenAt"),
            })
    
    # Find brew packages due for review
    for name, meta in brew_tracked.get("items", {}).items():
        if meta.get("reviewedAt") or meta.get("blocked") or meta.get("planned"):
            continue
        if is_due_for_review(meta):
            review_list.append({
                "name": name,
                "manager": "brew",
                "current": meta.get("currentVersion", "?"),
                "latest": meta.get("latestVersion", "?"),
                "type": meta.get("type", "formula"),
                "firstSeen": meta.get("firstSeenAt"),
            })
    
    if not review_list:
        log.info("No packages due for review")
        return "Нет пакетов для ревью (все новые, не прошло 2 дня, или уже обработаны)."
    
    # Build report
    lines = ["📋 Пакеты для ревью (прошло 2+ дней):"]
    for pkg in review_list:
        lines.append(f"  - {pkg['name']} ({pkg['manager']}): {pkg['current']} → {pkg['latest']}")
    
    lines.append("")
    lines.append("🔍 Рекомендация: проверь эти пакеты на наличие багов/регрессий")
    lines.append("   перед автоматическим обновлением.")
    lines.append("")
    lines.append("Действия:")
    lines.append("  1. Поискать 'package_name latest version bug regression' в Google")
    lines.append("  2. Если найдены серьезные проблемы → заблокировать")
    lines.append("  3. Если всё чисто → пометить planned=True для обновления")
    
    log.info("Found %d packages for review", len(review_list))
    return "\n".join(lines)


def upgrade_mode(dry_run: bool = False) -> str:
    """Apply planned upgrades. Same as apt workflow."""
    log.info("=== UPGRADE MODE START (dry_run=%s) ===", dry_run)
    
    npm_tracked = load_tracked(NPM_TRACK_PATH)
    brew_tracked = load_tracked(BREW_TRACK_PATH)
    
    npm_upgraded = []
    brew_upgraded = []
    failed = []
    
    # Upgrade npm packages marked as planned
    for name, meta in npm_tracked.get("items", {}).items():
        if not meta.get("planned") or meta.get("blocked"):
            continue
        
        log.info("Upgrading npm package: %s", name)
        if dry_run:
            log.info("[DRY-RUN] Would run: npm update -g %s", name)
            npm_upgraded.append(name)
        else:
            rc, stdout, stderr = sh(["npm", "update", "-g", name], timeout=120)
            if rc == 0:
                log.info("Successfully upgraded %s", name)
                npm_upgraded.append(name)
                # Mark as no longer tracked (will be removed on next check)
                meta["planned"] = False
            else:
                log.error("Failed to upgrade %s: %s", name, stderr[:200])
                failed.append((name, "npm", stderr[:200]))
    
    # Upgrade brew packages marked as planned
    for name, meta in brew_tracked.get("items", {}).items():
        if not meta.get("planned") or meta.get("blocked"):
            continue
        
        log.info("Upgrading brew package: %s", name)
        if dry_run:
            log.info("[DRY-RUN] Would run: brew upgrade %s", name)
            brew_upgraded.append(name)
        else:
            rc, stdout, stderr = sh(["brew", "upgrade", name], timeout=120)
            if rc == 0:
                log.info("Successfully upgraded %s", name)
                brew_upgraded.append(name)
                meta["planned"] = False
            else:
                log.error("Failed to upgrade %s: %s", name, stderr[:200])
                failed.append((name, "brew", stderr[:200]))
    
    # Save updated state
    save_tracked(NPM_TRACK_PATH, npm_tracked)
    save_tracked(BREW_TRACK_PATH, brew_tracked)
    
    # Build report
    lines = ["🚀 Результат обновления:"]
    
    if npm_upgraded:
        lines.append(f"✅ npm: {', '.join(npm_upgraded)}")
    if brew_upgraded:
        lines.append(f"✅ brew: {', '.join(brew_upgraded)}")
    if failed:
        lines.append(f"❌ Ошибки: {len(failed)}")
        for name, manager, err in failed:
            lines.append(f"   - {name} ({manager}): {err[:100]}")
    
    if not npm_upgraded and not brew_upgraded and not failed:
        lines.append("Нет запланированных пакетов для обновления.")
    
    log.info("=== UPGRADE MODE END ===")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Package manager maintenance for npm/brew/skills (like apt workflow).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Modes:
  check    - Update tracked state + auto-update skills (run daily in run_6am)
  review   - Show packages due for bug review (after 2 days)
  upgrade  - Apply planned npm/brew upgrades
  skills   - Update OpenClaw skills immediately (no quarantine)

Examples:
  python3 pkg_maint.py check              # Daily check + auto skills update
  python3 pkg_maint.py review             # Review packages after 2 days
  python3 pkg_maint.py upgrade --dry-run  # Simulate npm/brew upgrade
  python3 pkg_maint.py upgrade            # Apply npm/brew upgrades
  python3 pkg_maint.py skills --dry-run   # Check skill updates
""",
    )
    ap.add_argument("mode", choices=["check", "review", "upgrade", "skills"], help="Operation mode")
    ap.add_argument("--dry-run", "-n", action="store_true", help="Don't actually upgrade")
    args = ap.parse_args()
    
    if args.mode == "check":
        check_mode()
    elif args.mode == "review":
        print(review_mode())
    elif args.mode == "upgrade":
        print(upgrade_mode(dry_run=args.dry_run))
    elif args.mode == "skills":
        print(upgrade_skills(dry_run=args.dry_run))


if __name__ == "__main__":
    main()
```

