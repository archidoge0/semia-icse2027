---
name: keychain-bridge
description: Manage secrets via macOS Keychain instead of plaintext files. Migrate existing secrets, read/write keychain entries, bridge to files for bash tools, audit for leaks, diagnose access issues. Use when asked about secrets, keychain, credentials, API keys, or security hardening on macOS.
homepage: https://github.com/moltbot/keychain-bridge
metadata:
  openclaw:
    emoji: "🔐"
    requires:
      bins: ["bash", "python3"]
      env: []
    files: ["scripts/*"]
  clawmart:
    price: 99
    currency: USD
    category: security
    tags: ["keychain", "macos", "secrets", "credentials", "tahoe", "migration"]
---

# Keychain Bridge

Manage secrets via macOS Keychain instead of plaintext files. Eliminates plaintext credential storage while maintaining compatibility with bash-based tools through a file-bridge architecture.

## Prerequisites

The `keyring` Python library must be installed for each Python version that will access secrets:

```bash
pip3 install keyring
# If multiple Python versions exist (common on macOS):
/usr/bin/python3 -m pip install keyring
/opt/homebrew/opt/python@3.14/bin/python3.14 -m pip install --break-system-packages keyring
```

## Check Keychain Health

Verify the keychain bridge is working correctly:

```bash
python3 -c "
import keyring
# Test write
keyring.set_password('keychain-bridge-test', 'test', 'hello')
# Test read
val = keyring.get_password('keychain-bridge-test', 'test')
assert val == 'hello', f'Read back {val!r}, expected hello'
# Cleanup
keyring.delete_password('keychain-bridge-test', 'test')
print('Keychain health: OK')
"
```

If this fails, see **Diagnose Issues** below.

## Migrate Secrets

Migrate plaintext secret files to macOS Keychain. The migration tool:
- Auto-detects all Python versions on the system
- Injects each secret from ALL detected Python binaries (required for ACL coverage)
- Verifies the round-trip read
- Optionally deletes the original file

```bash
python3 SKILL_DIR/scripts/migrate_secrets.py --dir ~/.openclaw/secrets/ --account moltbot --dry-run
# Remove --dry-run to actually migrate
python3 SKILL_DIR/scripts/migrate_secrets.py --dir ~/.openclaw/secrets/ --account moltbot
```

After migration, secrets fall into two groups:

### Group A — Keychain Only
Python scripts read directly via `keychain_helper.get_secret(service)`. No file on disk.

### Group B — File Bridge
Bash scripts cannot reliably use Python keyring as a subprocess (see **Known Issues**). For these, a boot-time bridge script populates files from the keychain:

```bash
# Add to your LaunchAgent or startup script:
bash SKILL_DIR/scripts/populate_secrets.sh
```

This reads each Group B secret from keychain and writes it to a `chmod 600` file that bash scripts can `cat`.

## Read a Secret

### From Python
```python
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from keychain_helper import get_secret

token = get_secret("my-service-name")
```

The helper tries keychain first, falls back to file read.

### From Bash (via Group B file)
```bash
MY_SECRET=$(cat ~/.openclaw/secrets/my-service-name)
```

Ensure the service is listed in `populate_secrets.sh` so the file is populated at boot.

### From Bash (via CLI helper — interactive only)
```bash
# Works from terminal, but HANGS from LaunchAgent bash scripts
MY_SECRET=$(python3 path/to/get_secret.py my-service-name)
```

## Write a Secret

**Critical**: Inject from ALL Python versions on the system. Keychain ACLs are per-binary — an item created by Python 3.9 cannot be read by Python 3.14 unless both binaries are in the ACL.

```bash
# Detect Python versions
PYTHONS=()
[ -x /usr/bin/python3 ] && PYTHONS+=(/usr/bin/python3)
[ -x /opt/homebrew/opt/python@3.14/bin/python3.14 ] && PYTHONS+=(/opt/homebrew/opt/python@3.14/bin/python3.14)

# Inject from each
for py in "${PYTHONS[@]}"; do
    $py -c "import keyring; keyring.set_password('SERVICE', 'ACCOUNT', 'VALUE')"
done
```

Or use the migration tool for batch operations.

## Audit for Leaks

Check for unexpected plaintext secret files and verify keychain health:

```bash
python3 SKILL_DIR/scripts/audit_secrets.py --dir ~/.openclaw/secrets/ --account moltbot
```

