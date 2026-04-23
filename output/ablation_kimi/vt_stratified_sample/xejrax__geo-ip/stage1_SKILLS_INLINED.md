---
name: geo-ip
description: "Look up geographic location for any IP address"
metadata:
  {
    "openclaw":
      {
        "emoji": "🌍",
        "requires": { "bins": ["curl"] },
        "install": [],
      },
  }
---

# Geo IP

Look up the geographic location for any IP address using the ipinfo.io API. Returns city, region, country, coordinates, and ISP information.

## Commands

```bash
# Look up location for a specific IP address
geo-ip <ip-address>

# Look up your own public IP location
geo-ip me
```

## Install

No installation needed. `curl` is always present on the system. Uses the public ipinfo.io API.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xejrax",
  "slug": "geo-ip",
  "displayName": "Geo Ip",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770135715136,
    "commit": "https://github.com/clawdbot/skills/commit/8bc8106bffd535fa6edf5cf18119ae19fc4c76ae"
  },
  "history": []
}
```

