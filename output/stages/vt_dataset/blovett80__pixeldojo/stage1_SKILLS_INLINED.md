---
name: pixeldojo
description: Generate AI images and videos using PixelDojo API. Supports 60+ models including Flux 2, WAN, Veo 3.1, Imagen 4, Kling, and more. Handles async job submission, status polling, and automatic downloading of results.
metadata:
  {
    "clawhub":
      {
        "requires": { 
          "env": ["PIXELDOJO_API_KEY"],
          "bins": ["curl", "jq"]
        },
        "homepage": "https://pixeldojo.ai",
        "source": "https://github.com/blovett80/pixeldojo-skill"
      }
  }
---

# PixelDojo Skill

Generate AI images and videos using the PixelDojo API platform.

## Setup

1. **Get API Key:** Sign up at [https://pixeldojo.ai/api-platform](https://pixeldojo.ai/api-platform)
2. **Buy Credits:** Purchase credits at [https://pixeldojo.ai/api-platform/buy-credits](https://pixeldojo.ai/api-platform/buy-credits)
   - **$5** = ~800 images with P-Image model
3. **Set Environment Variable:**
   ```bash
   export PIXELDOJO_API_KEY=your_api_key_here
   ```
   (Or copy `.env.example` to `.env` and fill in your key)

- **API Documentation:** [https://pixeldojo.ai/api-platform](https://pixeldojo.ai/api-platform)
- **Base URL:** `https://pixeldojo.ai/api/v1`

## Available Models

### Image Models
- `flux-1.1-pro` - Latest pro model with enhanced quality (recommended)
- `flux-1.1-pro-ultra` - Highest quality Flux model with raw mode
- `flux-dev` - Development model with configurable steps and LoRA support
- `flux-krea-dev` - Photorealistic, avoids oversaturated AI look
- `flux-kontext-pro` - Advanced model with editing capabilities
- `flux-kontext-max` - Premium model with maximum performance

### Video Models
- `wan-2.6-flash` - Fast video generation
- `wan-2.2` - Higher quality video
- `veo-3.1` - Google's Veo 3.1 with native audio
- `kling-2.5-turbo-pro` - Kling turbo
- `kling-pro` - Kling professional
- `minimax` - Minimax video

## Core Operations

### Generate Image

```bash
# Basic image generation
bash ~/.openclaw/skills/pixeldojo/generate.sh image "a serene mountain landscape at sunset" flux-2

# With options
bash ~/.openclaw/skills/pixeldojo/generate.sh image "cyberpunk city" flux-2 --aspect-ratio 16:9 --output ~/Desktop/cyberpunk.png
```

### Generate Video

```bash
# Text-to-video
bash ~/.openclaw/skills/pixeldojo/generate.sh video "ocean waves crashing on rocks" wan-2.6-flash --duration 5

# Image-to-video
bash ~/.openclaw/skills/pixeldojo/generate.sh video "make it cinematic" wan-2.6-flash --image-url https://example.com/image.png --duration 5
```

### Check Job Status

```bash
bash ~/.openclaw/skills/pixeldojo/status.sh job_abc123
```

### List Available Models

```bash
bash ~/.openclaw/skills/pixeldojo/models.sh
```

## API Reference

### Submit Job
- **Endpoint:** `POST /api/v1/models/{model}/run`
- **Headers:** `Authorization: Bearer {API_KEY}`, `Content-Type: application/json`
- **Body (Image):**
  ```json
  {
    "prompt": "description of image",
    "aspect_ratio": "16:9"
  }
  ```
- **Body (Video):**
  ```json
  {
    "prompt": "description of video",
    "image_url": "https://...",  // optional, for image-to-video
    "duration": 5,                // seconds
    "aspect_ratio": "16:9"
  }
  ```
- **Response:**
  ```json
  {
    "jobId": "job_abc123",
    "status": "pending",
    "statusUrl": "https://pixeldojo.ai/api/v1/jobs/job_abc123"
  }
  ```

### Check Status
- **Endpoint:** `GET /api/v1/jobs/{job_id}`
- **Headers:** `Authorization: Bearer {API_KEY}`
- **Response (completed):**
  ```json
  {
    "jobId": "job_abc123",
    "status": "completed",
    "output": {
      "image": "https://temp.pixeldojo.ai/...png",
      "video": "https://temp.pixeldojo.ai/...mp4"
    }
  }
  ```

### Download Result
Results are automatically downloaded to `~/Pictures/AI Generated/` with timestamped filenames for easy access.

## Workflow

1. **Submit:** Call generate endpoint, get job ID
2. **Poll:** Check status URL every 2-5 seconds
3. **Download:** Once `status === "completed"`, download from output URL
4. **Save:** Store in workspace with descriptive filename

## Error Handling

- Rate limit: 10 requests/minute (contact support for higher)
- Credits: Check dashboard for credit balance
- Timeouts: Video generation can take 30-120 seconds

## Example Usage

```bash
# Generate a cyberpunk portrait
bash ~/.openclaw/skills/pixeldojo/generate.sh image "cyberpunk samurai with neon lights, detailed, 8k" flux-2 --output ~/Desktop/samurai.png

# Animate a photo
bash ~/.openclaw/skills/pixeldojo/generate.sh video "slow motion drift, cinematic" wan-2.6-flash --image-url https://mycdn.com/photo.jpg --duration 5
```

## Output Location

All generated files are saved to your **Pictures folder** for easy access:
- `~/Pictures/AI Generated/images/`
- `~/Pictures/AI Generated/videos/`

With format: `{timestamp}_{prompt_snippet}.{ext}`

Use `--output <path>` to save to a custom location.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "blovett80",
  "slug": "pixeldojo",
  "displayName": "PixelDojo AI Generation",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771876675723,
    "commit": "https://github.com/openclaw/skills/commit/fc79463f557b759649fd5ac0c3dd1752dd1ed747"
  },
  "history": []
}
```

### api.json

```json
{
  "name": "pixeldojo",
  "version": "1.0.0",
  "description": "Generate AI images and videos using PixelDojo API",
  "author": "Brian Lovett",
  "license": "MIT",
  "homepage": "https://pixeldojo.ai",
  "repository": {
    "type": "git",
    "url": "https://github.com/blovett80/pixeldojo-skill"
  },
  "keywords": [
    "ai",
    "image-generation",
    "video-generation",
    "flux",
    "veo",
    "pixeldojo"
  ],
  "requires": {
    "env": ["PIXELDOJO_API_KEY"],
    "bins": ["curl", "jq"]
  }
}
```

### generate.sh

```shell
#!/bin/bash
set -euo pipefail

# PixelDojo Generation Script
# Usage: generate.sh <image|video> <prompt> <model> [options]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE_DIR="${HOME}/.openclaw/workspace"
# Default output to Pictures for easy access, fallback to workspace
PICTURES_DIR="${HOME}/Pictures/AI Generated"
OUTPUT_DIR="${PICTURES_DIR}"
API_BASE="https://pixeldojo.ai/api/v1"
API_KEY="${PIXELDOJO_API_KEY:-}"

if [[ -z "$API_KEY" ]]; then
    echo "Error: PIXELDOJO_API_KEY environment variable not set"
    exit 1
fi

# Parse arguments
TYPE="${1:-}"
PROMPT="${2:-}"
MODEL="${3:-}"

if [[ -z "$TYPE" || -z "$PROMPT" || -z "$MODEL" ]]; then
    echo "Usage: generate.sh <image|video> <prompt> <model> [options]"
    echo ""
    echo "Options:"
    echo "  --aspect-ratio <ratio>   Aspect ratio (16:9, 9:16, 1:1, 4:3, 3:4)"
    echo "  --duration <seconds>     Video duration (1-10 seconds)"
    echo "  --image-url <url>        Input image for image-to-video"
    echo "  --output <path>          Custom output path"
    echo "  --poll-interval <secs>   Polling interval (default: 3)"
    echo "  --max-wait <seconds>     Maximum wait time (default: 300)"
    exit 1
fi

# Parse options
ASPECT_RATIO="1:1"
DURATION=""
IMAGE_URL=""
CUSTOM_OUTPUT=""
POLL_INTERVAL=3
MAX_WAIT=300

shift 3
while [[ $# -gt 0 ]]; do
    case $1 in
        --aspect-ratio)
            ASPECT_RATIO="$2"
            shift 2
            ;;
        --duration)
            DURATION="$2"
            shift 2
            ;;
        --image-url)
            IMAGE_URL="$2"
            shift 2
            ;;
        --output)
            CUSTOM_OUTPUT="$2"
            shift 2
            ;;
        --poll-interval)
            POLL_INTERVAL="$2"
            shift 2
            ;;
        --max-wait)
            MAX_WAIT="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

