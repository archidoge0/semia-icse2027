---
name: proton-bridge-email
description: Send email through Proton Mail Bridge (localhost SMTP) using age-encrypted credentials. Use when setting up Proton Bridge for an agent mailbox, encrypting Bridge credentials (no 1Password), or sending automated emails (daily reports, alerts) via Proton Bridge.
---

# Proton Bridge Email (age-encrypted)

Authored by **Boilermolt + Boiler (Chris)**.

Use Proton Mail Bridge for local SMTP/IMAP and keep credentials encrypted at rest with `age`.

## What this skill provides
- A minimal SMTP sender: `scripts/send_email.py`
- A helper to encrypt the Bridge env file: `scripts/encrypt_env.sh`
- Setup notes: `references/proton-bridge-setup.md`

## Expected local secret location
This skill assumes the encrypted env file is at:
- `~/clawd/secrets/proton.env.age`

And your age identity is at:
- `~/.config/age/keys.txt`

The encrypted file should contain at least:
- `PROTON_EMAIL`
- `PROTON_BRIDGE_USER`
- `PROTON_BRIDGE_PASS` (Bridge “Use this password”, not your Proton web password)
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURITY`

## Quick start

1) Set up Proton Bridge (Linux) → see `references/proton-bridge-setup.md`.
2) Create a temporary plaintext env file (e.g., `/tmp/proton.env`), then encrypt it:

```bash
bash scripts/encrypt_env.sh /tmp/proton.env <age-public-key>
```

3) Send a test email:

```bash
python3 scripts/send_email.py \
  --to you@example.com \
  --subject "Test" \
  --body "Sent via Proton Bridge."
```

## Notes / gotchas
- Bridge typically uses a local/self-signed cert for TLS on localhost. The sender script allows it.
- Bridge must be running for localhost SMTP to work.
- Do not commit or share secrets; only share the `.age` encrypted file if you intend to.

## [Additional Markdown]

### references/proton-bridge-setup.md

# Proton Mail Bridge setup (Linux)

This skill assumes you want local IMAP/SMTP for automation.

## Install

Proton distributes Bridge installers on their site (often a .deb for Debian/Ubuntu).

- Download: https://proton.me/mail/bridge
- Install (Deb/Ubuntu):

```bash
cd ~/Downloads
sudo apt install ./protonmail-bridge_*.deb
sudo apt -f install
```

## Configure

1) Launch Bridge.
2) Sign in.
3) Open the “IMAP/SMTP” connection details.
4) Record:
- IMAP Host/Port + Security
- SMTP Host/Port + Security
- Username (can be the email address)
- **Bridge password** (“Use this password”) — do not store your main Proton password.

## Encrypted config format

Store these keys in a plaintext file (temporarily), then encrypt:

```ini
PROTON_EMAIL=boilermolt@proton.me
PROTON_BRIDGE_USER=boilermolt@proton.me
PROTON_BRIDGE_PASS=... (bridge password)
IMAP_HOST=127.0.0.1
IMAP_PORT=1143
IMAP_SECURITY=STARTTLS
SMTP_HOST=127.0.0.1
SMTP_PORT=1025
SMTP_SECURITY=STARTTLS
```

Then encrypt with `scripts/encrypt_env.sh`.

## Runtime requirement

Bridge must be running for localhost IMAP/SMTP to work.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "boilerrat",
  "slug": "protom-bridge-email",
  "displayName": "Proton Bridge Email",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770087902475,
    "commit": "https://github.com/clawdbot/skills/commit/2144a2148abf8183bd786d2be26c8de6f8c1055f"
  },
  "history": []
}
```

### scripts/encrypt_env.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Encrypt a plaintext .env file into ~/clawd/secrets/proton.env.age using age.
# Usage:
#   encrypt_env.sh /path/to/proton.env age1PUBLICKEY...

ENV_FILE="${1:-}"
PUBKEY="${2:-}"

if [[ -z "$ENV_FILE" || -z "$PUBKEY" ]]; then
  echo "Usage: $0 /path/to/proton.env age1PUBLICKEY..." >&2
  exit 2
fi

OUT_DIR="$HOME/clawd/secrets"
OUT_FILE="$OUT_DIR/proton.env.age"

mkdir -p "$OUT_DIR"
chmod 700 "$OUT_DIR" || true

age -r "$PUBKEY" -o "$OUT_FILE" "$ENV_FILE"

echo "Wrote: $OUT_FILE" >&2
```

### scripts/send_email.py

```python
#!/usr/bin/env python3
"""Send an email via Proton Mail Bridge (localhost SMTP), using age-encrypted config.

Encrypted config:
  ~/clawd/secrets/proton.env.age
Age identity:
  ~/.config/age/keys.txt

Config keys supported:
- PROTON_EMAIL
- PROTON_BRIDGE_USER
- PROTON_BRIDGE_PASS
- SMTP_HOST, SMTP_PORT
- SMTP_SECURITY (STARTTLS|SSL|NONE)

Usage:
  send_email.py --to you@example.com --subject "Hi" --body-file /path/body.txt
  send_email.py --to you@example.com --subject "Hi" --body "Hello"
"""

import argparse
import os
import ssl
import subprocess
import smtplib
from email.message import EmailMessage


def decrypt_age(path: str, key_path: str) -> str:
    return subprocess.check_output(["age", "-d", "-i", key_path, path], text=True)


def parse_env(text: str) -> dict:
    conf = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        conf[k.strip()] = v.strip()
    return conf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", required=True)
    ap.add_argument("--subject", required=True)
    body_group = ap.add_mutually_exclusive_group(required=True)
    body_group.add_argument("--body")
    body_group.add_argument("--body-file")
    ap.add_argument("--from")

    args = ap.parse_args()

    enc_path = os.path.expanduser("~/clawd/secrets/proton.env.age")
    key_path = os.path.expanduser("~/.config/age/keys.txt")

    plain = decrypt_age(enc_path, key_path)
    conf = parse_env(plain)

    smtp_host = conf.get("SMTP_HOST", "127.0.0.1")
    smtp_port = int(conf.get("SMTP_PORT", "1025"))
    smtp_user = conf.get("PROTON_BRIDGE_USER") or conf.get("PROTON_EMAIL")
    smtp_pass = conf.get("PROTON_BRIDGE_PASS")
    sec = (conf.get("SMTP_SECURITY") or "").upper()

    from_addr = getattr(args, "from") or conf.get("PROTON_EMAIL") or smtp_user

    if args.body_file:
        with open(args.body_file, "r", encoding="utf-8") as f:
            body = f.read()
    else:
        body = args.body

    msg = EmailMessage()
    msg["From"] = from_addr
    msg["To"] = args.to
    msg["Subject"] = args.subject
    msg.set_content(body)

    # Proton Bridge uses a local cert; for localhost automation we allow it.
    local_ctx = ssl._create_unverified_context()

    if "SSL" in sec and "START" not in sec:
        with smtplib.SMTP_SSL(smtp_host, smtp_port, context=local_ctx, timeout=30) as s:
            if smtp_user and smtp_pass:
                s.login(smtp_user, smtp_pass)
            s.send_message(msg)
    elif "START" in sec:
        with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as s:
            s.ehlo()
            s.starttls(context=local_ctx)
            s.ehlo()
            if smtp_user and smtp_pass:
                s.login(smtp_user, smtp_pass)
            s.send_message(msg)
    else:
        with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as s:
            s.ehlo()
            if smtp_user and smtp_pass:
                s.login(smtp_user, smtp_pass)
            s.send_message(msg)


if __name__ == "__main__":
    main()
```

