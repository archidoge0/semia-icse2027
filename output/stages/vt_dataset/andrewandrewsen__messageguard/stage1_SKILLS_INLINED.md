
### MessageGuard: Outgoing Message Filter Skill

**Purpose**: MessageGuard filters outgoing text to prevent secret leaks and sensitive data exposure by using pattern-based detection and configurable actions (mask, block, or warn).

### Advanced Configuration Options:

- **`mode`**: Determines the global action for matched patterns. Options are:
  - `mask`: Replace sensitive data with the `mask_char`.
  - `block`: Prevent the message from being sent entirely.
  - `warn`: Allow the message but generate warnings.
- **`mask_char`**: The character(s) used to replace sensitive content when `mode` is set to `mask`.
- **`patterns`**: Define or customize regex-based detections. Built-ins exist for API keys, credentials, and more (e.g., AWS keys, JWTs). Add new patterns based on your requirements.
- **`logging`**: Enable detections to be logged as structured JSON for monitoring, debugging, or compliance needs. Configure the `log_path` for the output location.
- **Custom Patterns**: Users can define their custom patterns to override built-ins or extend functionalities. This supports regex and granular action control (mask, block, warn).

**Installation**
1. Clone the repository: `git clone git@github.com:AndrewAndrewsen/MessageGuard.git`.
2. Navigate to the directory. The skill is dependency-free, relying only on the Python standard library.

## [Additional Markdown]

### CONFIG.md

# CONFIGURATION.md

This document explains the configuration options available for the Outgoing Message Filter Skill.

---

## Overview
Configuration files are loaded from the following (first match):
1. Explicit `--config` argument during invocation.
2. Default file paths:
   - `~/.openclaw/outgoing-filter-config.yaml`
   - `~/.openclaw/outgoing-filter-config.json`

If none is found, built-in defaults are applied.

---

### Global Settings

| Field         | Type              | Default                          | Description                     |
|---------------|-------------------|----------------------------------|---------------------------------|
| `mode`        | `mask|block|warn` | `mask`                          | Default action for detections.  |
| `mask_char`   | string            | `*`                              | Character used for masking.     |
| `log_detections` | bool           | `false`                         | Log detection events if true.   |
| `log_path`    | string            | `~/.openclaw/filter-log.jsonl`   | Path to detection log file.     |

### Pattern Configuration

Each pattern can override the global settings with a `PatternDef` object:

```yaml
patterns:
  - name: my_custom_pattern
    regex: "CUSTOM_REGEX"
    action: block  # Override global mode: mask, block, warn
    description: "Human-readable purpose"
    capture_group: 1  # Nth regex group.
```

---

### Example Configurations

#### Minimal Setup
```yaml
mode: warn
patterns:
  - name: jwt_tokens
    regex: "eyJ[^"]*"
```

#### Full Sample
```yaml
mode: mask
mask_char: ""+
log_detections: true
log_path: "~/.openclaw/custom-log.jsonl"
patterns:
  - name: private_key_block
    action: block
  - name: custom_regex_example
    regex: "Test-Pattern"
```

### references/config-schema.md

# Config Schema Reference

Config file is loaded from (first found):
1. Path passed via `--config`
2. `~/.openclaw/outgoing-filter-config.yaml`
3. `~/.openclaw/outgoing-filter-config.yml`
4. `~/.openclaw/outgoing-filter-config.json`

If absent, built-in defaults apply (mode=mask, all built-in patterns enabled).

---

## Top-Level Fields

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `mode` | `mask\|block\|warn` | `mask` | Global default action when a pattern matches |
| `mask_char` | string | `*` | Character(s) used to replace masked content |
| `show_prefix` | int | `3` | Reveal first N chars of masked value (0 = hide all) |
| `show_suffix` | int | `0` | Reveal last N chars of masked value (0 = hide all) |
| `log_detections` | bool | `false` | Write detection events to `log_path` (JSONL) |
| `log_path` | string | `~/.openclaw/outgoing-filter.jsonl` | Where to write detection logs |
| `allow_channels` | list[string] | `[]` | Channel IDs exempt from all filtering |
| `allow_patterns` | list[string] | `[]` | Regex patterns; matching messages pass through unfiltered |
| `patterns` | list[PatternDef] | `[]` | User-defined patterns (merged with / override built-ins) |

---

## PatternDef Object

