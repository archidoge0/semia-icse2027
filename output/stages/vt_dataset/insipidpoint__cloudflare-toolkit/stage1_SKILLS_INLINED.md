---
name: cloudflare
description: Manage Cloudflare domains, DNS records, SSL settings, zone configuration, firewall rules, tunnels, and analytics via the Cloudflare API. Use when the user asks to set up a domain, add/edit/delete DNS records, configure SSL, check zone settings, manage Cloudflare Tunnels, view analytics, or any Cloudflare account management task.
metadata: {"openclaw":{"primaryEnv":"CLOUDFLARE_API_TOKEN","requires":{"env":["CLOUDFLARE_API_TOKEN"],"bins":["curl","jq","openssl"]}}}
---

# Cloudflare

Manage Cloudflare zones, DNS, SSL, tunnels, and settings via the bundled `scripts/cf.sh` bash script.

## Prerequisites

- `curl`, `jq`, and `openssl` must be available on the system
- Set `CLOUDFLARE_API_TOKEN` environment variable
- Optionally set `CLOUDFLARE_ACCOUNT_ID` for tunnel operations

## CLI: `scripts/cf.sh`

All operations go through the bundled `scripts/cf.sh` bash script (included in this skill). No external downloads needed.

```bash
# Run from skill directory
./scripts/cf.sh <command> [args...]
# Or reference by absolute path
/path/to/skills/cloudflare/scripts/cf.sh <command> [args...]
```

### Commands

| Command | Args | Description |
|---------|------|-------------|
| `help` | | Show all commands |
| `verify` | | Verify API token is valid |
| `zones` | `[domain]` | List zones (optionally filter by domain name) |
| `zone-get` | `<zone_id>` | Get zone details |
| `zone-id` | `<domain>` | Get zone ID from domain name |
| `dns-list` | `<zone_id> [type] [name]` | List DNS records |
| `dns-create` | `<zone_id> <type> <name> <content> [proxied] [ttl]` | Create DNS record |
| `dns-update` | `<zone_id> <record_id> <type> <name> <content> [proxied] [ttl]` | Update DNS record |
| `dns-delete` | `<zone_id> <record_id>` | Delete DNS record |
| `dns-export` | `<zone_id>` | Export all records as JSON |
| `dns-import` | `<zone_id> <file.json>` | Import records from JSON |
| `settings-list` | `<zone_id>` | List all zone settings |
| `setting-get` | `<zone_id> <setting>` | Get specific setting |
| `setting-set` | `<zone_id> <setting> <value>` | Update a setting |
| `ssl-get` | `<zone_id>` | Get current SSL mode |
| `ssl-set` | `<zone_id> <mode>` | Set SSL mode (off/flexible/full/strict) |
| `cache-purge` | `<zone_id> [url1 url2 ...]` | Purge specific URLs or everything |
| `pagerules-list` | `<zone_id>` | List page rules |
| `firewall-list` | `<zone_id>` | List firewall rules |
| `tunnels-list` | | List Cloudflare Tunnels (needs ACCOUNT_ID) |
| `tunnel-get` | `<tunnel_id>` | Get tunnel details |
| `tunnel-create` | `<name>` | Create a tunnel (needs ACCOUNT_ID) |
| `tunnel-delete` | `<tunnel_id>` | Delete a tunnel (needs ACCOUNT_ID) |
| `analytics` | `<zone_id> [since_minutes]` | Zone analytics (default: last 24h) |

### Proxied flag

- `true` — orange cloud, traffic through Cloudflare (CDN, WAF, DDoS)
- `false` — grey cloud, DNS-only (use for MX, non-HTTP services)

### TTL

- `1` = automatic (Cloudflare-managed)
- Set explicit seconds for DNS-only records (e.g., `3600`)

## Typical workflows

