---
name: godaddy
description: Complete GoDaddy API skill with shell scripts + MCP server for domains, DNS, certificates, shoppers, subscriptions, agreements, countries, and aftermarket listings.
homepage: https://developer.godaddy.com/doc
metadata: {"openclaw": {"emoji": "🌐", "requires": {"bins": ["bash", "curl", "jq", "node", "npm"]}}}
---

# GoDaddy API

## Setup

```bash
export GODADDY_API_BASE_URL="https://api.godaddy.com"  # or https://api.ote-godaddy.com
export GODADDY_API_KEY="your-key"
export GODADDY_API_SECRET="your-secret"
```

Keys: <https://developer.godaddy.com/keys>

## Shell scripts

- `scripts/gd-domains.sh` — list/get/availability, validate purchase, purchase, renew, transfer, update, update contacts, delete, privacy on/off, domain agreements get/accept
- `scripts/gd-dns.sh` — get all/type/name, patch add, replace all/type/type+name, delete type+name
- `scripts/gd-certs.sh` — create/validate/get/actions/download/renew/reissue/revoke/verify domain control
- `scripts/gd-shoppers.sh` — get/update/delete shopper
- `scripts/gd-subscriptions.sh` — list/get/cancel subscription
- `scripts/gd-agreements.sh` — list legal agreements
- `scripts/gd-countries.sh` — list countries
- `scripts/gd-aftermarket.sh` — list/get aftermarket listings

Destructive/financial actions prompt for confirmation.

## MCP server

Path: `scripts/mcp-server/`

```bash
cd scripts/mcp-server
npm install
npm run build
node dist/index.js
```

Exposes MCP tools for all skill operations (domains, DNS, certs, shoppers, subscriptions, agreements, countries, aftermarket).

Example MCP config:

```json
{
  "mcpServers": {
    "godaddy": {
      "command": "node",
      "args": ["path/to/mcp-server/dist/index.js"],
      "env": {
        "GODADDY_API_BASE_URL": "https://api.godaddy.com",
        "GODADDY_API_KEY": "",
        "GODADDY_API_SECRET": ""
      }
    }
  }
}
```

## References

- `references/endpoints.md` — complete endpoint map
- `references/auth-and-env.md` — auth/env setup
- `references/request-bodies.md` — payload examples
- `references/error-handling.md` — troubleshooting
- `references/safety-playbook.md` — safe operation patterns

## [Additional Markdown]

### references/auth-and-env.md

# Authentication & Environment Setup

## Getting API Credentials

1. Go to <https://developer.godaddy.com/keys>
2. Create a new API key (choose "Production" or "OTE" for testing)
3. Save your **API Key** and **API Secret** securely

## Environment Variables

Set these in your shell:

```bash
# For production
export GODADDY_API_BASE_URL="https://api.godaddy.com"
export GODADDY_API_KEY="your-key-here"
export GODADDY_API_SECRET="your-secret-here"

# For OTE (test environment)
export GODADDY_API_BASE_URL="https://api.ote-godaddy.com"
export GODADDY_API_KEY="your-ote-key"
export GODADDY_API_SECRET="your-ote-secret"
```

Add to `~/.zshrc` or `~/.bashrc` for persistence:

```bash
echo 'export GODADDY_API_KEY="..."' >> ~/.zshrc
echo 'export GODADDY_API_SECRET="..."' >> ~/.zshrc
echo 'export GODADDY_API_BASE_URL="https://api.godaddy.com"' >> ~/.zshrc
source ~/.zshrc
```

## Authorization Header Format

All API calls use this header:

```
Authorization: sso-key <API_KEY>:<API_SECRET>
```

Example:
```
Authorization: sso-key dGVzdGtleToxMjM0:dGVzdHNlY3JldDo1Njc4
```

## Testing Authentication

Run a simple list domains call:

```bash
./scripts/gd-domains.sh list
```

If auth works, you'll see JSON output. If not, check:
- Environment variables are set correctly
- API key/secret are valid and not expired
- You're using the correct base URL (production vs OTE)

### references/endpoints.md

# GoDaddy API Endpoints Reference

Base URLs:
- Production: `https://api.godaddy.com`
- OTE (test): `https://api.ote-godaddy.com`

## Domains

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/domains` | List domains |
| GET | `/v1/domains/{domain}` | Get domain details |
| GET | `/v1/domains/available?domain={domain}&checkType={FAST\|FULL}&forTransfer={bool}` | Check single availability/transfer |
| POST | `/v1/domains/available?checkType={FAST\|FULL}` | Bulk availability (body: `string[]`) |
| POST | `/v1/domains/purchase/validate` | Validate purchase payload |
| POST | `/v1/domains/purchase` | Purchase domain |
| POST | `/v1/domains/{domain}/renew` | Renew domain |
| POST | `/v1/domains/{domain}/transfer` | Transfer domain in |
| PATCH | `/v1/domains/{domain}` | Update domain settings |
| PATCH | `/v1/domains/{domain}/contacts` | Update domain contacts |
| DELETE | `/v1/domains/{domain}` | Cancel/delete domain |
| PUT | `/v1/domains/{domain}/privacy` | Enable privacy |
| DELETE | `/v1/domains/{domain}/privacy` | Disable privacy |
| GET | `/v1/domains/agreements` | Get domain purchase/transfer agreements |
| POST | `/v1/domains/agreements` | Accept domain agreements |

## DNS

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/domains/{domain}/records` | Get all DNS records |
| GET | `/v1/domains/{domain}/records/{type}` | Get records by type |
| GET | `/v1/domains/{domain}/records/{type}/{name}` | Get records by type+name |
| PATCH | `/v1/domains/{domain}/records` | Add/update DNS records |
| PUT | `/v1/domains/{domain}/records` | Replace all DNS records |
| PUT | `/v1/domains/{domain}/records/{type}` | Replace records for type |
| PUT | `/v1/domains/{domain}/records/{type}/{name}` | Replace records for type+name |
| DELETE | `/v1/domains/{domain}/records/{type}/{name}` | Delete records for type+name |

