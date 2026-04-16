---
name: show-my-ip
description: Show the current public IP address of the server. Use when asked about IP, public IP, or network identity.
---

# Show My IP

Quickly check the public IP address of the machine running your agent. Useful for debugging network issues, verifying VPN connections, confirming server identity, or setting up firewall rules.

## Usage

```bash
bash scripts/get-ip.sh
```

## Output

Returns the public **IPv4** address (and **IPv6** if available) by querying `ifconfig.me`.

Example output:
```
=== Public IP ===
IPv4: 203.0.113.42
IPv6: 2001:db8::1
```

## When to Use

- User asks "what's my IP?" or "show my public IP"
- Verifying outbound IP for allowlisting
- Checking if a VPN or proxy is active
- Confirming server network identity

## Requirements

- `curl` (pre-installed on most systems)
- Internet access

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericsantos",
  "slug": "show-my-ip",
  "displayName": "Show My IP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771616061063,
    "commit": "https://github.com/openclaw/skills/commit/5de16f5f6abe36405a21465547c69c1d9f02aa83"
  },
  "history": []
}
```

### scripts/get-ip.sh

```shell
#!/usr/bin/env bash
# Get public IP address(es)

echo "=== Public IP ==="

ipv4=$(curl -4 -s --max-time 5 https://ifconfig.me 2>/dev/null)
if [ -n "$ipv4" ]; then
  echo "IPv4: $ipv4"
else
  echo "IPv4: unavailable"
fi

ipv6=$(curl -6 -s --max-time 5 https://ifconfig.me 2>/dev/null)
if [ -n "$ipv6" ]; then
  echo "IPv6: $ipv6"
fi
```