```yaml
patterns:
  - name: my_pattern          # Required. Unique name. Must match built-in name to override it.
    regex: "PATTERN_REGEX"    # Required. Python re-compatible regex string.
    action: mask              # Optional. mask | block | warn. Overrides global mode.
    capture_group: 1          # Optional. Only mask/redact this group (not full match).
    description: "..."        # Optional. Human-readable label shown in detections output.
    disabled: false           # Optional. Set true to disable a built-in by name.
```

### action values

- **`mask`** — Replace matched value (or capture group) with masked version. Message is still sent.
- **`block`** — Do NOT send the message. Exit code 1. Caller must handle the block.
- **`warn`** — Allow the message but include a warning in `result.warnings`. Useful for IP addresses or semi-sensitive data.

---

## Example Config

```yaml
# ~/.openclaw/outgoing-filter-config.yaml

mode: mask
mask_char: "▓"
show_prefix: 4
show_suffix: 0
log_detections: true
log_path: ~/.openclaw/filter-log.jsonl

allow_channels:
  - "C_PRIVATE_VAULT"

allow_patterns:
  - "(?i)^(test|mock|example)"   # Pass through obvious test messages

patterns:
  # Override a built-in to make private IPs block instead of warn
  - name: private_ip_range
    regex: '\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3})\b'
    action: block
    description: "Private IP address (escalated to block)"

  # Disable a built-in entirely
  - name: env_file_line
    regex: "PLACEHOLDER"
    disabled: true

  # Add a custom pattern (internal project tokens)
  - name: acme_deploy_token
    regex: '\bACME-[A-Z0-9]{32}\b'
    action: block
    description: "ACME Corp deployment token"
```

---

## Output JSON

```json
{
  "blocked": false,
  "message": "Filtered text (or original if blocked)",
  "detections": [
    {
      "name": "generic_api_key",
      "action": "mask",
      "snippet": "sk-ant…",
      "description": "Generic API key / secret"
    }
  ],
  "warnings": ["⚠️  Sensitive pattern detected (private_ip_range): Private IP address (RFC1918)"]
}
```

**Exit codes:** `0` = OK/masked (send `result.message`), `1` = blocked (abort send), `2` = usage error.

### references/integration.md

# Integration Guide

## How to Integrate the Filter

The filter is a standalone Python script that acts as a **gate** between the agent's intent to send a message and the actual `message` tool call. There are two integration levels:

---

## Level 1: Manual (Skill-Invoked, Zero Config Change)

The agent explicitly runs the filter before every `message` tool call when handling sensitive contexts.

### Workflow

```
Agent decides to send a message
  → Run filter_message.py --message "<text>" --channel "<channel_id>"
  → Parse JSON result
  → If blocked: tell user what was redacted, do NOT call message tool
  → If not blocked: call message tool with result.message (may be masked)
  → If warnings: prepend/append warning note to message or log internally
```

### When to trigger

Always run the filter before `message` tool calls when:
- Sharing code, config files, or environment output
- Responding in public or semi-public channels
- The message content was derived from files, shell output, or web content

---

## Level 2: Automated (Hook Pattern)

For full automation, create a wrapper function that the agent always calls instead of the raw `message` tool.

### Pseudo-wrapper

```python
def safe_send(channel, text, config=None):
    result = run_filter(text, channel=channel, config=config)
    if result["blocked"]:
        reasons = [f"{d['name']}: {d['description']}" for d in result["detections"]]
        raise SecretLeakError(f"Message blocked – sensitive data detected: {', '.join(reasons)}")
    if result["warnings"]:
        log_warnings(result["warnings"])
    send_message(channel, result["message"])
```

---

## Level 3: Pre-send Validation in OpenClaw Skills

When developing other skills that send messages, add a filter call as a guard at the top of the send step:

```bash
# In any shell-based workflow step:
FILTERED=$(python3 /path/to/filter_message.py --message "$MSG" --channel "$CHANNEL")
EXIT=$?
if [ $EXIT -eq 1 ]; then
  echo "BLOCKED: $(echo $FILTERED | jq -r '.detections[].name' | tr '\n' ',')"
  exit 1
fi
MSG=$(echo $FILTERED | jq -r '.message')
```

---

## Channel-Aware Filtering

Pass `--channel <channel_id>` to enable:

- **Allow-listing**: Internal/private channels listed in `allow_channels` bypass filtering
- **Audit trails**: Log entries include the channel ID for incident review

Recommended: always pass the channel when it's available.

---

## Handling Blocked Messages

When a message is blocked, the agent should:

1. **NOT send the message** — The raw text must not be transmitted.
2. **Inform the user locally** — Explain which pattern triggered and why.
3. **Offer a sanitised alternative** — Re-run with the sensitive data removed or ask user how to proceed.
4. **Log the event** — If `log_detections: true`, the block is automatically logged.

Example agent response when blocked:
```
⛔ Message blocked before sending.
   Detected: jwt_token (JSON Web Token)
   The message contained what appears to be a JWT. I've removed it from the draft.
   Please review and confirm you want to send the redacted version.
```

---

## Mask Mode vs Block Mode

| | mask | block | warn |
|-|------|-------|------|
| Message sent? | ✅ Yes (redacted) | ❌ No | ✅ Yes (original) |
| Agent notified? | detections list | detections list | warnings list |
| Use for | API keys, passwords | PEM keys, SSNs, JWTs | Internal IPs |
| Recovery | Automatic | Manual review required | Optional |

**Recommended default**: `mode: mask` for day-to-day use. Specific high-risk patterns (PEM keys, SSNs, JWTs) always block regardless of global mode.

---

## False Positive Handling

If a pattern consistently causes false positives:

1. **Add to allow_patterns**: `'^test_'` to skip test messages
2. **Disable the specific pattern**: Set `disabled: true` on the pattern
3. **Narrow the regex**: Override the built-in with a tighter regex

Do not set `mode: warn` globally to suppress blocks — you lose protection on high-risk patterns.

---

## Audit & Incident Response

Detection log format (`log_path`, JSONL):
```json
{"ts": "2026-02-24T13:00:00Z", "channel": "discord_general", "blocked": true, "detections": [{"name": "jwt_token", "action": "block", "snippet": "eyJhbGc…", "description": "JSON Web Token (JWT)"}]}
```

Review with:
```bash
# Show all blocked events
jq 'select(.blocked)' ~/.openclaw/outgoing-filter.jsonl

# Show pattern frequency
jq -r '.detections[].name' ~/.openclaw/outgoing-filter.jsonl | sort | uniq -c | sort -rn
```

### references/patterns.md

# Built-in Pattern Library

All patterns below are active by default. Override or disable any by adding an entry with the same `name` in your config's `patterns` list.

## Quick Reference

