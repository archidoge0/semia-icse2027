---
name: perplexity
description: "Deep search via Perplexity API. Three modes: search (quick facts), reason (complex analysis), research (in-depth reports). Returns AI-grounded answers with citations."
homepage: https://docs.perplexity.ai
metadata: {"clawdbot":{"emoji":"🔮","requires":{"bins":["curl","jq"]},"primaryEnv":"PERPLEXITY_API_KEY"}}
---

# Perplexity Deep Search

AI-powered web search with three modes for different depth levels.

## Quick Start

```bash
# Quick search (sonar) - facts, summaries, current events
{baseDir}/scripts/search.sh "latest AI news"

# Reasoning (sonar-reasoning-pro) - complex analysis, multi-step
{baseDir}/scripts/search.sh --mode reason "compare React vs Vue for enterprise apps"

# Deep Research (sonar-deep-research) - full reports, exhaustive analysis
{baseDir}/scripts/search.sh --mode research "market analysis of AI in healthcare 2025"
```

## Modes

| Mode | Model | Best For | Cost |
|------|-------|----------|------|
| `search` (default) | `sonar-pro` | Quick facts, summaries, current events | Low |
| `reason` | `sonar-reasoning-pro` | Complex analysis, comparisons, problem-solving | Medium |
| `research` | `sonar-deep-research` | In-depth reports, market analysis, literature reviews | High |

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--mode` | `search`, `reason`, `research` | `search` |
| `--recency` | `hour`, `day`, `week`, `month` | — |
| `--domains` | Comma-separated domain filter | — |
| `--lang` | Language code (`pt`, `en`, `es`, etc.) | — |
| `--json` | Raw JSON output | off |

## Examples

```bash
# Search with recency filter
{baseDir}/scripts/search.sh --recency week "OpenAI latest announcements"

# Search restricted to specific domains
{baseDir}/scripts/search.sh --domains "arxiv.org,nature.com" "transformer architecture advances"

# Search in Portuguese
{baseDir}/scripts/search.sh --lang pt "inteligência artificial no Brasil"

# Deep research with JSON output
{baseDir}/scripts/search.sh --mode research --json "enterprise AI adoption trends"
```

## API Key

Set `PERPLEXITY_API_KEY` env var, or store it in a file:
```bash
mkdir -p ~/.config/perplexity
echo "your_key_here" > ~/.config/perplexity/api_key
chmod 600 ~/.config/perplexity/api_key
```

The script checks the env var first, then falls back to the file.

## Pricing Reference

- **Search (sonar-pro):** ~$0.01/query
- **Reasoning (sonar-reasoning-pro):** ~$0.02/query
- **Deep Research (sonar-deep-research):** ~$0.40/query (uses many searches + reasoning)

Use `search` for everyday queries. Reserve `research` for when you truly need exhaustive analysis.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ericsantos",
  "slug": "perplexity-deep-search",
  "displayName": "Perplexity Deep Search",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771453158466,
    "commit": "https://github.com/openclaw/skills/commit/978a65b276cc55aaedb8a4e12a396e519b5f1199"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769558682192,
      "commit": "https://github.com/clawdbot/skills/commit/01754ae85ff51be072b0d9030b495b64a5ef09fa"
    }
  ]
}
```

### scripts/search.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Perplexity Deep Search
# Usage: search.sh [options] "query"

MODE="search"
RECENCY=""
DOMAINS=""
LANG=""
JSON_OUTPUT=false
QUERY=""

usage() {
  echo "Usage: $(basename "$0") [options] \"query\""
  echo ""
  echo "Modes:"
  echo "  --mode search    Quick facts via sonar-pro (default)"
  echo "  --mode reason    Complex analysis via sonar-reasoning-pro"
  echo "  --mode research  Deep reports via sonar-deep-research"
  echo ""
  echo "Options:"
  echo "  --recency hour|day|week|month   Filter by recency"
  echo "  --domains site1.com,site2.com   Restrict to domains"
  echo "  --lang pt|en|es|...             Response language"
  echo "  --json                          Raw JSON output"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --mode) MODE="$2"; shift 2 ;;
    --recency) RECENCY="$2"; shift 2 ;;
    --domains) DOMAINS="$2"; shift 2 ;;
    --lang) LANG="$2"; shift 2 ;;
    --json) JSON_OUTPUT=true; shift ;;
    --help|-h) usage ;;
    -*) echo "Unknown option: $1"; usage ;;
    *) QUERY="$1"; shift ;;
  esac
done

if [[ -z "$QUERY" ]]; then
  echo "Error: No query provided" >&2
  usage
fi

if [[ -z "${PERPLEXITY_API_KEY:-}" ]]; then
  KEY_FILE="${HOME}/.config/perplexity/api_key"
  if [[ -f "$KEY_FILE" ]]; then
    PERPLEXITY_API_KEY=$(cat "$KEY_FILE")
    export PERPLEXITY_API_KEY
  else
    echo "Error: PERPLEXITY_API_KEY not set and no key file found at $KEY_FILE" >&2
    exit 1
  fi
fi

# Map mode to model
case "$MODE" in
  search)   MODEL="sonar-pro" ;;
  reason)   MODEL="sonar-reasoning-pro" ;;
  research) MODEL="sonar-deep-research" ;;
  *) echo "Error: Invalid mode '$MODE'. Use: search, reason, research" >&2; exit 1 ;;
esac

# Build user content with optional language instruction
USER_CONTENT="$QUERY"
if [[ -n "$LANG" ]]; then
  USER_CONTENT="[Respond in language: $LANG] $QUERY"
fi

# Build JSON payload
PAYLOAD=$(jq -n \
  --arg model "$MODEL" \
  --arg content "$USER_CONTENT" \
  '{
    model: $model,
    messages: [
      { role: "user", content: $content }
    ]
  }')

# Add optional parameters
if [[ -n "$RECENCY" ]]; then
  PAYLOAD=$(echo "$PAYLOAD" | jq --arg r "$RECENCY" '. + { search_recency_filter: $r }')
fi

if [[ -n "$DOMAINS" ]]; then
  # Convert comma-separated to JSON array
  DOMAIN_ARRAY=$(echo "$DOMAINS" | jq -R 'split(",")')
  PAYLOAD=$(echo "$PAYLOAD" | jq --argjson d "$DOMAIN_ARRAY" '. + { search_domain_filter: $d }')
fi

# Make API call
RESPONSE=$(curl -sS "https://api.perplexity.ai/chat/completions" \
  -H "Authorization: Bearer $PERPLEXITY_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" 2>&1)

# Check for errors
if echo "$RESPONSE" | jq -e '.error' >/dev/null 2>&1; then
  ERROR_MSG=$(echo "$RESPONSE" | jq -r '.error.message // .error // "Unknown error"')
  echo "Error: $ERROR_MSG" >&2
  exit 1
fi

# Output
if [[ "$JSON_OUTPUT" == true ]]; then
  echo "$RESPONSE" | jq .
  exit 0
fi

# Extract content
CONTENT=$(echo "$RESPONSE" | jq -r '.choices[0].message.content // empty')
if [[ -z "$CONTENT" ]]; then
  echo "Error: No content in response" >&2
  echo "$RESPONSE" | jq . >&2
  exit 1
fi

echo "$CONTENT"

# Extract citations if present
CITATIONS=$(echo "$RESPONSE" | jq -r '.citations[]? // empty' 2>/dev/null)
if [[ -n "$CITATIONS" ]]; then
  echo ""
  echo "---"
  echo "Sources:"
  echo "$CITATIONS" | while IFS= read -r url; do
    echo "  - $url"
  done
fi
```

