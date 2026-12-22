---
name: cloudflare
description: Manage Cloudflare via API — DNS zones and records, page rules, SSL/TLS settings, caching, firewall rules, Workers, and analytics. Free tier includes DNS, CDN, DDoS protection, and SSL.
---

# Cloudflare API Skill

Control Cloudflare infrastructure: DNS management, CDN, security, Workers, and more.

## Authentication

API token required. Get one from: https://dash.cloudflare.com/profile/api-tokens

**Recommended permissions:**
- Zone:Zone:Read
- Zone:Zone:Edit  
- Zone:DNS:Read
- Zone:DNS:Edit

Store in `~/.config/cloudflare/token`:
```bash
mkdir -p ~/.config/cloudflare
echo -n "YOUR_API_TOKEN" > ~/.config/cloudflare/token
chmod 600 ~/.config/cloudflare/token
```

## Quick Reference

### Zones (Domains)

```bash
# List all zones
python3 scripts/cloudflare.py zones list

# Get zone details
python3 scripts/cloudflare.py zones get <domain>

# Add new zone
python3 scripts/cloudflare.py zones add <domain>

# Delete zone
python3 scripts/cloudflare.py zones delete <domain>

# Check zone status (pending/active)
python3 scripts/cloudflare.py zones status <domain>

# Purge cache
python3 scripts/cloudflare.py zones purge <domain>
python3 scripts/cloudflare.py zones purge <domain> --urls https://example.com/page
```

### DNS Records

```bash
# List records for a zone
python3 scripts/cloudflare.py dns list <domain>

# Add record
python3 scripts/cloudflare.py dns add <domain> --type A --name @ --content 1.2.3.4
python3 scripts/cloudflare.py dns add <domain> --type CNAME --name www --content example.com
python3 scripts/cloudflare.py dns add <domain> --type MX --name @ --content mail.example.com --priority 10
python3 scripts/cloudflare.py dns add <domain> --type TXT --name @ --content "v=spf1 include:_spf.google.com ~all"

# Update record
python3 scripts/cloudflare.py dns update <domain> <record_id> --content 5.6.7.8

# Delete record
python3 scripts/cloudflare.py dns delete <domain> <record_id>

# Proxy toggle (orange cloud on/off)
python3 scripts/cloudflare.py dns proxy <domain> <record_id> --on
python3 scripts/cloudflare.py dns proxy <domain> <record_id> --off
```

### SSL/TLS

```bash
# Get SSL mode
python3 scripts/cloudflare.py ssl get <domain>

# Set SSL mode (off, flexible, full, strict)
python3 scripts/cloudflare.py ssl set <domain> --mode full

# Always use HTTPS
python3 scripts/cloudflare.py ssl https <domain> --on
```

### Page Rules

```bash
# List page rules
python3 scripts/cloudflare.py rules list <domain>

# Add redirect rule
python3 scripts/cloudflare.py rules add <domain> --match "example.com/*" --redirect "https://new.com/$1"

# Delete rule
python3 scripts/cloudflare.py rules delete <domain> <rule_id>
```

### Firewall

```bash
# List firewall rules
python3 scripts/cloudflare.py firewall list <domain>

# Block IP
python3 scripts/cloudflare.py firewall block <domain> --ip 1.2.3.4 --note "Spammer"

# Block country
python3 scripts/cloudflare.py firewall block <domain> --country CN --note "Block China"

# Whitelist IP
python3 scripts/cloudflare.py firewall allow <domain> --ip 1.2.3.4

# Challenge (captcha) for IP range
python3 scripts/cloudflare.py firewall challenge <domain> --ip 1.2.3.0/24
```

### Analytics

```bash
# Get traffic stats (last 24h)
python3 scripts/cloudflare.py analytics <domain>

# Get stats for date range
python3 scripts/cloudflare.py analytics <domain> --since 2024-01-01 --until 2024-01-31
```

### Workers (Serverless)

```bash
# List workers
python3 scripts/cloudflare.py workers list

# Deploy worker
python3 scripts/cloudflare.py workers deploy <name> --script worker.js

# Delete worker
python3 scripts/cloudflare.py workers delete <name>
```

## DNS Record Types

| Type | Purpose | Example |
|------|---------|---------|
| A | IPv4 address | 192.0.2.1 |
| AAAA | IPv6 address | 2001:db8::1 |
| CNAME | Alias | www → example.com |
| MX | Mail server | mail.example.com (priority 10) |
| TXT | Text/verification | v=spf1 ... |
| NS | Nameserver | ns1.example.com |
| SRV | Service | _sip._tcp.example.com |
| CAA | Certificate authority | letsencrypt.org |