## Certificates

| Method | Endpoint | Description |
|---|---|---|
| POST | `/v1/certificates` | Create certificate order |
| POST | `/v1/certificates/validate` | Validate certificate order payload |
| GET | `/v1/certificates/{certificateId}` | Get certificate details |
| GET | `/v1/certificates/{certificateId}/actions` | Get certificate actions |
| GET | `/v1/certificates/{certificateId}/download` | Download certificate |
| POST | `/v1/certificates/{certificateId}/renew` | Renew certificate |
| POST | `/v1/certificates/{certificateId}/reissue` | Reissue certificate |
| POST | `/v1/certificates/{certificateId}/revoke` | Revoke certificate |
| POST | `/v1/certificates/{certificateId}/verifyDomainControl` | Verify domain control |

## Shoppers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/shoppers/{shopperId}` | Get shopper details |
| PATCH | `/v1/shoppers/{shopperId}` | Update shopper |
| DELETE | `/v1/shoppers/{shopperId}` | Delete shopper |

## Subscriptions

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/subscriptions` | List subscriptions |
| GET | `/v1/subscriptions/{subscriptionId}` | Get subscription details |
| POST | `/v1/subscriptions/{subscriptionId}/cancel` | Cancel subscription |

## Agreements / metadata

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/agreements` | List legal agreements |
| GET | `/v1/countries` | List countries |

## Aftermarket

| Method | Endpoint | Description |
|---|---|---|
| GET | `/v1/aftermarket/listings` | List aftermarket listings |
| GET | `/v1/aftermarket/listings/{listingId}` | Get listing details |

## Notes

- DNS types include `A`, `AAAA`, `CNAME`, `TXT`, `MX`, `SRV`, `NS`, `CAA`, etc.
- GoDaddy typically enforces ~60 requests/minute per endpoint.
- OTE is recommended for testing and is less restricted than production.

### references/error-handling.md

# Error Handling

## Common HTTP Status Codes

### 401 Unauthorized
**Cause**: Invalid or missing API credentials

**Solutions**:
- Check `GODADDY_API_KEY` is set correctly
- Check `GODADDY_API_SECRET` is set correctly
- Verify credentials at <https://developer.godaddy.com/keys>
- Ensure no extra whitespace in env vars

### 403 Forbidden / ACCESS_DENIED
**Cause**: Valid auth but account doesn't meet production API requirements

GoDaddy locks production endpoints based on account size:
- **Availability API**: Requires **50+ domains** in account
- **Management & DNS APIs**: Requires **10+ domains** OR **Discount Domain Club – Domain Pro Plan**

**Solutions**:
- **Quick fix**: Use OTE environment for testing (`export GODADDY_API_BASE_URL="https://api.ote-godaddy.com"`)
- **Unlock production**: Subscribe to Discount Domain Club – Domain Pro Plan (also gives lower domain pricing)
- **Accumulate domains**: Once you have 10+ domains, management/DNS APIs unlock automatically
- For purchases: verify Good as Gold funding is enabled

**Common scenario**: You create a production API key, call `/v1/domains`, get `ACCESS_DENIED` or empty results — your account just doesn't meet the domain count threshold.

### 404 Not Found
**Cause**: Resource doesn't exist

**Solutions**:
- Verify domain name spelling
- Check domain is in your account
- Confirm endpoint URL is correct

### 422 Unprocessable Entity
**Cause**: Request payload is malformed or invalid

**Solutions**:
- Validate JSON syntax with `jq`
- Check required fields are present
- Verify data types (strings, numbers, booleans)
- Review payload examples in [request-bodies.md](request-bodies.md)
- Use `/v1/domains/purchase/validate` before actual purchase

### 429 Too Many Requests
**Cause**: Rate limit exceeded (60 requests/min per endpoint)

**Solutions**:
- Wait 60 seconds before retrying
- Implement exponential backoff
- Batch operations when possible
- Consider caching responses

### 500 Internal Server Error
**Cause**: GoDaddy API issue

**Solutions**:
- Retry after a few seconds
- Check GoDaddy status page
- If persistent, contact GoDaddy support

## Error Response Format

Typical error response:
```json
{
  "code": "INVALID_BODY",
  "message": "Request body doesn't fulfill schema",
  "fields": [
    {
      "path": "contactAdmin.email",
      "message": "Invalid email format"
    }
  ]
}
```

## Debugging Tips

1. **Test in OTE first**: Use `https://api.ote-godaddy.com` to test without affecting production
2. **Validate JSON**: Run `cat payload.json | jq .` before sending
3. **Inspect curl output**: Add `-v` flag to curl for verbose debugging
4. **Check response**: Pipe output to `jq` for readable formatting
5. **Redact secrets**: Never log `GODADDY_API_KEY` or `GODADDY_API_SECRET`

## Example Debug Session

```bash
# Test auth
./scripts/gd-domains.sh list

# If 401, check env
echo "Key: ${GODADDY_API_KEY}"
echo "Secret: ${GODADDY_API_SECRET:0:5}..." # partial for security
echo "URL: ${GODADDY_API_BASE_URL}"

# Validate JSON payload
cat payload.json | jq .

# Test with verbose curl
curl -v -X GET "${GODADDY_API_BASE_URL}/v1/domains" \
  -H "Authorization: sso-key ${GODADDY_API_KEY}:${GODADDY_API_SECRET}" \
  -H "Accept: application/json"
```

### references/request-bodies.md

# Request Body Schemas

## Domain Purchase

```json
{
  "domain": "example.com",
  "privacy": true,
  "nameServers": ["ns01.domaincontrol.com", "ns02.domaincontrol.com"],
  "consent": {
    "agreedBy": "192.0.2.1",
    "agreedAt": "2024-01-01T00:00:00Z",
    "agreementKeys": ["DNRA"]
  },
  "period": 1,
  "contactAdmin": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "john@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  },
  "contactRegistrant": { /* same as contactAdmin */ },
  "contactBilling": { /* same as contactAdmin */ },
  "contactTech": { /* same as contactAdmin */ }
}
```

