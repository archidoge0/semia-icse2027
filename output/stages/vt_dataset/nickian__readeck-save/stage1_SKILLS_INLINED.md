---
name: readeck
description: Save articles to Readeck (self-hosted read-it-later app). Use when the user wants to save an article for later reading, add something to their reading list, or send a page to Readeck.
---

# Readeck

Save articles to a self-hosted Readeck instance for later reading.

## Setup

Set these environment variables (in your shell profile or Clawdbot config):

```bash
export READECK_URL="https://your-readeck-instance.com"
export READECK_API_TOKEN="your-api-token"
```

To get your API token: Readeck → Settings → API tokens → Create new token.

## Save an article

```bash
{baseDir}/scripts/save.sh "<URL>"
```

Example:
```bash
{baseDir}/scripts/save.sh "https://example.com/interesting-article"
```

## API Details

- **Endpoint:** `POST {READECK_URL}/api/bookmarks`
- **Auth:** Bearer token
- **Body:** `{"url": "..."}`

## Response

Returns `{"status":202,"message":"Link submited"}` on success.
Readeck will fetch and process the article content automatically.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nickian",
  "slug": "readeck-save",
  "displayName": "Readeck Save",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769622351012,
    "commit": "https://github.com/clawdbot/skills/commit/b377d5bd5cf6adf5ef11d6c0fe0b1c4e67488483"
  },
  "history": []
}
```

### scripts/save.sh

```shell
#!/bin/bash
# Save a URL to Readeck for later reading
# Usage: save.sh <url>
#
# Requires environment variables:
#   READECK_URL - Your Readeck instance URL (e.g., https://read.example.com)
#   READECK_API_TOKEN - Your Readeck API token

set -e

URL="$1"

if [ -z "$URL" ]; then
  echo "Usage: $0 <url>" >&2
  exit 1
fi

if [ -z "$READECK_URL" ]; then
  echo "Error: READECK_URL environment variable not set" >&2
  echo "Set it to your Readeck instance URL (e.g., https://read.example.com)" >&2
  exit 1
fi

if [ -z "$READECK_API_TOKEN" ]; then
  echo "Error: READECK_API_TOKEN environment variable not set" >&2
  echo "Get your token from Readeck → Settings → API tokens" >&2
  exit 1
fi

# Make API request
RESPONSE=$(curl -s -X POST "${READECK_URL}/api/bookmarks" \
  -H "Authorization: Bearer ${READECK_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{\"url\": \"$URL\"}")

# Check response
STATUS=$(echo "$RESPONSE" | jq -r '.status' 2>/dev/null)
MESSAGE=$(echo "$RESPONSE" | jq -r '.message' 2>/dev/null)

if [ "$STATUS" = "202" ]; then
  echo "Saved to Readeck: $URL"
else
  echo "Error saving to Readeck:" >&2
  echo "$RESPONSE" >&2
  exit 1
fi
```

