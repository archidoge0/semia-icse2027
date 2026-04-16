---
name: farcaster-skill
description: "Post, read, search, and engage on Farcaster via the Neynar API. Use when an agent needs to: (1) post casts with text, embeds, or in channels, (2) reply to or thread casts, (3) read a user's feed or a channel feed, (4) search casts by keyword, (5) look up user profiles by username or FID, (6) like or recast, (7) delete casts, (8) list or search channels. Pure bash+curl+jq — zero npm dependencies."
---

# Farcaster Skill (Neynar v2)

All scripts use the Neynar v2 REST API. Requires `curl` and `jq`.

## Setup

Set these env vars (or pass `--api-key` / `--signer` flags):

```bash
export NEYNAR_API_KEY="your-api-key"
export NEYNAR_SIGNER_UUID="your-signer-uuid"   # required for write ops
```

Alternatively, put credentials in a JSON file and source them:
```bash
eval $(jq -r '"export NEYNAR_API_KEY=\(.apiKey)\nexport NEYNAR_SIGNER_UUID=\(.signerUuid)"' /path/to/neynar.json)
```

## Scripts

### fc_cast.sh — Post a Cast

Post text, with optional embeds, channel, or reply-to.

```bash
# Simple text cast
scripts/fc_cast.sh --text "Hello Farcaster!"

# Cast with image/video embed
scripts/fc_cast.sh --text "Check this out" --embed "https://example.com/image.png"

# Cast with two embeds (max 2)
scripts/fc_cast.sh --text "Links" --embed "https://a.com" --embed "https://b.com"

# Post to a channel
scripts/fc_cast.sh --text "gm" --channel "base"

# Reply to a cast
scripts/fc_cast.sh --text "Great point!" --parent "0xabcdef1234..."

# Quote-cast (embed another cast)
scripts/fc_cast.sh --text "This 👆" --embed-cast "0xabcdef1234..." --embed-cast-fid 12345
```

Output: JSON `{success, hash}`.

### fc_feed.sh — Read Feeds

```bash
# User's casts by FID
scripts/fc_feed.sh --fid 3 --limit 10

# User's casts by username
scripts/fc_feed.sh --username "vitalik" --limit 5

# Channel feed
scripts/fc_feed.sh --channel "base" --limit 10

# Following feed (casts from people the signer follows)
scripts/fc_feed.sh --following --fid 3 --limit 10

# Cast replies/thread
scripts/fc_feed.sh --thread "0xabcdef..."

# Pagination with cursor
scripts/fc_feed.sh --fid 3 --cursor "eyJwYWdlIjoxfQ=="
```

Output: JSON array of casts with `{hash, author, text, timestamp, embeds, reactions, replies}`.

### fc_user.sh — User Lookup

```bash
# By username
scripts/fc_user.sh --username "dwr"

# By FID
scripts/fc_user.sh --fid 3

# By Ethereum address (verified)
scripts/fc_user.sh --address "0x1234..."

# Bulk by FIDs
scripts/fc_user.sh --fids "3,194,6131"
```

Output: JSON user object(s) with `{fid, username, display_name, bio, follower_count, following_count, verified_addresses}`.

### fc_search.sh — Search Casts

```bash
# Search by keyword
scripts/fc_search.sh --query "base chain"

# Search with author filter
scripts/fc_search.sh --query "ethereum" --author-fid 3

# Search in channel
scripts/fc_search.sh --query "gm" --channel "base"

# Limit results
scripts/fc_search.sh --query "nft" --limit 5
```

Output: JSON array of matching casts.

### fc_react.sh — Like / Recast

```bash
# Like a cast
scripts/fc_react.sh --like "0xabcdef..."

# Unlike
scripts/fc_react.sh --like "0xabcdef..." --undo

# Recast
scripts/fc_react.sh --recast "0xabcdef..."

# Undo recast
scripts/fc_react.sh --recast "0xabcdef..." --undo
```

### fc_delete.sh — Delete a Cast

```bash
scripts/fc_delete.sh --hash "0xabcdef..."
```

### fc_channels.sh — List and Search Channels

```bash
# Search channels by keyword
scripts/fc_channels.sh --search "defi"

# Get channel details by ID
scripts/fc_channels.sh --id "base"

# List trending channels
scripts/fc_channels.sh --trending --limit 10
```

## Common Patterns

### Thread a multi-cast announcement

