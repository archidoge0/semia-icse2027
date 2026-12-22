---
name: openclaw-cloudflare-secure
description: Securely expose an OpenClaw Gateway WebUI on a VPS via Cloudflare Zero Trust Access + Cloudflare Tunnel (cloudflared), including DNS cutover for custom hostnames and optional cleanup of Tailscale Serve.
---

# OpenClaw WebUI: Cloudflare Access + Tunnel (VPS)

Use this when you want an easy public URL (e.g. `openclaw.example.com`) that is **NOT** directly exposed, protected by **Cloudflare Access allowlist**, and delivered via **Cloudflare Tunnel** to a local service (commonly `http://127.0.0.1:18789`).

## Assumptions

- OpenClaw WebUI is reachable locally on the VPS at `http://127.0.0.1:18789` (or your chosen local port).
- You control DNS for the zone in Cloudflare (e.g. `example.com`).
- You have a Cloudflare API token available to the agent/VPS as `CLOUDFLARE_API_TOKEN`.
  - Recommended token perms (least privilege): **Zone:DNS:Edit** + **Zone:Zone:Read** for the target zone.
  - This is the key reason this setup is “agent-friendly”: the agent can securely create subdomains / manage DNS records without giving it full Cloudflare account access.
- You can access Cloudflare Zero Trust UI to create:
  - an **Access Application** for the hostname
  - an **Allow** policy for specific emails
  - a **Block** policy for Everyone
  - a **Tunnel** and its **token**

## Quick start (copy/paste)

### 0) Optional: disable Tailscale Serve

If you used Tailscale Serve earlier and want to remove it:

```bash
sudo tailscale serve reset
```

### 1) Install and start cloudflared tunnel service (token-based)

In Cloudflare Zero Trust:
- Networks → Connectors → Tunnels → Create tunnel → Cloudflared
- Copy the token from the command `cloudflared service install <TOKEN>`

On the VPS:

```bash
./scripts/install_cloudflared.sh
sudo ./scripts/tunnel_service_install.sh '<TOKEN>'
```

Verify:

```bash
sudo systemctl is-active cloudflared
sudo systemctl status cloudflared --no-pager -l | sed -n '1,80p'
```

### 2) DNS cutover: point hostname to the tunnel

This uses the bundled DNS helper (`./scripts/cf_dns.py`). It will:
- find and delete any existing A/AAAA/CNAME for that hostname
- create a proxied CNAME to `<TUNNEL_UUID>.cfargotunnel.com`

Prereq:

```bash
export CLOUDFLARE_API_TOKEN='...'
```

### 2b) (Optional) Create/update a subdomain / DNS record (agent-friendly)

Use this when you want the agent (with least-privilege DNS token) to create records programmatically:

```bash
./scripts/dns_create_record.sh --zone example.com --type A --name openclaw --content 1.2.3.4 --proxied true
./scripts/dns_create_record.sh --zone example.com --type CNAME --name openclaw --content target.example.net --proxied true
```

```bash
./scripts/dns_point_hostname_to_tunnel.sh \
  --zone example.com \
  --hostname openclaw.example.com \
  --tunnel-uuid <TUNNEL_UUID>
```

### 3) In Cloudflare Zero Trust UI: bind hostname → service

In the tunnel:
- Add Public Hostname:
  - Hostname: `openclaw.example.com`
  - Service: `http://127.0.0.1:18789`

### 4) Cloudflare Access policy

In Zero Trust:
- Access → Applications → Add → Self-hosted
  - Public hostname: `openclaw.example.com`
- Policies:
  1) Allow: include specific emails (your allowlist)
  2) Block: include Everyone

## Notes / gotchas

- If the Tunnel “route traffic” wizard errors with “record already exists”, it’s just DNS collision. Either:
  - delete the existing DNS record and let the wizard recreate it, OR
  - keep DNS as-is and set the Public Hostname mapping inside the Tunnel.
- Keep the hostname **proxied** (orange cloud). Access/Tunnel require proxy.

## Rollback

