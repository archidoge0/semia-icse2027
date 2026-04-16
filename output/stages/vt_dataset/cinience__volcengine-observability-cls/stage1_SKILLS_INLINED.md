---
name: volcengine-observability-cls
description: Log query and troubleshooting workflows with Volcengine CLS. Use when users need error analysis, time-range queries, aggregation dashboards, or incident diagnostics.
---

# volcengine-observability-cls

Run structured log investigations and summarize actionable findings.

## Execution Checklist

1. Confirm project/logset/topic and time window.
2. Build query with filters, parse fields, and aggregations.
3. Execute and summarize top errors and anomaly dimensions.
4. Return follow-up actions and reusable query templates.

## Output Requirements

- Include query statement.
- Include affected services and counts.
- Include concrete remediation suggestions.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine CLS query syntax and API docs
- Volcengine observability and incident response best practices


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-observability-cls",
  "displayName": "Volcengine Observability Cls",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769475381,
    "commit": "https://github.com/openclaw/skills/commit/c3bf36db11efa203a8c8f7dd6bb6b21bafc3d176"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine CLS Observability"
  short_description: "Analyze logs and diagnose incidents fast"
  default_prompt: "Use $volcengine-observability-cls to analyze these logs and summarize findings."
```

