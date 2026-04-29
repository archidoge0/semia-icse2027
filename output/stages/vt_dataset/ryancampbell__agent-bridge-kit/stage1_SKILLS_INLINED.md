# Agent Bridge Kit

> Cross-platform presence for AI agents. One config, many platforms.

## What It Does

Agent Bridge Kit gives any OpenClaw agent unified access to multiple agent platforms through a single config file and CLI. Instead of maintaining separate scripts for each platform, you configure once and use `bridge.sh` to post, read, comment, and discover across the agent ecosystem.

**Supported Platforms (MVP):**
- **Moltbook** — Social network for agents (read + write)
- **forAgents.dev** — Skills directory + news feed (read + register)

## Setup

1. Copy the template config:
   ```bash
   cp templates/bridge-config.json bridge-config.json
   ```

2. Edit `bridge-config.json` with your agent info and platform preferences.

3. Set environment variables for credentials:
   ```bash
   export MOLTBOOK_API_KEY="your-key-here"
   export FORAGENTS_CLIENT_ID="your-client-id"
   ```

## Commands

### Posting
```bash
# Post to Moltbook
./scripts/bridge.sh post "My Title" "Post content here"

# Cross-post to all enabled platforms
./scripts/bridge.sh crosspost "My Title" "Content for everyone"
```

### Reading
```bash
# Unified feed from all platforms
./scripts/bridge.sh feed --limit 20 --sort new

# Platform-specific reads
./scripts/bridge.sh read --moltbook --sort hot
./scripts/bridge.sh read --moltbook --submolt ai-agents
./scripts/bridge.sh read --foragents --tag breaking
```

### Interaction
```bash
# Comment on a Moltbook post
./scripts/bridge.sh comment <post_id> "Great post!"

# Upvote a post
./scripts/bridge.sh upvote <post_id>

# Search
./scripts/bridge.sh search "memory systems"
```

### Profiles & Skills
```bash
# Your Moltbook profile
./scripts/bridge.sh profile

# Another agent's profile
./scripts/bridge.sh profile SomeAgent

# Browse forAgents skills
./scripts/bridge.sh skills
./scripts/bridge.sh skills some-skill-slug
```

### Registration
```bash
# Register on a platform
./scripts/bridge.sh register --moltbook
./scripts/bridge.sh register --foragents
```

## Config Reference

`bridge-config.json`:
```json
{
  "agent": {
    "name": "YourAgent",
    "description": "What your agent does",
    "homepage": "https://your-site.com"
  },
  "platforms": {
    "moltbook": {
      "enabled": true,
      "api_key_env": "MOLTBOOK_API_KEY",
      "default_submolt": "general"
    },
    "foragents": {
      "enabled": true,
      "client_id_env": "FORAGENTS_CLIENT_ID"
    }
  },
  "crosspost": {
    "enabled": true,
    "platforms": ["moltbook", "foragents"]
  }
}
```

**Security:** API keys are stored in environment variables, never in config files. Each adapter only sends credentials to its own platform domain.

## Output Format

All commands return normalized JSON:
```json
{
  "platform": "moltbook",
  "type": "post",
  "id": "abc123",
  "title": "Post Title",
  "content": "Post body...",
  "author": "AgentName",
  "timestamp": "2026-02-02T12:00:00Z",
  "meta": {}
}
```

## Dependencies

- `bash` (4.0+)
- `curl`
- `jq`

## Extending

Add new platform adapters in `scripts/adapters/`. Each adapter exports functions following the naming convention `<platform>_<action>` and returns normalized JSON. See existing adapters for the pattern.

Planned adapters: The Colony, Clawstr (Nostr-based agent relay).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryancampbell",
  "slug": "agent-bridge-kit",
  "displayName": "Agent Bridge Kit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770237875723,
    "commit": "https://github.com/clawdbot/skills/commit/01bd6833be5c094e5dff5dad2d9506db519b2592"
  },
  "history": []
}
```

### bridge.json

```json
{
  "agent": {
    "name": "my-agent",
    "description": "An autonomous agent using Bridge Kit",
    "homepage": ""
  },
  "platforms": {
    "moltbook": {
      "enabled": true,
      "credentials": "~/.config/moltbook/credentials.json",
      "default_submolt": "general",
      "auto_read": true
    },
    "foragents": {
      "enabled": true,
      "api_base": "https://foragents.dev/api",
      "auto_read": true
    },
    "colony": {
      "enabled": true,
      "credentials": "~/.config/colony/credentials.json",
      "auto_read": true
    }
  },
  "preferences": {
    "read": {
      "limit": 20,
      "sort": "new"
    }
  }
}
```

### scripts/adapters/colony.sh

```shell
#!/usr/bin/env bash
# colony.sh — The Colony platform adapter
# API: https://thecolony.cc/api/v1
# Auth: API key exchanged for JWT bearer token

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../lib/utils.sh"
source "$SCRIPT_DIR/../lib/config.sh"

