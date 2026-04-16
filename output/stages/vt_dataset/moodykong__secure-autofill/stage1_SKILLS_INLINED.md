---
name: secure-autofill
description: 1Password-backed credential filling via vault_suggest/vault_fill (plugin tools).
homepage: https://github.com/openclaw/openclaw
metadata:
  openclaw:
    emoji: "🔐"
---

# secure-autofill 🔐

This skill documents how to use the **secure-autofill** plugin tools:

- `vault_suggest` — find likely 1Password items
- `vault_fill` — fill browser DOM fields with secrets (agent never sees credentials)

## Architecture

**Agent orchestrates; plugin handles secrets.** The agent provides element refs from `browser.snapshot`; the plugin types secrets into the page.

## Prerequisites

- Tools available (if tool allowlists are in use): `vault_suggest`, `vault_fill`
- A working non-headless Chrome on WSL (many sites block headless)
- Gateway environment has required env vars

Concrete checks:

```bash
command -v google-chrome || command -v google-chrome-stable
```

## Configuration (portable)

Machine-specific environment should NOT be hardcoded in this document.

- Example (do not edit): `~/.openclaw/skills/secure-autofill/config.env.example`
- Real (machine-specific): `~/.openclaw/skills/secure-autofill/config.env`
- Gateway env file (recommended destination): `~/.config/openclaw/env`

Typical keys:

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `OP_SERVICE_ACCOUNT_TOKEN` (do not commit; do not paste into chat)

## Initialization / installation / onboarding (WSL)

### Preferred (chat-first)

Because the primary interface is chat (Telegram), the preferred onboarding flow is:

1. Ask Boss which values to set (DISPLAY, WAYLAND_DISPLAY, whether to set OP_SERVICE_ACCOUNT_TOKEN).
2. Write/update the real skill-local env file: `config.env`.
3. Optionally update the gateway env file (`~/.config/openclaw/env`) with per-key confirmation.
4. If applicable, detect whether `openclaw-gateway` is managed by `systemctl --user` and offer to restart.

### Optional (terminal)

If you are running in a real terminal, you can use the interactive onboarding script:

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

### 1) Install Google Chrome (.deb)

Ubuntu 22.04 moved Chromium to snap which doesn't work well in WSL. Install Chrome directly:

```bash
# Add Google apt source
wget -qO- https://dl.google.com/linux/linux_signing_key.pub \
  | sudo gpg --dearmor -o /usr/share/keyrings/google-linux-signing-keyring.gpg

echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-linux-signing-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" \
  | sudo tee /etc/apt/sources.list.d/google-chrome.list

# Install
sudo apt update && sudo apt install -y google-chrome-stable
```

### 2) Configure gateway environment (non-headless + 1Password token)

1. Create/update `~/.config/openclaw/env`.
2. Run onboarding to generate the real env file (skill-local):

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

3. Copy the needed variables from the skill-local `config.env` into the gateway env file (`~/.config/openclaw/env`).
4. Ensure the gateway service loads the env file:

```bash
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/override.conf << 'EOF'
[Service]
EnvironmentFile=%h/.config/openclaw/env
EOF

systemctl --user daemon-reload
systemctl --user restart openclaw-gateway
```

### 3) Tool allowlist (if configured)

In `~/.openclaw/openclaw.json`, add:

```json
"tools": {
  "alsoAllow": ["vault_fill", "vault_suggest"]
}
```

## Tools

- `vault_suggest` — list 1Password items (to find available credentials)
- `vault_fill` — fill DOM fields with secrets (agent provides refs, plugin types secrets)

## `vault_fill` API

```ts
vault_fill({
  item_title: "X",              // 1Password item title
  fields: {
    username: { ref: "e3" },    // field type → DOM ref
    password: { ref: "e5" },
    otp: { ref: "e7" }          // optional
  },
  retry_mode: "simple",         // "simple" | "next_candidate" | "reset"
  targetId: "..."               // from browser snapshot
})

// Returns:
{
  ok: true,
  filled: ["username", "password"],
  item_title: "X",
  has_more_candidates: false
}
```

## Field types

- `username` → 1Password "username" field
- `password` → 1Password "password" field
- `email` → 1Password "email" field (falls back to username)
- `otp` → 1Password TOTP (fresh code)

## Retry modes

- `simple` — same credentials, same refs (use after dismissing a blocker)
- `next_candidate` — try next matching 1Password item (wrong credentials)
- `reset` — clear retry state and start fresh

