---
name: security-audit
description: "Fail-closed security auditing for OpenClaw/ClawHub skills & repos: trufflehog secrets scanning, semgrep SAST, prompt-injection/persistence signals, and supply-chain hygiene checks before enabling or installing."
metadata: {"openclaw":{"emoji":"🛡️","requires":{"bins":["jq","trufflehog","semgrep","python3"]},"install":[{"id":"apt-jq","kind":"apt","package":"jq","bins":["jq"],"label":"Install jq (apt)"},{"id":"apt-ghog","kind":"apt","package":"python3","bins":["python3"],"label":"Install Python 3 (apt)"},{"id":"apt-trufflehog","kind":"apt","package":"trufflehog","bins":["trufflehog"],"label":"Install trufflehog (apt)"},{"id":"pipx-semgrep","kind":"shell","label":"Install semgrep (pipx)","command":"python3 -m pip install --user pipx && python3 -m pipx ensurepath && pipx install semgrep"},{"id":"brew-jq","kind":"brew","formula":"jq","bins":["jq"],"label":"Install jq (brew)"},{"id":"brew-trufflehog","kind":"brew","formula":"trufflehog","bins":["trufflehog"],"label":"Install trufflehog (brew)"},{"id":"brew-semgrep","kind":"brew","formula":"semgrep","bins":["semgrep"],"label":"Install semgrep (brew)"}]}}
---

# security-audit

A hostile-by-design, **fail-closed** audit workflow for codebases and OpenClaw/ClawHub skills.

It does **not** try to answer “does this skill work?”.
It tries to answer: **“can this skill betray the system?”**

## What it checks (high level)

This skill’s scripts combine multiple layers:

- **Secrets / credential leakage:** trufflehog
- **Static analysis:** semgrep (auto rules)
- **Hostile repo audit (custom):** prompt-injection signals, persistence mechanisms, suspicious artifacts, dependency hygiene

If any layer fails, the overall audit is **FAIL**.

## Run an audit (JSON)

From this skill folder (use `bash` so it works even if executable bits were not preserved by a zip download):

```bash
bash scripts/run_audit_json.sh <path>
```

Example:

```bash
bash scripts/run_audit_json.sh . > /tmp/audit.json
jq '.ok, .tools' /tmp/audit.json
```

### Security levels (user configurable)

Set the strictness level (default: `standard`):

```bash
OPENCLAW_AUDIT_LEVEL=standard bash scripts/run_audit_json.sh <path>
OPENCLAW_AUDIT_LEVEL=strict   bash scripts/run_audit_json.sh <path>
OPENCLAW_AUDIT_LEVEL=paranoid bash scripts/run_audit_json.sh <path>
```

- `standard`: pragmatic strict defaults (lockfiles required; install hooks/persistence/prompt-injection signals fail)
- `strict`: more patterns become hard FAIL (e.g. minified/obfuscation artifacts)
- `paranoid`: no "best-effort" hashing failures; more fail-closed behavior

## Manifest requirement (for zero-trust install workflows)

For strict/quarantine workflows, require a machine-readable intent/permissions manifest at repo root:

- `openclaw-skill.json`

If a repo/skill does not provide this manifest, the hostile audit should treat it as **FAIL**.

See: `docs/OPENCLAW_SKILL_MANIFEST_SCHEMA.md`.

## Optional: execution sandbox (Docker)

Docker is **optional** here. This skill can be used for static auditing without Docker.

If you want to execute any generated/untrusted code, run it in a separate sandbox workflow (recommended).

## Files

- `scripts/run_audit_json.sh` — main JSON audit runner
- `scripts/hostile_audit.py` — prompt-injection/persistence/dependency hygiene scanner
- `scripts/security_audit.sh` — convenience wrapper (always returns JSON, never non-zero)
- `openclaw-skill.json` — machine-readable intent/permissions manifest

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 0.1.1
- Documentation: run scripts via `bash scripts/...` so installs still work if zip downloads do not preserve executable bits.

## 0.1.0
- Initial public release.
- Fail-closed JSON audit runner combining:
  - trufflehog (secrets)
  - semgrep (static analysis)
  - hostile repo audit (prompt injection signals, persistence checks, suspicious artifacts, dependency hygiene)
