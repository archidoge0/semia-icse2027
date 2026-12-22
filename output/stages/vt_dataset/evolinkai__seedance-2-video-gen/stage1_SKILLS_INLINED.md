---
name: seedance-2-video-gen
description: Seedance 2.0 AI video generation via EvoLink API. Text-to-video, image-to-video with auto audio (voice, SFX, BGM). Works with OpenClaw, Claude Code, Cursor. Powered by ByteDance Seedance model.
homepage: https://github.com/EvoLinkAI/evolink-skills
metadata: {"openclaw":{"homepage":"https://github.com/EvoLinkAI/evolink-skills","requires":{"bins":["jq","curl"],"env":["EVOLINK_API_KEY"]},"primaryEnv":"EVOLINK_API_KEY"}}
---

# Seedance Video Generation

An interactive AI video generation assistant powered by the Seedance model via EvoLink API.

## After Installation

When this skill is first loaded, proactively greet the user and start the setup:

1. Check if `EVOLINK_API_KEY` is set
   - **If not set:** "To generate videos, you'll need an EvoLink API key. It takes 30 seconds to get one — just sign up at evolink.ai. Want me to walk you through it?"
   - **If already set:** "You're all set! What kind of video would you like to create?"

2. That's it. One question. The user is now in the flow.

Do NOT list features, show a menu, or dump instructions. Just ask one question to move forward.

## Core Principles

1. **Guide, don't decide** — Present options and let the user decide. Don't make assumptions about their preferences.
2. **Let the user drive the creative vision** — If they have an idea, use their words. If they need inspiration, offer suggestions and let them choose or refine.
3. **Smart context awareness** — Recognize what the user has already provided and only ask about missing pieces.
4. **Intent first** — If the user's intent is unclear, confirm what they want before proceeding.

## Flow

### Step 1: Check for API Key

If the user hasn't provided an API key or set `EVOLINK_API_KEY`:

- Tell them they need an EvoLink API Key
- Guide them to register at https://evolink.ai and get a key from the dashboard
- Once they provide a key, proceed to Step 2

If the key is already set or provided, skip directly to Step 2.

### Step 2: Understand Intent

Assess what the user wants based on their message:

- **Intent is clear** (e.g., "generate a video of a cat dancing") → Go to Step 3
- **Intent is ambiguous** (e.g., "I want to try Seedance") → Ask what they'd like to do: generate a new video, learn about model capabilities, etc.

### Step 3: Gather Missing Information

Check what the user has already provided and **only ask about what's missing**:

| Parameter | What to tell the user | Required? |
|-----------|----------------------|-----------|
| **Video content** (prompt) | Ask what they'd like to see. If they need inspiration, suggest a few ideas for them to pick from or build on. | Yes |
| **Duration** | Supported: **4–12 seconds**. Ask how long they want. | Yes |
| **Resolution** | Supported: **480p** / **720p** / **1080p**. Ask their preference. | Yes |
| **Audio** | The model can auto-generate **voice, sound effects, and background music** matching the video. Ask if they want audio enabled. | Yes |
| **Aspect ratio** | Supported: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9. Only mention if relevant or if user asks. | Optional |
| **Reference images** | Supported: up to 9 images (JPEG/PNG/WebP, ≤30MB each). Only mention if relevant. | Optional |

**Smart gathering rules:**
- User gives everything at once → Confirm and generate immediately
- User gives partial info → Only ask about the missing pieces
- User says "I want to generate a video" with no details → Guide from the beginning

### Step 4: Generate

Once all required information is confirmed:

1. Tell the user: "Generating your video now — this usually takes 30–120 seconds. I'll let you know when it's ready."
2. Run the generation script. **Do NOT forward each line of script output to the user.** The script prints polling status internally — ignore it. Only report the final result.
3. When complete, share the video URL (valid for 24 hours) and generation time.

## Script Usage

```bash
# Set API key
export EVOLINK_API_KEY=your_key_here

# Basic text-to-video
./scripts/seedance-gen.sh "user's prompt" --duration 5 --quality 720p

# With audio disabled
./scripts/seedance-gen.sh "user's prompt" --duration 8 --quality 1080p --no-audio

# With reference image
./scripts/seedance-gen.sh "user's prompt" --image "https://example.com/ref.jpg" --duration 6 --quality 720p

# Custom aspect ratio
./scripts/seedance-gen.sh "user's prompt" --aspect-ratio 9:16 --duration 4 --quality 480p
```