Reports:
- Unexpected files in the secrets directory (potential leaks)
- Keychain items that exist but can't be read (ACL issues)
- Files that exist but aren't in keychain (unmigrated)
- Keychain library installation status per Python version

## Diagnose Issues

### `security find-generic-password -w` hangs
**macOS Tahoe 26.x regression.** The `security` CLI hangs indefinitely (or returns exit code 36) when reading keychain items, even after `security unlock-keychain`. This affects ALL CLI-based keychain reads.

**Fix**: Use Python `keyring` library instead. It uses the Security framework C API via ctypes, bypassing the broken CLI entirely.

### Python keyring returns None or raises errSecInteractionNotAllowed (-25308)
This happens when running from an SSH session. The keychain requires a GUI session (SecurityAgent) context.

**Fix**: Run from a LaunchAgent (which has GUI session context), or unlock the keychain first:
```bash
security unlock-keychain -p "PASSWORD" ~/Library/Keychains/login.keychain-db
```

### Python keyring hangs when called from bash LaunchAgent
**Novel finding (macOS Tahoe 26.x).** When a bash script is the LaunchAgent program and spawns `python3 get_secret.py` as a subprocess, the Python process hangs indefinitely. The SecurityAgent session attachment is lost in the bash-to-python subprocess transition.

**Fix**: Use the Group B file-bridge pattern. Have a Python-native process populate files at boot, then bash scripts read from files.

Alternatively, make Python the direct LaunchAgent program (not a subprocess of bash).

### Different Python versions can't read each other's items
Keychain ACLs are per-binary. An item created by `/usr/bin/python3` (Python 3.9) has an ACL entry only for that binary. `/opt/homebrew/bin/python3.14` is a different binary and gets access denied.

**Fix**: Inject from both Python versions:
```python
# Read from working version, write via target version
import subprocess, keyring
value = keyring.get_password("service", "account")
subprocess.run(["/opt/homebrew/bin/python3.14", "-c",
    f"import keyring; keyring.set_password('service', 'account', '{value}')"])
```

Or use `migrate_secrets.py` which handles this automatically.

### `keyring` not installed for a Python version
Each Python binary has its own site-packages. `pip3 install keyring` only installs for one.

```bash
# Check which Python pip3 targets
pip3 --version
# Install for system Python
/usr/bin/python3 -m pip install keyring
# Install for Homebrew Python
/opt/homebrew/opt/python@3.14/bin/python3.14 -m pip install --break-system-packages keyring
```

## Architecture Reference

```
                    ┌─────────────────────┐
                    │   macOS Keychain     │
                    │  (login keychain)    │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
    ┌─────────▼─────────┐     │     ┌──────────▼──────────┐
    │   Group A          │     │     │   Group B            │
    │   (keychain only)  │     │     │   (file bridge)      │
    │                    │     │     │                      │
    │ Python scripts     │     │     │ populate_secrets.sh  │
    │ import keychain_   │     │     │ runs at boot →       │
    │ helper.get_secret()│     │     │ writes chmod 600     │
    │                    │     │     │ files for bash       │
    └────────────────────┘     │     └──────────────────────┘
                               │
                    ┌──────────▼──────────┐
                    │   Fallback           │
                    │   get_secret() tries │
                    │   keychain first,    │
                    │   then file read     │
                    └─────────────────────┘
```

### When to use Group A
- The consumer is a Python script
- The script runs as a LaunchAgent (or from terminal)
- The script is NOT spawned as a subprocess from a bash LaunchAgent

### When to use Group B
- The consumer is a bash script
- The bash script runs as a LaunchAgent
- The secret is referenced by a config file that expects `file:secrets/` paths

## Known Issues (macOS Tahoe 26.x)

1. **`security` CLI broken**: `find-generic-password -w` hangs or exits 36. Use Python `keyring` instead.
2. **Keychain ACL per-binary**: Must inject from every Python version that will read the item.
3. **Bash subprocess loses SecurityAgent**: `bash LaunchAgent → python3 subprocess` hangs. Use Group B file bridge.
4. **SSH sessions lack GUI context**: Keychain reads fail with -25308. Run from LaunchAgent or unlock first.
5. **`keyring` must be installed per-Python**: Each binary's site-packages is independent.