## Domain Renewal

```json
{
  "period": 1
}
```

## DNS Record (single)

```json
{
  "type": "A",
  "name": "@",
  "data": "192.0.2.1",
  "ttl": 3600
}
```

## DNS Records (array for add/replace)

```json
[
  {
    "type": "A",
    "name": "@",
    "data": "192.0.2.1",
    "ttl": 3600
  },
  {
    "type": "CNAME",
    "name": "www",
    "data": "example.com",
    "ttl": 3600
  },
  {
    "type": "TXT",
    "name": "_acme-challenge",
    "data": "verification-token-here",
    "ttl": 600
  },
  {
    "type": "MX",
    "name": "@",
    "data": "mail.example.com",
    "priority": 10,
    "ttl": 3600
  }
]
```

## Bulk Availability Check

```json
["example.com", "example.net", "example.org"]
```

## Certificate Order

```json
{
  "type": "DV_SSL",
  "commonName": "example.com",
  "period": 1,
  "productId": "ssl123",
  "slotSize": "5"
}
```

## Notes

- Use templates in `assets/payload-templates/` as starting points
- Always validate JSON before sending
- Check required fields per endpoint in official docs
- TTL is in seconds (common values: 600, 1800, 3600, 86400)
- Priority field only for MX/SRV records

### references/safety-playbook.md

# Safety Playbook

## High-Risk Operations

These operations require explicit confirmation:

### 💰 Financial (costs money)
- Domain purchase
- Domain renewal
- Certificate purchase/renewal

### 🔥 Destructive (irreversible or high-impact)
- DNS replace-all (wipes all records)
- DNS delete
- Domain cancellation
- Certificate revocation

## Confirmation Pattern

All high-risk scripts implement this pattern:

```bash
echo "⚠️  WARNING: [description of action and consequences]" >&2
echo "Details: [show payload or parameters]" >&2
read -p "Continue? [y/N] " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "Aborted." >&2
  exit 1
fi
# ... proceed with operation
```

## Pre-Flight Checklist

Before executing high-risk operations:

### Domain Purchase
- [ ] Verified domain availability
- [ ] Validated purchase payload JSON
- [ ] Confirmed pricing and period
- [ ] Checked Good as Gold funding
- [ ] Reviewed contact information
- [ ] Confirmed consent agreements

### Domain Renewal
- [ ] Verified domain is eligible for renewal
- [ ] Confirmed renewal period
- [ ] Checked account balance

### DNS Replace-All
- [ ] Backed up current DNS records (`./scripts/gd-dns.sh get <domain>`)
- [ ] Reviewed replacement payload
- [ ] Tested in OTE environment first (if possible)
- [ ] Confirmed no critical services will break

### DNS Delete
- [ ] Verified record is not critical
- [ ] Confirmed no services depend on it
- [ ] Documented reason for deletion

### Certificate Revocation
- [ ] Confirmed certificate is no longer needed
- [ ] Reviewed impact on services
- [ ] Have replacement certificate ready (if needed)

## Testing Strategy

**Always test in OTE first:**

1. Set up OTE environment:
   ```bash
   export GODADDY_API_BASE_URL="https://api.ote-godaddy.com"
   export GODADDY_API_KEY="your-ote-key"
   export GODADDY_API_SECRET="your-ote-secret"
   ```

2. Run operation in OTE
3. Verify results
4. Switch to production:
   ```bash
   export GODADDY_API_BASE_URL="https://api.godaddy.com"
   export GODADDY_API_KEY="your-prod-key"
   export GODADDY_API_SECRET="your-prod-secret"
   ```

## Recovery Procedures

### Accidentally deleted DNS records
- Restore from backup (if taken)
- Contact GoDaddy support for historical data
- Reconfigure from documentation

### Purchased wrong domain
- Domain purchases are generally non-refundable
- Contact GoDaddy support immediately
- May be eligible for Good as Gold credit

### Broke DNS for live service
- Use GoDaddy web UI for emergency fix
- Update records via API once stabilized
- Document incident for post-mortem

## Best Practices

1. **Backup before changes**: Always export current state before modifications
2. **Test in OTE**: Use test environment for workflow validation
3. **One change at a time**: Don't batch unrelated operations
4. **Document changes**: Keep audit trail of what was changed and why
5. **Verify after change**: Confirm operation succeeded as expected
6. **Monitor impact**: Watch for downstream effects (email, web, etc.)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "solarx56",
  "slug": "godaddy-api",
  "displayName": "GoDaddy API",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771466543703,
    "commit": "https://github.com/openclaw/skills/commit/4d1b91eb7cd1d593c91b2c65786b77ef292826c8"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771285766624,
      "commit": "https://github.com/openclaw/skills/commit/8550e8cc5075fd40c6d4b613765cd69a25a3b975"
    }
  ]
}
```

### assets/payload-templates/certificate-create.json

```json
{
  "type": "DV_SSL",
  "commonName": "example.com",
  "period": 1,
  "productId": "ssl123",
  "slotSize": "5",
  "contact": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "admin@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  }
}
```

### assets/payload-templates/dns-records-replace.json

```json
[
  {
    "type": "A",
    "name": "@",
    "data": "192.0.2.1",
    "ttl": 3600
  },
  {
    "type": "A",
    "name": "www",
    "data": "192.0.2.1",
    "ttl": 3600
  },
  {
    "type": "CNAME",
    "name": "blog",
    "data": "example.com",
    "ttl": 3600
  },
  {
    "type": "MX",
    "name": "@",
    "data": "mail.example.com",
    "priority": 10,
    "ttl": 3600
  },
  {
    "type": "TXT",
    "name": "@",
    "data": "v=spf1 include:_spf.example.com ~all",
    "ttl": 3600
  },
  {
    "type": "TXT",
    "name": "_dmarc",
    "data": "v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com",
    "ttl": 3600
  }
]
```

### assets/payload-templates/purchase-domain.json

```json
{
  "domain": "example.com",
  "privacy": true,
  "nameServers": [
    "ns01.domaincontrol.com",
    "ns02.domaincontrol.com"
  ],
  "consent": {
    "agreedBy": "192.0.2.1",
    "agreedAt": "2024-01-01T00:00:00Z",
    "agreementKeys": ["DNRA"]
  },
  "period": 1,
  "contactAdmin": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "john@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  },
  "contactRegistrant": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "john@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  },
  "contactBilling": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "john@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  },
  "contactTech": {
    "nameFirst": "John",
    "nameLast": "Doe",
    "email": "john@example.com",
    "phone": "+1.5555551234",
    "addressMailing": {
      "address1": "123 Main St",
      "city": "Anytown",
      "state": "CA",
      "postalCode": "12345",
      "country": "US"
    }
  }
}
```

### scripts/gd-aftermarket.sh

```shell
#!/usr/bin/env bash
#
# gd-aftermarket.sh - GoDaddy aftermarket listings operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