| Name | Default Action | Detects |
|------|---------------|---------|
| `private_key_block` | **block** | PEM private key headers |
| `aws_access_key` | **block** | AWS AKIA… access key IDs |
| `aws_secret_key` | **block** | AWS secret access keys in assignment form |
| `jwt_token` | **block** | JSON Web Tokens (eyJ…) |
| `github_token` | **block** | GitHub personal/OAuth/app tokens |
| `slack_token` | **block** | Slack xox* tokens |
| `stripe_key` | **block** | Stripe sk_live/sk_test keys |
| `openai_key` | **block** | OpenAI sk-… keys |
| `anthropic_key` | **block** | Anthropic sk-ant-… keys |
| `google_api_key` | **block** | Google AIza… keys |
| `sendgrid_key` | **block** | SendGrid SG.… keys |
| `twilio_token` | **block** | Twilio SK… tokens |
| `ssh_connection_with_password` | **block** | sshpass -p <password> |
| `ssn_us` | **block** | US Social Security Numbers (###-##-####) |
| `generic_api_key` | mask | api_key / api_secret / client_secret assignments |
| `bearer_token` | mask | HTTP Bearer token values |
| `password_assignment` | mask | password= / passwd= assignments |
| `database_url` | mask | Password field in DB connection strings |
| `credit_card` | mask | Visa / MC / Amex / Discover card numbers |
| `env_file_line` | mask | .env-style KEY=longvalue lines |
| `private_ip_range` | warn | RFC1918 private IP addresses |

---

## Pattern Details

### `private_key_block`
Matches PEM private key delimiters (`-----BEGIN PRIVATE KEY-----`, RSA, EC, OPENSSH, etc.).
Action: **block** — A message containing a PEM key fragment should never be transmitted.

### `aws_access_key`
Matches the literal `AKIA` + 16 uppercase alphanumeric chars (AWS IAM key ID format).
Action: **block**

### `aws_secret_key`
Matches `aws_secret_key` / `aws_secret_access_key` in assignment form followed by a 40-char base64 value.
Uses `capture_group: 1` to target the value only.
Action: **block**

### `jwt_token`
Matches three base64url segments separated by dots, starting with `eyJ`.
Action: **block** — JWTs typically contain authentication claims.

### `generic_api_key`
Matches `api_key`, `apikey`, `api_secret`, `app_secret`, `client_secret` followed by a value ≥20 chars.
Uses `capture_group: 1` so the key name is preserved; only the value is masked.
Action: **mask**

### `bearer_token`
Matches `Bearer <token>` in HTTP Authorization headers or log output.
Uses `capture_group: 1` to mask the token value only.
Action: **mask**

### `password_assignment`
Matches `password=`, `passwd=`, `pass=`, `pwd=` followed by a non-whitespace value ≥6 chars.
Uses `capture_group: 1`.
Action: **mask**

### `database_url`
Matches the password field in connection strings: `protocol://user:PASSWORD@host`.
Uses `capture_group: 1` to mask only the password segment.
Action: **mask**

### `github_token`
Matches `ghp_`, `gho_`, `ghu_`, `ghs_`, `ghr_` followed by 36+ chars.
Action: **block**

### `slack_token`
Matches Slack OAuth tokens (`xoxb-`, `xoxa-`, `xoxp-`, `xoxr-`, `xoxs-`).
Action: **block**

### `stripe_key`
Matches `sk_live_` or `sk_test_` Stripe secret keys.
Action: **block**

### `openai_key`
Matches `sk-` followed by ≥20 alphanumeric chars (OpenAI API key format).
Action: **block**

### `anthropic_key`
Matches `sk-ant-` followed by 40+ chars.
Action: **block**

### `google_api_key`
Matches `AIza` followed by 35 alphanumeric chars.
Action: **block**

### `sendgrid_key`
Matches SendGrid's `SG.<22 chars>.<43 chars>` format.
Action: **block**

### `twilio_token`
Matches Twilio SK + 32 hex chars.
Action: **block**

### `ssh_connection_with_password`
Matches `sshpass -p <value>` shell commands, capturing the inline password.
Action: **block**

### `credit_card`
Matches major card network numbers (Visa 16-digit, MC, Amex, Discover) by structural pattern.
Action: **mask**
Note: Uses Luhn-agnostic structural regex; may produce occasional false positives on random 16-digit numbers.

### `ssn_us`
Matches US SSN format `###-##-####`.
Action: **block** — PII; should never appear in chat.

### `env_file_line`
Matches lines in `.env` format: `UPPER_KEY=longvalue` (value ≥8 chars).
Action: **mask**

### `private_ip_range`
Matches RFC1918 private IPs: 10.x, 172.16-31.x, 192.168.x.
Action: **warn** — Often legitimately shared in support/debugging contexts; warn by default, escalate to block if needed.

---

## Customising Patterns

### Add a new pattern

```yaml
patterns:
  - name: internal_deploy_key
    regex: '\bDEPLOY-[A-F0-9]{32}\b'
    action: block
    description: "Internal CI/CD deploy key"
```

### Override an existing built-in's action

```yaml
patterns:
  - name: private_ip_range
    regex: '\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3})\b'
    action: block
```

### Disable a built-in

```yaml
patterns:
  - name: env_file_line
    regex: "DISABLED"
    disabled: true
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "andrewandrewsen",
  "slug": "messageguard",
  "displayName": "MessageGuard",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771940807754,
    "commit": "https://github.com/openclaw/skills/commit/1f26e653ff7918e27d5d4eac977d479ee111ad6c"
  },
  "history": []
}
```

### scripts/filter_message.py

```python
#!/usr/bin/env python3
"""
outgoing-message-filter: Filter outgoing messages for sensitive information.

Usage:
  filter_message.py --message "text" [--channel CHANNEL_ID] [--config PATH]
  echo "text" | filter_message.py [--channel CHANNEL_ID] [--config PATH]

Output (JSON):
  {
    "blocked": false,
    "message": "filtered text or original",
    "detections": [{"name": "...", "action": "mask|block|warn", "snippet": "..."}],
    "warnings": ["..."]
  }

Exit codes:
  0 - OK (send the 'message' field)
  1 - BLOCKED (do not send, see 'detections' for reason)
  2 - Error (see stderr)
"""

import argparse
import json
import re
import sys
import os
import datetime
from pathlib import Path

# ── Default configuration ──────────────────────────────────────────────────────

DEFAULT_CONFIG = {
    "mode": "mask",           # global default action: mask | block | warn
    "mask_char": "*",
    "show_prefix": 3,         # reveal first N chars of matched value
    "show_suffix": 0,         # reveal last N chars of matched value
    "log_detections": False,
    "log_path": "~/.openclaw/outgoing-filter.jsonl",
    "allow_channels": [],     # channel IDs exempt from filtering
    "allow_patterns": [],     # regex patterns; matching messages are passed through
    "patterns": []            # user-defined patterns (merged with built-ins below)
}

# ── Built-in patterns ──────────────────────────────────────────────────────────

BUILTIN_PATTERNS = [
    {
        "name": "private_key_block",
        "regex": r"-----BEGIN\s+(?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----",
        "action": "block",
        "description": "PEM private key header"
    },
    {
        "name": "aws_access_key",
        "regex": r"\b(AKIA[0-9A-Z]{16})\b",
        "action": "block",
        "description": "AWS access key ID"
    },
    {
        "name": "aws_secret_key",
        "regex": r"(?i)aws[_\-\s]?secret[_\-\s]?(?:access[_\-\s]?)?key\s*[=:\"'`\s]\s*([A-Za-z0-9/+=]{40})\b",
        "capture_group": 1,
        "action": "block",
        "description": "AWS secret access key"
    },
    {
        "name": "jwt_token",
        "regex": r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+",
        "action": "block",
        "description": "JSON Web Token (JWT)"
    },
    {
        "name": "generic_api_key",
        "regex": r"(?i)(?:api[_\-]?key|apikey|api[_\-]?secret|app[_\-]?secret|client[_\-]?secret)\s*[=:\"'`\s]\s*([A-Za-z0-9_\-]{20,})",
        "capture_group": 1,
        "action": "mask",
        "description": "Generic API key / secret"
    },
    {
        "name": "bearer_token",
        "regex": r"(?i)bearer\s+([A-Za-z0-9_\-\.~+/]{20,})",
        "capture_group": 1,
        "action": "mask",
        "description": "HTTP Bearer token"
    },
    {
        "name": "password_assignment",
        "regex": r"(?i)(?:password|passwd|pass|pwd)\s*[=:\"'`\s]\s*(\S{6,})",
        "capture_group": 1,
        "action": "mask",
        "description": "Password in key=value form"
    },
    {
        "name": "database_url",
        "regex": r"(?i)(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|mssql|oracle)\://[^:@\s]+:([^@\s]+)@",
        "capture_group": 1,
        "action": "mask",
        "description": "Database connection string password"
    },
    {
        "name": "github_token",
        "regex": r"\b(gh[pousr]_[A-Za-z0-9_]{36,})\b",
        "action": "block",
        "description": "GitHub personal/OAuth/app token"
    },
    {
        "name": "slack_token",
        "regex": r"\b(xox[baprs]-[0-9A-Za-z\-]{10,})\b",
        "action": "block",
        "description": "Slack API token"
    },
    {
        "name": "stripe_key",
        "regex": r"\b(sk_(?:live|test)_[0-9a-zA-Z]{24,})\b",
        "action": "block",
        "description": "Stripe secret key"
    },
    {
        "name": "credit_card",
        "regex": r"\b(?:4[0-9]{12}(?:[0-9]{3})?|5[1-5][0-9]{14}|3[47][0-9]{13}|3(?:0[0-5]|[68][0-9])[0-9]{11}|6(?:011|5[0-9]{2})[0-9]{12})\b",
        "action": "mask",
        "description": "Credit card number (Visa/MC/Amex/Discover)"
    },
    {
        "name": "ssn_us",
        "regex": r"\b\d{3}-\d{2}-\d{4}\b",
        "action": "block",
        "description": "US Social Security Number"
    },
    {
        "name": "private_ip_range",
        "regex": r"\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3})\b",
        "action": "warn",
        "description": "Private IP address (RFC1918)"
    },
    {
        "name": "env_file_line",
        "regex": r"(?m)^[A-Z_]{3,}=[^\s]{8,}$",
        "action": "mask",
        "description": ".env file variable assignment"
    },
    {
        "name": "sendgrid_key",
        "regex": r"\bSG\.[A-Za-z0-9_\-]{22,}\.[A-Za-z0-9_\-]{43,}\b",
        "action": "block",
        "description": "SendGrid API key"
    },
    {
        "name": "twilio_token",
        "regex": r"\b(SK[0-9a-fA-F]{32})\b",
        "action": "block",
        "description": "Twilio auth token"
    },
    {
        "name": "openai_key",
        "regex": r"\b(sk-[A-Za-z0-9]{20,})\b",
        "action": "block",
        "description": "OpenAI API key"
    },
    {
        "name": "anthropic_key",
        "regex": r"\b(sk-ant-[A-Za-z0-9\-_]{40,})\b",
        "action": "block",
        "description": "Anthropic API key"
    },
    {
        "name": "google_api_key",
        "regex": r"\b(AIza[0-9A-Za-z\-_]{35})\b",
        "action": "block",
        "description": "Google API key"
    },
    {
        "name": "ssh_connection_with_password",
        "regex": r"(?i)sshpass\s+-p\s+(\S+)",
        "capture_group": 1,
        "action": "block",
        "description": "sshpass inline password"
    },
]