## Timing note

**Always wait ~1 second after `vault_fill` before clicking submit.**

The plugin uses async CLI calls which take a moment to complete typing.

```text
vault_fill(...)  // returns immediately
wait 1000ms      // let typing complete
click submit
```

## Login workflow (agent-driven)

```text
1. Navigate to login page
2. Loop until logged in or max retries:
   a. snapshot → identify page state
   b. If obstacle (cookie banner, popup, passkey error):
      - Dismiss it
      - Continue loop
   c. If credential field found:
      - Build field mapping from snapshot refs
      - Call vault_fill with mapping
      - Click submit button
      - Continue loop
   d. If logged in:
      - Done!
   e. If error:
      - Decide: retry_mode="simple" or "next_candidate"
      - Continue loop
```

## X.com example

```text
Agent: navigate to x.com/i/flow/login
Agent: snapshot
       → textbox "Phone, email, or username" [ref=e3]
       → button "Next" [ref=e4]
Agent: vault_fill({ item_title: "X", fields: { username: { ref: "e3" } }, targetId })
Agent: click e4 (Next button)
Agent: wait, snapshot
       → button "Next" [ref=e1]  (passkey error dialog)
Agent: click e1 (dismiss)
Agent: wait, snapshot
       → textbox "Password" [ref=e3]
       → button "Log in" [ref=e6]
Agent: vault_fill({ item_title: "X", fields: { password: { ref: "e3" } }, targetId })
Agent: click e6 (Log in)
Agent: wait, snapshot
       → textbox "Enter code" [ref=e4]
       → button "Next" [ref=e7]
Agent: vault_fill({ item_title: "X", fields: { otp: { ref: "e4" } }, targetId })
Agent: click e7 (Next)
Agent: wait, snapshot → home feed visible → Done!
```

## MFA handling

- TOTP: use `vault_fill(otp)`
- SMS/Email: ask user for the code; type it; click Next
- Push: tell user to approve; wait; continue

## Executables / bin placement

This skill is documentation for plugin tools; it does not ship a standalone executable.
Helper scripts (like onboarding) live inside the skill folder under `scripts/`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moodykong",
  "slug": "secure-autofill",
  "displayName": "Secure Autofill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771740201437,
    "commit": "https://github.com/openclaw/skills/commit/d9088e8b9dd574d0a94b7a11a4ccd41cf31d2a45"
  },
  "history": []
}
```

### config.env

```env
# secure-autofill (machine-specific env template)
#
# Copy the relevant variables into the gateway env file (commonly: ~/.config/openclaw/env)
# and restart the gateway so it picks them up.

# Non-headless browser display settings for WSLg / GUI Chrome
DISPLAY=":0"
WAYLAND_DISPLAY="wayland-0"

# 1Password service account token (DO NOT COMMIT)
# OP_SERVICE_ACCOUNT_TOKEN="ops_..."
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
GATEWAY_ENV="${HOME}/.config/openclaw/env"

fail() { echo "secure-autofill onboarding: $*" >&2; exit 1; }

have() { command -v "$1" >/dev/null 2>&1; }

has_systemd_gateway() {
  command -v systemctl >/dev/null 2>&1 || return 1
  systemctl --user status openclaw-gateway --no-pager >/dev/null 2>&1
}

get_kv() {
  # get_kv <file> <KEY>
  local file="$1" key="$2"
  [[ -f "$file" ]] || return 1
  # Support: KEY=value or KEY="value"; first match wins
  local line
  line="$(grep -E "^${key}=" "$file" | head -n 1 || true)"
  [[ -n "$line" ]] || return 1
  echo "${line#*=}" | sed -E 's/^"(.*)"$/\1/; s/^\x27(.*)\x27$/\1/'
}

set_kv() {
  # set_kv <file> <KEY> <VALUE>
  local file="$1" key="$2" val="$3"
  mkdir -p "$(dirname "$file")"
  touch "$file"

  if grep -qE "^${key}=" "$file"; then
    # replace first occurrence
    # shellcheck disable=SC2016
    sed -i -E "0,/^${key}=.*/s//${key}=\"${val//\"/\\\"}\"/" "$file"
  else
    printf '%s="%s"\n' "$key" "$val" >> "$file"
  fi
}

