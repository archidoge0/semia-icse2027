---
name: volcengine-ai-search-rag
description: Retrieval and RAG workflow on Volcengine AI stack. Use when users need embedding search, document indexing, top-k retrieval, grounding prompts, or search relevance tuning.
---

# volcengine-ai-search-rag

Implement retrieval-first answering with explicit indexing, retrieval, and grounding stages.

## Execution Checklist

1. Confirm corpus source and chunking strategy.
2. Generate embeddings and build/update index.
3. Retrieve top-k context with filters.
4. Build grounded answer with citations to retrieved chunks.

## Quality Rules

- Separate retrieval prompt from generation prompt.
- Keep chunk metadata (source, timestamp, id).
- Return confidence and fallback path if no hits.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine embedding and vector retrieval documentation
- RAG architecture and evaluation guidelines


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-search-rag",
  "displayName": "Volcengine Ai Search Rag",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769452913,
    "commit": "https://github.com/openclaw/skills/commit/6ec6f946176fd94a025d4d4d0030e7c12c4baf3a"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Search RAG"
  short_description: "Build retrieval pipelines with grounded answers"
  default_prompt: "Use $volcengine-ai-search-rag to retrieve context and answer this question."
```