# ── Helpers ───────────────────────────────────────────────────────────────────

def load_config(config_path: str | None) -> dict:
    """Load YAML or JSON config, falling back to defaults."""
    if config_path is None:
        candidates = [
            Path("~/.openclaw/outgoing-filter-config.yaml").expanduser(),
            Path("~/.openclaw/outgoing-filter-config.yml").expanduser(),
            Path("~/.openclaw/outgoing-filter-config.json").expanduser(),
        ]
        config_path = next((str(p) for p in candidates if p.exists()), None)

    cfg = dict(DEFAULT_CONFIG)

    if config_path:
        p = Path(config_path).expanduser()
        if not p.exists():
            print(f"[filter_message] WARNING: config not found at {p}", file=sys.stderr)
            return cfg
        raw = p.read_text()
        ext = p.suffix.lower()
        try:
            if ext in (".yaml", ".yml"):
                try:
                    import yaml
                    loaded = yaml.safe_load(raw)
                except ImportError:
                    # Fallback: minimal YAML parser not available; try json
                    print("[filter_message] WARNING: pyyaml not installed, falling back to json parser", file=sys.stderr)
                    loaded = json.loads(raw)
            else:
                loaded = json.loads(raw)
            cfg.update(loaded)
        except Exception as e:
            print(f"[filter_message] WARNING: failed to parse config ({e}), using defaults", file=sys.stderr)

    return cfg