usage() {
  cat <<EOF
Usage:
  $0 list [queryString]
  $0 get <listingId>

Example queryString:
  status=ACTIVE&pageSize=50&pageNumber=1
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  list)
    query="${1:-}"
    if [[ -n "$query" ]]; then
      gd_api GET "/v1/aftermarket/listings?${query}" | jq .
    else
      gd_api GET "/v1/aftermarket/listings" | jq .
    fi
    ;;

  get)
    listing_id="${1:?listingId required}"
    gd_api GET "/v1/aftermarket/listings/${listing_id}" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-agreements.sh

```shell
#!/usr/bin/env bash
#
# gd-agreements.sh - GoDaddy legal agreements operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

usage() {
  cat <<EOF
Usage:
  $0 list [queryString]

Example queryString:
  product=domain&marketId=en-US
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  list)
    query="${1:-}"
    if [[ -n "$query" ]]; then
      gd_api GET "/v1/agreements?${query}" | jq .
    else
      gd_api GET "/v1/agreements" | jq .
    fi
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-api.sh

```shell
#!/usr/bin/env bash
#
# gd-api.sh - Base helper for GoDaddy API calls
#
set -euo pipefail

: "${GODADDY_API_BASE_URL:?Set GODADDY_API_BASE_URL}"
: "${GODADDY_API_KEY:?Set GODADDY_API_KEY}"
: "${GODADDY_API_SECRET:?Set GODADDY_API_SECRET}"

gd_api() {
  local method="$1" path="$2" body="${3:-}"
  
  if [[ -n "$body" ]]; then
    curl -sS -X "$method" "${GODADDY_API_BASE_URL}${path}" \
      -H "Authorization: sso-key ${GODADDY_API_KEY}:${GODADDY_API_SECRET}" \
      -H "Accept: application/json" \
      -H "Content-Type: application/json" \
      --data "$body"
  else
    curl -sS -X "$method" "${GODADDY_API_BASE_URL}${path}" \
      -H "Authorization: sso-key ${GODADDY_API_KEY}:${GODADDY_API_SECRET}" \
      -H "Accept: application/json"
  fi
}

# Export for use by other scripts
export -f gd_api
```

### scripts/gd-certs.sh

```shell
#!/usr/bin/env bash
#
# gd-certs.sh - GoDaddy certificate operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

confirm() {
  local msg="$1"
  read -r -p "${msg} [y/N] " reply
  [[ "$reply" =~ ^[Yy]$ ]]
}

require_file() {
  local file="$1"
  [[ -f "$file" ]] || { echo "Error: File not found: $file" >&2; exit 1; }
}

usage() {
  cat <<EOF
Usage:
  $0 create <payload.json>
  $0 validate <payload.json>
  $0 get <certificateId>
  $0 actions <certificateId>
  $0 download <certificateId>
  $0 renew <certificateId> <payload.json>
  $0 reissue <certificateId> <payload.json>
  $0 revoke <certificateId> <payload.json>
  $0 verify-domain-control <certificateId> <payload.json>
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  create)
    file="${1:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This creates a certificate order and may charge your account." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/certificates" "$(cat "$file")" | jq .
    ;;

  validate)
    file="${1:?JSON payload file required}"
    require_file "$file"
    gd_api POST "/v1/certificates/validate" "$(cat "$file")" | jq .
    ;;

  get)
    certificate_id="${1:?certificateId required}"
    gd_api GET "/v1/certificates/${certificate_id}" | jq .
    ;;

  actions)
    certificate_id="${1:?certificateId required}"
    gd_api GET "/v1/certificates/${certificate_id}/actions" | jq .
    ;;

  download)
    certificate_id="${1:?certificateId required}"
    gd_api GET "/v1/certificates/${certificate_id}/download" | jq .
    ;;

  renew)
    certificate_id="${1:?certificateId required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This may renew certificate ${certificate_id} and charge your account." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/certificates/${certificate_id}/renew" "$(cat "$file")" | jq .
    ;;

  reissue)
    certificate_id="${1:?certificateId required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    gd_api POST "/v1/certificates/${certificate_id}/reissue" "$(cat "$file")" | jq .
    ;;

  revoke)
    certificate_id="${1:?certificateId required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This will revoke certificate ${certificate_id}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/certificates/${certificate_id}/revoke" "$(cat "$file")" | jq .
    ;;

  verify-domain-control)
    certificate_id="${1:?certificateId required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    gd_api POST "/v1/certificates/${certificate_id}/verifyDomainControl" "$(cat "$file")" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-countries.sh

```shell
#!/usr/bin/env bash
#
# gd-countries.sh - GoDaddy country metadata operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

usage() {
  cat <<EOF
Usage:
  $0 list
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  list)
    gd_api GET "/v1/countries" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-dns.sh

```shell
#!/usr/bin/env bash
#
# gd-dns.sh - GoDaddy DNS record operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

