---
name: volcengine-ai-misc-model-discovery
description: Discover and route Volcengine AI model capabilities. Use when users ask which model to use, need endpoint capability checks, or require model selection matrices.
---

# volcengine-ai-misc-model-discovery

Discover available models and map user intent to the most suitable endpoint.

## Execution Checklist

1. Identify task type and constraints (latency, cost, quality).
2. List candidate models/endpoints by capability.
3. Score options and recommend one default plus backups.
4. Output decision table and invocation template.

## Output Schema

- Task type
- Candidate endpoints
- Recommended endpoint
- Tradeoffs and fallback

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine model list and endpoint capability docs
- Internal model routing heuristics and decision criteria


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-misc-model-discovery",
  "displayName": "Volcengine Ai Misc Model Discovery",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769449830,
    "commit": "https://github.com/openclaw/skills/commit/5d45c22ca64cd8040a2da068a27357ea614c3cb2"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Model Discovery"
  short_description: "Recommend the right model endpoint by task"
  default_prompt: "Use $volcengine-ai-misc-model-discovery to pick the best endpoint for this use case."
```