## Proxy Status (Orange Cloud)

- **Proxied (on)**: Traffic goes through Cloudflare CDN — caching, DDoS protection, hides origin IP
- **DNS only (off)**: Direct connection to origin — use for mail servers, non-HTTP services

```bash
# Enable proxy
python3 scripts/cloudflare.py dns add example.com --type A --name @ --content 1.2.3.4 --proxied

# Disable proxy (DNS only)
python3 scripts/cloudflare.py dns add example.com --type A --name mail --content 1.2.3.4 --no-proxy
```

## SSL Modes

| Mode | Description |
|------|-------------|
| off | No SSL (not recommended) |
| flexible | HTTPS to Cloudflare, HTTP to origin |
| full | HTTPS end-to-end, any cert on origin |
| strict | HTTPS end-to-end, valid cert on origin |

## Common Workflows

### Add a New Domain

```bash
# 1. Add zone to Cloudflare
python3 scripts/cloudflare.py zones add example.com

# 2. Note the nameservers (e.g., adam.ns.cloudflare.com, bella.ns.cloudflare.com)

# 3. Update nameservers at your registrar

# 4. Add DNS records
python3 scripts/cloudflare.py dns add example.com --type A --name @ --content 1.2.3.4 --proxied
python3 scripts/cloudflare.py dns add example.com --type CNAME --name www --content example.com --proxied

# 5. Set SSL to strict
python3 scripts/cloudflare.py ssl set example.com --mode strict
```

### Migrate DNS from Another Provider

```bash
# 1. Add zone (Cloudflare will scan existing records)
python3 scripts/cloudflare.py zones add example.com

# 2. Verify records imported correctly
python3 scripts/cloudflare.py dns list example.com

# 3. Add any missing records
python3 scripts/cloudflare.py dns add example.com --type MX --name @ --content mail.example.com --priority 10

# 4. Update nameservers at registrar

# 5. Wait for propagation, check status
python3 scripts/cloudflare.py zones status example.com
```

### Set Up Email Records

```bash
# MX records
python3 scripts/cloudflare.py dns add example.com --type MX --name @ --content mx1.provider.com --priority 10
python3 scripts/cloudflare.py dns add example.com --type MX --name @ --content mx2.provider.com --priority 20

# SPF
python3 scripts/cloudflare.py dns add example.com --type TXT --name @ --content "v=spf1 include:_spf.provider.com ~all"

# DKIM
python3 scripts/cloudflare.py dns add example.com --type TXT --name selector._domainkey --content "v=DKIM1; k=rsa; p=..."

# DMARC
python3 scripts/cloudflare.py dns add example.com --type TXT --name _dmarc --content "v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com"
```

## Direct API Access

```bash
TOKEN=$(cat ~/.config/cloudflare/token)
curl -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     https://api.cloudflare.com/client/v4/zones
```

## API Documentation

- Full API reference: https://developers.cloudflare.com/api/
- API v4 base URL: https://api.cloudflare.com/client/v4/

## Free Plan Includes

- DNS hosting (unlimited queries)
- CDN (caching at 300+ edge locations)
- DDoS protection (unmetered)
- SSL/TLS certificates (auto-renewed)
- 3 page rules
- Basic firewall rules
- Analytics

## Nameservers

When you add a domain, Cloudflare assigns two nameservers like:
- `adam.ns.cloudflare.com`
- `bella.ns.cloudflare.com`

Update these at your domain registrar. Zone stays "pending" until nameservers propagate.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rexlunae",
  "slug": "cf-manager",
  "displayName": "Cloudflare Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770688970874,
    "commit": "https://github.com/openclaw/skills/commit/3d07d7641a73a5fc2c459b755001bce3845cfdac"
  },
  "history": []
}
```

### scripts/cloudflare.py

```python
#!/usr/bin/env python3
"""
Cloudflare API CLI Tool

Usage:
    python3 cloudflare.py <resource> <action> [options]

Resources: zones, dns, ssl, rules, firewall, analytics, workers
"""

import argparse
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

API_BASE = "https://api.cloudflare.com/client/v4"