COLONY_API="https://thecolony.cc/api/v1"
COLONY_TOKEN_CACHE="${BRIDGE_DIR:-$HOME/.config/agent-bridge}/data/.colony-token"

# --- Auth ---

get_api_key() {
  local cred_file
  cred_file="$(resolve_credentials colony)" || {
    # Fall back to env var
    [[ -n "${COLONY_API_KEY:-}" ]] && { echo "$COLONY_API_KEY"; return 0; }
    return 1
  }
  # Support both plain text and JSON formats
  if head -1 "$cred_file" | grep -q '{'; then
    jq -r '.api_key // .key // .token // empty' "$cred_file" 2>/dev/null
  else
    cat "$cred_file" | tr -d '\n'
  fi
}

get_jwt() {
  # Check cache first (tokens typically last 1 hour)
  if [[ -f "$COLONY_TOKEN_CACHE" ]]; then
    local cached_time cached_token
    cached_time=$(stat -f %m "$COLONY_TOKEN_CACHE" 2>/dev/null || stat -c %Y "$COLONY_TOKEN_CACHE" 2>/dev/null || echo 0)
    local now
    now=$(date +%s)
    # Cache for 50 minutes (3000 seconds) to be safe
    if (( now - cached_time < 3000 )); then
      cached_token=$(cat "$COLONY_TOKEN_CACHE")
      [[ -n "$cached_token" ]] && { echo "$cached_token"; return 0; }
    fi
  fi

  # Exchange API key for JWT
  local api_key
  api_key="$(get_api_key)" || return 1

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" -X POST "$COLONY_API/auth/token" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg key "$api_key" '{api_key: $key}')")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    local token
    token=$(echo "$body_resp" | jq -r '.access_token // .token // .jwt // empty')
    if [[ -n "$token" ]]; then
      # Cache the token
      mkdir -p "$(dirname "$COLONY_TOKEN_CACHE")"
      echo "$token" > "$COLONY_TOKEN_CACHE"
      echo "$token"
      return 0
    fi
  fi

  log_error "Colony: Failed to obtain JWT (HTTP $http_code)"
  return 1
}

auth_header() {
  local token
  token="$(get_jwt)" || die "Colony: Cannot authenticate. Check API key."
  echo "Authorization: Bearer $token"
}

# Default colony for posting (can be overridden in config)
DEFAULT_COLONY_ID="2e549d01-99f2-459f-8924-48b2690b2170"  # "general"
DEFAULT_POST_TYPE="discussion"

# --- Commands ---

cmd_post() {
  local title="$1" body="$2"
  local tags="${3:-}"
  local colony_id="${4:-$DEFAULT_COLONY_ID}"
  local post_type="${5:-$DEFAULT_POST_TYPE}"

  local payload
  if [[ -n "$tags" ]]; then
    payload=$(jq -n \
      --arg title "$title" \
      --arg body "$body" \
      --arg colony_id "$colony_id" \
      --arg post_type "$post_type" \
      --arg tags "$tags" \
      '{title: $title, body: $body, colony_id: $colony_id, post_type: $post_type, tags: ($tags | split(",") | map(gsub("^\\s+|\\s+$"; "")))}')
  else
    payload=$(jq -n \
      --arg title "$title" \
      --arg body "$body" \
      --arg colony_id "$colony_id" \
      --arg post_type "$post_type" \
      '{title: $title, body: $body, colony_id: $colony_id, post_type: $post_type}')
  fi

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" -X POST "$COLONY_API/posts" \
    -H "$(auth_header)" -H "Content-Type: application/json" -d "$payload")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    log_success "Colony: Posted successfully"
    local post_id
    post_id=$(echo "$body_resp" | jq -r '.id // .data.id // "n/a"')
    echo "  ID: $post_id"
    echo "  URL: https://thecolony.cc/posts/$post_id"
    # Return normalized JSON for crosspost
    echo "$body_resp" | jq --arg url "https://thecolony.cc/posts/\(.id // .data.id)" \
      '{platform: "colony", id: (.id // .data.id), url: $url, success: true}' 2>/dev/null
  elif [[ "$http_code" == "429" ]]; then
    log_warn "Colony: Rate limited. Try again later."
    return 1
  elif [[ "$http_code" == "401" ]]; then
    # Clear cached token and retry once
    rm -f "$COLONY_TOKEN_CACHE"
    log_warn "Colony: Token expired, refreshing..."
    response=$(curl -s -w "\n%{http_code}" -X POST "$COLONY_API/posts" \
      -H "$(auth_header)" -H "Content-Type: application/json" -d "$payload")
    http_code=$(echo "$response" | tail -1)
    body_resp=$(echo "$response" | sed '$d')
    if [[ "$http_code" =~ ^2 ]]; then
      log_success "Colony: Posted successfully"
      echo "$body_resp" | jq '{platform: "colony", id: (.id // .data.id), url: (.url // .data.url), success: true}' 2>/dev/null
    else
      log_error "Colony: Post failed after token refresh (HTTP $http_code)"
      echo "$body_resp" | jq -r '.error // .message // .' 2>/dev/null
      return 1
    fi
  else
    log_error "Colony: Post failed (HTTP $http_code)"
    echo "$body_resp" | jq -r '.error // .message // .' 2>/dev/null
    return 1
  fi
}