### Point domain to server
```bash
# Find zone ID
cf zones example.com
# Create A record (proxied)
cf dns-create <zone_id> A example.com 1.2.3.4 true
# Create www CNAME
cf dns-create <zone_id> CNAME www.example.com example.com true
```

### Set up email (MX + SPF)
```bash
cf dns-create <zone_id> MX example.com "mx.provider.com" false 1
cf dns-create <zone_id> TXT example.com "v=spf1 include:provider.com ~all" false
```

### Enable strict SSL
```bash
cf ssl-set <zone_id> strict
```

## Safety rules

**Always confirm with the user before:**
- Deleting DNS records (`dns-delete`)
- Changing SSL mode
- Modifying firewall rules
- Any destructive operation

**Safe to do freely:**
- Listing/reading zones, records, settings, analytics
- Verifying token

## Reference

For DNS record types, SSL modes, and API details: see `references/api-guide.md`

## [Additional Markdown]

### references/api-guide.md

# Cloudflare API Quick Reference

## Authentication

All API calls use Bearer token auth. Create tokens at:
https://dash.cloudflare.com/profile/api-tokens

### Recommended token templates:
- **DNS management:** Zone:DNS:Edit + Zone:Zone:Read
- **Full zone management:** Zone:DNS:Edit + Zone:Zone:Read + Zone:Zone Settings:Edit
- **Tunnel management:** Account:Cloudflare Tunnel:Edit + Zone:DNS:Edit
- **Read-only audit:** Zone:Zone:Read + Zone:DNS:Read + Zone:Analytics:Read

## Zone IDs

Every domain (zone) has a unique zone ID. Use `cf zones` to list all zones and their IDs.

## Common DNS record types

| Type | Use case | Example content |
|------|----------|-----------------|
| A | IPv4 address | `192.0.2.1` |
| AAAA | IPv6 address | `2001:db8::1` |
| CNAME | Alias to another domain | `example.com` |
| MX | Mail server | `mail.example.com` (+ priority) |
| TXT | Verification, SPF, DKIM | `v=spf1 include:...` |
| NS | Nameserver delegation | `ns1.example.com` |
| SRV | Service discovery | `target:port:weight:priority` |

## Proxied vs DNS-only

- **Proxied (orange cloud):** Traffic routes through Cloudflare — enables CDN, WAF, DDoS protection
- **DNS-only (grey cloud):** Direct DNS resolution, no Cloudflare proxy features
- Use proxied for HTTP/HTTPS services
- Use DNS-only for MX, non-HTTP services, or when you need direct IP access

## SSL modes

| Mode | Description |
|------|-------------|
| `off` | No SSL |
| `flexible` | SSL between browser and Cloudflare only (origin is HTTP) |
| `full` | SSL end-to-end, but origin cert not validated |
| `strict` | SSL end-to-end, origin cert must be valid (recommended) |

## TTL

- `1` = automatic (Cloudflare managed, typically 300s for proxied records)
- For DNS-only records: set explicit TTL in seconds (e.g., 3600 = 1 hour)

## Rate limits

Cloudflare API: 1200 requests per 5 minutes per user. The `cf` script uses single calls per operation, so this is rarely an issue.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "insipidpoint",
  "slug": "cloudflare-toolkit",
  "displayName": "Cloudflare",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1771241243577,
    "commit": "https://github.com/openclaw/skills/commit/5c1752fd748d4785acf47ea8f7770504e94a9bea"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771229991269,
      "commit": "https://github.com/openclaw/skills/commit/d461d1b607b544e7353bd1c3166408df5ab5f43b"
    }
  ]
}
```

### scripts/cf.sh

```shell
#!/usr/bin/env bash
# cf — Cloudflare API wrapper for OpenClaw
# Usage: cf <command> [args...]
#
# Requires: CLOUDFLARE_API_TOKEN environment variable
#           CLOUDFLARE_ACCOUNT_ID for account-level operations (optional)

set -euo pipefail