def get_token():
    """Load API token from config file."""
    token_path = Path.home() / ".config" / "cloudflare" / "token"
    if not token_path.exists():
        print(f"Error: Token not found at {token_path}", file=sys.stderr)
        print("Create it with: echo -n 'YOUR_TOKEN' > ~/.config/cloudflare/token", file=sys.stderr)
        sys.exit(1)
    return token_path.read_text().strip()


def api_request(method, endpoint, data=None, token=None):
    """Make an API request to Cloudflare."""
    if token is None:
        token = get_token()
    
    url = f"{API_BASE}/{endpoint}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    
    body = json.dumps(data).encode() if data else None
    req = Request(url, data=body, headers=headers, method=method)
    
    try:
        with urlopen(req) as resp:
            return json.loads(resp.read().decode())
    except HTTPError as e:
        error_body = e.read().decode()
        try:
            error_json = json.loads(error_body)
            errors = error_json.get('errors', [])
            if errors:
                print(f"API Error: {errors[0].get('message', error_body)}", file=sys.stderr)
            else:
                print(f"API Error: {e.code} - {error_body}", file=sys.stderr)
        except:
            print(f"API Error: {e.code} - {error_body}", file=sys.stderr)
        sys.exit(1)


def output(data):
    """Print JSON output."""
    print(json.dumps(data, indent=2))


def get_zone_id(domain):
    """Get zone ID for a domain name."""
    result = api_request("GET", f"zones?name={domain}")
    zones = result.get("result", [])
    if not zones:
        print(f"Error: Zone not found for {domain}", file=sys.stderr)
        sys.exit(1)
    return zones[0]["id"]


# === Zone Commands ===

def zones_list(args):
    """List all zones."""
    result = api_request("GET", "zones")
    zones = result.get("result", [])
    output([{"name": z["name"], "status": z["status"], "id": z["id"], 
             "nameservers": z.get("name_servers", [])} for z in zones])


def zones_get(args):
    """Get zone details."""
    zone_id = get_zone_id(args.domain)
    result = api_request("GET", f"zones/{zone_id}")
    output(result.get("result"))


def zones_add(args):
    """Add a new zone."""
    data = {"name": args.domain, "jump_start": True}
    result = api_request("POST", "zones", data)
    zone = result.get("result", {})
    output({
        "name": zone.get("name"),
        "status": zone.get("status"),
        "nameservers": zone.get("name_servers", []),
        "id": zone.get("id")
    })
    print(f"\nUpdate nameservers at your registrar to:", file=sys.stderr)
    for ns in zone.get("name_servers", []):
        print(f"  {ns}", file=sys.stderr)


def zones_delete(args):
    """Delete a zone."""
    zone_id = get_zone_id(args.domain)
    api_request("DELETE", f"zones/{zone_id}")
    print(f"Zone {args.domain} deleted")


def zones_status(args):
    """Check zone status."""
    zone_id = get_zone_id(args.domain)
    result = api_request("GET", f"zones/{zone_id}")
    zone = result.get("result", {})
    print(f"Domain: {zone.get('name')}")
    print(f"Status: {zone.get('status')}")
    print(f"Nameservers: {', '.join(zone.get('name_servers', []))}")
    if zone.get('status') == 'pending':
        print("\nZone is pending - update nameservers at your registrar")


def zones_purge(args):
    """Purge zone cache."""
    zone_id = get_zone_id(args.domain)
    if args.urls:
        data = {"files": args.urls}
    else:
        data = {"purge_everything": True}
    api_request("POST", f"zones/{zone_id}/purge_cache", data)
    print(f"Cache purged for {args.domain}")


# === DNS Commands ===

def dns_list(args):
    """List DNS records for a zone."""
    zone_id = get_zone_id(args.domain)
    result = api_request("GET", f"zones/{zone_id}/dns_records")
    records = result.get("result", [])
    output([{
        "id": r["id"],
        "type": r["type"],
        "name": r["name"],
        "content": r["content"],
        "proxied": r.get("proxied", False),
        "ttl": r["ttl"],
        "priority": r.get("priority")
    } for r in records])


def dns_add(args):
    """Add a DNS record."""
    zone_id = get_zone_id(args.domain)
    data = {
        "type": args.type,
        "name": args.name,
        "content": args.content,
        "ttl": args.ttl if args.ttl else 1,  # 1 = auto
    }
    if args.proxied:
        data["proxied"] = True
    elif args.no_proxy:
        data["proxied"] = False
    elif args.type in ["A", "AAAA", "CNAME"]:
        data["proxied"] = False  # Default to DNS-only for safety
    
    if args.priority is not None:
        data["priority"] = args.priority
    
    result = api_request("POST", f"zones/{zone_id}/dns_records", data)
    output(result.get("result"))


