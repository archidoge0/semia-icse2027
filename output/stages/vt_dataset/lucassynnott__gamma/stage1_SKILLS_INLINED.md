---
name: gamma
description: Generate AI-powered presentations, documents, and social posts using Gamma.app API. Use when user asks to create a presentation, pitch deck, slide deck, document, or social media carousel. Triggers on requests like "create a presentation about X", "make a pitch deck", "generate slides", or "create a Gamma about X".
metadata: {"clawdbot":{"requires":{"env":["GAMMA_API_KEY"]}}}
---

# Gamma.app API

Generate beautiful presentations, documents, and social posts with AI.

## Setup

```bash
export GAMMA_API_KEY="sk-gamma-xxxxx"
```

## Quick Commands

```bash
# Generate a presentation
{baseDir}/scripts/gamma.sh generate "Your content or topic here"

# Generate with options
{baseDir}/scripts/gamma.sh generate "Content" --format presentation --cards 12

# Check generation status
{baseDir}/scripts/gamma.sh status <generationId>

# List recent generations (if supported)
{baseDir}/scripts/gamma.sh list
```

## Script Usage

### Generate

```bash
{baseDir}/scripts/gamma.sh generate "<content>" [options]

Options:
  --format       presentation|document|social (default: presentation)
  --cards        Number of cards/slides (default: 10)
  --instructions Additional instructions for styling/tone
  --amount       concise|detailed (default: detailed)
  --tone         e.g., "professional", "casual", "technical"
  --audience     e.g., "investors", "developers", "general"
  --image-source aiGenerated|web|none (default: aiGenerated)
  --image-style  illustration|photo|mixed (default: illustration)
  --wait         Wait for completion and return URL
```

### Examples

```bash
# Simple presentation
{baseDir}/scripts/gamma.sh generate "The future of AI automation" --wait

# Pitch deck with specific styling
{baseDir}/scripts/gamma.sh generate "$(cat pitch.md)" \
  --format presentation \
  --cards 15 \
  --instructions "Make it a professional pitch deck for investors" \
  --tone "professional" \
  --audience "investors" \
  --wait

# Social carousel
{baseDir}/scripts/gamma.sh generate "5 tips for productivity" \
  --format social \
  --cards 5 \
  --wait

# Document/report
{baseDir}/scripts/gamma.sh generate "Q4 2025 Performance Report" \
  --format document \
  --amount detailed \
  --wait
```

## API Reference

### Endpoint
```
POST https://public-api.gamma.app/v1.0/generations
```

### Headers
```
X-API-KEY: <your-api-key>
Content-Type: application/json
```

### Request Body

```json
{
  "inputText": "Your content (1-750,000 chars)",
  "textMode": "generate",
  "format": "presentation|document|social",
  "numCards": 10,
  "additionalInstructions": "Styling instructions",
  "textOptions": {
    "amount": "concise|detailed",
    "tone": "professional",
    "audience": "target audience"
  },
  "imageOptions": {
    "source": "aiGenerated|web|none",
    "model": "flux-kontext-pro",
    "style": "illustration|photo"
  },
  "cardOptions": {
    "dimensions": "fluid|16x9|4x3|1x1|4x5|9x16"
  }
}
```

### Response

Initial response:
```json
{"generationId": "abc123"}
```

Poll for status:
```
GET https://public-api.gamma.app/v1.0/generations/<generationId>
```

Completed response:
```json
{
  "generationId": "abc123",
  "status": "completed",
  "gammaUrl": "https://gamma.app/docs/xxxxx",
  "credits": {"deducted": 150, "remaining": 7500}
}
```

## Format Options

| Format | Dimensions | Use Case |
|--------|------------|----------|
| presentation | fluid, 16x9, 4x3 | Pitch decks, slide shows |
| document | fluid, pageless, letter, a4 | Reports, docs |
| social | 1x1, 4x5, 9x16 | Instagram, LinkedIn carousels |

## Notes

