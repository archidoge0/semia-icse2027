---
name: volcengine-network-dns
description: DNS record management on Volcengine networking services. Use when users need zone record query/update, traffic routing changes, or DNS propagation troubleshooting.
---

# volcengine-network-dns

Manage DNS records with strict change scoping and verification steps.

## Execution Checklist

1. Confirm domain zone, record type, and target value.
2. Query existing records before modifications.
3. Apply add/update/delete operation with TTL constraints.
4. Validate propagation using authoritative and recursive checks.

## Safety Rules

- Avoid blind overwrite; diff against existing records.
- Keep rollback values in output.
- Minimize TTL before migration windows.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine DNS API documentation
- DNS propagation and record type reference guides


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-network-dns",
  "displayName": "Volcengine Network Dns",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769472231,
    "commit": "https://github.com/openclaw/skills/commit/a1a85c735b3fb4743201dea298ccb8607058ac8a"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine DNS Operations"
  short_description: "Query and update DNS records with checks"
  default_prompt: "Use $volcengine-network-dns to update and verify these DNS records."
```