def dns_update(args):
    """Update a DNS record."""
    zone_id = get_zone_id(args.domain)
    
    # Get current record
    current = api_request("GET", f"zones/{zone_id}/dns_records/{args.record_id}")
    record = current.get("result", {})
    
    data = {
        "type": record["type"],
        "name": record["name"],
        "content": args.content if args.content else record["content"],
        "ttl": args.ttl if args.ttl else record["ttl"],
    }
    if "proxied" in record:
        data["proxied"] = record["proxied"]
    if args.priority is not None:
        data["priority"] = args.priority
    elif record.get("priority"):
        data["priority"] = record["priority"]
    
    result = api_request("PUT", f"zones/{zone_id}/dns_records/{args.record_id}", data)
    output(result.get("result"))


def dns_delete(args):
    """Delete a DNS record."""
    zone_id = get_zone_id(args.domain)
    api_request("DELETE", f"zones/{zone_id}/dns_records/{args.record_id}")
    print(f"Record {args.record_id} deleted")


def dns_proxy(args):
    """Toggle proxy status for a record."""
    zone_id = get_zone_id(args.domain)
    
    # Get current record
    current = api_request("GET", f"zones/{zone_id}/dns_records/{args.record_id}")
    record = current.get("result", {})
    
    data = {
        "type": record["type"],
        "name": record["name"],
        "content": record["content"],
        "ttl": record["ttl"],
        "proxied": args.on if args.on else not args.off
    }
    
    result = api_request("PUT", f"zones/{zone_id}/dns_records/{args.record_id}", data)
    status = "proxied" if result["result"]["proxied"] else "DNS only"
    print(f"Record {args.record_id} is now {status}")


# === SSL Commands ===

def ssl_get(args):
    """Get SSL settings."""
    zone_id = get_zone_id(args.domain)
    result = api_request("GET", f"zones/{zone_id}/settings/ssl")
    output(result.get("result"))


def ssl_set(args):
    """Set SSL mode."""
    zone_id = get_zone_id(args.domain)
    data = {"value": args.mode}
    result = api_request("PATCH", f"zones/{zone_id}/settings/ssl", data)
    print(f"SSL mode set to: {result['result']['value']}")


def ssl_https(args):
    """Toggle always use HTTPS."""
    zone_id = get_zone_id(args.domain)
    value = "on" if args.on else "off"
    data = {"value": value}
    result = api_request("PATCH", f"zones/{zone_id}/settings/always_use_https", data)
    print(f"Always use HTTPS: {result['result']['value']}")


# === Firewall Commands ===

def firewall_list(args):
    """List firewall access rules."""
    zone_id = get_zone_id(args.domain)
    result = api_request("GET", f"zones/{zone_id}/firewall/access_rules/rules")
    output(result.get("result", []))


def firewall_add(args, mode):
    """Add a firewall rule."""
    zone_id = get_zone_id(args.domain)
    
    if args.ip:
        target = {"target": "ip", "value": args.ip}
    elif args.country:
        target = {"target": "country", "value": args.country}
    else:
        print("Error: Must specify --ip or --country", file=sys.stderr)
        sys.exit(1)
    
    data = {
        "mode": mode,
        "configuration": target,
        "notes": args.note or ""
    }
    result = api_request("POST", f"zones/{zone_id}/firewall/access_rules/rules", data)
    output(result.get("result"))


def firewall_block(args):
    firewall_add(args, "block")

def firewall_allow(args):
    firewall_add(args, "whitelist")

def firewall_challenge(args):
    firewall_add(args, "challenge")


# === Analytics Commands ===

def analytics(args):
    """Get zone analytics."""
    zone_id = get_zone_id(args.domain)
    params = "since=-1440"  # Last 24 hours in minutes
    if args.since:
        params = f"since={args.since}T00:00:00Z"
        if args.until:
            params += f"&until={args.until}T23:59:59Z"
    
    result = api_request("GET", f"zones/{zone_id}/analytics/dashboard?{params}")
    output(result.get("result"))


