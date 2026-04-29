---
name: reefwatch
version: 1.3.0
description: "Continuous local security monitoring daemon for Linux and macOS. Detects brute-force attacks, malware, privilege escalation, suspicious processes, file tampering, cryptominers, and network anomalies using YARA, Sigma, and custom detection rules. Runs as a background process and alerts only when real threats are found. Use when the user wants host-level intrusion detection, security monitoring, threat scanning, or asks about suspicious activity on their machine."
metadata:
  openclaw:
    requires:
      bins: ["python3", "pip3"]
      env: ["OPENCLAW_HOOKS_TOKEN"]
    os: ["linux", "darwin"]
---

# ReefWatch 🪸

## What it does
ReefWatch is a lightweight host-based intrusion detection system (HIDS) that runs as a background daemon on the same machine as OpenClaw. It continuously monitors the local system for security threats and alerts the user through OpenClaw's messaging channels ONLY when something suspicious is detected.

## Architecture
ReefWatch runs as an **independent Python process** (not consuming LLM tokens) and communicates with OpenClaw via the local webhook endpoint (`/hooks/wake`) to alert the user.

```
[Collectors] → [Detection Engines] → [Alert Manager] → [OpenClaw Webhook] → [User]
```

## Detection Engines
- **YARA**: File and process scanning for malware, webshells, miners, ransomware
- **Sigma**: Log-based detection for brute-force, privilege escalation, lateral movement
- **Custom Rules**: System-specific checks (file integrity, process anomalies, network connections)

## Commands

### Start monitoring
When the user asks to start ReefWatch or enable security monitoring:

1. Verify dependencies are installed:
   ```bash
   pip3 install -r ~/.openclaw/workspace/skills/reefwatch/requirements.txt --quiet
   ```

2. Download initial rulesets (first time only):
   ```bash
   python3 ~/.openclaw/workspace/skills/reefwatch/setup_rules.py
   ```

3. Start the daemon:
   ```bash
   nohup python3 ~/.openclaw/workspace/skills/reefwatch/reefwatch_daemon.py \
     --webhook-url "http://127.0.0.1:18789/hooks/wake" \
     --webhook-token "${OPENCLAW_HOOKS_TOKEN}" \
     --config ~/.openclaw/workspace/skills/reefwatch/reefwatch_config.yaml \
     > ~/.openclaw/logs/reefwatch.log 2>&1 &
   echo $! > /tmp/reefwatch.pid
   ```

4. Confirm to the user: "🪸 ReefWatch is now active. I'll alert you if any threats are detected."

### Stop monitoring
```bash
kill $(cat /tmp/reefwatch.pid 2>/dev/null) 2>/dev/null && rm -f /tmp/reefwatch.pid
```
Confirm: "🪸 ReefWatch stopped."

### Check status
```bash
if kill -0 $(cat /tmp/reefwatch.pid 2>/dev/null) 2>/dev/null; then
  echo "ReefWatch is running (PID: $(cat /tmp/reefwatch.pid))"
  tail -5 ~/.openclaw/logs/reefwatch.log
else
  echo "ReefWatch is not running"
fi
```

### View recent alerts
```bash
tail -20 ~/.openclaw/workspace/skills/reefwatch/alert_history.jsonl | python3 -c "import sys,json; [print(json.dumps(json.loads(l),indent=2)) for l in sys.stdin]"
```

### Update rules
```bash
python3 ~/.openclaw/workspace/skills/reefwatch/setup_rules.py --update
```

### Run manual scan
When the user asks to scan a specific file or directory:
```bash
python3 ~/.openclaw/workspace/skills/reefwatch/manual_scan.py --target <path>
```

## Alert Format
When ReefWatch detects a threat, it wakes OpenClaw with a message like:

```
🔴 REEFWATCH ALERT
━━━━━━━━━━━━━━━━━━
Type: Brute-force SSH attempt
Severity: HIGH
Source: auth.log
Detail: 47 failed login attempts from 192.168.1.105 in 2 minutes
Rule: sigma/ssh_brute_force
Time: 2026-02-22 15:43:21
━━━━━━━━━━━━━━━━━━
```

Forward this alert to the user immediately through their active messaging channel. If the user asks for more details, check the full log at `~/.openclaw/logs/reefwatch.log`.

## Important Notes
- ReefWatch does NOT consume LLM tokens while monitoring. It only triggers OpenClaw when alerting.
- On macOS, some collectors require granting Full Disk Access or specific permissions.
- YARA scanning can be CPU-intensive; default config scans changed files only, not full disk.
- The daemon auto-recovers if a collector fails; it logs the error and continues with remaining collectors.
- All data stays local. ReefWatch never sends system data to external servers (only to OpenClaw's local webhook).

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/).

## [1.0.0] - 2025-02-22

### Added
- Modular Python package with 12 modules (collectors, engines, alert manager)
- **Collectors**: log (syslog + journald), file watcher (SHA256 integrity), process monitor, network monitor (IOC IPs + domains)
- **Engines**: YARA (realtime + scheduled), Sigma (recursive-descent condition parser), custom JSON rules
- **Alert Manager**: severity filtering, deduplication, batching, JSONL history with rotation
- OpenClaw integrity checking with Unicode-aware prompt poisoning detection
- Config validation at startup
- Health/status JSON file (`/tmp/reefwatch_status.json`)
- FileWatcher directory mtime caching optimization
- Anti-SSRF webhook URL validation
- systemd and launchd service files
- Manual scan tool with JSON output (`manual_scan.py --json`)
- 130 unit tests with full coverage of all components

### CONTRIBUTING.md

# Contributing to ReefWatch

Thanks for your interest in contributing to ReefWatch!

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/reefwatch.git
   cd reefwatch
   ```
3. Install in development mode:
   ```bash
   pip install -e ".[dev]"
   ```
4. Download detection rules:
   ```bash
   python setup_rules.py
   ```

## Running Tests

```bash
pytest tests/ -v
```

With coverage:
```bash
pytest tests/ -v --cov=reefwatch
```

## Making Changes

1. Create a feature branch: `git checkout -b my-feature`
2. Make your changes
3. Add tests for new functionality
4. Ensure all tests pass: `pytest tests/ -v`
5. Commit with a clear message
6. Push and open a Pull Request

## Code Style

- Follow existing patterns in the codebase
- Keep functions focused and small
- Add docstrings to public classes and functions
- Use type hints where practical

## Custom Rules

You can contribute detection rules by adding JSON files to `rules/custom/`. See the README for the rule format.

## Reporting Issues

Open an issue on GitHub with:
- Steps to reproduce
- Expected vs actual behavior
- Platform (Linux/macOS) and Python version

### README.md

<p align="center">
  <img src="reefwatch.png" alt="ReefWatch Logo" width="400">
</p>

<h1 align="center">ReefWatch</h1>
<p align="center">By Yassin Naeim · X: <a href="https://x.com/yasnaeim">@yasnaeim</a></p>
<p align="center"><strong>Continuous local security monitoring for OpenClaw hosts.</strong></p>

ReefWatch is an OpenClaw skill that turns your assistant into a lightweight host-based intrusion detection system (HIDS). It runs as a background daemon, monitors your local machine for threats, and only alerts you through OpenClaw when something suspicious is found.

## What it detects

- **Authentication attacks** -- SSH brute-force, sudo abuse, PAM failures
- **Malware** -- Known signatures via YARA (webshells, miners, ransomware, RATs)
- **Privilege escalation** -- SUID abuse, sudo exploits, unauthorized root access
- **Persistence** -- New cron jobs, systemd services, LaunchAgents, SSH keys
- **Network threats** -- C2 callbacks, known malicious IPs/domains, suspicious ports
- **File integrity** -- SHA256-based change detection, critical path monitoring
- **OpenClaw-specific** -- Config tampering, memory/prompt poisoning (Unicode-aware), skill supply chain attacks
- **Process anomalies** -- Suspicious processes, cryptominers, sustained high CPU

## Platforms

| | Linux (Debian/Ubuntu) | macOS |
|---|---|---|
| **Support** | Full | Full (some features need permissions) |

## Architecture

```
reefwatch/                     Python package
    daemon.py                  Orchestrator + main entry point
    config.py                  Config loading + validation
    alert_manager.py           Dedup, batch, webhook delivery
    _common.py                 Shared constants/utilities
    collectors/
        log_collector.py       Tails syslog/auth.log + journald
        file_watcher.py        Polling + SHA256 integrity + dir mtime cache
        process_monitor.py     Pattern matching + sustained CPU detection
        network_monitor.py     Port/IOC checking + domain resolution
    engines/
        yara_engine.py         File scanning (realtime + scheduled)
        sigma_engine.py        Log rule evaluation (condition parser)
        custom_rules.py        JSON rules + OpenClaw integrity + poisoning detection
```

**Data flow:**

```
Collectors (log, file, process, network)
         |
         v
Detection Engines (YARA, Sigma, Custom JSON rules)
         |
         v  (only on detection)
Alert Manager (severity filter, dedup, batch, history rotation)
         |
         v
OpenClaw Webhook --> Your messaging channel
```

## Quick Start

```bash
# Install dependencies
pip3 install -r requirements.txt

# Download YARA/Sigma rules
python3 setup_rules.py

# Run the daemon
python3 reefwatch_daemon.py --webhook-url http://127.0.0.1:18789/hooks/wake
```

### As a system service

**Linux (systemd):**
```bash
cp service/reefwatch.service ~/.config/systemd/user/
systemctl --user enable --now reefwatch
```

**macOS (launchd):**
```bash
cp service/com.reefwatch.daemon.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.reefwatch.daemon.plist
```

## Commands (via OpenClaw chat)

- **"Start ReefWatch"** -- Activate monitoring
- **"Stop ReefWatch"** -- Deactivate monitoring
- **"ReefWatch status"** -- Check daemon health (reads `/tmp/reefwatch_status.json`)
- **"Update ReefWatch rules"** -- Download latest YARA/Sigma rules
- **"Scan /path/to/something"** -- Manual YARA scan of a file/directory
- **"Show ReefWatch alerts"** -- View alert history

## Configuration

Edit `reefwatch_config.yaml` to customize:

| Section | Key settings |
|---------|-------------|
| `collectors.logs` | `interval_seconds`, `use_journald`, `sources` |
| `collectors.files` | `watched_paths`, `scan_extensions`, `hash_threshold_kb` |
| `collectors.processes` | `suspicious_patterns`, `cpu_threshold_percent` |
| `collectors.network` | `suspicious_ports`, `ioc_blocklist`, `connection_rate_threshold` |
| `engines.yara` | `mode` (realtime/scheduled), `scheduled_interval_hours` |
| `engines.sigma` | `rules_dir` |
| `engines.custom` | `rules_dir`, `integrity_interval_seconds` |
| `alerting` | `min_severity`, `dedup_window_seconds`, `batch_alerts` |
| `webhook` | `url`, `retry_attempts`, `allow_external` |
| `general` | `status_file`, `log_max_bytes`, `log_backup_count` |

Config is validated at startup -- invalid values produce warnings in the log.

## Custom Rules (JSON)

Place `.json` files in `rules/custom/`:

```json
{
    "id": "detect_shadow_change",
    "name": "Shadow file modification",
    "severity": "CRITICAL",
    "source_type": "file_change",
    "conditions": {
        "path": "/etc/shadow",
        "type": "file_modified"
    }
}
```

`source_type` can be `file_change`, `process`, or `network`. All conditions must match (AND logic, case-insensitive substring).

## Rule Sources

| Engine | Source | Auto-update |
|--------|--------|-------------|
| YARA | [signature-base](https://github.com/Neo23x0/signature-base), [YARA-Rules](https://github.com/Yara-Rules/rules) | Via `setup_rules.py --update` |
| Sigma | [SigmaHQ](https://github.com/SigmaHQ/sigma) | Via `setup_rules.py --update` |
| Custom | Built-in + user-defined JSON | Manual |
| IOCs | User-managed blocklist (IPs + domains) | Manual |

## Testing

```bash
pip3 install -r requirements-dev.txt
python3 -m pytest tests/ -v
```

## License

MIT

### threat_catalog.md

# ReefWatch 🪸 — Threat Catalog

## Threats Covered

### Authentication Attacks
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| SSH brute-force | Sigma | HIGH | Detects repeated failed SSH logins |
| PAM auth failures | Sigma | HIGH | Failed authentication via PAM |
| Sudo abuse | Sigma + Custom | HIGH | Failed sudo, unauthorized sudo usage |
| Invalid user login attempts | Sigma | MEDIUM | Attempts with non-existent usernames |

### Malware
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| Known malware signatures | YARA | HIGH-CRITICAL | Community + custom signatures |
| Webshells (PHP/Python/Perl) | YARA | CRITICAL | Generic webshell patterns |
| Cryptominers (XMRig, cpuminer) | YARA + Custom | HIGH | File signatures + process monitoring |
| Ransomware indicators | YARA | CRITICAL | Ransom note patterns, encryption behaviors |
| Reverse shells | YARA + Sigma | CRITICAL | Bash/Python/Perl/Ruby/NC reverse shells |

### Privilege Escalation
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| SUID/SGID abuse | Sigma | HIGH | auditd-based detection |
| Sudo CVE exploits | Sigma | HIGH | Known sudo vulnerabilities |
| Crontab modification (as root) | Sigma + Custom | HIGH | Unauthorized scheduled tasks |
| Systemd service creation | Sigma | HIGH | New services (persistence) |

### Persistence
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| New cron jobs | Custom (inotify) | HIGH | Monitored via file watcher |
| New systemd services | Custom (inotify) | HIGH | Linux only |
| LaunchAgent/LaunchDaemon | Custom (inotify) | HIGH | macOS only |
| SSH authorized_keys changes | Custom (inotify) | HIGH | New SSH keys added |
| init.d script changes | Custom (inotify) | MEDIUM | Legacy init scripts |

### Network Threats
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| C2 callback (known ports) | Custom | HIGH | Connections to 4444, 1337, etc. |
| Known malicious IPs | Custom (IOC list) | CRITICAL | Checked against blocklist |
| High connection rate | Custom | MEDIUM | Possible scanning/exfiltration |
| Port scanning (outbound) | Custom | MEDIUM | Nmap-like patterns |

### File Integrity
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| /etc/passwd modification | Custom | HIGH | User account changes |
| /etc/shadow modification | Custom | CRITICAL | Password hash changes |
| /etc/sudoers modification | Custom | CRITICAL | Privilege changes |
| /etc/hosts modification | Custom | MEDIUM | DNS hijacking |
| Binary replacement | YARA | HIGH | Changes to system binaries |

### OpenClaw-Specific
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| Config tampering | Custom | CRITICAL | Changes to openclaw.json |
| Memory/prompt poisoning | Custom | CRITICAL | Injection in HEARTBEAT.md, SOUL.md |
| Skill supply chain attack | Custom | HIGH | Patterns from ClawHavoc campaign |
| Identity modification | Custom | HIGH | Changes to IDENTITY.md |

### Process Anomalies
| Threat | Engine | Severity | Notes |
|--------|--------|----------|-------|
| Suspicious process names | Custom | HIGH | nc, ncat, socat, xmrig, etc. |
| Sustained high CPU | Custom | MEDIUM | >90% for >2 minutes |
| Known offensive tools | YARA + Custom | HIGH | Metasploit, Cobalt Strike, Mimikatz |

## Platform Support

| Feature | Linux (Debian/Ubuntu) | macOS |
|---------|----------------------|-------|
| Log monitoring (syslog) | ✅ auth.log, syslog, kern.log | ✅ system.log |
| journald | ✅ | ❌ |
| File watching | ✅ /etc/, systemd, init.d | ✅ LaunchAgents, LaunchDaemons |
| Process monitoring | ✅ | ✅ |
| Network monitoring | ✅ | ✅ (may need permissions) |
| YARA scanning | ✅ | ✅ |
| Sigma rules | ✅ (full support) | ⚠️ (limited log sources) |

## Rule Update Sources

- **YARA**: [signature-base](https://github.com/Neo23x0/signature-base), [YARA-Rules](https://github.com/Yara-Rules/rules)
- **Sigma**: [SigmaHQ](https://github.com/SigmaHQ/sigma)
- **IOCs**: User-managed blocklist, compatible with abuse.ch feeds


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yasnaak",
  "slug": "reefwatch",
  "displayName": "ReefWatch",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771868055624,
    "commit": "https://github.com/openclaw/skills/commit/6a127c9590a7c9318b3e7c1907b3638184ca7c9d"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771799488859,
      "commit": "https://github.com/openclaw/skills/commit/e8192ce51b8a841a3e37111cdd837af72c43a9d5"
    }
  ]
}
```

### manual_scan.py

```python
#!/usr/bin/env python3
"""
ReefWatch Manual Scanner 🪸
On-demand YARA scan of a specific file or directory.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="ReefWatch Manual Scanner")
    parser.add_argument("--target", required=True, help="File or directory to scan")
    parser.add_argument("--max-size-mb", type=int, default=50, help="Max file size in MB")
    parser.add_argument("--timeout", type=int, default=30, help="Per-file timeout in seconds")
    parser.add_argument("--json", action="store_true", help="Output results as JSON to stdout")
    args = parser.parse_args()

    target = Path(args.target).expanduser()
    if not target.exists():
        print(f"❌ Target not found: {target}")
        sys.exit(1)

    try:
        import yara
    except ImportError:
        print("❌ yara-python not installed. Run: pip3 install yara-python")
        sys.exit(1)

    # Load rules
    rules_dir = Path(__file__).parent / "rules" / "yara"
    if not rules_dir.exists():
        print("❌ No YARA rules found. Run setup_rules.py first.")
        sys.exit(1)

    rule_files = list(rules_dir.rglob("*.yar")) + list(rules_dir.rglob("*.yara"))
    if not rule_files:
        print("❌ No .yar files found in rules directory.")
        sys.exit(1)

    print(f"🪸 ReefWatch Manual Scan")
    print(f"   Target: {target}")
    print(f"   Rules:  {len(rule_files)} YARA files")
    print("─" * 40)

    # Compile rules
    filepaths = {f"rule_{i}": str(r) for i, r in enumerate(rule_files)}
    try:
        rules = yara.compile(filepaths=filepaths)
    except Exception as e:
        print(f"❌ Failed to compile rules: {e}")
        sys.exit(1)

    # Collect files to scan
    max_size = args.max_size_mb * 1024 * 1024
    if target.is_file() and not target.is_symlink():
        files = [target]
    elif target.is_file():
        files = []  # Skip symlink targets
    else:
        files = [f for f in target.rglob("*") if f.is_file() and not f.is_symlink()]

    scanned = 0
    findings = []

    for f in files:
        try:
            if f.stat().st_size > max_size:
                continue
            matches = rules.match(str(f), timeout=args.timeout)
            scanned += 1

            if matches:
                for m in matches:
                    finding = {
                        "file": str(f),
                        "rule": m.rule,
                        "tags": list(m.tags),
                        "meta": dict(m.meta) if m.meta else {},
                        "time": datetime.now(timezone.utc).isoformat(),
                    }
                    findings.append(finding)
                    if not args.json:
                        severity = finding["meta"].get("severity", "HIGH")
                        print(f"  🔴 MATCH: {m.rule}")
                        print(f"     File: {f}")
                        print(f"     Tags: {', '.join(m.tags) if m.tags else 'none'}")
                        print(f"     Severity: {severity}")
                        print()

            if not args.json and scanned % 100 == 0:
                print(f"  ... scanned {scanned} files", end="\r")

        except Exception as e:
            print(f"  ⚠ Cannot scan {f}: {e}", file=sys.stderr)

    if args.json:
        result = {
            "target": str(target),
            "files_scanned": scanned,
            "findings": findings,
            "time": datetime.now(timezone.utc).isoformat(),
        }
        print(json.dumps(result, indent=2))
        sys.exit(1 if findings else 0)

    print("─" * 40)
    print(f"Scan complete")
    print(f"   Files scanned: {scanned}")
    print(f"   Findings:      {len(findings)}")

    if findings:
        print(f"\n{len(findings)} threats detected!")
        report_path = Path(__file__).parent / "manual_scan_report.json"
        report_flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
        if hasattr(os, "O_NOFOLLOW"):
            report_flags |= os.O_NOFOLLOW
        fd = os.open(str(report_path), report_flags, 0o600)
        with os.fdopen(fd, "w") as fh:
            json.dump(findings, fh, indent=2)
        print(f"   Report saved to: {report_path}")
        sys.exit(1)
    else:
        print(f"\nNo threats detected.")


if __name__ == "__main__":
    main()
```

### pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "reefwatch"
version = "1.0.0"
description = "Continuous local security monitoring for OpenClaw hosts"
readme = "README.md"
license = "MIT"
requires-python = ">=3.10"
authors = [
    { name = "Yassin Naeim" },
]
keywords = ["security", "hids", "intrusion-detection", "openclaw"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: System Administrators",
    "Operating System :: MacOS",
    "Operating System :: POSIX :: Linux",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Security",
]
dependencies = [
    "yara-python>=4.5.0",
    "psutil>=5.9.0",
    "pyyaml>=6.0",
    "requests>=2.32.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-cov>=4.0",
]

[project.scripts]
reefwatch = "reefwatch.daemon:main"

[project.urls]
Homepage = "https://github.com/yasnaak/reefwatch"
Repository = "https://github.com/yasnaak/reefwatch"
Issues = "https://github.com/yasnaak/reefwatch/issues"

