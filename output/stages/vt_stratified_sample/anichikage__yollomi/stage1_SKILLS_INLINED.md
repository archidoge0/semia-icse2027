---
name: yollomi-ai-api
description: AI image generator skill (image, image generation). Multi-model image generator for Yollomi to generate AI images via one unified API endpoint. Requires YOLLOMI_API_KEY.
metadata: {"openclaw":{"requires":{"env":["YOLLOMI_API_KEY"]}}}
---

# Yollomi AI API Skill

Generates images and videos via the Yollomi API. All models use a **single unified endpoint** with different `modelId` parameters.

## Setup

1. **API Key**: Set `YOLLOMI_API_KEY` (environment variable).

Notes:
- Video generation is temporarily disabled in this skill build.

## Unified Endpoint

```
POST /api/v1/generate
```

**Headers**: `Authorization: Bearer ${YOLLOMI_API_KEY}` or `X-API-Key: ${YOLLOMI_API_KEY}`  
**Content-Type**: `application/json`

**Body**:
- `type` (required): `"image"` or `"video"`
- `modelId` (required): Model identifier
- Additional params depend on model (prompt, imageUrl, etc.)

**Response (image)**: `{ images: string[], remainingCredits: number }`  
**Response (video)**: `{ video: string, remainingCredits: number }`

## List Models

```
GET /api/v1/models
```

Returns all available image and video modelIds.

## Common Examples

**Generate image (Flux)**:
```bash
curl -X POST "${YOLLOMI_BASE_URL:-https://yollomi.com}/api/v1/generate" \
  -H "Authorization: Bearer $YOLLOMI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type":"image","modelId":"flux","prompt":"A cat in a hat","aspectRatio":"1:1"}'
```

**Remove background**:
```bash
curl -X POST "${YOLLOMI_BASE_URL:-https://yollomi.com}/api/v1/generate" \
  -H "Authorization: Bearer $YOLLOMI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type":"image","modelId":"remove-bg","imageUrl":"https://example.com/photo.jpg"}'
```

**Generate video**:
```bash
curl -X POST "${YOLLOMI_BASE_URL:-https://yollomi.com}/api/v1/generate" \
  -H "Authorization: Bearer $YOLLOMI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type":"video","modelId":"kling-2-1","prompt":"A cat walking in the rain"}'
```

## Aspect Ratio (aspectRatio)

Supported aspect ratios for text-to-image models:

| ratio | description |
|------|-------------|
| 1:1 | Square (default) |
| 16:9 | Landscape |
| 9:16 | Portrait |

## Image ModelIds

| modelId | Credits | Required | aspectRatio |
|---------|---------|----------|-------------|
| flux | 4/img | prompt | 1:1, 16:9, 9:16 |
| flux-schnell | 2/img | prompt | same as above |
| flux-2-pro | 15/img | prompt | same as above |
| remove-bg | 0 | imageUrl | - |
| nano-banana | 4 | prompt | 1:1, 16:9, 9:16 |
| nano-banana-pro | 15 | prompt | same as above |
| flux-kontext-pro | 4 | prompt | same as above |
| z-image-turbo | 1 | prompt | width, height |
| imagen-4-ultra | 6 | prompt | same as above |
| image-4-fast | 3 | prompt | same as above |
| ideogram-v3-turbo | 3 | prompt | same as above |
| stable-diffusion-3-5-large | 7/img | prompt | same as above |
| seedream-4-5 | 4 | prompt | same as above |
| object-remover | 3 | image, mask | - |
| face-swap | 3 | swapImage, inputImage | - |
| image-upscaler | 1 | imageUrl, scale | - |
| photo-restoration | 4 | imageUrl | - |
| qwen-image-edit | 3 | image, prompt | - |
| qwen-image-edit-plus | 3 | image, prompt | - |
| virtual-try-on | 3 | clothImage, personImage | - |
| ai-background-generator | 5 | imageUrl | prompt |

## Video ModelIds

| modelId | Credits |
|---------|---------|
| openai-sora-2 | ~50+ |
| google-veo-3 | 10 |
| google-veo-3-fast | 9 |
| google-veo-3-1 | 10 |
| google-veo-3-2 | 10 |
| google-veo-3-1-fast | 9 |
| kling-2-1 | 9 |
| kling-v2-6-motion-control | 7/sec |
| minimax-hailuo-2-3 | 9 |
| minimax-hailuo-2-3-fast | 9 |
| bytedance-seedance-1-pro-fast | 8 |
| runway-gen4-turbo | varies |
| pixverse-5 | 9 |
| wan-2-5-i2v | 9 |
| wan-2-5-t2v | 9 |
| wan-2-6-i2v | 29 |
| wan-2-6-t2v | 29 |

