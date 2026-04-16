---
name: Bitwarden / Vaultwarden
description: Bitwarden & Vaultwarden password manager integration. Use when storing, retrieving, generating, or managing passwords and credentials. Wraps the Bitwarden CLI (bw) with automatic session management. Works with both official Bitwarden and self-hosted Vaultwarden servers.
homepage: https://github.com/TWhidden/openclaw-skill-bitwarden
metadata:
  clawdbot:
    emoji: "🔐"
    requires:
      env: ["BW_SERVER", "BW_EMAIL", "BW_MASTER_PASSWORD"]
      primaryEnv: "BW_SERVER"
      bins: ["bw", "openssl", "curl"]
      files: ["bw.sh"]
---

# Bitwarden & Vaultwarden

Bitwarden/Vaultwarden CLI (`bw`) wrapper with automatic login, session caching, and convenient commands. Works seamlessly with both official Bitwarden (vault.bitwarden.com) and self-hosted Vaultwarden instances.

## Requirements

- Bitwarden CLI (`bw`) installed: `npm install -g @bitwarden/cli`
- A Bitwarden or Vaultwarden server instance
- Credentials configured (see Configuration below)

## Configuration

Set credentials via environment variables or a credentials file:

```bash
# Environment variables (preferred)
export BW_SERVER="https://vault.bitwarden.com"  # Official Bitwarden
# OR
export BW_SERVER="https://your-vaultwarden-instance.example.com"  # Vaultwarden
export BW_EMAIL="your-email@example.com"
export BW_MASTER_PASSWORD="your-master-password"

# Or use a credentials file (default: secrets/bitwarden.env)
export CREDS_FILE="/path/to/your/bitwarden.env"
```

The credentials file should contain:

```
BW_SERVER=https://vault.bitwarden.com
BW_EMAIL=your-email@example.com
BW_MASTER_PASSWORD=your-master-password
```

## Invocation

```bash
bash skills/bitwarden/bw.sh <command> [args...]
```

## Commands

| Command | Description | Example |
|---------|-------------|---------|
| `register [email] [pass] [name]` | Register new account | `bw.sh register user@example.com pass123 "My Name"` |
| `login` | Login & unlock vault | `bw.sh login` |
| `status` | Show vault status | `bw.sh status` |
| `list [search]` | List/search items | `bw.sh list github` |
| `get <name\|id>` | Get full item JSON | `bw.sh get "GitHub"` |
| `get-password <name\|id>` | Get password only | `bw.sh get-password "GitHub"` |
| `get-username <name\|id>` | Get username only | `bw.sh get-username "GitHub"` |
| `create <name> <user> <pass> [uri] [notes]` | Create login | `bw.sh create "GitHub" user pass https://github.com` |
| `generate [length]` | Generate password | `bw.sh generate 32` |
| `delete <id>` | Delete item | `bw.sh delete <uuid>` |
| `lock` | Lock vault | `bw.sh lock` |

## Workflow

1. First call per session: `bw.sh login` (auto-authenticates from configured credentials)
2. Session token cached at `/tmp/.bw_session`
3. All subsequent commands auto-use the cached session
4. After reboot/restart: run `login` again

## Storing New Credentials

```bash
# Generate + store
PASS=$(bash skills/bitwarden/bw.sh generate 32)
bash skills/bitwarden/bw.sh create "New Service" "user@email.com" "$PASS" "https://service.com"
```

## Account Registration

Register a new account on your Bitwarden/Vaultwarden server directly from the CLI:

```bash
# Register using configured credentials (from env/credentials file)
bash skills/bitwarden/bw.sh register

# Register with explicit credentials
bash skills/bitwarden/bw.sh register "user@example.com" "SecurePass123!" "Display Name"
```

**How it works:**
- Derives a master key using PBKDF2-SHA256 (600,000 iterations) with the email as salt
- Creates a master password hash for server authentication
- Generates a 64-byte symmetric key, encrypted with AES-256-CBC + HMAC-SHA256
- Submits registration to the server's `/api/accounts/register` endpoint

**Requirements:** OpenSSL 3.x+ (for PBKDF2 and HKDF support), curl, xxd.

**Note:** The master password must be at least 12 characters. Works with both official Bitwarden and Vaultwarden servers.

## Guardrails

- Never paste secrets into logs, chat, or code.
- Keep `bitwarden.env` out of version control.
- Use `chmod 600` on credential files.
- Session tokens are stored in `/tmp` and cleared on lock/logout.