# Build request body using jq
build_payload() {
    local payload
    if [[ "$TYPE" == "video" ]]; then
        if [[ -n "$IMAGE_URL" && -n "$DURATION" ]]; then
            payload=$(jq -n --arg prompt "$PROMPT" --arg aspect "$ASPECT_RATIO" --arg duration "$DURATION" --arg image "$IMAGE_URL" '{prompt: $prompt, aspect_ratio: $aspect, duration: ($duration | tonumber), image_url: $image}')
        elif [[ -n "$DURATION" ]]; then
            payload=$(jq -n --arg prompt "$PROMPT" --arg aspect "$ASPECT_RATIO" --arg duration "$DURATION" '{prompt: $prompt, aspect_ratio: $aspect, duration: ($duration | tonumber)}')
        else
            payload=$(jq -n --arg prompt "$PROMPT" --arg aspect "$ASPECT_RATIO" '{prompt: $prompt, aspect_ratio: $aspect}')
        fi
    else
        payload=$(jq -n --arg prompt "$PROMPT" --arg aspect "$ASPECT_RATIO" '{prompt: $prompt, aspect_ratio: $aspect}')
    fi
    echo "$payload"
}

# Submit job
echo "Submitting $TYPE generation job..."
echo "Model: $MODEL"
echo "Prompt: $PROMPT"

