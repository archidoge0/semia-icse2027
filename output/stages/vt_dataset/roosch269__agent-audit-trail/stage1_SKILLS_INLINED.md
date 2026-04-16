# Agent Audit Trail Skill

Tamper-evident, hash-chained audit logging for AI agents. EU AI Act compliant.

## Why

AI agents act on your behalf. From **2 August 2026**, the EU AI Act requires automatic logging, tamper-evident records, and human oversight capability for AI systems. This skill provides all three with zero dependencies.

## Quick Start

### 1. Add to your agent's workspace

```bash
cp scripts/auditlog.py /path/to/your/workspace/scripts/
chmod +x /path/to/your/workspace/scripts/auditlog.py
```

### 2. Log an action

```bash
./scripts/auditlog.py append \
  --kind "file-write" \
  --summary "Created config.yaml" \
  --target "config.yaml" \
  --domain "personal"
```

### 3. Verify integrity

```bash
./scripts/auditlog.py verify
# Output: OK (N entries verified)
```

## Compliance Mapping

| EU AI Act Article | Requirement | How This Skill Helps |
|-------------------|-------------|---------------------|
| **Art. 12** Record-Keeping | Automatic event logging | Every action logged with timestamp, actor, domain, target |
| **Art. 12** Integrity | Tamper-evident records | SHA-256 hash chaining — modification breaks the chain |
| **Art. 14** Human Oversight | Human approval linkage | `--gate` flag links actions to human approval references |
| **Art. 50** Transparency | Auditable records | Human-readable NDJSON, one-command verification |
| **Art. 12** Traceability | Chronological ordering | Monotonic `ord` tokens |

## Event Kinds

Use these standardised event types for consistent audit trails:

| Kind | When to Use |
|------|------------|
| `file-write` | Agent creates or modifies files |
| `exec` | Agent runs a command |
| `api-call` | External API interaction |
| `decision` | AI makes or recommends a decision |
| `credential-access` | Secrets or credentials accessed |
| `external-write` | Agent writes to external systems |
| `human-override` | Human overrides an AI decision |
| `disclosure` | AI identity disclosed to user |

## Full Documentation

See [README.md](README.md) for complete usage, integration examples, security model, and EU AI Act compliance guide.

## Log Format

```json
{
  "ts": "2026-02-24T07:15:00+00:00",
  "kind": "exec",
  "actor": "atlas",
  "domain": "ops",
  "plane": "action",
  "target": "pg_dump production",
  "summary": "Ran database backup",
  "gate": "approval-123",
  "ord": 42,
  "chain": {"prev": "abc...", "hash": "def...", "algo": "sha256(prev\\nline_c14n)"}
}
```

## OpenClaw Integration

Add to `HEARTBEAT.md`:

```markdown
## Audit integrity check
- Run: `./scripts/auditlog.py verify`
  - If fails: alert with line number + hash mismatch
  - If OK: silent
```

## Requirements

- Python 3.9+ (zero external dependencies)
- MIT License

---

