# claw-rag
Simple RAG over local text/markdown.

## Inputs
- query (string): question to answer.
- docsPath (string, optional): folder of docs (default ./docs relative to CWD).
- k (number, optional): number of top matches (default 3).

## Output
- answer: synthesized answer from matches.
- matches: [{path, score, snippet}...]

Requires: OPENAI_API_KEY in env.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "metatronsdoob369",
  "slug": "hk101-living-rag",
  "displayName": "HK-101 Living RAG",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770865515359,
    "commit": "https://github.com/openclaw/skills/commit/f4ecf4055836f151d04137df786c5320d855d77f"
  },
  "history": []
}
```