def main():
    parser = argparse.ArgumentParser(description="Cloudflare API CLI")
    subparsers = parser.add_subparsers(dest="resource", help="Resource type")
    
    # Zones
    zones_parser = subparsers.add_parser("zones", help="Manage zones")
    zones_sub = zones_parser.add_subparsers(dest="action")
    
    zones_sub.add_parser("list").set_defaults(func=zones_list)
    
    get_p = zones_sub.add_parser("get")
    get_p.add_argument("domain")
    get_p.set_defaults(func=zones_get)
    
    add_p = zones_sub.add_parser("add")
    add_p.add_argument("domain")
    add_p.set_defaults(func=zones_add)
    
    del_p = zones_sub.add_parser("delete")
    del_p.add_argument("domain")
    del_p.set_defaults(func=zones_delete)
    
    status_p = zones_sub.add_parser("status")
    status_p.add_argument("domain")
    status_p.set_defaults(func=zones_status)
    
    purge_p = zones_sub.add_parser("purge")
    purge_p.add_argument("domain")
    purge_p.add_argument("--urls", nargs="+")
    purge_p.set_defaults(func=zones_purge)
    
    # DNS
    dns_parser = subparsers.add_parser("dns", help="Manage DNS records")
    dns_sub = dns_parser.add_subparsers(dest="action")
    
    list_p = dns_sub.add_parser("list")
    list_p.add_argument("domain")
    list_p.set_defaults(func=dns_list)
    
    add_dns = dns_sub.add_parser("add")
    add_dns.add_argument("domain")
    add_dns.add_argument("--type", required=True)
    add_dns.add_argument("--name", required=True)
    add_dns.add_argument("--content", required=True)
    add_dns.add_argument("--ttl", type=int)
    add_dns.add_argument("--priority", type=int)
    add_dns.add_argument("--proxied", action="store_true")
    add_dns.add_argument("--no-proxy", action="store_true")
    add_dns.set_defaults(func=dns_add)
    
    update_dns = dns_sub.add_parser("update")
    update_dns.add_argument("domain")
    update_dns.add_argument("record_id")
    update_dns.add_argument("--content")
    update_dns.add_argument("--ttl", type=int)
    update_dns.add_argument("--priority", type=int)
    update_dns.set_defaults(func=dns_update)
    
    del_dns = dns_sub.add_parser("delete")
    del_dns.add_argument("domain")
    del_dns.add_argument("record_id")
    del_dns.set_defaults(func=dns_delete)
    
    proxy_dns = dns_sub.add_parser("proxy")
    proxy_dns.add_argument("domain")
    proxy_dns.add_argument("record_id")
    proxy_dns.add_argument("--on", action="store_true")
    proxy_dns.add_argument("--off", action="store_true")
    proxy_dns.set_defaults(func=dns_proxy)
    
    # SSL
    ssl_parser = subparsers.add_parser("ssl", help="Manage SSL settings")
    ssl_sub = ssl_parser.add_subparsers(dest="action")
    
    ssl_get_p = ssl_sub.add_parser("get")
    ssl_get_p.add_argument("domain")
    ssl_get_p.set_defaults(func=ssl_get)
    
    ssl_set_p = ssl_sub.add_parser("set")
    ssl_set_p.add_argument("domain")
    ssl_set_p.add_argument("--mode", required=True, choices=["off", "flexible", "full", "strict"])
    ssl_set_p.set_defaults(func=ssl_set)
    
    ssl_https_p = ssl_sub.add_parser("https")
    ssl_https_p.add_argument("domain")
    ssl_https_p.add_argument("--on", action="store_true")
    ssl_https_p.add_argument("--off", action="store_true")
    ssl_https_p.set_defaults(func=ssl_https)
    
    # Firewall
    fw_parser = subparsers.add_parser("firewall", help="Manage firewall rules")
    fw_sub = fw_parser.add_subparsers(dest="action")
    
    fw_list = fw_sub.add_parser("list")
    fw_list.add_argument("domain")
    fw_list.set_defaults(func=firewall_list)
    
    for action, func in [("block", firewall_block), ("allow", firewall_allow), ("challenge", firewall_challenge)]:
        p = fw_sub.add_parser(action)
        p.add_argument("domain")
        p.add_argument("--ip")
        p.add_argument("--country")
        p.add_argument("--note")
        p.set_defaults(func=func)
    
    # Analytics
    analytics_parser = subparsers.add_parser("analytics", help="Zone analytics")
    analytics_parser.add_argument("domain")
    analytics_parser.add_argument("--since", help="Start date (YYYY-MM-DD)")
    analytics_parser.add_argument("--until", help="End date (YYYY-MM-DD)")
    analytics_parser.set_defaults(func=analytics)
    
    args = parser.parse_args()
    
    if not hasattr(args, "func"):
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
```