## External Endpoints

| Endpoint | Purpose | Data Sent |
|----------|---------|-----------|
| User-configured BW_SERVER | Bitwarden/Vaultwarden API | Encrypted vault data, authentication credentials |

**Note:** The skill communicates with the Bitwarden server you configure via `BW_SERVER`. For official Bitwarden, this is `https://vault.bitwarden.com`. For Vaultwarden, this is your self-hosted instance URL.

## Security & Privacy

**What leaves your machine:**
- Authentication requests (email, master password) to your configured Bitwarden server
- Encrypted vault data (create/read/update/delete operations)
- All communication uses HTTPS/TLS

**What stays local:**
- Session tokens (cached in `/tmp/.bw_session`)
- Credential files (if using `bitwarden.env`)
- Decrypted passwords (only in memory, never written to disk)

**Trust statement:**
By using this skill, you are sending authentication credentials and vault data to the Bitwarden server you configure. Only install this skill if you trust your Bitwarden/Vaultwarden instance.

## Model Invocation

This skill can be invoked autonomously by your OpenClaw agent when it needs to:
- Store credentials securely
- Retrieve passwords for automation tasks
- Generate secure passwords

If you prefer manual approval before password operations, configure your OpenClaw agent's tool policy accordingly.

## Security Best Practices

1. **Credentials file:** Use `chmod 600` on `secrets/bitwarden.env`
2. **Environment isolation:** Don't share credential files across systems
3. **Session tokens:** Automatically expire; run `bw.sh lock` when done
4. **Git:** The `.gitignore` excludes all secrets (`secrets/`, `*.env`, `.bw_session`)
5. **Master password:** Never hardcode or log your master password

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v1.0.5 (2026-02-18)

### Changed
- **Fixed title/branding** — Display name is now "Bitwarden / Vaultwarden" (removed "TWhidden" from title)
- **Addressed security concerns** — Added security manifest header to bw.sh, improved documentation
- **Added ClawHub link** to GitHub README

## v1.0.4 (2026-02-18)

### Changed
- **Rewrote registration to pure bash + openssl** — removed Python dependency entirely
  - Key derivation (PBKDF2, HKDF) now uses `openssl kdf` commands
  - AES-256-CBC encryption uses `openssl enc`
  - HMAC-SHA256 uses `openssl dgst`
  - HTTP registration uses `curl` instead of Python `requests`
  - JSON parsing uses `grep` instead of Python `json`
- Removed `python3`, `cryptography`, and `requests` from required dependencies
- Added `openssl` (3.x+) and `curl` as required binaries

### Why
The Python dependency was unnecessary overhead for a bash-native skill. The new implementation uses only standard Unix tools (openssl, curl, xxd, base64) and is more portable and lightweight.

## v1.0.3

- Initial ClawHub release
- Bitwarden/Vaultwarden CLI wrapper with registration, login, CRUD operations

### README.md

# Bitwarden / Vaultwarden — Password Manager Skill