prompt_apply_key() {
  # prompt_apply_key <KEY> <NEWVAL> <MASK>
  local key="$1" newval="$2" mask="$3"
  local cur=""

  if [[ -f "$GATEWAY_ENV" ]]; then
    cur="$(get_kv "$GATEWAY_ENV" "$key" || true)"
  fi

  if [[ -n "$cur" ]]; then
    echo
    if [[ "$mask" == "1" ]]; then
      echo "$key already exists in $GATEWAY_ENV"
      echo "  current: <set>"
      echo "  new:     <set>"
    else
      echo "$key already exists in $GATEWAY_ENV"
      echo "  current: $cur"
      echo "  new:     $newval"
    fi
    read -r -p "Override? [y/N]: " ok
    [[ "$ok" =~ ^[Yy]$ ]] || return 0
  else
    echo
    if [[ "$mask" == "1" ]]; then
      echo "$key is not set in $GATEWAY_ENV; add it? (value: <set>)"
    else
      echo "$key is not set in $GATEWAY_ENV; add it? (value: $newval)"
    fi
    read -r -p "Add? [y/N]: " ok
    [[ "$ok" =~ ^[Yy]$ ]] || return 0
  fi

  set_kv "$GATEWAY_ENV" "$key" "$newval"
}

write_skill_local_env() {
  local disp="$1" wdisp="$2" token="$3"

  {
    echo "# secure-autofill env (machine-specific)"
    echo "# Example file: ${CFG_EXAMPLE}"
    echo ""
    echo "DISPLAY=\"${disp}\""
    echo "WAYLAND_DISPLAY=\"${wdisp}\""
    if [[ -n "$token" ]]; then
      echo "OP_SERVICE_ACCOUNT_TOKEN=\"${token}\""
    fi
  } > "$CFG_REAL"
}

main() {
  [[ -f "$CFG_EXAMPLE" ]] || fail "missing example: $CFG_EXAMPLE"

  echo "This will:"
  echo "  1) Write skill-local env values to: $CFG_REAL"
  echo "  2) Optionally update gateway env file: $GATEWAY_ENV"
  echo "Example (untouched): $CFG_EXAMPLE"
  echo

  read -r -p "DISPLAY [:0]: " disp
  disp="${disp:-:0}"
  read -r -p "WAYLAND_DISPLAY [wayland-0]: " wdisp
  wdisp="${wdisp:-wayland-0}"

  echo
  echo "OP_SERVICE_ACCOUNT_TOKEN is optional if you use 1Password desktop integration."
  read -r -p "OP_SERVICE_ACCOUNT_TOKEN (leave blank to skip): " token

  echo
  echo "About to write skill-local env:" 
  echo "  DISPLAY=\"$disp\""
  echo "  WAYLAND_DISPLAY=\"$wdisp\""
  if [[ -n "$token" ]]; then
    echo "  OP_SERVICE_ACCOUNT_TOKEN=<set>"
  else
    echo "  OP_SERVICE_ACCOUNT_TOKEN=<empty>"
  fi
  read -r -p "Confirm? [y/N]: " ok
  [[ "$ok" =~ ^[Yy]$ ]] || fail "aborted"

  write_skill_local_env "$disp" "$wdisp" "$token"
  echo "Wrote: $CFG_REAL"

  echo
  read -r -p "Update gateway env file ($GATEWAY_ENV)? [y/N]: " doenv
  if [[ "$doenv" =~ ^[Yy]$ ]]; then
    echo "Ensuring: $GATEWAY_ENV"
    mkdir -p "$(dirname "$GATEWAY_ENV")"
    touch "$GATEWAY_ENV"

    prompt_apply_key "DISPLAY" "$disp" 0
    prompt_apply_key "WAYLAND_DISPLAY" "$wdisp" 0
    if [[ -n "$token" ]]; then
      prompt_apply_key "OP_SERVICE_ACCOUNT_TOKEN" "$token" 1
    fi

    echo
    echo "Updated: $GATEWAY_ENV"
  else
    echo "Skipped gateway env update."
  fi

  echo
  if has_systemd_gateway; then
    read -r -p "Restart openclaw-gateway now (systemd --user)? [y/N]: " r
    if [[ "$r" =~ ^[Yy]$ ]]; then
      systemctl --user restart openclaw-gateway
      echo "Restarted openclaw-gateway."
    else
      echo "Skipped restart."
    fi
  else
    echo "systemd user service openclaw-gateway not detected."
    echo "If needed, restart the gateway using whatever method you use on this machine."
  fi
}

main "$@"
```