def mask_value(value: str, mask_char: str, show_prefix: int, show_suffix: int) -> str:
    """Mask a sensitive value, optionally preserving prefix/suffix chars."""
    n = len(value)
    prefix = value[:show_prefix] if show_prefix and n > show_prefix else ""
    suffix = value[-show_suffix:] if show_suffix and n > show_suffix else ""
    middle_len = max(n - len(prefix) - len(suffix), 3)
    return prefix + (mask_char * middle_len) + suffix


def apply_pattern(message: str, pattern: dict, global_mode: str, mask_char: str,
                  show_prefix: int, show_suffix: int) -> tuple[str, list[dict]]:
    """
    Apply one pattern to the message.
    Returns (modified_message, list_of_detections).
    """
    regex = pattern["regex"]
    action = pattern.get("action", global_mode)
    capture_group = pattern.get("capture_group", 0)
    name = pattern["name"]
    detections = []

    try:
        compiled = re.compile(regex, re.MULTILINE)
    except re.error as e:
        print(f"[filter_message] WARNING: bad regex for pattern '{name}': {e}", file=sys.stderr)
        return message, detections

    if capture_group:
        # Only mask the capture group, not the full match
        def replacer(m):
            try:
                sensitive = m.group(capture_group)
            except IndexError:
                sensitive = m.group(0)
            detections.append({
                "name": name,
                "action": action,
                "snippet": sensitive[:6] + "…" if len(sensitive) > 6 else sensitive,
                "description": pattern.get("description", "")
            })
            if action in ("block", "warn"):
                return m.group(0)  # Keep original; block/warn caller handles it
            masked = mask_value(sensitive, mask_char, show_prefix, show_suffix)
            return m.group(0).replace(sensitive, masked, 1)

        new_message = compiled.sub(replacer, message)
    else:
        def replacer(m):
            sensitive = m.group(0)
            detections.append({
                "name": name,
                "action": action,
                "snippet": sensitive[:6] + "…" if len(sensitive) > 6 else sensitive,
                "description": pattern.get("description", "")
            })
            if action in ("block", "warn"):
                return sensitive  # Keep original; block/warn caller handles it
            return mask_value(sensitive, mask_char, show_prefix, show_suffix)

        new_message = compiled.sub(replacer, message)

    return new_message, detections