```bash
HASH1=$(scripts/fc_cast.sh --text "Thread 🧵 1/3: Big news!" --channel "base" | jq -r .hash)
HASH2=$(scripts/fc_cast.sh --text "2/3: Details here..." --parent "$HASH1" | jq -r .hash)
scripts/fc_cast.sh --text "3/3: Link below" --parent "$HASH2" --embed "https://example.com"
```

### Monitor mentions (poll loop)

```bash
while true; do
  scripts/fc_search.sh --query "@yourusername" --limit 5
  sleep 300
done
```

### Post with media (upload first, then embed)

```bash
# Upload to catbox/litterbox first
URL=$(curl -sS -F "reqtype=fileupload" -F "time=72h" \
  -F "fileToUpload=@/path/to/image.png" \
  https://litterbox.catbox.moe/resources/internals/api.php)

# Then embed the URL
scripts/fc_cast.sh --text "Check this out!" --embed "$URL"
```

## Free vs Paid Tier

Not all endpoints are available on Neynar's free plan.

| Feature | Script | Free? |
|---------|--------|-------|
| Post cast | fc_cast.sh | ✅ |
| User casts feed | fc_feed.sh --fid | ✅ |
| User lookup (username/FID/address) | fc_user.sh | ✅ |
| Like / recast | fc_react.sh | ✅ |
| Following feed | fc_feed.sh --following | ✅ |
| Channel feed | fc_feed.sh --channel | ❌ Paid |
| Cast search | fc_search.sh | ❌ Paid |
| Channel search/details/trending | fc_channels.sh | ❌ Paid |
| Delete cast | fc_delete.sh | ❌ Paid |
| Thread/conversation | fc_feed.sh --thread | ✅ |

Scripts that hit paid endpoints will exit non-zero with a clear `402 PaymentRequired` error.

## Error Handling

All scripts exit 0 on success, non-zero on failure. Errors print to stderr as JSON:
```json
{"error": "message", "status": 403}
```

Common errors:
- `401` — Invalid API key
- `402` — Feature requires paid Neynar plan
- `403` — Signer not approved or not paired with API key
- `404` — Cast/user/channel not found
- `429` — Rate limited (Neynar free tier: 300 req/min)

## API Reference

See `references/neynar_endpoints.md` for the full endpoint list and parameter docs.

## [Additional Markdown]

### README.md

# farcaster-skill (Neynar)

Small, reliable scripts for Farcaster via the **Neynar v2 API**.

## Requirements

- bash
- curl
- jq
- python3 (for URL encoding)

## Setup

Export:

```bash
export NEYNAR_API_KEY="..."
export NEYNAR_SIGNER_UUID="..."   # required for write ops (cast, like/recast, delete)
```

## Quick start

```bash
# user lookup
./scripts/fc_user.sh --username dwr

# read a user's casts
./scripts/fc_feed.sh --fid 3 --limit 5

# post a cast (write)
./scripts/fc_cast.sh --text "Hello Farcaster!"
```

## Notes

- Some endpoints are **paid** on Neynar; scripts will surface `402 PaymentRequired`.
- All scripts emit JSON on success and emit a JSON error object to stderr on failure.

See `SKILL.md` for full agent-facing docs and `references/neynar_endpoints.md` for the endpoint reference.

### references/neynar_endpoints.md

# Neynar v2 API — Endpoint Reference

Base URL: `https://api.neynar.com/v2/farcaster`

All requests require header: `x-api-key: <NEYNAR_API_KEY>`

## Casts

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/cast` | Post a new cast |
| DELETE | `/cast` | Delete a cast |
| GET | `/cast?identifier=HASH&type=hash` | Lookup cast by hash |
| GET | `/cast?identifier=URL&type=url` | Lookup cast by Warpcast URL |
| GET | `/cast/conversation?identifier=HASH&type=hash` | Get thread/replies |
| GET | `/cast/search?q=QUERY` | Search casts |

### POST /cast — Body
```json
{
  "signer_uuid": "required",
  "text": "max 320 chars",
  "embeds": [{"url": "..."}, {"cast_id": {"hash": "0x...", "fid": 123}}],
  "channel_id": "optional",
  "parent": "hash or parent_url (for replies)",
  "idem": "optional idempotency key",
  "parent_author_fid": "optional, int"
}
```

### DELETE /cast — Body
```json
{
  "signer_uuid": "required",
  "target_hash": "0x..."
}
```

## Feeds

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/feed/user/casts?fid=FID&limit=N` | User's casts |
| GET | `/feed?feed_type=following&fid=FID&limit=N` | Following feed |
| GET | `/feed/channels?channel_ids=ID&limit=N` | Channel feed |
| GET | `/feed/trending?limit=N` | Trending casts |

