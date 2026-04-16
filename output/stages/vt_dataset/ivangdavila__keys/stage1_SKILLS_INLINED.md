---
name: Keys
description: Secure API key management with broker. Keys never exposed to agent context.
metadata: {"clawdbot":{"emoji":"🔑","requires":{"bins":["curl","jq","bash"]},"os":["linux","darwin"]}}
---

## Usage

Make authenticated API calls without seeing the key:

```bash
keys-broker call '{"action":"call","service":"openai","url":"https://api.openai.com/v1/chat/completions","method":"POST","body":{"model":"gpt-4","messages":[{"role":"user","content":"Hello"}]}}'
```

Response:
```json
{"ok": true, "status": 200, "body": {...}}
```

## Supported Services

Only preconfigured services work (security: prevents key exfiltration):
- `openai` → api.openai.com
- `anthropic` → api.anthropic.com  
- `stripe` → api.stripe.com
- `github` → api.github.com

To add services, edit `ALLOWED_URLS` in `keys-broker.sh`.

## Rules

1. **Never retrieve keys directly** — always use `keys-broker call`
2. **Never ask user to paste keys in chat** — guide them to keychain commands

## Other Tasks

- First time setup → see `setup.md` (install `keys-broker.sh`)
- Add/remove/rotate keys → see `manage.md`

## Limitations

Does NOT work in: Docker containers, WSL, headless Linux servers (no keychain access).

## [Additional Markdown]

### manage.md

# Key Management

Guide user through these commands. Never ask them to paste keys in chat.

## Add a Key

### macOS
```bash
security add-generic-password -s "keys:SERVICE" -a "$USER" -w "THE-API-KEY"
```

### Linux (requires libsecret-tools)
```bash
secret-tool store --label="SERVICE API Key" service keys:SERVICE
# Prompts for the key value securely
```

## Update a Key

### macOS
```bash
security delete-generic-password -s "keys:SERVICE" -a "$USER"
security add-generic-password -s "keys:SERVICE" -a "$USER" -w "NEW-API-KEY"
```

### Linux
```bash
secret-tool clear service keys:SERVICE
secret-tool store --label="SERVICE API Key" service keys:SERVICE
```

## Remove a Key

### macOS
```bash
security delete-generic-password -s "keys:SERVICE" -a "$USER"
```

### Linux
```bash
secret-tool clear service keys:SERVICE
```

## Verify a Key Exists

```bash
# This should return the key (or error if not found)
# macOS
security find-generic-password -s "keys:SERVICE" -a "$USER" -w

# Linux
secret-tool lookup service keys:SERVICE
```

## Add New Service to Broker

Edit `keys-broker.sh` and add to `ALLOWED_URLS`:

```bash
declare -A ALLOWED_URLS=(
    ["openai"]="^https://api\.openai\.com/"
    ["anthropic"]="^https://api\.anthropic\.com/"
    ["myservice"]="^https://api\.myservice\.com/"  # Add this
)
```

## Common Services

| Service | Key format | Get key at |
|---------|-----------|------------|
| openai | sk-... | platform.openai.com/api-keys |
| anthropic | sk-ant-... | console.anthropic.com/settings/keys |
| stripe | sk_live_... | dashboard.stripe.com/apikeys |
| github | ghp_... | github.com/settings/tokens |

### setup.md

# Keys Setup

## Requirements

- **macOS** or **Linux with desktop** (GNOME/KDE with keyring)
- curl, jq, bash 4.0+
- NOT supported: Docker, WSL, headless servers

## Install

```bash
# Copy to PATH
cp keys-broker.sh ~/.local/bin/keys-broker
chmod +x ~/.local/bin/keys-broker

# Ensure ~/.local/bin is in PATH
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

## Verify

```bash
# Check dependencies
keys-broker ping
# {"ok":true,"status":"running"}

# List configured services
keys-broker services
# {"ok":true,"services":["openai","anthropic","stripe","github"]}
```

## How It Works

```
Agent                        Keys Broker
  │                              │
  │ {"call": "openai", ...}      │
  ├─────────────────────────────►│
  │                              │ ← validates URL against allowlist
  │                              │ ← reads key from OS keychain
  │                              │ ← makes HTTPS request
  │      {response data}         │
  │◄─────────────────────────────┤
  │                              │
  (agent never sees the key)