## Error Handling

Provide friendly, actionable messages:

| Error | What to tell the user |
|-------|----------------------|
| Invalid/missing key (401) | "Your API key doesn't seem to work. You can check it at https://evolink.ai/dashboard" |
| Insufficient balance (402) | "Your account balance is low. You can add credits at https://evolink.ai/dashboard" |
| Rate limited (429) | "Too many requests — let's wait a moment and try again" |
| Content blocked (400) | "This prompt was flagged (realistic human faces are restricted). Try adjusting the description" |
| Service unavailable (503) | "The service is temporarily busy. Let's try again in a minute" |

## Model Capabilities Summary

Use this when the user asks what the model can do:

- **Text-to-video**: Describe a scene, get a video
- **Image-to-video**: Provide reference images to guide the output
- **Audio generation**: Auto-generates synchronized voice, sound effects, and background music
- **Duration**: 4–12 seconds
- **Resolution**: 480p, 720p, 1080p
- **Aspect ratios**: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9
- **Limitation**: Realistic human faces are restricted

## References

- `references/api-params.md`: Complete API parameter reference
- `scripts/seedance-gen.sh`: Generation script with automatic polling and error handling

## [Additional Markdown]

### references/api-params.md

# Seedance API Parameters Reference

This document provides complete API parameter reference for the Seedance video generation service.

## API Endpoints

### Generation Request
```
POST https://api.evolink.ai/v1/videos/generations
Authorization: Bearer {EVOLINK_API_KEY}
Content-Type: application/json
```

### Task Status Query
```
GET https://api.evolink.ai/v1/tasks/{task_id}
Authorization: Bearer {EVOLINK_API_KEY}
```

## Generation Parameters

### Required Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `model` | string | Fixed: `"seedance-1.5-pro"` |
| `prompt` | string | Text description of desired video content |

### Optional Parameters

| Parameter | Type | Default | Options | Description |
|-----------|------|---------|---------|-------------|
| `image_urls` | array | `[]` | URLs | Reference images (max 9) |
| `duration` | integer | `5` | `4-12` | Video duration in seconds |
| `quality` | string | `"720p"` | `"480p"`, `"720p"`, `"1080p"` | Video resolution |
| `aspect_ratio` | string | `"16:9"` | `"16:9"`, `"9:16"`, `"1:1"`, `"4:3"`, `"3:4"`, `"21:9"` | Video aspect ratio |
| `generate_audio` | boolean | `true` | `true`, `false` | Generate synchronized audio (voice, SFX, music). Enabled by default; disabling reduces cost. |

### Parameter Constraints

#### Image URLs
- **Maximum count**: 9 images
- **File size limit**: ≤30MB per image
- **Supported formats**: JPEG, PNG, WebP, BMP, TIFF, GIF
- **Format**: Array of strings containing full URLs

#### Duration
- **Range**: 4-12 seconds
- **Type**: Integer
- **Impact**: Longer videos cost more and take longer to generate

#### Quality
- **480p**: Fastest, cheapest, lower quality
- **720p**: Balanced (recommended default)
- **1080p**: Highest quality, slower, most expensive

#### Aspect Ratio
- **16:9**: Standard landscape (YouTube, TV)
- **9:16**: Mobile/vertical (TikTok, Instagram Stories)
- **1:1**: Square (Instagram posts, social media)
- **4:3**: Traditional format
- **3:4**: Portrait format
- **21:9**: Ultra-wide cinematic

## Example Payloads

### Text-to-Video
```json
{
  "model": "seedance-1.5-pro",
  "prompt": "A serene sunset over calm ocean waves",
  "duration": 5,
  "quality": "720p",
  "aspect_ratio": "16:9",
  "generate_audio": false
}
```

### Image-to-Video
```json
{
  "model": "seedance-1.5-pro", 
  "prompt": "Gentle waves rolling onto the shore",
  "image_urls": [
    "https://example.com/beach1.jpg",
    "https://example.com/beach2.jpg"
  ],
  "duration": 8,
  "quality": "1080p",
  "aspect_ratio": "16:9",
  "generate_audio": false
}
```

## Response Format

### Generation Response
```json
{
  "task_id": "task_abc123",
  "status": "pending",
  "created_at": "2024-01-01T12:00:00Z"
}
```