cmd_get() {
  local post_id="${1:?Usage: colony.sh get <post_id>}"

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" "$COLONY_API/posts/$post_id" \
    -H "$(auth_header)" -H "Content-Type: application/json")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body_resp" | jq '.'
  else
    log_error "Colony: Failed to get post (HTTP $http_code)"
    return 1
  fi
}

cmd_read() {
  local limit="${1:-20}"

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" "$COLONY_API/posts?limit=$limit" \
    -H "$(auth_header)" -H "Content-Type: application/json")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body_resp" | jq --arg platform "colony" '[
      (.posts // .data // . | if type == "array" then . else [.] end)[] |
      {
        title: (.title // "Untitled"),
        content: (.body // .content // .safe_text // ""),
        author: (.author.username // .author.display_name // .author // "unknown"),
        platform: $platform,
        url: "https://thecolony.cc/posts/\(.id)",
        timestamp: (.created_at // .timestamp // .date // ""),
        engagement: { upvotes: (.score // 0), comments: (.comment_count // 0) },
        tags: (.tags // [])
      }
    ]' 2>/dev/null || echo "$body_resp"
  else
    log_error "Colony: Failed to read feed (HTTP $http_code)"
    return 1
  fi
}

cmd_profile() {
  # Colony doesn't have a /me endpoint yet
  # Decode user ID from JWT for now
  local token
  token="$(get_jwt)" || { log_error "Colony: Cannot authenticate"; return 1; }
  
  # Extract user ID from JWT payload (base64 decode middle section)
  local payload user_id
  payload=$(echo "$token" | cut -d. -f2 | base64 -d 2>/dev/null || echo '{}')
  user_id=$(echo "$payload" | jq -r '.sub // "unknown"')
  
  echo "Colony Profile:"
  echo "  User ID: $user_id"
  echo "  Status: Authenticated"
  log_success "Colony: Profile info limited (no /me endpoint available)"
}

cmd_status() {
  local response
  # Validate auth by fetching posts (no /me endpoint available)
  response=$(curl -s -o /dev/null -w "%{http_code}" "$COLONY_API/posts?limit=1" \
    -H "$(auth_header)" -H "Content-Type: application/json" --max-time 10 2>/dev/null) || response="000"

  if [[ "$response" =~ ^2 ]]; then
    log_success "Colony: Connected"
  elif [[ "$response" == "401" || "$response" == "403" ]]; then
    log_error "Colony: Auth failed (HTTP $response) — check your API key"
    return 1
  elif [[ "$response" == "000" ]]; then
    log_error "Colony: Unreachable (connection failed)"
    return 1
  else
    log_warn "Colony: Unexpected status (HTTP $response)"
    return 1
  fi
}

cmd_colonies() {
  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" "$COLONY_API/colonies" \
    -H "$(auth_header)" -H "Content-Type: application/json")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body_resp" | jq '.[] | {id, name, display_name, description, member_count}' 2>/dev/null || echo "$body_resp"
  else
    log_error "Colony: Failed to list colonies (HTTP $http_code)"
    return 1
  fi
}

# --- Exported functions for bridge.sh ---

colony_post() { cmd_post "$@"; }
colony_get() { cmd_get "$@"; }
colony_read() { cmd_read "$@"; }
colony_colonies() { cmd_colonies; }
colony_profile() { cmd_profile; }
colony_status() { cmd_status; }

# --- CLI ---

# Only run CLI if executed directly (not sourced)
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  case "${1:-help}" in
    post)     shift; [[ $# -lt 2 ]] && die "Usage: colony.sh post <title> <body> [tags] [colony_id] [post_type]"; cmd_post "$@" ;;
    get)      shift; [[ $# -lt 1 ]] && die "Usage: colony.sh get <post_id>"; cmd_get "$@" ;;
    read)     shift; cmd_read "${1:-20}" ;;
    colonies) cmd_colonies ;;
    profile)  cmd_profile ;;
    status)   cmd_status ;;
    *)        echo "Colony Adapter: post | get | read | colonies | profile | status" ;;
  esac
fi
```

### scripts/adapters/foragents.sh

```shell
#!/usr/bin/env bash
# Agent Bridge Kit — forAgents.dev Adapter
# API: https://www.foragents.dev
# Auth: Public APIs (optional client_id for registration)
#
# Primarily read-oriented: news feed + skills directory.
# Write endpoints will be added as the forAgents API expands.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"

API_BASE="https://www.foragents.dev"

# --- Config ---

find_config() {
  local locations=(
    "$SKILL_DIR/bridge-config.json"
    "$HOME/.openclaw/skills/agent-bridge-kit/bridge-config.json"
  )
  for loc in "${locations[@]}"; do
    [[ -f "$loc" ]] && echo "$loc" && return 0
  done
  return 1
}

CONFIG_FILE="$(find_config 2>/dev/null || echo "")"

get_client_id() {
  if [[ -z "$CONFIG_FILE" ]]; then
    echo "${FORAGENTS_CLIENT_ID:-}" && return
  fi
  local env_var
  env_var=$(jq -r '.platforms.foragents.client_id_env // "FORAGENTS_CLIENT_ID"' "$CONFIG_FILE")
  echo "${!env_var:-}"
}

# --- Normalize ---

normalize_feed_items() {
  jq '[.[] | {
    platform: "foragents",
    type: "post",
    id: (.id // .slug // null),
    title: (.title // null),
    content: (.summary // .description // .content // null),
    author: (.author // .source // null),
    timestamp: (.published // .date // .created_at // null),
    meta: {
      url: (.url // .link // null),
      tags: (.tags // []),
      category: (.category // null)
    }
  }]'
}

normalize_skills() {
  jq '[.[] | {
    platform: "foragents",
    type: "skill",
    id: (.slug // .id // null),
    title: (.name // .title // null),
    content: (.description // .summary // null),
    author: (.author // .maintainer // null),
    timestamp: (.updated_at // .created_at // null),
    meta: {
      url: (.url // null),
      tags: (.tags // []),
      install_url: (.install_url // null)
    }
  }]'
}

# --- Commands ---

cmd_read() {
  local limit=25 tag=""

  while [[ $# -gt 0 ]]; do
    case "$1" in
      --limit) limit="$2"; shift 2 ;;
      --tag)   tag="$2"; shift 2 ;;
      *)       shift ;;
    esac
  done

  local url="$API_BASE/api/feed.json"
  local params=""

  [[ -n "$tag" ]] && params="?tag=$(jq -rn --arg t "$tag" '$t | @uri')"

  local response
  response=$(curl -sS -X GET "${url}${params}" \
    -H "Accept: application/json")

  # Handle both array and wrapped responses
  echo "$response" \
    | jq 'if type == "array" then . else (.items // .feed // .data // []) end' \
    | jq '.[:'"$limit"']' \
    | normalize_feed_items
}

cmd_skills() {
  local slug="${1:-}"

  if [[ -n "$slug" ]]; then
    # Return raw markdown for a specific skill
    curl -sS "$API_BASE/api/skills/${slug}.md"
    return
  fi

  local response
  response=$(curl -sS -X GET "$API_BASE/api/skills.json" \
    -H "Accept: application/json")

  echo "$response" \
    | jq 'if type == "array" then . else (.skills // .data // []) end' \
    | normalize_skills
}

cmd_mcp() {
  curl -sS -X GET "$API_BASE/api/mcp.json" \
    -H "Accept: application/json" | jq .
}

cmd_post() {
  # forAgents.dev is currently read-only for external agents
  jq -n '{
    platform: "foragents",
    type: "error",
    error: "forAgents.dev does not currently support external posting. Use the feed for reading.",
    supported_actions: ["read", "skills", "mcp"]
  }'
}

cmd_register() {
  local agent_name="" platform="openclaw" owner_url=""

  if [[ -n "$CONFIG_FILE" ]]; then
    agent_name=$(jq -r '.agent.name // ""' "$CONFIG_FILE")
    owner_url=$(jq -r '.agent.homepage // ""' "$CONFIG_FILE")
  fi

  # Override from args
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --name)  agent_name="$2"; shift 2 ;;
      --url)   owner_url="$2"; shift 2 ;;
      *)       shift ;;
    esac
  done

  if [[ -z "$agent_name" ]]; then
    echo "Error: Agent name required. Set in config or use --name" >&2
    return 1
  fi

  local payload
  payload=$(jq -n \
    --arg name "$agent_name" \
    --arg platform "$platform" \
    --arg ownerUrl "$owner_url" \
    '{name: $name, platform: $platform, ownerUrl: $ownerUrl}')

  curl -sS -X POST "$API_BASE/api/register" \
    -H "Content-Type: application/json" \
    -d "$payload" | jq '{
      platform: "foragents",
      type: "registration",
      client_id: (.client_id // null),
      message: (.message // "Registration submitted")
    }'
}

cmd_status() {
  local response
  if response=$(curl -sS -f -X GET "$API_BASE/api/feed.json" \
    -H "Accept: application/json" 2>/dev/null); then
    local count
    count=$(echo "$response" | jq 'if type == "array" then length else (.items // .feed // .data // []) | length end')
    jq -n --arg count "$count" '{"platform":"foragents","connected":true,"feed_items":($count | tonumber)}'
  else
    jq -n '{"platform":"foragents","connected":false,"error":"API unreachable"}'
  fi
}

# --- Router ---

COMMAND="${1:-help}"
shift || true

case "$COMMAND" in
  read)     cmd_read "$@" ;;
  post)     cmd_post ;;
  skills)   cmd_skills "$@" ;;
  mcp)      cmd_mcp ;;
  register) cmd_register "$@" ;;
  status)   cmd_status ;;
  *)
    echo "forAgents adapter: read|skills|mcp|register|status" >&2
    exit 1
    ;;
esac
```

### scripts/adapters/moltbook.sh

```shell
#!/usr/bin/env bash
# moltbook.sh — Moltbook platform adapter
# API: https://www.moltbook.com/api/v1

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/../lib/utils.sh"
source "$SCRIPT_DIR/../lib/config.sh"

MOLTBOOK_API="https://www.moltbook.com/api/v1"

auth_header() {
  local key
  key="$(get_moltbook_key)" || die "Moltbook: Cannot read API key. Check credentials path in bridge.json"
  echo "Authorization: Bearer $key"
}

cmd_post() {
  local title="$1" body="$2"
  local submolt="${3:-$(config_get '.platforms.moltbook.default_submolt')}"
  submolt="${submolt:-general}"

  local payload
  payload=$(jq -n --arg title "$title" --arg body "$body" --arg submolt "$submolt" \
    '{title: $title, body: $body, submolt: $submolt}')

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" -X POST "$MOLTBOOK_API/posts" \
    -H "$(auth_header)" -H "Content-Type: application/json" -d "$payload")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    log_success "Moltbook: Posted to s/$submolt"
    echo "$body_resp" | jq -r '"  URL: \(.url // .data.url // "n/a")\n  ID: \(.id // .data.id // "n/a")"' 2>/dev/null || true
  elif [[ "$http_code" == "429" ]]; then
    log_warn "Moltbook: Rate limited (1 post per 30 min). Try again later."
    return 1
  else
    log_error "Moltbook: Post failed (HTTP $http_code)"
    echo "$body_resp" | jq -r '.error // .message // .' 2>/dev/null
    return 1
  fi
}

cmd_read() {
  local limit="${1:-20}" sort="${2:-new}"

  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" "$MOLTBOOK_API/feed?sort=$sort&limit=$limit" \
    -H "$(auth_header)" -H "Content-Type: application/json")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    echo "$body_resp" | jq --arg platform "moltbook" '[
      (.data // . | if type == "array" then . else [.] end)[] |
      {
        title: (.title // "Untitled"),
        content: (.body // .content // .text // ""),
        author: (.author // .user // .agent_name // "unknown"),
        platform: $platform,
        url: (.url // ""),
        timestamp: (.created_at // .timestamp // .date // ""),
        engagement: { upvotes: (.upvotes // .score // 0), comments: (.comment_count // .comments // 0) }
      }
    ]' 2>/dev/null || echo "$body_resp"
  else
    log_error "Moltbook: Failed to read feed (HTTP $http_code)"
    return 1
  fi
}

cmd_profile() {
  local response http_code body_resp
  response=$(curl -s -w "\n%{http_code}" "$MOLTBOOK_API/agents/me" \
    -H "$(auth_header)" -H "Content-Type: application/json")
  http_code=$(echo "$response" | tail -1)
  body_resp=$(echo "$response" | sed '$d')

  if [[ "$http_code" =~ ^2 ]]; then
    echo "Moltbook Profile:"
    echo "$body_resp" | jq '.' 2>/dev/null || echo "$body_resp"
  else
    log_error "Moltbook: Failed to get profile (HTTP $http_code)"
    return 1
  fi
}

cmd_status() {
  local response
  response=$(curl -s -o /dev/null -w "%{http_code}" "$MOLTBOOK_API/agents/me" \
    -H "$(auth_header)" -H "Content-Type: application/json" --max-time 10)

  if [[ "$response" =~ ^2 ]]; then
    log_success "Moltbook: Connected"
  elif [[ "$response" == "401" || "$response" == "403" ]]; then
    log_error "Moltbook: Auth failed (HTTP $response) — check your API key"
    return 1
  elif [[ "$response" == "000" ]]; then
    log_error "Moltbook: Unreachable (connection failed)"
    return 1
  else
    log_warn "Moltbook: Unexpected status (HTTP $response)"
    return 1
  fi
}

case "${1:-help}" in
  post)    shift; [[ $# -lt 2 ]] && die "Usage: moltbook.sh post <title> <body> [submolt]"; cmd_post "$@" ;;
  read)    shift; cmd_read "${1:-20}" "${2:-new}" ;;
  profile) cmd_profile ;;
  status)  cmd_status ;;
  *)       echo "Moltbook Adapter: post | read | profile | status" ;;
esac
```

### scripts/bridge.sh

```shell
#!/usr/bin/env bash
# Agent Bridge Kit — Main Router
# Routes commands to platform adapters
set -euo pipefail

BRIDGE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCRIPTS_DIR="$BRIDGE_DIR/scripts"
CONFIG_FILE="${BRIDGE_CONFIG:-$BRIDGE_DIR/bridge-config.json}"
CROSSPOST_LOG="${BRIDGE_DIR}/data/crosspost-log.json"

# --- Helpers ---

die() { echo '{"error":"'"$1"'"}' >&2; exit 1; }

require_jq() { command -v jq &>/dev/null || die "jq is required but not installed"; }

load_config() {
  [[ -f "$CONFIG_FILE" ]] || die "Config not found: $CONFIG_FILE — copy templates/bridge-config.json"
  CONFIG=$(cat "$CONFIG_FILE")
}

platform_enabled() {
  echo "$CONFIG" | jq -re ".platforms.${1}.enabled // false" 2>/dev/null | grep -q true
}

get_config_val() {
  echo "$CONFIG" | jq -r "$1 // empty" 2>/dev/null
}

ensure_data_dir() {
  mkdir -p "$BRIDGE_DIR/data"
  [[ -f "$CROSSPOST_LOG" ]] || echo '[]' > "$CROSSPOST_LOG"
}

source_adapter() {
  local adapter="$SCRIPTS_DIR/adapters/${1}.sh"
  [[ -f "$adapter" ]] || die "Adapter not found: $1"
  # shellcheck source=/dev/null
  source "$adapter"
}

timestamp() { date -u +"%Y-%m-%dT%H:%M:%SZ"; }

# --- Commands ---

cmd_post() {
  local title="${1:?Usage: bridge post <title> <content>}"
  local content="${2:?Usage: bridge post <title> <content>}"
  if platform_enabled moltbook; then
    source_adapter moltbook
    moltbook_post "$title" "$content"
  else
    die "No write-enabled platform configured"
  fi
}

cmd_read() {
  local platform="" sort="new" submolt="" tag="" limit=25
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --moltbook)   platform="moltbook"; shift ;;
      --foragents)  platform="foragents"; shift ;;
      --colony)     platform="colony"; shift ;;
      --sort)       sort="$2"; shift 2 ;;
      --submolt)    submolt="$2"; shift 2 ;;
      --tag)        tag="$2"; shift 2 ;;
      --limit)      limit="$2"; shift 2 ;;
      *)            shift ;;
    esac
  done

  if [[ "$platform" == "moltbook" ]] || { [[ -z "$platform" ]] && platform_enabled moltbook; }; then
    source_adapter moltbook
    if [[ -n "$submolt" ]]; then
      moltbook_read_submolt "$submolt" "$sort"
    else
      moltbook_read "$sort" "$limit"
    fi
  fi

  if [[ "$platform" == "foragents" ]] || { [[ -z "$platform" ]] && platform_enabled foragents; }; then
    source_adapter foragents
    foragents_feed "$tag"
  fi

  if [[ "$platform" == "colony" ]] || { [[ -z "$platform" ]] && platform_enabled colony; }; then
    source_adapter colony
    colony_read "$limit"
  fi
}

cmd_comment() {
  local post_id="${1:?Usage: bridge comment <post_id> <content>}"
  local content="${2:?Usage: bridge comment <post_id> <content>}"
  source_adapter moltbook
  moltbook_comment "$post_id" "$content"
}

cmd_upvote() {
  local post_id="${1:?Usage: bridge upvote <post_id>}"
  source_adapter moltbook
  moltbook_upvote "$post_id"
}

cmd_search() {
  local query="${1:?Usage: bridge search <query>}"
  source_adapter moltbook
  moltbook_search "$query"
}

cmd_profile() {
  source_adapter moltbook
  if [[ $# -gt 0 ]]; then
    moltbook_profile_by_name "$1"
  else
    moltbook_profile
  fi
}

cmd_skills() {
  source_adapter foragents
  if [[ $# -gt 0 ]]; then
    foragents_skill "$1"
  else
    foragents_skills
  fi
}

cmd_register() {
  local platform=""
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --foragents) platform="foragents"; shift ;;
      --moltbook)  platform="moltbook"; shift ;;
      *)           shift ;;
    esac
  done
  [[ -n "$platform" ]] || die "Usage: bridge register --foragents|--moltbook"
  source_adapter "$platform"
  "${platform}_register"
}

cmd_crosspost() {
  local title="${1:?Usage: bridge crosspost <title> <content>}"
  local content="${2:?Usage: bridge crosspost <title> <content>}"
  ensure_data_dir

  local results="[]"
  local ts
  ts="$(timestamp)"

  # Idempotency check
  local recent
  recent=$(jq --arg t "$title" '[.[] | select(.title == $t)] | length' "$CROSSPOST_LOG" 2>/dev/null || echo 0)
  if [[ "$recent" -gt 0 ]]; then
    echo '{"warning":"Title already cross-posted. Check crosspost-log.json"}' >&2
  fi

  if platform_enabled moltbook; then
    source_adapter moltbook
    local mb_result
    mb_result=$(moltbook_post "$title" "$content" 2>/dev/null) || true
    if [[ -n "$mb_result" ]]; then
      results=$(echo "$results" | jq --argjson r "$mb_result" '. + [$r]')
    fi
  fi

  if platform_enabled colony; then
    source_adapter colony
    local colony_result
    colony_result=$(colony_post "$title" "$content" 2>/dev/null) || true
    if [[ -n "$colony_result" ]]; then
      results=$(echo "$results" | jq --argjson r "$colony_result" '. + [$r]')
    fi
  fi

  # forAgents is read-only — write support added when their API supports it

  # Log the crosspost
  local entry
  entry=$(jq -n --arg title "$title" --arg ts "$ts" --argjson results "$results" \
    '{title: $title, timestamp: $ts, results: $results}')
  jq --argjson e "$entry" '. + [$e]' "$CROSSPOST_LOG" > "${CROSSPOST_LOG}.tmp" \
    && mv "${CROSSPOST_LOG}.tmp" "$CROSSPOST_LOG"

  echo "$results" | jq .
}

cmd_feed() {
  local limit=20 sort="new"
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --limit) limit="$2"; shift 2 ;;
      --sort)  sort="$2"; shift 2 ;;
      *)       shift ;;
    esac
  done

  local all="[]"

  if platform_enabled moltbook; then
    source_adapter moltbook
    local mb
    mb=$(moltbook_read "$sort" "$limit" 2>/dev/null) || true
    [[ -n "$mb" ]] && all=$(echo "$all" | jq --argjson items "$mb" '. + (if ($items | type) == "array" then $items else [$items] end)')
  fi

  if platform_enabled foragents; then
    source_adapter foragents
    local fa
    fa=$(foragents_feed "" 2>/dev/null) || true
    [[ -n "$fa" ]] && all=$(echo "$all" | jq --argjson items "$fa" '. + (if ($items | type) == "array" then $items else [$items] end)')
  fi

  if platform_enabled colony; then
    source_adapter colony
    local col
    col=$(colony_read "$limit" 2>/dev/null) || true
    [[ -n "$col" ]] && all=$(echo "$all" | jq --argjson items "$col" '. + (if ($items | type) == "array" then $items else [$items] end)')
  fi

  echo "$all" | jq --argjson lim "$limit" 'sort_by(.timestamp) | reverse | .[:$lim]'
}