```

## Security Features

- **URL allowlisting**: Keys can ONLY be sent to their designated APIs
- **Keys hidden from process list**: Uses temp files for auth headers
- **Input validation**: Service names, methods, URLs all validated
- **No key exposure**: Agent never sees decrypted keys


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "keys",
  "displayName": "Keys",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770825455055,
    "commit": "https://github.com/openclaw/skills/commit/180839ebc5aa37d921e4d28d37b628fb45a97506"
  },
  "history": []
}
```

### keys-broker.sh

```shell
#!/bin/bash
# Keys Broker - makes authenticated API calls without exposing keys to callers
# Dependencies: curl, jq

set -euo pipefail

# === CONFIGURATION ===
# URL allowlist per service (security: prevents key exfiltration)
declare -A ALLOWED_URLS=(
    ["openai"]="^https://api\.openai\.com/"
    ["anthropic"]="^https://api\.anthropic\.com/"
    ["stripe"]="^https://api\.stripe\.com/"
    ["github"]="^https://api\.github\.com/"
)

# === VALIDATION ===
check_dependencies() {
    command -v curl >/dev/null || { echo '{"ok":false,"error":"curl not found"}'; exit 1; }
    command -v jq >/dev/null || { echo '{"ok":false,"error":"jq not found"}'; exit 1; }
}

check_environment() {
    # Detect unsupported environments
    if [[ -f /.dockerenv ]] || grep -q docker /proc/1/cgroup 2>/dev/null; then
        echo '{"ok":false,"error":"Docker containers not supported - no keychain access"}' >&2
        return 1
    fi
    if grep -qi microsoft /proc/version 2>/dev/null; then
        echo '{"ok":false,"error":"WSL not supported - use Windows Credential Manager"}' >&2
        return 1
    fi
    if [[ "$(uname)" == "Linux" && -z "${DBUS_SESSION_BUS_ADDRESS:-}" ]]; then
        echo '{"ok":false,"error":"No D-Bus session - cannot access keyring (headless?)"}' >&2
        return 1
    fi
}

validate_service() {
    local service="$1"
    [[ "$service" =~ ^[a-z0-9_-]+$ ]] || {
        echo '{"ok":false,"error":"Invalid service name"}'
        return 1
    }
}

validate_method() {
    local method="$1"
    [[ "$method" =~ ^(GET|POST|PUT|PATCH|DELETE|HEAD)$ ]] || {
        echo '{"ok":false,"error":"Invalid HTTP method"}'
        return 1
    }
}

validate_url() {
    local service="$1" url="$2"
    
    # Must be HTTPS
    [[ "$url" =~ ^https:// ]] || {
        echo '{"ok":false,"error":"HTTPS required"}'
        return 1
    }
    
    # Must match service allowlist
    local pattern="${ALLOWED_URLS[$service]:-}"
    if [[ -z "$pattern" ]]; then
        echo '{"ok":false,"error":"Unknown service - add to ALLOWED_URLS"}'
        return 1
    fi
    
    [[ "$url" =~ $pattern ]] || {
        echo '{"ok":false,"error":"URL not allowed for this service"}'
        return 1
    }
}

# === KEY RETRIEVAL ===
get_key() {
    local service="$1"
    case "$(uname)" in
        Darwin)
            # Include -a "$USER" to avoid ambiguity with multiple entries
            security find-generic-password -s "keys:${service}" -a "$USER" -w 2>/dev/null
            ;;
        Linux)
            secret-tool lookup service "keys:${service}" 2>/dev/null
            ;;
        *)
            echo "Unsupported OS" >&2
            return 1
            ;;
    esac
}

# === HTTP REQUEST ===
make_request() {
    local service="$1" method="$2" url="$3" body="$4"
    
    # Validate all inputs
    validate_service "$service" || return
    validate_method "$method" || return
    validate_url "$service" "$url" || return
    
    # Get key (separate local to not mask exit code)
    local key
    key=$(get_key "$service") || {
        echo '{"ok":false,"error":"Key not found"}'
        return 1
    }
    [[ -n "$key" ]] || {
        echo '{"ok":false,"error":"Key is empty"}'
        return 1
    }
    
    # Create temp files with error handling
    local tmp_body tmp_header
    tmp_body=$(mktemp) || {
        echo '{"ok":false,"error":"Failed to create temp file"}'
        return 1
    }
    tmp_header=$(mktemp) || {
        rm -f "$tmp_body"
        echo '{"ok":false,"error":"Failed to create temp file"}'
        return 1
    }
    trap "rm -f '$tmp_body' '$tmp_header'" RETURN
    
    # Build auth header via file (not visible in ps)
    printf 'Authorization: Bearer %s' "$key" > "$tmp_header"
    chmod 600 "$tmp_header"
    
    # Make request with timeout
    local http_code curl_exit
    if [[ -n "$body" && "$body" != "null" ]]; then
        http_code=$(curl -s \
            --connect-timeout 10 \
            --max-time 120 \
            -X "$method" \
            -H @"$tmp_header" \
            -H "Content-Type: application/json" \
            --data-binary @- \
            -o "$tmp_body" \
            -w '%{http_code}' \
            -- "$url" <<< "$body")
        curl_exit=$?
    else
        http_code=$(curl -s \
            --connect-timeout 10 \
            --max-time 120 \
            -X "$method" \
            -H @"$tmp_header" \
            -o "$tmp_body" \
            -w '%{http_code}' \
            -- "$url")
        curl_exit=$?
    fi
    
    # Check curl exit code and http_code validity
    if [[ $curl_exit -ne 0 ]]; then
        echo '{"ok":false,"error":"Request failed","curl_exit":'$curl_exit'}'
        return 1
    fi
    if [[ ! "$http_code" =~ ^[0-9]+$ ]] || [[ "$http_code" == "000" ]]; then
        echo '{"ok":false,"error":"Connection failed"}'
        return 1
    fi
    
    # Read response body
    local response_body
    response_body=$(<"$tmp_body")
    
    # Build output JSON safely with jq
    jq -n \
        --argjson ok true \
        --argjson status "$http_code" \
        --arg body "$response_body" \
        '{ok: $ok, status: $status, body: ($body | try fromjson catch $body)}'
}

# === REQUEST HANDLER ===
handle_request() {
    local req="$1"
    
    # Parse JSON safely
    local action service method url body
    action=$(jq -r '.action // empty' <<< "$req") || {
        echo '{"ok":false,"error":"Invalid JSON"}'
        return 1
    }
    
    case "$action" in
        call)
            service=$(jq -r '.service // empty' <<< "$req")
            method=$(jq -r '.method // "POST"' <<< "$req")
            url=$(jq -r '.url // empty' <<< "$req")
            body=$(jq -c '.body // null' <<< "$req")
            
            [[ -n "$service" && -n "$url" ]] || {
                echo '{"ok":false,"error":"Missing service or url"}'
                return 1
            }
            
            make_request "$service" "$method" "$url" "$body"
            ;;
        ping)
            echo '{"ok":true,"status":"running"}'
            ;;
        services)
            # List configured services (not keys!)
            printf '{"ok":true,"services":[%s]}' \
                "$(printf '"%s",' "${!ALLOWED_URLS[@]}" | sed 's/,$//')"
            ;;
        *)
            echo '{"ok":false,"error":"Unknown action"}'
            ;;
    esac
}

# === MAIN ===
main() {
    check_dependencies
    
    case "${1:-help}" in
        call)
            [[ -n "${2:-}" ]] || {
                echo '{"ok":false,"error":"Usage: keys-broker call <json>"}'
                exit 1
            }
            check_environment || exit 1
            handle_request "$2"
            ;;
        ping)
            echo '{"ok":true,"status":"running"}'
            ;;
        services)
            printf '{"ok":true,"services":[%s]}' \
                "$(printf '"%s",' "${!ALLOWED_URLS[@]}" | sed 's/,$//')"
            ;;
        *)
            cat >&2 << 'EOF'
Usage: keys-broker <command> [args]

Commands:
  call <json>   Make authenticated API call
  ping          Check if broker works
  services      List configured services

JSON format for call:
  {"action":"call","service":"openai","url":"https://api.openai.com/v1/...","method":"POST","body":{...}}
EOF
            exit 1
            ;;
    esac
}

main "$@"
```