Pagination: all feed endpoints return `next.cursor` for pagination via `&cursor=TOKEN`.

## Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/user/by_username?username=NAME` | Lookup by username |
| GET | `/user/bulk?fids=1,2,3` | Bulk lookup by FIDs |
| GET | `/user/bulk-by-address?addresses=0x...` | Lookup by ETH address |
| GET | `/user/search?q=NAME&limit=N` | Search users |

## Reactions

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/reaction` | Add like or recast |
| DELETE | `/reaction` | Remove like or recast |

### Body
```json
{
  "signer_uuid": "required",
  "reaction_type": "like" | "recast",
  "target": "0x... (cast hash)"
}
```

## Channels

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/channel?id=ID` | Channel details |
| GET | `/channel/search?q=KEYWORD` | Search channels |
| GET | `/channel/trending?time_window=7d` | Trending channels |
| GET | `/channel/list?limit=N` | List all channels |

## Follows

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/user/follow` | Follow a user |
| DELETE | `/user/follow` | Unfollow a user |

### Body
```json
{
  "signer_uuid": "required",
  "target_fids": [123, 456]
}
```

## Rate Limits

- Free tier: 300 requests/minute
- Paid tiers scale higher
- Rate-limited responses return HTTP 429

## Common Response Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 400 | Bad request (invalid params) |
| 401 | Invalid API key |
| 403 | Signer not approved / wrong API key |
| 404 | Resource not found |
| 429 | Rate limited |
| 500 | Neynar server error |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "openclaw-consensus-bot",
  "slug": "farcaster-skill",
  "displayName": "Farcaster Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770621564714,
    "commit": "https://github.com/openclaw/skills/commit/e215ce1591eff8677abd61e43aa947ae34c54fcb"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "farcaster-skill",
  "private": true,
  "type": "module",
  "scripts": {
    "test": "bash tests/smoke.sh"
  }
}
```

### scripts/fc_cast.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_cast.sh — Post a cast to Farcaster via Neynar v2 API
# Supports text, embeds (URL or cast), channel, and reply-to.

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
SIGNER="${NEYNAR_SIGNER_UUID:-}"
TEXT=""
EMBEDS=()
EMBED_CASTS=()
CHANNEL=""
PARENT=""
IDEM=""

usage() {
  cat <<'EOF'
Usage: fc_cast.sh --text "message" [options]

Options:
  --text TEXT            Cast text (required, max 320 chars)
  --embed URL            Embed a URL (image, video, link). Can use twice (max 2).
  --embed-cast HASH      Embed another cast by hash (+ --embed-cast-fid FID)
  --embed-cast-fid FID   FID of the embedded cast's author
  --channel ID           Post to a channel (e.g. "base", "farcaster")
  --parent HASH          Reply to a cast (parent hash or URL)
  --idem KEY             Idempotency key (prevents duplicate posts)
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  --signer UUID          Signer UUID (or set NEYNAR_SIGNER_UUID)
  -h, --help             Show this help

Examples:
  fc_cast.sh --text "Hello Farcaster!"
  fc_cast.sh --text "Look at this" --embed "https://img.com/pic.png" --channel "base"
  fc_cast.sh --text "Great thread!" --parent "0xabc123..."
EOF
  exit 0
}

EMBED_CAST_FID=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --text) TEXT="$2"; shift 2 ;;
    --embed) EMBEDS+=("$2"); shift 2 ;;
    --embed-cast) EMBED_CASTS+=("$2"); shift 2 ;;
    --embed-cast-fid) EMBED_CAST_FID="$2"; shift 2 ;;
    --channel) CHANNEL="$2"; shift 2 ;;
    --parent) PARENT="$2"; shift 2 ;;
    --idem) IDEM="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    --signer) SIGNER="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set. Use --api-key or export NEYNAR_API_KEY."}' >&2
  exit 1
fi
if [[ -z "$SIGNER" ]]; then
  echo '{"error":"NEYNAR_SIGNER_UUID not set. Use --signer or export NEYNAR_SIGNER_UUID."}' >&2
  exit 1
