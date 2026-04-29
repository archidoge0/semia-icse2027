---
name: nano-pdf
description: Edit PDFs with natural-language instructions using the nano-pdf CLI.
homepage: https://pypi.org/project/nano-pdf/
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":["nano-pdf"]},"install":[{"id":"uv","kind":"uv","package":"nano-pdf","bins":["nano-pdf"],"label":"Install nano-pdf (uv)"}]}}
---

# nano-pdf

Use `nano-pdf` to apply edits to a specific page in a PDF using a natural-language instruction.

## Quick start

```bash
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"
```

Notes:
- Page numbers are 0-based or 1-based depending on the tool’s version/config; if the result looks off by one, retry with the other.
- Always sanity-check the output PDF before sending it out.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "steipete",
  "slug": "nano-pdf",
  "displayName": "Nano Pdf",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1767545359433,
    "commit": "https://github.com/clawdbot/skills/commit/d3c8b36bf70bb6c5c14465e49a35908e716154fe"
  },
  "history": []
}
```

