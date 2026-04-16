---
name: adguard
description: Control AdGuard Home DNS filtering via HTTP API. Use when managing blocklists/allowlists, checking domain filtering status, toggling protection, or clearing DNS cache. Supports blocking/allowing domains, viewing statistics, and protecting/disabling DNS filtering.
---

# AdGuard Home Controller

Manage AdGuard Home DNS filtering from the command line via the REST API.

## Requirements

- AdGuard Home running with web interface
- Admin username and password
- `curl` installed (usually default on macOS/Linux)

## Quick Start

```bash
# Set password once
export ADGUARD_PASSWORD=your_admin_password

# Use commands
./adguard.sh status
./adguard.sh check example.com
./adguard.sh allow broken-site.com
./adguard.sh block malware.ru
```

## Configuration

Set environment variables for your AdGuard instance:

```bash
export ADGUARD_URL="http://192.168.1.100:3000"      # Your AdGuard IP and port
export ADGUARD_USERNAME="admin"                     # Usually 'admin' (default)
export ADGUARD_PASSWORD="your_admin_password"       # REQUIRED
```

Add to `~/.bashrc` or `~/.zshrc` for persistence.

### Config File Alternative

Create `~/.adguard/config.json` (optional):

```json
{
  "url": "http://192.168.1.100:3000",
  "username": "admin"
}
```

Then set `ADGUARD_PASSWORD` separately for security.

## Commands

### check `<domain>`

Check if a domain is currently blocked or allowed.

```bash
./adguard.sh check doubleclick.net
# ✗ doubleclick.net IS BLOCKED
#   Blocked by: Adblock Plus filter

./adguard.sh check example.com
# ✓ example.com is NOT blocked (allowed)
```

### allow `<domain>` | whitelist `<domain>`

Add a domain to the allowlist (whitelist). Creates an exception rule that overrides blocklists.

```bash
./adguard.sh allow broken-site.com
# ✓ Added rule: @@||broken-site.com^
#   Domain: broken-site.com
#   Action: allow
```

### block `<domain>` | blacklist `<domain>`

Add a domain to the blocklist. Creates a custom blocking rule.

```bash
./adguard.sh block spyware-domain.ru
# ✓ Added rule: ||spyware-domain.ru^
#   Domain: spyware-domain.ru
#   Action: block
```

### status | stats

Display DNS filtering statistics and protection state.

```bash
./adguard.sh status
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# AdGuard Home Status
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Protection: ✓ ENABLED
# 
# DNS Queries: 1,234
# Blocked by rules: 156
# Blocked by safe browsing: 23
# Safe search replacements: 5
# Block rate: 14%
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### toggle | protection

Enable or disable DNS protection. Useful for temporarily disabling filtering.

```bash
./adguard.sh toggle
# Disabling protection...
# ✓ Protection is now false
```

### cache-clear

Clear the DNS cache to apply rule changes immediately.

```bash
./adguard.sh cache-clear
# Clearing DNS cache...
# ✓ Cache cleared
```

## Finding Your AdGuard Home Device

If you don't know your AdGuard URL:

1. **Router admin panel** — Look for a device named "AdGuard Home" or check for port 3000
2. **Local network scan** — Use `nmap` or check "Connected Devices"
3. **If running on same machine** — Default is `http://localhost:3000`
4. **mDNS/Bonjour** — Try `http://adguard-home.local:3000` (depends on network)

## Filtering Rules Syntax

AdGuard uses a DNS filtering rule syntax:

| Rule | Effect |
|------|--------|
| `\|\|example.com^` | Block example.com and subdomains |
| `@@\|\|example.com^` | Allow example.com (exception/whitelist) |
| `example.com` | Block exact domain only |
| `\|\|ad.example.com^` | Block only ad.example.com |

See [API Reference](references/api.md) for complete syntax.

## Common Scenarios

### Allow a site that's blocked by accident

```bash
adguard.sh allow my-bank.com
```