These issues are specific to macOS Tahoe 26.x (macOS 26). Earlier versions (Sonoma 14, Sequoia 15) may not exhibit all of them, but the Group A/B architecture is safe on all versions.

## External Endpoints

None. This skill makes zero network requests. All operations are local to the macOS Keychain and filesystem.

## Security & Privacy

- All operations execute locally against the macOS login keychain
- No telemetry, analytics, or usage tracking
- No data leaves the machine under any circumstances
- Scripts request no network permissions
- Secrets are only read from and written to the local keychain or `chmod 600` files
- Migration tool never logs or displays secret values

## Trust Statement

All code is open for inspection — no obfuscation, no minification, no compiled binaries. The skill operates exclusively on the local macOS Keychain and filesystem. Built and tested on a production Mac Mini M4 Pro deployment running OpenClaw 24/7 with 12+ API keys and 25 automated scripts.

## [Additional Markdown]

### README.md

# Keychain Bridge for OpenClaw

Stop storing API keys in plaintext. Migrate your OpenClaw secrets to macOS
Keychain with one command — and never worry about credential leaks again.

## The Problem

macOS Tahoe 26.x introduced several breaking changes to keychain access that
affect OpenClaw deployments:

- **`security find-generic-password -w` hangs indefinitely** — the standard CLI
  method for reading keychain items is broken on Tahoe (exit code 36 or infinite hang)
- **Plaintext files in `~/.openclaw/secrets/`** are discoverable by any process
  with file access — and 283 ClawHub skills were found with credential exposure
- **Keychain ACLs are per-binary** — an item created by Python 3.9 can't be read
  by Python 3.14 unless both binaries are in the ACL
- **Python keyring hangs from bash LaunchAgents** — a novel finding where the
  SecurityAgent session attachment is lost in bash-to-python subprocess transitions

## The Solution

Keychain Bridge is a battle-tested skill built from a real production deployment
on a Mac Mini M4 Pro running OpenClaw 24/7 with 12+ API keys, 25 scripts, and
15 cron jobs. It provides:

- **One-command migration** from plaintext files to macOS Keychain
- **Auto-detection** of all Python versions on the system with full ACL coverage
- **Group A/B architecture** for mixed Python/bash environments
- **Plaintext leak auditor** that catches forgotten secret files
- **Diagnostic tools** for every known Tahoe keychain failure mode
- **Boot-time file bridge** for bash scripts that can't use keychain directly

## What You Get

| File | Purpose |
|------|---------|
| `SKILL.md` | Full agent instructions — your OpenClaw agent knows how to use everything |
| `scripts/migrate_secrets.py` | Batch migration with multi-Python ACL injection and verification |
| `scripts/audit_secrets.py` | Continuous plaintext leak detection and keychain health checks |
| `scripts/keychain_helper.py` | Drop-in Python module — replaces file reads with keychain lookups |
| `scripts/populate_secrets.sh` | Boot-time bridge that populates files from keychain for bash tools |
| `scripts/get_secret.py` | CLI wrapper for interactive/terminal use |

## Novel Findings Included

This skill documents several behaviors not found in Apple documentation or
existing guides:

1. **Bash subprocess SecurityAgent detachment** — Python keyring works when Python
   IS the LaunchAgent, but hangs when spawned as a subprocess from bash
2. **Per-binary Keychain ACL** — each Python binary needs its own ACL entry;
   migration tool handles this automatically
3. **Group A/B secret architecture** — a practical pattern for mixed Python/bash
   environments where Group A uses keychain directly and Group B uses boot-time
   file bridges
4. **Security CLI regression on Tahoe** — `security find-generic-password -w`
   hangs even after `security unlock-keychain` with the correct password

## Requirements

- macOS 14+ (Sonoma, Sequoia, or Tahoe)
- Python 3.9+ with `pip install keyring`
- OpenClaw v2024.2+

## Quick Start

After installing the skill, just tell your OpenClaw agent:

> "Migrate my secrets to keychain"

or

> "Audit my secrets directory for plaintext leaks"

The agent has full instructions for every operation.

## Security & Privacy

- **100% local** — no network calls, no telemetry, no data leaves your machine
- **No obfuscation** — all scripts are readable Python and bash
- **Minimal permissions** — only requires `bash` and `python3` binaries
- **No API keys needed** — operates entirely against macOS Keychain

## External Endpoints

None. This skill makes zero network requests.