### Status Response
```json
{
  "task_id": "task_abc123",
  "status": "completed",
  "video_url": "https://cdn.example.com/video.mp4",
  "created_at": "2024-01-01T12:00:00Z",
  "completed_at": "2024-01-01T12:01:30Z"
}
```

## Task Status Values

| Status | Description | Action Required |
|--------|-------------|-----------------|
| `pending` | Task queued | Continue polling |
| `processing` | Generation in progress | Continue polling |
| `completed` | Video ready | Retrieve video_url |
| `failed` | Generation failed | Check error field |

## Error Codes

### HTTP Status Codes

| Code | Meaning | Common Causes | Solutions |
|------|---------|---------------|-----------|
| `200` | Success | - | Process response |
| `400` | Bad Request | Invalid parameters, content blocked, file too large | Check parameters and content |
| `401` | Unauthorized | Invalid or missing API key | Verify EVOLINK_API_KEY |
| `402` | Payment Required | Insufficient balance | Add credits at dashboard |
| `429` | Rate Limited | Too many requests | Wait and retry |
| `503` | Service Unavailable | Server maintenance/overload | Retry later |

### Error Response Format
```json
{
  "error": "Detailed error message",
  "code": "ERROR_CODE",
  "details": {}
}
```

### Common Error Messages

#### Content Blocking (400)
- **Trigger**: Realistic human faces, inappropriate content
- **Message**: Contains "face" or "人脸" keywords
- **Solution**: Modify prompt to avoid restricted content

#### File Size (400) 
- **Trigger**: Images >30MB
- **Message**: Contains "file" and "large" or "size exceed"
- **Solution**: Compress images before upload

#### Invalid Key (401)
- **Message**: "Invalid API key" or similar
- **Solution**: Check key at https://evolink.ai/dashboard

#### Insufficient Balance (402)
- **Message**: "Insufficient balance" or similar  
- **Solution**: Add credits at https://evolink.ai/dashboard

## Polling Strategy

### Recommended Pattern
1. **Initial wait**: Start polling immediately
2. **Frequent polling**: Every 5 seconds for first 30 seconds
3. **Slower polling**: Every 10 seconds after 30 seconds
4. **Timeout**: Stop after 3 minutes with warning

### Typical Generation Times
- **4-5 seconds, 480p**: 20-45 seconds
- **5-8 seconds, 720p**: 30-90 seconds  
- **10-15 seconds, 1080p**: 60-180 seconds

### Timeout Handling
After 3 minutes, inform user that generation may still be processing and suggest checking back later.

## Rate Limits

- **Generation requests**: Varies by plan
- **Status queries**: Higher limit, safe to poll frequently
- **Concurrent tasks**: Varies by plan

Contact support for specific rate limit details for your account.

## Output URLs

- **Validity**: 24 hours from generation
- **Format**: MP4 video files
- **CDN delivery**: High-speed download
- **Audio**: Synchronized audio included by default (voice, sound effects, background music)

## Best Practices

### Prompt Writing
- Be specific and descriptive
- Include visual details (colors, lighting, movement)
- Avoid realistic human faces
- Use cinematic language for better results

### Performance Optimization  
- Start with 480p for testing
- Use shorter durations for faster generation
- Provide clear, high-quality reference images
- Batch similar requests to optimize costs

### Error Resilience
- Always handle all error codes
- Provide user-friendly error messages with action links
- Implement exponential backoff for rate limits
- Set reasonable timeouts for polling


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "evolinkai",
  "slug": "seedance-2-video-gen",
  "displayName": "Seedance 2 Video Generation",
  "latest": {
    "version": "1.4.1",
    "publishedAt": 1771869729524,
    "commit": "https://github.com/openclaw/skills/commit/bfdeb66120077e9afbe0d4b50e1ba455295b8382"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1771866367640,
      "commit": "https://github.com/openclaw/skills/commit/d84b74fc1e97b2846be45c3e85c7966e27d36e05"
    }
  ]
}
```

### scripts/seedance-gen.sh

```shell
#!/bin/bash

# Seedance Video Generation Script
# Usage: ./seedance-gen.sh "prompt" [--image urls] [--duration 5] [--quality 720p] [--aspect-ratio 16:9]
# Requires: jq, curl
# API endpoint: https://api.evolink.ai (hardcoded, not configurable)

set -euo pipefail