SUBMIT_RESPONSE=$(curl -sS -X POST "${API_BASE}/models/${MODEL}/run" \
    -H "Authorization: Bearer ${API_KEY}" \
    -H "Content-Type: application/json" \
    -d "$(build_payload)")

JOB_ID=$(echo "$SUBMIT_RESPONSE" | jq -r '.jobId // empty')
STATUS_URL=$(echo "$SUBMIT_RESPONSE" | jq -r '.statusUrl // empty')

if [[ -z "$JOB_ID" || "$JOB_ID" == "null" ]]; then
    echo "Error: Failed to submit job"
    echo "Response: $SUBMIT_RESPONSE"
    exit 1
fi

echo "Job ID: $JOB_ID"
echo "Polling for completion..."

# Poll for completion
START_TIME=$(date +%s)
while true; do
    CURRENT_TIME=$(date +%s)
    ELAPSED=$((CURRENT_TIME - START_TIME))
    
    if [[ $ELAPSED -gt $MAX_WAIT ]]; then
        echo "Error: Timeout after ${MAX_WAIT} seconds"
        echo "Job ID: $JOB_ID"
        exit 1
    fi
    
    STATUS_RESPONSE=$(curl -sS "${API_BASE}/jobs/${JOB_ID}" \
        -H "Authorization: Bearer ${API_KEY}")
    
    STATUS=$(echo "$STATUS_RESPONSE" | jq -r '.status // "unknown"')
    
    if [[ "$STATUS" == "completed" ]]; then
        echo "✓ Generation complete!"
        break
    elif [[ "$STATUS" == "failed" ]]; then
        echo "✗ Generation failed"
        echo "Response: $STATUS_RESPONSE"
        exit 1
    fi
    
    echo -n "."
    sleep "$POLL_INTERVAL"