fi
if [[ -z "$TEXT" ]]; then
  echo '{"error":"--text is required"}' >&2
  exit 1
fi

# Build JSON body
BODY=$(jq -n --arg signer "$SIGNER" --arg text "$TEXT" '{signer_uuid: $signer, text: $text}')

# Add embeds (URL embeds)
if [[ ${#EMBEDS[@]} -gt 0 ]]; then
  EMBED_JSON="[]"
  for url in "${EMBEDS[@]}"; do
    EMBED_JSON=$(echo "$EMBED_JSON" | jq --arg u "$url" '. + [{"url": $u}]')
  done
  BODY=$(echo "$BODY" | jq --argjson e "$EMBED_JSON" '. + {embeds: $e}')
fi

# Add cast embeds
if [[ ${#EMBED_CASTS[@]} -gt 0 ]]; then
  EXISTING=$(echo "$BODY" | jq '.embeds // []')
  for hash in "${EMBED_CASTS[@]}"; do
    if [[ -n "$EMBED_CAST_FID" ]]; then
      EXISTING=$(echo "$EXISTING" | jq --arg h "$hash" --argjson f "$EMBED_CAST_FID" '. + [{"cast_id": {"hash": $h, "fid": $f}}]')
    else
      echo '{"error":"--embed-cast-fid is required when using --embed-cast"}' >&2
      exit 1
    fi
  done
  BODY=$(echo "$BODY" | jq --argjson e "$EXISTING" '. + {embeds: $e}')
fi

# Add optional fields
if [[ -n "$CHANNEL" ]]; then
  BODY=$(echo "$BODY" | jq --arg c "$CHANNEL" '. + {channel_id: $c}')
fi
if [[ -n "$PARENT" ]]; then
  BODY=$(echo "$BODY" | jq --arg p "$PARENT" '. + {parent: $p}')
fi
if [[ -n "$IDEM" ]]; then
  BODY=$(echo "$BODY" | jq --arg i "$IDEM" '. + {idem: $i}')
fi

# Make the request
RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" -X POST "$NEYNAR_BASE/cast" \
  -H "x-api-key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "$BODY")

HTTP_CODE=$(echo "$RESP" | tail -1)
RESP_BODY=$(echo "$RESP" | sed '$d')

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
  echo "$RESP_BODY" | jq '{success: .success, hash: .cast.hash, author_fid: .cast.author.fid, text: .cast.text}'
else
  echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2
  exit 1
fi
```

### scripts/fc_channels.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_channels.sh — List, search, and look up Farcaster channels via Neynar v2 API

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
SEARCH=""
CHANNEL_ID=""
TRENDING=false
LIMIT=10

usage() {
  cat <<'EOF'
Usage: fc_channels.sh [options]

Actions (pick one):
  --search KEYWORD       Search channels by name/description
  --id CHANNEL_ID        Get channel details by ID (e.g. "base")
  --trending             List trending channels

Options:
  --limit N              Number of results (default 10)
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  -h, --help             Show this help

Examples:
  fc_channels.sh --search "defi"
  fc_channels.sh --id "base"
  fc_channels.sh --trending --limit 20
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --search) SEARCH="$2"; shift 2 ;;
    --id) CHANNEL_ID="$2"; shift 2 ;;
    --trending) TRENDING=true; shift ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set."}' >&2; exit 1
fi

HEADERS=(-H "x-api-key: $API_KEY")

if [[ -n "$CHANNEL_ID" ]]; then
  URL="$NEYNAR_BASE/channel?id=$CHANNEL_ID"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '.channel | {
      id, name, description,
      image_url,
      follower_count,
      created_at,
      lead: .lead.username,
      url
    }'
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

elif [[ -n "$SEARCH" ]]; then
  ENCODED=$(python3 -c 'import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))' "$SEARCH" 2>/dev/null || echo "$SEARCH")
  URL="$NEYNAR_BASE/channel/search?q=$ENCODED&limit=$LIMIT"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '[.channels[] | {
      id, name, description: .description[0:100],
      follower_count, image_url
    }]'
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

elif [[ "$TRENDING" == "true" ]]; then
  URL="$NEYNAR_BASE/channel/trending?time_window=7d&limit=$LIMIT"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '[.channels[] | {
      id: .channel.id, name: .channel.name,
      description: .channel.description[0:100],
      follower_count: .channel.follower_count
    }]'
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

else
  echo '{"error":"Specify one of: --search, --id, --trending"}' >&2
  exit 1
fi
```

### scripts/fc_delete.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_delete.sh — Delete a Farcaster cast via Neynar v2 API

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
SIGNER="${NEYNAR_SIGNER_UUID:-}"
HASH=""

usage() {
  cat <<'EOF'
Usage: fc_delete.sh --hash "0xabcdef..."

Options:
  --hash HASH            Cast hash to delete (required)
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  --signer UUID          Signer UUID (or set NEYNAR_SIGNER_UUID)
  -h, --help             Show this help

Example:
  fc_delete.sh --hash "0x71d5225f77e0164388b1d4c120825f3a2c1f131c"
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --hash) HASH="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    --signer) SIGNER="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set."}' >&2; exit 1
fi
if [[ -z "$SIGNER" ]]; then
  echo '{"error":"NEYNAR_SIGNER_UUID not set."}' >&2; exit 1
fi
if [[ -z "$HASH" ]]; then
  echo '{"error":"--hash is required"}' >&2; exit 1
fi

BODY=$(jq -n --arg s "$SIGNER" --arg h "$HASH" '{signer_uuid: $s, target_hash: $h}')

RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" -X DELETE "$NEYNAR_BASE/cast" \
  -H "x-api-key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "$BODY")

HTTP_CODE=$(echo "$RESP" | tail -1)
RESP_BODY=$(echo "$RESP" | sed '$d')

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
  echo '{"success":true,"deleted":"'"$HASH"'"}'
else
  echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2
  exit 1
fi
```

### scripts/fc_feed.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_feed.sh — Read Farcaster feeds via Neynar v2 API
# Supports: user casts, channel feed, following feed, thread/replies.

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
FID=""
USERNAME=""
CHANNEL=""
FOLLOWING=false
THREAD=""
LIMIT=10
CURSOR=""

usage() {
  cat <<'EOF'
Usage: fc_feed.sh [options]

Feed types (pick one):
  --fid FID              User's casts by FID
  --username NAME        User's casts by username (resolves to FID)
  --channel ID           Channel feed (e.g. "base")
  --following             Following feed (requires --fid)
  --thread HASH          Thread/replies for a cast hash

Options:
  --limit N              Number of casts (default 10, max 100)
  --cursor TOKEN         Pagination cursor from previous response
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  -h, --help             Show this help

Examples:
  fc_feed.sh --fid 3 --limit 5
  fc_feed.sh --username "vitalik" --limit 10
  fc_feed.sh --channel "base" --limit 20
  fc_feed.sh --thread "0xabc123..."
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --fid) FID="$2"; shift 2 ;;
    --username) USERNAME="$2"; shift 2 ;;
    --channel) CHANNEL="$2"; shift 2 ;;
    --following) FOLLOWING=true; shift ;;
    --thread) THREAD="$2"; shift 2 ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --cursor) CURSOR="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set. Use --api-key or export NEYNAR_API_KEY."}' >&2
  exit 1
fi

HEADERS=(-H "x-api-key: $API_KEY")

# Resolve username to FID if needed
if [[ -n "$USERNAME" && -z "$FID" ]]; then
  USER_RESP=$(curl -sS --connect-timeout 10 --max-time 30 "$NEYNAR_BASE/user/by_username?username=$USERNAME" "${HEADERS[@]}")
  FID=$(echo "$USER_RESP" | jq -r '.user.fid // empty')
  if [[ -z "$FID" ]]; then
    echo '{"error":"Could not resolve username to FID","username":"'"$USERNAME"'"}' >&2
    exit 1
  fi
fi

# Build URL based on feed type
if [[ -n "$THREAD" ]]; then
  URL="$NEYNAR_BASE/cast/conversation?identifier=$THREAD&type=hash&reply_depth=2&include_chronological_parent_casts=false&limit=$LIMIT"
  [[ -n "$CURSOR" ]] && URL="$URL&cursor=$CURSOR"

elif [[ -n "$CHANNEL" ]]; then
  URL="$NEYNAR_BASE/feed/channels?channel_ids=$CHANNEL&limit=$LIMIT&with_recasts=true"
  [[ -n "$CURSOR" ]] && URL="$URL&cursor=$CURSOR"

elif [[ "$FOLLOWING" == "true" ]]; then
  if [[ -z "$FID" ]]; then
    echo '{"error":"--following requires --fid"}' >&2
    exit 1
  fi
  URL="$NEYNAR_BASE/feed?feed_type=following&fid=$FID&limit=$LIMIT&with_recasts=true"
  [[ -n "$CURSOR" ]] && URL="$URL&cursor=$CURSOR"

elif [[ -n "$FID" ]]; then
  URL="$NEYNAR_BASE/feed/user/casts?fid=$FID&limit=$LIMIT&include_replies=false"
  [[ -n "$CURSOR" ]] && URL="$URL&cursor=$CURSOR"

else
  echo '{"error":"Specify one of: --fid, --username, --channel, --following, --thread"}' >&2
  exit 1
fi

RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
HTTP_CODE=$(echo "$RESP" | tail -1)
RESP_BODY=$(echo "$RESP" | sed '$d')

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
  # Normalize output: extract casts array + cursor
  if [[ -n "$THREAD" ]]; then
    echo "$RESP_BODY" | jq '{
      casts: [.conversation.cast] + (.conversation.cast.direct_replies // [])
        | map({
            hash, text, timestamp,
            author: {fid: .author.fid, username: .author.username, display_name: .author.display_name},
            embeds: [.embeds[]? | .url // .cast.hash],
            reactions: {likes: .reactions.likes_count, recasts: .reactions.recasts_count},
            replies: .replies.count
          })
    }'
  else
    echo "$RESP_BODY" | jq '{
      casts: [.casts[] | {
        hash, text, timestamp,
        author: {fid: .author.fid, username: .author.username, display_name: .author.display_name},
        embeds: [.embeds[]? | .url // .cast.hash],
        reactions: {likes: .reactions.likes_count, recasts: .reactions.recasts_count},
        replies: .replies.count
      }],
      next_cursor: .next.cursor
    }'
  fi
else
  echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2
  exit 1
fi
```

### scripts/fc_react.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_react.sh — Like or recast on Farcaster via Neynar v2 API

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
SIGNER="${NEYNAR_SIGNER_UUID:-}"
LIKE_HASH=""
RECAST_HASH=""
UNDO=false

usage() {
  cat <<'EOF'
Usage: fc_react.sh [options]

Actions (pick one):
  --like HASH            Like a cast by hash
  --recast HASH          Recast a cast by hash

Modifiers:
  --undo                 Remove the like/recast instead of adding

Options:
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  --signer UUID          Signer UUID (or set NEYNAR_SIGNER_UUID)
  -h, --help             Show this help

Examples:
  fc_react.sh --like "0xabcdef..."
  fc_react.sh --like "0xabcdef..." --undo
  fc_react.sh --recast "0xabcdef..."
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --like) LIKE_HASH="$2"; shift 2 ;;
    --recast) RECAST_HASH="$2"; shift 2 ;;
    --undo) UNDO=true; shift ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    --signer) SIGNER="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set."}' >&2; exit 1
