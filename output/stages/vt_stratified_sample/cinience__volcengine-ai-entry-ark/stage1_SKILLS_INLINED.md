---
name: volcengine-ai-entry-ark
description: Entry skill for Volcengine ARK model invocation and routing. Use when users ask to start with ARK, need request templates, endpoint setup, model routing, or authentication troubleshooting.
---

# volcengine-ai-entry-ark

Route generic ARK model requests to the right task-specific skill and provide a minimal runnable starting point.

## Inputs to Collect

- `ARK_API_KEY`
- Model endpoint ID (for example: `ep-xxxx`)
- Task type (chat, summarization, coding, translation)
- Optional generation params (`temperature`, `max_tokens`, `top_p`)

## Minimal request template

```bash
curl https://ark.cn-beijing.volces.com/api/v3/chat/completions \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ep-xxxx",
    "messages": [
      {"role":"system","content":"You are a helpful assistant."},
      {"role":"user","content":"Hello"}
    ],
    "temperature": 0.2
  }'
```

## Troubleshooting Checklist

- 401: verify `ARK_API_KEY` and key scope
- 404: verify endpoint region/domain and endpoint ID
- 429: reduce request rate and add retries with backoff
- 5xx: retry with jitter and keep request logs for support

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine ARK documentation (chat completions / endpoint usage)
- Volcengine API authentication and region endpoint docs
- Internal repository conventions from `alicloud-skills`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-entry-ark",
  "displayName": "Volcengine Ai Entry Ark",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769443532,
    "commit": "https://github.com/openclaw/skills/commit/fa58abe00570928ada7c133edb9b2d588f42a1f7"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine ARK Entry"
  short_description: "Start and route ARK model invocations"
  default_prompt: "Use $volcengine-ai-entry-ark to route this ARK request to the right workflow."
```

