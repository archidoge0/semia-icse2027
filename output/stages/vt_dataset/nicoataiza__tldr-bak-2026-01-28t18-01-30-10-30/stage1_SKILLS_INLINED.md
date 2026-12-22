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
  "owner": "nicoataiza",
  "slug": "tldr-bak-2026-01-28t18-01-30-10-30",
  "displayName": "Tldr.Bak 2026 01 28T18:01:30+10:30",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769585555988,
    "commit": "https://github.com/clawdbot/skills/commit/1a87ffcb74fe77845563cb3d771ce9ffc42aa39f"
  },
  "history": []
}
```