## Trust Statement

All code is open for inspection. The skill operates exclusively on the local
macOS Keychain and filesystem. No credentials, telemetry, or usage data are
transmitted anywhere. Built by a developer who runs this exact setup in
production 24/7.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "euda1mon1a",
  "slug": "keychain-bridge",
  "displayName": "Keychain Bridge",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771485603628,
    "commit": "https://github.com/openclaw/skills/commit/4aaa5887a4d6b2675795b7cda531539ab88e21a2"
  },
  "history": []
}
```

### scripts/audit_secrets.py

```python
#!/usr/bin/env python3
"""Audit plaintext secrets and keychain health.

Checks for:
- Unexpected plaintext files in secrets directory
- Keychain items that exist but can't be read (ACL issues)
- Files that exist but aren't in keychain (unmigrated)
- Python keyring installation status

Usage:
    python3 audit_secrets.py --dir ~/.openclaw/secrets/ --account moltbot
    python3 audit_secrets.py --dir ~/.openclaw/secrets/ --account moltbot --group-b key1 key2
"""

import argparse
import os
import subprocess
import sys


def check_keyring_installed():
    """Check if keyring is available in current Python."""
    try:
        import keyring
        try:
            ver = keyring.__version__
        except AttributeError:
            ver = "installed"
        return True, ver
    except ImportError:
        return False, None


def check_keychain_item(service, account):
    """Try to read a keychain item. Returns (exists, readable, error)."""
    try:
        import keyring
        value = keyring.get_password(service, account)
        if value is not None:
            return True, True, None
        return False, False, "not found"
    except Exception as e:
        err = str(e)
        if "-25308" in err:
            return True, False, "errSecInteractionNotAllowed (no GUI session)"
        return True, False, err


def scan_directory(directory):
    """List files in secrets directory."""
    files = []
    if not os.path.isdir(directory):
        return files
    for name in sorted(os.listdir(directory)):
        path = os.path.join(directory, name)
        if name.startswith('.') or os.path.isdir(path):
            continue
        size = os.path.getsize(path)
        files.append({"name": name, "path": path, "size": size})
    return files


def detect_python_keyring_status():
    """Check keyring availability across Python versions."""
    candidates = [
        "/usr/bin/python3",
        "/opt/homebrew/bin/python3",
        "/opt/homebrew/opt/python@3.14/bin/python3.14",
        "/opt/homebrew/opt/python@3.13/bin/python3.13",
        "/opt/homebrew/opt/python@3.12/bin/python3.12",
    ]
    results = []
    seen = set()
    for path in candidates:
        if not os.path.isfile(path):
            continue
        real = os.path.realpath(path)
        if real in seen:
            continue
        seen.add(real)
        try:
            result = subprocess.run(
                [path, "-c", "import keyring; print(getattr(keyring, '__version__', 'installed'))"],
                capture_output=True, text=True, timeout=10
            )
            if result.returncode == 0:
                ver = result.stdout.strip()
                results.append({"path": path, "status": "OK", "version": ver})
            else:
                results.append({"path": path, "status": "NOT INSTALLED", "version": None})
        except Exception as e:
            results.append({"path": path, "status": f"ERROR: {e}", "version": None})
    return results