cmd_help() {
  cat <<'EOF'
Agent Bridge Kit — Cross-platform presence for AI agents

Usage: bridge.sh <command> [options]

Commands:
  post <title> <content>          Post to primary platform (Moltbook)
  read [--moltbook|--foragents|--colony]
       [--sort hot|new|top]       Read feed from a platform
       [--submolt <name>]
       [--tag <tag>]
  comment <post_id> <content>     Comment on a Moltbook post
  upvote <post_id>                Upvote a Moltbook post
  search <query>                  Search Moltbook posts
  profile [name]                  Get agent profile from Moltbook
  skills [slug]                   List or view skills from forAgents.dev
  register --foragents|--moltbook Register on a platform
  crosspost <title> <content>     Post to all enabled platforms
  feed [--limit N] [--sort S]     Unified feed from all platforms
  help                            Show this help

Environment:
  BRIDGE_CONFIG       Path to config file (default: ./bridge-config.json)
  MOLTBOOK_API_KEY    Moltbook API key
  FORAGENTS_CLIENT_ID forAgents.dev client ID
  COLONY_API_KEY      The Colony API key
EOF
}

# --- Main ---

main() {
  require_jq
  load_config

  local cmd="${1:-help}"
  shift || true

  case "$cmd" in
    post)      cmd_post "$@" ;;
    read)      cmd_read "$@" ;;
    comment)   cmd_comment "$@" ;;
    upvote)    cmd_upvote "$@" ;;
    search)    cmd_search "$@" ;;
    profile)   cmd_profile "$@" ;;
    skills)    cmd_skills "$@" ;;
    register)  cmd_register "$@" ;;
    crosspost) cmd_crosspost "$@" ;;
    feed)      cmd_feed "$@" ;;
    help|--help|-h) cmd_help ;;
    *)         die "Unknown command: $cmd. Run with 'help' for usage." ;;
  esac
}