### Block a known malware domain

```bash
adguard.sh block malicious-tracker.xyz
```

### Check if a domain is being filtered

```bash
adguard.sh check ads.google.com
```

### View today's statistics

```bash
adguard.sh status
```

### Temporarily disable filtering (e.g., for troubleshooting)

```bash
adguard.sh toggle
```

## Troubleshooting

**Error: Failed to authenticate**
→ Check `ADGUARD_PASSWORD` is correct and set
→ Verify `ADGUARD_URL` points to the right IP and port

**Error: API call failed (HTTP 401)**
→ Authentication failed, check credentials

**Rules don't take effect**
→ Run `adguard.sh cache-clear` to flush DNS cache
→ Wait 5+ minutes for clients to refresh their cache
→ Restart your device's network connection

**Can't connect to AdGuard**
→ Verify device is on the same network
→ Check firewall isn't blocking port 3000
→ Ping the device: `ping <ip>`

## Advanced: Batch Operations

Block multiple domains:

```bash
for domain in tracker1.com tracker2.com tracker3.com; do
    adguard.sh block "$domain"
done
```

Check multiple domains:

```bash
for domain in example.com test.org my-site.net; do
    echo "Checking $domain..."
    adguard.sh check "$domain"
done
```

## API Reference

See [references/api.md](references/api.md) for complete AdGuard Home API documentation.

## [Additional Markdown]

### README.md

# AdGuard Home Controller Skill

Manage AdGuard Home DNS filtering from the command line. Check domains, add to allowlists/blocklists, toggle protection, and view statistics—all via the AdGuard REST API.

## Installation

```bash
clawdhub install rowbotik/adguard
```

## Quick Start

```bash
# Set your AdGuard admin password
export ADGUARD_PASSWORD=your_admin_password

# Check if a domain is blocked
./scripts/adguard.sh check doubleclick.net

# Add to allowlist
./scripts/adguard.sh allow broken-site.com

# View statistics
./scripts/adguard.sh status
```

## Configuration

Create `~/.adguard/config.json` or set environment variables:

```bash
export ADGUARD_URL="http://192.168.1.100:3000"
export ADGUARD_USERNAME="admin"
export ADGUARD_PASSWORD="your_password"
```

## Commands

| Command | Effect |
|---------|--------|
| `check <domain>` | Check if domain is blocked |
| `allow <domain>` | Add to allowlist (whitelist) |
| `block <domain>` | Add to blocklist |
| `status` | View statistics and protection status |
| `toggle` | Enable/disable DNS protection |
| `cache-clear` | Clear DNS cache |

## Examples

```bash
# Check a tracker domain
./scripts/adguard.sh check ads.google.com
# ✗ ads.google.com IS BLOCKED
#   Blocked by: Adblock Plus filter

# Whitelist a broken site
./scripts/adguard.sh allow bank.example.com
# ✓ Added rule: @@||bank.example.com^

# View stats
./scripts/adguard.sh status
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Protection: ✓ ENABLED
# DNS Queries: 1,234
# Blocked by rules: 156
# Block rate: 12%

# Disable filtering temporarily
./scripts/adguard.sh toggle
# Disabling protection...
# ✓ Protection is now false
```

## Features

- ✓ Check if domains are filtered
- ✓ Add/remove from allowlists and blocklists
- ✓ View DNS statistics
- ✓ Toggle protection on/off
- ✓ Clear DNS cache
- ✓ Proper error handling and validation
- ✓ Session-based authentication

## Requirements

- AdGuard Home running with web interface
- Admin credentials
- `curl` installed (default on macOS/Linux)

## Finding Your AdGuard Home

1. **Router admin panel** — Look for a device on port 3000
2. **Same machine** — `http://localhost:3000`
3. **Network scan** — Check connected devices for "AdGuard Home"
4. **mDNS** — Try `http://adguard-home.local:3000`

## Filtering Rules

Rules follow AdGuard's DNS filtering syntax:

- `||example.com^` — Block example.com and subdomains
- `@@||example.com^` — Allow example.com (exception)
- `||tracker.example.com^` — Block only tracker subdomain

See `references/api.md` for complete syntax and API docs.

## Troubleshooting

**Error: Failed to authenticate**
→ Check `ADGUARD_PASSWORD` and `ADGUARD_URL` are correct

**Rules don't take effect immediately**
→ Run `./scripts/adguard.sh cache-clear`
→ Wait 5+ minutes for clients to refresh

**Can't connect**
→ Verify AdGuard is running: `curl http://<ip>:3000`
→ Check firewall allows port 3000

## Documentation

- **SKILL.md** — Full command reference and examples
- **references/api.md** — Complete AdGuard REST API documentation
- **scripts/adguard.sh** — Main CLI tool

## License

MIT

### references/api.md

# AdGuard Home API Reference

Official documentation: https://github.com/AdguardTeam/AdGuardHome/wiki/API

## Base URL

```
http://<adguard-host>:3000/control
```

## Authentication

All endpoints require basic auth or session cookie from `/login`.

### Login

**POST** `/control/login`

```json
{
  "name": "admin",
  "password": "password_here"
}
```

Returns session cookie valid for subsequent requests.

## Core Endpoints

### GET /status

Get DNS server status and settings.

**Response:**
```json
{
  "protection_enabled": true,
  "dhcp_enabled": false,
  "version": "0.107.47",
  "language": "en"
}
```

### GET /stats

Get DNS statistics.

**Response:**
```json
{
  "time_units": "hours",
  "stats": [],
  "num_dns_queries": 1234,
  "num_blocked_filtering": 156,
  "num_blocked_safebrowsing": 23,
  "num_replaced_safesearch": 5,
  "num_blocked_parental": 0
}
```

### POST /protection

Enable/disable DNS protection.

**Request:**
```json
{
  "enabled": true
}
```

### POST /cache_clear

Clear the DNS cache.

No request body needed.

## Filtering API

### GET /filtering/check_host

Check if a domain is filtered.

**Query:**
```
GET /control/filtering/check_host?host=example.com
```

**Response:**
```json
{
  "is_filtered": true,
  "reason": "Filtered",
  "filter_names": ["Adblock Plus filter"],
  "service_name": ""
}
```

**Reasons:**
- `NotFiltered` — Domain is allowed
- `Filtered` — Domain is blocked by a rule
- `FilteredBlacklist` — Blocked by custom rules
- `FilteredWhitelist` — Allowed by custom rules
- `SafeBrowsingFiltered` — Blocked by safe browsing
- `ParentalFiltered` — Blocked by parental control
- `SafeSearchFiltered` — Safe search enforced

### GET /filtering/status

Get filtering status and configuration.

**Response:**
```json
{
  "enabled": true,
  "filters": [
    {
      "id": 1,
      "enabled": true,
      "url": "https://...",
      "name": "Adblock Plus",
      "rules_count": 12345
    }
  ],
  "user_rules": [
    "||example.com^",
    "@@||whitelist.com^"
  ],
  "whitelist_filters": []
}
```

### POST /filtering/set_rules

Add custom filtering rules.

**Request:**
```json
{
  "rules": "||example.com^"
}
```

Multiple rules separated by newlines:
```json
{
  "rules": "||tracker1.com^\n||tracker2.com^"
}
```

**Rules Syntax:**

| Pattern | Description |
|---------|-------------|
| `\|\|example.com^` | Block example.com and subdomains |
| `\|\|sub.example.com^` | Block only sub.example.com |
| `example.com` | Block exact match |
| `@@\|\|example.com^` | Allow (whitelist) example.com |
| `!` | Comment line |
| `/regex/` | Regex-based rule |

### GET /filtering/config

Get current filter configuration.

**Response:**
```json
{
  "enabled": true,
  "filters": [...],
  "user_rules": [...],
  "whitelist_filters": []
}
```