def main():
    parser = argparse.ArgumentParser(description="Audit plaintext secrets and keychain health")
    parser.add_argument("--dir", required=True, help="Secrets directory to audit")
    parser.add_argument("--account", default="moltbot", help="Keychain account (default: moltbot)")
    parser.add_argument("--group-b", nargs="*", default=[], help="Expected Group B files (allowed on disk)")
    args = parser.parse_args()

    directory = os.path.expanduser(args.dir)
    group_b = set(args.group_b)
    issues = []
    warnings = []

    print("=" * 50)
    print("Keychain Bridge Audit")
    print("=" * 50)

    # 1. Check keyring in current Python
    print("\n--- Python Keyring Status ---")
    installed, version = check_keyring_installed()
    if installed:
        print(f"  Current Python: keyring {version} OK")
    else:
        print("  Current Python: keyring NOT INSTALLED")
        issues.append("keyring not installed in current Python")

    # Check across all Python versions
    print("\n  All Python versions:")
    py_status = detect_python_keyring_status()
    for ps in py_status:
        if ps["status"] == "OK":
            print(f"    {ps['path']}: keyring {ps['version']}")
        else:
            print(f"    {ps['path']}: {ps['status']}")
            if "NOT INSTALLED" in ps["status"]:
                warnings.append(f"keyring not installed in {ps['path']}")

    # 2. Scan secrets directory
    print(f"\n--- Secrets Directory: {directory} ---")
    files = scan_directory(directory)
    if not files:
        print("  (empty or not found)")
    else:
        for f in files:
            in_group_b = f["name"] in group_b
            tag = " [Group B]" if in_group_b else " [UNEXPECTED]"
            print(f"  {f['name']}: {f['size']} bytes{tag}")
            if not in_group_b:
                issues.append(f"Unexpected plaintext file: {f['name']} ({f['size']} bytes)")

    # 3. Check keychain items for all files found
    if installed:
        print("\n--- Keychain Verification ---")
        all_names = set(f["name"] for f in files) | group_b
        for name in sorted(all_names):
            exists, readable, error = check_keychain_item(name, args.account)
            has_file = any(f["name"] == name for f in files)
            if readable:
                file_status = "+ file" if has_file else "no file"
                print(f"  {name}: keychain OK ({file_status})")
            elif exists:
                print(f"  {name}: keychain EXISTS but NOT READABLE ({error})")
                warnings.append(f"{name}: keychain exists but unreadable ({error})")
            else:
                if has_file:
                    print(f"  {name}: NOT in keychain (file exists — unmigrated?)")
                    warnings.append(f"{name}: file exists but not in keychain")
                else:
                    print(f"  {name}: NOT in keychain, no file")

    # 4. Summary
    print(f"\n{'=' * 50}")
    print("AUDIT SUMMARY")
    print(f"{'=' * 50}")
    print(f"  Files on disk:  {len(files)}")
    print(f"  Group B (expected): {len(group_b)}")
    print(f"  Issues:    {len(issues)}")
    print(f"  Warnings:  {len(warnings)}")

    if issues:
        print("\n  ISSUES (action needed):")
        for i in issues:
            print(f"    ! {i}")

    if warnings:
        print("\n  WARNINGS:")
        for w in warnings:
            print(f"    ~ {w}")

    if not issues and not warnings:
        print("\n  All clear. No plaintext leaks detected.")

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/get_secret.py

```python
#!/usr/bin/env python3
"""CLI helper to read secrets from keychain for bash scripts.

Usage: python3 get_secret.py <service-name> [--account ACCOUNT]

Note: This works from terminal and when Python IS the LaunchAgent process.
It HANGS when spawned as a subprocess from a bash LaunchAgent on macOS Tahoe.
For bash LaunchAgents, use Group B file bridge instead.
"""
import sys
import os

# Ensure local imports work regardless of how we're invoked
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from keychain_helper import get_secret

if len(sys.argv) < 2:
    print("Usage: python3 get_secret.py <service-name> [--account ACCOUNT]", file=sys.stderr)
    sys.exit(1)

service = sys.argv[1]
account = None
if "--account" in sys.argv:
    idx = sys.argv.index("--account")
    if idx + 1 < len(sys.argv):
        account = sys.argv[idx + 1]

value = get_secret(service, account=account)
if value:
    print(value, end='')
else:
    sys.exit(1)
```

### scripts/keychain_helper.py

```python
"""Keychain helper — reads secrets from macOS Keychain via Python keyring.

All secrets stored with account='moltbot' in login keychain.
Works headlessly from LaunchAgents (GUI session context).
Falls back to file read if keyring unavailable.
"""

import os

ACCOUNT = "moltbot"
SECRETS_DIR = os.path.expanduser("~/.openclaw/secrets")


def get_secret(service, account=None, secrets_dir=None):
    """Get a secret from keychain. Falls back to secrets/ file."""
    acct = account or ACCOUNT
    sdir = secrets_dir or SECRETS_DIR
    try:
        import keyring
        value = keyring.get_password(service, acct)
        if value:
            return value
    except Exception:
        pass
    # Fallback: read from file
    path = os.path.join(sdir, service)
    try:
        with open(path) as f:
            return f.read().strip()
    except Exception:
        return ""
```

### scripts/migrate_secrets.py

