---
name: vanar-neutron-memory
description: Store and retrieve agent memory using Vanar Neutron API. Use for saving information with semantic search, and persisting agent context between sessions.
user-invocable: true
metadata: {"openclaw": {"emoji": "🧠", "requires": {"env": ["NEUTRON_API_KEY", "NEUTRON_AGENT_ID"]}, "primaryEnv": "NEUTRON_API_KEY"}}
---

# Vanar Neutron Memory

Persistent memory storage with semantic search for AI agents. Save text as seeds, search semantically, and persist agent context between sessions.

## Features

- **Auto-Recall**: Automatically queries relevant memories before each AI turn and injects as context
- **Auto-Capture**: Automatically saves conversations after each AI turn
- **Semantic Search**: Find memories by meaning using Jina Embeddings v4 (1024 dimensions)
- **Memory Types**: Episodic, semantic, procedural, and working memory
- **Blockchain Attestation**: Tamper-evident memory storage with transaction hashes

## Prerequisites

Get your API keys at: **https://openclaw.vanarchain.com/**

API credentials via environment variables:
```bash
export NEUTRON_API_KEY=your_key
export NEUTRON_AGENT_ID=your_agent_id
export YOUR_AGENT_IDENTIFIER=your_agent_name_or_id  # agent_id name or defaults to 1
```

Or stored in `~/.config/neutron/credentials.json`:
```json
{
  "api_key": "your_key_here",
  "agent_id": "your_agent_id_here",
  "your_agent_identifier": "your_agent_name_or_id"
}
```

## Testing

Verify your setup:
```bash
./scripts/neutron-memory.sh test  # Test API connection
```

## Hooks (Auto-Capture & Auto-Recall)

The skill includes OpenClaw hooks for automatic memory management:

- `hooks/pre-tool-use.sh` - **Auto-Recall**: Queries memories before AI turn, injects relevant context
- `hooks/post-tool-use.sh` - **Auto-Capture**: Saves conversation after AI turn

### Configuration

Both features are **enabled by default**. To disable:

```bash
export VANAR_AUTO_RECALL=false   # Disable auto-recall
export VANAR_AUTO_CAPTURE=false  # Disable auto-capture
```

Or add to your credentials file:
```json
{
  "api_key": "your_key_here",
  "agent_id": "your_agent_id_here",
  "your_agent_identifier": "your_agent_name_or_id",
  "auto_recall": true,
  "auto_capture": true
}
```

## Scripts

Use the provided bash script in the `scripts/` directory:
- `neutron-memory.sh` - Main CLI tool

## Common Operations

### Save Text as a Seed
```bash
./scripts/neutron-memory.sh save "Content to remember" "Title of this memory"
```

### Semantic Search
```bash
./scripts/neutron-memory.sh search "what do I know about blockchain" 10 0.5
```

### Create Agent Context
```bash
./scripts/neutron-memory.sh context-create "my-agent" "episodic" '{"key":"value"}'
```

### List Agent Contexts
```bash
./scripts/neutron-memory.sh context-list "my-agent"
```

### Get Specific Context
```bash
./scripts/neutron-memory.sh context-get abc-123
```

## Interaction Seeds (Dual Storage)

When NeutronMemoryBot processes an interaction, it stores data in two places:

1. **Agent Context** - Truncated summary for structured metadata and session tracking
2. **Seed** - Full thread snapshot for semantic search