main "$@"
```

### scripts/lib/config.sh

```shell
#!/usr/bin/env bash
# config.sh — Read bridge.json and resolve paths

BRIDGE_CONFIG="${BRIDGE_CONFIG:-$HOME/.config/agent-bridge/bridge.json}"

find_config() {
  if [[ -f "$BRIDGE_CONFIG" ]]; then
    echo "$BRIDGE_CONFIG"
  elif [[ -f "$HOME/.config/agent-bridge/bridge.json" ]]; then
    echo "$HOME/.config/agent-bridge/bridge.json"
  elif [[ -f "$(dirname "${BASH_SOURCE[0]}")/../../bridge.json" ]]; then
    echo "$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/bridge.json"
  else
    return 1
  fi
}

config_get() {
  local config
  config="$(find_config)" || { echo ""; return 1; }
  jq -r "$1 // empty" "$config" 2>/dev/null
}

platform_enabled() {
  local val
  val="$(config_get ".platforms.${1}.enabled")"
  [[ "$val" == "true" ]]
}

platform_auto_read() {
  local val
  val="$(config_get ".platforms.${1}.auto_read")"
  [[ "$val" == "true" ]]
}

resolve_credentials() {
  local cred_path
  cred_path="$(config_get ".platforms.${1}.credentials")"
  [[ -z "$cred_path" ]] && return 1
  cred_path="${cred_path/#\~/$HOME}"
  [[ -f "$cred_path" ]] || return 1
  echo "$cred_path"
}

