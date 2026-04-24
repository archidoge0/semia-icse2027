---
name: volcengine-ai-video-generation
description: AI video generation workflow on Volcengine. Use when users need text-to-video, image-to-video, generation parameter tuning, or async task troubleshooting for video jobs.
---

# volcengine-ai-video-generation

Run video generation jobs with deterministic task submission and status polling.

## Execution Checklist

1. Confirm input mode (text-to-video or image-to-video).
2. Set duration, resolution, fps, and style constraints.
3. Submit task and poll status until completion.
4. Return final video URL/path and task metadata.

## Reliability Rules

- Always log task ID for retries.
- Use bounded polling intervals.
- Surface failure reason and rerun suggestions.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine video generation API documentation
- Volcengine async task status and retry documentation


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-video-generation",
  "displayName": "Volcengine Ai Video Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769459282,
    "commit": "https://github.com/openclaw/skills/commit/fd158277de3efbb01e8fd2718adf1ef6aada913f"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Video Generation"
  short_description: "Run text or image to video workflows"
  default_prompt: "Use $volcengine-ai-video-generation to create a video from this input."
```