CF_API="https://api.cloudflare.com/client/v4"
TOKEN="${CLOUDFLARE_API_TOKEN:?Set CLOUDFLARE_API_TOKEN}"

# --- helpers ---

_curl() {
  curl -sS -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" "$@"
}

_get()    { _curl "$CF_API$1"; }
_post()   { _curl -X POST -d "$2" "$CF_API$1"; }
_put()    { _curl -X PUT -d "$2" "$CF_API$1"; }
_patch()  { _curl -X PATCH -d "$2" "$CF_API$1"; }
_delete() { _curl -X DELETE "$CF_API$1"; }

_jq_check() {
  if ! command -v jq &>/dev/null; then
    cat  # passthrough raw JSON
  else
    jq "$@"
  fi
}

# --- zones ---

cmd_zones_list() {
  local args=""
  [[ "${1:-}" ]] && args="?name=$1"
  _get "/zones$args" | _jq_check '.result[] | {id, name, status, name_servers}'
}

cmd_zone_get() {
  local zone_id="${1:?Usage: cf zone-get <zone_id>}"
  _get "/zones/$zone_id" | _jq_check '.result | {id, name, status, name_servers, plan: .plan.name}'
}

cmd_zone_id() {
  local domain="${1:?Usage: cf zone-id <domain>}"
  _get "/zones?name=$domain" | _jq_check -r '.result[0].id // empty'
}

# --- DNS records ---

cmd_dns_list() {
  local zone_id="${1:?Usage: cf dns-list <zone_id> [type] [name]}"
  local type="${2:-}" name="${3:-}"
  local qs="?per_page=100"
  [[ "$type" ]] && qs+="&type=$type"
  [[ "$name" ]] && qs+="&name=$name"
  _get "/zones/$zone_id/dns_records$qs" | _jq_check '.result[] | {id, type, name, content, proxied, ttl}'
}

cmd_dns_create() {
  local zone_id="${1:?Usage: cf dns-create <zone_id> <type> <name> <content> [proxied] [ttl]}"
  local type="${2:?}" name="${3:?}" content="${4:?}"
  local proxied="${5:-false}" ttl="${6:-1}"
  local data
  data=$(jq -n --arg t "$type" --arg n "$name" --arg c "$content" \
    --argjson p "$proxied" --argjson ttl "$ttl" \
    '{type:$t, name:$n, content:$c, proxied:$p, ttl:$ttl}')
  _post "/zones/$zone_id/dns_records" "$data" | _jq_check '.result | {id, type, name, content, proxied, ttl}'
}

cmd_dns_update() {
  local zone_id="${1:?Usage: cf dns-update <zone_id> <record_id> <type> <name> <content> [proxied] [ttl]}"
  local record_id="${2:?}" type="${3:?}" name="${4:?}" content="${5:?}"
  local proxied="${6:-false}" ttl="${7:-1}"
  local data
  data=$(jq -n --arg t "$type" --arg n "$name" --arg c "$content" \
    --argjson p "$proxied" --argjson ttl "$ttl" \
    '{type:$t, name:$n, content:$c, proxied:$p, ttl:$ttl}')
  _put "/zones/$zone_id/dns_records/$record_id" "$data" | _jq_check '.result | {id, type, name, content, proxied, ttl}'
}

cmd_dns_delete() {
  local zone_id="${1:?Usage: cf dns-delete <zone_id> <record_id>}"
  local record_id="${2:?}"
  _delete "/zones/$zone_id/dns_records/$record_id" | _jq_check '.'
}

cmd_dns_export() {
  local zone_id="${1:?Usage: cf dns-export <zone_id>}"
  _get "/zones/$zone_id/dns_records?per_page=500" | _jq_check '[.result[] | {type, name, content, proxied, ttl, priority}]'
}