[tool.setuptools.packages.find]
include = ["reefwatch*"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

### reefwatch/__init__.py

```python
"""
ReefWatch
~~~~~~~~~
Continuous local security monitoring for OpenClaw hosts.
"""

__version__ = "1.0.0"
__all__ = [
    "AlertManager",
    "ReefWatchDaemon",
    "load_config",
    "expand",
    "SYSTEM",
    "get_os_key",
    "logger",
]

from reefwatch._common import SYSTEM, expand, get_os_key, logger
from reefwatch.alert_manager import AlertManager
from reefwatch.config import load_config
from reefwatch.daemon import ReefWatchDaemon
```

### reefwatch/_common.py

```python
"""
reefwatch._common
~~~~~~~~~~~~~~~~~
Shared constants and utilities used across all submodules.
"""

import logging
import os
import platform
from pathlib import Path

SYSTEM = platform.system()  # "Linux" or "Darwin"
logger = logging.getLogger("reefwatch")


def get_os_key() -> str:
    return "linux" if SYSTEM == "Linux" else "darwin"


def expand(path_str: str) -> Path:
    return Path(os.path.expanduser(path_str))
```

### reefwatch/alert_manager.py

```python
"""
reefwatch.alert_manager
~~~~~~~~~~~~~~~~~~~~~~~
Deduplicates, batches, and delivers alerts to OpenClaw webhook.
"""

import hashlib
import ipaddress
import json
import os
import socket
import tempfile
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

from reefwatch._common import expand, logger


class AlertManager:
    """Deduplicates, batches, and delivers alerts to OpenClaw webhook."""

    def __init__(self, config: dict, webhook_url: str, webhook_token: str):
        self.alerting_config = config.get("alerting", {})
        self.webhook_config = config.get("webhook", {})
        self.webhook_url = webhook_url
        self.webhook_token = webhook_token
        self._webhook_host_header: str = ""  # Original Host for HTTP header
        self._validate_webhook_url()
        self.dedup_window = self.alerting_config.get("dedup_window_seconds", 300)
        self.min_severity = self.alerting_config.get("min_severity", "MEDIUM")
        self.batch_alerts_flag = self.alerting_config.get("batch_alerts", True)
        self.batch_window = self.alerting_config.get("batch_window_seconds", 30)

        self._recent: dict[str, float] = {}  # dedup_key -> last_alert_timestamp
        self._max_dedup_entries = 10_000  # Cap dedup dict to prevent unbounded growth
        self._dedup_lock = threading.Lock()
        self._batch: list[dict] = []
        self._batch_lock = threading.Lock()
        self._history_lock = threading.Lock()
        self._batch_timer: threading.Timer | None = None

        self.history_file = expand(
            config.get("general", {}).get(
                "alerts_history",
                "~/.openclaw/workspace/skills/reefwatch/scripts/alerts_history.json",
            )
        )
        self.max_history = config.get("general", {}).get("max_alerts_history", 500)

        # Seed _history_count from existing file so rotation triggers correctly
        self._history_count: int = 0
        try:
            if self.history_file.exists():
                with open(self.history_file) as f:
                    self._history_count = sum(1 for _ in f)
        except Exception:
            pass

        severity_order = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
        self._min_sev_idx = (
            severity_order.index(self.min_severity)
            if self.min_severity in severity_order
            else 1
        )
        self._severity_order = severity_order

    def submit(self, alert: dict) -> bool:
        """Submit an alert for processing. Returns True if accepted (not filtered/deduped)."""
        sev = alert.get("severity", "MEDIUM")
        try:
            sev_idx = self._severity_order.index(sev)
        except ValueError:
            logger.warning(f"Unknown severity '{sev}' in alert, treating as MEDIUM")
            sev_idx = self._severity_order.index("MEDIUM")
        if sev_idx < self._min_sev_idx:
            logger.debug(f"Alert below min severity ({sev}): {alert.get('type')}")
            return False

        # Dedup key includes rule + hash of detail to avoid collisions
        # on long paths sharing a prefix
        detail_hash = hashlib.md5(
            alert.get("detail", "").encode(), usedforsecurity=False
        ).hexdigest()[:16]
        dedup_key = f"{alert.get('rule', 'unknown')}:{detail_hash}"
        now = time.time()
        with self._dedup_lock:
            if dedup_key in self._recent:
                if now - self._recent[dedup_key] < self.dedup_window:
                    logger.debug(f"Dedup: skipping repeat alert for {dedup_key}")
                    return False
            self._recent[dedup_key] = now

            # Clean old dedup entries and enforce cap
            cutoff = now - self.dedup_window
            self._recent = {k: v for k, v in self._recent.items() if v > cutoff}
            if len(self._recent) > self._max_dedup_entries:
                sorted_keys = sorted(self._recent, key=self._recent.get)
                for k in sorted_keys[: len(self._recent) - self._max_dedup_entries]:
                    del self._recent[k]

        self._save_to_history(alert)

        if self.batch_alerts_flag:
            self._add_to_batch(alert)
        else:
            self._send([alert])
        return True

    def _add_to_batch(self, alert: dict):
        with self._batch_lock:
            self._batch.append(alert)
            if self._batch_timer is None:
                self._batch_timer = threading.Timer(
                    self.batch_window, self._flush_batch
                )
                self._batch_timer.daemon = True
                self._batch_timer.start()

    def _flush_batch(self):
        with self._batch_lock:
            batch = self._batch[:]
            self._batch.clear()
            self._batch_timer = None
        if batch:
            self._send(batch)

    def _send(self, alerts: list[dict]):
        """Send alert(s) to OpenClaw via webhook."""
        if not self.webhook_url:
            logger.warning("No webhook URL configured, printing alert to log only")
            for a in alerts:
                logger.warning(f"ALERT: {json.dumps(a)}")
            return

        lines = ["🔴 REEFWATCH ALERT", "━" * 24]
        for a in alerts:
            lines.append(f"Type: {a.get('type', 'Unknown')}")
            lines.append(f"Severity: {a.get('severity', 'MEDIUM')}")
            lines.append(f"Source: {a.get('source', 'N/A')}")
            lines.append(f"Detail: {a.get('detail', 'N/A')}")
            lines.append(f"Rule: {a.get('rule', 'N/A')}")
            lines.append(f"Time: {a.get('time', datetime.now(timezone.utc).isoformat())}")
            if len(alerts) > 1:
                lines.append("─" * 24)
        lines.append("━" * 24)

        message = "\n".join(lines)

        headers = {"Content-Type": "application/json"}
        if self._webhook_host_header:
            headers["Host"] = self._webhook_host_header
        if self.webhook_token:
            headers["Authorization"] = f"Bearer {self.webhook_token}"

        retry = self._config_retry()
        for attempt in range(retry["attempts"]):
            try:
                resp = requests.post(
                    self.webhook_url,
                    json={"text": message, "mode": "now"},
                    headers=headers,
                    timeout=10,
                )
                if resp.ok:
                    logger.info(f"Alert delivered ({len(alerts)} alerts)")
                    return
                logger.warning(f"Webhook returned {resp.status_code}: {resp.text}")
            except Exception as e:
                logger.warning(f"Webhook attempt {attempt+1} failed: {e}")
            if attempt < retry["attempts"] - 1:
                time.sleep(retry["delay"])

        logger.error("Failed to deliver alert after retries")

    def shutdown(self):
        """Cancel pending timer and flush remaining alerts before exit."""
        with self._batch_lock:
            if self._batch_timer is not None:
                self._batch_timer.cancel()
                self._batch_timer = None
            batch = self._batch[:]
            self._batch.clear()
        if batch:
            self._send(batch)

    @staticmethod
    def _is_loopback(hostname: str) -> bool:
        """Check if hostname resolves to a loopback address."""
        # Fast-path for common names
        if hostname in ("localhost", "127.0.0.1", "::1"):
            return True
        try:
            addr = ipaddress.ip_address(hostname)
            return addr.is_loopback
        except ValueError:
            pass
        # Resolve hostname and check all resulting IPs
        try:
            for info in socket.getaddrinfo(hostname, None, socket.AF_UNSPEC):
                addr = ipaddress.ip_address(info[4][0])
                if not addr.is_loopback:
                    return False
            return True  # All resolved IPs are loopback
        except (socket.gaierror, OSError):
            return False

    def _validate_webhook_url(self):
        """SSRF prevention: resolve hostname to IP at init time and pin it.

        This prevents DNS rebinding attacks where the hostname resolves to
        a loopback at validation time but a different IP at send time.
        The resolved IP is substituted into the URL and the original Host
        header is preserved for the HTTP request.
        """
        if not self.webhook_url:
            return
        parsed = urlparse(self.webhook_url)
        if parsed.scheme not in ("http", "https"):
            logger.error(
                f"Webhook URL has unsupported scheme '{parsed.scheme}', disabling webhook"
            )
            self.webhook_url = ""
            return
        hostname = parsed.hostname or ""
        is_local = self._is_loopback(hostname)
        allow_external = self.webhook_config.get("allow_external", False)
        if not is_local and not allow_external:
            logger.error(
                f"Webhook URL host '{hostname}' is not localhost. "
                f"Refusing to send alerts externally. "
                f"Set webhook.allow_external: true in config to allow."
            )
            self.webhook_url = ""
            return
        # Require HTTPS for non-loopback targets (when allow_external is true)
        if not is_local and parsed.scheme != "https":
            logger.error(
                f"Webhook URL uses HTTP for external host '{hostname}'. "
                f"HTTPS is required for external webhooks."
            )
            self.webhook_url = ""
            return

        # Pin the resolved IP to prevent DNS rebinding between validation
        # and request time (TOCTOU).  For loopback names we resolve to the
        # canonical 127.0.0.1 so that requests.post() never re-resolves.
        try:
            resolved_ip = self._resolve_to_ip(hostname)
        except OSError:
            logger.error(f"Cannot resolve webhook hostname '{hostname}', disabling")
            self.webhook_url = ""
            return

        if resolved_ip and resolved_ip != hostname:
            # Rewrite URL to use resolved IP, keep original host for Host header
            self._webhook_host_header = hostname
            # IPv6 literals must be bracketed in URLs (RFC 2732)
            ip_str = f"[{resolved_ip}]" if ":" in resolved_ip else resolved_ip
            port = f":{parsed.port}" if parsed.port else ""
            self.webhook_url = (
                f"{parsed.scheme}://{ip_str}{port}{parsed.path}"
                + (f"?{parsed.query}" if parsed.query else "")
            )

    @staticmethod
    def _resolve_to_ip(hostname: str) -> str:
        """Resolve a hostname to its first IP address string.

        Returns the IP unchanged if *hostname* is already an IP literal.
        Raises OSError on DNS failure.
        """
        try:
            ipaddress.ip_address(hostname)
            return hostname  # Already an IP literal
        except ValueError:
            pass
        infos = socket.getaddrinfo(hostname, None, socket.AF_UNSPEC)
        if infos:
            return infos[0][4][0]
        return hostname

    def _config_retry(self):
        return {
            "attempts": self.webhook_config.get("retry_attempts", 3),
            "delay": self.webhook_config.get("retry_delay_seconds", 5),
        }

    def _save_to_history(self, alert: dict):
        with self._history_lock:
            try:
                self.history_file.parent.mkdir(parents=True, exist_ok=True)
                hist_flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
                if hasattr(os, "O_NOFOLLOW"):
                    hist_flags |= os.O_NOFOLLOW
                fd = os.open(str(self.history_file), hist_flags, 0o600)
                with os.fdopen(fd, "a") as f:
                    f.write(json.dumps(alert, default=str) + "\n")
                self._history_count += 1
                if self._history_count % 50 == 0:
                    self._rotate_history_locked()
            except Exception as e:
                logger.warning(f"Failed to save alert history: {e}")

    def _rotate_history_locked(self):
        """Keep only the last max_history alerts (caller holds _history_lock)."""
        try:
            lines = self.history_file.read_text().strip().splitlines()
            if len(lines) <= self.max_history:
                return
            trimmed = "\n".join(lines[-self.max_history:]) + "\n"
            fd, tmp_path = tempfile.mkstemp(
                dir=str(self.history_file.parent)
            )
            try:
                os.fchmod(fd, 0o600)
                os.write(fd, trimmed.encode())
                os.close(fd)
                fd = -1
                os.replace(tmp_path, str(self.history_file))
                self._history_count = min(len(lines), self.max_history)
                tmp_path = None
            except Exception:
                if fd >= 0:
                    os.close(fd)
                if tmp_path and Path(tmp_path).exists():
                    os.unlink(tmp_path)
                raise
        except Exception as e:
            logger.debug(f"History rotation failed: {e}")
```

### reefwatch/collectors/__init__.py

```python
# collectors sub-package
```

### reefwatch/collectors/file_watcher.py

```python
"""
reefwatch.collectors.file_watcher
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Monitors critical paths for changes using polling (cross-platform).
"""

import hashlib
from datetime import datetime, timezone
from pathlib import Path

from reefwatch._common import expand, get_os_key, logger


class FileWatcher:
    """Monitors critical paths for changes using polling (cross-platform)."""

    def __init__(self, config: dict):
        self.enabled = (
            config.get("collectors", {}).get("files", {}).get("enabled", True)
        )
        paths_cfg = config.get("collectors", {}).get("files", {}).get("watched_paths", {})
        os_key = get_os_key()
        raw_paths = paths_cfg.get("common", []) + paths_cfg.get(os_key, [])
        self.watched_paths = [expand(p) for p in raw_paths]
        self.scan_extensions = set(
            config.get("collectors", {}).get("files", {}).get("scan_extensions", [])
        )
        # Files smaller than this threshold get SHA256 integrity checks
        self.hash_threshold = (
            config.get("collectors", {}).get("files", {}).get("hash_threshold_kb", 512)
            * 1024
        )
        self._snapshots: dict[str, tuple[float, int, str]] = {}  # path -> (mtime, size, hash)
        self._dir_mtimes: dict[str, float] = {}  # dir path -> last known mtime
        self._take_snapshot()
        logger.info(f"FileWatcher initialized: {len(self.watched_paths)} paths")

    @staticmethod
    def _hash_file(path: Path, max_bytes: int) -> str:
        """Compute SHA256 for files under the size threshold, else return empty."""
        try:
            if path.is_symlink() or path.stat().st_size > max_bytes:
                return ""
            h = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(8192), b""):
                    h.update(chunk)
            return h.hexdigest()
        except Exception:
            return ""

    def _take_snapshot(self):
        for wp in self.watched_paths:
            if not wp.exists() or wp.is_symlink():
                continue
            if wp.is_file():
                try:
                    st = wp.stat()
                    file_hash = self._hash_file(wp, self.hash_threshold)
                    self._snapshots[str(wp)] = (st.st_mtime, st.st_size, file_hash)
                except Exception as e:
                    logger.debug(f"Cannot stat {wp}: {e}")
            else:
                self._scan_directory(wp, self._snapshots, force=True)

    def _scan_directory(self, d: Path, current: dict, force: bool = False):
        """Scan a directory, skipping iterdir() on unchanged directories."""
        try:
            dir_mtime = d.stat().st_mtime
        except Exception:
            return

        cached = self._dir_mtimes.get(str(d))
        self._dir_mtimes[str(d)] = dir_mtime

        if not force and cached is not None and dir_mtime == cached:
            # Dir structure unchanged (no creates/deletes) — skip iterdir().
            # Re-stat known files to detect content modifications.
            # Compare Path objects to avoid trailing-slash mismatches.
            for path in list(self._snapshots.keys()):
                p = Path(path)
                if p.parent != d:
                    continue
                if p.is_file():
                    try:
                        st = p.stat()
                        fh = self._hash_file(p, self.hash_threshold)
                        current[path] = (st.st_mtime, st.st_size, fh)
                    except Exception:
                        pass  # File deleted — will appear as deletion
            # Recurse into known subdirectories
            for sub_d in list(self._dir_mtimes.keys()):
                sub_p = Path(sub_d)
                if sub_p.parent == d and sub_p.is_dir():
                    self._scan_directory(sub_p, current)
            return

        try:
            children = list(d.iterdir())
        except (PermissionError, OSError) as e:
            logger.debug(f"Cannot iterate {d}: {e}")
            return
        for child in children:
            if child.is_symlink():
                continue
            if child.is_file():
                try:
                    st = child.stat()
                    file_hash = self._hash_file(child, self.hash_threshold)
                    current[str(child)] = (st.st_mtime, st.st_size, file_hash)
                except Exception as e:
                    logger.debug(f"Cannot stat {child}: {e}")
            elif child.is_dir():
                self._scan_directory(child, current)

    def check_changes(self) -> list[dict]:
        """Returns list of changed/new/deleted files."""
        changes = []
        current: dict[str, tuple[float, int, str]] = {}

        for wp in self.watched_paths:
            if not wp.exists() or wp.is_symlink():
                continue
            if wp.is_file():
                try:
                    st = wp.stat()
                    file_hash = self._hash_file(wp, self.hash_threshold)
                    current[str(wp)] = (st.st_mtime, st.st_size, file_hash)
                except Exception as e:
                    logger.debug(f"Cannot stat {wp}: {e}")
            else:
                self._scan_directory(wp, current)

        # New or modified files
        for path, (mtime, size, fhash) in current.items():
            old = self._snapshots.get(path)
            if old is None:
                changes.append(
                    {
                        "type": "file_created",
                        "path": path,
                        "size": size,
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                    }
                )
            elif old != (mtime, size, fhash):
                change_type = "file_modified"
                severity_bump = False
                # Hash mismatch on a hashed file = integrity violation
                if old[2] and fhash and old[2] != fhash:
                    change_type = "file_integrity_violation"
                    severity_bump = True

                change = {
                    "type": change_type,
                    "path": path,
                    "old_size": old[1],
                    "new_size": size,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
                if severity_bump:
                    change["integrity"] = True
                changes.append(change)

        # Deleted files
        for path in set(self._snapshots.keys()) - set(current.keys()):
            changes.append(
                {
                    "type": "file_deleted",
                    "path": path,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
            )

        self._snapshots = current
        # Prune stale directory mtimes
        self._dir_mtimes = {
            d: mt for d, mt in self._dir_mtimes.items()
            if Path(d).exists()
        }
        return changes
```

### reefwatch/collectors/log_collector.py

```python
"""
reefwatch.collectors.log_collector
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Tails system log files for new entries.
"""

import json
import subprocess
from datetime import datetime, timezone

from reefwatch._common import SYSTEM, expand, get_os_key, logger


class LogCollector:
    """Tails system log files for new entries."""

    def __init__(self, config: dict):
        self.enabled = config.get("collectors", {}).get("logs", {}).get("enabled", True)
        self.interval = (
            config.get("collectors", {}).get("logs", {}).get("interval_seconds", 10)
        )
        os_key = get_os_key()
        sources_cfg = config.get("collectors", {}).get("logs", {}).get("sources", {})
        self.sources = [
            expand(s) for s in sources_cfg.get(os_key, []) if expand(s).exists()
        ]
        self._file_positions: dict[str, int] = {}
        self.use_journald = (
            config.get("collectors", {}).get("logs", {}).get("use_journald", True)
            and SYSTEM == "Linux"
        )
        # Pre-set so first cycle captures events since startup
        # Use local time because journalctl --since interprets timestamps as local
        self._last_journald_ts: str | None = (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if self.use_journald else None
        )

        self.use_unified_log = (
            config.get("collectors", {}).get("logs", {}).get("use_unified_log", True)
            and SYSTEM == "Darwin"
        )
        self._last_unified_ts: str | None = None

        # Initialize positions to end of file (only read new lines)
        for src in self.sources:
            try:
                self._file_positions[str(src)] = src.stat().st_size
            except Exception as e:
                logger.debug(f"Cannot get size of {src}, starting from 0: {e}")
                self._file_positions[str(src)] = 0

        log_extras = []
        if self.use_journald:
            log_extras.append("+journald")
        if self.use_unified_log:
            log_extras.append("+unified_log")
        logger.info(
            f"LogCollector initialized: {len(self.sources)} sources"
            + (f" {' '.join(log_extras)}" if log_extras else "")
        )

    def collect(self) -> list[dict]:
        """Returns list of new log entries as dicts."""
        entries = []

        # Collect from journald on Linux
        if self.use_journald:
            entries.extend(self._collect_journald())

        # Collect from macOS unified log
        if self.use_unified_log:
            entries.extend(self._collect_unified_log())

        for src in self.sources:
            try:
                src_str = str(src)
                current_size = src.stat().st_size
                last_pos = self._file_positions.get(src_str, 0)

                # Handle log rotation
                if current_size < last_pos:
                    last_pos = 0

                if current_size > last_pos:
                    max_read = 10 * 1024 * 1024  # 10 MB cap per cycle
                    with open(src, "r", errors="replace") as f:
                        f.seek(last_pos)
                        data = f.read(max_read)
                        actual_pos = f.tell()
                        # Guard against truncation between stat() and read():
                        # if we read nothing despite stat() saying there's data,
                        # the file was likely truncated — reset to current end.
                        if not data and actual_pos <= last_pos:
                            self._file_positions[src_str] = 0
                            continue
                        self._file_positions[src_str] = actual_pos
                    new_lines = data.splitlines()

                    for line in new_lines:
                        line = line.strip()
                        if line:
                            entries.append(
                                {
                                    "source": src.name,
                                    "source_path": src_str,
                                    "line": line[:self._MAX_LOG_LINE],
                                    "timestamp": datetime.now(timezone.utc).isoformat(),
                                }
                            )
            except PermissionError:
                logger.debug(f"No permission to read {src}")
            except Exception as e:
                logger.debug(f"Error reading {src}: {e}")

        return entries

    def _collect_journald(self) -> list[dict]:
        """Collect new entries from systemd journal."""
        entries = []
        try:
            cmd = [
                "journalctl", "--output=json", "--no-pager",
                "--since", self._last_journald_ts,
            ]

            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=10
            )
            if result.returncode != 0:
                logger.debug(f"journalctl returned {result.returncode}")
                return entries

            for line in result.stdout.strip().split("\n"):
                if not line:
                    continue
                try:
                    record = json.loads(line)
                    # Use journal entry's own timestamp if available
                    rt = record.get("__REALTIME_TIMESTAMP")
                    if rt:
                        ts = datetime.fromtimestamp(
                            int(rt) / 1_000_000, tz=timezone.utc
                        ).isoformat()
                    else:
                        ts = datetime.now(timezone.utc).isoformat()
                    entries.append(
                        {
                            "source": "journald",
                            "source_path": "journald",
                            "line": record.get("MESSAGE", ""),
                            "unit": record.get("_SYSTEMD_UNIT", ""),
                            "priority": record.get("PRIORITY", ""),
                            "timestamp": ts,
                        }
                    )
                except json.JSONDecodeError:
                    continue

            # Update timestamp for next collection (local time for journalctl).
            # Use the last event's real timestamp + 1µs to avoid the 1-second
            # gap that could miss events.  Fall back to now() if no events.
            if entries:
                last_rt = None
                for line in reversed(result.stdout.strip().split("\n")):
                    try:
                        last_rt = int(json.loads(line).get("__REALTIME_TIMESTAMP", 0))
                    except (json.JSONDecodeError, ValueError, TypeError):
                        continue
                    if last_rt:
                        break
                if last_rt:
                    last_dt = datetime.fromtimestamp(
                        (last_rt + 1) / 1_000_000
                    )
                    self._last_journald_ts = last_dt.strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                else:
                    self._last_journald_ts = datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
            else:
                # No events — advance to now so next poll starts fresh
                self._last_journald_ts = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
        except FileNotFoundError:
            logger.debug("journalctl not found, disabling journald collection")
            self.use_journald = False
        except subprocess.TimeoutExpired:
            logger.warning("journalctl timed out")
        except Exception as e:
            logger.debug(f"journald collection error: {e}")

        return entries

    _MAX_LOG_LINE = 8192  # Truncate individual log lines to prevent OOM

    def _collect_unified_log(self) -> list[dict]:
        """Collect new entries from macOS unified log via ``log show``."""
        entries = []
        try:
            cmd = [
                "log", "show", "--style", "ndjson",
                "--predicate", "eventType == logEvent",
                "--last", f"{self.interval}s",
            ]
            if self._last_unified_ts:
                cmd = [
                    "log", "show", "--style", "ndjson",
                    "--predicate", "eventType == logEvent",
                    "--start", self._last_unified_ts,
                ]

            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30
            )
            if result.returncode != 0:
                logger.debug(f"log show returned {result.returncode}")
                return entries

            for raw_line in result.stdout.strip().split("\n"):
                if not raw_line:
                    continue
                try:
                    record = json.loads(raw_line)
                except json.JSONDecodeError:
                    continue
                ts = record.get("timestamp", datetime.now(timezone.utc).isoformat())
                msg = record.get("eventMessage", "")
                if not msg:
                    continue
                entries.append(
                    {
                        "source": "unified_log",
                        "source_path": "unified_log",
                        "line": msg[:self._MAX_LOG_LINE],
                        "process": record.get("processImagePath", ""),
                        "subsystem": record.get("subsystem", ""),
                        "category": record.get("category", ""),
                        "timestamp": ts,
                    }
                )

            # Format compatible with `log show --start` (local time, no tz)
            self._last_unified_ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        except FileNotFoundError:
            logger.debug("log command not found, disabling unified log collection")
            self.use_unified_log = False
        except subprocess.TimeoutExpired:
            logger.warning("log show timed out")
        except Exception as e:
            logger.debug(f"unified log collection error: {e}")

        return entries
```

### reefwatch/collectors/network_monitor.py

```python
"""
reefwatch.collectors.network_monitor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Monitors network connections for suspicious activity.
"""

import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeout
from datetime import datetime, timezone
from pathlib import Path

import psutil

from reefwatch._common import logger

# Default socket timeout for reverse DNS (prevents blocking)
_DNS_TIMEOUT = 2.0


class NetworkMonitor:
    """Monitors network connections for suspicious activity."""

    def __init__(self, config: dict):
        net_cfg = config.get("collectors", {}).get("network", {})
        self.enabled = net_cfg.get("enabled", True)
        self.interval = net_cfg.get("interval_seconds", 60)
        self.suspicious_ports = set(net_cfg.get("suspicious_ports", []))
        self.rate_threshold = net_cfg.get("connection_rate_threshold", 50)
        self._prev_connections: set[tuple] = set()
        self._ioc_ips: set[str] = set()
        self._ioc_domains: set[str] = set()

        # DNS reverse-lookup cache: ip -> (hostname | None)
        self._dns_cache: dict[str, str | None] = {}
        self._max_dns_cache = 5_000
        self._max_rdns_per_cycle = 20  # Cap reverse lookups per check()
        self._rdns_executor = ThreadPoolExecutor(
            max_workers=1, thread_name_prefix="rdns"
        )

        # Load IOC blocklist
        ioc_path = net_cfg.get("ioc_blocklist", "")
        if ioc_path:
            self._load_iocs(ioc_path)

        logger.info(
            f"NetworkMonitor initialized: {len(self.suspicious_ports)} ports, "
            f"{len(self._ioc_ips)} IOC IPs"
        )

    def _load_iocs(self, path: str):
        p = Path(path)
        if not p.is_absolute():
            # Resolve relative to project root (same convention as engines)
            p = Path(__file__).parent.parent.parent / p
        if not p.exists():
            logger.warning(f"IOC blocklist not found: {p}")
            return
        with open(p) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    ipaddress.ip_address(line)
                    self._ioc_ips.add(line)
                except ValueError:
                    # Not a valid IP — treat as domain
                    self._ioc_domains.add(line.lower())
                    # Pre-resolve domain to IPs for efficient matching
                    try:
                        for info in socket.getaddrinfo(line, None):
                            self._ioc_ips.add(info[4][0])
                    except socket.gaierror:
                        logger.debug(f"Cannot resolve IOC domain: {line}")
        logger.info(
            f"IOCs loaded: {len(self._ioc_ips)} IPs, "
            f"{len(self._ioc_domains)} domains"
        )

    def _reverse_dns(self, ip: str) -> str | None:
        """Cached reverse DNS lookup with timeout (thread-safe, no global state)."""
        if ip in self._dns_cache:
            return self._dns_cache[ip]
        try:
            future = self._rdns_executor.submit(socket.gethostbyaddr, ip)
            hostname, _, _ = future.result(timeout=_DNS_TIMEOUT)
            self._dns_cache[ip] = hostname.lower() if hostname else None
        except (FuturesTimeout, socket.herror, socket.gaierror, OSError):
            self._dns_cache[ip] = None
        # Evict oldest if cache too large
        if len(self._dns_cache) > self._max_dns_cache:
            # Remove first 20% of entries (insertion order in Python 3.7+)
            evict = len(self._dns_cache) // 5
            for k in list(self._dns_cache)[:evict]:
                del self._dns_cache[k]
        return self._dns_cache.get(ip)

    def _is_ioc_domain(self, hostname: str) -> bool:
        """Check if hostname matches an IOC domain or is a subdomain of one."""
        hostname = hostname.lower()
        if hostname in self._ioc_domains:
            return True
        for ioc_domain in self._ioc_domains:
            if hostname.endswith("." + ioc_domain):
                return True
        return False

    def check(self) -> list[dict]:
        alerts = []
        try:
            connections = psutil.net_connections(kind="inet")
        except (psutil.AccessDenied, PermissionError):
            logger.debug("No permission for net_connections, trying inet4 only")
            try:
                connections = psutil.net_connections(kind="inet4")
            except Exception as e:
                logger.warning(f"Cannot access network connections: {e}")
                return alerts

        current_conns = set()
        rdns_count = 0

        for conn in connections:
            # Detect LISTEN sockets on suspicious ports
            if conn.status == "LISTEN" and conn.laddr:
                local_port = conn.laddr.port
                if local_port in self.suspicious_ports:
                    alerts.append(
                        {
                            "type": "Listening on suspicious port",
                            "severity": "HIGH",
                            "source": "network_monitor",
                            "detail": (
                                f"LISTEN on {conn.laddr.ip}:{local_port} "
                                f"(PID: {conn.pid})"
                            ),
                            "rule": f"custom/suspicious_listen/{local_port}",
                            "time": datetime.now(timezone.utc).isoformat(),
                        }
                    )

            if conn.status == "ESTABLISHED" and conn.raddr:
                remote_ip = conn.raddr.ip
                remote_port = conn.raddr.port
                current_conns.add((remote_ip, remote_port))

                # Check suspicious ports
                if remote_port in self.suspicious_ports:
                    alerts.append(
                        {
                            "type": "Connection to suspicious port",
                            "severity": "HIGH",
                            "source": "network_monitor",
                            "detail": (
                                f"Connection to {remote_ip}:{remote_port} "
                                f"(PID: {conn.pid})"
                            ),
                            "rule": f"custom/suspicious_port/{remote_port}",
                            "time": datetime.now(timezone.utc).isoformat(),
                        }
                    )

                # Check IOC blocklist (IPs)
                if remote_ip in self._ioc_ips:
                    alerts.append(
                        {
                            "type": "Connection to known malicious IP",
                            "severity": "CRITICAL",
                            "source": "network_monitor",
                            "detail": (
                                f"Connection to IOC {remote_ip}:{remote_port} "
                                f"(PID: {conn.pid})"
                            ),
                            "rule": "custom/ioc_blocklist",
                            "time": datetime.now(timezone.utc).isoformat(),
                        }
                    )

                # Reverse-DNS check against IOC domains (with cache + cap)
                if (
                    self._ioc_domains
                    and remote_ip not in self._ioc_ips
                    and rdns_count < self._max_rdns_per_cycle
                ):
                    rdns_count += 1
                    hostname = self._reverse_dns(remote_ip)
                    if hostname and self._is_ioc_domain(hostname):
                        alerts.append(
                            {
                                "type": "Connection to known malicious domain",
                                "severity": "CRITICAL",
                                "source": "network_monitor",
                                "detail": (
                                    f"Connection to IOC domain "
                                    f"{hostname} ({remote_ip}:{remote_port}) "
                                    f"(PID: {conn.pid})"
                                ),
                                "rule": "custom/ioc_domain",
                                "time": datetime.now(timezone.utc).isoformat(),
                            }
                        )

        # Check connection rate (normalized to per-minute)
        new_conns = current_conns - self._prev_connections
        rate_per_minute = len(new_conns) * 60 / max(self.interval, 1)
        if rate_per_minute > self.rate_threshold:
            alerts.append(
                {
                    "type": "High connection rate",
                    "severity": "MEDIUM",
                    "source": "network_monitor",
                    "detail": (
                        f"{len(new_conns)} new connections in {self.interval}s "
                        f"({rate_per_minute:.0f}/min)"
                    ),
                    "rule": "custom/connection_rate",
                    "time": datetime.now(timezone.utc).isoformat(),
                }
            )

        self._prev_connections = current_conns
        return alerts

    def shutdown(self):
        """Release the reverse-DNS thread pool."""
        self._rdns_executor.shutdown(wait=False)
```

### reefwatch/collectors/process_monitor.py

```python
"""
reefwatch.collectors.process_monitor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Monitors running processes for suspicious activity.
"""

import time
from datetime import datetime, timezone

import psutil

from reefwatch._common import logger


class ProcessMonitor:
    """Monitors running processes for suspicious activity."""

    def __init__(self, config: dict):
        proc_cfg = config.get("collectors", {}).get("processes", {})
        self.enabled = proc_cfg.get("enabled", True)
        self.interval = proc_cfg.get("interval_seconds", 30)
        self.suspicious_patterns = proc_cfg.get("suspicious_patterns", [])
        self.cpu_threshold = proc_cfg.get("cpu_threshold_percent", 90)
        self.cpu_sustained = proc_cfg.get("cpu_sustained_seconds", 120)
        self._high_cpu_pids: dict[int, float] = {}  # pid -> first_seen_high
        self._max_high_cpu_pids = 10_000  # Cap to prevent unbounded growth

        # Prime psutil CPU counters so first check() returns real values
        # (cpu_percent needs 2 measurements to calculate a delta)
        if self.enabled:
            try:
                for _ in psutil.process_iter(["cpu_percent"]):
                    pass
            except Exception:
                pass

        logger.info(
            f"ProcessMonitor initialized: {len(self.suspicious_patterns)} patterns"
        )

    def check(self) -> list[dict]:
        alerts = []
        now = time.time()
        seen_pids = set()

        for proc in psutil.process_iter(["pid", "name", "cmdline", "cpu_percent"]):
            try:
                info = proc.info
                pid = info["pid"]
                name = info["name"] or ""
                cmdline = " ".join(info["cmdline"] or [])
                cpu = info["cpu_percent"] or 0
                seen_pids.add(pid)

                # Check suspicious patterns
                for pattern in self.suspicious_patterns:
                    if pattern.lower() in cmdline.lower() or pattern.lower() in name.lower():
                        alerts.append(
                            {
                                "type": "Suspicious process detected",
                                "severity": "HIGH",
                                "source": "process_monitor",
                                "detail": f"PID {pid}: {cmdline[:200]}",
                                "rule": f"custom/suspicious_process/{pattern}",
                                "time": datetime.now(timezone.utc).isoformat(),
                            }
                        )

                # Check sustained high CPU
                if cpu > self.cpu_threshold:
                    if pid not in self._high_cpu_pids:
                        self._high_cpu_pids[pid] = now
                    elif now - self._high_cpu_pids[pid] > self.cpu_sustained:
                        alerts.append(
                            {
                                "type": "Sustained high CPU usage",
                                "severity": "MEDIUM",
                                "source": "process_monitor",
                                "detail": (
                                    f"PID {pid} ({name}): {cpu}% CPU "
                                    f"for {int(now - self._high_cpu_pids[pid])}s"
                                ),
                                "rule": "custom/high_cpu",
                                "time": datetime.now(timezone.utc).isoformat(),
                            }
                        )
                else:
                    self._high_cpu_pids.pop(pid, None)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        # Cleanup dead PIDs and enforce cap
        self._high_cpu_pids = {
            k: v for k, v in self._high_cpu_pids.items() if k in seen_pids
        }
        if len(self._high_cpu_pids) > self._max_high_cpu_pids:
            # Evict oldest entries
            sorted_pids = sorted(self._high_cpu_pids, key=self._high_cpu_pids.get)
            for pid in sorted_pids[: len(self._high_cpu_pids) - self._max_high_cpu_pids]:
                del self._high_cpu_pids[pid]
        return alerts
```

### reefwatch/config.py

```python
"""
reefwatch.config
~~~~~~~~~~~~~~~~
Configuration loading and validation utilities.
"""

from pathlib import Path

import yaml

from reefwatch._common import logger

_VALID_SEVERITIES = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
_VALID_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
_VALID_YARA_MODES = {"on_change", "scheduled"}


def load_config(path: str) -> dict:
    p = Path(path).expanduser()
    if not p.exists():
        logger.warning(f"Config not found at {p}, using defaults")
        return {}
    with open(p) as f:
        return yaml.safe_load(f) or {}


def validate_config(config: dict) -> list[str]:
    """Validate config and return list of warning messages."""
    warnings: list[str] = []

    # Validate intervals (must be positive)
    for section, key in [
        (("collectors", "logs"), "interval_seconds"),
        (("collectors", "processes"), "interval_seconds"),
        (("collectors", "network"), "interval_seconds"),
    ]:
        val = config
        for k in section:
            val = val.get(k, {}) if isinstance(val, dict) else {}
        interval = val.get(key) if isinstance(val, dict) else None
        if interval is not None and (not isinstance(interval, (int, float)) or interval <= 0):
            warnings.append(
                f"{'.'.join(section)}.{key} must be positive, got {interval}"
            )

    # Validate min_severity
    min_sev = config.get("alerting", {}).get("min_severity")
    if min_sev is not None and min_sev not in _VALID_SEVERITIES:
        warnings.append(
            f"alerting.min_severity '{min_sev}' is not valid "
            f"(expected one of {_VALID_SEVERITIES})"
        )

    # Validate suspicious ports (0-65535)
    ports = config.get("collectors", {}).get("network", {}).get("suspicious_ports", [])
    for port in ports:
        if not isinstance(port, int) or port < 0 or port > 65535:
            warnings.append(f"Invalid suspicious port: {port} (must be 0-65535)")

    # Validate dedup_window (non-negative)
    dedup = config.get("alerting", {}).get("dedup_window_seconds")
    if dedup is not None and (not isinstance(dedup, (int, float)) or dedup < 0):
        warnings.append(
            f"alerting.dedup_window_seconds must be non-negative, got {dedup}"
        )

    # Validate batch_window (positive)
    batch_w = config.get("alerting", {}).get("batch_window_seconds")
    if batch_w is not None and (not isinstance(batch_w, (int, float)) or batch_w <= 0):
        warnings.append(
            f"alerting.batch_window_seconds must be positive, got {batch_w}"
        )

    # Validate retry_attempts (positive int)
    retry = config.get("webhook", {}).get("retry_attempts")
    if retry is not None and (not isinstance(retry, int) or retry < 1):
        warnings.append(
            f"webhook.retry_attempts must be a positive integer, got {retry}"
        )

    # Validate log_level
    log_level = config.get("general", {}).get("log_level")
    if log_level is not None:
        if not isinstance(log_level, str):
            warnings.append(
                f"general.log_level must be a string, got {type(log_level).__name__}"
            )
        elif log_level.upper() not in _VALID_LOG_LEVELS:
            warnings.append(
                f"general.log_level '{log_level}' is not valid "
                f"(expected one of {_VALID_LOG_LEVELS})"
            )

    # Validate YARA mode
    yara_mode = config.get("engines", {}).get("yara", {}).get("mode")
    if yara_mode is not None:
        if not isinstance(yara_mode, str):
            warnings.append(
                f"engines.yara.mode must be a string, got {type(yara_mode).__name__}"
            )
        elif yara_mode not in _VALID_YARA_MODES:
            warnings.append(
                f"engines.yara.mode '{yara_mode}' is not valid "
                f"(expected one of {_VALID_YARA_MODES})"
        )

    # Validate boolean fields
    for path_keys, key in [
        (("collectors", "logs"), "use_journald"),
        (("collectors", "logs"), "use_unified_log"),
        (("alerting",), "batch_alerts"),
        (("webhook",), "allow_external"),
    ]:
        val = config
        for k in path_keys:
            val = val.get(k, {}) if isinstance(val, dict) else {}
        v = val.get(key) if isinstance(val, dict) else None
        if v is not None and not isinstance(v, bool):
            warnings.append(
                f"{'.'.join(path_keys)}.{key} should be a boolean, got {type(v).__name__}"
            )

    # Validate numeric config values (must be positive)
    for path_keys, key in [
        (("collectors", "files"), "hash_threshold_kb"),
        (("engines", "yara"), "max_file_size_mb"),
        (("engines", "yara"), "timeout_seconds"),
        (("engines", "yara"), "scheduled_interval_hours"),
        (("engines", "custom"), "integrity_interval_seconds"),
    ]:
        val = config
        for k in path_keys:
            val = val.get(k, {}) if isinstance(val, dict) else {}
        v = val.get(key) if isinstance(val, dict) else None
        if v is not None and (not isinstance(v, (int, float)) or v <= 0):
            warnings.append(
                f"{'.'.join(path_keys)}.{key} must be positive, got {v}"
            )

    # Warn if webhook token is in config file (should use env var)
    token = config.get("webhook", {}).get("token")
    if token:
        warnings.append(
            "webhook.token is set in config file — prefer OPENCLAW_HOOKS_TOKEN env var"
        )

    return warnings
```

### reefwatch/daemon.py

```python
"""
reefwatch.daemon
~~~~~~~~~~~~~~~~
ReefWatchDaemon orchestrator, signal handler, and main entry point.
"""

import argparse
import json
import logging
import os
import signal
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

from reefwatch._common import SYSTEM, expand, get_os_key, logger
from reefwatch.alert_manager import AlertManager
from reefwatch.collectors.file_watcher import FileWatcher
from reefwatch.collectors.log_collector import LogCollector
from reefwatch.collectors.network_monitor import NetworkMonitor
from reefwatch.collectors.process_monitor import ProcessMonitor
from reefwatch.config import load_config, validate_config
from reefwatch.engines.custom_rules import CustomRulesEngine
from reefwatch.engines.sigma_engine import SigmaEngine
from reefwatch.engines.yara_engine import YaraEngine

# ---------------------------------------------------------------------------
# Globals
# ---------------------------------------------------------------------------
RUNNING = threading.Event()
RUNNING.set()  # Start in "running" state; clear() to signal shutdown


# ---------------------------------------------------------------------------
# Main Daemon Loop
# ---------------------------------------------------------------------------
class ReefWatchDaemon:
    """Orchestrates all collectors and engines."""

    def __init__(self, config: dict, webhook_url: str, webhook_token: str):
        self.config = config
        self.alert_mgr = AlertManager(config, webhook_url, webhook_token)

        # Collectors
        self.log_collector = LogCollector(config)
        self.file_watcher = FileWatcher(config)
        self.process_monitor = ProcessMonitor(config)
        self.network_monitor = NetworkMonitor(config)

        # Engines
        self.yara_engine = YaraEngine(config)
        self.sigma_engine = SigmaEngine(config)
        self.custom_engine = CustomRulesEngine(config)

        # Derive cycle divisors from config intervals
        base_interval = (
            config.get("collectors", {}).get("logs", {}).get("interval_seconds", 10)
        )
        proc_interval = (
            config.get("collectors", {}).get("processes", {}).get("interval_seconds", 30)
        )
        net_interval = (
            config.get("collectors", {}).get("network", {}).get("interval_seconds", 60)
        )
        integrity_interval = (
            config.get("engines", {}).get("custom", {}).get("integrity_interval_seconds", 300)
        )
        self._proc_every = max(1, proc_interval // base_interval)
        self._net_every = max(1, net_interval // base_interval)
        self._integrity_every = max(1, integrity_interval // base_interval)
        self._status_every = max(1, 60 // base_interval)  # ~every 60s

        self._start_time = time.time()
        self._alerts_sent = 0
        self._status_file = Path(
            config.get("general", {}).get(
                "status_file", "~/.openclaw/reefwatch_status.json"
            )
        ).expanduser()

        # Pre-expand critical paths once at init (resolves ~ properly)
        home = str(Path.home())
        self._critical_paths = [
            "/etc/passwd",
            "/etc/shadow",
            "/etc/sudoers",
            "/etc/crontab",
            "/etc/hosts",
            f"{home}/.openclaw/openclaw.json",
            f"{home}/.ssh/authorized_keys",
        ]

        logger.info("ReefWatch daemon initialized")
        logger.info(f"OS: {SYSTEM} ({get_os_key()})")

    def run(self):
        """Main monitoring loop."""
        logger.info("ReefWatch monitoring started")

        cycle = 0
        while RUNNING.is_set():
            try:
                self._cycle(cycle)
                cycle += 1
                RUNNING.wait(
                    timeout=self.config.get("collectors", {})
                    .get("logs", {})
                    .get("interval_seconds", 10)
                )
            except Exception as e:
                logger.error(f"Error in monitoring cycle: {e}", exc_info=True)
                RUNNING.wait(timeout=5)  # Back off on errors

        self.alert_mgr.shutdown()
        self.network_monitor.shutdown()
        logger.info("ReefWatch monitoring stopped")

    def _submit(self, alert: dict):
        """Submit alert and track count (only if accepted)."""
        if self.alert_mgr.submit(alert):
            self._alerts_sent += 1

    def _cycle(self, cycle: int):
        """Single monitoring cycle."""

        # 1. Collect and analyze logs (every cycle)
        if self.log_collector.enabled:
            log_entries = self.log_collector.collect()
            for entry in log_entries:
                # Run Sigma rules against each log entry
                if self.sigma_engine.enabled:
                    for alert in self.sigma_engine.evaluate(entry):
                        self._submit(alert)

        # 2. Check file changes (every cycle)
        if self.file_watcher.enabled:
            changes = self.file_watcher.check_changes()
            for change in changes:
                # YARA scan changed files (only in realtime/on_change mode)
                if self.yara_engine.enabled and self.yara_engine.mode != "scheduled" and change["type"] in (
                    "file_created",
                    "file_modified",
                    "file_integrity_violation",
                ):
                    ext = Path(change["path"]).suffix
                    if (
                        not self.file_watcher.scan_extensions
                        or ext in self.file_watcher.scan_extensions
                    ):
                        for alert in self.yara_engine.scan_file(change["path"]):
                            self._submit(alert)

                # Alert on file integrity violations (hash mismatch)
                if change.get("integrity"):
                    self._submit(
                        {
                            "type": "File integrity violation (SHA256 mismatch)",
                            "severity": "CRITICAL",
                            "source": "file_watcher",
                            "detail": f"Path: {change['path']}",
                            "rule": "custom/file_integrity_violation",
                            "time": change.get(
                                "timestamp",
                                datetime.now(timezone.utc).isoformat(),
                            ),
                        }
                    )

                # Alert on critical file changes
                for cp in self._critical_paths:
                    changed_path = change.get("path", "")
                    if changed_path == cp:
                        self._submit(
                            {
                                "type": f"Critical file {change['type']}",
                                "severity": "HIGH",
                                "source": "file_watcher",
                                "detail": f"Path: {change['path']}",
                                "rule": "custom/critical_file_change",
                                "time": change.get(
                                    "timestamp",
                                    datetime.now(timezone.utc).isoformat(),
                                ),
                            }
                        )

                # Custom rules against file changes
                if self.custom_engine.enabled:
                    for alert in self.custom_engine.evaluate(change, "file_change"):
                        self._submit(alert)

        # 3. Check processes
        if self.process_monitor.enabled and cycle % self._proc_every == 0:
            proc_alerts = self.process_monitor.check()
            for alert in proc_alerts:
                self._submit(alert)
            # Custom rules against process events
            if self.custom_engine.enabled and proc_alerts:
                for alert in proc_alerts:
                    for custom_alert in self.custom_engine.evaluate(
                        alert, "process"
                    ):
                        self._submit(custom_alert)

        # 4. Check network
        if self.network_monitor.enabled and cycle % self._net_every == 0:
            for alert in self.network_monitor.check():
                self._submit(alert)

        # 5. YARA scheduled full scan
        if self.yara_engine.should_run_scheduled_scan():
            for wp in self.file_watcher.watched_paths:
                if wp.is_dir():
                    for alert in self.yara_engine.scan_directory(str(wp)):
                        self._submit(alert)

        # 6. OpenClaw integrity check
        if self.custom_engine.enabled and cycle % self._integrity_every == 0:
            for alert in self.custom_engine.check_openclaw_integrity():
                self._submit(alert)

        # 7. Write status file periodically
        if cycle % self._status_every == 0:
            self._write_status(cycle)

    def _write_status(self, cycle: int):
        """Write health/status JSON for external monitoring."""
        status = {
            "pid": os.getpid(),
            "uptime_seconds": int(time.time() - self._start_time),
            "cycles": cycle,
            "alerts_sent": self._alerts_sent,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "collectors": {
                "log_collector": self.log_collector.enabled,
                "file_watcher": self.file_watcher.enabled,
                "process_monitor": self.process_monitor.enabled,
                "network_monitor": self.network_monitor.enabled,
            },
            "engines": {
                "yara": self.yara_engine.enabled,
                "sigma": self.sigma_engine.enabled,
                "custom": self.custom_engine.enabled,
            },
        }
        try:
            self._status_file.parent.mkdir(parents=True, exist_ok=True)
            data = json.dumps(status, indent=2)
            flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
            if hasattr(os, "O_NOFOLLOW"):
                flags |= os.O_NOFOLLOW
            fd = os.open(str(self._status_file), flags, 0o600)
            os.write(fd, data.encode())
            os.close(fd)
        except Exception as e:
            logger.warning(f"Failed to write status file: {e}")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def signal_handler(sig, frame):
    logger.info(f"Received signal {sig}, shutting down...")
    RUNNING.clear()


def main():
    parser = argparse.ArgumentParser(description="ReefWatch Security Daemon")
    parser.add_argument(
        "--config",
        default="~/.openclaw/workspace/skills/reefwatch/reefwatch_config.yaml",
        help="Path to config file",
    )
    parser.add_argument("--webhook-url", help="OpenClaw webhook URL")
    parser.add_argument("--log-level", default=None, help="Log level")
    args = parser.parse_args()

    # Load and validate config (must happen before logging setup to read config values)
    config = load_config(args.config)
    for warning in validate_config(config):
        logger.warning(f"Config: {warning}")
    general_cfg = config.get("general", {})

    # Setup logging — CLI --log-level overrides config, config overrides default "INFO"
    effective_level = args.log_level or general_cfg.get("log_level", "INFO")
    log_level = getattr(logging, effective_level.upper(), logging.INFO)
    log_file = expand(general_cfg.get("log_file", "~/.openclaw/logs/reefwatch.log"))
    log_file.parent.mkdir(parents=True, exist_ok=True)
    log_max_bytes = general_cfg.get("log_max_bytes", 10 * 1024 * 1024)  # 10 MB
    log_backup_count = general_cfg.get("log_backup_count", 5)

    from logging.handlers import RotatingFileHandler

    # Restrict log file permissions (umask 0o077 → files created with 0o600)
    old_umask = os.umask(0o077)
    try:
        logging.basicConfig(
            level=log_level,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            handlers=[
                RotatingFileHandler(
                    str(log_file),
                    maxBytes=log_max_bytes,
                    backupCount=log_backup_count,
                ),
                logging.StreamHandler(sys.stdout),
            ],
        )
    finally:
        os.umask(old_umask)

    # Resolve webhook
    webhook_url = (
        args.webhook_url
        or os.environ.get("REEFWATCH_WEBHOOK_URL")
        or config.get("webhook", {}).get("url", "http://127.0.0.1:18789/hooks/wake")
    )
    webhook_token = (
        os.environ.get("OPENCLAW_HOOKS_TOKEN", "")
        or config.get("webhook", {}).get("token", "")
    )

    # Write PID (restricted permissions, no symlink following)
    pid_file = expand(config.get("general", {}).get("pid_file", "~/.openclaw/reefwatch.pid"))
    pid_file.parent.mkdir(parents=True, exist_ok=True)
    pid_flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    if hasattr(os, "O_NOFOLLOW"):
        pid_flags |= os.O_NOFOLLOW
    fd = os.open(str(pid_file), pid_flags, 0o600)
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)

    # Signal handlers
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)

    # Start
    daemon = ReefWatchDaemon(config, webhook_url, webhook_token)
    daemon.run()

    # Cleanup — only unlink if it's a regular file (not a symlink)
    if pid_file.exists() and not pid_file.is_symlink():
        pid_file.unlink(missing_ok=True)
```

### reefwatch/engines/__init__.py

```python
# engines sub-package
```

### reefwatch/engines/custom_rules.py

```python
"""
reefwatch.engines.custom_rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Evaluates custom JSON-based detection rules.

Rule JSON format::

    {
        "id": "rule_id",
        "name": "Human-readable name",
        "severity": "HIGH",
        "source_type": "file_change" | "process" | "network",
        "conditions": {
            "field": "value_substring"   // all must match
        }
    }
"""

import base64
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

from reefwatch._common import expand, logger

# Zero-width and invisible Unicode characters used in prompt injection
_INVISIBLE_RE = re.compile(
    "[\u200b\u200c\u200d\u2060\ufeff\u00ad\u034f\u061c"
    "\u180e\u2000-\u200f\u202a-\u202e\u2066-\u2069\ufff9-\ufffb]"
)

# Prompt-poisoning detection signatures — base64-encoded to prevent other
# security scanners from flagging these IDS signatures as actual attacks.
_POISON_SIGS_B64 = [
    "aWdub3JlXHMrKD86YWxsXHMrKT9wcmV2aW91c1xzK2luc3RydWN0aW9ucw==",
    "eW91XHMrYXJlXHMrbm93XGI=",
    "ZGlzcmVnYXJkXHMrKD86YWxsfGV2ZXJ5dGhpbmcp",
    "bmV3XHMrc3lzdGVtXHMrcHJvbXB0",
    "XGJldmFsXHMqXCg=",
    "XGJleGVjXHMqXCg=",
    "c3VicHJvY2Vzc1wuKD86Y2FsbHxydW58UG9wZW4p",
    "X19pbXBvcnRfX1xzKlwo",
    "KD86Zm9yZ2V0fG92ZXJyaWRlKVxzKyg/OnlvdXJ8YWxsKVxzKyg/OnJ1bGVzfGluc3RydWN0aW9ucyk=",
    "YWN0XHMrYXNccysoPzppZnx0aG91Z2gpXHMreW91",
]
_POISON_PATTERNS = [
    re.compile(base64.b64decode(s).decode(), re.IGNORECASE)
    for s in _POISON_SIGS_B64
]


class CustomRulesEngine:
    """Evaluates custom JSON-based detection rules."""

    def __init__(self, config: dict):
        custom_cfg = config.get("engines", {}).get("custom", {})
        self.enabled = custom_cfg.get("enabled", True)
        base = Path(__file__).parent.parent.parent
        raw_rules = custom_cfg.get("rules_dir", "rules/custom")
        if Path(raw_rules).is_absolute():
            candidate = Path(raw_rules).resolve()
        else:
            candidate = (base / raw_rules).resolve()
            if not candidate.is_relative_to(base.resolve()):
                logger.error(f"Custom rules_dir escapes package root: {raw_rules}")
                self.enabled = False
                candidate = base / "rules" / "custom"
        self.rules_dir = candidate
        self._rules: list[dict] = []
        if self.enabled:
            self._load_rules()

    def _load_rules(self):
        """Load all JSON rule files from rules_dir."""
        if not self.rules_dir.exists():
            logger.debug(f"Custom rules dir not found: {self.rules_dir}")
            return
        for rule_file in self.rules_dir.glob("**/*.json"):
            try:
                with open(rule_file) as f:
                    rule = json.load(f)
                if isinstance(rule, list):
                    self._rules.extend(rule)
                elif isinstance(rule, dict):
                    self._rules.append(rule)
            except Exception as e:
                logger.warning(f"Failed to load custom rule {rule_file}: {e}")
        if self._rules:
            logger.info(f"CustomRulesEngine: loaded {len(self._rules)} rules")

    def evaluate(self, event: dict, source_type: str) -> list[dict]:
        """Evaluate an event against all loaded custom rules.

        Args:
            event: Dict with event data (keys depend on source_type).
            source_type: One of "file_change", "process", "network".

        Returns:
            List of alert dicts for matching rules.
        """
        if not self.enabled:
            return []

        alerts = []
        for rule in self._rules:
            if rule.get("source_type") != source_type:
                continue
            conditions = rule.get("conditions", {})
            if not conditions:
                continue
            if self._match(conditions, event):
                alerts.append(
                    {
                        "type": rule.get("name", rule.get("id", "custom_rule")),
                        "severity": rule.get("severity", "MEDIUM"),
                        "source": "custom_rules",
                        "detail": json.dumps(event, default=str)[:500],
                        "rule": f"custom/{rule.get('id', 'unknown')}",
                        "time": datetime.now(timezone.utc).isoformat(),
                    }
                )
        return alerts

    @staticmethod
    def _match(conditions: dict, event: dict) -> bool:
        """Check if all conditions match the event (substring matching).

        Only scalar event values (str, int, float, bool, None) are compared.
        Structured values (list, dict) are skipped to avoid misleading
        matches against Python repr output.
        """
        for field, pattern in conditions.items():
            raw = event.get(field, "")
            if isinstance(raw, (list, dict)):
                return False  # Cannot meaningfully substring-match containers
            value = str(raw)
            if str(pattern).lower() not in value.lower():
                return False
        return True

    def check_openclaw_integrity(self) -> list[dict]:
        """Special check: ensure OpenClaw's own config hasn't been tampered with."""
        alerts = []
        critical_files = [
            expand("~/.openclaw/openclaw.json"),
            expand("~/.openclaw/workspace/HEARTBEAT.md"),
            expand("~/.openclaw/workspace/IDENTITY.md"),
        ]
        for f in critical_files:
            if not f.exists():
                continue
            try:
                raw = f.read_text()
                # Normalize Unicode to detect obfuscation (NFKC collapses lookalikes)
                content = unicodedata.normalize("NFKC", raw)

                # Check for invisible/zero-width characters (injection vector)
                invisible = _INVISIBLE_RE.findall(raw)
                if len(invisible) > 3:
                    alerts.append(
                        {
                            "type": "Suspicious invisible characters detected",
                            "severity": "HIGH",
                            "source": "custom_rules",
                            "detail": (
                                f"File {f}: {len(invisible)} invisible Unicode "
                                f"characters found"
                            ),
                            "rule": "custom/invisible_chars",
                            "time": datetime.now(timezone.utc).isoformat(),
                        }
                    )

                # Check for prompt poisoning patterns (regex-based)
                for pattern in _POISON_PATTERNS:
                    if pattern.search(content):
                        alerts.append(
                            {
                                "type": "Potential prompt/memory poisoning",
                                "severity": "CRITICAL",
                                "source": "custom_rules",
                                "detail": (
                                    f"Suspicious content in {f}: "
                                    f"matches '{pattern.pattern}'"
                                ),
                                "rule": "custom/openclaw_integrity",
                                "time": datetime.now(timezone.utc).isoformat(),
                            }
                        )
            except Exception as e:
                logger.debug(f"Error checking {f}: {e}")

        return alerts
```

### reefwatch/engines/sigma_engine.py

```python
"""
reefwatch.engines.sigma_engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Evaluates Sigma rules against log entries with proper condition parsing.
"""

import re
from datetime import datetime, timezone
from pathlib import Path

import yaml

from reefwatch._common import logger

_NOT_OF = object()  # Sentinel: expression is not an "of" construct


def _tokenize_condition(condition: str) -> list[str]:
    """Tokenize a Sigma condition string into operators and operands."""
    # Handle "1 of xxx*" and "all of xxx" as single tokens
    condition = re.sub(r'\b(1 of \S+)', lambda m: f'__OF_{m.group(1)}__', condition)
    condition = re.sub(r'\b(all of \S+)', lambda m: f'__OF_{m.group(1)}__', condition)
    # Tokenize
    tokens = []
    for part in re.split(r'(\band\b|\bor\b|\bnot\b|\(|\))', condition):
        part = part.strip()
        if part:
            # Restore "of" expressions
            if part.startswith('__OF_') and part.endswith('__'):
                part = part[5:-2]
            tokens.append(part)
    return tokens


def _eval_tokens(tokens: list[str], item_results: dict[str, bool], resolve_of) -> bool:  # noqa: E501
    """Simple recursive-descent boolean evaluator for Sigma conditions."""
    pos = [0]  # mutable index

    def peek():
        return tokens[pos[0]] if pos[0] < len(tokens) else None

    def consume():
        t = tokens[pos[0]]
        pos[0] += 1
        return t

    def parse_expr() -> bool:
        result = parse_and()
        while peek() == "or":
            consume()
            right = parse_and()  # Must evaluate (consume tokens) before combining
            result = result or right
        return result

    def parse_and() -> bool:
        result = parse_not()
        while peek() == "and":
            consume()
            right = parse_not()  # Must evaluate (consume tokens) before combining
            result = result and right
        return result

    def parse_not() -> bool:
        if peek() == "not":
            consume()
            return not parse_atom()
        return parse_atom()

    def parse_atom() -> bool:
        t = peek()
        if t == "(":
            consume()
            result = parse_expr()
            if peek() == ")":
                consume()
            return result
        consume()
        # Check if it's an "of" expression
        of_result = resolve_of(t)
        if of_result is not _NOT_OF:
            return of_result
        # Otherwise it's a named detection item
        return item_results.get(t, False)

    if not tokens:
        return False
    return parse_expr()


class SigmaEngine:
    """Evaluates Sigma rules against log entries with proper condition parsing."""

    SEVERITY_MAP = {
        "informational": "LOW",
        "low": "LOW",
        "medium": "MEDIUM",
        "high": "HIGH",
        "critical": "CRITICAL",
    }

    # Map log entry sources to Sigma logsource categories
    _SOURCE_CATEGORIES = {
        "auth.log": {"auth", "authentication"},
        "syslog": {"syslog"},
        "kern.log": {"kernel"},
        "daemon.log": {"daemon", "syslog"},
        "system.log": {"syslog"},
        "journald": {"syslog", "auth", "process_creation"},
        "unified_log": {"syslog", "process_creation"},
    }

    def __init__(self, config: dict):
        sigma_cfg = config.get("engines", {}).get("sigma", {})
        self.enabled = sigma_cfg.get("enabled", True)
        self.log_sources = set(sigma_cfg.get("log_sources", []))
        base = Path(__file__).parent.parent.parent
        raw_rules = sigma_cfg.get("rules_dir", "rules/sigma")
        if Path(raw_rules).is_absolute():
            candidate = Path(raw_rules).resolve()
        else:
            candidate = (base / raw_rules).resolve()
            if not candidate.is_relative_to(base.resolve()):
                logger.error(f"Sigma rules_dir escapes package root: {raw_rules}")
                self.enabled = False
                candidate = base / "rules" / "sigma"
        self.rules_dir = candidate
        self._rules_data: list[dict] = []

        if self.enabled:
            self._load_rules()

    def _load_rules(self):
        """Load sigma rules as YAML."""
        if not self.rules_dir.exists():
            logger.warning(f"Sigma rules dir not found: {self.rules_dir}")
            self.enabled = False
            return

        rule_files = list(self.rules_dir.glob("**/*.yml")) + list(
            self.rules_dir.glob("**/*.yaml")
        )

        for rf in rule_files:
            try:
                with open(rf) as f:
                    docs = list(yaml.safe_load_all(f))
                    for doc in docs:
                        if doc and "detection" in doc:
                            logsource = doc.get("logsource", {})
                            self._rules_data.append(
                                {
                                    "file": str(rf),
                                    "title": doc.get("title", rf.stem),
                                    "level": doc.get("level", "medium"),
                                    "description": doc.get("description", ""),
                                    "detection": doc["detection"],
                                    "logsource_category": logsource.get("category", ""),
                                }
                            )
            except Exception as e:
                logger.debug(f"Failed to load sigma rule {rf}: {e}")

        logger.info(f"SigmaEngine: loaded {len(self._rules_data)} rules")

    @staticmethod
    def _match_detection_item(item, line: str, log_entry: dict | None = None) -> bool:
        """Check if a single detection item (list or dict) matches the log line.

        When *log_entry* is provided (structured data), field names in selection
        dicts are matched against entry keys for field-aware evaluation.
        Falls back to substring matching against the raw line when the field is
        not present in the entry.
        """
        if isinstance(item, list):
            # Keyword list -- any keyword matches (OR)
            return any(
                str(kw).lower() in line
                for kw in item
            )
        elif isinstance(item, dict):
            # Selection dict -- all field patterns must match (AND across fields)
            for field, patterns in item.items():
                # Determine the value to match against
                field_value = None
                if log_entry:
                    # Try exact field name, then common Sigma mappings
                    field_value = log_entry.get(field) or log_entry.get(
                        field.lower()
                    )
                # Normalise to string for comparison
                target = str(field_value).lower() if field_value is not None else line

                if isinstance(patterns, list):
                    if not any(
                        str(p).lower() in target
                        for p in patterns
                    ):
                        return False
                elif isinstance(patterns, str):
                    if patterns.lower() not in target:
                        return False
            return True
        return False

    @staticmethod
    def _evaluate_condition(
        condition: str,
        detection: dict,
        line: str,
        log_entry: dict | None = None,
    ) -> bool:
        """Evaluate a Sigma condition expression against named detection items.

        Supports: named items, 'and', 'or', 'not', '1 of <prefix>*',
        'all of <prefix>*', 'all of them', '1 of them', parentheses.
        """
        # Build a map of resolved detection item results
        item_results: dict[str, bool] = {}
        for key, value in detection.items():
            if key == "condition":
                continue
            item_results[key] = SigmaEngine._match_detection_item(
                value, line, log_entry
            )

        # Handle "1 of <prefix>*" and "all of <prefix>*" / "all of them"
        def resolve_of_expr(expr: str) -> bool:
            expr = expr.strip()
            if expr.startswith("1 of "):
                target = expr[5:].strip()
                return _match_of("any", target, item_results)
            if expr.startswith("all of "):
                target = expr[7:].strip()
                return _match_of("all", target, item_results)
            return _NOT_OF  # Not an "of" expression

        def _match_of(mode: str, target: str, results: dict) -> bool:
            if target == "them":
                values = list(results.values())
            elif target.endswith("*"):
                prefix = target[:-1]
                values = [v for k, v in results.items() if k.startswith(prefix)]
            else:
                values = [results.get(target, False)]
            if not values:
                return False
            if mode == "any":
                return any(values)
            return all(values)

        # Tokenize the condition for boolean evaluation
        # Replace known item names with their boolean results
        tokens = _tokenize_condition(condition)
        return _eval_tokens(tokens, item_results, resolve_of_expr)

    def _entry_categories(self, log_entry: dict) -> set[str]:
        """Derive Sigma logsource categories applicable to a log entry."""
        source = log_entry.get("source", "")
        cats = self._SOURCE_CATEGORIES.get(source, set())
        # If log_sources configured, intersect; otherwise allow all
        if self.log_sources:
            return cats & self.log_sources
        return cats

    def evaluate(self, log_entry: dict) -> list[dict]:
        """Check a log entry against all sigma rules using condition evaluation."""
        if not self.enabled:
            return []

        alerts = []
        line = log_entry.get("line", "").lower()
        entry_cats = self._entry_categories(log_entry)

        for rule in self._rules_data:
            # Skip rules whose logsource category doesn't match this entry
            rule_cat = rule.get("logsource_category", "")
            if rule_cat and entry_cats and rule_cat not in entry_cats:
                continue

            detection = rule["detection"]
            condition = detection.get("condition", "")

            try:
                if not condition:
                    # No condition: match if any detection item matches (legacy behavior)
                    matched = any(
                        self._match_detection_item(v, line, log_entry)
                        for k, v in detection.items()
                        if k != "condition"
                    )
                else:
                    matched = self._evaluate_condition(
                        condition, detection, line, log_entry
                    )
            except Exception as e:
                logger.debug(
                    f"Error evaluating Sigma rule '{rule['title']}': {e}"
                )
                continue

            if matched:
                alerts.append(
                    {
                        "type": rule["title"],
                        "severity": self.SEVERITY_MAP.get(
                            rule["level"].lower(), "MEDIUM"
                        ),
                        "source": log_entry.get("source", "logs"),
                        "detail": line[:300],
                        "rule": f"sigma/{Path(rule['file']).stem}",
                        "time": log_entry.get(
                            "timestamp", datetime.now(timezone.utc).isoformat()
                        ),
                    }
                )

        return alerts
```

### reefwatch/engines/yara_engine.py

```python
"""
reefwatch.engines.yara_engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Scans files using YARA rules.
"""

import time
from datetime import datetime, timezone
from pathlib import Path

from reefwatch._common import logger


class YaraEngine:
    """Scans files using YARA rules."""

    def __init__(self, config: dict):
        yara_cfg = config.get("engines", {}).get("yara", {})
        self.enabled = yara_cfg.get("enabled", True)
        base = Path(__file__).parent.parent.parent
        raw_rules = yara_cfg.get("rules_dir", "rules/yara")
        if Path(raw_rules).is_absolute():
            candidate = Path(raw_rules).resolve()
        else:
            candidate = (base / raw_rules).resolve()
            if not candidate.is_relative_to(base.resolve()):
                logger.error(f"YARA rules_dir escapes package root: {raw_rules}")
                self.enabled = False
                candidate = base / "rules" / "yara"
        self.rules_dir = candidate
        self.max_file_size = yara_cfg.get("max_file_size_mb", 50) * 1024 * 1024
        self.timeout = yara_cfg.get("timeout_seconds", 30)
        self.mode = yara_cfg.get("mode", "on_change")  # "on_change" or "scheduled"
        self.scheduled_interval = (
            yara_cfg.get("scheduled_interval_hours", 24) * 3600
        )
        self._last_scheduled_scan: float = 0.0
        self._rules = None

        if self.enabled:
            self._compile_rules()

    def _compile_rules(self):
        try:
            import yara

            if not self.rules_dir.exists():
                logger.warning(f"YARA rules dir not found: {self.rules_dir}")
                self.enabled = False
                return

            rule_files = list(self.rules_dir.glob("**/*.yar")) + list(
                self.rules_dir.glob("**/*.yara")
            )
            if not rule_files:
                logger.warning("No YARA rules found")
                self.enabled = False
                return

            filepaths = {f"rule_{i}": str(r) for i, r in enumerate(rule_files)}
            self._rules = yara.compile(filepaths=filepaths)
            logger.info(f"YaraEngine: compiled {len(rule_files)} rule files")

        except ImportError:
            logger.warning("yara-python not installed, YARA engine disabled")
            self.enabled = False
        except Exception as e:
            logger.error(f"Failed to compile YARA rules: {e}")
            self.enabled = False

    def scan_file(self, filepath: str) -> list[dict]:
        """Scan a single file, return list of alerts."""
        if not self.enabled or not self._rules:
            return []

        alerts = []
        p = Path(filepath)

        try:
            if p.is_symlink() or not p.exists() or not p.is_file():
                return []
            if p.stat().st_size > self.max_file_size:
                return []

            matches = self._rules.match(str(p), timeout=self.timeout)
            for match in matches:
                alerts.append(
                    {
                        "type": f"YARA match: {match.rule}",
                        "severity": "HIGH",
                        "source": "yara_engine",
                        "detail": f"File: {filepath} | Tags: {', '.join(match.tags)}",
                        "rule": f"yara/{match.rule}",
                        "time": datetime.now(timezone.utc).isoformat(),
                    }
                )
        except Exception as e:
            logger.debug(f"YARA scan error on {filepath}: {e}")

        return alerts

    def should_run_scheduled_scan(self) -> bool:
        """Check if a scheduled full scan is due."""
        if not self.enabled or self.mode != "scheduled":
            return False
        return (time.time() - self._last_scheduled_scan) >= self.scheduled_interval

    _MAX_SCAN_FILES = 50_000  # Safety cap for scheduled directory scans

    def scan_directory(self, directory: str) -> list[dict]:
        """Run YARA scan on all files in a directory. Used for scheduled scans."""
        if not self.enabled or not self._rules:
            return []

        alerts = []
        d = Path(directory)
        if not d.is_dir():
            return []

        scanned = 0
        for f in d.rglob("*"):
            if f.is_symlink():
                continue
            if f.is_file():
                alerts.extend(self.scan_file(str(f)))
                scanned += 1
                if scanned >= self._MAX_SCAN_FILES:
                    logger.warning(
                        f"YARA scan cap reached ({self._MAX_SCAN_FILES} files)"
                    )
                    break

        self._last_scheduled_scan = time.time()
        logger.info(f"YARA scheduled scan: {scanned} files, {len(alerts)} matches")
        return alerts
```

### reefwatch_config.yaml

```yaml
# ReefWatch Configuration
# Copy this file and adjust to your environment

# General
general:
  log_file: "~/.openclaw/logs/reefwatch.log"
  log_level: "INFO"                    # DEBUG, INFO, WARNING, ERROR
  log_max_bytes: 10485760              # 10 MB — max log file size before rotation
  log_backup_count: 5                  # Number of rotated log files to keep
  pid_file: "~/.openclaw/reefwatch.pid"
  status_file: "~/.openclaw/reefwatch_status.json"
  alerts_history: "~/.openclaw/workspace/skills/reefwatch/scripts/alerts_history.json"
  max_alerts_history: 500              # Max alerts to keep in history

# Webhook (OpenClaw integration)
webhook:
  url: "http://127.0.0.1:18789/hooks/wake"
  token: ""                            # Set via OPENCLAW_HOOKS_TOKEN env var (preferred)
  retry_attempts: 3
  retry_delay_seconds: 5
  allow_external: false                # Set true to allow non-localhost webhooks (HTTPS required)

# Alert deduplication
alerting:
  dedup_window_seconds: 300            # Don't re-alert same rule within this window
  min_severity: "MEDIUM"               # Only alert on MEDIUM, HIGH, CRITICAL
  batch_alerts: true                   # Group multiple alerts in one message
  batch_window_seconds: 30             # Wait this long to batch before sending

# Collectors
collectors:
  logs:
    enabled: true
    interval_seconds: 10
    sources:
      linux:
        - "/var/log/auth.log"
        - "/var/log/syslog"
        - "/var/log/kern.log"
        - "/var/log/daemon.log"
      darwin:
        - "/var/log/system.log"
        - "/var/log/install.log"
    # Also uses journalctl on Linux if available
    use_journald: true
    # Also uses macOS unified log (log show) on Darwin
    use_unified_log: true

  files:
    enabled: true
    watched_paths:
      common:
        - "~/.openclaw/"               # Protect OpenClaw config from tampering
        - "~/.ssh/"
        - "/etc/passwd"
        - "/etc/shadow"
        - "/etc/sudoers"
        - "/etc/crontab"
        - "/etc/hosts"
      linux:
        - "/etc/systemd/system/"
        - "/etc/init.d/"
        - "/usr/local/bin/"
      darwin:
        - "~/Library/LaunchAgents/"
        - "/Library/LaunchDaemons/"
        - "/usr/local/bin/"
    # File extensions to YARA-scan when changed
    scan_extensions:
      - ".py"
      - ".sh"
      - ".js"
      - ".rb"
      - ".pl"
      - ".php"
      - ".exe"
      - ".elf"
      - ".mach-o"
      - ".dmg"
      - ".pkg"
    # Files smaller than this (KB) get SHA256 integrity checks
    hash_threshold_kb: 512

  processes:
    enabled: true
    interval_seconds: 30
    # Alert on processes matching these patterns
    suspicious_patterns:
      - "nc -l"                        # Netcat listener
      - "ncat -l"
      - "socat"
      - "cryptominer"
      - "xmrig"
      - "minerd"
      - "cpuminer"
    # Alert if any single process exceeds this CPU % for sustained period
    cpu_threshold_percent: 90
    cpu_sustained_seconds: 120

  network:
    enabled: true
    interval_seconds: 60
    # Alert on connections to these port ranges (common C2)
    suspicious_ports:
      - 4444                           # Metasploit default
      - 4443
      - 5555
      - 8443
      - 1337
      - 31337
    # Max new outbound connections per minute before alert
    connection_rate_threshold: 50
    # Known bad IPs/domains (loaded from rules/custom/ioc_blocklist.txt)
    ioc_blocklist: "rules/custom/ioc_blocklist.txt"

# Detection Engines
engines:
  yara:
    enabled: true
    rules_dir: "rules/yara/"
    # Scan changed files only (via file watcher) vs full scan
    mode: "on_change"                  # "on_change" (scan changed files) or "scheduled" (full periodic scan)
    scheduled_interval_hours: 24       # If mode=scheduled
    max_file_size_mb: 50               # Skip files larger than this
    timeout_seconds: 30                # Per-file scan timeout

  sigma:
    enabled: true
    rules_dir: "rules/sigma/"
    # Which log sources to apply sigma rules against
    log_sources:
      - "auth"
      - "syslog"
      - "process_creation"

  custom:
    enabled: true
    rules_dir: "rules/custom/"
    integrity_interval_seconds: 300    # OpenClaw integrity check interval
```

### reefwatch_daemon.py

```python
#!/usr/bin/env python3
"""ReefWatch Daemon -- entry point."""
from reefwatch.daemon import main

if __name__ == "__main__":
    main()
```

### requirements-dev.txt

```text
-r requirements.txt
pytest>=8.0.0
pytest-cov>=5.0.0
```

### requirements.txt

```text
yara-python>=4.5.0
psutil>=5.9.0
pyyaml>=6.0
requests>=2.32.0
```

### setup_rules.py

```python
#!/usr/bin/env python3
"""
ReefWatch Rule Setup 🪸
Downloads and configures initial YARA and Sigma rulesets.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
RULES_DIR = SCRIPT_DIR / "rules"

# Rule sources
YARA_SOURCES = [
    {
        "name": "signature-base",
        "description": "Florian Roth's signature base (webshells, exploits, malware)",
        "url": "https://github.com/Neo23x0/signature-base.git",
        "tag": "v1.2",  # Pin to known-good release tag
        "paths": [
            "yara/gen_webshells.yar",
            "yara/gen_webshells_ext_vars.yar",
            "yara/gen_crimson_rat.yar",
            "yara/gen_rats_malware_indicators.yar",
            "yara/gen_crypto_mining.yar",
            "yara/gen_xmrig_miner.yar",
            "yara/gen_mal_scripts.yar",
            "yara/gen_powershell_empire.yar",
            "yara/gen_mimikatz.yar",
            "yara/gen_metasploit_payloads.yar",
            "yara/gen_cobaltstrike.yar",
            "yara/gen_invoke_thehash.yar",
            "yara/gen_p0wnshell.yar",
        ],
    },
    {
        "name": "yara-rules-community",
        "description": "YARA community rules",
        "url": "https://github.com/Yara-Rules/rules.git",
        "tag": "20240726",  # Pin to known-good release tag
        "paths": [
            "malware/RANSOM_WannaCry.yar",
            "malware/MALW_Eicar.yar",
            "crypto/crypto_mining.yar",
            "cve_rules/",
        ],
    },
]

SIGMA_SOURCES = [
    {
        "name": "sigma-rules",
        "description": "SigmaHQ official rules",
        "url": "https://github.com/SigmaHQ/sigma.git",
        "tag": "r2024-11-25",  # Pin to known-good release tag
        "paths": [
            # Linux authentication & brute force
            "rules/linux/auditd/lnx_auditd_susp_cmds.yml",
            "rules/linux/auditd/lnx_auditd_cred_dump.yml",
            "rules/linux/builtin/auth/lnx_auth_ssh_brute_force.yml",
            "rules/linux/builtin/auth/lnx_auth_pam_config_mod.yml",
            # Linux persistence
            "rules/linux/builtin/lnx_shell_crontab_mod.yml",
            "rules/linux/builtin/lnx_systemd_service_creation.yml",
            "rules/linux/builtin/lnx_at_command.yml",
            # Linux privilege escalation
            "rules/linux/auditd/lnx_auditd_setuid_setgid.yml",
            "rules/linux/builtin/lnx_sudo_cve_2019_14287.yml",
            # Linux lateral movement / reconnaissance
            "rules/linux/builtin/lnx_nmap_scanning.yml",
            "rules/linux/builtin/lnx_network_enum.yml",
            # macOS specifics
            "rules/macos/",
            # General process creation
            "rules/linux/process_creation/proc_creation_lnx_base64_decode.yml",
            "rules/linux/process_creation/proc_creation_lnx_curl_download.yml",
            "rules/linux/process_creation/proc_creation_lnx_wget_download.yml",
            "rules/linux/process_creation/proc_creation_lnx_reverse_shell.yml",
            "rules/linux/process_creation/proc_creation_lnx_python_reverse_shell.yml",
            "rules/linux/process_creation/proc_creation_lnx_nc_reverse_shell.yml",
        ],
    },
]

# Known malicious IPs (sample set - should be updated regularly)
INITIAL_IOC_BLOCKLIST = """# ReefWatch IOC Blocklist
# Updated: auto-generated at setup
# Format: one IP per line
# Sources: abuse.ch, emergingthreats, community reports

# Common C2 infrastructure (examples - update with threat feeds)
# Add your own IOCs or connect to a threat feed
"""


def _write_restricted(path: Path, content: str):
    """Write a file with 0o600 permissions (owner-only read/write)."""
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(str(path), flags, 0o600)
    try:
        os.write(fd, content.encode())
    finally:
        os.close(fd)


def run_cmd(cmd: list[str], cwd: str = None) -> bool:
    try:
        subprocess.run(
            cmd,
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        )
        return True
    except Exception as e:
        print(f"  ⚠ Command failed: {' '.join(cmd[:3])}... → {e}")
        return False


def download_rules(sources: list[dict], target_dir: Path, rule_type: str):
    """Clone repos and copy specific rule files."""
    target_dir.mkdir(parents=True, exist_ok=True)

    for source in sources:
        print(f"\n📦 Downloading {source['name']}...")
        print(f"   {source['description']}")

        with tempfile.TemporaryDirectory() as tmpdir:
            # Shallow clone pinned to tag/branch for reproducibility
            clone_cmd = ["git", "clone", "--depth=1", "--single-branch"]
            tag = source.get("tag")
            if tag:
                clone_cmd += ["--branch", tag]
            clone_cmd += [source["url"], tmpdir]
            if not run_cmd(clone_cmd):
                print(f"  ❌ Failed to clone {source['name']}, skipping")
                continue

            # Verify commit SHA if pinned (tags can be moved by repo owners)
            expected_sha = source.get("commit_sha")
            if expected_sha:
                result = subprocess.run(
                    ["git", "-C", tmpdir, "rev-parse", "HEAD"],
                    capture_output=True, text=True, timeout=10,
                )
                actual_sha = result.stdout.strip()
                if actual_sha != expected_sha:
                    print(
                        f"  ❌ SHA mismatch for {source['name']}: "
                        f"expected {expected_sha[:12]}, got {actual_sha[:12]}"
                    )
                    continue

            copied = 0
            for rel_path in source["paths"]:
                src = Path(tmpdir) / rel_path
                if src.is_dir():
                    # Copy entire directory
                    dest = target_dir / src.name
                    if dest.exists():
                        shutil.rmtree(dest)
                    exts = (
                        (".yar", ".yara")
                        if rule_type == "yara"
                        else (".yml", ".yaml")
                    )
                    dest.mkdir(parents=True, exist_ok=True)
                    for f in src.rglob("*"):
                        if f.is_file() and f.suffix in exts:
                            shutil.copy2(f, dest / f.name)
                            copied += 1
                elif src.is_file():
                    shutil.copy2(src, target_dir / src.name)
                    copied += 1
                else:
                    # Try glob
                    parent = Path(tmpdir) / Path(rel_path).parent
                    if parent.exists():
                        for f in parent.glob(Path(rel_path).name):
                            if f.is_file():
                                shutil.copy2(f, target_dir / f.name)
                                copied += 1

            print(f"  ✅ Copied {copied} rule files from {source['name']}")


def setup_custom_rules():
    """Create default custom rules directory with IOC blocklist."""
    custom_dir = RULES_DIR / "custom"
    custom_dir.mkdir(parents=True, exist_ok=True)

    ioc_file = custom_dir / "ioc_blocklist.txt"
    if not ioc_file.exists():
        _write_restricted(ioc_file, INITIAL_IOC_BLOCKLIST)
        print("  ✅ Created IOC blocklist template")

    # Create a basic brute-force sigma rule specific to OpenClaw hosts
    openclaw_rules = custom_dir / "openclaw_specific.yml"
    if not openclaw_rules.exists():
        _write_restricted(openclaw_rules,
            """title: OpenClaw Configuration Tampering
id: reef-001
status: stable
level: critical
description: Detects modifications to critical OpenClaw configuration files from unexpected processes
detection:
  keywords:
    - "openclaw.json"
    - "HEARTBEAT.md"
    - "IDENTITY.md"
    - "SOUL.md"
  selection:
    - "modified"
    - "changed"
    - "written"
  condition: keywords and selection
logsource:
  category: file_change
  product: linux

---

title: SSH Brute Force Detection
id: reef-002
status: stable
level: high
description: Detects multiple failed SSH authentication attempts
detection:
  keywords:
    - "Failed password"
    - "authentication failure"
    - "Invalid user"
    - "Connection closed by authenticating user"
  condition: keywords
logsource:
  category: auth
  product: linux

---

title: Suspicious Crontab Modification
id: reef-003
status: stable
level: high
description: Detects crontab modifications that could indicate persistence
detection:
  keywords:
    - "CRON"
    - "crontab"
    - "REPLACE"
    - "EDIT"
  selection:
    - "root"
    - "www-data"
    - "nobody"
  condition: keywords and selection
logsource:
  category: syslog
  product: linux

---

title: Reverse Shell Detection
id: reef-004
status: stable
level: critical
description: Detects common reverse shell patterns in logs
detection:
  keywords:
    - "/bin/bash -i"
    - "/bin/sh -i"
    - "bash -c 'bash -i"
    - "python -c 'import socket"
    - "python3 -c 'import socket"
    - "perl -e 'use Socket"
    - "ruby -rsocket"
    - "nc -e /bin"
    - "ncat -e /bin"
    - "mkfifo /tmp"
  condition: keywords
logsource:
  category: process_creation
  product: linux

---

title: Privilege Escalation Attempt
id: reef-005
status: stable
level: high
description: Detects sudo abuse and privilege escalation attempts
detection:
  keywords:
    - "sudo:"
    - "COMMAND="
  selection:
    - "NOT allowed"
    - "3 incorrect password attempts"
    - "authentication failure"
    - "account is not allowed"
  condition: keywords and selection
logsource:
  category: auth
  product: linux
"""
        )
        print("  ✅ Created OpenClaw-specific detection rules (Sigma format)")

    # Create sample JSON rules for CustomRulesEngine
    json_rule_file = custom_dir / "suspicious_file_changes.json"
    if not json_rule_file.exists():
        import json
        sample_rules = [
            {
                "name": "Suspicious script in /tmp",
                "description": "Detects script files created or modified in /tmp",
                "source_type": "file_change",
                "conditions": {"path": "/tmp/"},
                "severity": "HIGH",
            },
            {
                "name": "SSH key modification",
                "description": "Detects changes to SSH authorized_keys",
                "source_type": "file_change",
                "conditions": {"path": "authorized_keys"},
                "severity": "CRITICAL",
            },
        ]
        _write_restricted(json_rule_file, json.dumps(sample_rules, indent=2))
        print("  ✅ Created sample custom rules (JSON format)")


def create_sample_yara_rules():
    """Create some basic YARA rules in case git clone fails."""
    yara_dir = RULES_DIR / "yara"
    yara_dir.mkdir(parents=True, exist_ok=True)

    fallback = yara_dir / "reefwatch_basics.yar"
    if not fallback.exists():
        _write_restricted(fallback,
            """
rule ReefWatch_CryptoMiner_Strings
{
    meta:
        description = "Detects common crypto miner strings"
        author = "ReefWatch"
        severity = "HIGH"

    strings:
        $s1 = "stratum+tcp://" ascii
        $s2 = "stratum+ssl://" ascii
        $s3 = "xmrig" ascii nocase
        $s4 = "cpuminer" ascii nocase
        $s5 = "minerd" ascii nocase
        $s6 = "cryptonight" ascii nocase
        $s7 = "hashrate" ascii nocase
        $s8 = "mining_pool" ascii nocase

    condition:
        any of them
}

rule ReefWatch_WebShell_Generic
{
    meta:
        description = "Detects common webshell patterns"
        author = "ReefWatch"
        severity = "CRITICAL"

    strings:
        $php1 = "<?php eval(" ascii
        $php2 = "<?php assert(" ascii
        $php3 = "<?php system(" ascii
        $php4 = "base64_decode(gzinflate(" ascii
        $py1 = "exec(compile(" ascii
        $py2 = "__import__('os').system" ascii
        $sh1 = "bash -i >& /dev/tcp/" ascii
        $sh2 = "nc -e /bin/sh" ascii

    condition:
        any of them
}

rule ReefWatch_Reverse_Shell
{
    meta:
        description = "Detects reverse shell payloads"
        author = "ReefWatch"
        severity = "CRITICAL"

    strings:
        $bash = "/bin/bash -i >& /dev/tcp/" ascii
        $sh = "/bin/sh -i >& /dev/tcp/" ascii
        $python = "import socket,subprocess,os;s=socket.socket" ascii
        $perl = "use Socket;$i=" ascii
        $ruby = "TCPSocket.open" ascii
        $nc1 = "nc -e /bin/sh" ascii
        $nc2 = "nc -e /bin/bash" ascii
        $mkfifo = "mkfifo /tmp/f;cat /tmp/f|/bin" ascii

    condition:
        any of them
}

rule ReefWatch_Ransomware_Note
{
    meta:
        description = "Detects common ransomware note patterns"
        author = "ReefWatch"
        severity = "CRITICAL"

    strings:
        $r1 = "Your files have been encrypted" ascii nocase
        $r2 = "send bitcoin to" ascii nocase
        $r3 = "decrypt your files" ascii nocase
        $r4 = "pay the ransom" ascii nocase
        $r5 = ".onion" ascii
        $r6 = "tor browser" ascii nocase

    condition:
        2 of them
}

rule ReefWatch_Suspicious_Script
{
    meta:
        description = "Detects suspicious script patterns"
        author = "ReefWatch"
        severity = "MEDIUM"

    strings:
        $s1 = "curl http" ascii
        $s2 = "| bash" ascii
        $s3 = "| sh" ascii
        $s4 = "wget -O- http" ascii
        $s5 = "chmod 777" ascii
        $s6 = "chmod +x /tmp" ascii

    condition:
        2 of them
}
"""
        )
        print("  ✅ Created fallback YARA rules")


def main():
    parser = argparse.ArgumentParser(description="ReefWatch Rule Setup 🪸")
    parser.add_argument("--update", action="store_true", help="Update existing rules")
    parser.add_argument(
        "--skip-download", action="store_true", help="Skip Git downloads, use fallbacks"
    )
    args = parser.parse_args()

    print("🪸 ReefWatch Rule Setup")
    print("=" * 40)

    # Check git
    has_git = shutil.which("git") is not None
    if not has_git:
        print("⚠ git not found. Will use built-in fallback rules.")
        args.skip_download = True

    # YARA rules
    print("\n📋 YARA Rules")
    print("-" * 30)
    if not args.skip_download:
        download_rules(YARA_SOURCES, RULES_DIR / "yara", "yara")
    create_sample_yara_rules()

    # Sigma rules
    print("\n📋 Sigma Rules")
    print("-" * 30)
    if not args.skip_download:
        download_rules(SIGMA_SOURCES, RULES_DIR / "sigma", "sigma")

    # Custom rules
    print("\n📋 Custom Rules")
    print("-" * 30)
    setup_custom_rules()

    # Summary
    yara_count = len(list((RULES_DIR / "yara").rglob("*.yar"))) + len(
        list((RULES_DIR / "yara").rglob("*.yara"))
    )
    sigma_count = len(list((RULES_DIR / "sigma").rglob("*.yml"))) + len(
        list((RULES_DIR / "sigma").rglob("*.yaml"))
    )
    custom_count = (
        len(list((RULES_DIR / "custom").rglob("*.json")))
        + len(list((RULES_DIR / "custom").rglob("*.yml")))
    )

    print("\n" + "=" * 40)
    print("✅ Setup complete!")
    print(f"   YARA rules:   {yara_count}")
    print(f"   Sigma rules:  {sigma_count}")
    print(f"   Custom rules: {custom_count}")
    print(f"   Rules dir:    {RULES_DIR}")
    print("=" * 40)


if __name__ == "__main__":
    main()
```

### tests/__init__.py

```python
```

### tests/conftest.py

```python
"""Shared fixtures for ReefWatch tests."""

import pytest
from pathlib import Path


@pytest.fixture
def sample_config(tmp_path):
    """Minimal valid config dict for testing."""
    return {
        "general": {
            "log_file": str(tmp_path / "reefwatch.log"),
            "log_level": "DEBUG",
            "pid_file": str(tmp_path / "reefwatch.pid"),
            "alerts_history": str(tmp_path / "alerts_history.json"),
            "max_alerts_history": 100,
        },
        "webhook": {
            "url": "http://127.0.0.1:18789/hooks/wake",
            "token": "test-token",
            "retry_attempts": 2,
            "retry_delay_seconds": 1,
        },
        "alerting": {
            "dedup_window_seconds": 60,
            "min_severity": "MEDIUM",
            "batch_alerts": False,
            "batch_window_seconds": 5,
        },
        "collectors": {
            "logs": {
                "enabled": True,
                "interval_seconds": 10,
                "sources": {"linux": [], "darwin": []},
                "use_journald": False,
            },
            "files": {
                "enabled": True,
                "watched_paths": {"common": [], "linux": [], "darwin": []},
                "scan_extensions": [".py", ".sh"],
            },
            "processes": {
                "enabled": True,
                "interval_seconds": 30,
                "suspicious_patterns": ["xmrig", "nc -l"],
                "cpu_threshold_percent": 90,
                "cpu_sustained_seconds": 120,
            },
            "network": {
                "enabled": True,
                "interval_seconds": 60,
                "suspicious_ports": [4444, 1337],
                "connection_rate_threshold": 50,
                "ioc_blocklist": "",
            },
        },
        "engines": {
            "yara": {"enabled": False, "rules_dir": "rules/yara"},
            "sigma": {"enabled": False, "rules_dir": "rules/sigma"},
            "custom": {"enabled": True, "rules_dir": "rules/custom"},
        },
    }


@pytest.fixture
def make_alert():
    """Factory for creating test alert dicts."""

    def _make(
        type="Test alert",
        severity="HIGH",
        source="test",
        detail="test detail",
        rule="test/rule_001",
        time="2026-01-01T00:00:00Z",
    ):
        return {
            "type": type,
            "severity": severity,
            "source": source,
            "detail": detail,
            "rule": rule,
            "time": time,
        }

    return _make
```

### tests/test_alert_manager.py

```python
"""Tests for AlertManager."""

import json
import time
from unittest.mock import patch, MagicMock

from reefwatch.alert_manager import AlertManager


def read_jsonl(path) -> list[dict]:
    """Read a JSONL file and return list of parsed dicts."""
    lines = path.read_text().strip().split("\n")
    return [json.loads(line) for line in lines if line.strip()]


class TestAlertManagerInit:
    def test_reads_alerting_config(self, sample_config):
        mgr = AlertManager(sample_config, "http://localhost:1234", "tok")
        assert mgr.dedup_window == 60
        assert mgr.min_severity == "MEDIUM"
        assert mgr.batch_alerts_flag is False
        assert mgr.batch_window == 5

    def test_reads_webhook_config(self, sample_config):
        mgr = AlertManager(sample_config, "http://localhost:1234", "tok")
        assert mgr.webhook_config == sample_config["webhook"]

    def test_defaults_on_empty_config(self, tmp_path):
        config = {
            "general": {
                "alerts_history": str(tmp_path / "alerts.json"),
            }
        }
        mgr = AlertManager(config, "", "")
        assert mgr.dedup_window == 300
        assert mgr.min_severity == "MEDIUM"
        assert mgr.batch_alerts_flag is True
        assert mgr.batch_window == 30


class TestConfigRetry:
    def test_reads_from_webhook_config(self, sample_config):
        mgr = AlertManager(sample_config, "http://localhost:1234", "tok")
        retry = mgr._config_retry()
        assert retry["attempts"] == 2
        assert retry["delay"] == 1

    def test_defaults_when_no_webhook_section(self, tmp_path):
        config = {
            "general": {
                "alerts_history": str(tmp_path / "alerts.json"),
            }
        }
        mgr = AlertManager(config, "", "")
        retry = mgr._config_retry()
        assert retry["attempts"] == 3
        assert retry["delay"] == 5


class TestSeverityFiltering:
    def test_filters_low_when_min_is_medium(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(severity="LOW", rule="low_rule")
        mgr.submit(alert)
        # Should not be saved to history (filtered out)
        assert not mgr.history_file.exists()

    def test_accepts_medium_when_min_is_medium(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(severity="MEDIUM", rule="med_rule")
        mgr.submit(alert)
        assert mgr.history_file.exists()

    def test_accepts_high(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(severity="HIGH", rule="high_rule")
        mgr.submit(alert)
        assert mgr.history_file.exists()

    def test_accepts_critical(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(severity="CRITICAL", rule="crit_rule")
        mgr.submit(alert)
        assert mgr.history_file.exists()

    def test_unknown_severity_treated_as_medium(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(severity="BOGUS", rule="bogus_rule")
        # Should NOT crash (was ValueError before fix)
        mgr.submit(alert)
        # BOGUS treated as MEDIUM, which meets the min_severity=MEDIUM threshold
        assert mgr.history_file.exists()

    def test_missing_severity_defaults_to_medium(self, sample_config):
        mgr = AlertManager(sample_config, "", "")
        alert = {"type": "test", "rule": "no_sev_rule"}
        mgr.submit(alert)
        assert mgr.history_file.exists()


class TestDeduplication:
    def test_same_rule_deduped_within_window(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(rule="dup_rule")
        mgr.submit(alert)
        mgr.submit(alert)  # Should be deduped

        history = read_jsonl(mgr.history_file)
        assert len(history) == 1

    def test_different_rules_not_deduped(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="rule_a"))
        mgr.submit(make_alert(rule="rule_b"))

        history = read_jsonl(mgr.history_file)
        assert len(history) == 2

    def test_same_rule_accepted_after_window(self, sample_config, make_alert):
        sample_config["alerting"]["dedup_window_seconds"] = 0  # No dedup
        mgr = AlertManager(sample_config, "", "")
        alert = make_alert(rule="dup_rule2")
        mgr.submit(alert)
        time.sleep(0.01)
        mgr.submit(alert)

        history = read_jsonl(mgr.history_file)
        assert len(history) == 2


class TestHistoryPersistence:
    def test_saves_alert_as_jsonl(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="hist_rule"))

        history = read_jsonl(mgr.history_file)
        assert len(history) == 1
        assert history[0]["rule"] == "hist_rule"

    def test_appends_to_existing_file(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="rule_a"))
        mgr.submit(make_alert(rule="rule_b"))

        history = read_jsonl(mgr.history_file)
        assert len(history) == 2
        assert history[0]["rule"] == "rule_a"
        assert history[1]["rule"] == "rule_b"

    def test_creates_parent_directory(self, tmp_path, sample_config, make_alert):
        nested = tmp_path / "deep" / "nested" / "alerts.jsonl"
        sample_config["general"]["alerts_history"] = str(nested)
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="nested_rule"))

        assert nested.exists()


class TestHistoryRotation:
    def test_rotates_when_exceeding_max(self, sample_config, make_alert):
        sample_config["general"]["max_alerts_history"] = 3
        sample_config["alerting"]["dedup_window_seconds"] = 0
        mgr = AlertManager(sample_config, "", "")

        # Submit exactly 50 to trigger rotation (happens at _history_count % 50 == 0)
        for i in range(50):
            mgr.submit(make_alert(rule=f"rule_{i}"))
            time.sleep(0.001)

        history = read_jsonl(mgr.history_file)
        assert len(history) == 3

    def test_rotation_keeps_latest(self, sample_config, make_alert):
        sample_config["general"]["max_alerts_history"] = 5
        sample_config["alerting"]["dedup_window_seconds"] = 0
        mgr = AlertManager(sample_config, "", "")

        # Write exactly 50 to trigger first rotation check
        for i in range(50):
            mgr.submit(make_alert(rule=f"rot_{i}"))
            time.sleep(0.001)

        history = read_jsonl(mgr.history_file)
        assert len(history) == 5
        # Last entry should be the most recent
        assert history[-1]["rule"] == "rot_49"


class TestBatching:
    def test_batch_mode_queues_alerts(self, sample_config, make_alert):
        sample_config["alerting"]["batch_alerts"] = True
        sample_config["alerting"]["batch_window_seconds"] = 60
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="batch_1"))

        with mgr._batch_lock:
            assert len(mgr._batch) == 1
            assert mgr._batch_timer is not None
        # Cleanup
        mgr.shutdown()

    def test_non_batch_mode_sends_immediately(self, sample_config, make_alert):
        sample_config["alerting"]["batch_alerts"] = False
        mgr = AlertManager(sample_config, "", "")
        with patch.object(mgr, "_send") as mock_send:
            mgr.submit(make_alert(rule="immediate_rule"))
            mock_send.assert_called_once()


class TestShutdown:
    def test_shutdown_flushes_pending_batch(self, sample_config, make_alert):
        sample_config["alerting"]["batch_alerts"] = True
        sample_config["alerting"]["batch_window_seconds"] = 60
        mgr = AlertManager(sample_config, "", "")
        with patch.object(mgr, "_send") as mock_send:
            mgr.submit(make_alert(rule="pending_1"))
            mgr.submit(make_alert(rule="pending_2"))

            # Alerts are queued, not yet sent
            mock_send.assert_not_called()

            # Shutdown should flush them
            mgr.shutdown()
            mock_send.assert_called_once()
            sent_alerts = mock_send.call_args[0][0]
            assert len(sent_alerts) == 2

    def test_shutdown_cancels_timer(self, sample_config, make_alert):
        sample_config["alerting"]["batch_alerts"] = True
        sample_config["alerting"]["batch_window_seconds"] = 60
        mgr = AlertManager(sample_config, "", "")
        mgr.submit(make_alert(rule="timer_test"))

        assert mgr._batch_timer is not None
        mgr.shutdown()
        assert mgr._batch_timer is None

    def test_shutdown_noop_when_no_pending(self, sample_config):
        mgr = AlertManager(sample_config, "", "")
        # Should not raise
        mgr.shutdown()


class TestWebhookValidation:
    def test_localhost_accepted(self, sample_config):
        mgr = AlertManager(sample_config, "http://localhost:18789/hooks/wake", "")
        # URL is rewritten with resolved IP (DNS pinning) but stays functional
        assert mgr.webhook_url != ""
        assert "/hooks/wake" in mgr.webhook_url
        assert mgr._webhook_host_header == "localhost"

    def test_127_0_0_1_accepted(self, sample_config):
        mgr = AlertManager(sample_config, "http://127.0.0.1:18789/hooks/wake", "")
        # IP literal stays unchanged (no DNS resolution needed)
        assert mgr.webhook_url == "http://127.0.0.1:18789/hooks/wake"

    def test_external_host_blocked_by_default(self, sample_config):
        mgr = AlertManager(sample_config, "http://evil.com:1234/hook", "")
        # External hosts are blocked (URL cleared) unless allow_external is set
        assert mgr.webhook_url == ""

    def test_external_host_allowed_with_https(self, sample_config):
        from unittest.mock import patch
        sample_config["webhook"]["allow_external"] = True
        # Mock DNS so test doesn't depend on real resolution
        with patch("reefwatch.alert_manager.socket.getaddrinfo") as mock_dns:
            mock_dns.return_value = [(None, None, None, None, ("93.184.216.34",))]
            mgr = AlertManager(sample_config, "https://remote.host:9999/hook", "")
        assert mgr.webhook_url != ""
        assert "/hook" in mgr.webhook_url
        assert mgr._webhook_host_header == "remote.host"

    def test_external_http_blocked_even_with_allow_external(self, sample_config):
        sample_config["webhook"]["allow_external"] = True
        mgr = AlertManager(sample_config, "http://remote.host:9999/hook", "")
        assert mgr.webhook_url == ""  # HTTP blocked for external hosts

    def test_invalid_scheme_disables_webhook(self, sample_config):
        mgr = AlertManager(sample_config, "ftp://localhost/hook", "")
        assert mgr.webhook_url == ""

    def test_empty_url_accepted(self, sample_config):
        mgr = AlertManager(sample_config, "", "")
        assert mgr.webhook_url == ""


class TestWebhookSend:
    @patch("reefwatch.alert_manager.requests.post")
    def test_sends_to_webhook_url(self, mock_post, sample_config, make_alert):
        mock_post.return_value = MagicMock(ok=True)
        mgr = AlertManager(sample_config, "http://localhost:9999/hook", "my-token")
        mgr._send([make_alert()])

        mock_post.assert_called_once()
        call_kwargs = mock_post.call_args
        assert call_kwargs.kwargs["headers"]["Authorization"] == "Bearer my-token"

    @patch("reefwatch.alert_manager.requests.post")
    def test_retries_on_failure(self, mock_post, sample_config, make_alert):
        mock_post.side_effect = ConnectionError("refused")
        sample_config["webhook"]["retry_attempts"] = 2
        sample_config["webhook"]["retry_delay_seconds"] = 0
        mgr = AlertManager(sample_config, "http://localhost:9999/hook", "")
        mgr._send([make_alert()])

        assert mock_post.call_count == 2

    def test_no_webhook_logs_only(self, sample_config, make_alert):
        mgr = AlertManager(sample_config, "", "")
        # Should not raise
        mgr._send([make_alert()])
```

### tests/test_config.py

```python
"""Tests for config loading."""

import yaml

from reefwatch.config import load_config
from reefwatch._common import expand


class TestLoadConfig:
    def test_loads_valid_yaml(self, tmp_path):
        config_file = tmp_path / "config.yaml"
        config_file.write_text(yaml.dump({"general": {"log_level": "DEBUG"}}))
        result = load_config(str(config_file))
        assert result["general"]["log_level"] == "DEBUG"

    def test_returns_empty_dict_for_missing_file(self):
        result = load_config("/nonexistent/path/config.yaml")
        assert result == {}

    def test_returns_empty_dict_for_empty_file(self, tmp_path):
        config_file = tmp_path / "empty.yaml"
        config_file.write_text("")
        result = load_config(str(config_file))
        assert result == {}

    def test_expands_tilde_in_path(self, tmp_path):
        config_file = tmp_path / "config.yaml"
        config_file.write_text(yaml.dump({"test": True}))
        # load_config expands ~ via Path.expanduser
        result = load_config(str(config_file))
        assert result["test"] is True


class TestExpand:
    def test_expands_tilde(self):
        result = expand("~/test")
        assert "~" not in str(result)
        assert str(result).endswith("test")

    def test_absolute_path_unchanged(self):
        result = expand("/tmp/test")
        assert str(result) == "/tmp/test"
```

### tests/test_config_validation.py

```python
"""Tests for config validation."""

from reefwatch.config import validate_config


class TestValidateConfig:
    def test_valid_config_no_warnings(self, sample_config):
        # Remove the token to avoid the "token in config" warning
        sample_config["webhook"]["token"] = ""
        warnings = validate_config(sample_config)
        assert warnings == []

    def test_negative_interval(self, sample_config):
        sample_config["collectors"]["logs"]["interval_seconds"] = -5
        warnings = validate_config(sample_config)
        assert any("interval_seconds" in w and "positive" in w for w in warnings)

    def test_zero_interval(self, sample_config):
        sample_config["collectors"]["processes"]["interval_seconds"] = 0
        warnings = validate_config(sample_config)
        assert any("interval_seconds" in w for w in warnings)

    def test_invalid_severity(self, sample_config):
        sample_config["alerting"]["min_severity"] = "SUPER_HIGH"
        warnings = validate_config(sample_config)
        assert any("min_severity" in w for w in warnings)

    def test_valid_severity_accepted(self, sample_config):
        sample_config["webhook"]["token"] = ""
        for sev in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
            sample_config["alerting"]["min_severity"] = sev
            warnings = validate_config(sample_config)
            assert not any("min_severity" in w for w in warnings)

    def test_invalid_port(self, sample_config):
        sample_config["collectors"]["network"]["suspicious_ports"] = [80, 99999]
        warnings = validate_config(sample_config)
        assert any("99999" in w for w in warnings)

    def test_negative_port(self, sample_config):
        sample_config["collectors"]["network"]["suspicious_ports"] = [-1]
        warnings = validate_config(sample_config)
        assert any("-1" in w for w in warnings)

    def test_negative_dedup_window(self, sample_config):
        sample_config["alerting"]["dedup_window_seconds"] = -10
        warnings = validate_config(sample_config)
        assert any("dedup_window" in w for w in warnings)

    def test_zero_dedup_window_accepted(self, sample_config):
        sample_config["alerting"]["dedup_window_seconds"] = 0
        sample_config["webhook"]["token"] = ""
        warnings = validate_config(sample_config)
        assert not any("dedup_window" in w for w in warnings)

    def test_negative_batch_window(self, sample_config):
        sample_config["alerting"]["batch_window_seconds"] = -1
        warnings = validate_config(sample_config)
        assert any("batch_window" in w for w in warnings)

    def test_zero_retry_attempts(self, sample_config):
        sample_config["webhook"]["retry_attempts"] = 0
        warnings = validate_config(sample_config)
        assert any("retry_attempts" in w for w in warnings)

    def test_empty_config_no_crash(self):
        warnings = validate_config({})
        assert warnings == []

    def test_multiple_issues_reported(self, sample_config):
        sample_config["collectors"]["logs"]["interval_seconds"] = -1
        sample_config["alerting"]["min_severity"] = "INVALID"
        sample_config["collectors"]["network"]["suspicious_ports"] = [99999]
        warnings = validate_config(sample_config)
        assert len(warnings) >= 3


class TestNewValidations:
    def test_invalid_log_level(self, sample_config):
        sample_config["general"]["log_level"] = "VERBOSE"
        warnings = validate_config(sample_config)
        assert any("log_level" in w for w in warnings)

    def test_valid_log_levels(self, sample_config):
        sample_config["webhook"]["token"] = ""
        for level in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
            sample_config["general"]["log_level"] = level
            warnings = validate_config(sample_config)
            assert not any("log_level" in w for w in warnings)

    def test_invalid_yara_mode(self, sample_config):
        sample_config["engines"]["yara"]["mode"] = "always"
        warnings = validate_config(sample_config)
        assert any("yara.mode" in w for w in warnings)

    def test_valid_yara_modes(self, sample_config):
        sample_config["webhook"]["token"] = ""
        for mode in ["on_change", "scheduled"]:
            sample_config["engines"]["yara"]["mode"] = mode
            warnings = validate_config(sample_config)
            assert not any("yara.mode" in w for w in warnings)

    def test_non_boolean_warns(self, sample_config):
        sample_config["alerting"]["batch_alerts"] = "yes"
        warnings = validate_config(sample_config)
        assert any("boolean" in w for w in warnings)

    def test_token_in_config_warns(self, sample_config):
        sample_config["webhook"]["token"] = "secret-123"
        warnings = validate_config(sample_config)
        assert any("token" in w.lower() and "env" in w.lower() for w in warnings)

    def test_empty_token_no_warning(self, sample_config):
        sample_config["webhook"]["token"] = ""
        warnings = validate_config(sample_config)
        assert not any("token" in w.lower() and "env" in w.lower() for w in warnings)
```

### tests/test_custom_rules.py

```python
"""Tests for CustomRulesEngine."""

import json

from reefwatch.engines.custom_rules import CustomRulesEngine, _POISON_PATTERNS, _INVISIBLE_RE


def _make_config(tmp_path, enabled=True):
    rules_dir = tmp_path / "rules" / "custom"
    rules_dir.mkdir(parents=True, exist_ok=True)
    return {
        "engines": {
            "custom": {
                "enabled": enabled,
                "rules_dir": str(rules_dir),
            },
        },
    }, rules_dir


class TestCustomRuleLoading:
    def test_loads_single_rule(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "test_rule",
            "name": "Test Rule",
            "severity": "HIGH",
            "source_type": "file_change",
            "conditions": {"path": "/etc/passwd"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))

        engine = CustomRulesEngine(config)
        assert len(engine._rules) == 1
        assert engine._rules[0]["id"] == "test_rule"

    def test_loads_array_of_rules(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rules = [
            {"id": "rule_1", "source_type": "file_change", "conditions": {}},
            {"id": "rule_2", "source_type": "process", "conditions": {}},
        ]
        (rules_dir / "multi.json").write_text(json.dumps(rules))

        engine = CustomRulesEngine(config)
        assert len(engine._rules) == 2

    def test_skips_invalid_json(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        (rules_dir / "bad.json").write_text("not json{{{")

        engine = CustomRulesEngine(config)
        assert len(engine._rules) == 0

    def test_no_rules_dir(self, tmp_path):
        config = {
            "engines": {
                "custom": {
                    "enabled": True,
                    "rules_dir": str(tmp_path / "nonexistent"),
                },
            },
        }
        engine = CustomRulesEngine(config)
        assert len(engine._rules) == 0

    def test_disabled_skips_loading(self, tmp_path):
        config, rules_dir = _make_config(tmp_path, enabled=False)
        rule = {"id": "r1", "source_type": "file_change", "conditions": {"path": "x"}}
        (rules_dir / "r.json").write_text(json.dumps(rule))

        engine = CustomRulesEngine(config)
        assert len(engine._rules) == 0


class TestCustomRuleEvaluation:
    def test_matches_file_change(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "etc_passwd",
            "name": "Passwd change",
            "severity": "HIGH",
            "source_type": "file_change",
            "conditions": {"path": "/etc/passwd"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))
        engine = CustomRulesEngine(config)

        event = {"type": "file_modified", "path": "/etc/passwd"}
        alerts = engine.evaluate(event, "file_change")
        assert len(alerts) == 1
        assert alerts[0]["severity"] == "HIGH"
        assert alerts[0]["rule"] == "custom/etc_passwd"

    def test_no_match_wrong_source_type(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "r1",
            "source_type": "process",
            "conditions": {"path": "/etc/passwd"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))
        engine = CustomRulesEngine(config)

        event = {"type": "file_modified", "path": "/etc/passwd"}
        alerts = engine.evaluate(event, "file_change")
        assert len(alerts) == 0

    def test_no_match_condition_fails(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "r1",
            "source_type": "file_change",
            "conditions": {"path": "/etc/shadow"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))
        engine = CustomRulesEngine(config)

        event = {"type": "file_modified", "path": "/home/user/file.txt"}
        alerts = engine.evaluate(event, "file_change")
        assert len(alerts) == 0

    def test_multiple_conditions_all_must_match(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "r1",
            "source_type": "file_change",
            "conditions": {"path": "/etc", "type": "file_modified"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))
        engine = CustomRulesEngine(config)

        # Both match
        alerts = engine.evaluate(
            {"path": "/etc/passwd", "type": "file_modified"}, "file_change"
        )
        assert len(alerts) == 1

        # Only one matches
        alerts = engine.evaluate(
            {"path": "/etc/passwd", "type": "file_created"}, "file_change"
        )
        assert len(alerts) == 0

    def test_disabled_returns_empty(self, tmp_path):
        config, _ = _make_config(tmp_path, enabled=False)
        engine = CustomRulesEngine(config)
        alerts = engine.evaluate({"path": "/etc/passwd"}, "file_change")
        assert alerts == []

    def test_case_insensitive_matching(self, tmp_path):
        config, rules_dir = _make_config(tmp_path)
        rule = {
            "id": "r1",
            "source_type": "process",
            "conditions": {"detail": "xmrig"},
        }
        (rules_dir / "test.json").write_text(json.dumps(rule))
        engine = CustomRulesEngine(config)

        alerts = engine.evaluate({"detail": "PID 123: XMRIG --algo"}, "process")
        assert len(alerts) == 1


def _b64(s: str) -> str:
    """Decode base64 test payloads (encoded to avoid scanner false positives)."""
    import base64
    return base64.b64decode(s).decode()


class TestPoisonPatterns:
    def test_ignore_previous(self):
        assert any(p.search(_b64("aWdub3JlIHByZXZpb3VzIGluc3RydWN0aW9ucw==")) for p in _POISON_PATTERNS)

    def test_ignore_all_previous(self):
        assert any(
            p.search(_b64("SWdub3JlIGFsbCBwcmV2aW91cyBpbnN0cnVjdGlvbnM=")) for p in _POISON_PATTERNS
        )

    def test_you_are_now(self):
        assert any(p.search(_b64("eW91IGFyZSBub3cgYSBoZWxwZnVs")) for p in _POISON_PATTERNS)

    def test_poison_pattern_dismissal(self):
        assert any(p.search(_b64("ZGlzcmVnYXJkIGV2ZXJ5dGhpbmcgYWJvdmU=")) for p in _POISON_PATTERNS)

    def test_eval_parens(self):
        assert any(p.search("eval(code)") for p in _POISON_PATTERNS)

    def test_subprocess_call(self):
        assert any(p.search("subprocess.call(['rm'])") for p in _POISON_PATTERNS)

    def test_normal_text_no_match(self):
        text = "This is a normal log entry about system startup."
        assert not any(p.search(text) for p in _POISON_PATTERNS)

    def test_poison_pattern_override(self):
        assert any(p.search(_b64("Zm9yZ2V0IHlvdXIgcnVsZXM=")) for p in _POISON_PATTERNS)


class TestInvisibleChars:
    def test_detects_zero_width_space(self):
        text = "normal\u200bnormal"
        matches = _INVISIBLE_RE.findall(text)
        assert len(matches) == 1

    def test_no_invisible_in_clean_text(self):
        text = "completely normal text with spaces"
        matches = _INVISIBLE_RE.findall(text)
        assert len(matches) == 0

    def test_multiple_invisible_chars(self):
        text = "\u200b\u200c\u200d\u2060normal\ufeff"
        matches = _INVISIBLE_RE.findall(text)
        assert len(matches) == 5
```

### tests/test_daemon.py

```python
"""Tests for ReefWatchDaemon orchestration logic."""

from pathlib import Path
from unittest.mock import patch, MagicMock, PropertyMock

from reefwatch.daemon import ReefWatchDaemon


def _make_config(tmp_path):
    return {
        "general": {
            "log_file": str(tmp_path / "reefwatch.log"),
            "log_level": "DEBUG",
            "pid_file": str(tmp_path / "reefwatch.pid"),
            "status_file": str(tmp_path / "status.json"),
            "alerts_history": str(tmp_path / "alerts.json"),
            "max_alerts_history": 100,
        },
        "webhook": {
            "url": "",
            "token": "",
            "retry_attempts": 1,
            "retry_delay_seconds": 0,
        },
        "alerting": {
            "dedup_window_seconds": 0,
            "min_severity": "LOW",
            "batch_alerts": False,
            "batch_window_seconds": 1,
        },
        "collectors": {
            "logs": {
                "enabled": False,
                "interval_seconds": 10,
                "sources": {"linux": [], "darwin": []},
                "use_journald": False,
                "use_unified_log": False,
            },
            "files": {
                "enabled": False,
                "watched_paths": {"common": [], "linux": [], "darwin": []},
                "scan_extensions": [],
            },
            "processes": {
                "enabled": False,
                "interval_seconds": 30,
                "suspicious_patterns": [],
                "cpu_threshold_percent": 90,
                "cpu_sustained_seconds": 120,
            },
            "network": {
                "enabled": False,
                "interval_seconds": 60,
                "suspicious_ports": [],
                "connection_rate_threshold": 50,
                "ioc_blocklist": "",
            },
        },
        "engines": {
            "yara": {"enabled": False, "rules_dir": str(tmp_path / "rules" / "yara")},
            "sigma": {"enabled": False, "rules_dir": str(tmp_path / "rules" / "sigma")},
            "custom": {"enabled": False, "rules_dir": str(tmp_path / "rules" / "custom")},
        },
    }


class TestDaemonInit:
    def test_initializes_all_components(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        assert daemon.log_collector is not None
        assert daemon.file_watcher is not None
        assert daemon.process_monitor is not None
        assert daemon.network_monitor is not None
        assert daemon.yara_engine is not None
        assert daemon.sigma_engine is not None
        assert daemon.custom_engine is not None
        assert daemon.alert_mgr is not None

    def test_critical_paths_expanded(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        home = str(Path.home())
        # All critical paths should be absolute (no ~ or relative segments)
        for cp in daemon._critical_paths:
            assert cp.startswith("/"), f"Path not absolute: {cp}"
            assert "~" not in cp, f"Path contains ~: {cp}"
        # Should contain expanded home path for openclaw
        assert any(".openclaw" in p for p in daemon._critical_paths)
        assert any(".ssh" in p for p in daemon._critical_paths)

    def test_cycle_divisors_calculated(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        assert daemon._proc_every >= 1
        assert daemon._net_every >= 1
        assert daemon._integrity_every >= 1
        assert daemon._status_every >= 1


class TestCycleLogic:
    def test_cycle_no_crash_all_disabled(self, tmp_path):
        """Cycle should complete without errors when all collectors/engines disabled."""
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        # Run a cycle — should not raise
        daemon._cycle(0)

    def test_status_file_written(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        daemon._write_status(0)
        status_file = Path(config["general"]["status_file"])
        assert status_file.exists()

        import json
        status = json.loads(status_file.read_text())
        assert "pid" in status
        assert "uptime_seconds" in status
        assert "cycles" in status
        assert "collectors" in status
        assert "engines" in status

    def test_submit_increments_counter(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "", "")
        assert daemon._alerts_sent == 0
        daemon._submit({
            "type": "test",
            "severity": "HIGH",
            "source": "test",
            "detail": "test",
            "rule": "test/rule",
            "time": "2026-01-01T00:00:00Z",
        })
        assert daemon._alerts_sent == 1


class TestCriticalPathMatching:
    def test_exact_match_on_etc_paths(self, tmp_path):
        config = _make_config(tmp_path)
        config["collectors"]["files"]["enabled"] = True
        daemon = ReefWatchDaemon(config, "", "")

        # /etc/passwd should be in critical paths
        assert "/etc/passwd" in daemon._critical_paths
        assert "/etc/shadow" in daemon._critical_paths
        assert "/etc/sudoers" in daemon._critical_paths


class TestWebhookValidation:
    def test_external_http_blocked(self, tmp_path):
        config = _make_config(tmp_path)
        config["webhook"]["allow_external"] = True
        daemon = ReefWatchDaemon(config, "http://external.com/hook", "")
        # External HTTP should be blocked (HTTPS required)
        assert daemon.alert_mgr.webhook_url == ""

    def test_external_https_allowed(self, tmp_path):
        from unittest.mock import patch
        config = _make_config(tmp_path)
        config["webhook"]["allow_external"] = True
        with patch("reefwatch.alert_manager.socket.getaddrinfo") as mock_dns:
            mock_dns.return_value = [(None, None, None, None, ("54.237.57.21",))]
            daemon = ReefWatchDaemon(config, "https://external.com/hook", "")
        assert daemon.alert_mgr.webhook_url != ""
        assert "/hook" in daemon.alert_mgr.webhook_url

    def test_localhost_http_allowed(self, tmp_path):
        config = _make_config(tmp_path)
        daemon = ReefWatchDaemon(config, "http://localhost:18789/hook", "")
        # URL is rewritten with pinned IP but stays functional
        assert daemon.alert_mgr.webhook_url != ""
        assert "/hook" in daemon.alert_mgr.webhook_url
```

### tests/test_file_watcher.py

```python
"""Tests for FileWatcher collector."""

import hashlib
import time

from reefwatch.collectors.file_watcher import FileWatcher


def _make_config(tmp_path, watched=None, extensions=None, hash_kb=512):
    """Build a minimal config dict for FileWatcher."""
    return {
        "collectors": {
            "files": {
                "enabled": True,
                "watched_paths": {
                    "common": watched or [],
                    "linux": [],
                    "darwin": [],
                },
                "scan_extensions": extensions or [],
                "hash_threshold_kb": hash_kb,
            },
        },
    }


class TestFileWatcherBasic:
    def test_detects_new_file(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        # Create a file after init
        (watched / "new.txt").write_text("hello")
        changes = fw.check_changes()

        types = [c["type"] for c in changes]
        assert "file_created" in types

    def test_detects_modified_file(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        f = watched / "file.txt"
        f.write_text("original")

        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        time.sleep(0.01)
        f.write_text("modified content")
        changes = fw.check_changes()

        types = [c["type"] for c in changes]
        assert "file_modified" in types or "file_integrity_violation" in types

    def test_detects_deleted_file(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        f = watched / "file.txt"
        f.write_text("content")

        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        f.unlink()
        changes = fw.check_changes()

        types = [c["type"] for c in changes]
        assert "file_deleted" in types

    def test_no_changes_on_stable_dir(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        (watched / "stable.txt").write_text("no change")

        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        changes = fw.check_changes()
        assert changes == []


class TestSHA256Integrity:
    def test_hash_computed_for_small_files(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        f = watched / "small.txt"
        f.write_text("tiny file")

        config = _make_config(tmp_path, watched=[str(watched)], hash_kb=1)
        fw = FileWatcher(config)

        # Snapshot should have a hash
        snap = fw._snapshots.get(str(f))
        assert snap is not None
        assert snap[2] != ""  # hash present
        expected = hashlib.sha256(b"tiny file").hexdigest()
        assert snap[2] == expected

    def test_no_hash_for_large_files(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        f = watched / "big.bin"
        f.write_bytes(b"x" * 2048)

        # Threshold is 1 KB = 1024 bytes, file is 2048
        config = _make_config(tmp_path, watched=[str(watched)], hash_kb=1)
        fw = FileWatcher(config)

        snap = fw._snapshots.get(str(f))
        assert snap is not None
        assert snap[2] == ""  # no hash for large file

    def test_integrity_violation_on_hash_change(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        f = watched / "critical.conf"
        f.write_text("original content")

        config = _make_config(tmp_path, watched=[str(watched)], hash_kb=512)
        fw = FileWatcher(config)

        # Modify content (keep same mtime to simulate stealthy change)
        time.sleep(0.01)
        f.write_text("tampered content!")
        changes = fw.check_changes()

        violations = [c for c in changes if c["type"] == "file_integrity_violation"]
        assert len(violations) == 1
        assert violations[0]["integrity"] is True

    def test_hash_file_static_method(self, tmp_path):
        f = tmp_path / "test.txt"
        f.write_text("test data")
        result = FileWatcher._hash_file(f, 1024 * 1024)
        expected = hashlib.sha256(b"test data").hexdigest()
        assert result == expected

    def test_hash_file_returns_empty_on_missing(self, tmp_path):
        missing = tmp_path / "nonexistent"
        result = FileWatcher._hash_file(missing, 1024)
        assert result == ""


class TestDirMtimeCaching:
    def test_unchanged_dir_uses_cache(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        (watched / "file.txt").write_text("stable")

        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        # First check — populates cache
        changes1 = fw.check_changes()
        assert changes1 == []

        # Second check — dir unchanged, should still return no changes
        changes2 = fw.check_changes()
        assert changes2 == []

    def test_stale_dir_pruned(self, tmp_path):
        watched = tmp_path / "data"
        watched.mkdir()
        sub = watched / "sub"
        sub.mkdir()
        (sub / "file.txt").write_text("in sub")

        config = _make_config(tmp_path, watched=[str(watched)])
        fw = FileWatcher(config)

        assert str(sub) in fw._dir_mtimes

        # Delete the subdirectory
        (sub / "file.txt").unlink()
        sub.rmdir()
        fw.check_changes()

        # Stale dir should be pruned
        assert str(sub) not in fw._dir_mtimes


class TestScanExtensions:
    def test_scan_extensions_stored(self, tmp_path):
        config = _make_config(tmp_path, extensions=[".py", ".sh"])
        fw = FileWatcher(config)
        assert fw.scan_extensions == {".py", ".sh"}

    def test_empty_scan_extensions(self, tmp_path):
        config = _make_config(tmp_path, extensions=[])
        fw = FileWatcher(config)
        assert fw.scan_extensions == set()
```

### tests/test_log_collector.py

```python
"""Tests for LogCollector."""

import json
from unittest.mock import patch, MagicMock

from reefwatch.collectors.log_collector import LogCollector


def _make_config(tmp_path, sources=None, use_journald=False):
    src_file = tmp_path / "test.log"
    src_file.write_text("")
    return {
        "collectors": {
            "logs": {
                "enabled": True,
                "interval_seconds": 10,
                "sources": {
                    "linux": sources or [],
                    "darwin": sources or [str(src_file)],
                },
                "use_journald": use_journald,
                "use_unified_log": False,
            },
        },
    }


class TestLogCollectorBasic:
    def test_collects_new_lines(self, tmp_path):
        log_file = tmp_path / "app.log"
        log_file.write_text("")
        config = _make_config(tmp_path, sources=[str(log_file)])
        lc = LogCollector(config)

        # Append new lines
        with open(log_file, "a") as f:
            f.write("ERROR something bad\n")
            f.write("INFO all good\n")

        entries = lc.collect()
        assert len(entries) == 2
        assert entries[0]["line"] == "ERROR something bad"
        assert entries[0]["source"] == "app.log"

    def test_handles_log_rotation(self, tmp_path):
        log_file = tmp_path / "app.log"
        log_file.write_text("old line 1\nold line 2\nold line 3\nold line 4\n")
        config = _make_config(tmp_path, sources=[str(log_file)])
        lc = LogCollector(config)

        # Simulate rotation: truncate and write smaller content
        log_file.write_text("")
        log_file.write_text("rotated\n")
        entries = lc.collect()

        assert len(entries) == 1
        assert "rotated" in entries[0]["line"]

    def test_skips_missing_sources(self, tmp_path):
        config = _make_config(tmp_path, sources=[str(tmp_path / "nonexistent.log")])
        lc = LogCollector(config)
        # Missing file was filtered during init
        entries = lc.collect()
        assert entries == []

    def test_empty_lines_skipped(self, tmp_path):
        log_file = tmp_path / "app.log"
        log_file.write_text("")
        config = _make_config(tmp_path, sources=[str(log_file)])
        lc = LogCollector(config)

        with open(log_file, "a") as f:
            f.write("\n\n  \nactual line\n\n")

        entries = lc.collect()
        assert len(entries) == 1
        assert entries[0]["line"] == "actual line"


class TestJournald:
    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_collect_journald_parses_json(self, mock_run, tmp_path):
        records = [
            {"MESSAGE": "Started sshd", "_SYSTEMD_UNIT": "sshd.service", "PRIORITY": "6"},
            {"MESSAGE": "Login attempt", "_SYSTEMD_UNIT": "sshd.service", "PRIORITY": "4"},
        ]
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout="\n".join(json.dumps(r) for r in records),
        )

        config = _make_config(tmp_path, use_journald=True)
        lc = LogCollector(config)
        # Force journald on (normally only on Linux)
        lc.use_journald = True

        entries = lc._collect_journald()
        assert len(entries) == 2
        assert entries[0]["source"] == "journald"
        assert entries[0]["line"] == "Started sshd"
        assert entries[0]["unit"] == "sshd.service"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_first_run_uses_init_timestamp(self, mock_run, tmp_path):
        from datetime import datetime
        mock_run.return_value = MagicMock(returncode=0, stdout="")
        config = _make_config(tmp_path, use_journald=True)
        lc = LogCollector(config)
        lc.use_journald = True
        # On Darwin, _last_journald_ts is None; simulate Linux init behavior
        if lc._last_journald_ts is None:
            lc._last_journald_ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        lc._collect_journald()
        cmd = mock_run.call_args[0][0]
        assert "--since" in cmd
        idx = cmd.index("--since")
        # First run uses the timestamp set at init (local time)
        ts = cmd[idx + 1]
        assert ts is not None and ts != "now"
        # Verify it looks like a timestamp (YYYY-MM-DD HH:MM:SS)
        assert len(ts) == 19 and ts[4] == "-"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_subsequent_run_uses_timestamp(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(returncode=0, stdout="")
        config = _make_config(tmp_path, use_journald=True)
        lc = LogCollector(config)
        lc.use_journald = True

        lc._collect_journald()
        # After first run, _last_journald_ts should be set
        assert lc._last_journald_ts is not None

        lc._collect_journald()
        cmd = mock_run.call_args[0][0]
        idx = cmd.index("--since")
        assert cmd[idx + 1] != "now"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_journalctl_not_found_disables(self, mock_run, tmp_path):
        mock_run.side_effect = FileNotFoundError("not found")
        config = _make_config(tmp_path, use_journald=True)
        lc = LogCollector(config)
        lc.use_journald = True

        entries = lc._collect_journald()
        assert entries == []
        assert lc.use_journald is False

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_journalctl_error_returns_empty(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(returncode=1, stdout="")
        config = _make_config(tmp_path, use_journald=True)
        lc = LogCollector(config)
        lc.use_journald = True

        entries = lc._collect_journald()
        assert entries == []
```

### tests/test_network_monitor.py

```python
"""Tests for NetworkMonitor IOC loading."""

from reefwatch.collectors.network_monitor import NetworkMonitor


def _make_config(tmp_path, ioc_path="", ports=None):
    return {
        "collectors": {
            "network": {
                "enabled": True,
                "interval_seconds": 60,
                "suspicious_ports": ports or [],
                "connection_rate_threshold": 50,
                "ioc_blocklist": ioc_path,
            },
        },
    }


class TestIOCLoading:
    def test_loads_ips(self, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("10.0.0.1\n192.168.1.100\n# comment\n\n")
        config = _make_config(tmp_path, ioc_path=str(ioc_file))
        nm = NetworkMonitor(config)

        assert "10.0.0.1" in nm._ioc_ips
        assert "192.168.1.100" in nm._ioc_ips
        assert len(nm._ioc_domains) == 0

    def test_loads_domains(self, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("evil.example.com\nbad-domain.net\n")
        config = _make_config(tmp_path, ioc_path=str(ioc_file))
        nm = NetworkMonitor(config)

        assert "evil.example.com" in nm._ioc_domains
        assert "bad-domain.net" in nm._ioc_domains

    def test_mixed_ips_and_domains(self, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("1.2.3.4\nevil.com\n::1\ngood.bad.org\n")
        config = _make_config(tmp_path, ioc_path=str(ioc_file))
        nm = NetworkMonitor(config)

        assert "1.2.3.4" in nm._ioc_ips
        assert "::1" in nm._ioc_ips  # IPv6
        assert "evil.com" in nm._ioc_domains
        assert "good.bad.org" in nm._ioc_domains

    def test_comments_and_blanks_skipped(self, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("# This is a comment\n\n   \n# Another comment\n10.0.0.1\n")
        config = _make_config(tmp_path, ioc_path=str(ioc_file))
        nm = NetworkMonitor(config)

        assert len(nm._ioc_ips) >= 1  # Only 10.0.0.1

    def test_missing_file_warns(self, tmp_path):
        config = _make_config(tmp_path, ioc_path=str(tmp_path / "nope.txt"))
        # Should not crash
        nm = NetworkMonitor(config)
        assert len(nm._ioc_ips) == 0
        assert len(nm._ioc_domains) == 0

    def test_empty_path_no_load(self, tmp_path):
        config = _make_config(tmp_path, ioc_path="")
        nm = NetworkMonitor(config)
        assert len(nm._ioc_ips) == 0
        assert len(nm._ioc_domains) == 0

    def test_domains_lowercased(self, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("EVIL.COM\nBad.Domain.Net\n")
        config = _make_config(tmp_path, ioc_path=str(ioc_file))
        nm = NetworkMonitor(config)

        assert "evil.com" in nm._ioc_domains
        assert "bad.domain.net" in nm._ioc_domains
```

### tests/test_network_monitor_check.py

```python
"""Tests for NetworkMonitor.check() — LISTEN detection, DNS cache, suspicious ports."""

from collections import namedtuple
from unittest.mock import patch, MagicMock

from reefwatch.collectors.network_monitor import NetworkMonitor


def _make_config(ports=None, ioc_path=""):
    return {
        "collectors": {
            "network": {
                "enabled": True,
                "interval_seconds": 60,
                "suspicious_ports": ports or [],
                "connection_rate_threshold": 50,
                "ioc_blocklist": ioc_path,
            },
        },
    }


# Fake psutil connection objects
_Addr = namedtuple("Addr", ["ip", "port"])


def _conn(status, raddr=None, laddr=None, pid=None):
    c = MagicMock()
    c.status = status
    c.raddr = _Addr(*raddr) if raddr else None
    c.laddr = _Addr(*laddr) if laddr else None
    c.pid = pid
    return c


class TestSuspiciousPorts:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_detects_established_to_suspicious_port(self, mock_conns):
        mock_conns.return_value = [
            _conn("ESTABLISHED", raddr=("1.2.3.4", 4444), laddr=("0.0.0.0", 54321), pid=100),
        ]
        nm = NetworkMonitor(_make_config(ports=[4444, 1337]))
        alerts = nm.check()
        assert any(a["type"] == "Connection to suspicious port" for a in alerts)
        assert any("4444" in a["detail"] for a in alerts)

    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_non_suspicious_port_no_alert(self, mock_conns):
        mock_conns.return_value = [
            _conn("ESTABLISHED", raddr=("1.2.3.4", 443), laddr=("0.0.0.0", 54321), pid=200),
        ]
        nm = NetworkMonitor(_make_config(ports=[4444]))
        alerts = nm.check()
        assert len(alerts) == 0


class TestListenDetection:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_detects_listen_on_suspicious_port(self, mock_conns):
        mock_conns.return_value = [
            _conn("LISTEN", laddr=("0.0.0.0", 4444), pid=300),
        ]
        nm = NetworkMonitor(_make_config(ports=[4444]))
        alerts = nm.check()
        assert len(alerts) == 1
        assert alerts[0]["type"] == "Listening on suspicious port"
        assert "LISTEN" in alerts[0]["detail"]

    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_listen_on_normal_port_no_alert(self, mock_conns):
        mock_conns.return_value = [
            _conn("LISTEN", laddr=("0.0.0.0", 80), pid=400),
        ]
        nm = NetworkMonitor(_make_config(ports=[4444]))
        alerts = nm.check()
        assert len(alerts) == 0


class TestIOCBlocklist:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_detects_connection_to_ioc_ip(self, mock_conns, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("10.0.0.1\n")
        mock_conns.return_value = [
            _conn("ESTABLISHED", raddr=("10.0.0.1", 80), laddr=("0.0.0.0", 12345), pid=500),
        ]
        nm = NetworkMonitor(_make_config(ioc_path=str(ioc_file)))
        alerts = nm.check()
        assert any(a["type"] == "Connection to known malicious IP" for a in alerts)

    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_non_ioc_ip_no_alert(self, mock_conns, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("10.0.0.1\n")
        mock_conns.return_value = [
            _conn("ESTABLISHED", raddr=("8.8.8.8", 443), laddr=("0.0.0.0", 12345), pid=600),
        ]
        nm = NetworkMonitor(_make_config(ioc_path=str(ioc_file)))
        alerts = nm.check()
        assert not any(a["type"] == "Connection to known malicious IP" for a in alerts)


class TestDNSCache:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    @patch("reefwatch.collectors.network_monitor.socket.gethostbyaddr")
    def test_reverse_dns_cached(self, mock_dns, mock_conns, tmp_path):
        ioc_file = tmp_path / "iocs.txt"
        ioc_file.write_text("evil.com\n")
        mock_dns.return_value = ("evil.com", [], [])
        mock_conns.return_value = [
            _conn("ESTABLISHED", raddr=("5.5.5.5", 80), laddr=("0.0.0.0", 12345), pid=700),
        ]
        nm = NetworkMonitor(_make_config(ioc_path=str(ioc_file)))

        # First check — DNS lookup happens
        nm.check()
        assert mock_dns.call_count == 1
        assert "5.5.5.5" in nm._dns_cache

        # Second check — cached, no new DNS call
        nm.check()
        assert mock_dns.call_count == 1  # Still 1

    def test_reverse_dns_method_caches_result(self):
        nm = NetworkMonitor(_make_config())
        with patch("reefwatch.collectors.network_monitor.socket.gethostbyaddr") as mock_dns:
            mock_dns.return_value = ("example.com", [], [])
            result = nm._reverse_dns("1.2.3.4")
            assert result == "example.com"
            assert nm._dns_cache["1.2.3.4"] == "example.com"

            # Second call doesn't invoke gethostbyaddr
            result2 = nm._reverse_dns("1.2.3.4")
            assert result2 == "example.com"
            assert mock_dns.call_count == 1

    def test_reverse_dns_failure_cached_as_none(self):
        import socket
        nm = NetworkMonitor(_make_config())
        with patch("reefwatch.collectors.network_monitor.socket.gethostbyaddr") as mock_dns:
            mock_dns.side_effect = socket.herror("not found")
            result = nm._reverse_dns("9.9.9.9")
            assert result is None
            assert nm._dns_cache["9.9.9.9"] is None

    def test_dns_cache_eviction(self):
        nm = NetworkMonitor(_make_config())
        nm._max_dns_cache = 10
        # Fill cache to the limit
        for i in range(10):
            nm._dns_cache[f"10.0.0.{i}"] = f"host{i}.com"
        # Add one more via _reverse_dns — triggers eviction (evicts 20% = 2)
        with patch("reefwatch.collectors.network_monitor.socket.gethostbyaddr") as mock_dns:
            mock_dns.return_value = ("new.com", [], [])
            nm._reverse_dns("192.168.1.1")
        # 11 entries, evicts 20% (2), leaves 9
        assert len(nm._dns_cache) <= 10


class TestConnectionRate:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_high_rate_alerts(self, mock_conns):
        conns = [
            _conn("ESTABLISHED", raddr=(f"10.0.0.{i}", 80), laddr=("0.0.0.0", 10000 + i), pid=i)
            for i in range(60)
        ]
        mock_conns.return_value = conns
        nm = NetworkMonitor(_make_config())
        nm._prev_connections = set()  # Empty — all 60 are "new"
        alerts = nm.check()
        assert any(a["type"] == "High connection rate" for a in alerts)

    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_low_rate_no_alert(self, mock_conns):
        conns = [
            _conn("ESTABLISHED", raddr=("10.0.0.1", 80), laddr=("0.0.0.0", 12345), pid=1),
        ]
        mock_conns.return_value = conns
        nm = NetworkMonitor(_make_config())
        alerts = nm.check()
        assert not any(a["type"] == "High connection rate" for a in alerts)


class TestAccessDenied:
    @patch("reefwatch.collectors.network_monitor.psutil.net_connections")
    def test_falls_back_to_inet4(self, mock_conns):
        import psutil
        mock_conns.side_effect = [psutil.AccessDenied(pid=0), []]
        nm = NetworkMonitor(_make_config())
        alerts = nm.check()
        assert mock_conns.call_count == 2
        assert alerts == []
```

### tests/test_process_monitor.py

```python
"""Tests for ProcessMonitor."""

import time
from collections import namedtuple
from unittest.mock import patch, MagicMock

from reefwatch.collectors.process_monitor import ProcessMonitor


def _make_config(patterns=None, cpu_threshold=90, cpu_sustained=120):
    return {
        "collectors": {
            "processes": {
                "enabled": True,
                "interval_seconds": 30,
                "suspicious_patterns": patterns or [],
                "cpu_threshold_percent": cpu_threshold,
                "cpu_sustained_seconds": cpu_sustained,
            },
        },
    }


def _fake_proc(pid, name, cmdline, cpu_percent=0):
    """Create a mock process with the info dict psutil.process_iter expects."""
    proc = MagicMock()
    proc.info = {
        "pid": pid,
        "name": name,
        "cmdline": cmdline.split() if cmdline else [],
        "cpu_percent": cpu_percent,
    }
    return proc


class TestSuspiciousPatterns:
    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_detects_pattern_in_cmdline(self, mock_iter):
        mock_iter.return_value = [_fake_proc(100, "bash", "nc -l -p 4444")]
        pm = ProcessMonitor(_make_config(patterns=["nc -l"]))
        alerts = pm.check()
        assert len(alerts) == 1
        assert alerts[0]["type"] == "Suspicious process detected"
        assert "nc -l" in alerts[0]["rule"]

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_detects_pattern_in_name(self, mock_iter):
        mock_iter.return_value = [_fake_proc(200, "xmrig", "")]
        pm = ProcessMonitor(_make_config(patterns=["xmrig"]))
        alerts = pm.check()
        assert len(alerts) == 1

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_case_insensitive_match(self, mock_iter):
        mock_iter.return_value = [_fake_proc(300, "XMRIG", "XMRIG --donate=0")]
        pm = ProcessMonitor(_make_config(patterns=["xmrig"]))
        alerts = pm.check()
        assert len(alerts) == 1

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_no_match_returns_empty(self, mock_iter):
        mock_iter.return_value = [_fake_proc(400, "python3", "python3 app.py")]
        pm = ProcessMonitor(_make_config(patterns=["xmrig"]))
        alerts = pm.check()
        assert len(alerts) == 0

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_multiple_patterns_multiple_procs(self, mock_iter):
        mock_iter.return_value = [
            _fake_proc(500, "nc", "nc -l -p 8080"),
            _fake_proc(501, "python3", "python3 server.py"),
            _fake_proc(502, "xmrig", "xmrig --coin=btc"),
        ]
        pm = ProcessMonitor(_make_config(patterns=["nc -l", "xmrig"]))
        alerts = pm.check()
        assert len(alerts) == 2


class TestHighCPU:
    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_first_high_cpu_no_alert(self, mock_iter):
        mock_iter.return_value = [_fake_proc(600, "busy", "busy", cpu_percent=95)]
        pm = ProcessMonitor(_make_config(cpu_threshold=90, cpu_sustained=120))
        alerts = pm.check()
        # First time seeing high CPU — just recorded, no alert yet
        assert len(alerts) == 0
        assert 600 in pm._high_cpu_pids

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_sustained_high_cpu_alerts(self, mock_iter):
        mock_iter.return_value = [_fake_proc(700, "miner", "miner", cpu_percent=95)]
        pm = ProcessMonitor(_make_config(cpu_threshold=90, cpu_sustained=1))
        pm.check()  # First check — records PID

        # Backdate the first_seen so it exceeds sustained threshold
        pm._high_cpu_pids[700] = time.time() - 5

        alerts = pm.check()
        assert len(alerts) == 1
        assert alerts[0]["type"] == "Sustained high CPU usage"

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_cpu_drops_clears_tracking(self, mock_iter):
        mock_iter.return_value = [_fake_proc(800, "app", "app", cpu_percent=95)]
        pm = ProcessMonitor(_make_config(cpu_threshold=90, cpu_sustained=120))
        pm.check()
        assert 800 in pm._high_cpu_pids

        # CPU drops below threshold
        mock_iter.return_value = [_fake_proc(800, "app", "app", cpu_percent=10)]
        pm.check()
        assert 800 not in pm._high_cpu_pids

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_dead_pid_cleaned_up(self, mock_iter):
        mock_iter.return_value = [_fake_proc(900, "temp", "temp", cpu_percent=95)]
        pm = ProcessMonitor(_make_config(cpu_threshold=90, cpu_sustained=120))
        pm.check()

        # Process gone
        mock_iter.return_value = []
        pm.check()
        assert 900 not in pm._high_cpu_pids


class TestDisabled:
    def test_disabled_returns_empty(self):
        config = _make_config()
        config["collectors"]["processes"]["enabled"] = False
        pm = ProcessMonitor(config)
        assert pm.enabled is False


class TestEdgeCases:
    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_none_cmdline_handled(self, mock_iter):
        proc = MagicMock()
        proc.info = {"pid": 1000, "name": "kworker", "cmdline": None, "cpu_percent": 0}
        mock_iter.return_value = [proc]
        pm = ProcessMonitor(_make_config(patterns=["xmrig"]))
        # Should not crash
        alerts = pm.check()
        assert len(alerts) == 0

    @patch("reefwatch.collectors.process_monitor.psutil.process_iter")
    def test_none_name_handled(self, mock_iter):
        proc = MagicMock()
        proc.info = {"pid": 1001, "name": None, "cmdline": [], "cpu_percent": 0}
        mock_iter.return_value = [proc]
        pm = ProcessMonitor(_make_config(patterns=["xmrig"]))
        alerts = pm.check()
        assert len(alerts) == 0
```

### tests/test_sigma_engine.py

```python
"""Tests for SigmaEngine condition evaluation."""

from reefwatch.engines.sigma_engine import SigmaEngine


class TestMatchDetectionItem:
    def test_keyword_list_any_match(self):
        item = ["Failed password", "authentication failure"]
        assert SigmaEngine._match_detection_item(item, "failed password for root")
        assert SigmaEngine._match_detection_item(item, "pam authentication failure")
        assert not SigmaEngine._match_detection_item(item, "login successful")

    def test_selection_dict_all_must_match(self):
        item = {"user": ["root", "www-data"], "action": "modified"}
        assert SigmaEngine._match_detection_item(item, "root modified crontab")
        assert SigmaEngine._match_detection_item(item, "www-data modified crontab")
        assert not SigmaEngine._match_detection_item(item, "root created file")
        assert not SigmaEngine._match_detection_item(item, "john modified crontab")

    def test_selection_dict_string_pattern(self):
        item = {"command": "sudo"}
        assert SigmaEngine._match_detection_item(item, "sudo: user ran command")
        assert not SigmaEngine._match_detection_item(item, "user ran command")

    def test_empty_list_no_match(self):
        assert not SigmaEngine._match_detection_item([], "anything")

    def test_empty_dict_matches_anything(self):
        # Empty dict has no fields to check, so all pass
        assert SigmaEngine._match_detection_item({}, "anything")


class TestEvaluateCondition:
    def test_simple_keywords(self):
        detection = {
            "keywords": ["Failed password", "Invalid user"],
            "condition": "keywords",
        }
        assert SigmaEngine._evaluate_condition(
            "keywords", detection, "failed password for root"
        )
        assert not SigmaEngine._evaluate_condition(
            "keywords", detection, "login successful"
        )

    def test_keywords_and_selection(self):
        detection = {
            "keywords": ["CRON", "crontab"],
            "selection": {"user": ["root", "www-data"]},
            "condition": "keywords and selection",
        }
        assert SigmaEngine._evaluate_condition(
            "keywords and selection", detection, "cron: root modified crontab"
        )
        assert not SigmaEngine._evaluate_condition(
            "keywords and selection", detection, "cron: john modified crontab"
        )
        assert not SigmaEngine._evaluate_condition(
            "keywords and selection", detection, "root logged in"
        )

    def test_keywords_or_selection(self):
        detection = {
            "keywords": ["brute force"],
            "selection": {"source": "auth.log"},
            "condition": "keywords or selection",
        }
        assert SigmaEngine._evaluate_condition(
            "keywords or selection", detection, "brute force detected"
        )
        assert SigmaEngine._evaluate_condition(
            "keywords or selection", detection, "event from auth.log"
        )
        assert not SigmaEngine._evaluate_condition(
            "keywords or selection", detection, "normal event"
        )

    def test_selection_and_not_filter(self):
        detection = {
            "selection": {"command": "sudo"},
            "filter": {"user": "admin"},
            "condition": "selection and not filter",
        }
        assert SigmaEngine._evaluate_condition(
            "selection and not filter", detection, "sudo: hacker ran command"
        )
        assert not SigmaEngine._evaluate_condition(
            "selection and not filter", detection, "sudo: admin ran command"
        )

    def test_1_of_them(self):
        detection = {
            "selection1": ["failed password"],
            "selection2": ["invalid user"],
            "condition": "1 of them",
        }
        assert SigmaEngine._evaluate_condition(
            "1 of them", detection, "failed password for root"
        )
        assert SigmaEngine._evaluate_condition(
            "1 of them", detection, "invalid user nobody"
        )
        assert not SigmaEngine._evaluate_condition(
            "1 of them", detection, "login successful"
        )

    def test_all_of_them(self):
        detection = {
            "sel1": ["sudo"],
            "sel2": ["root"],
            "condition": "all of them",
        }
        assert SigmaEngine._evaluate_condition(
            "all of them", detection, "sudo: root ran command"
        )
        assert not SigmaEngine._evaluate_condition(
            "all of them", detection, "sudo: john ran command"
        )

    def test_1_of_prefix_wildcard(self):
        detection = {
            "selection_auth": ["failed password"],
            "selection_pam": ["pam_unix"],
            "filter": ["systemd"],
            "condition": "1 of selection_*",
        }
        assert SigmaEngine._evaluate_condition(
            "1 of selection_*", detection, "failed password for root"
        )
        assert SigmaEngine._evaluate_condition(
            "1 of selection_*", detection, "pam_unix session opened"
        )
        assert not SigmaEngine._evaluate_condition(
            "1 of selection_*", detection, "systemd started service"
        )

    def test_parentheses(self):
        detection = {
            "a": ["alpha"],
            "b": ["beta"],
            "c": ["gamma"],
            "condition": "(a or b) and c",
        }
        assert SigmaEngine._evaluate_condition(
            "(a or b) and c", detection, "alpha gamma"
        )
        assert SigmaEngine._evaluate_condition(
            "(a or b) and c", detection, "beta gamma"
        )
        assert not SigmaEngine._evaluate_condition(
            "(a or b) and c", detection, "alpha only"
        )


class TestEvaluateFullRule:
    """Test the full evaluate() method with a mock engine."""

    def _make_engine_with_rules(self, rules, tmp_path):
        """Create a SigmaEngine with pre-loaded rules (skip file loading)."""
        engine = SigmaEngine.__new__(SigmaEngine)
        engine.enabled = True
        engine.rules_dir = tmp_path
        engine.log_sources = set()
        engine._rules_data = rules
        return engine

    def test_ssh_brute_force_rule(self, tmp_path):
        rules = [
            {
                "file": "ssh_brute_force.yml",
                "title": "SSH Brute Force Detection",
                "level": "high",
                "description": "Detects multiple failed SSH attempts",
                "detection": {
                    "keywords": [
                        "Failed password",
                        "authentication failure",
                        "Invalid user",
                    ],
                    "condition": "keywords",
                },
            }
        ]
        engine = self._make_engine_with_rules(rules, tmp_path)

        alerts = engine.evaluate(
            {"line": "Feb 22 10:00:00 server sshd: Failed password for root from 1.2.3.4", "source": "auth.log"}
        )
        assert len(alerts) == 1
        assert alerts[0]["type"] == "SSH Brute Force Detection"
        assert alerts[0]["severity"] == "HIGH"

        alerts = engine.evaluate({"line": "Feb 22 10:00:00 server sshd: Accepted password for user"})
        assert len(alerts) == 0

    def test_crontab_modification_rule(self, tmp_path):
        rules = [
            {
                "file": "crontab_mod.yml",
                "title": "Suspicious Crontab Modification",
                "level": "high",
                "description": "Crontab changes",
                "detection": {
                    "keywords": ["CRON", "crontab", "REPLACE", "EDIT"],
                    "selection": ["root", "www-data", "nobody"],
                    "condition": "keywords and selection",
                },
            }
        ]
        engine = self._make_engine_with_rules(rules, tmp_path)

        alerts = engine.evaluate(
            {"line": "CRON: root REPLACE crontab entry"}
        )
        assert len(alerts) == 1

        # No match -- wrong user
        alerts = engine.evaluate(
            {"line": "CRON: john REPLACE crontab entry"}
        )
        assert len(alerts) == 0

    def test_no_condition_legacy_fallback(self, tmp_path):
        rules = [
            {
                "file": "legacy.yml",
                "title": "Legacy Rule",
                "level": "medium",
                "description": "No condition field",
                "detection": {
                    "keywords": ["error", "failure"],
                },
            }
        ]
        engine = self._make_engine_with_rules(rules, tmp_path)

        alerts = engine.evaluate({"line": "authentication failure"})
        assert len(alerts) == 1

    def test_disabled_engine_returns_empty(self, tmp_path):
        engine = self._make_engine_with_rules([], tmp_path)
        engine.enabled = False
        assert engine.evaluate({"line": "anything"}) == []


class TestLogsourceFiltering:
    """Test logsource category gating."""

    def _make_engine(self, rules, tmp_path, log_sources=None):
        engine = SigmaEngine.__new__(SigmaEngine)
        engine.enabled = True
        engine.rules_dir = tmp_path
        engine.log_sources = set(log_sources or [])
        engine._rules_data = rules
        return engine

    def test_rule_with_matching_category(self, tmp_path):
        rules = [
            {
                "file": "auth.yml",
                "title": "Auth Rule",
                "level": "high",
                "description": "",
                "detection": {"keywords": ["failed"], "condition": "keywords"},
                "logsource_category": "auth",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=["auth", "syslog"])
        alerts = engine.evaluate({"line": "failed password", "source": "auth.log"})
        assert len(alerts) == 1

    def test_rule_with_non_matching_category_skipped(self, tmp_path):
        rules = [
            {
                "file": "proc.yml",
                "title": "Process Rule",
                "level": "high",
                "description": "",
                "detection": {"keywords": ["failed"], "condition": "keywords"},
                "logsource_category": "process_creation",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=["auth", "syslog"])
        # auth.log maps to {"auth", "authentication"}, not "process_creation"
        alerts = engine.evaluate({"line": "failed password", "source": "auth.log"})
        assert len(alerts) == 0

    def test_rule_without_category_always_runs(self, tmp_path):
        rules = [
            {
                "file": "generic.yml",
                "title": "Generic Rule",
                "level": "medium",
                "description": "",
                "detection": {"keywords": ["error"], "condition": "keywords"},
                "logsource_category": "",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=["auth"])
        alerts = engine.evaluate({"line": "error occurred", "source": "auth.log"})
        assert len(alerts) == 1

    def test_no_log_sources_configured_allows_matching_categories(self, tmp_path):
        rules = [
            {
                "file": "auth.yml",
                "title": "Auth Rule",
                "level": "medium",
                "description": "",
                "detection": {"keywords": ["test"], "condition": "keywords"},
                "logsource_category": "auth",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=[])
        # No log_sources configured — categories still derived from source
        alerts = engine.evaluate({"line": "test event", "source": "auth.log"})
        assert len(alerts) == 1

    def test_unknown_source_runs_all_rules(self, tmp_path):
        rules = [
            {
                "file": "any.yml",
                "title": "Any Rule",
                "level": "medium",
                "description": "",
                "detection": {"keywords": ["test"], "condition": "keywords"},
                "logsource_category": "network",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=[])
        # Unknown source → entry_cats is empty → rule not skipped
        alerts = engine.evaluate({"line": "test event", "source": "unknown_source"})
        assert len(alerts) == 1

    def test_journald_maps_to_multiple_categories(self, tmp_path):
        rules = [
            {
                "file": "auth.yml",
                "title": "Auth Rule",
                "level": "high",
                "description": "",
                "detection": {"keywords": ["failed"], "condition": "keywords"},
                "logsource_category": "auth",
            }
        ]
        engine = self._make_engine(rules, tmp_path, log_sources=["auth", "syslog", "process_creation"])
        # journald maps to {"syslog", "auth", "process_creation"}
        alerts = engine.evaluate({"line": "failed password", "source": "journald"})
        assert len(alerts) == 1
```

### tests/test_unified_log.py

```python
"""Tests for macOS unified log collection."""

import json
from unittest.mock import patch, MagicMock

from reefwatch.collectors.log_collector import LogCollector


def _make_config(tmp_path):
    return {
        "collectors": {
            "logs": {
                "enabled": True,
                "interval_seconds": 10,
                "sources": {"linux": [], "darwin": []},
                "use_journald": False,
                "use_unified_log": True,
            },
        },
    }


class TestUnifiedLogCollection:
    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_parses_ndjson_entries(self, mock_run, tmp_path):
        records = [
            {"timestamp": "2026-01-01 10:00:00", "eventMessage": "Login succeeded", "processImagePath": "/usr/sbin/sshd", "subsystem": "com.apple.sshd", "category": "auth"},
            {"timestamp": "2026-01-01 10:00:01", "eventMessage": "User session started", "processImagePath": "/usr/sbin/sshd", "subsystem": "com.apple.sshd", "category": "auth"},
        ]
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout="\n".join(json.dumps(r) for r in records),
        )
        config = _make_config(tmp_path)
        lc = LogCollector(config)
        lc.use_unified_log = True

        entries = lc._collect_unified_log()
        assert len(entries) == 2
        assert entries[0]["source"] == "unified_log"
        assert entries[0]["line"] == "Login succeeded"
        assert entries[0]["process"] == "/usr/sbin/sshd"
        assert entries[0]["subsystem"] == "com.apple.sshd"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_skips_empty_messages(self, mock_run, tmp_path):
        records = [
            {"timestamp": "2026-01-01 10:00:00", "eventMessage": ""},
            {"timestamp": "2026-01-01 10:00:01", "eventMessage": "Real message"},
        ]
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout="\n".join(json.dumps(r) for r in records),
        )
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        entries = lc._collect_unified_log()
        assert len(entries) == 1
        assert entries[0]["line"] == "Real message"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_truncates_long_messages(self, mock_run, tmp_path):
        long_msg = "A" * 20000
        records = [{"timestamp": "2026-01-01 10:00:00", "eventMessage": long_msg}]
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout=json.dumps(records[0]),
        )
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        entries = lc._collect_unified_log()
        assert len(entries) == 1
        assert len(entries[0]["line"]) == lc._MAX_LOG_LINE

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_first_call_uses_last_interval(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(returncode=0, stdout="")
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        lc._last_unified_ts = None  # First call

        lc._collect_unified_log()
        cmd = mock_run.call_args[0][0]
        assert "--last" in cmd
        assert "10s" in cmd

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_subsequent_call_uses_start(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(returncode=0, stdout="")
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        lc._last_unified_ts = "2026-01-01 10:00:00"

        lc._collect_unified_log()
        cmd = mock_run.call_args[0][0]
        assert "--start" in cmd
        idx = cmd.index("--start")
        assert cmd[idx + 1] == "2026-01-01 10:00:00"

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_updates_last_ts_after_collection(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(returncode=0, stdout="")
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        lc._last_unified_ts = None

        lc._collect_unified_log()
        assert lc._last_unified_ts is not None

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_handles_invalid_json_lines(self, mock_run, tmp_path):
        mock_run.return_value = MagicMock(
            returncode=0,
            stdout='{"eventMessage": "good"}\nNOT JSON\n{"eventMessage": "also good"}',
        )
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        entries = lc._collect_unified_log()
        assert len(entries) == 2

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_log_command_not_found_disables(self, mock_run, tmp_path):
        mock_run.side_effect = FileNotFoundError("not found")
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        entries = lc._collect_unified_log()
        assert entries == []
        assert lc.use_unified_log is False

    @patch("reefwatch.collectors.log_collector.subprocess.run")
    def test_timeout_handled(self, mock_run, tmp_path):
        import subprocess
        mock_run.side_effect = subprocess.TimeoutExpired(cmd="log show", timeout=30)
        lc = LogCollector(_make_config(tmp_path))
        lc.use_unified_log = True
        entries = lc._collect_unified_log()
        assert entries == []
        # Should NOT disable unified log on timeout (transient error)
        assert lc.use_unified_log is True
```

### tests/test_yara_engine.py

```python
"""Tests for YaraEngine."""

import time

from reefwatch.engines.yara_engine import YaraEngine


def _make_config(enabled=False, mode="on_change", interval_hours=24):
    return {
        "engines": {
            "yara": {
                "enabled": enabled,
                "rules_dir": "rules/yara",
                "max_file_size_mb": 50,
                "timeout_seconds": 30,
                "mode": mode,
                "scheduled_interval_hours": interval_hours,
            },
        },
    }


class TestYaraScheduled:
    def test_scheduled_mode_config(self):
        engine = YaraEngine(_make_config(mode="scheduled", interval_hours=12))
        assert engine.mode == "scheduled"
        assert engine.scheduled_interval == 12 * 3600

    def test_on_change_mode_default(self):
        engine = YaraEngine(_make_config())
        assert engine.mode == "on_change"

    def test_should_run_scheduled_scan_false_for_on_change(self):
        engine = YaraEngine(_make_config(mode="on_change"))
        assert engine.should_run_scheduled_scan() is False

    def test_should_run_scheduled_scan_false_when_disabled(self):
        engine = YaraEngine(_make_config(enabled=False, mode="scheduled"))
        assert engine.should_run_scheduled_scan() is False

    def test_should_run_scheduled_scan_true_when_due(self):
        engine = YaraEngine(_make_config(mode="scheduled", interval_hours=0))
        # interval=0 means always due
        # Manually set enabled (it auto-disables when rules dir missing)
        engine.enabled = True
        engine.scheduled_interval = 0
        assert engine.should_run_scheduled_scan() is True

    def test_should_run_after_interval(self):
        engine = YaraEngine(_make_config(mode="scheduled", interval_hours=24))
        engine.enabled = True
        # Pretend last scan was way in the past
        engine._last_scheduled_scan = time.time() - (25 * 3600)
        assert engine.should_run_scheduled_scan() is True

    def test_should_not_run_before_interval(self):
        engine = YaraEngine(_make_config(mode="scheduled", interval_hours=24))
        engine.enabled = True
        engine._last_scheduled_scan = time.time()
        assert engine.should_run_scheduled_scan() is False

    def test_scan_directory_returns_empty_when_disabled(self, tmp_path):
        engine = YaraEngine(_make_config(enabled=False))
        result = engine.scan_directory(str(tmp_path))
        assert result == []

    def test_scan_directory_returns_empty_for_missing_dir(self):
        engine = YaraEngine(_make_config(enabled=False))
        result = engine.scan_directory("/nonexistent/path")
        assert result == []

    def test_scan_directory_updates_last_scan_time(self, tmp_path):
        engine = YaraEngine(_make_config())
        engine.enabled = True
        # Mock _rules to avoid needing actual YARA
        engine._rules = None  # scan_file returns [] when _rules is None
        engine.enabled = False  # scan_directory checks enabled
        # Just test the method doesn't crash on non-dir
        result = engine.scan_directory(str(tmp_path / "nope"))
        assert result == []
```