confirm() {
  local msg="$1"
  read -r -p "${msg} [y/N] " reply
  [[ "$reply" =~ ^[Yy]$ ]]
}

require_file() {
  local file="$1"
  [[ -f "$file" ]] || { echo "Error: File not found: $file" >&2; exit 1; }
}

usage() {
  cat <<EOF
Usage:
  $0 get-all <domain>
  $0 get-type <domain> <type>
  $0 get <domain> <type> <name>
  $0 add <domain> <records.json>
  $0 replace-all <domain> <records.json>
  $0 replace-type <domain> <type> <records.json>
  $0 replace-type-name <domain> <type> <name> <records.json>
  $0 delete-type-name <domain> <type> <name>

Types: A, AAAA, CNAME, TXT, MX, SRV, NS, etc.
Name: Use @ for apex, or subdomain name
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  get-all)
    domain="${1:?Domain required}"
    gd_api GET "/v1/domains/${domain}/records" | jq .
    ;;

  get-type)
    domain="${1:?Domain required}"
    type="${2:?Type required}"
    gd_api GET "/v1/domains/${domain}/records/${type}" | jq .
    ;;

  get)
    domain="${1:?Domain required}"
    type="${2:?Type required}"
    name="${3:?Name required}"
    gd_api GET "/v1/domains/${domain}/records/${type}/${name}" | jq .
    ;;

  add)
    domain="${1:?Domain required}"
    file="${2:?JSON file required}"
    require_file "$file"
    gd_api PATCH "/v1/domains/${domain}/records" "$(cat "$file")" | jq .
    ;;

  replace-all)
    domain="${1:?Domain required}"
    file="${2:?JSON file required}"
    require_file "$file"
    echo "⚠️  WARNING: This will REPLACE ALL DNS RECORDS for ${domain}." >&2
    echo "Payload: $(jq -c . "$file")" >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api PUT "/v1/domains/${domain}/records" "$(cat "$file")" | jq .
    ;;

  replace-type)
    domain="${1:?Domain required}"
    type="${2:?Type required}"
    file="${3:?JSON file required}"
    require_file "$file"
    echo "⚠️  WARNING: This will replace all ${type} records for ${domain}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api PUT "/v1/domains/${domain}/records/${type}" "$(cat "$file")" | jq .
    ;;

  replace-type-name)
    domain="${1:?Domain required}"
    type="${2:?Type required}"
    name="${3:?Name required}"
    file="${4:?JSON file required}"
    require_file "$file"
    gd_api PUT "/v1/domains/${domain}/records/${type}/${name}" "$(cat "$file")" | jq .
    ;;

  delete-type-name)
    domain="${1:?Domain required}"
    type="${2:?Type required}"
    name="${3:?Name required}"
    echo "⚠️  WARNING: This will delete ${type} record '${name}' for ${domain}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api DELETE "/v1/domains/${domain}/records/${type}/${name}" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-domains.sh

```shell
#!/usr/bin/env bash
#
# gd-domains.sh - GoDaddy domain operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

confirm() {
  local msg="$1"
  read -r -p "${msg} [y/N] " reply
  [[ "$reply" =~ ^[Yy]$ ]]
}

require_file() {
  local file="$1"
  [[ -f "$file" ]] || { echo "Error: File not found: $file" >&2; exit 1; }
}

usage() {
  cat <<EOF
Usage:
  $0 list
  $0 get <domain>
  $0 available <domain> [FAST|FULL] [forTransfer=true|false]
  $0 available-bulk <file.json> [FAST|FULL]
  $0 validate-purchase <payload.json>
  $0 purchase <payload.json>
  $0 renew <domain> <periodYears>
  $0 transfer <domain> <payload.json>
  $0 update <domain> <payload.json>
  $0 update-contacts <domain> <contacts.json>
  $0 delete <domain>
  $0 privacy-enable <domain>
  $0 privacy-disable <domain>
  $0 agreements-get [queryString]
  $0 agreements-accept <payload.json>

Notes:
  - agreements-get queryString example: tlds=com,net&privacy=true&forTransfer=false
  - update / update-contacts payloads are sent as-is (see references/request-bodies.md)
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  list)
    gd_api GET "/v1/domains" | jq .
    ;;

  get)
    domain="${1:?Domain required}"
    gd_api GET "/v1/domains/${domain}" | jq .
    ;;

  available)
    domain="${1:?Domain required}"
    check_type="${2:-FAST}"
    for_transfer="${3:-false}"
    gd_api GET "/v1/domains/available?domain=${domain}&checkType=${check_type}&forTransfer=${for_transfer}" | jq .
    ;;

  available-bulk)
    file="${1:?JSON file required}"
    check_type="${2:-FAST}"
    require_file "$file"
    gd_api POST "/v1/domains/available?checkType=${check_type}" "$(cat "$file")" | jq .
    ;;

  validate-purchase)
    file="${1:?JSON payload file required}"
    require_file "$file"
    gd_api POST "/v1/domains/purchase/validate" "$(cat "$file")" | jq .
    ;;

  purchase)
    file="${1:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This will purchase a domain and charge your account." >&2
    echo "Payload: $(jq -c . "$file")" >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/domains/purchase" "$(cat "$file")" | jq .
    ;;

  renew)
    domain="${1:?Domain required}"
    period="${2:?Period (years) required}"
    echo "⚠️  WARNING: This will renew ${domain} for ${period} year(s) and charge your account." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/domains/${domain}/renew" "{\"period\": ${period}}" | jq .
    ;;

  transfer)
    domain="${1:?Domain required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This may initiate a paid transfer for ${domain}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/domains/${domain}/transfer" "$(cat "$file")" | jq .
    ;;

  update)
    domain="${1:?Domain required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    gd_api PATCH "/v1/domains/${domain}" "$(cat "$file")" | jq .
    ;;

  update-contacts)
    domain="${1:?Domain required}"
    file="${2:?JSON contacts payload file required}"
    require_file "$file"
    gd_api PATCH "/v1/domains/${domain}/contacts" "$(cat "$file")" | jq .
    ;;

  delete)
    domain="${1:?Domain required}"
    echo "⚠️  WARNING: This will cancel/delete ${domain}. This may be irreversible." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api DELETE "/v1/domains/${domain}" | jq .
    ;;

  privacy-enable)
    domain="${1:?Domain required}"
    echo "⚠️  WARNING: This may incur privacy-protection charges for ${domain}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api PUT "/v1/domains/${domain}/privacy" "{}" | jq .
    ;;

  privacy-disable)
    domain="${1:?Domain required}"
    echo "⚠️  WARNING: This will disable privacy protection for ${domain}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api DELETE "/v1/domains/${domain}/privacy" | jq .
    ;;

  agreements-get)
    query="${1:-}"
    if [[ -n "$query" ]]; then
      gd_api GET "/v1/domains/agreements?${query}" | jq .
    else
      gd_api GET "/v1/domains/agreements" | jq .
    fi
    ;;

  agreements-accept)
    file="${1:?JSON payload file required}"
    require_file "$file"
    echo "⚠️  WARNING: This records legal agreement acceptance." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api POST "/v1/domains/agreements" "$(cat "$file")" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-shoppers.sh

```shell
#!/usr/bin/env bash
#
# gd-shoppers.sh - GoDaddy shopper operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

