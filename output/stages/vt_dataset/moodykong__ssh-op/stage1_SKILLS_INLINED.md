---
name: ssh-op
description: Use the ssh-op helper script to load an SSH private key from 1Password (op) into an in-memory ssh-agent and then run ssh. Use when connecting to hosts that require the 1Password-managed key, troubleshooting ssh-op, or onboarding a new machine by configuring the 1Password vault/item and adding SSH host aliases to ~/.ssh/config.
---

# ssh-op

`ssh-op` is a wrapper around `ssh` that:

- ensures an `ssh-agent` exists for the current shell
- loads an SSH key from 1Password via `op read ... | ssh-add -`
- then `exec`s `ssh` with your arguments

## Prerequisites

Fail-fast checks you can run:

```bash
command -v op ssh ssh-agent ssh-add
op whoami
```

If `op whoami` fails:

- Sign in to 1Password CLI (desktop integration / account sign-in), **or**
- If using a service account flow, ensure `OP_SERVICE_ACCOUNT_TOKEN` is set.

## Configuration (portable)

Machine-specific config lives alongside the skill:

- Example (do not edit): `~/.openclaw/skills/ssh-op/config.env.example`
- Real (machine-specific): `~/.openclaw/skills/ssh-op/config.env`

Required keys:

- `SSH_OP_VAULT_NAME` — 1Password vault containing the key
- `SSH_OP_ITEM_TITLE` — 1Password item title

Optional keys:

- `SSH_OP_KEY_FIELD` — defaults to `private key`
- `SSH_OP_KEY_FINGERPRINT_SHA256` — if set, skip re-loading when already in `ssh-agent`
- `SSH_OP_HOSTS_FILE` — defaults to `hosts.conf` (ssh config snippet filename)

SSH host entries (optional) live in:

- `~/.openclaw/skills/ssh-op/hosts.conf`

## Initialization / installation / onboarding

### Preferred (chat-first)

Because the primary interface is chat (Telegram), the preferred onboarding flow is:

1. Ask Boss the required questions in chat.
2. Write the real config file: `config.env`.
3. Run a smoke test (e.g. `ssh-op --help` and a safe `ssh-op -T <alias>`).

### Optional (terminal)

If you are running in a real terminal, you can use the interactive onboarding script:

```bash
~/.openclaw/skills/ssh-op/scripts/onboard.sh
```

(If you want a step-by-step runbook, see `references/onboarding.md`.)

### 1) Put the executable on PATH

Canonical executable lives inside the skill:

- `~/.openclaw/skills/ssh-op/scripts/ssh-op`

For convenience, create a symlink:

```bash
mkdir -p ~/.local/bin
ln -sf ~/.openclaw/skills/ssh-op/scripts/ssh-op ~/.local/bin/ssh-op
```

### 2) Configure which key to load

Run onboarding to populate the real config:

```bash
~/.openclaw/skills/ssh-op/scripts/onboard.sh
```

(Or edit `config.env` manually and set `SSH_OP_VAULT_NAME` / `SSH_OP_ITEM_TITLE`.)

Then validate:

```bash
ssh-op --help
# try a safe ssh command (or any host alias you have configured)
ssh-op -T <host-alias>
```

### 3) (Optional) Manage ~/.ssh/config host aliases

1. Put desired `Host` entries in `hosts.conf`
2. Apply them idempotently (adds/updates a managed block):

```bash
~/.openclaw/skills/ssh-op/scripts/ensure_ssh_config.py
```

This will update `~/.ssh/config` between:

- `# BEGIN ssh-op (managed)`
- `# END ssh-op (managed)`

## Usage

```bash
ssh-op <ssh-args...>
```

Examples:

```bash
ssh-op my-host-alias
ssh-op -T my-host-alias
ssh-op -L 8080:localhost:8080 my-host-alias
```

## Notes / behavior

- No private key is written to disk.
- `ssh-agent` lifetime is tied to the current shell unless you export `SSH_AUTH_SOCK` / `SSH_AGENT_PID`.

## Executables / bin placement

- Keep the canonical executable in the skill folder (`scripts/ssh-op`).
- Use a symlink (e.g. `~/.local/bin/ssh-op`) for convenience.

## [Additional Markdown]

### references/onboarding.md

# ssh-op onboarding (runbook)

This file is a runbook for onboarding. Follow it manually (or implement an interactive script later).

1) Prereqs
- `op whoami`
- `command -v ssh ssh-agent ssh-add`

2) Choose key source (1Password)
- Set in `../config.env`:
  - `SSH_OP_VAULT_NAME`
  - `SSH_OP_ITEM_TITLE`
  - `SSH_OP_KEY_FIELD` (default: `private key`)
  - optional `SSH_OP_KEY_FINGERPRINT_SHA256`

3) Validate
- Run: `../scripts/ssh-op --help`
- Run a connection test: `ssh-op <your-alias> -T` (or any safe ssh args)

4) Optional: manage ~/.ssh/config
- Put Host entries in `../hosts.conf`
- Run: `../scripts/ensure_ssh_config.py`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moodykong",
  "slug": "ssh-op",
  "displayName": "SSH OP",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771765694624,
    "commit": "https://github.com/openclaw/skills/commit/fb37f5c0aadcbe752020eeea25be96a36378c4fb"
  },
  "history": []
}
```

### config.env

```env
# ssh-op config (machine-specific)
# Keep this file alongside the skill.