fi
if [[ -z "$SIGNER" ]]; then
  echo '{"error":"NEYNAR_SIGNER_UUID not set."}' >&2; exit 1
fi

HEADERS=(-H "x-api-key: $API_KEY" -H "Content-Type: application/json")

if [[ -n "$LIKE_HASH" ]]; then
  ENDPOINT="$NEYNAR_BASE/reaction"
  BODY=$(jq -n --arg s "$SIGNER" --arg h "$LIKE_HASH" '{signer_uuid: $s, reaction_type: "like", target: $h}')

  if [[ "$UNDO" == "true" ]]; then
    METHOD="-X DELETE"
  else
    METHOD="-X POST"
  fi

elif [[ -n "$RECAST_HASH" ]]; then
  ENDPOINT="$NEYNAR_BASE/reaction"
  BODY=$(jq -n --arg s "$SIGNER" --arg h "$RECAST_HASH" '{signer_uuid: $s, reaction_type: "recast", target: $h}')

  if [[ "$UNDO" == "true" ]]; then
    METHOD="-X DELETE"
  else
    METHOD="-X POST"
  fi

else
  echo '{"error":"Specify --like or --recast with a cast hash"}' >&2
  exit 1
fi

RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" $METHOD "$ENDPOINT" "${HEADERS[@]}" -d "$BODY")
HTTP_CODE=$(echo "$RESP" | tail -1)
RESP_BODY=$(echo "$RESP" | sed '$d')

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
  ACTION="liked"
  [[ -n "$RECAST_HASH" ]] && ACTION="recasted"
  [[ "$UNDO" == "true" ]] && ACTION="un${ACTION}"
  echo "$RESP_BODY" | jq --arg a "$ACTION" '{success: .success, action: $a}'