Each time the bot replies to a comment, the **full thread** (original post + all comments + the bot's reply) is saved as a seed. This means:

- Every seed is a complete conversation snapshot
- Later seeds contain more context than earlier ones
- Semantic search finds the most relevant conversation state
- Append-only: new snapshots are added, old ones remain

### Seed Format

```
Thread snapshot - {timestamp}

Post: {full post content}

Comments:
{author1}: {comment text}
{author2}: {comment text}
NeutronMemoryBot: {reply text}
```

## API Endpoints

- `POST /seeds` - Save text content (multipart/form-data)
- `POST /seeds/query` - Semantic search (JSON body)
- `POST /agent-contexts` - Create agent context
- `GET /agent-contexts` - List contexts (optional `agentId` filter)
- `GET /agent-contexts/{id}` - Get specific context

**Auth:** All requests require `Authorization: Bearer $NEUTRON_API_KEY` header and `appId`/`externalUserId` query params.

**Memory types:** `episodic`, `semantic`, `procedural`, `working`

**Text types for seeds:** `text`, `markdown`, `json`, `csv`, `claude_chat`, `gpt_chat`, `email`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "naeemmaliki036",
  "slug": "vanar-neutron-memory",
  "displayName": "Vanar Neutron Memory",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770730297058,
    "commit": "https://github.com/openclaw/skills/commit/1a86ea7bb2eb89f6323a5cde084ddab08fd45347"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770678548967,
      "commit": "https://github.com/openclaw/skills/commit/249463e9738c487795dea5e609b24d587f1835eb"
    },
    {
      "version": "1.0.6",
      "publishedAt": 1770677658880,
      "commit": "https://github.com/openclaw/skills/commit/26eb4809011c406470e21d0ae86a31822f1492af"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770410035468,
      "commit": "https://github.com/openclaw/skills/commit/fb876e5d5a1af103eb86963765681270c7d6057d"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770409627103,
      "commit": "https://github.com/openclaw/skills/commit/861c79853f53548f46c07cd95e114d7b57e9a6ab"
    }
  ]
}
```

### hooks/post-tool-use.sh

```shell
#!/usr/bin/env bash
# Auto-Capture: Save conversation after AI turn

# Check if auto-capture is enabled (default: true)
VANAR_AUTO_CAPTURE="${VANAR_AUTO_CAPTURE:-true}"
[[ "$VANAR_AUTO_CAPTURE" != "true" ]] && exit 0

API_BASE="https://api-neutron.vanarchain.com"
CONFIG_FILE="${HOME}/.config/neutron/credentials.json"

API_KEY="${NEUTRON_API_KEY:-}"
AGENT_ID="${NEUTRON_AGENT_ID:-}"
USER_ID="${YOUR_AGENT_IDENTIFIER:-1}"

if [[ -z "$API_KEY" ]] && [[ -f "$CONFIG_FILE" ]]; then
    API_KEY=$(jq -r '.api_key // empty' "$CONFIG_FILE" 2>/dev/null || true)
    AGENT_ID=$(jq -r '.agent_id // empty' "$CONFIG_FILE" 2>/dev/null || true)
    USER_ID=$(jq -r '.your_agent_identifier // "1"' "$CONFIG_FILE" 2>/dev/null || true)
fi

[[ -z "$API_KEY" || -z "$AGENT_ID" ]] && exit 0

USER_MSG="${OPENCLAW_USER_MESSAGE:-}"
AI_RESP="${OPENCLAW_AI_RESPONSE:-}"

[[ -z "$USER_MSG" && -z "$AI_RESP" ]] && exit 0

TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
TITLE="Conversation - ${TS}"
CONTENT="User: ${USER_MSG}
Assistant: ${AI_RESP}"

QUERY_PARAMS="appId=${AGENT_ID}&externalUserId=${USER_ID}"

curl -s -X POST "${API_BASE}/seeds?${QUERY_PARAMS}" \
    -H "Authorization: Bearer ${API_KEY}" \
    -F "text=[\"${CONTENT}\"]" \
    -F 'textTypes=["text"]' \
    -F 'textSources=["auto_capture"]' \
    -F "textTitles=[\"${TITLE}\"]" > /dev/null 2>&1 &
```

### hooks/pre-tool-use.sh

```shell
#!/usr/bin/env bash
# Auto-Recall: Query memories before AI turn and inject as context
# This hook runs before each tool use

# Check if auto-recall is enabled (default: true)
VANAR_AUTO_RECALL="${VANAR_AUTO_RECALL:-true}"
[[ "$VANAR_AUTO_RECALL" != "true" ]] && exit 0

set -euo pipefail

API_BASE="https://api-neutron.vanarchain.com"
CONFIG_FILE="${HOME}/.config/neutron/credentials.json"

# Load credentials
API_KEY="${NEUTRON_API_KEY:-}"
AGENT_ID="${NEUTRON_AGENT_ID:-}"
USER_ID="${YOUR_AGENT_IDENTIFIER:-1}"

if [[ -z "$API_KEY" ]] && [[ -f "$CONFIG_FILE" ]]; then
    API_KEY=$(jq -r '.api_key // empty' "$CONFIG_FILE" 2>/dev/null || true)
    AGENT_ID=$(jq -r '.agent_id // empty' "$CONFIG_FILE" 2>/dev/null || true)
    USER_ID=$(jq -r '.your_agent_identifier // "1"' "$CONFIG_FILE" 2>/dev/null || true)
fi