Built with 🔐 by [Roosch](https://github.com/roosch269) and [Atlas](https://github.com/roosch269/agent-audit-trail)

## [Additional Markdown]

### README.md

# Agent Audit Trail 🔐

**Tamper-evident, hash-chained audit logging for AI agents. EU AI Act ready.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-orange.svg)](https://github.com/openclaw/openclaw)

---

## Why This Exists

AI agents act autonomously — writing files, executing commands, calling APIs, making decisions. **But how do you prove what happened?** How do you demonstrate that records weren't altered after the fact?

From **2 August 2026**, the [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) enters full applicability. If you deploy AI systems that affect EU citizens, you need:

| Requirement | EU AI Act Article | This Tool |
|-------------|------------------|-----------|
| **Automatic event logging** | Article 12 (Record-Keeping) | ✅ Every action logged with timestamp, actor, domain |
| **Tamper-evident records** | Article 12 (Integrity) | ✅ SHA-256 hash chaining — any modification breaks the chain |
| **Human oversight capability** | Article 14 (Human Oversight) | ✅ Gate references link actions to human approvals |
| **Transparency / auditability** | Article 50 (Transparency) | ✅ Human-readable NDJSON, one-command verification |
| **Chronological ordering** | Article 12 (Traceability) | ✅ Monotonic ordering tokens |

**This isn't just good practice anymore. In 163 days, it's the law.**

---

## What It Does

A simple, zero-dependency audit log with cryptographic integrity:

- **Append-only NDJSON** — Human-readable, grep-friendly, machine-parseable
- **SHA-256 hash chaining** — Each entry cryptographically links to all previous entries
- **Tamper detection** — Any modification breaks the chain from that point forward
- **One-command verification** — Instantly validate the entire audit history
- **Gate references** — Link autonomous actions to human approval events
- **Domain partitioning** — Separate audit trails by security domain
- **Zero dependencies** — Python 3.9+ stdlib only. No packages to audit.

---

## Quick Start

```bash
# Clone or copy the script
curl -O https://raw.githubusercontent.com/roosch269/agent-audit-trail/main/scripts/auditlog.py
chmod +x auditlog.py

# Log an action
./auditlog.py append --kind "file-write" --summary "Created config.yaml"

# Verify integrity
./auditlog.py verify
# Output: OK (1 entries verified)
```

---

## Usage

### Log an Action

```bash
./auditlog.py append \
  --kind "exec" \
  --summary "Ran database backup" \
  --target "pg_dump production" \
  --domain "ops" \
  --gate "approval-123" \
  --provenance '{"channel": "slack", "user": "admin"}' \
  --details '{"duration_ms": 4500}'
```

### Verify the Chain

```bash
./auditlog.py verify
# OK (42 entries verified)
```

Returns exit code 0 if valid, 1 if tampered, with details about which line failed.

### Configuration

| Environment Variable | Default | Description |
|---------------------|---------|-------------|
| `AUDIT_LOG_PATH` | `audit/agent-actions.ndjson` | Log file location |
| `AUDIT_LOG_TZ` | `UTC` | Timezone for timestamps |
| `AUDIT_LOG_ACTOR` | `agent` | Default actor name |

Or use CLI flags: `--log`, `--tz`, `--actor`

---

## Log Format

Each line is a self-contained JSON object:

```json
{
  "ts": "2026-02-24T07:15:00+00:00",
  "kind": "exec",
  "actor": "atlas",
  "domain": "ops",
  "plane": "action",
  "target": "pg_dump production",
  "summary": "Ran database backup",
  "gate": "approval-123",
  "provenance": {"channel": "slack", "user": "admin"},
  "ord": 42,
  "chain": {
    "prev": "abc123...",
    "hash": "def456...",
    "algo": "sha256(prev\\nline_c14n)"
  }
}
```

### Field Reference

| Field | Required | Description |
|-------|----------|-------------|
| `ts` | Auto | ISO-8601 timestamp with timezone offset |
| `kind` | Yes | Event type (`file-write`, `exec`, `api-call`, `credential-access`, `external-write`) |
| `actor` | Auto | Who performed the action |
| `domain` | No | Security domain for partitioning (`ops`, `personal`, `client`, etc.) |
| `plane` | Auto | Processing plane (default: `action`) |
| `target` | No | What was acted upon (file path, URL, command) |
| `summary` | Yes | Human-readable description |
| `gate` | No | Reference to human approval (for gated actions) |
| `provenance` | No | Source attribution — channel, user, message ID |
| `details` | No | Additional structured data |
| `ord` | Auto | Monotonic ordering token |
| `chain` | Auto | Hash chain: `prev` hash, current `hash`, algorithm |

---

## EU AI Act Compliance Guide

### For Deployers (Article 12 — Record-Keeping)

The EU AI Act requires automatic logging of events for AI systems. This tool provides:

1. **What was logged**: Every action includes `kind`, `summary`, `target` — answering *what happened*
2. **When it happened**: ISO-8601 timestamps with timezone — answering *when*
3. **Who authorised it**: `gate` field links to human approval — answering *who approved this*
4. **Proof of integrity**: Hash chain means the record can't be altered without detection
5. **Traceability**: Monotonic `ord` tokens provide chronological ordering

### For High-Risk Systems (Articles 12 + 14)

If your AI system is classified as **high-risk** under the EU AI Act:

```bash
# Log with full provenance for high-risk actions
./auditlog.py append \
  --kind "decision" \
  --summary "Credit scoring model output: approved" \
  --target "application-12345" \
  --domain "high-risk" \
  --gate "human-review-req-456" \
  --provenance '{"model": "credit-v2", "confidence": 0.87}' \
  --details '{"input_hash": "sha256:abc...", "output": "approved", "reviewer": "jane@company.com"}'
```

### Recommended Audit Kinds for Compliance

| Kind | When to Use | EU AI Act Relevance |
|------|------------|-------------------|
| `decision` | AI makes/recommends a decision | Art. 14 — human oversight |
| `file-write` | Agent creates or modifies files | Art. 12 — record-keeping |
| `exec` | Agent runs a command | Art. 12 — traceability |
| `api-call` | External API interaction | Art. 12 — record-keeping |
| `credential-access` | Secrets or credentials accessed | Art. 12 — security logging |
| `external-write` | Agent writes to external systems | Art. 12 + Art. 14 |
| `human-override` | Human overrides AI decision | Art. 14 — oversight evidence |
| `disclosure` | AI identity disclosed to user | Art. 50 — transparency |

---

## How It Works

```
Entry N-1                    Entry N
┌─────────────────┐         ┌─────────────────┐
│ ts, kind, ...   │         │ ts, kind, ...   │
│ chain.hash: H1  │───┬────▶│ chain.prev: H1  │
└─────────────────┘   │     │ chain.hash: H2  │
                      │     └─────────────────┘
                      │            │
                      └────────────┴──▶ H2 = sha256(H1 + "\n" + canonical(entry))
```

Tampering with any entry changes its hash, which breaks the chain for all subsequent entries. Verification is O(n) — one pass through the log.

---

## Integration

### OpenClaw (Heartbeat)

Add to your `HEARTBEAT.md` for automatic integrity checks:

```markdown
## Audit integrity check
- Run: `./scripts/auditlog.py verify`
  - If fails: alert with line number
  - If OK: silent
```

### CI/CD Pipeline

```yaml
# .github/workflows/audit-verify.yml
- name: Verify audit trail
  run: python scripts/auditlog.py verify
```

### Python Integration

```python
from scripts.auditlog import append_entry, verify

# Log from your agent code
append_entry("audit/agent-actions.ndjson", {
    "kind": "api-call",
    "summary": "Called OpenAI API",
    "target": "gpt-4",
    "domain": "inference",
})

# Verify programmatically
success, message = verify("audit/agent-actions.ndjson")
assert success, f"Audit chain broken: {message}"
```

---

## Security Model

**What this provides:**
- ✅ Evidence of what happened
- ✅ Detection of post-hoc tampering
- ✅ Chronological ordering guarantees
- ✅ Domain-partitioned audit trails
- ✅ Human approval linkage (gate references)

**What this doesn't provide:**
- ❌ Prevention of malicious logging (a compromised agent can lie)
- ❌ Protection against log deletion (use offsite backups)
- ❌ Root-level security (admins can rewrite everything)

This is *audit*, not *access control*. It makes tampering **detectable**, not impossible. For comprehensive agent governance, pair with access controls, human-in-the-loop gates, and offsite log replication.

---

## Comparison

| Feature | Agent Audit Trail | Basic file logging | Database logging |
|---------|------------------|--------------------|-----------------|
| Tamper detection | ✅ Hash chain | ❌ | ❌ |
| Zero dependencies | ✅ | ✅ | ❌ |
| Human-readable | ✅ NDJSON | ✅ | ❌ |
| Chronological proof | ✅ Monotonic ord | ❌ | Partial |
| EU AI Act ready | ✅ | ❌ | Partial |
| Setup time | 30 seconds | 30 seconds | Hours |
| Gate references | ✅ | ❌ | Custom |

---

## Requirements

- Python 3.9+ (for `zoneinfo`; falls back to UTC on older versions)
- No external dependencies
- Works on Linux, macOS, WSL

---

## Roadmap (v2.1+)

- [ ] `export` command — generate compliance report from log
- [ ] `stats` command — event counts, domain breakdown, time range queries
- [ ] JSON Schema for log validation
- [ ] Optional remote log shipping (append-only S3/GCS)
- [ ] Compliance report template (EU AI Act Article 12)

---

## Contributing

Issues and PRs welcome! Please:
- Keep it simple (no new dependencies)
- Maintain backward compatibility with existing logs
- Add tests for new features

---

## License

MIT — Use freely, contribute back if you improve it.

---

## Links

- **EU AI Act full text**: [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- **OpenClaw**: [github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)
- **ClawHub**: [clawhub.com](https://clawhub.com)

---

Built with 🔐 by [Roosch](https://github.com/roosch269) and [Atlas](https://github.com/roosch269/agent-audit-trail)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "roosch269",
  "slug": "agent-audit-trail",
  "displayName": "Agent Audit Trail",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771918041830,
    "commit": "https://github.com/openclaw/skills/commit/de9ac050d354ac24892a448c82831d585c678e6e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771154428994,
      "commit": "https://github.com/openclaw/skills/commit/802d55d23e2dcdb4bc512f8dcdb4b09ffc1cbecc"
    }
  ]
}
```

### examples/basic-usage.sh

```shell
#!/bin/bash
# Basic usage examples for agent-audit-trail

SCRIPT="../scripts/auditlog.py"

echo "=== Agent Audit Trail Examples ==="
echo

# Create audit directory
mkdir -p audit

# Example 1: Simple file operation log
echo "1. Logging a file write..."
$SCRIPT append \
  --kind "file-write" \
  --summary "Created configuration file" \
  --target "config.yaml" \
  --domain "personal"

echo

# Example 2: Command execution with details
echo "2. Logging a command execution..."
$SCRIPT append \
  --kind "exec" \
  --summary "Ran git status" \
  --target "git status" \
  --domain "dev" \
  --details '{"exit_code": 0, "duration_ms": 150}'

echo

# Example 3: API call with provenance
echo "3. Logging an API call..."
$SCRIPT append \
  --kind "api-call" \
  --summary "Fetched weather data" \
  --target "https://api.weather.example/v1/current" \
  --domain "personal" \
  --provenance '{"source": "telegram", "message_id": "12345", "user": "roosch"}'

echo

# Example 4: Gated action (requires approval)
echo "4. Logging a gated action..."
$SCRIPT append \
  --kind "external-write" \
  --summary "Posted tweet about project launch" \
  --target "https://x.com/status/987654321" \
  --domain "agirails" \
  --gate "approval-2026-02-05-001" \
  --provenance '{"channel": "telegram", "approved_by": "roosch"}'

echo

# Example 5: Verify the chain
echo "5. Verifying audit log integrity..."
$SCRIPT verify

echo
echo "=== Log contents ==="
cat audit/agent-actions.ndjson | python3 -m json.tool --compact 2>/dev/null || cat audit/agent-actions.ndjson
```

### examples/eu-ai-act-compliance.sh

```shell
#!/bin/bash
# EU AI Act Compliance — Example Audit Trail
# Demonstrates logging patterns that satisfy Articles 12, 14, and 50

SCRIPT="./scripts/auditlog.py"

echo "=== EU AI Act Compliance Audit Trail Example ==="
echo ""

# 1. AI Disclosure (Article 50 — Transparency)
echo "1. Logging AI disclosure event..."
$SCRIPT append \
  --kind "disclosure" \
  --summary "AI chatbot identity disclosed to user on website" \
  --target "https://example.com/chat" \
  --domain "customer-facing" \
  --details '{"disclosure_type": "chatbot_banner", "visible": true}'

# 2. AI Decision with Human Oversight (Article 14)
echo "2. Logging AI decision with human gate..."
$SCRIPT append \
  --kind "decision" \
  --summary "AI recommended loan approval — pending human review" \
  --target "application-2026-0001" \
  --domain "high-risk" \
  --details '{"model": "credit-scorer-v3", "confidence": 0.91, "recommendation": "approve"}'

# 3. Human Override (Article 14 — Oversight Evidence)
echo "3. Logging human override..."
$SCRIPT append \
  --kind "human-override" \
  --summary "Human reviewer rejected AI recommendation — additional docs required" \
  --target "application-2026-0001" \
  --domain "high-risk" \
  --gate "review-jane-2026-02-24" \
  --provenance '{"reviewer": "jane@company.com", "channel": "internal-portal"}'

# 4. External API Call (Article 12 — Record-Keeping)
echo "4. Logging external API call..."
$SCRIPT append \
  --kind "api-call" \
  --summary "Called OpenAI GPT-4 for content generation" \
  --target "api.openai.com/v1/chat/completions" \
  --domain "content" \
  --details '{"model": "gpt-4", "tokens_in": 150, "tokens_out": 500}'

# 5. Credential Access (Article 12 — Security Logging)
echo "5. Logging credential access..."
$SCRIPT append \
  --kind "credential-access" \
  --summary "Accessed Stripe API key for payment processing" \
  --target "STRIPE_SECRET_KEY" \
  --domain "payments" \
  --gate "auto-approved-ops" \
  --details '{"scope": "payments", "justification": "process refund #R-4521"}'

# 6. Verify the entire chain
echo ""
echo "=== Verifying audit chain integrity ==="
$SCRIPT verify

echo ""
echo "=== Done. Your audit trail is EU AI Act ready. ==="
```

### scripts/auditlog.py

```python
#!/usr/bin/env python3
"""Append/verify tamper-evident audit log entries.

A hash-chained, append-only audit log for AI agents.

Features:
- NDJSON format (one JSON object per line)
- SHA-256 hash chaining for tamper detection
- Monotonic ordering tokens for sequencing
- File locking for safe concurrent access
- Zero external dependencies (Python 3.9+ stdlib only)

Hash model:
- prev = previous entry's chain.hash (or '0'*64 for first entry)
- line_c14n = JSON.stringify(entry without chain, separators=(',',':'))
- chain.hash = sha256(prev + "\\n" + line_c14n)

Usage:
  ./auditlog.py append --kind <type> --summary <description> [options]
  ./auditlog.py verify [--log <path>]

See SKILL.md for full documentation.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import fcntl
import hashlib
import json
import os
import sys
from typing import Any, Dict, Tuple

try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None  # type: ignore

# Defaults — override with --log or environment
DEFAULT_LOG = os.environ.get("AUDIT_LOG_PATH", os.path.join("audit", "agent-actions.ndjson"))
DEFAULT_TZ = os.environ.get("AUDIT_LOG_TZ", "UTC")
DEFAULT_ACTOR = os.environ.get("AUDIT_LOG_ACTOR", "agent")
CHAIN_ALGO = "sha256(prev\\nline_c14n)"


def _now_iso(tz_name: str = DEFAULT_TZ) -> str:
    """Return current time as ISO-8601 with timezone offset."""
    if ZoneInfo is None:
        # Fallback for Python < 3.9: UTC only
        return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
    return _dt.datetime.now(tz=ZoneInfo(tz_name)).isoformat(timespec="seconds")


def _sha256_hex(data: bytes) -> str:
    """Return hex-encoded SHA-256 hash."""
    return hashlib.sha256(data).hexdigest()


def _c14n(obj: Dict[str, Any]) -> str:
    """Canonicalize dict to JSON (deterministic, compact)."""
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=False, sort_keys=True)


def _get_prev_hash_and_last_ord(raw_lines: list[bytes]) -> Tuple[str, int]:
    """Extract previous hash and last ord from existing log lines."""
    if not raw_lines:
        return ("0" * 64, 0)

    prev_hash = None
    last_ord = 0

    for raw in reversed(raw_lines):
        try:
            obj = json.loads(raw.decode("utf-8"))
        except Exception:
            continue
        if not isinstance(obj, dict):
            continue

        # Get prev_hash from last chained entry
        if prev_hash is None:
            ch = obj.get("chain")
            if isinstance(ch, dict) and isinstance(ch.get("hash"), str):
                prev_hash = ch["hash"]

        # Get last ord
        if last_ord == 0 and isinstance(obj.get("ord"), int):
            last_ord = obj["ord"]

        if prev_hash is not None and last_ord != 0:
            break

    # Bootstrap: if no chain found, hash the last line raw
    if prev_hash is None and raw_lines:
        prev_hash = _sha256_hex(raw_lines[-1])

    return (prev_hash or "0" * 64, last_ord)


def append_entry(
    path: str,
    entry: Dict[str, Any],
    *,
    actor: str = DEFAULT_ACTOR,
    tz: str = DEFAULT_TZ,
) -> Dict[str, Any]:
    """Append a new chained entry to the audit log.
    
    Takes an exclusive lock to ensure safe concurrent access.
    Returns the written entry (with chain data).
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    with open(path, "a+", encoding="utf-8") as f:
        fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        try:
            # Read existing entries under lock
            f.seek(0)
            raw_lines = f.read().encode("utf-8").splitlines()
            prev_hash, last_ord = _get_prev_hash_and_last_ord(raw_lines)

            # Build entry
            obj = dict(entry)
            obj.setdefault("ts", _now_iso(tz))
            obj.setdefault("actor", actor)
            obj.setdefault("plane", "action")
            obj["ord"] = last_ord + 1

            # Compute hash (over entry without chain field)
            obj_for_hash = {k: v for k, v in obj.items() if k != "chain"}
            line_c14n = _c14n(obj_for_hash)
            new_hash = _sha256_hex((prev_hash + "\n" + line_c14n).encode("utf-8"))

            obj["chain"] = {"prev": prev_hash, "hash": new_hash, "algo": CHAIN_ALGO}

            # Append
            f.seek(0, os.SEEK_END)
            f.write(_c14n(obj) + "\n")
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)

    return obj