else
  echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2
  exit 1
fi
```

### scripts/fc_search.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_search.sh — Search Farcaster casts via Neynar v2 API

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
QUERY=""
AUTHOR_FID=""
CHANNEL=""
LIMIT=10
CURSOR=""

usage() {
  cat <<'EOF'
Usage: fc_search.sh --query "keyword" [options]

Options:
  --query TEXT           Search query (required)
  --author-fid FID       Filter by author FID
  --channel ID           Filter by channel
  --limit N              Number of results (default 10, max 100)
  --cursor TOKEN         Pagination cursor
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  -h, --help             Show this help

Examples:
  fc_search.sh --query "base chain"
  fc_search.sh --query "ethereum" --author-fid 3 --limit 5
  fc_search.sh --query "gm" --channel "base"
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --query) QUERY="$2"; shift 2 ;;
    --author-fid) AUTHOR_FID="$2"; shift 2 ;;
    --channel) CHANNEL="$2"; shift 2 ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --cursor) CURSOR="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set. Use --api-key or export NEYNAR_API_KEY."}' >&2
  exit 1
fi
if [[ -z "$QUERY" ]]; then
  echo '{"error":"--query is required"}' >&2
  exit 1
fi

HEADERS=(-H "x-api-key: $API_KEY")

# URL-encode query
ENCODED_QUERY=$(python3 -c 'import urllib.parse,sys; print(urllib.parse.quote(sys.argv[1]))' "$QUERY" 2>/dev/null || echo "$QUERY")

URL="$NEYNAR_BASE/cast/search?q=$ENCODED_QUERY&limit=$LIMIT"
[[ -n "$AUTHOR_FID" ]] && URL="$URL&author_fid=$AUTHOR_FID"
[[ -n "$CHANNEL" ]] && URL="$URL&channel_id=$CHANNEL"
[[ -n "$CURSOR" ]] && URL="$URL&cursor=$CURSOR"

RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
HTTP_CODE=$(echo "$RESP" | tail -1)
RESP_BODY=$(echo "$RESP" | sed '$d')

if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
  echo "$RESP_BODY" | jq '{
    casts: [.result.casts[] | {
      hash, text, timestamp,
      author: {fid: .author.fid, username: .author.username, display_name: .author.display_name},
      embeds: [.embeds[]? | .url // .cast.hash],
      reactions: {likes: .reactions.likes_count, recasts: .reactions.recasts_count},
      replies: .replies.count
    }],
    next_cursor: .next.cursor
  }'
else
  echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2
  exit 1
fi
```