cmd_dns_import() {
  local zone_id="${1:?Usage: cf dns-import <zone_id> <file.json>}"
  local file="${2:?}"
  local count=0
  while IFS= read -r rec; do
    _post "/zones/$zone_id/dns_records" "$rec" | _jq_check '.result | {id, type, name, content}' 2>/dev/null
    ((count++))
  done < <(jq -c '.[]' "$file")
  echo "Imported $count records" >&2
}

# --- zone settings ---

cmd_settings_list() {
  local zone_id="${1:?Usage: cf settings-list <zone_id>}"
  _get "/zones/$zone_id/settings" | _jq_check '.result[] | {id, value}'
}

cmd_setting_get() {
  local zone_id="${1:?Usage: cf setting-get <zone_id> <setting_id>}"
  local setting="${2:?}"
  _get "/zones/$zone_id/settings/$setting" | _jq_check '.result | {id, value}'
}

cmd_setting_set() {
  local zone_id="${1:?Usage: cf setting-set <zone_id> <setting_id> <value>}"
  local setting="${2:?}" value="${3:?}"
  local data
  data=$(jq -n --arg v "$value" '{value:$v}')
  _patch "/zones/$zone_id/settings/$setting" "$data" | _jq_check '.result | {id, value}'
}

# --- SSL ---

cmd_ssl_get() {
  local zone_id="${1:?Usage: cf ssl-get <zone_id>}"
  _get "/zones/$zone_id/settings/ssl" | _jq_check '.result | {id, value}'
}

cmd_ssl_set() {
  local zone_id="${1:?Usage: cf ssl-set <zone_id> <off|flexible|full|strict>}"
  local mode="${2:?}"
  cmd_setting_set "$zone_id" "ssl" "$mode"
}

# --- cache ---