- Generation typically takes 1-3 minutes
- Credits are deducted per generation (~150-300 per deck)
- Input text can be markdown formatted
- Use `--wait` flag to block until completion and get URL directly

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lucassynnott",
  "slug": "gamma",
  "displayName": "Gamma",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768342556200,
    "commit": "https://github.com/openclaw/skills/commit/07f41e9e8f8835dbed0def156575bd355127755a"
  },
  "history": []
}
```

### scripts/gamma.sh

```shell
#!/usr/bin/env bash
# Gamma.app API CLI
# Generate presentations, documents, and social posts

set -euo pipefail

API_BASE="https://public-api.gamma.app/v1.0"

# Check for API key
if [[ -z "${GAMMA_API_KEY:-}" ]]; then
    echo "Error: GAMMA_API_KEY environment variable not set" >&2
    exit 1
fi

usage() {
    cat << 'EOF'
Usage: gamma.sh <command> [options]

Commands:
  generate <content>    Generate a new presentation/document/social post
  status <id>          Check generation status
  help                 Show this help

Generate Options:
  --format <type>       presentation|document|social (default: presentation)
  --cards <num>         Number of cards/slides (default: 10)
  --instructions <str>  Additional styling instructions
  --amount <type>       concise|detailed (default: detailed)
  --tone <str>          e.g., "professional", "casual"
  --audience <str>      e.g., "investors", "developers"
  --image-source <type> aiGenerated|web|none (default: aiGenerated)
  --image-style <type>  illustration|photo (default: illustration)
  --dimensions <type>   fluid|16x9|4x3|1x1|4x5|9x16 (default: fluid)
  --wait                Wait for completion and return URL
  --poll-interval <sec> Seconds between status checks (default: 10)
  --max-wait <sec>      Maximum wait time in seconds (default: 300)

Examples:
  gamma.sh generate "AI automation trends" --wait
  gamma.sh generate "$(cat content.md)" --format presentation --cards 12 --wait
  gamma.sh status abc123xyz
EOF
}

# API request helper
api_request() {
    local method="$1"
    local endpoint="$2"
    local data="${3:-}"
    
    local url="${API_BASE}${endpoint}"
    local args=(
        -s
        -X "$method"
        -H "X-API-KEY: ${GAMMA_API_KEY}"
        -H "Content-Type: application/json"
    )
    
    if [[ -n "$data" ]]; then
        args+=(-d "$data")
    fi
    
    curl "${args[@]}" "$url"
}