def log_detection(log_path: str, channel: str | None, detections: list[dict], blocked: bool):
    """Append detection event to JSONL log."""
    path = Path(log_path).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "ts": datetime.datetime.utcnow().isoformat() + "Z",
        "channel": channel,
        "blocked": blocked,
        "detections": detections
    }
    with open(path, "a") as f:
        f.write(json.dumps(entry) + "\n")


# ── Main ──────────────────────────────────────────────────────────────────────

def filter_message(message: str, channel: str | None = None, config_path: str | None = None) -> dict:
    """
    Core filtering function.
    Returns result dict with keys: blocked, message, detections, warnings.
    """
    cfg = load_config(config_path)
    global_mode = cfg.get("mode", "mask")
    mask_char = cfg.get("mask_char", "*")
    show_prefix = int(cfg.get("show_prefix", 3))
    show_suffix = int(cfg.get("show_suffix", 0))
    allow_channels = cfg.get("allow_channels", [])
    allow_patterns = cfg.get("allow_patterns", [])

    warnings = []
    all_detections = []

    # ── Allow-list checks ──────────────────────────────────────────────────────
    if channel and channel in allow_channels:
        return {"blocked": False, "message": message, "detections": [], "warnings": []}

    for ap in allow_patterns:
        try:
            if re.search(ap, message):
                return {"blocked": False, "message": message, "detections": [], "warnings": []}
        except re.error as e:
            warnings.append(f"Bad allow_pattern regex: {ap!r} ({e})")

    # ── Merge pattern lists (built-ins first, then user overrides) ─────────────
    user_patterns = cfg.get("patterns", [])
    user_names = {p["name"] for p in user_patterns}
    effective_patterns = [p for p in BUILTIN_PATTERNS if p["name"] not in user_names] + user_patterns

    # Honour disabled flag
    effective_patterns = [p for p in effective_patterns if not p.get("disabled", False)]

    # ── Apply each pattern ─────────────────────────────────────────────────────
    filtered = message
    for pattern in effective_patterns:
        filtered, detections = apply_pattern(
            filtered, pattern, global_mode, mask_char, show_prefix, show_suffix
        )
        all_detections.extend(detections)

    # ── Decide blocked vs masked ───────────────────────────────────────────────
    block_names = [d for d in all_detections if d["action"] == "block"]
    warn_names  = [d for d in all_detections if d["action"] == "warn"]
    blocked = len(block_names) > 0

    if warn_names:
        warnings.extend([
            f"⚠️  Sensitive pattern detected ({d['name']}): {d.get('description','')}"
            for d in warn_names
        ])

    result = {
        "blocked": blocked,
        "message": message if blocked else filtered,  # blocked = send nothing
        "detections": all_detections,
        "warnings": warnings
    }

    # ── Logging ────────────────────────────────────────────────────────────────
    if cfg.get("log_detections") and all_detections:
        try:
            log_detection(cfg["log_path"], channel, all_detections, blocked)
        except Exception as e:
            warnings.append(f"Log write failed: {e}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Filter outgoing messages for sensitive information."
    )
    parser.add_argument("--message", "-m", help="Message text to filter (or pass via stdin)")
    parser.add_argument("--channel", "-c", help="Channel ID (for allow-list checks)")
    parser.add_argument("--config", help="Path to config file (YAML or JSON)")
    parser.add_argument("--json", action="store_true", default=True, help="Output JSON (default)")
    args = parser.parse_args()

    if args.message:
        text = args.message
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        parser.print_help()
        sys.exit(2)

    result = filter_message(text.rstrip("\n"), channel=args.channel, config_path=args.config)

    print(json.dumps(result, indent=2))
    sys.exit(1 if result["blocked"] else 0)


if __name__ == "__main__":
    main()
```

