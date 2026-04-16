---
name: voicenotes
description: Sync and access voice notes from Voicenotes.com. Use when the user wants to retrieve their voice recordings, transcripts, and AI summaries from Voicenotes. Supports fetching notes, syncing to markdown, and searching transcripts.
---

# Voicenotes Integration

Sync voice notes from [voicenotes.com](https://voicenotes.com) into the workspace.

## Setup

1. Get access token from: https://voicenotes.com/app?obsidian=true#settings
2. Set environment variable: `export VOICENOTES_TOKEN="your-token-here"`

## Quick Start

```bash
# Verify connection
./scripts/get-user.sh | jq .

# Fetch recent notes (JSON)
./scripts/fetch-notes.sh | jq '.data[:3]'

# Sync all notes to markdown files
./scripts/sync-to-markdown.sh --output-dir ./voicenotes
```

## Scripts

### fetch-notes.sh
Fetch voice notes as JSON.
```bash
./scripts/fetch-notes.sh                    # All notes
./scripts/fetch-notes.sh --limit 10         # Last 10 notes
./scripts/fetch-notes.sh --since 2024-01-01 # Notes since date
```

### get-user.sh
Verify token and get user info.
```bash
./scripts/get-user.sh | jq '{name, email}'
```

### sync-to-markdown.sh
Sync notes to markdown files with frontmatter.
```bash
./scripts/sync-to-markdown.sh --output-dir ./voicenotes
```

Output format:
```markdown
---
voicenotes_id: abc123
created: 2024-01-15T10:30:00Z
tags: [idea, project]
---

# Note Title

## Transcript
The transcribed content...

## Summary
AI-generated summary...
```

## API Reference

Base URL: `https://api.voicenotes.com/api/integrations/obsidian-sync`

Headers required:
- `Authorization: Bearer {token}`
- `X-API-KEY: {token}`

Endpoints:
- `GET /user/info` - User details
- `GET /recordings` - List voice notes (paginated)
- `GET /recordings/{id}/signed-url` - Audio download URL

## Data Structure

Each voice note contains:
- `recording_id` - Unique identifier
- `title` - Note title
- `transcript` - Full transcript text
- `creations[]` - AI summaries, action items, etc.
- `tags[]` - User tags
- `created_at` / `updated_at` - Timestamps
- `duration` - Recording length in seconds

## Tips

- Notes are paginated; check `links.next` for more pages
- Use `--since` to fetch only new notes since last sync
- AI creations include summaries, todos, and custom prompts
- Rate limited to ~60 requests/minute

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shawnhansen",
  "slug": "voicenotes",
  "displayName": "Voicenotes",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769301971201,
    "commit": "https://github.com/clawdbot/skills/commit/3c68f58c3668168d97562cb68caccf2589fb6e42"
  },
  "history": []
}
```

### scripts/fetch-notes.sh

```shell
#!/bin/bash
# Fetch voice notes from Voicenotes.com API
# Usage: ./fetch-notes.sh [--since TIMESTAMP]
# Requires: VOICENOTES_TOKEN environment variable

set -e

API_BASE="https://api.voicenotes.com/api/integrations/obsidian-sync"
SINCE=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --since) SINCE="$2"; shift 2 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [ -z "$VOICENOTES_TOKEN" ]; then
  echo "Error: VOICENOTES_TOKEN environment variable not set" >&2
  echo "Get your token from: https://voicenotes.com/app?obsidian=true#settings" >&2
  exit 1
fi

# Build request body
if [ -n "$SINCE" ]; then
  BODY='{"obsidian_deleted_recording_ids": [], "last_synced_note_updated_at": "'"$SINCE"'"}'
else
  BODY='{"obsidian_deleted_recording_ids": []}'
fi

# Fetch notes (POST method)
curl -s \
  -X POST \
  -H "Authorization: Bearer ${VOICENOTES_TOKEN}" \
  -H "X-API-KEY: ${VOICENOTES_TOKEN}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d "$BODY" \
  "${API_BASE}/recordings"
```

### scripts/get-user.sh

```shell
#!/bin/bash
# Get Voicenotes user info
# Requires: VOICENOTES_TOKEN environment variable

set -e

API_BASE="https://api.voicenotes.com/api/integrations/obsidian-sync"

if [ -z "$VOICENOTES_TOKEN" ]; then
  echo "Error: VOICENOTES_TOKEN environment variable not set" >&2
  exit 1
fi

curl -s \
  -H "Authorization: Bearer ${VOICENOTES_TOKEN}" \
  -H "X-API-KEY: ${VOICENOTES_TOKEN}" \
  -H "Accept: application/json" \
  "${API_BASE}/user/info"
```

### scripts/sync-to-markdown.sh

```shell
#!/bin/bash
# Sync Voicenotes to markdown files
# Usage: ./sync-to-markdown.sh [--output-dir DIR]
# Requires: VOICENOTES_TOKEN environment variable, jq

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="${VOICENOTES_OUTPUT_DIR:-./voicenotes}"

# Parse arguments
while [[ $# -gt 0 ]]; do
  case $1 in
    --output-dir) OUTPUT_DIR="$2"; shift 2 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

if [ -z "$VOICENOTES_TOKEN" ]; then
  echo "Error: VOICENOTES_TOKEN environment variable not set" >&2
  exit 1
fi

if ! command -v jq &> /dev/null; then
  echo "Error: jq is required but not installed" >&2
  exit 1
fi

mkdir -p "$OUTPUT_DIR"

echo "Fetching voice notes..."
NOTES=$("$SCRIPT_DIR/fetch-notes.sh")

# Check for errors
if echo "$NOTES" | jq -e '.error' > /dev/null 2>&1; then
  echo "API Error: $(echo "$NOTES" | jq -r '.message // .error')" >&2
  exit 1
fi

# Process each note
COUNT=0
echo "$NOTES" | jq -c '.data[]' 2>/dev/null | while read -r note; do
  ID=$(echo "$note" | jq -r '.recording_id')
  TITLE=$(echo "$note" | jq -r '.title // "Untitled"' | tr -cd '[:alnum:] _-')
  CREATED=$(echo "$note" | jq -r '.created_at')
  DATE=$(echo "$CREATED" | cut -d'T' -f1)
  TRANSCRIPT=$(echo "$note" | jq -r '.transcript // ""')
  TAGS=$(echo "$note" | jq -r '.tags[]?.name' 2>/dev/null | tr '\n' ', ' | sed 's/, $//')
  
  # Get AI creations (summaries, etc)
  CREATIONS=$(echo "$note" | jq -r '.creations[]? | "## \(.type)\n\(.markdown_content // (.content.data | join("\n")))"' 2>/dev/null)
  
  # Build filename
  FILENAME="${DATE}-${TITLE:-$ID}.md"
  FILENAME=$(echo "$FILENAME" | tr ' ' '-' | tr -cd '[:alnum:]-_.')
  FILEPATH="${OUTPUT_DIR}/${FILENAME}"
  
  # Write markdown
  cat > "$FILEPATH" << EOF
---
voicenotes_id: ${ID}
created: ${CREATED}
tags: [${TAGS}]
---

# ${TITLE:-Untitled}

## Transcript

${TRANSCRIPT}

${CREATIONS}
EOF

  COUNT=$((COUNT + 1))
  echo "Synced: $FILENAME"
done

echo "Done! Synced notes to $OUTPUT_DIR"
```

