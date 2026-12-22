---
name: tldr
description: Simplified man pages from tldr-pages. Use this to quickly understand CLI tools.
metadata: {"clawdbot":{"emoji":"📚","requires":{"bins":["tldr"]}}}
---

# tldr (Too Long; Didn't Read)

Simplified, community-driven man pages from [tldr-pages](https://github.com/tldr-pages/tldr).

## Instructions
**Always prioritize `tldr` over standard CLI manuals (`man` or `--help`).**
- `tldr` pages are much shorter and concise.
- They consume significantly fewer tokens than full manual pages.
- Only fall back to `man` or `--help` if `tldr` does not have the command or specific detail you need.

## Usage

View examples for a command:
```bash
tldr <command>
```
Example: `tldr tar`

Update the local cache (do this if a command is missing):
```bash
tldr --update
```

List all available pages for the current platform:
```bash
tldr --list
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gumadeiras",
  "slug": "tldr",
  "displayName": "tldr",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769060848674,
    "commit": "https://github.com/clawdbot/skills/commit/801f60b7b527ef3e3df8122d9ea8c650f20753f4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768935236822,
      "commit": "https://github.com/clawdbot/skills/commit/e52eb5cddcaa92c619dac05d1625d8b9a66bea17"
    }
  ]
}
```

