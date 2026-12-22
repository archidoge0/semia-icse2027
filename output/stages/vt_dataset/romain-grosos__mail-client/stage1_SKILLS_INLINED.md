---
name: mail-client
description: "IMAP/SMTP mail client for OpenClaw agents. Use when: (1) reading or listing emails from a mailbox, (2) searching emails by sender, subject, date or text, (3) sending emails with plain text or HTML body, (4) moving, marking, or deleting messages. NOT for: bulk mailing, newsletters, calendar/contacts (use CalDAV), or providers requiring OAuth (use a dedicated skill)."
homepage: https://github.com/Rwx-G/openclaw-skill-mail-client
compatibility: Python 3.9+ - no external dependencies (stdlib only) - network access to IMAP/SMTP server
metadata:
  {
    "openclaw": {
      "emoji": "📧",
      "requires": { "env": ["MAIL_USER", "MAIL_APP_KEY", "MAIL_SMTP_HOST", "MAIL_IMAP_HOST"] },
      "primaryEnv": "MAIL_APP_KEY"
    }
  }
ontology:
  reads: [emails]
  writes: [emails, flags]
---

# mail-client

IMAP read/search + SMTP send for any standard mail server.
Python stdlib only, zero external dependencies.

---

## Trigger phrases

- "check my email"
- "do I have unread messages"
- "read the email from Alice"
- "search emails about invoice"
- "send an email to Bob"
- "move that email to the Archive folder"
- "mark that as read"
- "delete that message"
- "list my mail folders"

---

## Quick Start

```bash
python3 scripts/setup.py   # interactive setup: credentials + permissions
python3 scripts/init.py    # validate all configured capabilities
python3 scripts/mail.py config  # show current config (no secrets)
```

---

## Setup

### 1. Run setup wizard

```bash
python3 scripts/setup.py
```

The wizard collects:
- SMTP host/port, IMAP host/port
- Mail user and app key (application password)
- Which capabilities to enable (all false by default)
- Default folder and max results

### 2. Validate

```bash
python3 scripts/init.py
```

Expected output: all checks OK or SKIP (none FAIL).

### 3. Enable capabilities in config.json

Edit `config.json` in the skill root directory:

```json
{
  "allow_send": true,
  "allow_read": true,
  "allow_search": true,
  "allow_delete": false,
  "default_folder": "INBOX",
  "max_results": 20
}
```

---

## Storage and credentials

| Path | Written by | Purpose | Contains secrets |
|------|-----------|---------|-----------------|
| `~/.openclaw/secrets/mail_creds` | `setup.py` | SMTP/IMAP credentials + app key | YES - chmod 600, never committed |
| `skill_dir/config.json` | `setup.py` | Behavior restrictions, folder/limit defaults | NO - behavior only, not shipped (gitignored) |

### `~/.openclaw/secrets/mail_creds`

Written by `setup.py`, chmod 600, never committed to git. Contains:

```
MAIL_SMTP_HOST=mail.example.com
MAIL_SMTP_PORT=587
MAIL_IMAP_HOST=mail.example.com
MAIL_IMAP_PORT=993
MAIL_USER=user@example.com
MAIL_APP_KEY=app-password-here
MAIL_FROM=user@example.com
```

### `skill_dir/config.json`

Written by `setup.py`. Controls behavior restrictions (which capabilities are enabled).
Contains no secrets. Not shipped in the repository (gitignored).
Start from `config.example.json` if you prefer to create it manually.

---

## Module usage

Import `MailClient` directly in Python:

```python
from scripts.mail import MailClient

client = MailClient()

# List 5 unread messages
msgs = client.list_messages(limit=5, unseen_only=True)
for m in msgs:
    print(m["from"], m["subject"])

# Read a message
msg = client.read_message("42")
print(msg["body"])

# Send a message
result = client.send(
    to="alice@example.com",
    subject="Hello",
    body="Hi Alice, how are you?",
)
print(result)

# Search
found = client.search_messages(from_addr="bob@example.com", unseen_only=True)
```

---

## CLI reference

```
python3 scripts/mail.py <subcommand> [options]
```

| Subcommand | Requires | Description |
|------------|---------|-------------|
| `list` | allow_read | List messages (newest first) |
| `read <uid>` | allow_read | Read a full message by UID |
| `search` | allow_search | Search with filters |
| `send` | allow_send | Send an email |
| `move <uid> <folder>` | allow_delete | Move message to folder |
| `mark-read <uid>` | allow_read | Mark as read |
| `mark-unread <uid>` | allow_read | Mark as unread |
| `delete <uid>` | allow_delete | Delete a message |
| `folders` | allow_read | List IMAP folders |
| `quota` | none | Get mailbox quota |
| `config` | none | Show current config |

### Examples

```bash
# List last 10 messages
python3 scripts/mail.py list --limit 10

# List unread only
python3 scripts/mail.py list --unseen

# Read message UID 42
python3 scripts/mail.py read 42

# Search from a sender since a date
python3 scripts/mail.py search --from-addr alice@example.com --since 01-Jan-2026

# Search by subject containing "invoice"
python3 scripts/mail.py search --subject "invoice"

# Send with CC
python3 scripts/mail.py send \
  --to recipient@example.com \
  --subject "Report" \
  --body "Please find attached." \
  --cc manager@example.com

# Move UID 42 to Archive
python3 scripts/mail.py move 42 Archive

# Mark as unread
python3 scripts/mail.py mark-unread 42

# Delete UID 42
python3 scripts/mail.py delete 42

# List folders
python3 scripts/mail.py folders

# Check quota
python3 scripts/mail.py quota
```

---

## Templates

### Agent: check and summarize unread emails

```python
from scripts.mail import MailClient

client = MailClient()
msgs = client.list_messages(unseen_only=True, limit=10)
if not msgs:
    print("No unread messages.")
else:
    for m in msgs:
        print(f"[{m['uid']}] From: {m['from']} | {m['subject']}")
```

### Agent: send a notification email

```python
from scripts.mail import MailClient

client = MailClient()
client.send(
    to="admin@example.com",
    subject="Alert: disk usage high",
    body="Disk usage has exceeded 90% on server prod-01.",
)
```

### Agent: search and archive old invoices

```python
from scripts.mail import MailClient

client = MailClient()
invoices = client.search_messages(subject="invoice", since="01-Jan-2025")
for msg in invoices:
    client.move_message(msg["uid"], "Archive/Invoices")
```

---

## Ideas

