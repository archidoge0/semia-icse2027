---
name: volcengine-storage-tos
description: Object storage operations for Volcengine TOS. Use when users need upload/download/sync, bucket policy checks, signed URLs, or storage troubleshooting.
---

# volcengine-storage-tos

Manage TOS buckets and objects with explicit path mapping and permission verification.

## Execution Checklist

1. Confirm bucket, region, and object paths.
2. Validate auth and bucket policy.
3. Execute upload/download/sync task.
4. Return result manifest with object keys and URLs.

## Safety Rules

- Avoid destructive deletes without explicit confirmation inputs.
- Preserve metadata and content type on uploads.
- Provide checksum or size verification where possible.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine TOS API/CLI documentation
- Volcengine IAM policy and signed URL docs


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-storage-tos",
  "displayName": "Volcengine Storage Tos",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769481506,
    "commit": "https://github.com/openclaw/skills/commit/d321b49cd5e31e684b42dcb14537f03db431ea61"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine TOS Storage"
  short_description: "Manage buckets objects sync and access"
  default_prompt: "Use $volcengine-storage-tos to perform this object storage operation."
```