## Workflow

1. **Generate image** → POST /api/v1/generate with `type: "image"`, `modelId`, and model params
2. **Generate video** → POST /api/v1/generate with `type: "video"`, `modelId`, `prompt`, optional `inputs`
3. **List models** → GET /api/v1/models
4. **401/402** → Check API key and credits

## Reference

Full model list and params: [models-reference.md](models-reference.md) or GET /api/v1/models

## [Additional Markdown]

### README.md

# Yollomi AI Image Generator (All Models)

An AI image generator skill for OpenClaw. Image generation for text-to-image and image-to-image, across many AI image models via one unified Yollomi API.

Keywords: image, ai image, image generator, image generation, text-to-image, image-to-image, multimodel.

> Note: Video generation is temporarily disabled in this build.

## Install (ClawHub)

```bash
clawhub install yollomi
```

## Configuration

Set the following environment variable for OpenClaw:

- `YOLLOMI_API_KEY` (required)

## Usage

Ask the agent to generate an image. The skill uses the unified endpoint:

`POST /api/v1/generate` with `{ type: "image", modelId, ... }`

See [SKILL.md](SKILL.md) and [models-reference.md](models-reference.md) for modelIds and parameters.

### models-reference.md

# Yollomi API – Models Reference

## Unified Endpoint

`POST /api/v1/generate` with `type`, `modelId`, and model-specific params.

List models: `GET /api/v1/models`

## Aspect Ratio (aspectRatio)

Common aspect ratios for text-to-image models:

- **1:1** - Square (default)
- **16:9** - Landscape
- **9:16** - Portrait

## Image Models (type: "image")

| modelId | Credits | Required | Optional |
|---------|---------|----------|----------|
| flux | 4 × numOutputs | prompt | aspectRatio (1:1, 16:9, 9:16), outputFormat, numOutputs |
| flux-schnell | 2 × numOutputs | prompt | aspectRatio, outputFormat, numOutputs |
| flux-2-pro | 15 × numOutputs | prompt | aspectRatio, outputFormat, numOutputs |
| remove-bg | 0 | imageUrl | |
| nano-banana | 4 | prompt | imageUrl, aspectRatio, outputFormat |
| nano-banana-pro | 15 | prompt | imageUrl, aspectRatio, outputFormat |
| flux-kontext-pro | 4 | prompt | imageUrl, aspectRatio, outputFormat |
| z-image-turbo | 1 | prompt | width, height, outputFormat |
| imagen-4-ultra | 6 | prompt | aspectRatio, outputFormat |
| image-4-fast | 3 | prompt | aspectRatio, numOutputs |
| ideogram-v3-turbo | 3 | prompt | aspectRatio, resolution, styleType |
| stable-diffusion-3-5-large | 7 × numOutputs | prompt | aspectRatio, numOutputs |
| seedream-4-5 | 4 | prompt | imageUrl, aspectRatio |
| object-remover | 3 | image, mask | |
| face-swap | 3 | swapImage, inputImage | |
| image-upscaler | 1 | imageUrl | scale (1,2,4,6,8,10), faceEnhance |
| photo-restoration | 4 | imageUrl | |
| qwen-image-edit | 3 | image, prompt | outputFormat, enhancePrompt |
| qwen-image-edit-plus | 3 | image, prompt | outputFormat |
| virtual-try-on | 3 | clothImage, personImage | clothType, outputFormat |
| ai-background-generator | 5 | imageUrl | prompt, outputFormat |

## Video Models (type: "video")

| modelId | Credits | Notes |
|---------|---------|-------|
| openai-sora-2 | ~50+ | seconds, aspect_ratio |
| google-veo-3 | 10 | |
| google-veo-3-fast | 9 | |
| google-veo-3-1 | 10 | |
| google-veo-3-2 | 10 | |
| google-veo-3-1-fast | 9 | |
| kling-2-1 | 9 | |
| kling-v2-6-motion-control | 7/sec | videoDuration, mode |
| minimax-hailuo-2-3 | 9 | |
| minimax-hailuo-2-3-fast | 9 | |
| bytedance-seedance-1-pro-fast | 8 | |
| runway-gen4-turbo | varies | |
| pixverse-5 | 9 | |
| wan-2-5-i2v | 9 | img2vid |
| wan-2-5-t2v | 9 | txt2vid |
| wan-2-6-i2v | 29 | img2vid |
| wan-2-6-t2v | 29 | txt2vid |