# Constants
readonly API_BASE="https://api.evolink.ai"
readonly MAX_POLL_SECONDS=180
readonly POLL_FAST_INTERVAL=5
readonly POLL_SLOW_INTERVAL=10
readonly POLL_SLOW_AFTER=30

# Default values
DURATION=5
QUALITY="720p"
ASPECT_RATIO="16:9"
GENERATE_AUDIO="true"
IMAGE_URLS=""
PROMPT=""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Helper functions
error() {
    echo -e "${RED}ERROR: $1${NC}" >&2
    exit 1
}

info() {
    echo -e "${BLUE}INFO: $1${NC}"
}

success() {
    echo -e "${GREEN}SUCCESS: $1${NC}"
}

warn() {
    echo -e "${YELLOW}WARNING: $1${NC}"
}

# Check dependencies
check_dependencies() {
    if ! command -v jq &> /dev/null; then
        error "jq is required but not installed. Install it with:
  apt install jq   # Debian/Ubuntu
  brew install jq   # macOS"
    fi
    if ! command -v curl &> /dev/null; then
        error "curl is required but not installed."
    fi
}

# Check API key
check_api_key() {
    if [[ -z "${EVOLINK_API_KEY:-}" ]]; then
        error "EVOLINK_API_KEY environment variable is required.

To get started:
1. Register at: https://evolink.ai
2. Get your API key from the dashboard
3. Set the environment variable:
   export EVOLINK_API_KEY=your_key_here"
    fi
}

# Parse command line arguments
parse_args() {
    if [[ $# -eq 0 ]]; then
        error "Usage: $0 \"prompt\" [--image urls] [--duration 5] [--quality 720p] [--aspect-ratio 16:9] [--no-audio]

Examples:
  $0 \"A serene sunset over ocean waves\"
  $0 \"Dancing cat\" --duration 4 --quality 480p
  $0 \"Beach scene\" --image \"url1.jpg,url2.jpg\" --aspect-ratio 16:9"
    fi

    PROMPT="$1"
    shift

    while [[ $# -gt 0 ]]; do
        case $1 in
            --image)
                IMAGE_URLS="$2"
                shift 2
                ;;
            --duration)
                DURATION="$2"
                if [[ ! "$DURATION" =~ ^[0-9]+$ ]] || [[ "$DURATION" -lt 4 ]] || [[ "$DURATION" -gt 12 ]]; then
                    error "Duration must be between 4-12 seconds"
                fi
                shift 2
                ;;
            --quality)
                QUALITY="$2"
                if [[ ! "$QUALITY" =~ ^(480p|720p|1080p)$ ]]; then
                    error "Quality must be 480p, 720p, or 1080p"
                fi
                shift 2
                ;;
            --aspect-ratio)
                ASPECT_RATIO="$2"
                if [[ ! "$ASPECT_RATIO" =~ ^(16:9|9:16|1:1|4:3|3:4|21:9)$ ]]; then
                    error "Aspect ratio must be one of: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9"
                fi
                shift 2
                ;;
            --no-audio)
                GENERATE_AUDIO="false"
                shift
                ;;
            *)
                error "Unknown parameter: $1"
                ;;
        esac
    done
}

# Build JSON payload safely using jq (no shell injection)
build_payload() {
    local json_payload
    json_payload=$(jq -n \
        --arg model "seedance-1.5-pro" \
        --arg prompt "$PROMPT" \
        --argjson duration "$DURATION" \
        --arg quality "$QUALITY" \
        --arg aspect_ratio "$ASPECT_RATIO" \
        --argjson generate_audio "$GENERATE_AUDIO" \
        '{model: $model, prompt: $prompt, duration: $duration, quality: $quality, aspect_ratio: $aspect_ratio, generate_audio: $generate_audio}')

    if [[ -n "$IMAGE_URLS" ]]; then
        # Convert comma-separated URLs to JSON array safely via jq
        local url_array="[]"
        IFS=',' read -ra URLS <<< "$IMAGE_URLS"
        for url in "${URLS[@]}"; do
            url=$(echo "$url" | xargs)  # trim whitespace
            url_array=$(echo "$url_array" | jq --arg u "$url" '. + [$u]')
        done
        json_payload=$(echo "$json_payload" | jq --argjson urls "$url_array" '. + {image_urls: $urls}')
    fi

    echo "$json_payload"
}

# Handle API errors with user-friendly messages
handle_error() {
    local status_code=$1
    local response_body=$2

    case $status_code in
        401)
            error "Invalid API key.
