---
name: shorten
description: Shorten URLs using is.gd (no auth required). Returns a permanent short link.
---

# Shorten

Quickly shorten URLs using the [is.gd](https://is.gd) service. No API key or account required.

## Usage

```bash
shorten "https://example.com/very/long/url"
```

## Examples

**Standard usage:**
```bash
shorten "https://google.com"
# Output: https://is.gd/O5d2Xq
```

## Notes
- Links are permanent.
- No analytics dashboard (simple redirect).
- Rate limits apply (be reasonable).

## [Additional Markdown]

### README.md

# OpenClaw Shorten Skill

Quickly shorten URLs using [is.gd](https://is.gd) directly from OpenClaw.

## Features
- **Zero setup**: No API key or account required
- **Permanent links**: URLs don't expire
- **Privacy**: No tracking dashboards or analytics

## Installation

```bash
npx clawdhub install shorten
```

## Usage

```bash
shorten <url>
```

**Example:**
```bash
shorten https://github.com/kesslerio/openclaw
# Output: https://is.gd/example
```

## License
Apache-2.0

## Repository
[https://github.com/kesslerio/url-shortener-openclaw-skill](https://github.com/kesslerio/url-shortener-openclaw-skill)

## Registry
[ClawdHub](https://clawdhub.com)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "url-shortener",
  "displayName": "URL Shortener",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838065256,
    "commit": "https://github.com/clawdbot/skills/commit/df499970c9226c8bb892d962350463e09da6936b"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "isgd-shortener",
  "version": "1.0.1",
  "description": "Shorten URLs using is.gd (no auth required)",
  "scripts": {
    "shorten": "./shorten.sh"
  },
  "keywords": [
    "url-shortener",
    "is.gd",
    "utility"
  ],
  "author": "Martin Kessler",
  "license": "Apache-2.0"
}
```