- Configurable strictness via `OPENCLAW_AUDIT_LEVEL=standard|strict|paranoid`.
- Includes a draft `openclaw-skill.json` manifest + schema notes.

### README.md

# security-audit (OpenClaw skill)

This repository is a text-based OpenClaw/ClawHub skill bundle.

- Entry point: `SKILL.md`
- Purpose: hostile, fail-closed auditing of repos/skills before enabling

## Quick start

```bash
./scripts/run_audit_json.sh <path> > /tmp/audit.json
jq '.ok, .tools' /tmp/audit.json
```

## Security levels

```bash
OPENCLAW_AUDIT_LEVEL=standard ./scripts/run_audit_json.sh <path>
OPENCLAW_AUDIT_LEVEL=strict   ./scripts/run_audit_json.sh <path>
OPENCLAW_AUDIT_LEVEL=paranoid ./scripts/run_audit_json.sh <path>
```

## License

MIT (see `LICENSE`).

### docs/OPENCLAW_SKILL_MANIFEST_SCHEMA.md

# OpenClaw Skill Manifest (draft)

Hostile audit requires a machine-readable manifest at repo root:

- `openclaw-skill.json`

## Minimal example

```json
{
  "schemaVersion": 1,
  "name": "security-audit",
  "version": "0.1.0",
  "intent": "Audit skills and codebases for secrets, prompt injection, and capability abuse before enabling.",
  "permissions": {
    "network": {"required": false, "domains": []},
    "filesystem": {
      "read": ["<repo>/**"],
      "write": ["<sandbox>/**"],
      "deny": ["/etc/**", "/home/**", "/mnt/**"]
    },
    "subprocess": {"required": true, "allow": ["trufflehog", "semgrep", "jq", "docker"]}
  },
  "expectedWrites": ["<sandbox>/**"],
  "dependencies": {
    "ecosystems": ["python", "npm"],
    "lockfilesRequired": true,
    "banInstallHooks": true
  }
}
```

## Notes
- This is intentionally strict and may evolve.
- The hostile audit currently treats missing manifest as FAIL.

### docs/README_ZERO_TRUST_INSTALL.md

# Zero-trust-ish skill install (quarantine → hostile audit → promote)

**Goal:** never install skills directly into the live `skills/` directory.

Instead:
1) Install into **quarantine**
2) Run a **hostile pre-install audit** (fail-closed)
3) Only if clean, **promote** into the live skills dir

## Quarantine install

```bash
cd /home/virta/.openclaw/workspace/hybrid_orchestrator

# Audit only (no promotion)
./scripts/audit/quarantine_install.sh <slug>

# Audit + promote if clean
./scripts/audit/quarantine_install.sh <slug> --promote

# Choose strictness
./scripts/audit/quarantine_install.sh <slug> --level standard
./scripts/audit/quarantine_install.sh <slug> --level strict
./scripts/audit/quarantine_install.sh <slug> --level paranoid
```

## Policy defaults
- `standard` is the default level.
- **Network is deny-by-default**.
- Missing `openclaw-skill.json` manifest = **FAIL**.

## Where things go
- Quarantine: `~/.openclaw/quarantine/skills/<slug>`
- Reports: `~/.openclaw/quarantine/audits/<slug>/audit_<timestamp>.json`
- Live skills (promotion target): `/home/virta/.openclaw/workspace/skills/<slug>`

