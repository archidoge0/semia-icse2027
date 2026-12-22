---
name: openclaw-security
description: "Unified security suite for agent workspaces. Installs, configures, and orchestrates all 11 OpenClaw security tools in one command — integrity, secrets, permissions, network, audit trail, signing, supply chain, credentials, injection defense, compliance, and incident response."
user-invocable: true
metadata: {"openclaw":{"emoji":"🔒","requires":{"bins":["python3"]},"os":["darwin","linux","win32"]}}
---

# OpenClaw Security Suite

One skill to install, configure, and orchestrate the entire OpenClaw security stack.

## Install All Security Tools

```bash
python3 {baseDir}/scripts/security.py install --workspace /path/to/workspace
```

Installs all 11 free security skills from ClawHub.

## Unified Dashboard

```bash
python3 {baseDir}/scripts/security.py status --workspace /path/to/workspace
```

Aggregated health check across all installed security tools.

## Full Security Scan

```bash
python3 {baseDir}/scripts/security.py scan --workspace /path/to/workspace
```

Runs every scanner: integrity verification, secret detection, permission audit, network DLP, supply chain analysis, injection scanning, credential exposure, and compliance audit.

## First-Time Setup

```bash
python3 {baseDir}/scripts/security.py setup --workspace /path/to/workspace
```

Initializes all tools that need it: integrity baseline, skill signing, audit ledger, compliance policy.

## Update All Tools

```bash
python3 {baseDir}/scripts/security.py update --workspace /path/to/workspace
```

Updates all installed security skills to latest versions via ClawHub.

## List Installed Tools

```bash
python3 {baseDir}/scripts/security.py list --workspace /path/to/workspace
```

Shows which security tools are installed and their versions.

## Pro Protection Sweep

```bash
python3 {baseDir}/scripts/security.py protect --workspace /path/to/workspace
```

Runs automated countermeasures across all installed Pro tools. Requires Pro versions.

## What Gets Orchestrated

| Tool | Domain | Free | Pro |
|------|--------|------|-----|
| **warden** | Workspace integrity, injection detection | Detect | Restore, rollback, quarantine |
| **sentry** | Secret/credential scanning | Detect | Redact, quarantine |
| **arbiter** | Permission auditing | Detect | Revoke, enforce |
| **egress** | Network DLP, exfiltration detection | Detect | Block, allowlist |
| **ledger** | Hash-chained audit trail | Record | Freeze, forensics |
| **signet** | Cryptographic skill signing | Verify | Reject, restore |
| **sentinel** | Supply chain security | Scan | Quarantine, block |
| **vault** | Credential lifecycle | Audit | Fix, rotate |
| **bastion** | Prompt injection defense | Scan | Sanitize, enforce |
| **marshal** | Compliance/policy enforcement | Audit | Enforce, hooks |
| **triage** | Incident response & forensics | Investigate | Contain, remediate |

## Requirements

- Python 3.8+
- No external dependencies (stdlib only)
- Cross-platform: Windows, macOS, Linux

## [Additional Markdown]

### README.md

# OpenClaw Security Suite