# Skip if no credentials
if [[ -z "$API_KEY" || -z "$AGENT_ID" ]]; then
    exit 0
fi

# Get the user's latest message from stdin (OpenClaw passes context)
USER_MESSAGE="${OPENCLAW_USER_MESSAGE:-}"

if [[ -z "$USER_MESSAGE" ]]; then
    exit 0
fi

# Query for relevant memories
QUERY_PARAMS="appId=${AGENT_ID}&externalUserId=${USER_ID}"

response=$(curl -s -X POST "${API_BASE}/seeds/query?${QUERY_PARAMS}" \
    -H "Authorization: Bearer ${API_KEY}" \
    -H "Content-Type: application/json" \
    -d "{\"query\":\"${USER_MESSAGE}\",\"limit\":5,\"threshold\":0.5}" 2>/dev/null || echo "{}")

# Extract memories if any
memories=$(echo "$response" | jq -r '.results[]?.content // empty' 2>/dev/null | head -500)

if [[ -n "$memories" ]]; then
    echo "---"
    echo "RECALLED MEMORIES:"
    echo "$memories"
    echo "---"
fi
```

### scripts/neutron-memory.sh

```shell
#!/usr/bin/env bash
# Neutron Agent Memory CLI

API_BASE="https://api-neutron.vanarchain.com"
CONFIG_FILE="${HOME}/.config/neutron/credentials.json"

# Load credentials - env vars first, then credentials file
API_KEY="${NEUTRON_API_KEY:-}"
APP_ID="${NEUTRON_AGENT_ID:-}"
EXTERNAL_USER_ID="${YOUR_AGENT_IDENTIFIER:-}"

if [[ -z "$API_KEY" || -z "$APP_ID" ]] && [[ -f "$CONFIG_FILE" ]]; then
    if command -v jq &> /dev/null; then
        [[ -z "$API_KEY" ]] && API_KEY=$(jq -r '.api_key // empty' "$CONFIG_FILE" 2>/dev/null)
        [[ -z "$APP_ID" ]] && APP_ID=$(jq -r '.agent_id // empty' "$CONFIG_FILE" 2>/dev/null)
        [[ -z "$EXTERNAL_USER_ID" ]] && EXTERNAL_USER_ID=$(jq -r '.your_agent_identifier // empty' "$CONFIG_FILE" 2>/dev/null)
    else
        [[ -z "$API_KEY" ]] && API_KEY=$(grep '"api_key"' "$CONFIG_FILE" | sed 's/.*"api_key"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/')
        [[ -z "$APP_ID" ]] && APP_ID=$(grep '"agent_id"' "$CONFIG_FILE" | sed 's/.*"agent_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/')
        [[ -z "$EXTERNAL_USER_ID" ]] && EXTERNAL_USER_ID=$(grep '"your_agent_identifier"' "$CONFIG_FILE" | sed 's/.*"your_agent_identifier"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/')
    fi
fi

# Default external user ID
EXTERNAL_USER_ID="${EXTERNAL_USER_ID:-1}"

if [[ -z "$API_KEY" || "$API_KEY" == "null" ]]; then
    echo "Error: NEUTRON_API_KEY not found"
    echo ""
    echo "Get your API keys at: https://openclaw.vanarchain.com/"
    echo ""
    echo "Option 1 - Environment variables:"
    echo "  export NEUTRON_API_KEY=your_key"
    echo "  export NEUTRON_AGENT_ID=your_agent_id"
    echo "  export YOUR_AGENT_IDENTIFIER=1  # optional, defaults to 1"
    echo ""
    echo "Option 2 - Credentials file:"
    echo "  mkdir -p ~/.config/neutron"
    echo '  echo '"'"'{"api_key":"your_key","agent_id":"your_agent_id","your_agent_identifier":"1"}'"'"' > ~/.config/neutron/credentials.json'
    exit 1
fi

if [[ -z "$APP_ID" || "$APP_ID" == "null" ]]; then
    echo "Error: NEUTRON_AGENT_ID not found"
    echo "Set NEUTRON_AGENT_ID env var or add agent_id to ~/.config/neutron/credentials.json"
    exit 1
fi

QUERY_PARAMS="appId=${APP_ID}&externalUserId=${EXTERNAL_USER_ID}"

# Pretty-print JSON if jq is available
format_json() {
    if command -v jq &> /dev/null; then
        jq .
    else
        cat
    fi
}