### scripts/fc_user.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# fc_user.sh — Look up Farcaster users via Neynar v2 API
# Supports: by username, by FID, by ETH address, bulk by FIDs.

NEYNAR_BASE="https://api.neynar.com/v2/farcaster"
API_KEY="${NEYNAR_API_KEY:-}"
USERNAME=""
FID=""
ADDRESS=""
FIDS=""

usage() {
  cat <<'EOF'
Usage: fc_user.sh [options]

Lookup methods (pick one):
  --username NAME        Look up by Farcaster username
  --fid FID              Look up by FID
  --address ADDR         Look up by verified ETH address
  --fids "1,2,3"         Bulk lookup by comma-separated FIDs (max 100)

Options:
  --api-key KEY          Neynar API key (or set NEYNAR_API_KEY)
  -h, --help             Show this help

Examples:
  fc_user.sh --username "dwr"
  fc_user.sh --fid 3
  fc_user.sh --address "0x1234..."
  fc_user.sh --fids "3,194,6131"
EOF
  exit 0
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --username) USERNAME="$2"; shift 2 ;;
    --fid) FID="$2"; shift 2 ;;
    --address) ADDRESS="$2"; shift 2 ;;
    --fids) FIDS="$2"; shift 2 ;;
    --api-key) API_KEY="$2"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$API_KEY" ]]; then
  echo '{"error":"NEYNAR_API_KEY not set. Use --api-key or export NEYNAR_API_KEY."}' >&2
  exit 1
