---
name: volcengine-compute-function
description: Build and operate Volcengine Function Compute workloads. Use when users need function deployment, event triggers, runtime configuration, or serverless troubleshooting.
---

# volcengine-compute-function

Deploy and troubleshoot serverless functions with predictable packaging and runtime checks.

## Execution Checklist

1. Confirm runtime, trigger type, and region.
2. Build package and validate environment variables.
3. Deploy function and verify latest revision.
4. Invoke test event and return logs/latency summary.

## Reliability Rules

- Keep deployment artifacts versioned.
- Separate config from code.
- Include rollback target in outputs.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine Function Compute documentation
- Volcengine trigger/event source integration docs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-compute-function",
  "displayName": "Volcengine Compute Function",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769466030,
    "commit": "https://github.com/openclaw/skills/commit/fa2b02db9f4bcf7d6600f8b639affdf315619155"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Function Compute"
  short_description: "Deploy and debug serverless functions"
  default_prompt: "Use $volcengine-compute-function to deploy and validate this function workflow."
```

