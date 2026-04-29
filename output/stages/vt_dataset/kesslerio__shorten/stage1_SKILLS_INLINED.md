---
name: shorten
description: Shorten URLs using is.gd (no auth required). Returns a permanent short link.
---

# Shorten

Quickly shorten URLs using the [is.gd](https://is.gd) service. No API key or account required.

## Usage

```bash
/home/art/clawd/skills/shorten/shorten.sh "https://example.com/very/long/url"
```

## Examples

**Standard usage:**
```bash
shorten "https://google.com"
# Output: https://is.gd/O5d2Xq
```

**With custom alias (if supported by script extension later):**
Currently basic shortening only.

## Notes
- Links are permanent.
- No analytics dashboard (simple redirect).
- Rate limits apply (be reasonable).

## [Additional Markdown]

### README.md

---
name: shorten
description: Shorten URLs using is.gd (no auth required). Returns a permanent short link.
---

# Shorten

Quickly shorten URLs using the [is.gd](https://is.gd) service. No API key or account required.

## Usage

```bash
/home/art/clawd/skills/shorten/shorten.sh "https://example.com/very/long/url"
```

## Examples

**Standard usage:**
```bash
shorten "https://google.com"
# Output: https://is.gd/O5d2Xq
```

**With custom alias (if supported by script extension later):**
Currently basic shortening only.

## Notes
- Links are permanent.
- No analytics dashboard (simple redirect).
- Rate limits apply (be reasonable).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "shorten",
  "displayName": "Shorten",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769226457395,
    "commit": "https://github.com/clawdbot/skills/commit/52eb7508875a77ee4b42e8146a863a21859ef62b"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "isgd-shortener",
  "version": "1.0.0",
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
  "license": "MIT"
}
```

### shorten.sh

```shell
#!/usr/bin/env bash

URL="$1"

if [ -z "$URL" ]; then
  echo "Usage: shorten <url>"
  exit 1
fi

# Use curl with data-urlencode to handle special characters correctly
RESULT=$(curl -s -d "format=simple" --data-urlencode "url=$URL" "https://is.gd/create.php")

if [[ "$RESULT" == "Error"* ]]; then
  echo "❌ Failed: $RESULT"
  exit 1
fi

echo "$RESULT"
```