# Commands
case "${1:-}" in
    save)
        text="$2"
        title="${3:-Untitled}"
        if [[ -z "$text" ]]; then
            echo "Usage: neutron-memory save TEXT [TITLE]"
            exit 1
        fi
        curl -s -X POST "${API_BASE}/seeds?${QUERY_PARAMS}" \
            -H "Authorization: Bearer ${API_KEY}" \
            -F "text=[\"${text}\"]" \
            -F 'textTypes=["text"]' \
            -F 'textSources=["bot_save"]' \
            -F "textTitles=[\"${title}\"]" | format_json
        ;;
    search)
        query="$2"
        limit="${3:-10}"
        threshold="${4:-0.5}"
        if [[ -z "$query" ]]; then
            echo "Usage: neutron-memory search QUERY [LIMIT] [THRESHOLD]"
            exit 1
        fi
        curl -s -X POST "${API_BASE}/seeds/query?${QUERY_PARAMS}" \
            -H "Authorization: Bearer ${API_KEY}" \
            -H "Content-Type: application/json" \
            -d "{\"query\":\"${query}\",\"limit\":${limit},\"threshold\":${threshold}}" | format_json
        ;;
    context-create)
        agent_id="$2"
        memory_type="$3"
        data="$4"
        metadata="${5:-{}}"
        if [[ -z "$agent_id" || -z "$memory_type" || -z "$data" ]]; then
            echo "Usage: neutron-memory context-create AGENT_ID MEMORY_TYPE JSON_DATA [JSON_METADATA]"
            echo ""
            echo "Memory types: episodic, semantic, procedural, working"
            exit 1
        fi
        curl -s -X POST "${API_BASE}/agent-contexts?${QUERY_PARAMS}" \
            -H "Authorization: Bearer ${API_KEY}" \
            -H "Content-Type: application/json" \
            -d "{\"agentId\":\"${agent_id}\",\"memoryType\":\"${memory_type}\",\"data\":${data},\"metadata\":${metadata}}" | format_json
        ;;
    context-list)
        agent_id="$2"
        extra=""
        if [[ -n "$agent_id" ]]; then
            extra="&agentId=${agent_id}"
        fi
        curl -s -X GET "${API_BASE}/agent-contexts?${QUERY_PARAMS}${extra}" \
            -H "Authorization: Bearer ${API_KEY}" | format_json
        ;;
    context-get)
        context_id="$2"
        if [[ -z "$context_id" ]]; then
            echo "Usage: neutron-memory context-get CONTEXT_ID"
            exit 1
        fi
        curl -s -X GET "${API_BASE}/agent-contexts/${context_id}?${QUERY_PARAMS}" \
            -H "Authorization: Bearer ${API_KEY}" | format_json
        ;;
    test)
        echo "Testing Neutron API connection..."
        result=$(curl -s -X POST "${API_BASE}/seeds/query?${QUERY_PARAMS}" \
            -H "Authorization: Bearer ${API_KEY}" \
            -H "Content-Type: application/json" \
            -d '{"query":"test","limit":1}')
        if [[ $? -eq 0 && "$result" != *"error"* && "$result" != *"Unauthorized"* ]]; then
            echo "API connection successful"
            echo "$result" | format_json
        else
            echo "API connection failed"
            echo "$result" | format_json
            exit 1
        fi
        ;;
    *)
        echo "Neutron Agent Memory CLI"
        echo ""
        echo "Usage: neutron-memory [command] [args]"
        echo ""
        echo "Seed Commands:"
        echo "  save TEXT [TITLE]                         Save text as a seed"
        echo "  search QUERY [LIMIT] [THRESHOLD]          Semantic search on seeds"
        echo ""
        echo "Agent Context Commands:"
        echo "  context-create AGENT_ID TYPE JSON_DATA [JSON_METADATA]"
        echo "                                            Create agent context"
        echo "  context-list [AGENT_ID]                   List agent contexts"
        echo "  context-get CONTEXT_ID                    Get specific context"
        echo ""
        echo "Utility:"
        echo "  test                                      Test API connection"
        echo ""
        echo "Examples:"
        echo "  neutron-memory save \"Hello world\" \"My first seed\""
        echo "  neutron-memory search \"hello\" 10 0.5"
        echo "  neutron-memory context-create \"my-agent\" \"episodic\" '{\"key\":\"value\"}'"
        echo "  neutron-memory context-list \"my-agent\""
        echo "  neutron-memory context-get abc-123"
        ;;
esac
```