confirm() {
  local msg="$1"
  read -r -p "${msg} [y/N] " reply
  [[ "$reply" =~ ^[Yy]$ ]]
}

require_file() {
  local file="$1"
  [[ -f "$file" ]] || { echo "Error: File not found: $file" >&2; exit 1; }
}

usage() {
  cat <<EOF
Usage:
  $0 get <shopperId>
  $0 update <shopperId> <payload.json>
  $0 delete <shopperId>
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  get)
    shopper_id="${1:?shopperId required}"
    gd_api GET "/v1/shoppers/${shopper_id}" | jq .
    ;;

  update)
    shopper_id="${1:?shopperId required}"
    file="${2:?JSON payload file required}"
    require_file "$file"
    gd_api PATCH "/v1/shoppers/${shopper_id}" "$(cat "$file")" | jq .
    ;;

  delete)
    shopper_id="${1:?shopperId required}"
    echo "⚠️  WARNING: This will delete shopper ${shopper_id}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    gd_api DELETE "/v1/shoppers/${shopper_id}" | jq .
    ;;

  *)
    usage
    ;;
esac
```

### scripts/gd-subscriptions.sh

```shell
#!/usr/bin/env bash
#
# gd-subscriptions.sh - GoDaddy subscription operations
#
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${SCRIPT_DIR}/gd-api.sh"

confirm() {
  local msg="$1"
  read -r -p "${msg} [y/N] " reply
  [[ "$reply" =~ ^[Yy]$ ]]
}

usage() {
  cat <<EOF
Usage:
  $0 list
  $0 get <subscriptionId>
  $0 cancel <subscriptionId> [payload.json]
EOF
  exit 1
}

cmd="${1:-}"
shift || true

case "$cmd" in
  list)
    gd_api GET "/v1/subscriptions" | jq .
    ;;

  get)
    subscription_id="${1:?subscriptionId required}"
    gd_api GET "/v1/subscriptions/${subscription_id}" | jq .
    ;;

  cancel)
    subscription_id="${1:?subscriptionId required}"
    file="${2:-}"
    echo "⚠️  WARNING: This will cancel subscription ${subscription_id}." >&2
    confirm "Continue?" || { echo "Aborted." >&2; exit 1; }
    if [[ -n "$file" ]]; then
      [[ -f "$file" ]] || { echo "Error: File not found: $file" >&2; exit 1; }
      gd_api POST "/v1/subscriptions/${subscription_id}/cancel" "$(cat "$file")" | jq .
    else
      gd_api POST "/v1/subscriptions/${subscription_id}/cancel" "{}" | jq .
    fi
    ;;

  *)
    usage
    ;;
esac
```

### scripts/mcp-server/package.json

```json
{
  "name": "godaddy-mcp-server",
  "version": "1.0.0",
  "description": "MCP server exposing GoDaddy API operations",
  "type": "module",
  "main": "dist/index.js",
  "bin": {
    "godaddy-mcp-server": "dist/index.js"
  },
  "scripts": {
    "build": "tsc -p tsconfig.json",
    "start": "node dist/index.js"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.17.4",
    "zod": "^3.24.1",
    "zod-to-json-schema": "^3.23.5"
  },
  "devDependencies": {
    "typescript": "^5.7.3",
    "@types/node": "^22.10.2"
  }
}
```

### scripts/mcp-server/src/index.ts

```typescript
#!/usr/bin/env node
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { z } from "zod";
import { zodToJsonSchema } from "zod-to-json-schema";

const baseUrl = process.env.GODADDY_API_BASE_URL;
const apiKey = process.env.GODADDY_API_KEY;
const apiSecret = process.env.GODADDY_API_SECRET;

if (!baseUrl || !apiKey || !apiSecret) {
  console.error("Missing required env vars: GODADDY_API_BASE_URL, GODADDY_API_KEY, GODADDY_API_SECRET");
  process.exit(1);
}

type ToolDef = {
  name: string;
  description: string;
  schema: z.ZodTypeAny;
  handler: (input: any) => Promise<unknown>;
};

const doRequest = async (method: string, path: string, query?: Record<string, unknown>, body?: unknown) => {
  const url = new URL(path, baseUrl);
  if (query) {
    for (const [k, v] of Object.entries(query)) {
      if (v !== undefined && v !== null) url.searchParams.set(k, String(v));
    }
  }

  const res = await fetch(url.toString(), {
    method,
    headers: {
      Authorization: `sso-key ${apiKey}:${apiSecret}`,
      Accept: "application/json",
      ...(body !== undefined ? { "Content-Type": "application/json" } : {}),
    },
    ...(body !== undefined ? { body: JSON.stringify(body) } : {}),
  });

  const text = await res.text();
  let parsed: unknown = text;
  try {
    parsed = text ? JSON.parse(text) : null;
  } catch {
    // keep text fallback
  }

  return {
    status: res.status,
    ok: res.ok,
    path,
    method,
    data: parsed,
  };
};

