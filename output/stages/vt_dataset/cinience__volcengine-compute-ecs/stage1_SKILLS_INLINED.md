---
name: volcengine-compute-ecs
description: Manage Volcengine ECS instances and related resources. Use when users need instance inventory, lifecycle operations, troubleshooting, or automation templates for ECS.
---

# volcengine-compute-ecs

Operate ECS resources safely with clear scope, dry-run style checks, and auditable output.

## Execution Checklist

1. Confirm region, account scope, and instance filters.
2. Query inventory before mutating operations.
3. Execute lifecycle actions (start/stop/reboot) only with explicit target IDs.
4. Return action summary with instance IDs and status.

## Safety Rules

- Prefer read-only commands first.
- Batch operations by region and tag.
- Record pre/post status for rollback.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine ECS API and CLI documentation
- Volcengine region and quota management docs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-compute-ecs",
  "displayName": "Volcengine Compute Ecs",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769462727,
    "commit": "https://github.com/openclaw/skills/commit/ce4693165555d8472a0e0328b125d357afa1adb6"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine ECS Operations"
  short_description: "Inspect and operate ECS instances safely"
  default_prompt: "Use $volcengine-compute-ecs to list and operate ECS resources for this task."
```

