---
name: volcengine-ai-image-generation
description: Image generation workflow on Volcengine AI services. Use when users need text-to-image, style variants, prompt refinement, or deterministic image generation parameters and troubleshooting.
---

# volcengine-ai-image-generation

Generate and iterate images with clear prompt structure and parameter controls.

## Execution Checklist

1. Confirm model/endpoint and output constraints (size, count, style).
2. Normalize prompt into subject, style, scene, lighting, camera terms.
3. Set generation parameters and run request.
4. Return image links/files with prompt and params.

## Prompt Structure

- Subject
- Composition
- Style
- Lighting
- Quality constraints

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine image model API documentation
- Volcengine prompt and generation parameter guides


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-image-generation",
  "displayName": "Volcengine Ai Image Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769446634,
    "commit": "https://github.com/openclaw/skills/commit/9ef1120772dd3a8e84f6d93bf5391c776dbbbeea"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Image Generation"
  short_description: "Create images with prompt control on ARK"
  default_prompt: "Use $volcengine-ai-image-generation to generate an image from this prompt."
```