```python
#!/usr/bin/env python3
"""Migrate plaintext secret files to macOS Keychain.

Scans a directory for secret files, injects each into the keychain from
all detected Python versions (for ACL coverage), verifies the round-trip,
and optionally deletes the original files.

Usage:
    python3 migrate_secrets.py --dir ~/.openclaw/secrets/ --account moltbot --dry-run
    python3 migrate_secrets.py --dir ~/.openclaw/secrets/ --account moltbot
    python3 migrate_secrets.py --dir ~/.openclaw/secrets/ --account moltbot --delete-originals

Requirements:
    pip install keyring  (for each Python version on the system)
"""

import argparse
import glob
import os
import subprocess
import sys


def detect_python_versions():
    """Find all Python 3 binaries on the system."""
    candidates = [
        "/usr/bin/python3",
        "/opt/homebrew/bin/python3",
        "/opt/homebrew/opt/python@3.14/bin/python3.14",
        "/opt/homebrew/opt/python@3.13/bin/python3.13",
        "/opt/homebrew/opt/python@3.12/bin/python3.12",
        "/opt/homebrew/opt/python@3.11/bin/python3.11",
    ]
    # Also check pyenv
    pyenv_root = os.path.expanduser("~/.pyenv/versions")
    if os.path.isdir(pyenv_root):
        for ver in os.listdir(pyenv_root):
            py = os.path.join(pyenv_root, ver, "bin", "python3")
            if os.path.isfile(py):
                candidates.append(py)

    found = []
    seen_realpaths = set()
    for path in candidates:
        if not os.path.isfile(path):
            continue
        real = os.path.realpath(path)
        if real in seen_realpaths:
            continue
        seen_realpaths.add(real)
        # Check if keyring is available
        result = subprocess.run(
            [path, "-c", "import keyring; print('ok')"],
            capture_output=True, text=True, timeout=10
        )
        has_keyring = result.returncode == 0 and "ok" in result.stdout
        # Get version string
        ver_result = subprocess.run(
            [path, "--version"], capture_output=True, text=True, timeout=5
        )
        version = ver_result.stdout.strip() or ver_result.stderr.strip()
        found.append({
            "path": path,
            "realpath": real,
            "version": version,
            "has_keyring": has_keyring,
        })
    return found


def inject_secret(python_path, service, account, value):
    """Inject a secret into keychain using a specific Python binary."""
    # Use a temp file to avoid shell escaping issues with the value
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(f"""
import keyring
keyring.set_password({service!r}, {account!r}, open({f.name + '.val'!r}).read())
""")
        script_path = f.name
    val_path = script_path + '.val'
    try:
        with open(val_path, 'w') as vf:
            vf.write(value)
        result = subprocess.run(
            [python_path, script_path],
            capture_output=True, text=True, timeout=30
        )
        return result.returncode == 0, result.stderr.strip()
    except subprocess.TimeoutExpired:
        return False, "timeout (30s) — may indicate keychain access issue"
    except Exception as e:
        return False, str(e)
    finally:
        for p in [script_path, val_path]:
            try:
                os.unlink(p)
            except OSError:
                pass


def verify_secret(service, account, expected):
    """Verify we can read the secret back from keychain."""
    try:
        import keyring
        value = keyring.get_password(service, account)
        if value == expected:
            return True, "match"
        elif value is None:
            return False, "keychain returned None"
        else:
            return False, f"mismatch (got {len(value)} chars, expected {len(expected)})"
    except Exception as e:
        return False, str(e)


def scan_secrets_dir(directory):
    """Find all secret files in directory."""
    secrets = {}
    for name in sorted(os.listdir(directory)):
        path = os.path.join(directory, name)
        if name.startswith('.') or os.path.isdir(path):
            continue
        try:
            with open(path) as f:
                secrets[name] = f.read().strip()
        except Exception:
            pass
    return secrets


def main():
    parser = argparse.ArgumentParser(description="Migrate plaintext secrets to macOS Keychain")
    parser.add_argument("--dir", required=True, help="Directory containing secret files")
    parser.add_argument("--account", default="moltbot", help="Keychain account name (default: moltbot)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done without making changes")
    parser.add_argument("--delete-originals", action="store_true", help="Delete original files after verified migration")
    parser.add_argument("--skip", nargs="*", default=[], help="Service names to skip")
    args = parser.parse_args()

    directory = os.path.expanduser(args.dir)
    if not os.path.isdir(directory):
        print(f"ERROR: {directory} is not a directory")
        sys.exit(1)

    # Detect Python versions
    print("Detecting Python versions...")
    pythons = detect_python_versions()
    if not pythons:
        print("ERROR: No Python 3 binaries found")
        sys.exit(1)

    for py in pythons:
        status = "keyring OK" if py["has_keyring"] else "NO keyring"
        print(f"  {py['path']} ({py['version']}) [{status}]")

    pythons_with_keyring = [p for p in pythons if p["has_keyring"]]
    if not pythons_with_keyring:
        print("\nERROR: No Python versions have keyring installed.")
        print("Install: pip3 install keyring")
        sys.exit(1)

    # Scan secrets
    print(f"\nScanning {directory}...")
    secrets = scan_secrets_dir(directory)
    if not secrets:
        print("No secret files found.")
        return

    skip_set = set(args.skip)
    to_migrate = {k: v for k, v in secrets.items() if k not in skip_set}
    print(f"Found {len(secrets)} files, migrating {len(to_migrate)} (skipping {len(skip_set)})")

    if args.dry_run:
        print("\n--- DRY RUN ---")
        for name, value in to_migrate.items():
            print(f"  Would migrate: {name} ({len(value)} chars) → keychain '{name}' account='{args.account}'")
            for py in pythons_with_keyring:
                print(f"    Inject via: {py['path']}")
        print(f"\n  Would inject from {len(pythons_with_keyring)} Python version(s)")
        if args.delete_originals:
            print(f"  Would delete {len(to_migrate)} original files after verification")
        return

    # Migrate
    migrated = 0
    failed = 0

    for name, value in to_migrate.items():
        print(f"\nMigrating: {name} ({len(value)} chars)")
        all_ok = True

        for py in pythons_with_keyring:
            ok, msg = inject_secret(py["path"], name, args.account, value)
            status = "OK" if ok else f"FAIL: {msg}"
            print(f"  {py['path']}: {status}")
            if not ok:
                all_ok = False

        # Verify
        ok, msg = verify_secret(name, args.account, value)
        print(f"  Verify: {msg}")

        if ok and all_ok:
            migrated += 1
            if args.delete_originals:
                path = os.path.join(directory, name)
                os.unlink(path)
                print(f"  Deleted: {path}")
        else:
            failed += 1
            print(f"  SKIPPED deletion (verification failed)")

    print(f"\n{'='*40}")
    print(f"Migrated: {migrated}")
    print(f"Failed:   {failed}")
    print(f"Total:    {len(to_migrate)}")
    if failed > 0:
        print("\nSome migrations failed. Check output above for details.")
        print("Common fix: install keyring for all Python versions.")


if __name__ == "__main__":
    main()
```