def verify(path: str, verbose: bool = False) -> Tuple[bool, str]:
    """Verify the hash chain integrity.
    
    Returns (success, message).
    """
    if not os.path.exists(path):
        return (False, f"File not found: {path}")

    with open(path, "rb") as f:
        raw_lines = f.read().splitlines()

    if not raw_lines:
        return (True, "Empty log (nothing to verify)")

    # Find first chained entry
    start_idx = None
    for i, raw in enumerate(raw_lines):
        try:
            obj = json.loads(raw.decode("utf-8"))
            ch = obj.get("chain") if isinstance(obj, dict) else None
            if isinstance(ch, dict) and "prev" in ch and "hash" in ch:
                start_idx = i
                break
        except Exception:
            continue

    if start_idx is None:
        return (True, "No chained entries found (legacy log)")

    prev = None
    last_ord = None
    verified = 0

    for i in range(start_idx, len(raw_lines)):
        raw = raw_lines[i]
        line_num = i + 1

        try:
            obj = json.loads(raw.decode("utf-8"))
        except Exception as e:
            return (False, f"Line {line_num}: Invalid JSON - {e}")

        if not isinstance(obj, dict):
            return (False, f"Line {line_num}: Not a JSON object")

        ch = obj.get("chain")
        if not isinstance(ch, dict):
            return (False, f"Line {line_num}: Missing or invalid chain")

        # Initialize prev from first entry's declared prev
        if prev is None:
            prev = ch.get("prev")

        # Check monotonic ord
        ordv = obj.get("ord")
        if isinstance(ordv, int):
            if last_ord is not None and ordv != last_ord + 1:
                return (False, f"Line {line_num}: ord not monotonic (got {ordv}, expected {last_ord + 1})")
            last_ord = ordv

        # Verify hash
        obj_for_hash = {k: v for k, v in obj.items() if k != "chain"}
        line_c14n = _c14n(obj_for_hash)
        expected = _sha256_hex((prev + "\n" + line_c14n).encode("utf-8"))

        if expected != ch.get("hash"):
            return (False, f"Line {line_num}: Hash mismatch\n  Expected: {expected}\n  Got:      {ch.get('hash')}")

        prev = ch.get("hash")
        verified += 1

    return (True, f"OK ({verified} entries verified)")