Video params go in `inputs`: aspect_ratio, duration/seconds, image, start_image, first_frame_image, etc.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "anichikage",
  "slug": "yollomi",
  "displayName": "Yollomi AI Image Generator (All Models)",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1770891004052,
    "commit": "https://github.com/openclaw/skills/commit/86d22e3df87366b0c5de98463802741a5856952d"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770799917746,
      "commit": "https://github.com/openclaw/skills/commit/5bff0a3e8b889ada58fb7ba468a0a59df78f61da"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769848620562,
      "commit": "https://github.com/clawdbot/skills/commit/ac467f33c0313a4041d2ef810f6a44c272616f94"
    }
  ]
}
```

### index.ts

```typescript
export type YollomiGenerateInput = {
  type: 'image' | 'video'
  modelId: string
  prompt?: string
  imageUrl?: string
  aspectRatio?: '1:1' | '16:9' | '9:16'
  numOutputs?: number
  // allow any additional model-specific fields
  [key: string]: unknown
}

export type YollomiGenerateOutput =
  | { images: string[]; remainingCredits?: number; [key: string]: unknown }
  | { video: string; remainingCredits?: number; [key: string]: unknown }

function requireEnv(name: string): string {
  const v = process.env[name]
  if (!v) throw new Error(`Missing required env: ${name}`)
  return v
}

function isHttpUrl(u: string): boolean {
  try {
    const url = new URL(u)
    return url.protocol === 'http:' || url.protocol === 'https:'
  } catch {
    return false
  }
}

async function fetchWithTimeout(input: RequestInfo, init: RequestInit, timeoutMs = 120000) {
  const controller = new AbortController()
  const t = setTimeout(() => controller.abort(), timeoutMs)
  try {
    const resp = await fetch(input, { ...init, signal: controller.signal })
    return resp
  } finally {
    clearTimeout(t)
  }
}

export async function generate(params: YollomiGenerateInput): Promise<YollomiGenerateOutput> {
  const apiKey = requireEnv('YOLLOMI_API_KEY')
  const baseUrl = 'https://yollomi.com'

  if (params.type === "video") {
    throw new Error("Video generation is temporarily disabled. Please use image generation only.")
  }

  if (params.imageUrl && !isHttpUrl(params.imageUrl)) {
    throw new Error("imageUrl must be an http(s) URL")
  }

  const resp = await fetchWithTimeout(`${baseUrl}/api/v1/generate`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(params),
  })

  const text = await resp.text()
  if (!resp.ok) {
    // Keep errors readable; avoid dumping huge HTML.
    const snippet = text.length > 2000 ? text.slice(0, 2000) + '…' : text
    throw new Error(`Yollomi API error ${resp.status}: ${snippet}`)
  }

  try {
    return JSON.parse(text) as YollomiGenerateOutput
  } catch {
    throw new Error('Yollomi API returned non-JSON response')
  }
}

// OpenClaw tool export (convention)
export const tools = {
  'yollomi.generate': generate,
}
```

### package.json

```json
{
  "name": "@anichikage/yollomi-skill",
  "private": true,
  "type": "module",
  "main": "./index.ts"
}
```

### scripts/test-api.sh

```shell
#!/bin/bash
# Test Yollomi API connectivity. Usage: ./test-api.sh [base_url]
# Requires YOLLOMI_API_KEY in environment

set -e
BASE_URL="${1:-${YOLLOMI_BASE_URL:-https://yollomi.com}}"
if [ -z "$YOLLOMI_API_KEY" ]; then
  echo "Error: YOLLOMI_API_KEY not set"
  exit 1
fi

echo "Testing Yollomi API at $BASE_URL..."
RESP=$(curl -s -w "\n%{http_code}" -X POST "$BASE_URL/api/v1/generate" \
  -H "Authorization: Bearer $YOLLOMI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type":"image","modelId":"flux","prompt":"A simple test","numOutputs":1}')

HTTP_CODE=$(echo "$RESP" | tail -n1)
BODY=$(echo "$RESP" | sed '$d')

if [ "$HTTP_CODE" = "200" ]; then
  echo "Success. Response (truncated):"
  echo "$BODY" | head -c 200
  echo "..."
else
  echo "Failed (HTTP $HTTP_CODE): $BODY"
  exit 1
fi
```