One skill to rule them all. Installs, configures, and orchestrates the complete OpenClaw security stack for [OpenClaw](https://github.com/openclaw/openclaw), [Claude Code](https://docs.anthropic.com/en/docs/claude-code), and any Agent Skills-compatible tool.

**11 security tools. 1 command.**

## The Problem

Agent workspace security requires multiple layers: integrity monitoring, secret scanning, permission auditing, network DLP, supply chain analysis, credential protection, injection defense, compliance enforcement, audit trails, skill verification, and incident response.

Setting up and running 11 separate tools is tedious. This skill installs them all, initializes them, and provides a unified dashboard and scan pipeline.

## Install

```bash
# Install the orchestrator
git clone https://github.com/AtlasPA/openclaw-security.git
cp -r openclaw-security ~/.openclaw/workspace/skills/

# Install all 11 security tools
python3 scripts/security.py install

# Initialize everything
python3 scripts/security.py setup

# Check workspace health
python3 scripts/security.py status
```

## Commands

| Command | What it does |
|---------|-------------|
| `install` | Install all 11 free security skills from ClawHub |
| `setup` | Initialize tools that need it (baseline, signing, ledger, policy) |
| `status` | Unified dashboard — health check across all tools |
| `scan` | Full security scan — runs every scanner in logical order |
| `list` | Show which tools are installed (free/pro) |
| `update` | Update all installed skills to latest versions |
| `protect` | Run Pro countermeasures across all tools (requires Pro) |

All commands accept `--workspace /path` or `-w /path`. Auto-detects from `$OPENCLAW_WORKSPACE` or `~/.openclaw/workspace`.

## Scan Pipeline Order

The `scan` command runs tools in a logical security sequence:

1. **Sentinel** — Are installed skills safe? (supply chain)
2. **Signet** — Have skills been tampered? (signing verification)
3. **Warden** — Have workspace files changed? (integrity)
4. **Bastion** — Are there injection patterns? (prompt injection)
5. **Sentry** — Are secrets exposed? (credential scanning)
6. **Vault** — Are credentials properly protected? (lifecycle)
7. **Arbiter** — Do skills have excess permissions? (permission audit)
8. **Egress** — Are there exfiltration risks? (network DLP)
9. **Marshal** — Does everything meet policy? (compliance)
10. **Ledger** — Is the audit trail intact? (chain verification)
11. **Triage** — Any active incidents? (forensics)

## What Gets Installed

| Tool | Domain | Free Features |
|------|--------|---------------|
| [warden](https://github.com/AtlasPA/openclaw-warden) | Workspace integrity | Baseline checksums, injection scanning |
| [sentry](https://github.com/AtlasPA/openclaw-sentry) | Secret scanning | 25+ secret patterns, file scanning |
| [arbiter](https://github.com/AtlasPA/openclaw-arbiter) | Permission auditing | 7 permission categories, risk scoring |
| [signet](https://github.com/AtlasPA/openclaw-signet) | Skill signing | SHA-256 manifests, tamper detection |
| [ledger](https://github.com/AtlasPA/openclaw-ledger) | Audit trail | Hash-chained JSONL logs |
| [egress](https://github.com/AtlasPA/openclaw-egress) | Network DLP | URL detection, exfil pattern matching |
| [sentinel](https://github.com/AtlasPA/openclaw-sentinel) | Supply chain | Obfuscation detection, risk scoring |
| [vault](https://github.com/AtlasPA/openclaw-vault) | Credential lifecycle | Exposure auditing, permission checks |
| [bastion](https://github.com/AtlasPA/openclaw-bastion) | Injection defense | Pattern scanning, boundary analysis |
| [marshal](https://github.com/AtlasPA/openclaw-marshal) | Compliance | Policy enforcement, command restrictions |
| [triage](https://github.com/AtlasPA/openclaw-triage) | Incident response | Investigation, timeline, evidence |

## Pro Upgrade

Free tools detect threats. Pro tools respond to them.

[Become a sponsor](https://github.com/sponsors/AtlasPA) to unlock automated countermeasures: restore, quarantine, rollback, blocking, remediation, and protection sweeps across all 11 tools.

## Requirements

- Python 3.8+
- ClawHub CLI (`npm install -g clawhub`) for install/update commands
- No other external dependencies (stdlib only)
- Cross-platform: Windows, macOS, Linux

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "atlaspa",
  "slug": "openclaw-security",
  "displayName": "Openclaw Security",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770891989347,
    "commit": "https://github.com/openclaw/skills/commit/6d6d6189b055b2a50528358fdeb9ac7b00475fa4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770315461645,
      "commit": "https://github.com/openclaw/skills/commit/e21d96b3d5687f424bba0c521a03a14cb39ba05b"
    }
  ]
}
```

### scripts/security.py

```python
#!/usr/bin/env python3
"""OpenClaw Security Suite — Unified orchestrator for all 11 security skills.

Installs, configures, scans, and monitors the complete OpenClaw security stack
from a single entry point. Aggregates results into a unified dashboard.

No external dependencies. Python standard library only.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# Skill registry — maps skill name to its CLI interface
# ---------------------------------------------------------------------------

SKILLS = {
    "openclaw-warden": {
        "script": "scripts/integrity.py",
        "domain": "Workspace integrity",
        "ws_before": False,  # --workspace goes after command
        "status_cmd": ["status"],
        "scan_cmd": ["full"],
        "setup_cmd": ["baseline"],
        "protect_cmd": ["protect"],
    },
    "openclaw-sentry": {
        "script": "scripts/sentry.py",
        "domain": "Secret scanning",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["scan"],
        "setup_cmd": None,
        "protect_cmd": ["defend"],
    },
    "openclaw-arbiter": {
        "script": "scripts/arbiter.py",
        "domain": "Permission auditing",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["audit"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
    "openclaw-egress": {
        "script": "scripts/egress.py",
        "domain": "Network DLP",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["scan"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
    "openclaw-ledger": {
        "script": "scripts/ledger.py",
        "domain": "Audit trail",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["verify"],
        "setup_cmd": ["init"],
        "protect_cmd": ["protect"],
    },
    "openclaw-signet": {
        "script": "scripts/signet.py",
        "domain": "Skill signing",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["verify"],
        "setup_cmd": ["sign"],
        "protect_cmd": ["protect"],
    },
    "openclaw-sentinel": {
        "script": "scripts/sentinel.py",
        "domain": "Supply chain",
        "ws_before": True,  # subparser: --workspace before command
        "status_cmd": ["status"],
        "scan_cmd": ["scan"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
    "openclaw-vault": {
        "script": "scripts/vault.py",
        "domain": "Credential lifecycle",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["audit"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
    "openclaw-bastion": {
        "script": "scripts/bastion.py",
        "domain": "Injection defense",
        "ws_before": True,  # subparser: --workspace before command
        "status_cmd": ["status"],
        "scan_cmd": ["scan"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
    "openclaw-marshal": {
        "script": "scripts/marshal.py",
        "domain": "Compliance",
        "ws_before": False,
        "status_cmd": ["status"],
        "scan_cmd": ["audit"],
        "setup_cmd": ["policy", "--init"],
        "protect_cmd": ["protect"],
    },
    "openclaw-triage": {
        "script": "scripts/triage.py",
        "domain": "Incident response",
        "ws_before": True,  # subparser: --workspace before command
        "status_cmd": ["status"],
        "scan_cmd": ["investigate"],
        "setup_cmd": None,
        "protect_cmd": ["protect"],
    },
}

# Ordered for logical scan sequence
SCAN_ORDER = [
    "openclaw-sentinel",   # supply chain first (are skills safe?)
    "openclaw-signet",     # signing verification (have skills been tampered?)
    "openclaw-warden",     # workspace integrity (have workspace files changed?)
    "openclaw-bastion",    # injection scanning (are there injections?)
    "openclaw-sentry",     # secret scanning (are secrets exposed?)
    "openclaw-vault",      # credential lifecycle (are creds safe?)
    "openclaw-arbiter",    # permission audit (do skills have excess perms?)
    "openclaw-egress",     # network DLP (are there exfil risks?)
    "openclaw-marshal",    # compliance (does everything meet policy?)
    "openclaw-ledger",     # audit trail integrity (is the log intact?)
    "openclaw-triage",     # incident response (any active incidents?)
]

SELF_SKILL_NAME = "openclaw-security"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def resolve_workspace(ws_arg):
    if ws_arg:
        return Path(ws_arg).resolve()
    env = os.environ.get("OPENCLAW_WORKSPACE")
    if env:
        return Path(env).resolve()
    cwd = Path.cwd()
    if (cwd / "AGENTS.md").exists():
        return cwd
    default = Path.home() / ".openclaw" / "workspace"
    if default.exists():
        return default
    return cwd


def find_python():
    """Find the python3 executable. Prefer the current interpreter."""
    return sys.executable


def skills_dir(workspace):
    return workspace / "skills"


def installed_skills(workspace):
    """Return dict of installed security skill names -> their directories."""
    sd = skills_dir(workspace)
    found = {}
    if not sd.exists():
        return found
    for name in SKILLS:
        skill_dir = sd / name
        if skill_dir.is_dir() and (skill_dir / "SKILL.md").exists():
            found[name] = skill_dir
    return found


def run_skill(python, skill_dir, script_rel, args, workspace,
              ws_before=False, capture=True):
    """Run a skill's script with the given arguments.

    ws_before: if True, --workspace goes before the command args (subparser tools).
               if False, --workspace goes after the command args.
    """
    script = skill_dir / script_rel
    if not script.exists():
        return None, f"Script not found: {script}", 1

    ws_args = ["--workspace", str(workspace)]
    if ws_before:
        cmd = [python, str(script)] + ws_args + args
    else:
        cmd = [python, str(script)] + args + ws_args

    try:
        result = subprocess.run(
            cmd,
            capture_output=capture,
            text=True,
            timeout=60,
            cwd=str(workspace),
        )
        stdout = result.stdout if capture else ""
        stderr = result.stderr if capture else ""
        return stdout, stderr, result.returncode
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT (60s)", 1
    except Exception as e:
        return "", str(e), 1


def severity_label(code):
    if code == 0:
        return "OK"
    elif code == 1:
        return "REVIEW"
    else:
        return "CRITICAL"


def severity_icon(code):
    if code == 0:
        return "[OK]"
    elif code == 1:
        return "[!!]"
    else:
        return "[XX]"


def print_header(title):
    print()
    print("=" * 64)
    print(f"  OPENCLAW SECURITY SUITE — {title}")
    print("=" * 64)
    print(f"  Timestamp: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}")
    print()


def print_section(title):
    print()
    print(f"  --- {title} ---")
    print()


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_install(workspace):
    """Install all 11 free security skills from ClawHub."""
    print_header("INSTALL")

    clawhub = shutil.which("clawhub")
    if not clawhub:
        print("  ERROR: clawhub CLI not found. Install it first:")
        print("    npm install -g clawhub")
        return 1

    sd = skills_dir(workspace)
    installed = 0
    skipped = 0
    failed = 0

    for name in SCAN_ORDER:
        skill_dir = sd / name
        if skill_dir.exists() and (skill_dir / "SKILL.md").exists():
            print(f"  [SKIP] {name:<30} (already installed)")
            skipped += 1
            continue

        print(f"  [....] {name:<30} installing...", end="", flush=True)
        try:
            result = subprocess.run(
                [clawhub, "install", name, "--workdir", str(workspace)],
                capture_output=True,
                text=True,
                timeout=60,
            )
            if result.returncode == 0:
                print(f"\r  [ OK ] {name:<30} installed")
                installed += 1
            else:
                err = result.stderr.strip().split("\n")[-1] if result.stderr else "unknown error"
                print(f"\r  [FAIL] {name:<30} {err}")
                failed += 1
        except Exception as e:
            print(f"\r  [FAIL] {name:<30} {e}")
            failed += 1

    print()
    print(f"  Installed: {installed}  Skipped: {skipped}  Failed: {failed}")

    if installed > 0:
        print()
        print("  Run 'setup' next to initialize all tools:")
        print(f"    python3 security.py setup --workspace {workspace}")

    return 0 if failed == 0 else 1


def cmd_list(workspace):
    """List installed security skills."""
    print_header("INSTALLED TOOLS")

    found = installed_skills(workspace)
    if not found:
        print("  No security skills installed.")
        print()
        print("  Run 'install' to set up the full suite:")
        print(f"    python3 security.py install --workspace {workspace}")
        return 1

    installed_count = 0

    for name in SCAN_ORDER:
        info = SKILLS[name]
        if name in found:
            installed_count += 1
            print(f"  [*] {name:<30} {info['domain']}")
        else:
            print(f"  [ ] {name:<30} {info['domain']:<24} (not installed)")

    print()
    print(f"  Installed: {installed_count}/11")
    return 0


def cmd_status(workspace):
    """Unified dashboard — run status on all installed tools."""
    print_header("DASHBOARD")

    found = installed_skills(workspace)
    if not found:
        print("  No security skills installed. Run 'install' first.")
        return 1

    python = find_python()
    results = {}
    worst = 0

    for name in SCAN_ORDER:
        info = SKILLS[name]
        if name not in found:
            print(f"  [--] {info['domain']:<24} {name:<30} not installed")
            continue

        stdout, stderr, code = run_skill(
            python, found[name], info["script"],
            info["status_cmd"], workspace,
            ws_before=info["ws_before"],
        )

        # Extract the most useful status line from output
        # Some tools write to stderr, so check both
        # Skip separator/header lines (all =, -, or empty)
        status_line = ""
        output = stdout or stderr or ""
        if output:
            lines = [l.strip() for l in output.strip().split("\n") if l.strip()]
            # Filter out separator lines
            useful = [l for l in lines
                      if not all(c in "=-~" for c in l) and len(l) > 2]
            # Prefer lines with status keywords
            for kw in ["[OK]", "[CLEAN]", "[VERIFIED]", "[WARNING]",
                       "[TAMPERED]", "[CRITICAL]", "[INFO]", "STATUS:",
                       "[ACTIVE]", "[UNINITIALIZED]", "skill(s)", "finding"]:
                for l in useful:
                    if kw in l:
                        status_line = l
                        break
                if status_line:
                    break
            if not status_line and useful:
                status_line = useful[-1]

        icon = severity_icon(code)
        print(f"  {icon} {info['domain']:<24} {status_line}")

        results[name] = {"code": code, "output": stdout}
        worst = max(worst, code)

    # Summary
    ok = sum(1 for r in results.values() if r["code"] == 0)
    review = sum(1 for r in results.values() if r["code"] == 1)
    critical = sum(1 for r in results.values() if r["code"] >= 2)
    total = len(results)

    print()
    print("-" * 48)
    print(f"  HEALTH: {ok}/{total} clean", end="")
    if review:
        print(f"  |  {review} review", end="")
    if critical:
        print(f"  |  {critical} CRITICAL", end="")
    print()

    if worst == 0:
        print("  [OK] Workspace security posture: CLEAN")
    elif worst == 1:
        print("  [!!] Workspace security posture: REVIEW NEEDED")
    else:
        print("  [XX] Workspace security posture: ACTION REQUIRED")

    return worst


def cmd_scan(workspace):
    """Full security scan — runs every scanner in logical order."""
    print_header("FULL SECURITY SCAN")

    found = installed_skills(workspace)
    if not found:
        print("  No security skills installed. Run 'install' first.")
        return 1

    python = find_python()
    results = {}
    worst = 0

    for name in SCAN_ORDER:
        info = SKILLS[name]
        if name not in found:
            continue

        short = info["domain"]
        print(f"  Scanning: {short}...", flush=True)

        stdout, stderr, code = run_skill(
            python, found[name], info["script"],
            info["scan_cmd"], workspace,
            ws_before=info["ws_before"],
        )

        icon = severity_icon(code)
        print(f"  {icon} {short:<24} {severity_label(code)}")

        # Show findings summary (capped at 5 lines per tool)
        if code > 0 and stdout:
            shown = 0
            total_findings = 0
            for line in stdout.strip().split("\n"):
                line = line.strip()
                if not line:
                    continue
                if line.startswith("=") or line.startswith("-" * 10):
                    continue
                if any(kw in line.upper() for kw in [
                    "WARNING", "CRITICAL", "TAMPERED", "FOUND", "DETECTED",
                    "VIOLATION", "EXPOSED", "MODIFIED", "INJECTION", "THREAT",
                    "SECRET", "RISK", "FAIL", "UNSIGNED", "MISSING",
                ]):
                    total_findings += 1
                    if shown < 5:
                        print(f"           {line[:80]}")
                        shown += 1
            if total_findings > 5:
                print(f"           ... and {total_findings - 5} more finding(s)")

        results[name] = code
        worst = max(worst, code)
        print()

    # Aggregate report
    print("=" * 64)
    print("  SCAN SUMMARY")
    print("=" * 64)

    ok = sum(1 for c in results.values() if c == 0)
    review = sum(1 for c in results.values() if c == 1)
    critical = sum(1 for c in results.values() if c >= 2)
    total = len(results)

    print(f"  Tools run:  {total}")
    print(f"  Clean:      {ok}")
    print(f"  Review:     {review}")
    print(f"  Critical:   {critical}")
    print()

    if worst == 0:
        print("  RESULT: ALL CLEAR")
    elif worst == 1:
        print("  RESULT: REVIEW NEEDED — run individual tools for details")
    else:
        print("  RESULT: ACTION REQUIRED — critical findings detected")
        print()
        print("  Run 'protect' to apply automated countermeasures.")

    return worst


def cmd_setup(workspace):
    """Initialize all tools that need setup."""
    print_header("FIRST-TIME SETUP")

    found = installed_skills(workspace)
    if not found:
        print("  No security skills installed. Run 'install' first.")
        return 1

    python = find_python()
    setup_count = 0
    skip_count = 0
    fail_count = 0

    for name in SCAN_ORDER:
        info = SKILLS[name]
        if info["setup_cmd"] is None:
            continue

        if name not in found:
            continue

        short = info["domain"]
        cmd_label = " ".join(info["setup_cmd"])
        print(f"  [{cmd_label:<16}] {short}...", end="", flush=True)

        stdout, stderr, code = run_skill(
            python, found[name], info["script"],
            info["setup_cmd"], workspace,
            ws_before=info["ws_before"],
        )

        if code == 0:
            print(f"  OK")
            setup_count += 1
        else:
            # Some tools return non-zero if already initialized
            if "already" in (stdout + stderr).lower():
                print(f"  (already done)")
                skip_count += 1
            else:
                print(f"  FAILED")
                if stderr:
                    for line in stderr.strip().split("\n")[:3]:
                        print(f"           {line.strip()[:80]}")
                fail_count += 1

    print()
    print(f"  Initialized: {setup_count}  Skipped: {skip_count}  Failed: {fail_count}")

    if fail_count == 0:
        print()
        print("  Setup complete. Run 'status' to verify:")
        print(f"    python3 security.py status --workspace {workspace}")

    return 0 if fail_count == 0 else 1


def cmd_update(workspace):
    """Update all installed security skills via ClawHub."""
    print_header("UPDATE")

    clawhub = shutil.which("clawhub")
    if not clawhub:
        print("  ERROR: clawhub CLI not found.")
        return 1

    found = installed_skills(workspace)
    if not found:
        print("  No security skills installed.")
        return 1

    updated = 0
    for name in sorted(found.keys()):
        print(f"  Updating {name}...", end="", flush=True)
        try:
            result = subprocess.run(
                [clawhub, "update", name, "--workdir", str(workspace)],
                capture_output=True,
                text=True,
                timeout=60,
            )
            if result.returncode == 0:
                if "already" in result.stdout.lower() or "up to date" in result.stdout.lower():
                    print("  (up to date)")
                else:
                    print("  updated")
                    updated += 1
            else:
                print(f"  (skipped: {result.stderr.strip().split(chr(10))[-1][:60]})")
        except Exception as e:
            print(f"  error: {e}")

    print()
    print(f"  Updated: {updated}")
    return 0


def cmd_protect(workspace):
    """Run automated countermeasures across all installed tools."""
    print_header("PROTECT")

    found = installed_skills(workspace)
    python = find_python()

    if not found:
        print("  No security tools installed.")
        print()
        print("  Run 'install' to set up the security suite.")
        return 1

    worst = 0
    for name in SCAN_ORDER:
        if name not in found:
            continue

        info = SKILLS[name]
        if info["protect_cmd"] is None:
            continue

        short = info["domain"]
        print(f"  Protecting: {short}...", flush=True)

        stdout, stderr, code = run_skill(
            python, found[name], info["script"],
            info["protect_cmd"], workspace,
            ws_before=info["ws_before"],
        )

        icon = severity_icon(code)
        print(f"  {icon} {short:<24} {severity_label(code)}")
        worst = max(worst, code)

    print()
    if worst == 0:
        print("  [OK] All countermeasures applied successfully.")
    else:
        print("  [!!] Some countermeasures reported issues. Check individual tool output.")

    return worst


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw Security Suite — Unified orchestrator"
    )
    parser.add_argument(
        "command",
        choices=["install", "list", "status", "scan", "setup", "update", "protect"],
        help="Command to run",
    )
    parser.add_argument("--workspace", "-w", help="Workspace path")
    args = parser.parse_args()

    workspace = resolve_workspace(args.workspace)
    if not workspace.exists():
        print(f"Workspace not found: {workspace}")
        sys.exit(1)

    commands = {
        "install": cmd_install,
        "list": cmd_list,
        "status": cmd_status,
        "scan": cmd_scan,
        "setup": cmd_setup,
        "update": cmd_update,
        "protect": cmd_protect,
    }

    sys.exit(commands[args.command](workspace))


if __name__ == "__main__":
    main()
```