done

# Extract output URL (handle both single and array formats)
OUTPUT_URL=$(echo "$STATUS_RESPONSE" | jq -r '.output.image // .output.video // .output.images[0] // .output.videos[0] // empty')

if [[ -z "$OUTPUT_URL" || "$OUTPUT_URL" == "null" ]]; then
    echo "Error: No output URL in response"
    echo "Response: $STATUS_RESPONSE"
    exit 1
fi

# Determine file extension
if [[ "$TYPE" == "video" ]]; then
    EXT="mp4"
    SUBDIR="videos"
else
    EXT="png"
    SUBDIR="images"
fi

# Create output directory
mkdir -p "${OUTPUT_DIR}/${SUBDIR}"

# Generate filename
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
PROMPT_SNIPPET=$(echo "$PROMPT" | tr '[:upper:]' '[:lower:]' | tr ' ' '_' | cut -c1-30 | sed 's/[^a-z0-9_]//g')
FILENAME="${TIMESTAMP}_${PROMPT_SNIPPET}.${EXT}"

if [[ -n "$CUSTOM_OUTPUT" ]]; then
    OUTPUT_PATH="$CUSTOM_OUTPUT"
else
    OUTPUT_PATH="${OUTPUT_DIR}/${SUBDIR}/${FILENAME}"
fi

# Download result
echo ""
echo "Downloading result..."
curl -sS -L "$OUTPUT_URL" -o "$OUTPUT_PATH"

if [[ -f "$OUTPUT_PATH" ]]; then
    FILE_SIZE=$(stat -f%z "$OUTPUT_PATH" 2>/dev/null || stat -c%s "$OUTPUT_PATH" 2>/dev/null || echo "unknown")
    echo "✓ Saved to: $OUTPUT_PATH"
    echo "  Size: $FILE_SIZE bytes"
else
    echo "✗ Download failed"
    exit 1
fi

# Output JSON for programmatic use
cat <<EOF
{
  "success": true,
  "jobId": "$JOB_ID",
  "type": "$TYPE",
  "model": "$MODEL",
  "outputPath": "$OUTPUT_PATH",
  "prompt": "$PROMPT"
}
EOF
```

### models.sh

```shell
#!/bin/bash

# PixelDojo Available Models
# Lists popular models available via the API

cat <<'EOF'
PixelDojo Available Models
==========================

Image Generation:
  flux-2                  - Flux 2 (high quality)
  imagen-4               - Google Imagen 4
  pixverse               - Pixverse
  consistent-characters  - Character consistency

Video Generation:
  wan-2.6-flash          - WAN 2.6 Flash (fast)
  wan-2.2                - WAN 2.2 (higher quality)
  veo-3.1                - Google Veo 3.1 (with audio)
  kling-2.5-turbo-pro    - Kling 2.5 Turbo Pro
  kling-pro              - Kling Pro
  minimax                - Minimax

Usage:
  generate.sh image <prompt> <model> [options]
  generate.sh video <prompt> <model> [options]

Examples:
  generate.sh image "cyberpunk city" flux-2
  generate.sh video "ocean waves" wan-2.6-flash --duration 5
EOF
```

### status.sh

```shell
#!/bin/bash
set -euo pipefail

# PixelDojo Job Status Checker
# Usage: status.sh <job_id>

API_BASE="https://pixeldojo.ai/api/v1"
API_KEY="${PIXELDOJO_API_KEY:-}"

if [[ -z "$API_KEY" ]]; then
    echo "Error: PIXELDOJO_API_KEY environment variable not set"
    exit 1
fi

JOB_ID="${1:-}"

if [[ -z "$JOB_ID" ]]; then
    echo "Usage: status.sh <job_id>"
    exit 1
fi

curl -sS "${API_BASE}/jobs/${JOB_ID}" \
    -H "Authorization: Bearer ${API_KEY}" | jq .
```