cmd_cache_purge() {
  local zone_id="${1:?Usage: cf cache-purge <zone_id> [url1 url2 ...]}"
  shift
  local data
  if [[ $# -eq 0 ]]; then
    data='{"purge_everything":true}'
  else
    data=$(printf '%s\n' "$@" | jq -R . | jq -sc '{files:.}')
  fi
  _post "/zones/$zone_id/purge_cache" "$data" | _jq_check '.result'
}

# --- page rules ---

cmd_pagerules_list() {
  local zone_id="${1:?Usage: cf pagerules-list <zone_id>}"
  _get "/zones/$zone_id/pagerules" | _jq_check '.result[] | {id, status, targets, actions}'
}

# --- firewall rules (WAF custom rules) ---

cmd_firewall_list() {
  local zone_id="${1:?Usage: cf firewall-list <zone_id>}"
  _get "/zones/$zone_id/firewall/rules" | _jq_check '.result[] | {id, description, action, filter: .filter.expression}'
}

# --- tunnels ---

cmd_tunnels_list() {
  local acct="${CLOUDFLARE_ACCOUNT_ID:?Set CLOUDFLARE_ACCOUNT_ID for tunnel ops}"
  _get "/accounts/$acct/cfd_tunnel" | _jq_check '.result[] | {id, name, status, created_at}'
}

cmd_tunnel_get() {
  local acct="${CLOUDFLARE_ACCOUNT_ID:?Set CLOUDFLARE_ACCOUNT_ID}"
  local tunnel_id="${1:?Usage: cf tunnel-get <tunnel_id>}"
  _get "/accounts/$acct/cfd_tunnel/$tunnel_id" | _jq_check '.result'
}

cmd_tunnel_create() {
  local acct="${CLOUDFLARE_ACCOUNT_ID:?Set CLOUDFLARE_ACCOUNT_ID}"
  local name="${1:?Usage: cf tunnel-create <name>}"
  local secret
  secret=$(openssl rand -base64 32)
  local data
  data=$(jq -n --arg n "$name" --arg s "$secret" '{name:$n, tunnel_secret:$s, config_src:"cloudflare"}')
  _post "/accounts/$acct/cfd_tunnel" "$data" | _jq_check '.result | {id, name, status, created_at}'
}

cmd_tunnel_delete() {
  local acct="${CLOUDFLARE_ACCOUNT_ID:?Set CLOUDFLARE_ACCOUNT_ID}"
  local tunnel_id="${1:?Usage: cf tunnel-delete <tunnel_id>}"
  _delete "/accounts/$acct/cfd_tunnel/$tunnel_id" | _jq_check '.'
}

# --- token verify ---

cmd_verify() {
  _get "/user/tokens/verify" | _jq_check '.result'
}

# --- analytics ---

cmd_analytics() {
  local zone_id="${1:?Usage: cf analytics <zone_id> [since]}"
  local since="${2:--1440}"  # default last 24h in minutes
  _get "/zones/$zone_id/analytics/dashboard?since=$since" | _jq_check '.result.totals'
}

# --- help ---

cmd_help() {
  cat <<'EOF'
cf — Cloudflare API wrapper

Zones:
  zones [domain]              List zones (filter by domain)
  zone-get <zone_id>          Zone details
  zone-id <domain>            Get zone ID from domain name

DNS:
  dns-list <z> [type] [name]  List DNS records
  dns-create <z> <type> <name> <content> [proxied] [ttl]
  dns-update <z> <rec_id> <type> <name> <content> [proxied] [ttl]
  dns-delete <z> <rec_id>     Delete a record
  dns-export <z>              Export records as JSON
  dns-import <z> <file.json>  Import records from JSON

SSL & Settings:
  ssl-get <z>                 Current SSL mode
  ssl-set <z> <mode>          Set SSL (off/flexible/full/strict)
  settings-list <z>           All zone settings
  setting-get <z> <key>       Get a setting
  setting-set <z> <key> <val> Update a setting

Cache:
  cache-purge <z> [urls...]   Purge URLs or everything

Tunnels (requires CLOUDFLARE_ACCOUNT_ID):
  tunnels-list                List tunnels
  tunnel-get <id>             Tunnel details
  tunnel-create <name>        Create a tunnel
  tunnel-delete <id>          Delete a tunnel

Other:
  firewall-list <z>           List firewall rules
  pagerules-list <z>          List page rules
  analytics <z> [since_min]   Zone analytics (default: 24h)
  verify                      Verify API token
  help                        This message
EOF
}

# --- dispatch ---

cmd="${1:-help}"
shift 2>/dev/null || true

case "$cmd" in
  help|--help|-h)  cmd_help ;;
  verify)          cmd_verify "$@" ;;
  zones|zones-list) cmd_zones_list "$@" ;;
  zone-get)        cmd_zone_get "$@" ;;
  zone-id)         cmd_zone_id "$@" ;;
  dns-list)        cmd_dns_list "$@" ;;
  dns-create)      cmd_dns_create "$@" ;;
  dns-update)      cmd_dns_update "$@" ;;
  dns-delete)      cmd_dns_delete "$@" ;;
  dns-export)      cmd_dns_export "$@" ;;
  dns-import)      cmd_dns_import "$@" ;;
  settings-list)   cmd_settings_list "$@" ;;
  setting-get)     cmd_setting_get "$@" ;;
  setting-set)     cmd_setting_set "$@" ;;
  ssl-get)         cmd_ssl_get "$@" ;;
  ssl-set)         cmd_ssl_set "$@" ;;
  cache-purge)     cmd_cache_purge "$@" ;;
  pagerules-list)  cmd_pagerules_list "$@" ;;
  firewall-list)   cmd_firewall_list "$@" ;;
  tunnels-list)    cmd_tunnels_list "$@" ;;
  tunnel-get)      cmd_tunnel_get "$@" ;;
  tunnel-create)   cmd_tunnel_create "$@" ;;
  tunnel-delete)   cmd_tunnel_delete "$@" ;;
  analytics)       cmd_analytics "$@" ;;
  *) echo "Unknown command: $cmd (try 'cf help')" >&2; exit 1 ;;
esac
```