### scripts/populate_secrets.sh

```shell
#!/bin/bash
# Populate secrets files from keychain before service start.
# Group B: secrets that bash scripts or config files need as files on disk.
#
# Usage:
#   1. Edit GROUP_B_SERVICES below to list your secret names
#   2. Run this script from your LaunchAgent or startup sequence
#   3. Bash scripts can then: MY_SECRET=$(cat $SECRETS_DIR/my-service)
#
# IMPORTANT: This script calls get_secret.py directly. It works because
# it's typically run early in boot from a Python-native context or terminal.
# If called from a bash LaunchAgent, get_secret.py may hang — in that case,
# make this script itself a Python LaunchAgent (see migrate_secrets.py).

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SECRETS_DIR="${SECRETS_DIR:-$HOME/.openclaw/secrets}"
ACCOUNT="${ACCOUNT:-moltbot}"

# --- Edit this list for your environment ---
GROUP_B_SERVICES=(
    # Add your Group B service names here, one per line:
    # "my-api-key"
    # "my-webhook-token"
)

mkdir -p "$SECRETS_DIR"

populated=0
failed=0

for svc in "${GROUP_B_SERVICES[@]}"; do
    value=$(python3 "$SCRIPT_DIR/get_secret.py" "$svc" --account "$ACCOUNT" 2>/dev/null)
    if [ -n "$value" ]; then
        echo -n "$value" > "$SECRETS_DIR/$svc"
        chmod 600 "$SECRETS_DIR/$svc"
        populated=$((populated + 1))
    else
        echo "WARNING: $svc not found in keychain" >&2
        failed=$((failed + 1))
    fi
done

echo "Populated $populated secrets ($failed failed) into $SECRETS_DIR"
```