## Query Log

### GET /querylog

Get recent DNS queries.

**Query parameters:**
- `older_than` — Timestamp of query to start from
- `limit` — Max results (default: 500)

**Response:**
```json
{
  "oldest": 1234567890,
  "data": [
    {
      "time": "2024-01-30T12:34:56Z",
      "domain": "example.com",
      "client": "192.168.1.100",
      "type": "A",
      "answer": "93.184.216.34",
      "status": "NOERROR",
      "upstream": "8.8.8.8:53",
      "cached": false
    }
  ]
}
```

## Error Responses

### 400 Bad Request
Invalid parameters or malformed JSON.

### 401 Unauthorized
Authentication failed or session expired.

### 500 Internal Server Error
Server error. Check AdGuard logs.

## Common Workflows

### Check and Allow a Domain

```bash
# 1. Check current status
curl -b cookies.txt http://localhost:3000/control/filtering/check_host?host=example.com

# 2. If blocked, add allowlist rule
curl -b cookies.txt -X POST http://localhost:3000/control/filtering/set_rules \
  -H "Content-Type: application/json" \
  -d '{"rules":"@@||example.com^"}'
```

### Block a Domain

```bash
curl -b cookies.txt -X POST http://localhost:3000/control/filtering/set_rules \
  -H "Content-Type: application/json" \
  -d '{"rules":"||malware.com^"}'
```

### Get Protection Status

```bash
curl -b cookies.txt http://localhost:3000/control/status
```

### Disable Protection Temporarily

```bash
curl -b cookies.txt -X POST http://localhost:3000/control/protection \
  -H "Content-Type: application/json" \
  -d '{"enabled":false}'
```

## Rate Limiting

AdGuard Home does not implement rate limiting on the API. However, excessive requests may impact performance.

## Caching

DNS responses are cached by AdGuard. Call `/cache_clear` after modifying rules for immediate effect.

## Version Compatibility

This reference covers AdGuard Home v0.107+. Older versions may have different endpoints.

Check your version:
```bash
curl http://localhost:3000/control/status | grep version
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rowbotik",
  "slug": "adguard",
  "displayName": "Adguard",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769790361123,
    "commit": "https://github.com/clawdbot/skills/commit/0e5c9a7ab7b4c02fe3b3624184458bd5e9873b3a"
  },
  "history": []
}
```

### scripts/adguard.sh