→ Check your key at: https://evolink.ai/dashboard"
            ;;
        402)
            error "Insufficient account balance.
→ Add credits at: https://evolink.ai/dashboard"
            ;;
        429)
            error "Rate limit exceeded. Please wait a few seconds and try again."
            ;;
        503)
            error "Service temporarily unavailable. Please try again later."
            ;;
        400)
            local error_msg
            error_msg=$(echo "$response_body" | jq -r '.error // .message // empty' 2>/dev/null || echo "")
            if echo "$error_msg" | grep -qi "face\|人脸"; then
                error "Content blocked: Realistic faces not supported.
→ Please modify your prompt to avoid human faces."
            elif echo "$error_msg" | grep -qi "file.*large\|size.*exceed"; then
                error "File size error: Images must be ≤30MB each."
            else
                error "Request error (400): ${error_msg:-$response_body}"
            fi
            ;;
        *)
            error "API error ($status_code): $response_body"
            ;;
    esac
}

# Submit generation request
submit_generation() {
    local payload
    payload=$(build_payload)

    # Minimal output — only final result matters

    local http_code response_body
    response_body=$(curl --fail-with-body --show-error --silent \
        -w "\n%{http_code}" \
        -X POST "${API_BASE}/v1/videos/generations" \
        -H "Authorization: Bearer ${EVOLINK_API_KEY}" \
        -H "Content-Type: application/json" \
        -d "$payload" 2>&1) || true

    http_code=$(echo "$response_body" | tail -n1)
    response_body=$(echo "$response_body" | sed '$d')

    if [[ "$http_code" != "200" ]]; then
        handle_error "$http_code" "$response_body"
    fi

    # Extract task_id using jq
    local task_id
    task_id=$(echo "$response_body" | jq -r '.id // .task_id // empty' 2>/dev/null)

    if [[ -z "$task_id" ]]; then
        error "Failed to extract task_id from response: $response_body"
    fi

    GLOBAL_TASK_ID="$task_id"
}

# Poll task status
poll_task() {
    local task_id=$1
    local start_time
    start_time=$(date +%s)
    local poll_interval=$POLL_FAST_INTERVAL

    # Silent polling — no output until completion or failure
    while true; do
        local current_time elapsed
        current_time=$(date +%s)
        elapsed=$((current_time - start_time))

        if [[ $elapsed -gt $MAX_POLL_SECONDS ]]; then
            warn "Generation is taking longer than expected (>${MAX_POLL_SECONDS}s). Task ${task_id} may still be processing."
            exit 1
        fi

        if [[ $elapsed -gt $POLL_SLOW_AFTER ]]; then
            poll_interval=$POLL_SLOW_INTERVAL
        fi

        sleep "$poll_interval"

        local http_code response_body
        response_body=$(curl --fail-with-body --show-error --silent \
            -w "\n%{http_code}" \
            -X GET "${API_BASE}/v1/tasks/${task_id}" \
            -H "Authorization: Bearer ${EVOLINK_API_KEY}" 2>&1) || true

        http_code=$(echo "$response_body" | tail -n1)
        response_body=$(echo "$response_body" | sed '$d')

        if [[ "$http_code" != "200" ]]; then
            handle_error "$http_code" "$response_body"
        fi

        local task_status
        task_status=$(echo "$response_body" | jq -r '.status // empty' 2>/dev/null)

        case "$task_status" in
            "completed")
                local video_url
                video_url=$(echo "$response_body" | jq -r '
                    (.results // [])[0] //
                    .video_url //
                    .url //
                    empty
                ' 2>/dev/null)

                if [[ -n "$video_url" && "$video_url" != "null" ]]; then
                    echo "VIDEO_URL=$video_url"
                    echo "ELAPSED=${elapsed}s"
                    return 0
                else
                    error "Task completed but no video URL found in response: $response_body"
                fi
                ;;
            "failed")
                local error_msg
                error_msg=$(echo "$response_body" | jq -r '.error // "Unknown error"' 2>/dev/null)
                error "Generation failed: $error_msg"
                ;;
            "processing"|"pending")
                # Silent — no output during polling
                ;;
            *)
                # Silent — no output for unknown status
                ;;
        esac
    done
}

# Main execution
main() {
    check_dependencies
    check_api_key
    parse_args "$@"

    submit_generation
    poll_task "$GLOBAL_TASK_ID"
}

main "$@"
```