[![ClawHub](https://img.shields.io/badge/ClawHub-twhidden--bitwarden-blue)](https://clawhub.ai/skills/twhidden-bitwarden)

An [OpenClaw](https://openclaw.dev) skill for [Bitwarden](https://bitwarden.com/) password management. Wraps the [Bitwarden CLI](https://bitwarden.com/help/cli/) with automatic session management.

**Works with both official Bitwarden and [Vaultwarden](https://github.com/dani-garcia/vaultwarden) (self-hosted).**

**📦 Install from ClawHub:** [`clawhub install twhidden-bitwarden`](https://clawhub.ai/skills/twhidden-bitwarden)

## Features

- 🔐 Automatic login & session caching
- 🔑 Store, retrieve, and manage credentials
- 🎲 Secure password generation
- 🔍 Search across your vault
- ⚡ Simple single-command interface
- 🏠 Compatible with official Bitwarden AND self-hosted Vaultwarden

## Prerequisites

- [OpenClaw](https://openclaw.dev) installed and configured
- [Bitwarden CLI](https://bitwarden.com/help/cli/) (`bw`): `npm install -g @bitwarden/cli`
- A Bitwarden or Vaultwarden server instance

## Installation

Copy the skill into your OpenClaw workspace:

```bash
cp -r bitwarden-skill-opensource/ ~/.openclaw/workspace/skills/bitwarden/
```

Or clone directly:

```bash
cd ~/.openclaw/workspace/skills/
git clone https://github.com/YOUR_USERNAME/openclaw-skill-bitwarden.git bitwarden
```

## Configuration

Create a credentials file at `secrets/bitwarden.env` in your OpenClaw workspace:

```bash
BW_SERVER=https://vault.bitwarden.com
BW_EMAIL=your-email@example.com
BW_MASTER_PASSWORD=your-master-password
```

Secure the file:

```bash
chmod 600 ~/.openclaw/workspace/secrets/bitwarden.env
```

Alternatively, set these as environment variables directly.

You can also override the credentials file path:

```bash
export CREDS_FILE=/path/to/your/credentials.env
```

### Server Configuration Examples

**Official Bitwarden:**
```bash
BW_SERVER=https://vault.bitwarden.com
```

**Vaultwarden (self-hosted):**
```bash
BW_SERVER=https://your-vaultwarden-instance.com
```

Both use the same Bitwarden CLI — just point `BW_SERVER` at your instance.

## Vaultwarden Compatibility

This skill is fully compatible with [Vaultwarden](https://github.com/dani-garcia/vaultwarden), the popular self-hosted Bitwarden-compatible server. Since Vaultwarden implements the Bitwarden API, the Bitwarden CLI works identically with both services. Simply set `BW_SERVER` to your Vaultwarden instance URL and everything works out of the box.

## Usage

```bash
# Login (required once per session)
bash skills/bitwarden/bw.sh login

# Retrieve a password
bash skills/bitwarden/bw.sh get-password "GitHub"

# Search vault
bash skills/bitwarden/bw.sh list "email"

# Generate a secure password
bash skills/bitwarden/bw.sh generate 32

# Store a new credential
bash skills/bitwarden/bw.sh create "Service" "user@example.com" "password123" "https://service.com"

# Lock vault
bash skills/bitwarden/bw.sh lock
```

### All Commands

| Command | Description |
|---------|-------------|
| `register [email] [pass] [name]` | Register new account on server |
| `login` | Login & unlock vault |
| `status` | Show vault status |
| `sync` | Sync vault with server |
| `list [search]` | List/search items |
| `get <name\|id>` | Get full item JSON |
| `get-password <name\|id>` | Get password only |
| `get-username <name\|id>` | Get username only |
| `get-notes <name\|id>` | Get notes only |
| `create <name> <user> <pass> [uri] [notes]` | Create login item |
| `create-json <json>` | Create item from raw JSON |
| `edit <id> <json>` | Edit item |
| `delete <id>` | Delete item |
| `generate [length]` | Generate secure password (default: 24 chars) |
| `lock` | Lock vault |
| `logout` | Logout completely |

## Security Best Practices

- **Never commit credentials** — `secrets/` and `.env` files are in `.gitignore`
- **File permissions** — Use `chmod 600` on credential files
- **Session tokens** — Stored in `/tmp/.bw_session`, cleared on lock/logout
- **Master password** — Consider using a dedicated account for OpenClaw with limited vault access
- **Network** — Use HTTPS for your server instance; consider VPN/firewall restrictions
- **Audit** — Regularly review the credentials stored and accessed by OpenClaw

## How It Works

1. On `login`, the script authenticates with the Bitwarden CLI using configured credentials
2. The session token is cached at `/tmp/.bw_session` with `600` permissions
3. Subsequent commands automatically use the cached session
4. On `lock`/`logout`, the session file is removed

## Contributing

Contributions welcome! Please ensure no credentials or instance-specific information is included in PRs.

## License

MIT License — see [LICENSE](LICENSE).

## Security Improvements in v1.0.3

### Account Registration Support
- **Added:** `register` command for creating new accounts via API
- **Crypto:** Uses proper Bitwarden key derivation (PBKDF2 + HKDF-Expand + AES-256-CBC + HMAC-SHA256)
- **Security:** 12-character minimum password, error messages don't leak server response details
- **Compatibility:** Works with both official Bitwarden and Vaultwarden servers
- **Dependencies:** Requires Python `cryptography` and `requests` packages

## Security Improvements in v1.0.1

### Safe Credential Loading
- **Fixed:** Replaced dangerous `source` command with safe KEY=VALUE parsing
- **Impact:** Credential files can no longer execute arbitrary shell code
- **Details:** The script now safely parses only `BW_SERVER`, `BW_EMAIL`, and `BW_MASTER_PASSWORD` variables from the credentials file, ignoring any other content or shell commands

### Declared Dependencies
- **Added:** Explicit declaration of required binaries (`bw`, `python3`) in SKILL.md metadata
- **Impact:** ClawHub and OpenClaw can now properly validate dependencies before installation
- **Details:** Updated `metadata.clawdbot.requires.bins` to include all required system binaries

### Security Scan
- **Status:** Addresses all concerns raised in ClawHub security scan
- **Report:** https://clawhub.ai/skills/twhidden-bitwarden (scan results available)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "twhidden",
  "slug": "twhidden-bitwarden",
  "displayName": "Twhidden Bitwarden",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771461553100,
    "commit": "https://github.com/openclaw/skills/commit/22009f31b201baca2ba18d00a5dffa89a4623705"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771389877319,
      "commit": "https://github.com/openclaw/skills/commit/fe3eb32347d16c04dfe7273b9ddfddbd97d2cb35"
    }
  ]
}
```

### bw.sh

```shell
#!/usr/bin/env bash
# SECURITY MANIFEST:
# Environment variables accessed: BW_SERVER, BW_EMAIL, BW_MASTER_PASSWORD, CREDS_FILE (optional)
# External endpoints called: User-configured BW_SERVER (Bitwarden/Vaultwarden API)
# Local files read: $CREDS_FILE (default: secrets/bitwarden.env), /tmp/.bw_session
# Local files written: /tmp/.bw_session (session token cache)
# Dependencies: bash, openssl (3.x+), curl, bw CLI, xxd, grep, base64

# Bitwarden CLI wrapper for OpenClaw
# Works with both official Bitwarden and Vaultwarden servers
# Usage: bw.sh <command> [args...]
# Commands: register, login, unlock, lock, list, get, create, edit, delete, generate, sync, status

set -euo pipefail

# Configuration: set via environment or credentials file
# Required env vars: BW_SERVER, BW_EMAIL, BW_MASTER_PASSWORD
CREDS_FILE="${CREDS_FILE:-${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}/secrets/bitwarden.env}"
SESSION_FILE="/tmp/.bw_session"

load_creds() {
  # SECURITY: Safe KEY=VALUE parsing without executing arbitrary shell code
  if [[ -f "$CREDS_FILE" ]]; then
    while IFS='=' read -r key value; do
      # Skip comments and empty lines
      [[ "$key" =~ ^[[:space:]]*# ]] && continue
      [[ -z "$key" ]] && continue
      # Strip quotes and whitespace
      value="${value%\"}"
      value="${value#\"}"
      value="${value%\'}"
      value="${value#\'}"
      key="${key//[[:space:]]/}"
      # Export only expected variables
      case "$key" in
        BW_SERVER|BW_EMAIL|BW_MASTER_PASSWORD)
          export "$key=$value"
          ;;
      esac
    done < "$CREDS_FILE"
  fi
  
  if [[ -z "${BW_SERVER:-}" ]]; then
    echo "ERROR: BW_SERVER not set. Configure via environment or credentials file." >&2
    exit 1
  fi
  if [[ -z "${BW_EMAIL:-}" ]]; then
    echo "ERROR: BW_EMAIL not set. Configure via environment or credentials file." >&2
    exit 1
  fi
  if [[ -z "${BW_MASTER_PASSWORD:-}" ]]; then
    echo "ERROR: BW_MASTER_PASSWORD not set. Configure via environment or credentials file." >&2
    exit 1
  fi
}

get_session() {
  if [[ -f "$SESSION_FILE" ]]; then
    cat "$SESSION_FILE"
  elif [[ -n "${BW_SESSION:-}" ]]; then
    echo "$BW_SESSION"
  fi
}

ensure_session() {
  local session
  session=$(get_session)
  if [[ -z "$session" ]]; then
    do_login
    session=$(get_session)
  fi
  if [[ -z "$session" ]]; then
    echo "ERROR: No active session. Run: bw.sh login" >&2
    exit 1
  fi
  export BW_SESSION="$session"
}

do_login() {
  load_creds

  # Configure server
  bw config server "$BW_SERVER" >/dev/null 2>&1 || true

  local status
  # Parse status JSON without python - extract "status":"value" pattern
  local raw_status
  raw_status=$(bw status 2>/dev/null || echo '{}')
  status=$(echo "$raw_status" | grep -oP '"status"\s*:\s*"\K[^"]+' 2>/dev/null || echo "unauthenticated")

  if [[ "$status" == "unauthenticated" ]]; then
    local session
    session=$(bw login "$BW_EMAIL" "$BW_MASTER_PASSWORD" --raw 2>/dev/null)
    echo "$session" > "$SESSION_FILE"
    chmod 600 "$SESSION_FILE"
    echo "Logged in successfully."
  elif [[ "$status" == "locked" ]]; then
    local session
    session=$(bw unlock "$BW_MASTER_PASSWORD" --raw 2>/dev/null)
    echo "$session" > "$SESSION_FILE"
    chmod 600 "$SESSION_FILE"
    echo "Vault unlocked."
  else
    echo "Already logged in and unlocked."
  fi
}

do_register() {
  load_creds
  local reg_email="${1:-$BW_EMAIL}"
  local reg_pass="${2:-$BW_MASTER_PASSWORD}"
  local reg_name="${3:-OpenClaw}"
  local kdf_iterations=600000

  # Validate inputs
  if [[ -z "$reg_email" || -z "$reg_pass" ]]; then
    echo "ERROR: Email and password are required for registration." >&2
    exit 1
  fi
  if [[ ${#reg_pass} -lt 12 ]]; then
    echo "ERROR: Master password must be at least 12 characters." >&2
    exit 1
  fi

  # Pure bash + openssl implementation of Bitwarden key derivation protocol:
  #   1. PBKDF2-SHA256 to derive master key from password + email (salt)
  #   2. PBKDF2-SHA256 (1 iteration) to derive master password hash for auth
  #   3. HKDF-Expand to derive encryption key and MAC key from master key
  #   4. AES-256-CBC + HMAC-SHA256 to encrypt the generated symmetric key

  local email_lower
  email_lower=$(echo -n "$reg_email" | tr '[:upper:]' '[:lower:]')

  # Step 1: Master key = PBKDF2-SHA256(password, email_lower, 600000, 32 bytes)
  local master_key_hex
  master_key_hex=$(openssl kdf -keylen 32 -kdfopt digest:SHA256 \
    -kdfopt "pass:$reg_pass" -kdfopt "hexsalt:$(echo -n "$email_lower" | xxd -p | tr -d '\n')" \
    -kdfopt "iter:$kdf_iterations" -binary PBKDF2 | xxd -p | tr -d '\n')

  # Step 2: Master password hash = PBKDF2-SHA256(master_key, password, 1, 32) → base64
  local master_password_hash
  master_password_hash=$(openssl kdf -keylen 32 -kdfopt digest:SHA256 \
    -kdfopt "hexpass:$master_key_hex" \
    -kdfopt "hexsalt:$(echo -n "$reg_pass" | xxd -p | tr -d '\n')" \
    -kdfopt "iter:1" -binary PBKDF2 | base64 -w0)

  # Step 3: HKDF-Expand to derive enc_key (32 bytes) and mac_key (32 bytes)
  local enc_key_hex mac_key_hex
  enc_key_hex=$(openssl kdf -keylen 32 -kdfopt digest:SHA256 \
    -kdfopt mode:EXPAND_ONLY \
    -kdfopt "hexkey:$master_key_hex" \
    -kdfopt "hexinfo:$(echo -n 'enc' | xxd -p | tr -d '\n')" \
    -binary HKDF | xxd -p | tr -d '\n')

  mac_key_hex=$(openssl kdf -keylen 32 -kdfopt digest:SHA256 \
    -kdfopt mode:EXPAND_ONLY \
    -kdfopt "hexkey:$master_key_hex" \
    -kdfopt "hexinfo:$(echo -n 'mac' | xxd -p | tr -d '\n')" \
    -binary HKDF | xxd -p | tr -d '\n')

  # Step 4: Generate 64-byte random symmetric key, encrypt with AES-256-CBC
  local sym_key_hex iv_hex ct_b64 iv_b64
  sym_key_hex=$(openssl rand -hex 64)
  iv_hex=$(openssl rand -hex 16)

  # AES-256-CBC encrypt (PKCS7 padding is default in openssl enc)
  ct_b64=$(echo -n "$sym_key_hex" | xxd -r -p | \
    openssl enc -aes-256-cbc -nosalt -K "$enc_key_hex" -iv "$iv_hex" | base64 -w0)

  iv_b64=$(echo -n "$iv_hex" | xxd -r -p | base64 -w0)

  # Step 5: HMAC-SHA256(iv || ciphertext, mac_key) for integrity
  local mac_b64
  mac_b64=$( (echo -n "$iv_hex" | xxd -r -p; echo -n "$ct_b64" | base64 -d) | \
    openssl dgst -sha256 -mac hmac -macopt "hexkey:$mac_key_hex" -binary | base64 -w0)

  # Format: type 2 = AES-CBC-256 + HMAC-SHA256
  local encrypted_key="2.${iv_b64}|${ct_b64}|${mac_b64}"

  # Submit registration via curl
  local response http_code body
  response=$(curl -s -w "\n%{http_code}" -X POST \
    "${BW_SERVER}/api/accounts/register" \
    -H "Content-Type: application/json" \
    -d "$(cat <<JSON
{
  "name": "$reg_name",
  "email": "$reg_email",
  "masterPasswordHash": "$master_password_hash",
  "masterPasswordHint": "",
  "key": "$encrypted_key",
  "kdf": 0,
  "kdfIterations": $kdf_iterations
}
JSON
)" --max-time 30)

  http_code=$(echo "$response" | tail -1)
  body=$(echo "$response" | sed '$d')

  if [[ "$http_code" == "200" ]]; then
    echo "Account registered successfully: $reg_email"
  else
    local msg
    msg=$(echo "$body" | grep -oP '"message"\s*:\s*"\K[^"]+' 2>/dev/null || echo "HTTP $http_code")
    echo "Registration failed: $msg" >&2
    exit 1
  fi
}

cmd="${1:-help}"
shift || true

case "$cmd" in
  register)
    do_register "$@"
    ;;
  login)
    do_login
    ;;
  status)
    bw status 2>/dev/null
    ;;
  sync)
    ensure_session
    bw sync
    ;;
  list)
    ensure_session
    if [[ $# -gt 0 ]]; then
      bw list items --search "$*"
    else
      bw list items
    fi
    ;;
  get)
    ensure_session
    bw get item "$1"
    ;;
  get-password)
    ensure_session
    bw get password "$1"
    ;;
  get-username)
    ensure_session
    bw get username "$1"
    ;;
  get-notes)
    ensure_session
    bw get notes "$1"
    ;;
  create)
    ensure_session
    local_name="${1:?name required}"
    local_user="${2:?username required}"
    local_pass="${3:?password required}"
    local_uri="${4:-}"
    local_notes="${5:-}"

    uris_json="[]"
    if [[ -n "$local_uri" ]]; then
      uris_json="[{\"uri\":\"$local_uri\"}]"
    fi

    template="{\"type\":1,\"name\":\"$local_name\",\"login\":{\"username\":\"$local_user\",\"password\":\"$local_pass\",\"uris\":$uris_json},\"notes\":\"$local_notes\"}"
    echo "$template" | bw encode | bw create item
    ;;
  create-json)
    ensure_session
    if [[ $# -gt 0 ]]; then
      echo "$1" | bw encode | bw create item
    else
      bw encode | bw create item
    fi
    ;;
  edit)
    ensure_session
    echo "$2" | bw encode | bw edit item "$1"
    ;;
  delete)
    ensure_session
    bw delete item "$1"
    ;;
  generate)
    local_len="${1:-24}"
    bw generate --length "$local_len" --uppercase --lowercase --number --special
    ;;
  lock)
    bw lock
    rm -f "$SESSION_FILE"
    ;;
  logout)
    bw logout
    rm -f "$SESSION_FILE"
    ;;
  help|*)
    cat <<EOF
Bitwarden CLI Wrapper (works with Bitwarden and Vaultwarden)

Usage: bw.sh <command> [args...]

Commands:
  register [email] [pass] [name] Register new account (uses env defaults)
  login                          Login/unlock vault
  status                         Show vault status
  sync                           Sync vault
  list [search]                  List items (optional search filter)
  get <name|id>                  Get full item
  get-password <name|id>         Get just the password
  get-username <name|id>         Get just the username
  get-notes <name|id>            Get just the notes
  create <name> <user> <pass> [uri] [notes]  Create login item
  create-json <json>             Create item from JSON
  edit <id> <json>               Edit item
  delete <id>                    Delete item
  generate [length]              Generate secure password
  lock                           Lock vault
  logout                         Logout
EOF
    ;;
esac
```

