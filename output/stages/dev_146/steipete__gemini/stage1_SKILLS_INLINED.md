---
name: gemini
description: Gemini CLI for one-shot Q&A, summaries, and generation.
homepage: https://ai.google.dev/
metadata: {"clawdbot":{"emoji":"♊️","requires":{"bins":["gemini"]},"install":[{"id":"brew","kind":"brew","formula":"gemini-cli","bins":["gemini"],"label":"Install Gemini CLI (brew)"}]}}
---

# Gemini CLI

Use Gemini in one-shot mode with a positional prompt (avoid interactive mode).

Quick start
- `gemini "Answer this question..."`
- `gemini --model <name> "Prompt..."`
- `gemini --output-format json "Return JSON"`

Extensions
- List: `gemini --list-extensions`
- Manage: `gemini extensions <command>`

Notes
- If auth is required, run `gemini` once interactively and follow the login flow.
- Avoid `--yolo` for safety.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "steipete",
  "slug": "gemini",
  "displayName": "Gemini",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1767545316392,
    "commit": "https://github.com/clawdbot/skills/commit/f3c2aaae24474db0534550021a7fd609ecff324a"
  },
  "history": []
}
```

