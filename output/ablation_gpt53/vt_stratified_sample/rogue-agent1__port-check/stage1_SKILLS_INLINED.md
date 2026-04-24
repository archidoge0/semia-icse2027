---
name: port-check
version: 1.0.0
description: Check if services are responding on given host:port pairs. Supports TCP and HTTP checks with configurable timeout. Use for service monitoring, health checks, and network debugging.
metadata: {"clawdbot":{"emoji":"🔌","requires":{"bins":["nc","curl"]}}}
---

# Port Check Skill

Quickly verify if services are up and responding on specific ports.

## Usage

```bash
# Basic TCP check
bash scripts/port-check.sh localhost:8080 localhost:5432

# Multiple targets with HTTP status check
bash scripts/port-check.sh localhost:80 api.example.com:443 --http

# Custom timeout (default 3s)
bash scripts/port-check.sh 192.168.1.1:22 --timeout 5
```

## Output
- ✅ `host:port — open` (TCP connected)
- ✅ `host:port — open (HTTP 200)` (with --http flag)
- ⚠️ `host:port — open but HTTP 500` (port open, bad HTTP status)
- ❌ `host:port — closed/timeout` (no response)

## Exit Codes
- `0` — all targets up
- `1` — one or more targets down

## Common Checks
```bash
# OpenClaw gateway
bash scripts/port-check.sh localhost:18789 --http

# Database + web stack
bash scripts/port-check.sh localhost:5432 localhost:6379 localhost:3000

# Home network devices
bash scripts/port-check.sh 192.168.1.1:80 192.168.1.50:22 --timeout 2
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rogue-agent1",
  "slug": "port-check",
  "displayName": "Port Check",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771164075254,
    "commit": "https://github.com/openclaw/skills/commit/143d5bec67a716174c1f37cf7a3f4f121427b647"
  },
  "history": []
}
```

### scripts/port-check.sh

```shell
#!/bin/bash
# port-check.sh — Check if services are responding on given host:port pairs
# Usage: port-check.sh host:port [host:port ...] [--timeout N] [--http]
# Example: port-check.sh localhost:8080 localhost:5432 192.168.1.1:80 --http

set -euo pipefail

TIMEOUT=3
HTTP=false
TARGETS=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --timeout) TIMEOUT="$2"; shift 2 ;;
    --http) HTTP=true; shift ;;
    --help|-h)
      echo "Usage: port-check.sh host:port [...] [--timeout N] [--http]"
      echo "  --timeout N  Connection timeout in seconds (default: 3)"
      echo "  --http       Also check HTTP status code for web services"
      exit 0 ;;
    *) TARGETS+=("$1"); shift ;;
  esac
done

if [[ ${#TARGETS[@]} -eq 0 ]]; then
  echo "Error: No targets specified" >&2
  echo "Usage: port-check.sh host:port [host:port ...]" >&2
  exit 1
fi

OK=0
FAIL=0

for target in "${TARGETS[@]}"; do
  host="${target%%:*}"
  port="${target##*:}"
  
  if [[ "$host" == "$port" ]]; then
    echo "  ❌ $target — invalid format (use host:port)" >&2
    ((FAIL++))
    continue
  fi
  
  # TCP check
  if nc -z -w "$TIMEOUT" "$host" "$port" 2>/dev/null; then
    if $HTTP; then
      # HTTP status check
      STATUS=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout "$TIMEOUT" "http://${host}:${port}/" 2>/dev/null || echo "000")
      if [[ "$STATUS" =~ ^[23] ]]; then
        echo "  ✅ $target — open (HTTP $STATUS)"
      else
        echo "  ⚠️  $target — open but HTTP $STATUS"
      fi
    else
      echo "  ✅ $target — open"
    fi
    ((OK++))
  else
    echo "  ❌ $target — closed/timeout"
    ((FAIL++))
  fi
done

echo ""
echo "Results: $OK up, $FAIL down (of $((OK+FAIL)) checked)"
[[ $FAIL -eq 0 ]] && exit 0 || exit 1
```

