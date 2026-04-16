---
name: domaindetails
description: Look up domain WHOIS/RDAP info and check marketplace listings. Free API, no auth required.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":["curl"]}}}
---

# domaindetails

Domain lookup and marketplace search. Free API, just curl.

## Domain Lookup

```bash
curl -s "https://mcp.domaindetails.com/lookup/example.com" | jq
```

Returns: registrar, created/expires dates, nameservers, DNSSEC, contacts.

## Marketplace Search

```bash
curl -s "https://api.domaindetails.com/api/marketplace/search?domain=example.com" | jq
```

Returns listings from: Sedo, Afternic, Atom, Dynadot, Namecheap, NameSilo, Unstoppable Domains.

## Rate Limits

- 100 requests/minute (no auth needed)

## CLI (Optional)

```bash
npx domaindetails example.com
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "julianengel",
  "slug": "domaindetails",
  "displayName": "Domain Details",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1767687559054,
    "commit": "https://github.com/clawdbot/skills/commit/a48793c853a9609a0220710b681bb97171c7ef31"
  },
  "history": []
}
```