# 1Password location of the SSH private key
SSH_OP_VAULT_NAME=""
SSH_OP_ITEM_TITLE=""
SSH_OP_KEY_FIELD="private key"

# Optional: if set, ssh-op will skip re-loading when this fingerprint is already in ssh-agent
# Example format (from `ssh-add -l`): SHA256:abc123...
SSH_OP_KEY_FINGERPRINT_SHA256=""

# Optional: ssh config snippet file to manage
SSH_OP_HOSTS_FILE="hosts.conf"
```

### scripts/ensure_ssh_config.py

```python
#!/usr/bin/env python3
"""Ensure ~/.ssh/config contains a managed ssh-op block.

Reads:
  - skill-local config.env (SSH_OP_HOSTS_FILE)
  - hosts.conf (ssh config snippet)

Writes:
  - ~/.ssh/config (creates if missing)

The managed block is delimited by markers so it can be updated idempotently.
"""

from __future__ import annotations

import re
from pathlib import Path

BEGIN = "# BEGIN ssh-op (managed)"
END = "# END ssh-op (managed)"


def read_env(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if not path.exists():
        return out
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        out[k] = v
    return out


def main() -> int:
    skill_dir = Path(__file__).resolve().parent.parent
    cfg = read_env(skill_dir / "config.env")
    hosts_file = cfg.get("SSH_OP_HOSTS_FILE", "hosts.conf")
    snippet_path = (skill_dir / hosts_file).resolve()

    if not snippet_path.exists():
        raise SystemExit(f"hosts snippet not found: {snippet_path}")

    snippet = snippet_path.read_text(encoding="utf-8").rstrip() + "\n"

    ssh_dir = Path.home() / ".ssh"
    ssh_dir.mkdir(parents=True, exist_ok=True)
    config_path = ssh_dir / "config"

    existing = ""
    if config_path.exists():
        existing = config_path.read_text(encoding="utf-8")

    block = f"{BEGIN}\n{snippet}{END}\n"

    pattern = re.compile(rf"(?ms)^\Q{BEGIN}\E\n.*?^\Q{END}\E\n")
    if pattern.search(existing):
        updated = pattern.sub(block, existing)
    else:
        updated = existing
        if updated and not updated.endswith("\n"):
            updated += "\n"
        updated += "\n" + block

    config_path.write_text(updated, encoding="utf-8")
    print(str(config_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/onboard.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_PATH="$(readlink -f "${BASH_SOURCE[0]}")"
SCRIPT_DIR="$(cd -- "$(dirname -- "$SCRIPT_PATH")" && pwd)"
SKILL_DIR="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
CFG_EXAMPLE="${SKILL_DIR}/config.env.example"
CFG_REAL="${SKILL_DIR}/config.env"

have() { command -v "$1" >/dev/null 2>&1; }
fail() { echo "ssh-op onboarding: $*" >&2; exit 1; }

prereqs() {
  have op || fail "missing op"
  have ssh || fail "missing ssh"
  have ssh-agent || fail "missing ssh-agent"
  have ssh-add || fail "missing ssh-add"
  op whoami >/dev/null 2>&1 || fail "op not authenticated (run: op whoami). If using service accounts, ensure OP_SERVICE_ACCOUNT_TOKEN is set."
}

write_real_config() {
  local vault="$1"
  local item="$2"
  local field="$3"
  local fp="$4"
  [[ -f "$CFG_EXAMPLE" ]] || fail "missing example config: $CFG_EXAMPLE"

  cat > "$CFG_REAL" <<EOF
# ssh-op config (machine-specific)
# Example file: ${CFG_EXAMPLE}

SSH_OP_VAULT_NAME="${vault}"
SSH_OP_ITEM_TITLE="${item}"
SSH_OP_KEY_FIELD="${field}"
SSH_OP_KEY_FINGERPRINT_SHA256="${fp}"

SSH_OP_HOSTS_FILE="hosts.conf"
EOF
  echo "Wrote: $CFG_REAL"
}

main() {
  prereqs

  echo "Using example config: $CFG_EXAMPLE"
  echo "Writing real config:   $CFG_REAL"
  echo

  read -r -p "1Password vault name: " vault
  read -r -p "1Password item title: " item
  read -r -p "Key field name [private key]: " field
  field="${field:-private key}"

  echo
  echo "Optional: fingerprint from 'ssh-add -l' (SHA256:...)" 
  read -r -p "Fingerprint (leave blank to always load): " fp

  echo
  echo "About to set:" 
  echo "  SSH_OP_VAULT_NAME=\"$vault\""
  echo "  SSH_OP_ITEM_TITLE=\"$item\""
  echo "  SSH_OP_KEY_FIELD=\"$field\""
  echo "  SSH_OP_KEY_FINGERPRINT_SHA256=\"$fp\""
  read -r -p "Confirm? [y/N]: " ok
  [[ "$ok" =~ ^[Yy]$ ]] || fail "aborted"

  write_real_config "$vault" "$item" "$field" "$fp"

  echo "\nNext: ensure ssh-op is on PATH (optional):"
  echo "  mkdir -p ~/.local/bin && ln -sf ~/.openclaw/skills/ssh-op/scripts/ssh-op ~/.local/bin/ssh-op"

  echo "\nTest (will prompt for host alias):"
  echo "  ssh-op -T <host-alias>"

  echo "\nOptional: put Host entries into ${SKILL_DIR}/hosts.conf and run:"
  echo "  ${SKILL_DIR}/scripts/ensure_ssh_config.py"
}

main "$@"
```