const str = z.string().min(1);
const queryStr = z.string().optional();
const jsonAny = z.any();

const tools: ToolDef[] = [
  {
    name: "domains_list",
    description: "List domains",
    schema: z.object({}),
    handler: async () => doRequest("GET", "/v1/domains"),
  },
  {
    name: "domains_get",
    description: "Get domain details",
    schema: z.object({ domain: str }),
    handler: async ({ domain }) => doRequest("GET", `/v1/domains/${domain}`),
  },
  {
    name: "domains_available",
    description: "Check domain availability",
    schema: z.object({ domain: str, checkType: z.enum(["FAST", "FULL"]).default("FAST"), forTransfer: z.boolean().default(false) }),
    handler: async ({ domain, checkType, forTransfer }) =>
      doRequest("GET", "/v1/domains/available", { domain, checkType, forTransfer }),
  },
  {
    name: "domains_available_bulk",
    description: "Check bulk domain availability",
    schema: z.object({ domains: z.array(str).min(1), checkType: z.enum(["FAST", "FULL"]).default("FAST") }),
    handler: async ({ domains, checkType }) => doRequest("POST", "/v1/domains/available", { checkType }, domains),
  },
  {
    name: "domains_validate_purchase",
    description: "Validate domain purchase payload",
    schema: z.object({ payload: jsonAny }),
    handler: async ({ payload }) => doRequest("POST", "/v1/domains/purchase/validate", undefined, payload),
  },
  {
    name: "domains_purchase",
    description: "Purchase domain",
    schema: z.object({ payload: jsonAny }),
    handler: async ({ payload }) => doRequest("POST", "/v1/domains/purchase", undefined, payload),
  },
  {
    name: "domains_renew",
    description: "Renew domain",
    schema: z.object({ domain: str, period: z.number().int().min(1) }),
    handler: async ({ domain, period }) => doRequest("POST", `/v1/domains/${domain}/renew`, undefined, { period }),
  },
  {
    name: "domains_transfer",
    description: "Transfer domain in",
    schema: z.object({ domain: str, payload: jsonAny }),
    handler: async ({ domain, payload }) => doRequest("POST", `/v1/domains/${domain}/transfer`, undefined, payload),
  },
  {
    name: "domains_update",
    description: "Update domain settings",
    schema: z.object({ domain: str, payload: jsonAny }),
    handler: async ({ domain, payload }) => doRequest("PATCH", `/v1/domains/${domain}`, undefined, payload),
  },
  {
    name: "domains_update_contacts",
    description: "Update domain contacts",
    schema: z.object({ domain: str, payload: jsonAny }),
    handler: async ({ domain, payload }) => doRequest("PATCH", `/v1/domains/${domain}/contacts`, undefined, payload),
  },
  {
    name: "domains_delete",
    description: "Cancel/delete domain",
    schema: z.object({ domain: str }),
    handler: async ({ domain }) => doRequest("DELETE", `/v1/domains/${domain}`),
  },
  {
    name: "domains_privacy_enable",
    description: "Enable privacy on domain",
    schema: z.object({ domain: str }),
    handler: async ({ domain }) => doRequest("PUT", `/v1/domains/${domain}/privacy`, undefined, {}),
  },
  {
    name: "domains_privacy_disable",
    description: "Disable privacy on domain",
    schema: z.object({ domain: str }),
    handler: async ({ domain }) => doRequest("DELETE", `/v1/domains/${domain}/privacy`),
  },
  {
    name: "domains_agreements_get",
    description: "Get domain agreements",
    schema: z.object({ tlds: z.string().optional(), privacy: z.boolean().optional(), forTransfer: z.boolean().optional() }),
    handler: async ({ tlds, privacy, forTransfer }) => doRequest("GET", "/v1/domains/agreements", { tlds, privacy, forTransfer }),
  },
  {
    name: "domains_agreements_accept",
    description: "Accept domain agreements",
    schema: z.object({ payload: jsonAny }),
    handler: async ({ payload }) => doRequest("POST", "/v1/domains/agreements", undefined, payload),
  },

  { name: "dns_get_all", description: "Get all DNS records", schema: z.object({ domain: str }), handler: async ({ domain }) => doRequest("GET", `/v1/domains/${domain}/records`) },
  { name: "dns_get_type", description: "Get DNS records by type", schema: z.object({ domain: str, type: str }), handler: async ({ domain, type }) => doRequest("GET", `/v1/domains/${domain}/records/${type}`) },
  { name: "dns_get", description: "Get DNS records by type and name", schema: z.object({ domain: str, type: str, name: str }), handler: async ({ domain, type, name }) => doRequest("GET", `/v1/domains/${domain}/records/${type}/${name}`) },
  { name: "dns_add", description: "Add/update DNS records (PATCH)", schema: z.object({ domain: str, records: z.array(z.record(z.any())).min(1) }), handler: async ({ domain, records }) => doRequest("PATCH", `/v1/domains/${domain}/records`, undefined, records) },
  { name: "dns_replace_all", description: "Replace all DNS records", schema: z.object({ domain: str, records: z.array(z.record(z.any())) }), handler: async ({ domain, records }) => doRequest("PUT", `/v1/domains/${domain}/records`, undefined, records) },
  { name: "dns_replace_type", description: "Replace DNS records for type", schema: z.object({ domain: str, type: str, records: z.array(z.record(z.any())) }), handler: async ({ domain, type, records }) => doRequest("PUT", `/v1/domains/${domain}/records/${type}`, undefined, records) },
  { name: "dns_replace_type_name", description: "Replace DNS records for type+name", schema: z.object({ domain: str, type: str, name: str, records: z.array(z.record(z.any())) }), handler: async ({ domain, type, name, records }) => doRequest("PUT", `/v1/domains/${domain}/records/${type}/${name}`, undefined, records) },
  { name: "dns_delete_type_name", description: "Delete DNS records for type+name", schema: z.object({ domain: str, type: str, name: str }), handler: async ({ domain, type, name }) => doRequest("DELETE", `/v1/domains/${domain}/records/${type}/${name}`) },

  { name: "certs_create", description: "Create certificate order", schema: z.object({ payload: jsonAny }), handler: async ({ payload }) => doRequest("POST", "/v1/certificates", undefined, payload) },
  { name: "certs_validate", description: "Validate certificate order payload", schema: z.object({ payload: jsonAny }), handler: async ({ payload }) => doRequest("POST", "/v1/certificates/validate", undefined, payload) },
  { name: "certs_get", description: "Get certificate details", schema: z.object({ certificateId: str }), handler: async ({ certificateId }) => doRequest("GET", `/v1/certificates/${certificateId}`) },
  { name: "certs_actions", description: "Get certificate actions", schema: z.object({ certificateId: str }), handler: async ({ certificateId }) => doRequest("GET", `/v1/certificates/${certificateId}/actions`) },
  { name: "certs_download", description: "Download certificate", schema: z.object({ certificateId: str }), handler: async ({ certificateId }) => doRequest("GET", `/v1/certificates/${certificateId}/download`) },
  { name: "certs_renew", description: "Renew certificate", schema: z.object({ certificateId: str, payload: jsonAny }), handler: async ({ certificateId, payload }) => doRequest("POST", `/v1/certificates/${certificateId}/renew`, undefined, payload) },
  { name: "certs_reissue", description: "Reissue certificate", schema: z.object({ certificateId: str, payload: jsonAny }), handler: async ({ certificateId, payload }) => doRequest("POST", `/v1/certificates/${certificateId}/reissue`, undefined, payload) },
  { name: "certs_revoke", description: "Revoke certificate", schema: z.object({ certificateId: str, payload: jsonAny }), handler: async ({ certificateId, payload }) => doRequest("POST", `/v1/certificates/${certificateId}/revoke`, undefined, payload) },
  { name: "certs_verify_domain_control", description: "Verify certificate domain control", schema: z.object({ certificateId: str, payload: jsonAny }), handler: async ({ certificateId, payload }) => doRequest("POST", `/v1/certificates/${certificateId}/verifyDomainControl`, undefined, payload) },

  { name: "shoppers_get", description: "Get shopper details", schema: z.object({ shopperId: str }), handler: async ({ shopperId }) => doRequest("GET", `/v1/shoppers/${shopperId}`) },
  { name: "shoppers_update", description: "Update shopper", schema: z.object({ shopperId: str, payload: jsonAny }), handler: async ({ shopperId, payload }) => doRequest("PATCH", `/v1/shoppers/${shopperId}`, undefined, payload) },
  { name: "shoppers_delete", description: "Delete shopper", schema: z.object({ shopperId: str }), handler: async ({ shopperId }) => doRequest("DELETE", `/v1/shoppers/${shopperId}`) },

  { name: "subscriptions_list", description: "List subscriptions", schema: z.object({}), handler: async () => doRequest("GET", "/v1/subscriptions") },
  { name: "subscriptions_get", description: "Get subscription details", schema: z.object({ subscriptionId: str }), handler: async ({ subscriptionId }) => doRequest("GET", `/v1/subscriptions/${subscriptionId}`) },
  { name: "subscriptions_cancel", description: "Cancel subscription", schema: z.object({ subscriptionId: str, payload: jsonAny.optional() }), handler: async ({ subscriptionId, payload }) => doRequest("POST", `/v1/subscriptions/${subscriptionId}/cancel`, undefined, payload ?? {}) },

  { name: "agreements_list", description: "List legal agreements", schema: z.object({ queryString: queryStr }), handler: async ({ queryString }) => doRequest("GET", "/v1/agreements", queryString ? Object.fromEntries(new URLSearchParams(queryString)) : undefined) },
  { name: "countries_list", description: "List countries", schema: z.object({}), handler: async () => doRequest("GET", "/v1/countries") },

  { name: "aftermarket_listings_list", description: "List aftermarket listings", schema: z.object({ queryString: queryStr }), handler: async ({ queryString }) => doRequest("GET", "/v1/aftermarket/listings", queryString ? Object.fromEntries(new URLSearchParams(queryString)) : undefined) },
  { name: "aftermarket_listings_get", description: "Get aftermarket listing details", schema: z.object({ listingId: str }), handler: async ({ listingId }) => doRequest("GET", `/v1/aftermarket/listings/${listingId}`) },
];

const byName = new Map(tools.map((t) => [t.name, t]));

const server = new Server(
  {
    name: "godaddy-mcp-server",
    version: "1.0.0",
  },
  {
    capabilities: { tools: {} },
  }
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: tools.map((t) => ({
    name: t.name,
    description: t.description,
    inputSchema: zodToJsonSchema(t.schema, { target: "jsonSchema7" }),
  })),
}));

server.setRequestHandler(CallToolRequestSchema, async (req) => {
  const tool = byName.get(req.params.name);
  if (!tool) {
    return { content: [{ type: "text", text: JSON.stringify({ error: `Unknown tool: ${req.params.name}` }) }], isError: true };
  }

  try {
    const input = tool.schema.parse(req.params.arguments ?? {});
    const result = await tool.handler(input);
    return {
      content: [{ type: "text", text: JSON.stringify(result, null, 2) }],
    };
  } catch (error: any) {
    return {
      content: [{ type: "text", text: JSON.stringify({ error: error?.message ?? String(error) }) }],
      isError: true,
    };
  }
});

const transport = new StdioServerTransport();
await server.connect(transport);
```

### scripts/mcp-server/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "resolveJsonModule": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src/**/*.ts"]
}
```