- DNS: point the hostname back to an origin A record (or remove the record).
- VPS: `sudo systemctl disable --now cloudflared`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jskoiz",
  "slug": "openclaw-cloudflare-secure",
  "displayName": "OpenClaw Cloudflare Secure",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770428172308,
    "commit": "https://github.com/openclaw/skills/commit/3b10afaddd4bc699a5958d2232001f413c0d7a94"
  },
  "history": []
}
```

### scripts/cf_dns.py

```python
#!/usr/bin/env python3
"""Minimal Cloudflare DNS helper for this skill.

Auth:
  - Uses CLOUDFLARE_API_TOKEN env var (recommended).

Permissions (least privilege):
  - Zone:Zone:Read
  - Zone:DNS:Edit

Usage examples:
  ./cf_dns.py zone-id example.com
  ./cf_dns.py dns list --zone example.com --name openclaw.example.com
  ./cf_dns.py dns delete --zone example.com --record-id <id>
  ./cf_dns.py dns upsert --zone example.com --type CNAME --name openclaw --content <uuid>.cfargotunnel.com --proxied true
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

API = "https://api.cloudflare.com/client/v4"


def _token() -> str:
    t = os.environ.get("CLOUDFLARE_API_TOKEN")
    if not t:
        raise SystemExit("Missing CLOUDFLARE_API_TOKEN env var")
    return t


def _req(method: str, path: str, *, params: dict | None = None, body: dict | None = None):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})

    data = None
    headers = {
        "Authorization": f"Bearer {_token()}",
        "Content-Type": "application/json",
    }
    if body is not None:
        data = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        raise SystemExit(f"Cloudflare API request failed: {e}")

    if not payload.get("success"):
        errs = payload.get("errors") or payload
        raise SystemExit(f"Cloudflare API error: {json.dumps(errs, indent=2)}")
    return payload.get("result")


def zone_id(zone: str) -> str:
    # zone can be zone name or zone id
    if zone and len(zone) == 32 and all(c in "0123456789abcdef" for c in zone.lower()):
        return zone
    res = _req("GET", "/zones", params={"name": zone, "status": "active", "per_page": 50})
    if not res:
        raise SystemExit(f"Zone not found/active: {zone}")
    return res[0]["id"]


def dns_list(zone: str, *, name: str | None = None, rtype: str | None = None):
    zid = zone_id(zone)
    params = {"per_page": 100, "name": name, "type": rtype}
    return _req("GET", f"/zones/{zid}/dns_records", params=params)


def dns_upsert(zone: str, *, rtype: str, name: str, content: str, proxied: bool | None, ttl: int | None):
    zid = zone_id(zone)

    # Accept relative name (e.g. "openclaw") or FQDN.
    # Cloudflare API accepts both; we pass as-is.
    existing = dns_list(zone, name=name, rtype=rtype) or []

    body = {"type": rtype, "name": name, "content": content}
    if proxied is not None:
        body["proxied"] = proxied
    if ttl is not None:
        body["ttl"] = ttl

    if existing:
        rec_id = existing[0]["id"]
        return _req("PUT", f"/zones/{zid}/dns_records/{rec_id}", body=body)
    return _req("POST", f"/zones/{zid}/dns_records", body=body)


def dns_delete(zone: str, *, record_id: str):
    zid = zone_id(zone)
    _req("DELETE", f"/zones/{zid}/dns_records/{record_id}")
    return "OK"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    zid = sub.add_parser("zone-id")
    zid.add_argument("zone")

    dns = sub.add_parser("dns")
    dns_sub = dns.add_subparsers(dest="dns_cmd", required=True)

    lst = dns_sub.add_parser("list")
    lst.add_argument("--zone", required=True)
    lst.add_argument("--name")
    lst.add_argument("--type", dest="rtype")

    ups = dns_sub.add_parser("upsert")
    ups.add_argument("--zone", required=True)
    ups.add_argument("--type", dest="rtype", required=True)
    ups.add_argument("--name", required=True)
    ups.add_argument("--content", required=True)
    ups.add_argument("--proxied", choices=["true", "false"])
    ups.add_argument("--ttl", type=int)

    dele = dns_sub.add_parser("delete")
    dele.add_argument("--zone", required=True)
    dele.add_argument("--record-id", required=True)

    args = ap.parse_args(argv)

    if args.cmd == "zone-id":
        print(zone_id(args.zone))
        return 0

    if args.cmd == "dns" and args.dns_cmd == "list":
        print(json.dumps(dns_list(args.zone, name=args.name, rtype=args.rtype), indent=2))
        return 0

    if args.cmd == "dns" and args.dns_cmd == "upsert":
        proxied = None
        if args.proxied is not None:
            proxied = args.proxied == "true"
        print(json.dumps(dns_upsert(args.zone, rtype=args.rtype, name=args.name, content=args.content, proxied=proxied, ttl=args.ttl), indent=2))
        return 0

    if args.cmd == "dns" and args.dns_cmd == "delete":
        print(dns_delete(args.zone, record_id=args.record_id))
        return 0

    raise SystemExit("unreachable")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/dns_create_record.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Convenience wrapper around cf_dns.py for creating/updating DNS records.
# Requires:
#   export CLOUDFLARE_API_TOKEN='...'

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CFPY="$DIR/cf_dns.py"

ZONE=""
NAME=""
TYPE=""
CONTENT=""
PROXIED="true"
TTL=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --zone) ZONE="$2"; shift 2;;
    --name) NAME="$2"; shift 2;;
    --type) TYPE="$2"; shift 2;;
    --content) CONTENT="$2"; shift 2;;
    --proxied) PROXIED="$2"; shift 2;;
    --ttl) TTL="$2"; shift 2;;
    -h|--help)
      cat <<EOF
Usage:
  $0 --zone example.com --type A --name openclaw --content 1.2.3.4 --proxied true
  $0 --zone example.com --type CNAME --name openclaw --content target.example.net --proxied true

Notes:
- --name can be relative (openclaw) or FQDN (openclaw.example.com)
- --proxied defaults to true (orange cloud)
- Requires CLOUDFLARE_API_TOKEN
EOF
      exit 0;;
    *) echo "Unknown arg: $1" >&2; exit 2;;
  esac
done

if [[ -z "$ZONE" || -z "$NAME" || -z "$TYPE" || -z "$CONTENT" ]]; then
  echo "Missing required args. Use --help." >&2
  exit 2
fi

args=(dns upsert --zone "$ZONE" --type "$TYPE" --name "$NAME" --content "$CONTENT" --proxied "$PROXIED")
if [[ -n "$TTL" ]]; then
  args+=(--ttl "$TTL")
fi

exec "$CFPY" "${args[@]}"
```

### scripts/dns_point_hostname_to_tunnel.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Depends on the bundled Cloudflare DNS helper script in this skill.

CFPY="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/cf_dns.py"

ZONE=""
HOSTNAME=""
TUNNEL_UUID=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --zone) ZONE="$2"; shift 2;;
    --hostname) HOSTNAME="$2"; shift 2;;
    --tunnel-uuid) TUNNEL_UUID="$2"; shift 2;;
    -h|--help)
      echo "Usage: $0 --zone avmil.xyz --hostname lobster.avmil.xyz --tunnel-uuid <uuid>";
      exit 0;;
    *)
      echo "Unknown arg: $1" >&2; exit 2;;
  esac
done

if [[ -z "$ZONE" || -z "$HOSTNAME" || -z "$TUNNEL_UUID" ]]; then
  echo "Missing required args." >&2
  exit 2
fi

if [[ ! -x "$CFPY" ]]; then
  echo "Missing cf_dns.py at $CFPY" >&2
  exit 1
fi

# Delete existing A/AAAA/CNAME records for the hostname
existing_json=$("$CFPY" dns list --zone "$ZONE" --name "$HOSTNAME")

# Extract record ids (best-effort; keeps script dependency-free)
record_ids=$(python3 - <<'PY'
import json,sys
recs=json.load(sys.stdin)
for r in recs:
  if r.get('type') in ('A','AAAA','CNAME') and r.get('id'):
    print(r['id'])
PY
<<<"$existing_json")

if [[ -n "$record_ids" ]]; then
  while read -r rid; do
    [[ -z "$rid" ]] && continue
    echo "Deleting existing DNS record id=$rid for $HOSTNAME"
    "$CFPY" dns delete --zone "$ZONE" --record-id "$rid"
  done <<<"$record_ids"
fi

TARGET="${TUNNEL_UUID}.cfargotunnel.com"
echo "Upserting CNAME $HOSTNAME -> $TARGET (proxied)"
"$CFPY" dns upsert --zone "$ZONE" --type CNAME --name "$HOSTNAME" --content "$TARGET" --proxied true
```

### scripts/install_cloudflared.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Installs cloudflared from the official GitHub release .deb (amd64).
# Safe to rerun.

if command -v cloudflared >/dev/null 2>&1; then
  echo "cloudflared already installed: $(cloudflared --version)"
  exit 0
fi

tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT

cd "$tmpdir"
wget -qO cloudflared.deb https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
sudo dpkg -i ./cloudflared.deb
cloudflared --version
```

### scripts/tunnel_service_install.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 '<CLOUDFLARE_TUNNEL_TOKEN>'" >&2
  exit 2
fi

TOKEN="$1"

sudo cloudflared service install "$TOKEN"

# Ensure it's running
sudo systemctl enable --now cloudflared
sudo systemctl is-active cloudflared
```