def _parse_json_arg(s: str | None) -> Any:
    """Parse a JSON string argument, or return None."""
    if s is None:
        return None
    try:
        return json.loads(s)
    except json.JSONDecodeError as e:
        raise SystemExit(f"Invalid JSON argument: {e}\nInput: {s}")


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="auditlog",
        description="Tamper-evident audit logging for AI agents",
    )
    parser.add_argument(
        "--log",
        default=DEFAULT_LOG,
        help=f"Audit log path (default: {DEFAULT_LOG}, or AUDIT_LOG_PATH env)",
    )
    parser.add_argument(
        "--actor",
        default=DEFAULT_ACTOR,
        help=f"Actor name (default: {DEFAULT_ACTOR}, or AUDIT_LOG_ACTOR env)",
    )
    parser.add_argument(
        "--tz",
        default=DEFAULT_TZ,
        help=f"Timezone for timestamps (default: {DEFAULT_TZ}, or AUDIT_LOG_TZ env)",
    )

    sub = parser.add_subparsers(dest="cmd", required=True)

    # append subcommand
    ap = sub.add_parser("append", help="Append a new audit log entry")
    ap.add_argument("--kind", required=True, help="Event type (e.g., file-write, exec, api-call)")
    ap.add_argument("--summary", required=True, help="Human-readable description")
    ap.add_argument("--domain", default="unknown", help="Logical domain")
    ap.add_argument("--target", help="What was acted upon (file, URL, command)")
    ap.add_argument("--gate", help="Gate reference for approved actions")
    ap.add_argument("--provenance", help="JSON object with source attribution")
    ap.add_argument("--details", help="JSON object with additional data")

    # verify subcommand
    vp = sub.add_parser("verify", help="Verify audit log integrity")
    vp.add_argument("--verbose", "-v", action="store_true", help="Verbose output")

    args = parser.parse_args()

    if args.cmd == "append":
        entry: Dict[str, Any] = {
            "kind": args.kind,
            "summary": args.summary,
            "domain": args.domain,
        }
        if args.target:
            entry["target"] = args.target
        if args.gate:
            entry["gate"] = args.gate
        if args.provenance:
            entry["provenance"] = _parse_json_arg(args.provenance)
        if args.details:
            entry["details"] = _parse_json_arg(args.details)

        result = append_entry(args.log, entry, actor=args.actor, tz=args.tz)
        print(_c14n(result))
        return 0

    if args.cmd == "verify":
        success, message = verify(args.log, verbose=args.verbose)
        print(message)
        return 0 if success else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

