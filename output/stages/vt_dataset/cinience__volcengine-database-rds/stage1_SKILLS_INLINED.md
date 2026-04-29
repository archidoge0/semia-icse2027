---
name: volcengine-database-rds
description: Operate Volcengine RDS instances and database workflows. Use when users need provisioning guidance, connectivity checks, performance troubleshooting, or backup/restore procedures.
---

# volcengine-database-rds

Handle RDS tasks with safe operational order: inspect, validate, change, verify.

## Execution Checklist

1. Confirm engine type, region, and instance identifier.
2. Check connectivity, security rules, and parameter group.
3. Execute target operation (query, tune, backup, restore).
4. Return status, metrics, and next recommended action.

## Safety Rules

- Prefer snapshots before high-risk changes.
- Surface parameter drift before applying updates.
- Separate read-only diagnostics from write operations.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine RDS product and API documentation
- Volcengine backup, restore, and monitoring documentation


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-database-rds",
  "displayName": "Volcengine Database Rds",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769469034,
    "commit": "https://github.com/openclaw/skills/commit/a64a5d39d2e155b2a8e6fb2f7c939a72ad190948"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine RDS Operations"
  short_description: "Operate database instances and diagnostics"
  default_prompt: "Use $volcengine-database-rds to troubleshoot and operate this RDS instance."
```