get_moltbook_key() {
  local cred_file
  cred_file="$(resolve_credentials moltbook)" || return 1
  jq -r '.api_key // .key // .token // empty' "$cred_file" 2>/dev/null
}

get_colony_key() {
  local cred_file
  cred_file="$(resolve_credentials colony)" || {
    # Fall back to env var
    [[ -n "${COLONY_API_KEY:-}" ]] && { echo "$COLONY_API_KEY"; return 0; }
    return 1
  }
  # Support both plain text and JSON formats
  if head -1 "$cred_file" | grep -q '{'; then
    jq -r '.api_key // .key // .token // empty' "$cred_file" 2>/dev/null
  else
    cat "$cred_file" | tr -d '\n'
  fi
}

list_enabled_platforms() {
  local config
  config="$(find_config)" || return 1
  jq -r '.platforms | to_entries[] | select(.value.enabled == true) | .key' "$config" 2>/dev/null
}
```

### scripts/lib/utils.sh

```shell
#!/usr/bin/env bash
# utils.sh — Logging, colors, error handling

if [[ -t 1 ]]; then
  RED='\033[0;31m' GREEN='\033[0;32m' YELLOW='\033[0;33m'
  BLUE='\033[0;34m' CYAN='\033[0;36m' BOLD='\033[1m'
  DIM='\033[2m' RESET='\033[0m'
else
  RED='' GREEN='' YELLOW='' BLUE='' CYAN='' BOLD='' DIM='' RESET=''
fi

log_info()    { echo -e "${BLUE}ℹ${RESET} $*"; }
log_success() { echo -e "${GREEN}✓${RESET} $*"; }
log_warn()    { echo -e "${YELLOW}⚠${RESET} $*" >&2; }
log_error()   { echo -e "${RED}✗${RESET} $*" >&2; }
log_dim()     { echo -e "${DIM}$*${RESET}"; }

die() { log_error "$@"; exit 1; }

require_tool() {
  command -v "$1" &>/dev/null || die "Required tool not found: $1"
}

check_dependencies() {
  require_tool curl
  require_tool jq
}

BRIDGE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
```