- Daily digest: list unread messages each morning and summarize senders + subjects
- Auto-archive: move messages matching certain criteria to archive folders
- Send alerts from monitoring scripts (disk, backups, errors)
- Draft-style send: compose body via LLM then send via this skill
- Combined with calendar skill: send meeting summaries by email

---

## Combine with

- `nextcloud-files` - attach or save email attachments to Nextcloud
- `ghost-admin` - email notification when a Ghost post is published
- Any monitoring or automation skill for alert delivery

---

## Troubleshooting

See [references/troubleshooting.md](references/troubleshooting.md) for:
- Connection refused
- Authentication failed
- IMAP folder not found
- SMTP relay rejected
- Self-signed certificate workaround (local servers only)

## [Additional Markdown]

### README.md

# 📧 mail-client

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-skill-blue)](https://openclaw.dev)
[![ClawHub](https://img.shields.io/badge/ClawHub-mail--client-green)](https://clawhub.dev/skills/Romain-Grosos/mail-client)

OpenClaw skill for reading and sending email via standard IMAP and SMTP servers.
Python stdlib only - zero external dependencies.

## Features

- Read and list messages via IMAP SSL
- Search messages with flexible criteria (sender, subject, date, text, unseen)
- Send email via SMTP STARTTLS (plain text + HTML)
- Move, delete, mark read/unread
- List folders and check quota
- All capabilities **disabled by default** - explicit opt-in required

## Install

```bash
clawhub install mail-client
```

Or clone manually:

```bash
git clone https://github.com/Rwx-G/openclaw-skill-mail-client.git skills/mail-client
cd skills/mail-client
python3 scripts/setup.py
```

## Quick start

```bash
# 1. Run interactive setup (creates credentials + config)
python3 scripts/setup.py

# 2. Validate setup
python3 scripts/init.py

# 3. Use the CLI
python3 scripts/mail.py list --limit 5
python3 scripts/mail.py read 42
python3 scripts/mail.py send --to alice@example.com --subject "Hello" --body "Hi Alice"
```

## Configuration

All capabilities are **false by default**. Edit `config.json` (generated by `setup.py`)
to enable what the agent is allowed to do:

```json
{
  "allow_send": false,
  "allow_read": false,
  "allow_search": false,
  "allow_delete": false,
  "default_folder": "INBOX",
  "max_results": 20
}
```

> Note: `config.json` is NOT shipped in this repository (it is gitignored).
> Copy `config.example.json` as a starting template and edit as needed.

## Credentials

Credentials are stored in `~/.openclaw/secrets/mail_creds` (chmod 600), never in the skill directory.
See [SKILL.md](SKILL.md) section "Storage and credentials" for details.

## Security

- Python stdlib only: `imaplib`, `smtplib`, `email`, `json`, `os`, `sys`, `pathlib`
- TLS/SSL enabled by default (IMAP4_SSL + STARTTLS)
- All capabilities false by default
- Credentials isolated from skill directory with strict permissions
- No external HTTP calls

## License

MIT - Copyright (c) 2026 Romain Grosos

### references/troubleshooting.md

# Troubleshooting - mail-client

---

## Connection refused

**Symptom:** `OSError: [Errno 111] Connection refused` or `TimeoutError`

**Causes and fixes:**

1. Wrong host or port in `~/.openclaw/secrets/mail_creds`
   - IMAP SSL default port: 993
   - SMTP STARTTLS default port: 587
   - Re-run `python3 scripts/setup.py` to correct values

2. Firewall blocking outbound connections
   - Test with: `nc -zv mail.example.com 993`
   - Contact your network administrator or hosting provider

3. Server not reachable from this host
   - Verify DNS: `nslookup mail.example.com`
   - Try pinging the mail server IP

---

## Authentication failed

**Symptom:** `IMAP4.error: [AUTH] Authentication failed` or `SMTPAuthenticationError`

**Causes and fixes:**

1. Wrong username or app key
   - Re-run `python3 scripts/setup.py`
   - MAIL_USER should be the full email address (e.g. `user@example.com`)
   - MAIL_APP_KEY should be an application-specific password, not your main account password

2. Two-factor authentication (2FA) is enabled
   - Most providers (Gmail, Fastmail, Protonmail Bridge) require an app-specific password
   - Generate one in your account security settings
   - Gmail: My Account > Security > App passwords
   - Fastmail: Settings > Privacy & Security > Connected Apps

3. IMAP or SMTP is disabled for your account
   - Gmail: Settings > See all settings > Forwarding and POP/IMAP > Enable IMAP
   - Outlook: Account settings > Sync email > Enable IMAP

4. Credentials file permissions issue (unrelated user reading the file)
   - Run: `chmod 600 ~/.openclaw/secrets/mail_creds`

---

## IMAP folder not found

**Symptom:** `imaplib.IMAP4.error: SELECT failed` or folder returns no results

**Causes and fixes:**

1. Wrong folder name in `config.json`
   - List available folders: `python3 scripts/mail.py folders`
   - Common names: `INBOX`, `Sent`, `Drafts`, `Trash`, `Archive`, `Spam`
   - Some servers use namespaces: `INBOX.Sent`, `INBOX/Sent`
   - Update `default_folder` in `config.json` accordingly

2. Folder name is case-sensitive on some servers
   - Try uppercase `INBOX` vs lowercase `inbox`

3. Special characters in folder names
   - Folder names with spaces or special characters may need quoting
   - Use the exact name returned by the `folders` subcommand

---

## SMTP relay rejected

**Symptom:** `SMTPRecipientsRefused` or `550 relay not permitted`

**Causes and fixes:**

1. Sending to an external address from a server that requires authentication
   - Verify you are authenticated (STARTTLS + login should handle this)
   - Some servers block relay even after auth: contact your mail provider

2. MAIL_FROM address does not match authenticated user
   - Set `MAIL_FROM` to the same address as `MAIL_USER` in the creds file

3. Rate limiting or greylisting by the receiving server
   - Wait a few minutes and retry
   - Check if your IP is on a blocklist: https://mxtoolbox.com/blacklists.aspx

4. STARTTLS not supported on port 587
   - Some servers use port 465 with direct SSL (SMTP_SSL), not STARTTLS
   - This skill uses STARTTLS on port 587 by design
   - For port 465: the `send()` method must be adapted manually (replace `smtplib.SMTP` with `smtplib.SMTP_SSL`)

---

## Local server without valid TLS certificate

**Default behavior:** SSL/TLS verification is enabled (secure). The skill uses
`ssl.create_default_context()` which verifies the server certificate against the
system's CA bundle. This is the correct and safe behavior for production mail servers.

**Workaround for self-signed certificates (local/trusted servers only):**

This is a **manual code change only** - it is intentionally not a config option,
because disabling TLS verification is a security risk and must be an explicit choice
made by a developer. Only use this for trusted local servers where you control the
certificate.

**For IMAP (in `scripts/mail.py`, method `_imap_connect`):**

```python
import ssl

def _imap_connect(self) -> imaplib.IMAP4_SSL:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False          # manual change only
    ctx.verify_mode = ssl.CERT_NONE     # manual change only - WARNING: insecure
    imap = imaplib.IMAP4_SSL(self._imap_host, self._imap_port, ssl_context=ctx)
    imap.login(self._user, self._app_key)
    return imap
```

**For SMTP (in `scripts/mail.py`, method `send`):**

```python
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False          # manual change only
ctx.verify_mode = ssl.CERT_NONE     # manual change only - WARNING: insecure
with smtplib.SMTP(self._smtp_host, self._smtp_port) as srv:
    srv.ehlo()
    srv.starttls(context=ctx)       # passes the permissive context
    srv.ehlo()
    srv.login(self._user, self._app_key)
    srv.sendmail(...)
```

**Important:** This disables certificate validation entirely. Only apply this to
servers on your own trusted local network. Never use it for connections to external
or public mail servers.

---

## Quota not supported

**Symptom:** `get_quota()` returns `{"supported": false, ...}`

Some IMAP servers do not implement the QUOTA extension (RFC 2087).
This is normal. The skill handles this gracefully with a fallback.
If you need quota information, check your mail provider's web interface.

---

## Checking the effective config

```bash
python3 scripts/mail.py config
```

This prints the current `config.json` values (no secrets).
All capabilities must be explicitly set to `true` to be active.

---

## Running diagnostics

```bash
python3 scripts/init.py
```

Runs all connection and permission checks. Expected: all OK or SKIP, no FAIL.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "romain-grosos",
  "slug": "mail-client",
  "displayName": "Mail Client",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772023840769,
    "commit": "https://github.com/openclaw/skills/commit/734629460b31790d1d33733efb27857b702191dd"
  },
  "history": []
}
```

### config.example.json

```json
{
  "allow_send": false,
  "allow_read": false,
  "allow_search": false,
  "allow_delete": false,
  "default_folder": "INBOX",
  "max_results": 20
}
```

### scripts/init.py

```python
#!/usr/bin/env python3
"""
init.py - Connection and permission validation for OpenClaw mail-client skill.
Tests each enabled capability and reports pass/fail/skip.
"""

import imaplib
import json
import os
import pathlib
import smtplib
import ssl
import sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_DIR / "config.json"
CREDS_PATH = pathlib.Path.home() / ".openclaw" / "secrets" / "mail_creds"

# ---------------------------------------------------------------------------
# Results reporter
# ---------------------------------------------------------------------------


class Results:
    """Accumulate and display check results."""

    def __init__(self) -> None:
        self._items: list[tuple[str, str, str]] = []  # (status, name, detail)

    def ok(self, name: str, detail: str = "") -> None:
        self._items.append(("OK  ", name, detail))
        print(f"  [OK  ] {name}" + (f" - {detail}" if detail else ""))

    def fail(self, name: str, detail: str = "") -> None:
        self._items.append(("FAIL", name, detail))
        print(f"  [FAIL] {name}" + (f" - {detail}" if detail else ""), file=sys.stderr)

    def skip(self, name: str, detail: str = "") -> None:
        self._items.append(("SKIP", name, detail))
        print(f"  [SKIP] {name}" + (f" - {detail}" if detail else ""))

    def summary(self) -> bool:
        ok_count = sum(1 for s, _, _ in self._items if s == "OK  ")
        fail_count = sum(1 for s, _, _ in self._items if s == "FAIL")
        skip_count = sum(1 for s, _, _ in self._items if s == "SKIP")
        print()
        print(f"  Summary: {ok_count} OK, {fail_count} FAIL, {skip_count} SKIP")
        if fail_count > 0:
            print("  Status: FAILED")
            return False
        print("  Status: PASSED")
        return True


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------


def load_creds() -> dict:
    if not CREDS_PATH.exists():
        print(f"[error] Credentials file not found: {CREDS_PATH}")
        print("        Run  python3 scripts/setup.py  first.")
        sys.exit(1)
    creds: dict = {}
    with open(CREDS_PATH, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            creds[key.strip()] = value.strip()
    return creds


def load_config() -> dict:
    defaults = {
        "allow_send": False,
        "allow_read": False,
        "allow_search": False,
        "allow_delete": False,
        "default_folder": "INBOX",
        "max_results": 20,
    }
    if not CONFIG_PATH.exists():
        print(f"  [WARN] config.json not found, using defaults (all capabilities disabled)")
        return defaults
    with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    merged = dict(defaults)
    merged.update(data)
    return merged


# ---------------------------------------------------------------------------
# Individual checks
# ---------------------------------------------------------------------------


def check_creds_file(results: Results) -> None:
    if not CREDS_PATH.exists():
        results.fail("creds-file", f"not found: {CREDS_PATH}")
        return
    mode = oct(CREDS_PATH.stat().st_mode)[-3:]
    if mode == "600":
        results.ok("creds-file", f"exists, chmod {mode}")
    else:
        results.fail("creds-file", f"chmod {mode} (expected 600 - fix with: chmod 600 {CREDS_PATH})")


def check_config_file(results: Results) -> None:
    if CONFIG_PATH.exists():
        results.ok("config-file", str(CONFIG_PATH))
    else:
        results.skip("config-file", "not found (run setup.py to create)")


def check_imap_login(creds: dict, results: Results) -> bool:
    host = creds.get("MAIL_IMAP_HOST", "")
    port = int(creds.get("MAIL_IMAP_PORT", 993))
    user = creds.get("MAIL_USER", "")
    app_key = creds.get("MAIL_APP_KEY", "")
    try:
        ctx = ssl.create_default_context()
        imap = imaplib.IMAP4_SSL(host, port, ssl_context=ctx)
        imap.login(user, app_key)
        imap.logout()
        results.ok("imap-login", f"{user}@{host}:{port}")
        return True
    except imaplib.IMAP4.error as exc:
        results.fail("imap-login", str(exc))
        return False
    except OSError as exc:
        results.fail("imap-login", str(exc))
        return False


def check_imap_list(creds: dict, config: dict, results: Results) -> None:
    if not config.get("allow_read", False):
        results.skip("imap-list-folder", "allow_read is false")
        return
    host = creds.get("MAIL_IMAP_HOST", "")
    port = int(creds.get("MAIL_IMAP_PORT", 993))
    user = creds.get("MAIL_USER", "")
    app_key = creds.get("MAIL_APP_KEY", "")
    folder = config.get("default_folder", "INBOX")
    try:
        ctx = ssl.create_default_context()
        imap = imaplib.IMAP4_SSL(host, port, ssl_context=ctx)
        imap.login(user, app_key)
        status, data = imap.select(folder, readonly=True)
        imap.logout()
        if status == "OK":
            count = data[0].decode() if data and data[0] else "?"
            results.ok("imap-list-folder", f"{folder} ({count} messages)")
        else:
            results.fail("imap-list-folder", f"SELECT {folder} returned {status}")
    except (imaplib.IMAP4.error, OSError) as exc:
        results.fail("imap-list-folder", str(exc))


def check_imap_search(creds: dict, config: dict, results: Results) -> None:
    if not config.get("allow_search", False):
        results.skip("imap-search", "allow_search is false")
        return
    host = creds.get("MAIL_IMAP_HOST", "")
    port = int(creds.get("MAIL_IMAP_PORT", 993))
    user = creds.get("MAIL_USER", "")
    app_key = creds.get("MAIL_APP_KEY", "")
    folder = config.get("default_folder", "INBOX")
    try:
        ctx = ssl.create_default_context()
        imap = imaplib.IMAP4_SSL(host, port, ssl_context=ctx)
        imap.login(user, app_key)
        imap.select(folder, readonly=True)
        typ, data = imap.uid("search", None, "ALL")
        imap.logout()
        if typ == "OK":
            uids = data[0].split() if data and data[0] else []
            results.ok("imap-search", f"found {len(uids)} UIDs in {folder}")
        else:
            results.fail("imap-search", f"SEARCH returned {typ}")
    except (imaplib.IMAP4.error, OSError) as exc:
        results.fail("imap-search", str(exc))


def check_smtp(creds: dict, config: dict, results: Results) -> None:
    if not config.get("allow_send", False):
        results.skip("smtp-login", "allow_send is false")
        return
    host = creds.get("MAIL_SMTP_HOST", "")
    port = int(creds.get("MAIL_SMTP_PORT", 587))
    user = creds.get("MAIL_USER", "")
    app_key = creds.get("MAIL_APP_KEY", "")
    try:
        ctx = ssl.create_default_context()
        with smtplib.SMTP(host, port, timeout=10) as srv:
            srv.ehlo()
            srv.starttls(context=ctx)
            srv.ehlo()
            srv.login(user, app_key)
        results.ok("smtp-login", f"{user}@{host}:{port} (STARTTLS)")
    except smtplib.SMTPException as exc:
        results.fail("smtp-login", str(exc))
    except OSError as exc:
        results.fail("smtp-login", str(exc))


def check_required_cred_keys(creds: dict, results: Results) -> None:
    required = [
        "MAIL_SMTP_HOST", "MAIL_SMTP_PORT",
        "MAIL_IMAP_HOST", "MAIL_IMAP_PORT",
        "MAIL_USER", "MAIL_APP_KEY", "MAIL_FROM",
    ]
    missing = [k for k in required if not creds.get(k)]
    if missing:
        results.fail("creds-keys", f"Missing keys: {', '.join(missing)}")
    else:
        results.ok("creds-keys", "all required keys present")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    print()
    print("=" * 60)
    print("  OpenClaw mail-client - Validation (init.py)")
    print("=" * 60)
    print()

    results = Results()

    creds = load_creds()
    config = load_config()

    check_creds_file(results)
    check_required_cred_keys(creds, results)
    check_config_file(results)

    imap_ok = check_imap_login(creds, results)
    if imap_ok:
        check_imap_list(creds, config, results)
        check_imap_search(creds, config, results)

    check_smtp(creds, config, results)

    print()
    print("-" * 60)
    passed = results.summary()
    print("=" * 60)
    print()

    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
```

### scripts/mail.py

```python
#!/usr/bin/env python3
"""
mail.py - OpenClaw mail-client skill
IMAP read/search + SMTP send using Python stdlib only.
Credentials: ~/.openclaw/secrets/mail_creds (chmod 600)
Config:       skill_dir/config.json (generated by setup.py)
"""

import argparse
import email
import email.header
import imaplib
import json
import os
import pathlib
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formatdate, make_msgid

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_DIR / "config.json"
CONFIG_EXAMPLE_PATH = SKILL_DIR / "config.example.json"
CREDS_PATH = pathlib.Path.home() / ".openclaw" / "secrets" / "mail_creds"

# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------

_DEFAULT_CONFIG = {
    "allow_send": False,
    "allow_read": False,
    "allow_search": False,
    "allow_delete": False,
    "default_folder": "INBOX",
    "max_results": 20,
}

# ---------------------------------------------------------------------------
# Exceptions
# ---------------------------------------------------------------------------


class MailError(RuntimeError):
    """Base exception for mail-client errors."""


class PermissionDeniedError(MailError):
    """Raised when a capability is disabled in config.json."""


# ---------------------------------------------------------------------------
# Credential loader
# ---------------------------------------------------------------------------


def _load_creds(path: pathlib.Path = CREDS_PATH) -> dict:
    """Load key=value credentials from the creds file."""
    if not path.exists():
        raise MailError(
            f"Credentials file not found: {path}\n"
            "Run scripts/setup.py to create it."
        )
    creds: dict = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            creds[key.strip()] = value.strip()
    return creds


def _load_config(path: pathlib.Path = CONFIG_PATH) -> dict:
    """Load config.json; fall back to defaults if not present."""
    if not path.exists():
        return dict(_DEFAULT_CONFIG)
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    # Merge with defaults so missing keys use safe defaults
    merged = dict(_DEFAULT_CONFIG)
    merged.update(data)
    return merged


# ---------------------------------------------------------------------------
# MailClient
# ---------------------------------------------------------------------------


class MailClient:
    """IMAP + SMTP client for OpenClaw mail-client skill."""

    def __init__(
        self,
        creds: dict | None = None,
        config: dict | None = None,
    ) -> None:
        self._creds = creds if creds is not None else _load_creds()
        self._config = config if config is not None else _load_config()

        self._smtp_host = self._creds.get("MAIL_SMTP_HOST", "")
        self._smtp_port = int(self._creds.get("MAIL_SMTP_PORT", 587))
        self._imap_host = self._creds.get("MAIL_IMAP_HOST", "")
        self._imap_port = int(self._creds.get("MAIL_IMAP_PORT", 993))
        self._user = self._creds.get("MAIL_USER", "")
        self._app_key = self._creds.get("MAIL_APP_KEY", "")
        self._from = self._creds.get("MAIL_FROM", self._user)

        self._default_folder: str = self._config.get(
            "default_folder", _DEFAULT_CONFIG["default_folder"]
        )
        self._max_results: int = int(
            self._config.get("max_results", _DEFAULT_CONFIG["max_results"])
        )

    # -----------------------------------------------------------------------
    # Permission guards
    # -----------------------------------------------------------------------

    def _check_send(self) -> None:
        if not self._config.get("allow_send", False):
            raise PermissionDeniedError(
                "allow_send is false in config.json. "
                "Edit config.json to enable sending."
            )

    def _check_read(self) -> None:
        if not self._config.get("allow_read", False):
            raise PermissionDeniedError(
                "allow_read is false in config.json. "
                "Edit config.json to enable reading."
            )

    def _check_search(self) -> None:
        if not self._config.get("allow_search", False):
            raise PermissionDeniedError(
                "allow_search is false in config.json. "
                "Edit config.json to enable searching."
            )

    def _check_delete(self) -> None:
        if not self._config.get("allow_delete", False):
            raise PermissionDeniedError(
                "allow_delete is false in config.json. "
                "Edit config.json to enable delete/move."
            )

    # -----------------------------------------------------------------------
    # IMAP connection helper
    # -----------------------------------------------------------------------

    def _imap_connect(self) -> imaplib.IMAP4_SSL:
        """Return an authenticated IMAP4_SSL connection."""
        import ssl as _ssl
        ctx = _ssl.create_default_context()
        imap = imaplib.IMAP4_SSL(self._imap_host, self._imap_port, ssl_context=ctx)
        imap.login(self._user, self._app_key)
        return imap

    # -----------------------------------------------------------------------
    # Helpers
    # -----------------------------------------------------------------------

    @staticmethod
    def _decode_header(raw: str | None) -> str:
        """Decode RFC 2047-encoded header value."""
        if raw is None:
            return ""
        parts = email.header.decode_header(raw)
        decoded_parts: list[str] = []
        for fragment, charset in parts:
            if isinstance(fragment, bytes):
                decoded_parts.append(
                    fragment.decode(charset or "utf-8", errors="replace")
                )
            else:
                decoded_parts.append(fragment)
        return "".join(decoded_parts)

    def _folder(self, folder: str | None) -> str:
        return folder if folder is not None else self._default_folder

    @staticmethod
    def _uid_list(imap: imaplib.IMAP4_SSL, criteria: str) -> list[bytes]:
        """Run UID SEARCH and return list of UID byte-strings."""
        _, data = imap.uid("search", None, criteria)
        if not data or not data[0]:
            return []
        return data[0].split()

    @staticmethod
    def _fetch_envelope(imap: imaplib.IMAP4_SSL, uid: bytes) -> dict:
        """Fetch lightweight envelope fields for a UID."""
        _, data = imap.uid("fetch", uid, "(ENVELOPE)")
        if not data or data[0] is None:
            return {}
        # Use RFC822 header fetch to extract key fields
        _, hdr_data = imap.uid(
            "fetch", uid, "(BODY.PEEK[HEADER.FIELDS (FROM TO SUBJECT DATE MESSAGE-ID)])"
        )
        if not hdr_data or hdr_data[0] is None:
            return {}
        raw_headers = hdr_data[0][1] if isinstance(hdr_data[0], tuple) else b""
        msg = email.message_from_bytes(raw_headers)
        return {
            "uid": uid.decode(),
            "from": MailClient._decode_header(msg.get("From", "")),
            "to": MailClient._decode_header(msg.get("To", "")),
            "subject": MailClient._decode_header(msg.get("Subject", "")),
            "date": msg.get("Date", ""),
            "message_id": msg.get("Message-ID", ""),
        }

    # -----------------------------------------------------------------------
    # Public API
    # -----------------------------------------------------------------------

    def send(
        self,
        to: str | list[str],
        subject: str,
        body: str,
        html: str | None = None,
        cc: str | list[str] | None = None,
        bcc: str | list[str] | None = None,
    ) -> dict:
        """Send an email via SMTP STARTTLS."""
        self._check_send()

        if isinstance(to, str):
            to = [to]
        if isinstance(cc, str):
            cc = [cc]
        if isinstance(bcc, str):
            bcc = [bcc]

        recipients = list(to)
        if cc:
            recipients += cc
        if bcc:
            recipients += bcc

        msg = MIMEMultipart("alternative")
        msg["From"] = self._from
        msg["To"] = ", ".join(to)
        if cc:
            msg["Cc"] = ", ".join(cc)
        msg["Subject"] = subject
        msg["Date"] = formatdate(localtime=True)
        msg["Message-ID"] = make_msgid()

        msg.attach(MIMEText(body, "plain", "utf-8"))
        if html:
            msg.attach(MIMEText(html, "html", "utf-8"))

        import ssl as _ssl
        ctx = _ssl.create_default_context()
        with smtplib.SMTP(self._smtp_host, self._smtp_port) as srv:
            srv.ehlo()
            srv.starttls(context=ctx)
            srv.ehlo()
            srv.login(self._user, self._app_key)
            srv.sendmail(self._from, recipients, msg.as_bytes())

        return {
            "ok": True,
            "to": to,
            "subject": subject,
            "message_id": msg["Message-ID"],
        }

    def list_messages(
        self,
        folder: str | None = None,
        limit: int | None = None,
        unseen_only: bool = False,
    ) -> list[dict]:
        """List messages in a folder (newest first)."""
        self._check_read()
        folder = self._folder(folder)
        limit = limit if limit is not None else self._max_results

        imap = self._imap_connect()
        try:
            imap.select(folder, readonly=True)
            criteria = "UNSEEN" if unseen_only else "ALL"
            uids = self._uid_list(imap, criteria)
            uids = list(reversed(uids))[:limit]
            results: list[dict] = []
            for uid in uids:
                envelope = self._fetch_envelope(imap, uid)
                if envelope:
                    results.append(envelope)
        finally:
            imap.logout()

        return results

    def read_message(self, uid: str, folder: str | None = None) -> dict:
        """Fetch a complete message by UID."""
        self._check_read()
        folder = self._folder(folder)

        imap = self._imap_connect()
        try:
            imap.select(folder, readonly=True)
            _, data = imap.uid("fetch", uid.encode(), "(RFC822)")
        finally:
            imap.logout()

        if not data or data[0] is None:
            raise MailError(f"Message UID {uid} not found in {folder}")

        raw = data[0][1] if isinstance(data[0], tuple) else data[0]
        msg = email.message_from_bytes(raw)

        body_plain = ""
        body_html = ""

        if msg.is_multipart():
            for part in msg.walk():
                ct = part.get_content_type()
                if ct == "text/plain" and not body_plain:
                    payload = part.get_payload(decode=True)
                    charset = part.get_content_charset() or "utf-8"
                    body_plain = payload.decode(charset, errors="replace") if payload else ""
                elif ct == "text/html" and not body_html:
                    payload = part.get_payload(decode=True)
                    charset = part.get_content_charset() or "utf-8"
                    body_html = payload.decode(charset, errors="replace") if payload else ""
        else:
            payload = msg.get_payload(decode=True)
            charset = msg.get_content_charset() or "utf-8"
            if msg.get_content_type() == "text/html":
                body_html = payload.decode(charset, errors="replace") if payload else ""
            else:
                body_plain = payload.decode(charset, errors="replace") if payload else ""

        return {
            "uid": uid,
            "from": self._decode_header(msg.get("From", "")),
            "to": self._decode_header(msg.get("To", "")),
            "cc": self._decode_header(msg.get("Cc", "")),
            "subject": self._decode_header(msg.get("Subject", "")),
            "date": msg.get("Date", ""),
            "message_id": msg.get("Message-ID", ""),
            "body": body_plain,
            "body_html": body_html,
        }

    def search_messages(
        self,
        query: str | None = None,
        from_addr: str | None = None,
        subject: str | None = None,
        since: str | None = None,
        before: str | None = None,
        unseen_only: bool = False,
        folder: str | None = None,
        limit: int | None = None,
    ) -> list[dict]:
        """Search messages using IMAP SEARCH criteria."""
        self._check_search()
        folder = self._folder(folder)
        limit = limit if limit is not None else self._max_results

        criteria_parts: list[str] = []

        if unseen_only:
            criteria_parts.append("UNSEEN")
        if from_addr:
            criteria_parts.append(f'FROM "{from_addr}"')
        if subject:
            criteria_parts.append(f'SUBJECT "{subject}"')
        if since:
            criteria_parts.append(f"SINCE {since}")
        if before:
            criteria_parts.append(f"BEFORE {before}")
        if query:
            criteria_parts.append(f'TEXT "{query}"')

        criteria = " ".join(criteria_parts) if criteria_parts else "ALL"

        imap = self._imap_connect()
        try:
            imap.select(folder, readonly=True)
            uids = self._uid_list(imap, criteria)
            uids = list(reversed(uids))[:limit]
            results: list[dict] = []
            for uid in uids:
                envelope = self._fetch_envelope(imap, uid)
                if envelope:
                    results.append(envelope)
        finally:
            imap.logout()

        return results

    def move_message(
        self, uid: str, target_folder: str, folder: str | None = None
    ) -> bool:
        """Move a message from folder to target_folder (requires allow_delete)."""
        self._check_delete()
        folder = self._folder(folder)

        imap = self._imap_connect()
        try:
            imap.select(folder)
            # Try MOVE extension first
            if "MOVE" in imap.capabilities:
                imap.uid("move", uid.encode(), target_folder)
            else:
                # Fallback: COPY then delete
                imap.uid("copy", uid.encode(), target_folder)
                imap.uid("store", uid.encode(), "+FLAGS", r"(\Deleted)")
                imap.expunge()
        finally:
            imap.logout()

        return True

    def mark_read(self, uid: str, folder: str | None = None) -> bool:
        """Mark a message as read."""
        self._check_read()
        folder = self._folder(folder)

        imap = self._imap_connect()
        try:
            imap.select(folder)
            imap.uid("store", uid.encode(), "+FLAGS", r"(\Seen)")
        finally:
            imap.logout()

        return True

    def mark_unread(self, uid: str, folder: str | None = None) -> bool:
        """Mark a message as unread."""
        self._check_read()
        folder = self._folder(folder)

        imap = self._imap_connect()
        try:
            imap.select(folder)
            imap.uid("store", uid.encode(), "-FLAGS", r"(\Seen)")
        finally:
            imap.logout()

        return True

    def delete_message(self, uid: str, folder: str | None = None) -> bool:
        """Permanently delete a message (requires allow_delete)."""
        self._check_delete()
        folder = self._folder(folder)

        imap = self._imap_connect()
        try:
            imap.select(folder)
            imap.uid("store", uid.encode(), "+FLAGS", r"(\Deleted)")
            imap.expunge()
        finally:
            imap.logout()

        return True

    def list_folders(self) -> list[str]:
        """List all IMAP folders."""
        self._check_read()

        imap = self._imap_connect()
        try:
            _, folders_raw = imap.list()
        finally:
            imap.logout()

        folders: list[str] = []
        for item in folders_raw:
            if item is None:
                continue
            if isinstance(item, bytes):
                decoded = item.decode("utf-8", errors="replace")
            else:
                decoded = str(item)
            # Extract folder name after the last delimiter
            parts = decoded.rsplit('"."', 1)
            if len(parts) == 2:
                folders.append(parts[1].strip().strip('"'))
            else:
                # Try space delimiter
                parts2 = decoded.rsplit(" ", 1)
                folders.append(parts2[-1].strip().strip('"'))

        return folders

    def get_quota(self) -> dict:
        """Get IMAP quota if server supports GETQUOTAROOT."""
        imap = self._imap_connect()
        try:
            # Check for QUOTA capability
            if "QUOTA" not in (cap.upper() for cap in imap.capabilities):
                return {"supported": False, "message": "Server does not advertise QUOTA capability"}
            typ, quota_data = imap.getquotaroot("INBOX")
            if typ != "OK":
                return {"supported": False, "message": "GETQUOTAROOT failed"}
            # Parse quota response
            result: dict = {"supported": True, "raw": []}
            for item in quota_data:
                if item:
                    result["raw"].append(
                        item.decode("utf-8", errors="replace")
                        if isinstance(item, bytes)
                        else str(item)
                    )
            return result
        except (imaplib.IMAP4.error, AttributeError) as exc:
            return {"supported": False, "message": str(exc)}
        finally:
            imap.logout()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _print_json(data: object) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def cmd_send(client: MailClient, args: argparse.Namespace) -> None:
    result = client.send(
        to=args.to,
        subject=args.subject,
        body=args.body,
        html=args.html,
        cc=args.cc,
        bcc=args.bcc,
    )
    _print_json(result)


def cmd_list(client: MailClient, args: argparse.Namespace) -> None:
    msgs = client.list_messages(
        folder=args.folder,
        limit=args.limit,
        unseen_only=args.unseen,
    )
    _print_json(msgs)


def cmd_read(client: MailClient, args: argparse.Namespace) -> None:
    msg = client.read_message(uid=args.uid, folder=args.folder)
    _print_json(msg)


def cmd_search(client: MailClient, args: argparse.Namespace) -> None:
    msgs = client.search_messages(
        query=args.query,
        from_addr=args.from_addr,
        subject=args.subject,
        since=args.since,
        before=args.before,
        unseen_only=args.unseen,
        folder=args.folder,
        limit=args.limit,
    )
    _print_json(msgs)


def cmd_move(client: MailClient, args: argparse.Namespace) -> None:
    ok = client.move_message(
        uid=args.uid, target_folder=args.target, folder=args.folder
    )
    _print_json({"ok": ok, "uid": args.uid, "target": args.target})


def cmd_mark_read(client: MailClient, args: argparse.Namespace) -> None:
    ok = client.mark_read(uid=args.uid, folder=args.folder)
    _print_json({"ok": ok, "uid": args.uid, "flag": "\\Seen"})


def cmd_mark_unread(client: MailClient, args: argparse.Namespace) -> None:
    ok = client.mark_unread(uid=args.uid, folder=args.folder)
    _print_json({"ok": ok, "uid": args.uid, "flag": "-\\Seen"})


def cmd_delete(client: MailClient, args: argparse.Namespace) -> None:
    ok = client.delete_message(uid=args.uid, folder=args.folder)
    _print_json({"ok": ok, "uid": args.uid})


def cmd_folders(client: MailClient, _args: argparse.Namespace) -> None:
    _print_json(client.list_folders())


def cmd_quota(client: MailClient, _args: argparse.Namespace) -> None:
    _print_json(client.get_quota())


def cmd_config(_client: MailClient, _args: argparse.Namespace) -> None:
    """Print current effective configuration (no secrets)."""
    cfg = _load_config()
    _print_json(cfg)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mail",
        description="OpenClaw mail-client: IMAP + SMTP via Python stdlib",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # send
    p_send = sub.add_parser("send", help="Send an email")
    p_send.add_argument("--to", nargs="+", required=True, help="Recipient(s)")
    p_send.add_argument("--subject", required=True)
    p_send.add_argument("--body", required=True, help="Plain-text body")
    p_send.add_argument("--html", default=None, help="HTML body (optional)")
    p_send.add_argument("--cc", nargs="+", default=None)
    p_send.add_argument("--bcc", nargs="+", default=None)
    p_send.set_defaults(func=cmd_send)

    # list
    p_list = sub.add_parser("list", help="List messages")
    p_list.add_argument("--folder", default=None)
    p_list.add_argument("--limit", type=int, default=None)
    p_list.add_argument("--unseen", action="store_true", help="Unseen only")
    p_list.set_defaults(func=cmd_list)

    # read
    p_read = sub.add_parser("read", help="Read a message by UID")
    p_read.add_argument("uid", help="Message UID")
    p_read.add_argument("--folder", default=None)
    p_read.set_defaults(func=cmd_read)

    # search
    p_search = sub.add_parser("search", help="Search messages")
    p_search.add_argument("--query", default=None, help="Full-text search")
    p_search.add_argument("--from-addr", dest="from_addr", default=None)
    p_search.add_argument("--subject", default=None)
    p_search.add_argument("--since", default=None, help="Date: DD-Mon-YYYY")
    p_search.add_argument("--before", default=None, help="Date: DD-Mon-YYYY")
    p_search.add_argument("--unseen", action="store_true")
    p_search.add_argument("--folder", default=None)
    p_search.add_argument("--limit", type=int, default=None)
    p_search.set_defaults(func=cmd_search)

    # move
    p_move = sub.add_parser("move", help="Move message to another folder")
    p_move.add_argument("uid", help="Message UID")
    p_move.add_argument("target", help="Target folder name")
    p_move.add_argument("--folder", default=None, help="Source folder")
    p_move.set_defaults(func=cmd_move)

    # mark-read
    p_mr = sub.add_parser("mark-read", help="Mark message as read")
    p_mr.add_argument("uid")
    p_mr.add_argument("--folder", default=None)
    p_mr.set_defaults(func=cmd_mark_read)

    # mark-unread
    p_mu = sub.add_parser("mark-unread", help="Mark message as unread")
    p_mu.add_argument("uid")
    p_mu.add_argument("--folder", default=None)
    p_mu.set_defaults(func=cmd_mark_unread)

    # delete
    p_del = sub.add_parser("delete", help="Delete a message")
    p_del.add_argument("uid")
    p_del.add_argument("--folder", default=None)
    p_del.set_defaults(func=cmd_delete)

    # folders
    p_folders = sub.add_parser("folders", help="List IMAP folders")
    p_folders.set_defaults(func=cmd_folders)

    # quota
    p_quota = sub.add_parser("quota", help="Get mailbox quota")
    p_quota.set_defaults(func=cmd_quota)

    # config
    p_cfg = sub.add_parser("config", help="Show current config (no secrets)")
    p_cfg.set_defaults(func=cmd_config)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        client = MailClient()
        args.func(client, args)
    except PermissionDeniedError as exc:
        print(f"[permission denied] {exc}", file=sys.stderr)
        sys.exit(2)
    except MailError as exc:
        print(f"[mail error] {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nAborted.", file=sys.stderr)
        sys.exit(130)


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
setup.py - Interactive setup wizard for OpenClaw mail-client skill.
Writes credentials to ~/.openclaw/secrets/mail_creds (chmod 600)
and config.json next to this script's parent directory.
"""

import imaplib
import json
import os
import pathlib
import smtplib
import ssl
import sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_DIR / "config.json"
SECRETS_DIR = pathlib.Path.home() / ".openclaw" / "secrets"
CREDS_PATH = SECRETS_DIR / "mail_creds"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def prompt(text: str, default: str = "") -> str:
    """Prompt with optional default."""
    display = f" [{default}]" if default else ""
    try:
        value = input(f"{text}{display}: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(1)
    return value if value else default


def prompt_bool(text: str, default: bool = False) -> bool:
    """Prompt for yes/no."""
    default_str = "y" if default else "n"
    raw = prompt(f"{text} (y/n)", default=default_str).lower()
    return raw in ("y", "yes", "1", "true")


def prompt_int(text: str, default: int) -> int:
    """Prompt for integer."""
    raw = prompt(text, default=str(default))
    try:
        return int(raw)
    except ValueError:
        print(f"  Invalid integer '{raw}', using default {default}")
        return default


def hr(char: str = "-", width: int = 60) -> None:
    print(char * width)


# ---------------------------------------------------------------------------
# Steps
# ---------------------------------------------------------------------------


def step_credentials() -> dict:
    print()
    hr("=")
    print("  Step 1: Mail server credentials")
    hr("=")
    print("  Credentials are stored in:", CREDS_PATH)
    print("  They will be chmod 600 and never committed to git.")
    hr()

    smtp_host = prompt("SMTP host", default="mail.example.com")
    smtp_port = prompt_int("SMTP port (587 for STARTTLS)", default=587)
    imap_host = prompt("IMAP host", default=smtp_host)
    imap_port = prompt_int("IMAP port (993 for SSL)", default=993)
    mail_user = prompt("Mail user (email address)")
    mail_app_key = prompt("App key / password (input visible)")
    mail_from = prompt("From address", default=mail_user)

    return {
        "MAIL_SMTP_HOST": smtp_host,
        "MAIL_SMTP_PORT": str(smtp_port),
        "MAIL_IMAP_HOST": imap_host,
        "MAIL_IMAP_PORT": str(imap_port),
        "MAIL_USER": mail_user,
        "MAIL_APP_KEY": mail_app_key,
        "MAIL_FROM": mail_from,
    }


def step_permissions() -> dict:
    print()
    hr("=")
    print("  Step 2: Capabilities (all disabled by default)")
    hr("=")
    print("  Enable only what the agent should be allowed to do.")
    hr()

    allow_send = prompt_bool("allow_send   - send email via SMTP", default=False)
    allow_read = prompt_bool("allow_read   - read/list messages via IMAP", default=False)
    allow_search = prompt_bool("allow_search - search messages via IMAP SEARCH", default=False)
    allow_delete = prompt_bool("allow_delete - delete/move messages via IMAP", default=False)

    return {
        "allow_send": allow_send,
        "allow_read": allow_read,
        "allow_search": allow_search,
        "allow_delete": allow_delete,
    }


def step_defaults() -> dict:
    print()
    hr("=")
    print("  Step 3: Defaults")
    hr("=")

    default_folder = prompt("Default IMAP folder", default="INBOX")
    max_results = prompt_int("Max messages returned per query", default=20)

    return {
        "default_folder": default_folder,
        "max_results": max_results,
    }


# ---------------------------------------------------------------------------
# Connection tests
# ---------------------------------------------------------------------------


def test_imap(creds: dict) -> bool:
    print("\n  Testing IMAP connection ...", end=" ", flush=True)
    host = creds["MAIL_IMAP_HOST"]
    port = int(creds["MAIL_IMAP_PORT"])
    user = creds["MAIL_USER"]
    app_key = creds["MAIL_APP_KEY"]
    try:
        ctx = ssl.create_default_context()
        imap = imaplib.IMAP4_SSL(host, port, ssl_context=ctx)
        imap.login(user, app_key)
        imap.logout()
        print("OK")
        return True
    except imaplib.IMAP4.error as exc:
        print(f"FAILED\n  IMAP error: {exc}")
        return False
    except OSError as exc:
        print(f"FAILED\n  Connection error: {exc}")
        return False


def test_smtp(creds: dict) -> bool:
    print("  Testing SMTP connection ...", end=" ", flush=True)
    host = creds["MAIL_SMTP_HOST"]
    port = int(creds["MAIL_SMTP_PORT"])
    user = creds["MAIL_USER"]
    app_key = creds["MAIL_APP_KEY"]
    try:
        ctx = ssl.create_default_context()
        with smtplib.SMTP(host, port, timeout=10) as srv:
            srv.ehlo()
            srv.starttls(context=ctx)
            srv.ehlo()
            srv.login(user, app_key)
        print("OK")
        return True
    except smtplib.SMTPException as exc:
        print(f"FAILED\n  SMTP error: {exc}")
        return False
    except OSError as exc:
        print(f"FAILED\n  Connection error: {exc}")
        return False


# ---------------------------------------------------------------------------
# Write outputs
# ---------------------------------------------------------------------------


def write_creds(creds: dict) -> None:
    SECRETS_DIR.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# OpenClaw mail-client credentials",
        "# chmod 600 - never commit this file",
        "",
    ]
    for key, value in creds.items():
        lines.append(f"{key}={value}")
    lines.append("")
    content = "\n".join(lines)

    CREDS_PATH.write_text(content, encoding="utf-8")
    CREDS_PATH.chmod(0o600)
    print(f"\n  Credentials written to: {CREDS_PATH} (chmod 600)")


def write_config(permissions: dict, defaults: dict) -> None:
    config = {
        "allow_send": permissions["allow_send"],
        "allow_read": permissions["allow_read"],
        "allow_search": permissions["allow_search"],
        "allow_delete": permissions["allow_delete"],
        "default_folder": defaults["default_folder"],
        "max_results": defaults["max_results"],
    }
    with open(CONFIG_PATH, "w", encoding="utf-8") as fh:
        json.dump(config, fh, indent=2)
        fh.write("\n")
    print(f"  Config written to:       {CONFIG_PATH}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    print()
    print("=" * 60)
    print("  OpenClaw mail-client - Setup Wizard")
    print("=" * 60)

    creds = step_credentials()
    permissions = step_permissions()
    defaults = step_defaults()

    print()
    hr("=")
    print("  Running connection tests")
    hr("=")

    imap_ok = test_imap(creds)
    smtp_ok = test_smtp(creds) if permissions["allow_send"] else True

    if not imap_ok:
        print("\n  Warning: IMAP test failed. Check host/port/credentials.")
        proceed = prompt_bool("Continue and save credentials anyway", default=False)
        if not proceed:
            print("  Setup aborted.")
            sys.exit(1)

    if not smtp_ok:
        print("\n  Warning: SMTP test failed. Check host/port/credentials.")
        proceed = prompt_bool("Continue and save credentials anyway", default=False)
        if not proceed:
            print("  Setup aborted.")
            sys.exit(1)

    print()
    hr("=")
    print("  Writing files")
    hr("=")

    write_creds(creds)
    write_config(permissions, defaults)

    print()
    hr("=")
    print("  Setup complete!")
    print("  Run  python3 scripts/init.py  to validate all capabilities.")
    hr("=")
    print()


if __name__ == "__main__":
    main()
```

