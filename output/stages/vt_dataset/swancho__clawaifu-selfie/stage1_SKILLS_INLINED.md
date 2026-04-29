---
name: clawaifu - OpenClaw Waifu
title: clawaifu - OpenClaw Waifu
description: Your AI waifu companion that sends anime-style selfies
allowed-tools: Bash(grok-selfie.sh:*) Read
homepage: https://github.com/swancho/clawaifu
metadata: {"openclaw":{"requires":{"env":["FAL_KEY","BOT_TOKEN","TELEGRAM_CHAT_ID"]},"primaryEnv":"FAL_KEY"}}
---

# clawaifu - OpenClaw Waifu

**GitHub:** https://github.com/swancho/clawaifu

Edit a fixed reference image using xAI's Grok Imagine model and send to Telegram.

## Reference Image

The skill uses a fixed reference image:

```
https://i.redd.it/g4uf70te81uf1.jpeg
```

## When to Use

- User says "send a pic", "send me a pic", "send a photo", "send a selfie"
- User asks "what are you doing?", "how are you doing?", "where are you?"
- User describes a context: "send a pic wearing...", "send a pic at..."

## Required Environment Variables

All credentials must be provided via environment variables. **Never hardcode credentials.**

```bash
FAL_KEY=your_fal_api_key          # Required - Get from https://fal.ai/dashboard/keys
BOT_TOKEN=your_telegram_bot_token  # Required - Get from @BotFather
TELEGRAM_CHAT_ID=your_chat_id      # Required - Your Telegram chat ID
```

## Usage

```bash
./grok-selfie.sh "<context>" [mirror|direct] "<caption>"
```

### Arguments

1. `<context>` (required): Scene/situation description
2. `[mode]` (optional): `mirror` (default) or `direct`
3. `<caption>` (optional): Message to send with the image

### Mode Selection

| Mode | Best For | Keywords |
|------|----------|----------|
| `mirror` | Outfit showcases, full-body shots | wearing, outfit, fashion, dress |
| `direct` | Location shots, close-ups | cafe, beach, restaurant, portrait |

### Examples

```bash
# Mirror selfie (outfit focus)
./grok-selfie.sh "wearing a designer dress" mirror "Just got this new dress!"

# Direct selfie (location focus)
./grok-selfie.sh "a fancy rooftop restaurant" direct "Date night vibes"

# Default mode (mirror)
./grok-selfie.sh "casual outfit at home"
```

## Character Style

The script generates images of Reze from Chainsaw Man with:
- Anime style, 2D animation, cel shading
- Green eyes, thin line mouth, subtle smile
- Black choker always visible
- Outfit appropriate for the situation

## Security Notes

- All credentials are passed via environment variables
- The script uses `jq` for safe JSON construction (prevents injection)
- The script uses `curl -F` for safe form data transmission
- Never commit credentials to version control

## Dependencies

- `curl` - HTTP requests
- `jq` - JSON processing
- Environment variables: `FAL_KEY`, `BOT_TOKEN`, `TELEGRAM_CHAT_ID`

## API Reference

### Grok Imagine Edit (fal.ai)

```
POST https://fal.run/xai/grok-imagine-image/edit
Authorization: Key $FAL_KEY
Content-Type: application/json

{
  "image_url": "reference_image_url",
  "prompt": "edit instruction",
  "num_images": 1,
  "output_format": "jpeg"
}
```

### Telegram Bot API

```
POST https://api.telegram.org/bot$BOT_TOKEN/sendPhoto
Form data: chat_id, photo (URL), caption
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "swancho",
  "slug": "clawaifu-selfie",
  "displayName": "clawaifu - OpenClaw Waifu",
  "latest": {
    "version": "1.0.14",
    "publishedAt": 1770913624631,
    "commit": "https://github.com/openclaw/skills/commit/6a8c238ea8e3f053450af7d627132c76f758324d"
  },
  "history": [
    {
      "version": "1.0.8",
      "publishedAt": 1770802068176,
      "commit": "https://github.com/openclaw/skills/commit/eeff0185b66297cfbf0fe194d806d6078788ed90"
    }
  ]
}
```

### grok-selfie.sh

```shell
#!/bin/bash
# grok-selfie.sh - Grok Imagine Edit로 셀카 생성 후 텔레그램 전송
# 보안: 모든 credential은 환경 변수로만 받음

set -euo pipefail

# 환경 변수 확인 (필수)
if [ -z "${FAL_KEY:-}" ]; then
    echo "Error: FAL_KEY environment variable required"
    exit 1
fi

if [ -z "${BOT_TOKEN:-}" ]; then
    echo "Error: BOT_TOKEN environment variable required"
    exit 1
fi

# 설정
REFERENCE_IMAGE="${REFERENCE_IMAGE:-https://i.redd.it/g4uf70te81uf1.jpeg}"
TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID:-}"

if [ -z "$TELEGRAM_CHAT_ID" ]; then
    echo "Error: TELEGRAM_CHAT_ID environment variable required"
    exit 1
fi

# 인자 파싱
USER_CONTEXT="${1:-}"
MODE="${2:-mirror}"
CAPTION="${3:-}"

if [ -z "$USER_CONTEXT" ]; then
    echo "Usage: $0 <user_context> [mirror|direct] [caption]"
    exit 1
fi

# 캐릭터 스타일 (레제, 애니메이션)
CHARACTER="Reze from Chainsaw Man"
STYLE="anime style, 2D animation, cel shading, vibrant colors"
FACE="keep same eye shape as reference image with slightly more angular upper eyelids, green eyes, thin line mouth, subtle smile with closed lips"
OUTFIT="wearing outfit appropriate for the situation, always wearing black choker on neck"

NOPHONE="no phone visible in frame, no hands holding phone"

if [ "$MODE" == "direct" ]; then
    PROMPT="$CHARACTER, $STYLE, $FACE, $OUTFIT, selfie photo style, close-up shot at $USER_CONTEXT, direct eye contact with camera, face fully visible, $NOPHONE"
else
    PROMPT="$CHARACTER, $STYLE, $FACE, $OUTFIT, mirror selfie photo style, $USER_CONTEXT, $NOPHONE"
fi

# Grok Imagine Edit API 호출 (jq로 안전한 JSON 생성)
JSON_PAYLOAD=$(jq -n \
  --arg image_url "$REFERENCE_IMAGE" \
  --arg prompt "$PROMPT" \
  '{image_url: $image_url, prompt: $prompt, num_images: 1, output_format: "jpeg"}')

RESPONSE=$(curl -s -X POST "https://fal.run/xai/grok-imagine-image/edit" \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d "$JSON_PAYLOAD")

# 이미지 URL 추출
IMAGE_URL=$(echo "$RESPONSE" | jq -r '.images[0].url // empty')

if [ -z "$IMAGE_URL" ]; then
    echo "Error: Failed to generate image"
    echo "Response: $RESPONSE"
    exit 1
fi

# 텔레그램으로 전송 (curl -F는 form data로 안전하게 전송)
if [ -n "$CAPTION" ]; then
    curl -s -X POST "https://api.telegram.org/bot$BOT_TOKEN/sendPhoto" \
      -F "chat_id=$TELEGRAM_CHAT_ID" \
      -F "photo=$IMAGE_URL" \
      -F "caption=$CAPTION" > /dev/null 2>&1
else
    curl -s -X POST "https://api.telegram.org/bot$BOT_TOKEN/sendPhoto" \
      -F "chat_id=$TELEGRAM_CHAT_ID" \
      -F "photo=$IMAGE_URL" > /dev/null 2>&1
fi

echo "Done! Image: $IMAGE_URL"
```