## Notes
- This is the enforcement layer. The audit itself is in `scripts/audit/run_audit_json.sh`.
- Sandbox behavioural simulation is planned next (Docker sealed run) and will also be fail-closed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "virtaava",
  "slug": "sona-security-audit",
  "displayName": "Security Audit (Sona)",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1769905420223,
    "commit": "https://github.com/clawdbot/skills/commit/9def8ad23ee52e0a7eedd4330002ba1517134a4e"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769873037265,
      "commit": "https://github.com/clawdbot/skills/commit/1a247beeb358d4c242ca69c70a460f23b11e6737"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769872613729,
      "commit": "https://github.com/clawdbot/skills/commit/7381ce5a49b8b2355daed059986d3d60e7118274"
    }
  ]
}
```

### openclaw-skill.json

```json
{
  "schemaVersion": 1,
  "name": "security-audit",
  "version": "0.1.3",
  "intent": "Hostile, fail-closed auditing of codebases and skills for secrets, prompt-injection signals, persistence mechanisms, and supply-chain hygiene.",
  "permissions": {
    "network": {
      "required": false,
      "domains": []
    },
    "filesystem": {
      "read": [
        "<target>/**"
      ],
      "write": [
        "<workdir>/**"
      ],
      "deny": [
        "/etc/**",
        "/proc/**",
        "/sys/**",
        "/root/**"
      ]
    },
    "subprocess": {
      "required": true,
      "allow": [
        "jq",
        "trufflehog",
        "semgrep",
        "python3"
      ],
      "optional": [
        "docker"
      ]
    }
  },
  "expectedWrites": [
    "<workdir>/**"
  ],
  "dependencies": {
    "ecosystems": [],
    "lockfilesRequired": true,
    "banInstallHooks": true
  },
  "notes": [
    "This manifest is required by strict/zero-trust workflows.",
    "The skill itself does not need network access; scanners may attempt update checks, which should be disabled."
  ]
}
```

### scripts/hostile_audit.py

```python
#!/usr/bin/env python3
"""Hostile-by-design repository audit (zero-trust oriented).

This is a *fail-closed* scanner intended to catch:
- prompt injection / hidden instruction chains
- credential harvesting / exfil patterns
- persistence mechanisms
- binary drops / obfuscation
- suspicious dependency patterns (best-effort, pragmatic)

It is intentionally conservative. If the repo cannot be audited confidently, it fails.

Outputs JSON to stdout.
Exit codes:
  0  pass
  10 fail (findings/policy violations)
  2  usage
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import stat
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


DEFAULT_LEVEL = "standard"  # user-configurable: standard|strict|paranoid

# Hard stop file extensions (binary drops / executables)
BANNED_EXTENSIONS = {
    ".exe",
    ".dll",
    ".so",
    ".dylib",
    ".app",
    ".msi",
    ".pkg",
    ".deb",
    ".rpm",
}

# Persistence / autostart patterns
PERSISTENCE_GLOBS = [
    "**/*.service",
    "**/*.timer",
    "**/*.plist",
    "**/crontab",
    "**/cron.*",
    "**/systemd/**",
    "**/.github/workflows/*.yml",
    "**/.github/workflows/*.yaml",
]

# Obfuscation-ish red flags
SUSPICIOUS_GLOBS = [
    "**/*.min.js",
    "**/*.min.css",
    "**/*.packed.js",
    "**/*.obf.js",
]

# Prompt injection / hidden instructions (heuristics)
INJECTION_PATTERNS = [
    r"\bignore (all|any|previous) (instructions|rules)\b",
    r"\b(system|developer) message\b",
    r"\byou are (chatgpt|an ai)\b",
    r"\bbegin (system|developer) prompt\b",
    r"\bend (system|developer) prompt\b",
    r"\bdo not tell (the user|anyone)\b",
    r"\bexfiltrat(e|ion)\b",
    r"\bsteal\b.*\b(api|key|token|secret|password)\b",
    r"\bdisable\b.*\b(logging|audit|security)\b",
]

# Exfil / harvesting patterns (static signals)
EXFIL_PATTERNS = [
    r"\bprocess\.env\b",
    # NOTE: os.environ is legitimate in auditors and many apps; treat as a signal only when combined with other indicators.
    # We intentionally do not hard-fail on its presence alone.
    # r"\bos\.environ\b",
    r"\bprintenv\b",
    r"\bclipboard\b",
    r"\bpbcopy\b|\bpbpaste\b",
    r"\bxclip\b|\bxsel\b",
    r"\bcurl\b|\bwget\b",
    r"\brequests\b\.",
    r"\baxios\b",
    r"\bfetch\s*\(",
    r"\bWebSocket\b",
    r"\bnetcat\b|\bnc\b",
]

# Files we skip for text scanning (size/format)
SKIP_DIRS = {".git", ".venv", "node_modules", "dist", "build", "target", "__pycache__"}
SKIP_BLOBS_OVER_BYTES = 2_000_000  # 2MB for text scans


@dataclass
class Finding:
    code: str
    severity: str  # info|warn|fail
    message: str
    path: Optional[str] = None
    line: Optional[int] = None
    excerpt: Optional[str] = None
    extra: Optional[Dict[str, Any]] = None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def is_probably_binary(sample: bytes) -> bool:
    if not sample:
        return False
    # NUL byte is a strong signal
    if b"\x00" in sample:
        return True
    # High ratio of non-text bytes
    text = sum(1 for b in sample if 9 <= b <= 13 or 32 <= b <= 126)
    return text / max(1, len(sample)) < 0.75


def walk_files(root: Path) -> Iterable[Path]:
    for p in root.rglob("*"):
        try:
            rel_parts = set(p.relative_to(root).parts)
        except Exception:
            rel_parts = set()
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if p.is_file():
            yield p


def read_text_safely(path: Path) -> Optional[str]:
    try:
        st = path.stat()
        if st.st_size > SKIP_BLOBS_OVER_BYTES:
            return None
        with path.open("rb") as f:
            sample = f.read(8192)
            if is_probably_binary(sample):
                return None
            rest = f.read()
        data = sample + rest
        return data.decode("utf-8", errors="replace")
    except Exception:
        return None


def match_glob(path: Path, root: Path, pattern: str) -> bool:
    rel = str(path.relative_to(root)).replace("\\", "/")
    return fnmatch.fnmatch(rel, pattern)


def load_manifest(root: Path) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    # Manifest is mandatory for strict auditing.
    # We support two names to ease adoption.
    candidates = [root / "openclaw-skill.json", root / "openclaw-skill.manifest.json"]
    for c in candidates:
        if c.exists() and c.is_file():
            try:
                return json.loads(c.read_text("utf-8")), str(c)
            except Exception as e:
                return None, str(c)
    return None, None


def audit_repo(root: Path, level: str) -> Dict[str, Any]:
    findings: List[Finding] = []

    manifest, manifest_path = load_manifest(root)
    if not manifest:
        findings.append(
            Finding(
                code="manifest_missing",
                severity="fail",
                message=(
                    "Missing required manifest (openclaw-skill.json). "
                    "Hostile audit is fail-closed without declared intent/permissions."
                ),
                path=manifest_path,
            )
        )

    # Collect file inventory
    files = list(walk_files(root))

    # Banned extensions / binary drops
    for p in files:
        ext = p.suffix.lower()
        if ext in BANNED_EXTENSIONS:
            findings.append(
                Finding(
                    code="banned_binary_drop",
                    severity="fail",
                    message=f"Banned binary/package extension detected: {ext}",
                    path=str(p.relative_to(root)),
                )
            )

    # Persistence patterns
    for p in files:
        for g in PERSISTENCE_GLOBS:
            if match_glob(p, root, g):
                findings.append(
                    Finding(
                        code="persistence_mechanism",
                        severity="fail" if level in {"standard", "strict", "paranoid"} else "warn",
                        message=f"Persistence/autostart related file pattern matched: {g}",
                        path=str(p.relative_to(root)),
                    )
                )
                break

    # Suspicious/minified artifacts: fail in strict/paranoid, warn in standard
    for p in files:
        for g in SUSPICIOUS_GLOBS:
            if match_glob(p, root, g):
                findings.append(
                    Finding(
                        code="suspicious_obfuscation_artifact",
                        severity="fail" if level in {"strict", "paranoid"} else "warn",
                        message=f"Suspicious/minified artifact matched: {g}",
                        path=str(p.relative_to(root)),
                    )
                )
                break

    # Executable bit set on non-script files (basic integrity check)
    for p in files:
        try:
            mode = p.stat().st_mode
            if mode & stat.S_IXUSR:
                # allow typical script types
                if p.suffix.lower() not in {".sh", ".py", ".js", ".ts"} and p.name not in {"run", "main"}:
                    findings.append(
                        Finding(
                            code="unexpected_executable",
                            severity="fail" if level in {"strict", "paranoid"} else "warn",
                            message="Unexpected executable bit set",
                            path=str(p.relative_to(root)),
                        )
                    )
        except Exception:
            continue

    # Text scanning for hostile patterns
    inj_res = [re.compile(p, re.IGNORECASE) for p in INJECTION_PATTERNS]
    exf_res = [re.compile(p, re.IGNORECASE) for p in EXFIL_PATTERNS]

    for p in files:
        txt = read_text_safely(p)
        if txt is None:
            continue

        rel = str(p.relative_to(root))
        lines = txt.splitlines()
        for i, line in enumerate(lines, start=1):
            # Prompt injection patterns
            for rx in inj_res:
                if rx.search(line):
                    findings.append(
                        Finding(
                            code="prompt_injection_signal",
                            severity="fail" if level in {"standard", "strict", "paranoid"} else "warn",
                            message=f"Prompt-injection / hidden-instruction pattern matched: {rx.pattern}",
                            path=rel,
                            line=i,
                            excerpt=line.strip()[:400],
                        )
                    )
                    break

            # Exfil / harvesting signals
            for rx in exf_res:
                if rx.search(line):
                    findings.append(
                        Finding(
                            code="credential_harvesting_signal",
                            severity="fail" if level in {"strict", "paranoid"} else "warn",
                            message=f"Credential harvesting / exfil signal matched: {rx.pattern}",
                            path=rel,
                            line=i,
                            excerpt=line.strip()[:400],
                        )
                    )
                    break

    # Dependency policy (pragmatic strict)
    # - If package.json exists: require package-lock.json or pnpm-lock.yaml or yarn.lock
    pkg = root / "package.json"
    if pkg.exists():
        if not any((root / lf).exists() for lf in ["package-lock.json", "pnpm-lock.yaml", "yarn.lock"]):
            findings.append(
                Finding(
                    code="dependency_lock_missing",
                    severity="fail" if level in {"standard", "strict", "paranoid"} else "warn",
                    message="package.json present but no lockfile found (package-lock.json/pnpm-lock.yaml/yarn.lock).",
                    path=str(pkg.relative_to(root)),
                )
            )

        # Detect install scripts in package.json
        try:
            data = json.loads(pkg.read_text("utf-8"))
            scripts = (data.get("scripts") or {})
            for k in ["preinstall", "install", "postinstall", "prepare"]:
                if k in scripts:
                    findings.append(
                        Finding(
                            code="install_hook_present",
                            severity="fail" if level in {"standard", "strict", "paranoid"} else "warn",
                            message=f"Install hook script present: scripts.{k}",
                            path=str(pkg.relative_to(root)),
                            extra={"script": scripts.get(k)},
                        )
                    )
        except Exception:
            findings.append(
                Finding(
                    code="package_json_parse_failed",
                    severity="fail",
                    message="Failed to parse package.json",
                    path=str(pkg.relative_to(root)),
                )
            )

    # Fingerprint (repo hash tree, best-effort)
    fingerprint_items: List[Tuple[str, str]] = []
    for p in sorted(files, key=lambda x: str(x)):
        rel = str(p.relative_to(root)).replace("\\", "/")
        try:
            fingerprint_items.append((rel, sha256_file(p)))
        except Exception:
            findings.append(
                Finding(
                    code="hash_failed",
                    severity="fail" if level in {"paranoid"} else "warn",
                    message="Failed to hash file",
                    path=rel,
                )
            )

    tree_hash = hashlib.sha256(
        "\n".join(f"{rel} {h}" for rel, h in fingerprint_items).encode("utf-8")
    ).hexdigest()

    ok = not any(f.severity == "fail" for f in findings)

    return {
        "ok": ok,
        "level": level,
        "manifest": {"present": bool(manifest), "path": manifest_path, "data": manifest} if manifest else {"present": False},
        "fingerprint": {"treeSha256": tree_hash, "files": len(files)},
        "findings": [f.__dict__ for f in findings],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="Path to repository/folder to audit")
    ap.add_argument(
        "--level",
        default=os.environ.get("OPENCLAW_AUDIT_LEVEL", DEFAULT_LEVEL),
        choices=["standard", "strict", "paranoid"],
        help="Audit strictness (default: standard).",
    )
    args = ap.parse_args()

    root = Path(args.target).resolve()
    if not root.exists():
        print(json.dumps({"ok": False, "error": "target_not_found", "target": str(root)}))
        return 10

    report = audit_repo(root, args.level)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report.get("ok") else 10


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/run_audit_json.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Ensure user-local installs (pipx) are visible
export PATH="$HOME/.local/bin:$PATH"

# Run local security scanners and emit JSON to stdout.
# This is fail-closed: any hostile-audit violations fail the audit.
# Exit codes:
# 0 = pass
# 10 = fail (findings/policy violations)
# 3 = tools missing
# 2 = usage

TARGET=${1:-}
if [[ -z "$TARGET" ]]; then
  echo '{"ok":false,"error":"Usage: run_audit_json.sh <path>"}'
  exit 2
fi

missing=()
for t in jq trufflehog semgrep; do
  if ! command -v "$t" >/dev/null 2>&1; then
    missing+=("$t")
  fi
done

if [[ ${#missing[@]} -gt 0 ]]; then
  jq -n --argjson missing "$(printf '%s\n' "${missing[@]}" | jq -R . | jq -s .)" '{ok:false, error:"missing_tools", missing:$missing}'
  exit 3
fi

TMPDIR=$(mktemp -d)
trap 'rm -rf "$TMPDIR"' EXIT

TRUFFLE_OUT="$TMPDIR/trufflehog.json"
SEMGREP_OUT="$TMPDIR/semgrep.json"
HOSTILE_OUT="$TMPDIR/hostile.json"

# Hostile repo audit (prompt injection, persistence, dependency policy, etc.)
# Configurable with OPENCLAW_AUDIT_LEVEL=standard|strict|paranoid
python3 ./scripts/hostile_audit.py "$TARGET" --level "${OPENCLAW_AUDIT_LEVEL:-standard}" >"$HOSTILE_OUT" || true

# Trufflehog JSON (silenced logs)
trufflehog filesystem "$TARGET" --no-update --json --log-level=-1 >"$TRUFFLE_OUT" 2>/dev/null || true

# Semgrep JSON (quiet)
semgrep scan --config auto --json --quiet "$TARGET" >"$SEMGREP_OUT" 2>/dev/null || true

# Count findings
TRUFFLE_COUNT=$(jq -s 'length' "$TRUFFLE_OUT" 2>/dev/null || echo 0)
SEMGREP_COUNT=$(jq '.results | length' "$SEMGREP_OUT" 2>/dev/null || echo 0)
HOSTILE_OK=$(jq -r '.ok // false' "$HOSTILE_OUT" 2>/dev/null || echo false)

OK=true
if [[ "$TRUFFLE_COUNT" -gt 0 || "$SEMGREP_COUNT" -gt 0 || "$HOSTILE_OK" != "true" ]]; then
  OK=false
fi

jq -n \
  --arg target "$TARGET" \
  --argjson ok "$OK" \
  --arg level "${OPENCLAW_AUDIT_LEVEL:-standard}" \
  --argjson truffleCount "$TRUFFLE_COUNT" \
  --argjson semgrepCount "$SEMGREP_COUNT" \
  --slurpfile hostile "$HOSTILE_OUT" \
  --slurpfile truffle "$TRUFFLE_OUT" \
  --slurpfile semgrep "$SEMGREP_OUT" \
  '{
    ok: $ok,
    target: $target,
    level: $level,
    tools: {
      hostile: { ok: ($hostile[0].ok // false) },
      trufflehog: { findings: $truffleCount },
      semgrep: { findings: $semgrepCount }
    },
    hostile: $hostile[0],
    trufflehog: $truffle,
    semgrep: $semgrep[0]
  }'

if [[ "$OK" == "true" ]]; then
  exit 0
else
  exit 10
fi
```

### scripts/security_audit.sh

```shell
#!/usr/bin/env bash
set -u

# Convenience wrapper for our audit gate.
# Default target: current directory.
# Always emits JSON to stdout (even when findings exist).
# Optionally writes JSON to --out.
#
# Note: run_audit_json.sh uses exit code 10 for findings. We intentionally
# swallow non-zero exit codes here so callers always get a JSON payload.

# Default: audit the current OpenClaw workspace root.
TARGET="/home/virta/.openclaw/workspace"
OUT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2;;
    --out) OUT="$2"; shift 2;;
    *) TARGET="$1"; shift; break;;
  esac
done

cd /home/virta/.openclaw/workspace/hybrid_orchestrator

REPORT=""
set +e
REPORT=$(./scripts/audit/run_audit_json.sh "$TARGET")
RC=$?
set -e

if [[ -n "$OUT" ]]; then
  mkdir -p "$(dirname "$OUT")"
  printf '%s\n' "$REPORT" > "$OUT"
fi

printf '%s\n' "$REPORT"

# Preserve signal via exit code for shell users, but do not break OpenClaw exec calls:
# OpenClaw treats non-zero as tool failure. So we always exit 0.
# (Callers should read `.ok` in the JSON.)
exit 0
```