fi

HEADERS=(-H "x-api-key: $API_KEY")

format_user() {
  jq '{
    fid, username, display_name,
    bio: .profile.bio.text,
    pfp_url,
    follower_count, following_count,
    verified_eth: [.verified_addresses.eth_addresses[]?],
    verified_sol: [.verified_addresses.sol_addresses[]?],
    score,
    registered_at
  }'
}

if [[ -n "$USERNAME" ]]; then
  URL="$NEYNAR_BASE/user/by_username?username=$USERNAME"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '.user' | format_user
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

elif [[ -n "$FIDS" ]]; then
  URL="$NEYNAR_BASE/user/bulk?fids=$FIDS"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '[.users[] | {
      fid, username, display_name,
      bio: .profile.bio.text,
      pfp_url,
      follower_count, following_count,
      verified_eth: [.verified_addresses.eth_addresses[]?],
      score
    }]'
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

elif [[ -n "$FID" ]]; then
  URL="$NEYNAR_BASE/user/bulk?fids=$FID"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    echo "$RESP_BODY" | jq '.users[0]' | format_user
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

elif [[ -n "$ADDRESS" ]]; then
  URL="$NEYNAR_BASE/user/bulk-by-address?addresses=$ADDRESS"
  RESP=$(curl -sS --connect-timeout 10 --max-time 30 -w "\n%{http_code}" "$URL" "${HEADERS[@]}")
  HTTP_CODE=$(echo "$RESP" | tail -1)
  RESP_BODY=$(echo "$RESP" | sed '$d')

  if [[ "$HTTP_CODE" -ge 200 && "$HTTP_CODE" -lt 300 ]]; then
    # Response keyed by address
    echo "$RESP_BODY" | jq --arg a "$ADDRESS" '
      (.[$a] // [(.[] | .[])]) | .[0] // empty |
      {
        fid, username, display_name,
        bio: .profile.bio.text,
        pfp_url,
        follower_count, following_count,
        verified_eth: [.verified_addresses.eth_addresses[]?],
        score
      }
    '
  else
    echo "$RESP_BODY" | jq --argjson s "$HTTP_CODE" '. + {status: $s}' >&2; exit 1
  fi

else
  echo '{"error":"Specify one of: --username, --fid, --fids, --address"}' >&2
  exit 1
fi
```

### tests/smoke.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "[smoke] deps"
command -v jq >/dev/null
command -v python3 >/dev/null

echo "[smoke] --help works (offline)"
./scripts/fc_user.sh --help >/dev/null
./scripts/fc_feed.sh --help >/dev/null
./scripts/fc_cast.sh --help >/dev/null
./scripts/fc_search.sh --help >/dev/null
./scripts/fc_channels.sh --help >/dev/null
./scripts/fc_react.sh --help >/dev/null
./scripts/fc_delete.sh --help >/dev/null

echo "[smoke] required env var errors"
set +e
OUT=$(NEYNAR_API_KEY="" ./scripts/fc_user.sh --username dwr 2>&1)
CODE=$?
set -e
[[ $CODE -ne 0 ]]
echo "$OUT" | grep -q "NEYNAR_API_KEY"

echo "[smoke] stubbed API calls"
export NEYNAR_API_KEY="test-key"
export NEYNAR_SIGNER_UUID="test-signer"
export PATH="$ROOT/tests/stubs:$PATH"

# user lookup
U=$(./scripts/fc_user.sh --username dwr)
echo "$U" | jq -e '.username=="dwr" and .fid==3' >/dev/null

# feed
F=$(./scripts/fc_feed.sh --fid 3 --limit 1)
echo "$F" | jq -e '.casts[0].hash=="0xaaa" and .next_cursor=="CUR"' >/dev/null

# post cast
C=$(./scripts/fc_cast.sh --text "Hello")
echo "$C" | jq -e '.success==true and .hash=="0xbbb"' >/dev/null

# search
S=$(./scripts/fc_search.sh --query "base" --limit 1)
echo "$S" | jq -e '.casts[0].hash=="0xccc" and .next_cursor=="CUR2"' >/dev/null

# channel
CH=$(./scripts/fc_channels.sh --id base)
echo "$CH" | jq -e '.id=="base" and .lead=="lead"' >/dev/null

echo "[smoke] OK"
```