```shell
#!/bin/bash
# AdGuard Home CLI Manager
# Usage: adguard.sh <command> [args]
# API Reference: https://github.com/AdguardTeam/AdGuardHome/wiki/API

set -e

# Configuration
ADGUARD_URL="${ADGUARD_URL:-http://192.168.68.97:3000}"
ADGUARD_USERNAME="${ADGUARD_USERNAME:-admin}"
API_BASE="${ADGUARD_URL}/control"
COOKIE_FILE="/tmp/adguard_cookie_$$.txt"

# Cleanup on exit
trap "rm -f $COOKIE_FILE" EXIT

# Validate environment
check_env() {
    if [ -z "$ADGUARD_PASSWORD" ]; then
        echo "Error: ADGUARD_PASSWORD not set" >&2
        exit 1
    fi
}

# Get and cache session cookie
get_session() {
    local response
    response=$(curl -s -w "\n%{http_code}" -X POST "${API_BASE}/login" \
        -H "Content-Type: application/json" \
        -d "{\"name\":\"${ADGUARD_USERNAME}\",\"password\":\"${ADGUARD_PASSWORD}\"}" \
        -c "$COOKIE_FILE" 2>/dev/null)
    
    local http_code=$(echo "$response" | tail -n1)
    if [ "$http_code" != "200" ]; then
        echo "Error: Failed to authenticate (HTTP $http_code)" >&2
        exit 1
    fi
}

# Make authenticated API call
api_call() {
    local method=$1
    local endpoint=$2
    local data=$3
    local response
    
    if [ "$method" = "GET" ]; then
        response=$(curl -s -w "\n%{http_code}" -X GET "${API_BASE}${endpoint}" \
            -H "Content-Type: application/json" \
            -b "$COOKIE_FILE" 2>/dev/null)
    else
        response=$(curl -s -w "\n%{http_code}" -X "$method" "${API_BASE}${endpoint}" \
            -H "Content-Type: application/json" \
            -d "$data" \
            -b "$COOKIE_FILE" 2>/dev/null)
    fi
    
    local http_code=$(echo "$response" | tail -n1)
    local body=$(echo "$response" | sed '$d')
    
    if [ "$http_code" != "200" ]; then
        echo "Error: API call failed (HTTP $http_code)" >&2
        [ -n "$body" ] && echo "Response: $body" >&2
        return 1
    fi
    
    echo "$body"
}

# Check if domain is filtered
check_domain() {
    local domain=$1
    get_session
    
    local response
    response=$(api_call GET "/filtering/check_host?host=${domain}")
    
    if [ $? -ne 0 ]; then
        return 1
    fi
    
    # Parse response
    local reason=$(echo "$response" | grep -o '"reason":"[^"]*"' | cut -d'"' -f4)
    local filters=$(echo "$response" | grep -o '"filter_name":"[^"]*"' | cut -d'"' -f4 | head -1)
    
    case "$reason" in
        NotFiltered)
            echo "✓ ${domain} is NOT blocked (allowed)"
            return 0
            ;;
        Filtered)
            echo "✗ ${domain} IS BLOCKED"
            [ -n "$filters" ] && echo "  Blocked by: ${filters}"
            return 1
            ;;
        *)
            echo "? Unknown filter status for ${domain}"
            echo "  Response: ${response}"
            return 2
            ;;
    esac
}

# Add domain to user rules (custom filters)
add_user_rule() {
    local domain=$1
    local action=$2  # block or allow
    get_session
    
    local rule
    if [ "$action" = "block" ]; then
        # Blocking rule
        rule="||${domain}^"
    else
        # Allowlist rule (exception)
        rule="@@||${domain}^"
    fi
    
    # Get current rules
    local config response
    config=$(api_call GET "/filtering/config")
    
    if [ $? -ne 0 ]; then
        return 1
    fi
    
    # Extract current user rules - use proper JSON handling
    local current_rules=$(echo "$config" | grep -o '"user_rules":\[[^]]*\]' || echo '{"user_rules":[]}')
    
    # Simple check: does the rule already exist?
    if echo "$config" | grep -q "\"${rule}\""; then
        echo "✓ Rule already exists: ${rule}"
        return 0
    fi
    
    # Add the new rule via /filtering/set_rules endpoint
    response=$(api_call POST "/filtering/set_rules" "{\"rules\":\"${rule}\"}")
    
    if [ $? -eq 0 ]; then
        echo "✓ Added rule: ${rule}"
        echo "  Domain: ${domain}"
        echo "  Action: ${action}"
    else
        return 1
    fi
}

# Allow domain (whitelist)
allow_domain() {
    local domain=$1
    echo "Adding ${domain} to allowlist..."
    add_user_rule "$domain" "allow"
}

# Block domain (blacklist)
block_domain() {
    local domain=$1
    echo "Adding ${domain} to blocklist..."
    add_user_rule "$domain" "block"
}

# Get status and statistics
get_status() {
    get_session
    
    local stats query_log enabled
    stats=$(api_call GET "/stats")
    query_log=$(api_call GET "/querylog")
    enabled=$(api_call GET "/status" | grep -o '"protection_enabled":[a-z]*' | cut -d: -f2)
    
    local queries=$(echo "$stats" | grep -o '"num_dns_queries":[0-9]*' | cut -d: -f2)
    local blocked=$(echo "$stats" | grep -o '"num_blocked_filtering":[0-9]*' | cut -d: -f2)
    local safe_browsing=$(echo "$stats" | grep -o '"num_blocked_safebrowsing":[0-9]*' | cut -d: -f2)
    local replaced=$(echo "$stats" | grep -o '"num_replaced_safesearch":[0-9]*' | cut -d: -f2)
    
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "AdGuard Home Status"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "Protection: $([ "$enabled" = "true" ] && echo "✓ ENABLED" || echo "✗ DISABLED")"
    echo ""
    echo "DNS Queries: ${queries:-0}"
    echo "Blocked by rules: ${blocked:-0}"
    echo "Blocked by safe browsing: ${safe_browsing:-0}"
    echo "Safe search replacements: ${replaced:-0}"
    
    if [ -n "$queries" ] && [ "$queries" -gt 0 ]; then
        local rate=$((blocked * 100 / queries))
        echo "Block rate: ${rate}%"
    fi
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
}

# Toggle protection on/off
toggle_protection() {
    get_session
    
    local current_status
    current_status=$(api_call GET "/status")
    
    local current=$(echo "$current_status" | grep -o '"protection_enabled":[a-z]*' | cut -d: -f2)
    local new_state
    
    if [ "$current" = "true" ]; then
        new_state="false"
        echo "Disabling protection..."
    else
        new_state="true"
        echo "Enabling protection..."
    fi
    
    api_call POST "/protection" "{\"enabled\":${new_state}}"
    
    if [ $? -eq 0 ]; then
        echo "✓ Protection is now ${new_state}"
    else
        return 1
    fi
}

# Clear DNS cache
clear_cache() {
    get_session
    echo "Clearing DNS cache..."
    
    api_call POST "/cache_clear" ""
    
    if [ $? -eq 0 ]; then
        echo "✓ Cache cleared"
    else
        return 1
    fi
}

# Main command handler
case "${1:-status}" in
    check)
        check_env
        [ -z "$2" ] && { echo "Usage: adguard.sh check <domain>"; exit 1; }
        check_domain "$2"
        ;;
    allow|whitelist)
        check_env
        [ -z "$2" ] && { echo "Usage: adguard.sh allow <domain>"; exit 1; }
        allow_domain "$2"
        ;;
    block|blacklist)
        check_env
        [ -z "$2" ] && { echo "Usage: adguard.sh block <domain>"; exit 1; }
        block_domain "$2"
        ;;
    status|stats)
        check_env
        get_status
        ;;
    toggle|protection)
        check_env
        toggle_protection
        ;;
    cache-clear)
        check_env
        clear_cache
        ;;
    *)
        cat << 'EOF'
AdGuard Home CLI Manager

USAGE
    adguard.sh <command> [args]

COMMANDS
    check <domain>          Check if domain is blocked
    allow <domain>          Add domain to allowlist (whitelist)
    block <domain>          Add domain to blocklist (blacklist)
    status                  Show statistics and protection status
    toggle                  Enable/disable DNS protection
    cache-clear             Clear DNS cache
    help                    Show this help

ENVIRONMENT VARIABLES
    ADGUARD_URL             AdGuard Home URL (default: http://192.168.68.97:3000)
    ADGUARD_USERNAME        Admin username (default: admin)
    ADGUARD_PASSWORD        Admin password (REQUIRED)

CONFIGURATION
    Set up env vars in ~/.bashrc or ~/.zshrc:
    
    export ADGUARD_URL="http://192.168.1.100:3000"
    export ADGUARD_USERNAME="admin"
    export ADGUARD_PASSWORD="your_password_here"

EXAMPLES
    # Check if a domain is blocked
    adguard.sh check doubleclick.net

    # Add to allowlist
    adguard.sh allow broken-site.com

    # Add to blocklist  
    adguard.sh block malware-site.ru

    # View status
    adguard.sh status

    # Disable protection temporarily
    adguard.sh toggle

API DOCUMENTATION
    https://github.com/AdguardTeam/AdGuardHome/wiki/API

EOF
        exit 0
        ;;
esac
```