# Generate command
cmd_generate() {
    local content=""
    local format="presentation"
    local cards=10
    local instructions=""
    local amount="detailed"
    local tone=""
    local audience=""
    local image_source="aiGenerated"
    local image_style="illustration"
    local dimensions="fluid"
    local wait_for_completion=false
    local poll_interval=10
    local max_wait=300
    
    # Parse arguments
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --format)
                format="$2"
                shift 2
                ;;
            --cards)
                cards="$2"
                shift 2
                ;;
            --instructions)
                instructions="$2"
                shift 2
                ;;
            --amount)
                amount="$2"
                shift 2
                ;;
            --tone)
                tone="$2"
                shift 2
                ;;
            --audience)
                audience="$2"
                shift 2
                ;;
            --image-source)
                image_source="$2"
                shift 2
                ;;
            --image-style)
                image_style="$2"
                shift 2
                ;;
            --dimensions)
                dimensions="$2"
                shift 2
                ;;
            --wait)
                wait_for_completion=true
                shift
                ;;
            --poll-interval)
                poll_interval="$2"
                shift 2
                ;;
            --max-wait)
                max_wait="$2"
                shift 2
                ;;
            -*)
                echo "Unknown option: $1" >&2
                exit 1
                ;;
            *)
                if [[ -z "$content" ]]; then
                    content="$1"
                fi
                shift
                ;;
        esac
    done
    
    if [[ -z "$content" ]]; then
        echo "Error: Content is required" >&2
        echo "Usage: gamma.sh generate <content> [options]" >&2
        exit 1
    fi
    
    # Build request JSON
    local json_content
    json_content=$(printf '%s' "$content" | jq -Rs .)
    
    local body
    body=$(jq -n \
        --argjson inputText "$json_content" \
        --arg format "$format" \
        --argjson numCards "$cards" \
        --arg amount "$amount" \
        --arg imageSource "$image_source" \
        --arg imageStyle "$image_style" \
        --arg dimensions "$dimensions" \
        '{
            inputText: $inputText,
            textMode: "generate",
            format: $format,
            numCards: $numCards,
            textOptions: {
                amount: $amount
            },
            imageOptions: {
                source: $imageSource,
                model: "flux-kontext-pro",
                style: $imageStyle
            },
            cardOptions: {
                dimensions: $dimensions
            }
        }')
    
    # Add optional fields
    if [[ -n "$instructions" ]]; then
        body=$(echo "$body" | jq --arg v "$instructions" '. + {additionalInstructions: $v}')
    fi
    if [[ -n "$tone" ]]; then
        body=$(echo "$body" | jq --arg v "$tone" '.textOptions.tone = $v')
    fi
    if [[ -n "$audience" ]]; then
        body=$(echo "$body" | jq --arg v "$audience" '.textOptions.audience = $v')
    fi
    
    # Make request
    local response
    response=$(api_request POST "/generations" "$body")
    
    local generation_id
    generation_id=$(echo "$response" | jq -r '.generationId // empty')
    
    if [[ -z "$generation_id" ]]; then
        echo "Error creating generation:" >&2
        echo "$response" >&2
        exit 1
    fi
    
    echo "Generation started: $generation_id"
    
    if [[ "$wait_for_completion" == true ]]; then
        echo "Waiting for completion..."
        local elapsed=0
        local status=""
        
        while [[ $elapsed -lt $max_wait ]]; do
            sleep "$poll_interval"
            elapsed=$((elapsed + poll_interval))
            
            response=$(api_request GET "/generations/${generation_id}")
            status=$(echo "$response" | jq -r '.status // empty')
            
            echo "  Status: $status (${elapsed}s elapsed)"
            
            if [[ "$status" == "completed" ]]; then
                local url
                url=$(echo "$response" | jq -r '.gammaUrl // empty')
                local credits_used
                credits_used=$(echo "$response" | jq -r '.credits.deducted // "unknown"')
                local credits_remaining
                credits_remaining=$(echo "$response" | jq -r '.credits.remaining // "unknown"')
                
                echo ""
                echo "✅ Generation complete!"
                echo "URL: $url"
                echo "Credits used: $credits_used"
                echo "Credits remaining: $credits_remaining"
                exit 0
            elif [[ "$status" == "failed" ]]; then
                echo "❌ Generation failed" >&2
                echo "$response" >&2
                exit 1
            fi
        done
        
        echo "⏱️ Timeout waiting for generation (${max_wait}s)" >&2
        echo "Check status manually: gamma.sh status $generation_id" >&2
        exit 1
    else
        echo "Use 'gamma.sh status $generation_id' to check progress"
        echo "Or add --wait to wait for completion"
    fi
}

# Status command
cmd_status() {
    local generation_id="${1:-}"
    
    if [[ -z "$generation_id" ]]; then
        echo "Error: Generation ID required" >&2
        echo "Usage: gamma.sh status <generationId>" >&2
        exit 1
    fi
    
    local response
    response=$(api_request GET "/generations/${generation_id}")
    
    local status
    status=$(echo "$response" | jq -r '.status // empty')
    
    if [[ -z "$status" ]]; then
        echo "Error checking status:" >&2
        echo "$response" >&2
        exit 1
    fi
    
    echo "Generation: $generation_id"
    echo "Status: $status"
    
    if [[ "$status" == "completed" ]]; then
        local url
        url=$(echo "$response" | jq -r '.gammaUrl // empty')
        local credits_used
        credits_used=$(echo "$response" | jq -r '.credits.deducted // "unknown"')
        
        echo "URL: $url"
        echo "Credits used: $credits_used"
    fi
}

# Main
case "${1:-help}" in
    generate)
        shift
        cmd_generate "$@"
        ;;
    status)
        shift
        cmd_status "$@"
        ;;
    help|--help|-h)
        usage
        ;;
    *)
        echo "Unknown command: $1" >&2
        usage
        exit 1
        ;;
esac
```

