---
name: imaginepro-api
description: Generate AI images via ImaginePro API (Midjourney, Flux, Nano Banana, Lumi Girl, video)
version: 1.0.0
metadata:
  openclaw:
    requires:
      env:
        - IMAGINEPRO_API_KEY
      bins:
        - python3
        - curl
    primaryEnv: IMAGINEPRO_API_KEY
    homepage: https://platform.imaginepro.ai/ai-agent-skill
    emoji: "\U0001F3A8"
---

# ImaginePro AI Image Generation API

Generate stunning AI images, videos, and edits using the ImaginePro API. This skill wraps the full ImaginePro backend and supports 5 generation models, image upscaling, background removal, prompt enhancement, and video generation.

## Quick Start

```bash
# Set your API key (get one at https://platform.imaginepro.ai/dashboard/setup)
export IMAGINEPRO_API_KEY="your-api-key-here"

# Generate an image with Flux (fastest)
python3 imaginepro_api.py wait --prompt "a cyberpunk cityscape at sunset" --model flux

# Generate with Midjourney
python3 imaginepro_api.py wait --prompt "portrait of a warrior queen, cinematic lighting --ar 2:3"

# List available models and costs
python3 imaginepro_api.py models
```

## Authentication

All requests require a Bearer token obtained from the ImaginePro Platform dashboard:

1. Sign up at https://platform.imaginepro.ai
2. Purchase credits from https://platform.imaginepro.ai/pricing
3. Get your API key at https://platform.imaginepro.ai/dashboard/setup
4. Set the environment variable: `export IMAGINEPRO_API_KEY="your-key"`

**Base URL:** `https://api.imaginepro.ai/api/v1`

**Header:** `Authorization: Bearer <IMAGINEPRO_API_KEY>`

## Available Models

| Model | Endpoint | Credits | Best For |
|-------|----------|---------|----------|
| Midjourney (alpha v6) | `/midjourney/imagine` | 10 (fast) / 5 (relax) | Artistic, photorealistic images |
| Flux | `/flux/imagine` | 6 | Fast general-purpose generation |
| Nano Banana | `/universal/imagine` | 6 | Reference image + text (try-on, mockup, staging) |
| Lumi Girl | `/universal/zimage` | 6 | Character portraits, anime, stylized |
| MJ Video | `/video/mj/generate` | 10 | Video generation from start/end frames |

## API Reference

### Image Generation

#### POST `/midjourney/imagine` — Midjourney Generation

The flagship model. Supports Midjourney parameters in the prompt string (e.g., `--ar 16:9`, `--style raw`, `--relax`).

**Request:**
```json
{
  "prompt": "a majestic eagle soaring over mountains --ar 16:9",
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- Append `--relax` to the prompt for relax mode (5 credits instead of 10, slower).
- Supports all standard Midjourney prompt parameters: `--ar`, `--style`, `--chaos`, `--no`, `--seed`, `--q`, etc.

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-generation-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 10 (fast mode) / 5 (relax mode)

---

#### POST `/flux/imagine` — Flux Generation

Fast, high-quality generation. Supports batch generation.

**Request:**
```json
{
  "prompt": "a cozy cabin in the woods, watercolor style",
  "n": 1,
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `n` (optional, default 1): Number of images to generate (credits multiply by n).

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-generation-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 6 per image

---

#### POST `/universal/imagine` — Nano Banana (Reference Image Generation)

Multi-modal generation using text + reference images. Ideal for virtual try-on, product mockups, interior staging, and style transfer.

**Request:**
```json
{
  "contents": [
    { "type": "text", "text": "Image creation: woman wearing this dress in a garden" },
    { "type": "image", "url": "https://example.com/dress.jpg" }
  ],
  "model": "nano-banana-2",
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `contents`: Array of content items. First item should be `type: "text"` with the prompt prefixed by `"Image creation: "`. Subsequent items can be `type: "image"` with a `url` field for reference images.
- `model`: Must be `"nano-banana-2"`.
- Supports multiple reference images (e.g., a person photo + a garment photo for virtual try-on).

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-generation-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 6

---

#### POST `/universal/zimage` — Lumi Girl

Specialized model for character portraits and stylized images. Supports aspect ratio via `--ar` in the prompt.

**Request:**
```json
{
  "prompt": "anime girl with silver hair in a moonlit forest --ar 3:4",
  "steps": 4,
  "width": 768,
  "height": 1024,
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `steps`: Always 4 (fixed).
- `width` / `height`: Max 1024 per dimension, must be divisible by 8. If `--ar W:H` is in the prompt, dimensions are auto-calculated from the ratio (max dimension = 1024).
- Default: 1024x1024 if no aspect ratio specified.

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-generation-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 6

---

#### POST `/video/mj/generate` — MJ Video

Generate a video from start and end frame images.

**Request:**
```json
{
  "prompt": "smooth camera pan with cinematic motion",
  "startFrameUrl": "https://example.com/start.jpg",
  "endFrameUrl": "https://example.com/end.jpg",
  "timeout": 900,
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `startFrameUrl` (required): URL of the starting frame image.
- `endFrameUrl` (required): URL of the ending frame image.
- `prompt` (optional, default "smooth motion transition"): Motion description.
- `timeout` (optional, default 900): Max processing time in seconds.

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-generation-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 10

---

### Post-Processing

#### POST `/midjourney/button` — Midjourney Upscale / Variant

Upscale or create variants of Midjourney-generated images.

**Request:**
```json
{
  "messageId": "original-task-message-id",
  "button": "U1",
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `messageId`: The `messageId` (task ID) from the original Midjourney generation.
- `button`: Action to perform. `U1`-`U4` for upscaling quadrants, `V1`-`V4` for variants.

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-upscale-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 5

---

#### POST `/flux/upscale` — Flux Upscale

Upscale any image (not limited to Flux-generated).

**Request:**
```json
{
  "image": "https://example.com/image.jpg",
  "scale": 2,
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

- `image` (required): URL of the image to upscale.
- `scale` (required): Upscale factor, must be between 2 and 4 (inclusive).

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-upscale-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 2

---

#### POST `/tools/remove-bg` — Background Removal

Remove the background from an image.

**Request:**
```json
{
  "image": "https://example.com/photo.jpg",
  "ref": "optional-tracking-id",
  "webhookOverride": "https://your-server.com/webhook"
}
```

**Response:**
```json
{
  "success": true,
  "messageId": "uuid-of-the-removebg-task",
  "createdAt": "2026-01-15T12:00:00+00:00"
}
```

**Credits:** 5

---

#### POST `/tools/prompt-extend` — Prompt Enhancement (Free)

Expand a short prompt into a detailed, high-quality prompt.

**Request:**
```json
{
  "prompt": "a sunset"
}
```

**Response:**
```json
{
  "prompt": "a breathtaking sunset over the Pacific Ocean, golden hour light casting warm amber and coral tones across scattered cumulus clouds, silhouetted palm trees in the foreground..."
}
```

**Credits:** Free

---

### Status & History

#### GET `/midjourney/message/{messageId}` — Check Generation Status

Poll this endpoint to check the progress of any generation task (works for all models, not just Midjourney).

**Response (in progress):**
```json
{
  "prompt": "a simple red circle on white background",
  "status": "PROCESSING",
  "progress": 0,
  "messageId": "2346e0bc-c3c3-48ea-adec-3a21609fd288",
  "createdAt": "2026-02-22T07:43:37+00:00",
  "updatedAt": "2026-02-22T07:43:37+00:00"
}
```

**Response (completed):**
```json
{
  "prompt": "a simple red circle on white background",
  "status": "DONE",
  "images": ["https://cdn-new.imaginepro.ai/storage/v1/object/public/cdn/2346e0bc-c3c3-48ea-adec-3a21609fd288.png"],
  "uri": "https://cdn-new.imaginepro.ai/storage/v1/object/public/cdn/2346e0bc-c3c3-48ea-adec-3a21609fd288.png",
  "progress": 100,
  "messageId": "2346e0bc-c3c3-48ea-adec-3a21609fd288",
  "createdAt": "2026-02-22T07:43:37+00:00",
  "updatedAt": "2026-02-22T07:43:49+00:00"
}
```

**Response (failed):**
```json
{
  "status": "FAIL",
  "error": "Description of what went wrong"
}
```

**Statuses:** `SUBMITTED` → `PROCESSING` → `DONE` | `FAIL`

**Credits:** Free (polling is free)

---

## Async Workflow

All generation endpoints are **asynchronous**. The workflow is:

1. **Submit** a generation request → receive a `messageId`
2. **Poll** `GET /midjourney/message/{messageId}` every 3-5 seconds
3. Wait for `status` to be `DONE` (images ready) or `FAIL` (error)
4. **Download** the result from the `uri` or `images` array

The helper script's `wait` command automates this entire flow.

## Credit Cost Summary

| Operation | Credits |
|-----------|---------|
| Midjourney Imagine (fast) | 10 |
| Midjourney Imagine (relax) | 5 |
| Midjourney Upscale/Variant | 5 |
| Flux Imagine | 6 per image |
| Flux Upscale | 2 |
| Nano Banana Imagine | 6 |
| Lumi Girl Imagine | 6 |
| MJ Video | 10 |
| Background Removal | 5 |
| Prompt Enhancement | Free |
| Status Polling | Free |

## Python Helper Script

The included `imaginepro_api.py` is a zero-dependency Python script (stdlib only) that wraps all API calls.

### Commands

```bash
# Generate an image (async — returns messageId immediately)
python3 imaginepro_api.py imagine --prompt "a sunset over mountains" --model flux

# Generate and wait for result (blocking — polls until done)
python3 imaginepro_api.py wait --prompt "a sunset over mountains" --model flux

# Check status of a generation
python3 imaginepro_api.py status --id <messageId>

# Upscale (Midjourney)
python3 imaginepro_api.py upscale --id <messageId> --button U1

# Upscale (Flux)
python3 imaginepro_api.py upscale --image "https://example.com/img.jpg" --scale 2

# Remove background
python3 imaginepro_api.py removebg --image "https://example.com/photo.jpg"

# Enhance a prompt
python3 imaginepro_api.py enhance --prompt "a cat"

# List available models
python3 imaginepro_api.py models
```

### Flags

- `--json` — Output raw JSON (default is human-readable)
- `--timeout <seconds>` — Max wait time for `wait` command (default: 300)
- `--interval <seconds>` — Polling interval for `wait` command (default: 5)

## curl Examples

```bash
# Generate with Flux
curl -X POST https://api.imaginepro.ai/api/v1/flux/imagine \
  -H "Authorization: Bearer $IMAGINEPRO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a cyberpunk cityscape at sunset"}'

# Check status
curl https://api.imaginepro.ai/api/v1/midjourney/message/<messageId> \
  -H "Authorization: Bearer $IMAGINEPRO_API_KEY"

# Enhance a prompt (free)
curl -X POST https://api.imaginepro.ai/api/v1/tools/prompt-extend \
  -H "Authorization: Bearer $IMAGINEPRO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a cat"}'
```

## Error Handling

API errors return JSON with `message`, `error`, and `statusCode`:

```json
{
  "message": "Prompt is required.",
  "error": "Bad Request",
  "statusCode": 400
}
```

Common error codes:
- `400` — Missing required parameter or invalid value
- `401` — Invalid or missing API key / insufficient credits
- `404` — Message not found
- `500` — Internal server error (retry after a short delay)

## Tips for AI Agents

1. **Always use the `wait` command** for simple generation tasks — it handles the submit + poll loop automatically.
2. **Check credits on the dashboard** at https://platform.imaginepro.ai/dashboard before large batches to avoid failures mid-way through. There is no API endpoint for checking credits.
3. **Use `enhance` on short prompts** before generating — it's free and dramatically improves quality.
4. **Midjourney supports prompt parameters** like `--ar 16:9 --style raw --chaos 20` directly in the prompt string.
5. **For Nano Banana (virtual try-on, mockups)**, always provide reference image URLs in the `contents` array.
6. **Poll interval:** 5 seconds is recommended. Don't poll faster than 3 seconds.
7. **Timeouts:** Midjourney can take 30-120s. Video generation can take up to 15 minutes. Set timeouts accordingly.

## [Additional Markdown]

### TELEGRAM_ANNOUNCEMENT.md

# Telegram Announcement — ImaginePro AI Agent Skill

## English

🎨 **NEW: AI Agent Skill for Image Generation**

ImaginePro now has a **zero-dependency Python skill** that lets AI coding agents generate images programmatically!

**What's included:**
- 5 AI Models: Midjourney, Flux, Nano Banana, Lumi Girl, Video
- Image upscaling (2x–4x), background removal, prompt enhancement
- JSON output for easy agent parsing
- Works with Claude Code, OpenClaw, ClaWHub, Codex, and any agent that runs shell commands

**Quick example:**
```bash
export IMAGINEPRO_API_KEY="your-key"
python3 imaginepro_api.py wait --prompt "a cyberpunk cityscape" --model flux
```

📖 Docs: https://platform.imaginepro.ai/ai-agent-skill
🔑 Get API Key: https://platform.imaginepro.ai/dashboard/setup
💰 Pricing: https://platform.imaginepro.ai/pricing

---

## 中文

🎨 **全新发布：AI Agent 图片生成技能**

ImaginePro 推出 **零依赖 Python 技能**，让 AI 编程助手可以通过代码自动生成图片！

**核心功能：**
- 5 大 AI 模型：Midjourney、Flux、Nano Banana、Lumi Girl、视频生成
- 图片放大（2x–4x）、背景移除、提示词增强
- JSON 输出，方便 AI Agent 解析
- 支持 Claude Code、OpenClaw、ClaWHub、Codex 等所有可执行命令的 AI Agent

**快速示例：**
```bash
export IMAGINEPRO_API_KEY="your-key"
python3 imaginepro_api.py wait --prompt "赛博朋克城市日落" --model flux
```

📖 文档：https://platform.imaginepro.ai/ai-agent-skill
🔑 获取 API Key：https://platform.imaginepro.ai/dashboard/setup
💰 定价：https://platform.imaginepro.ai/pricing


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "iamzifei",
  "slug": "imaginepro-api",
  "displayName": "ImaginePro AI Image Generation API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771752772446,
    "commit": "https://github.com/openclaw/skills/commit/d89aac589bff9d45a8bea47a8846cf4d4e293d32"
  },
  "history": []
}
```

### imaginepro_api.py

```python
#!/usr/bin/env python3
"""
ImaginePro AI Image Generation API — CLI Helper Script

Zero-dependency Python script (stdlib only) for interacting with the ImaginePro API.
Designed for use by AI agents (Claude Code, OpenClaw, Codex, etc.).

Usage:
    export IMAGINEPRO_API_KEY="your-key"
    python3 imaginepro_api.py <command> [options]

Commands:
    imagine   — Submit an image generation request (returns messageId)
    wait      — Submit + poll until done (blocking)
    status    — Check generation status by messageId
    upscale   — Upscale an image (Midjourney button or Flux upscale)
    removebg  — Remove background from an image
    enhance   — Enhance/expand a prompt (free)
    models    — List available models with credit costs

Get your API key at: https://platform.imaginepro.ai/dashboard/setup
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

# ──────────────────────────────────────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────────────────────────────────────

BASE_URL = "https://api.imaginepro.ai/api/v1"

# Model name → backend endpoint mapping
MODEL_ENDPOINTS = {
    "midjourney": "/midjourney/imagine",
    "alpha v6": "/midjourney/imagine",
    "flux": "/flux/imagine",
    "nano-banana": "/universal/imagine",
    "nano banana": "/universal/imagine",
    "lumi-girl": "/universal/zimage",
    "lumi girl": "/universal/zimage",
    "mj-video": "/video/mj/generate",
    "mj video": "/video/mj/generate",
}

# Credit costs per operation
CREDIT_COSTS = {
    "midjourney_fast": 10,
    "midjourney_relax": 5,
    "midjourney_upscale": 5,
    "flux_imagine": 6,
    "flux_upscale": 2,
    "nano_banana_imagine": 6,
    "lumi_girl_imagine": 6,
    "mj_video": 10,
    "remove_bg": 5,
    "prompt_enhance": 0,
}


def get_api_key():
    """Read the API key from the IMAGINEPRO_API_KEY environment variable."""
    key = os.environ.get("IMAGINEPRO_API_KEY", "").strip()
    if not key:
        print(
            json.dumps(
                {
                    "error": "IMAGINEPRO_API_KEY environment variable is not set. "
                    "Get your key at https://platform.imaginepro.ai/dashboard/setup"
                }
            ),
            file=sys.stderr,
        )
        sys.exit(1)
    return key


# ──────────────────────────────────────────────────────────────────────────────
# HTTP helpers (stdlib only — no requests/httpx dependency)
# ──────────────────────────────────────────────────────────────────────────────


def api_request(method, path, data=None, api_key=None):
    """
    Make an HTTP request to the ImaginePro API.

    Args:
        method: HTTP method (GET or POST).
        path: API path (e.g., "/flux/imagine"). Appended to BASE_URL.
        data: Request body as a dict (JSON-encoded for POST requests).
        api_key: Bearer token. Reads from env if not provided.

    Returns:
        Parsed JSON response as a dict.

    Raises:
        SystemExit on HTTP errors with a JSON error message to stderr.
    """
    if api_key is None:
        api_key = get_api_key()

    url = f"{BASE_URL}{path}"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    body = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8", errors="replace")
        try:
            error_json = json.loads(error_body)
        except json.JSONDecodeError:
            error_json = {"message": error_body, "statusCode": e.code}
        print(json.dumps(error_json), file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(
            json.dumps({"error": f"Connection error: {e.reason}"}), file=sys.stderr
        )
        sys.exit(1)


# ──────────────────────────────────────────────────────────────────────────────
# Core API functions
# ──────────────────────────────────────────────────────────────────────────────


def imagine(prompt, model="flux", mode="fast", n=1, ref_images=None, width=None, height=None,
            start_frame=None, end_frame=None):
    """
    Submit an image generation request.

    Args:
        prompt: Text prompt describing the desired image.
        model: One of midjourney, flux, nano-banana, lumi-girl, mj-video.
        mode: Generation speed mode — "fast" or "relax" (Midjourney only).
        n: Number of images to generate (Flux / Nano Banana).
        ref_images: List of reference image URLs (Nano Banana only).
        width: Image width in pixels (Lumi Girl only, max 1024, divisible by 8).
        height: Image height in pixels (Lumi Girl only, max 1024, divisible by 8).
        start_frame: Start frame URL (MJ Video only, required).
        end_frame: End frame URL (MJ Video only, required).

    Returns:
        Dict with messageId from the API.
    """
    model_lower = model.lower().strip()
    endpoint = MODEL_ENDPOINTS.get(model_lower)
    if not endpoint:
        print(
            json.dumps(
                {
                    "error": f"Unknown model: {model}. Available: midjourney, flux, nano-banana, lumi-girl, mj-video"
                }
            ),
            file=sys.stderr,
        )
        sys.exit(1)

    # Build request body based on model type
    if model_lower in ("midjourney", "alpha v6"):
        # Midjourney: prompt can include --relax, --ar, etc.
        full_prompt = prompt
        if mode == "relax" and "--relax" not in prompt:
            full_prompt += " --relax"
        data = {"prompt": full_prompt}

    elif model_lower == "flux":
        data = {"prompt": prompt, "n": n}

    elif model_lower in ("nano-banana", "nano banana"):
        # Build multi-modal contents array
        contents = [{"type": "text", "text": f"Image creation: {prompt}"}]
        if ref_images:
            for img_url in ref_images:
                if img_url:
                    contents.append({"type": "image", "url": img_url})
        data = {"contents": contents, "model": "nano-banana-2"}

    elif model_lower in ("lumi-girl", "lumi girl"):
        # Calculate dimensions from --ar in prompt if not explicitly provided
        w = width or 1024
        h = height or 1024
        if not width and not height:
            import re
            ar_match = re.search(r"--ar\s+(\d+):(\d+)|--aspect-ratio\s+(\d+):(\d+)", prompt, re.IGNORECASE)
            if ar_match:
                wr = int(ar_match.group(1) or ar_match.group(3))
                hr = int(ar_match.group(2) or ar_match.group(4))
                ratio = wr / hr
                if ratio >= 1:
                    w, h = 1024, int(1024 / ratio)
                else:
                    w, h = int(1024 * ratio), 1024
        # Snap to multiples of 8
        w = max(8, (min(1024, w) // 8) * 8)
        h = max(8, (min(1024, h) // 8) * 8)
        data = {"prompt": prompt, "steps": 4, "width": w, "height": h}

    elif model_lower in ("mj-video", "mj video"):
        if not start_frame or not end_frame:
            print(
                json.dumps({"error": "MJ Video requires --start-frame and --end-frame URLs."}),
                file=sys.stderr,
            )
            sys.exit(1)
        data = {
            "prompt": prompt,
            "startFrameUrl": start_frame,
            "endFrameUrl": end_frame,
            "timeout": 900,
        }

    else:
        data = {"prompt": prompt}

    return api_request("POST", endpoint, data)


def check_status(message_id):
    """
    Poll the status of a generation task.

    Args:
        message_id: The messageId returned from a generation request.

    Returns:
        Dict with status, progress, uri, images, etc.
    """
    return api_request("GET", f"/midjourney/message/{message_id}")


def wait_for_result(prompt, model="flux", timeout=300, interval=5, **kwargs):
    """
    Submit a generation request and poll until completion.

    Args:
        prompt: Text prompt.
        model: Model name.
        timeout: Max seconds to wait (default 300).
        interval: Polling interval in seconds (default 5).
        **kwargs: Additional args passed to imagine().

    Returns:
        Final status dict with uri/images on success.
    """
    result = imagine(prompt, model=model, **kwargs)
    message_id = result.get("messageId")
    if not message_id:
        return result

    start = time.time()
    while time.time() - start < timeout:
        time.sleep(interval)
        status = check_status(message_id)
        s = status.get("status", "").upper()

        if s == "DONE":
            status["messageId"] = message_id
            return status
        elif s == "FAIL":
            status["messageId"] = message_id
            return status

        # Print progress to stderr so stdout stays clean for JSON
        progress = status.get("progress", 0)
        print(f"[{int(time.time() - start)}s] Status: {s}, Progress: {progress}%", file=sys.stderr)

    return {
        "error": f"Timed out after {timeout}s",
        "messageId": message_id,
        "status": "TIMEOUT",
    }


def upscale_image(message_id=None, button="U1", image_url=None, scale=2):
    """
    Upscale an image via Midjourney button action or Flux upscale.

    For Midjourney: provide message_id and button (U1-U4, V1-V4).
    For Flux: provide image_url and scale (2-4).
    """
    if image_url:
        # Flux upscale
        return api_request("POST", "/flux/upscale", {"image": image_url, "scale": scale})
    elif message_id:
        # Midjourney button action
        return api_request(
            "POST", "/midjourney/button", {"messageId": message_id, "button": button}
        )
    else:
        print(
            json.dumps({"error": "Provide --id (Midjourney) or --image (Flux) for upscaling."}),
            file=sys.stderr,
        )
        sys.exit(1)


def remove_background(image_url):
    """Remove background from an image URL."""
    return api_request("POST", "/tools/remove-bg", {"image": image_url})


def enhance_prompt(prompt):
    """Expand a short prompt into a detailed, high-quality prompt (free)."""
    return api_request("POST", "/tools/prompt-extend", {"prompt": prompt})


def list_models():
    """Return a structured list of available models and their costs."""
    return {
        "models": [
            {
                "name": "midjourney",
                "aliases": ["alpha v6"],
                "endpoint": "/midjourney/imagine",
                "credits": {"fast": 10, "relax": 5},
                "features": ["--ar", "--style", "--chaos", "--no", "--seed", "--q", "--relax"],
                "description": "Midjourney v6 — artistic and photorealistic images",
            },
            {
                "name": "flux",
                "aliases": [],
                "endpoint": "/flux/imagine",
                "credits": {"per_image": 6},
                "features": ["batch generation (n)"],
                "description": "Flux — fast general-purpose image generation",
            },
            {
                "name": "nano-banana",
                "aliases": ["nano banana"],
                "endpoint": "/universal/imagine",
                "credits": {"per_image": 6},
                "features": ["reference images", "virtual try-on", "product mockup", "style transfer"],
                "description": "Nano Banana v2 — multi-modal generation with reference images",
            },
            {
                "name": "lumi-girl",
                "aliases": ["lumi girl"],
                "endpoint": "/universal/zimage",
                "credits": {"per_image": 6},
                "features": ["--ar", "custom width/height"],
                "description": "Lumi Girl — character portraits and stylized images",
            },
            {
                "name": "mj-video",
                "aliases": ["mj video"],
                "endpoint": "/video/mj/generate",
                "credits": {"per_video": 10},
                "features": ["start/end frame interpolation"],
                "description": "MJ Video — video generation from start and end frames",
            },
        ],
        "tools": [
            {
                "name": "flux-upscale",
                "endpoint": "/flux/upscale",
                "credits": 2,
                "description": "Upscale any image (2x-4x)",
            },
            {
                "name": "midjourney-upscale",
                "endpoint": "/midjourney/button",
                "credits": 5,
                "description": "Upscale/variant of Midjourney images (U1-U4, V1-V4)",
            },
            {
                "name": "remove-bg",
                "endpoint": "/tools/remove-bg",
                "credits": 5,
                "description": "Remove image background",
            },
            {
                "name": "prompt-enhance",
                "endpoint": "/tools/prompt-extend",
                "credits": 0,
                "description": "Expand a short prompt into a detailed prompt (free)",
            },
        ],
    }


# ──────────────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────────────


def output(data, raw_json=False):
    """Print output to stdout. If raw_json, print compact JSON; otherwise pretty-print."""
    if raw_json:
        print(json.dumps(data))
    else:
        print(json.dumps(data, indent=2))


def main():
    parser = argparse.ArgumentParser(
        description="ImaginePro AI Image Generation API CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Get your API key at: https://platform.imaginepro.ai/dashboard/setup",
    )
    parser.add_argument("--json", action="store_true", help="Output compact JSON (default is pretty-printed)")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # imagine — submit generation request
    p_imagine = subparsers.add_parser("imagine", help="Submit an image generation request")
    p_imagine.add_argument("--prompt", "-p", required=True, help="Text prompt for generation")
    p_imagine.add_argument(
        "--model", "-m", default="flux",
        choices=["midjourney", "flux", "nano-banana", "lumi-girl", "mj-video"],
        help="Model to use (default: flux)",
    )
    p_imagine.add_argument("--mode", default="fast", choices=["fast", "relax"], help="Speed mode (Midjourney only)")
    p_imagine.add_argument("--n", type=int, default=1, help="Number of images (Flux/Nano Banana)")
    p_imagine.add_argument("--ref-image", action="append", dest="ref_images", help="Reference image URL (Nano Banana, repeatable)")
    p_imagine.add_argument("--width", type=int, help="Image width (Lumi Girl, max 1024, divisible by 8)")
    p_imagine.add_argument("--height", type=int, help="Image height (Lumi Girl, max 1024, divisible by 8)")
    p_imagine.add_argument("--start-frame", help="Start frame URL (MJ Video)")
    p_imagine.add_argument("--end-frame", help="End frame URL (MJ Video)")

    # wait — submit + poll until done
    p_wait = subparsers.add_parser("wait", help="Submit and wait for result (blocking)")
    p_wait.add_argument("--prompt", "-p", required=True, help="Text prompt for generation")
    p_wait.add_argument(
        "--model", "-m", default="flux",
        choices=["midjourney", "flux", "nano-banana", "lumi-girl", "mj-video"],
        help="Model to use (default: flux)",
    )
    p_wait.add_argument("--mode", default="fast", choices=["fast", "relax"], help="Speed mode (Midjourney only)")
    p_wait.add_argument("--n", type=int, default=1, help="Number of images (Flux/Nano Banana)")
    p_wait.add_argument("--ref-image", action="append", dest="ref_images", help="Reference image URL (Nano Banana, repeatable)")
    p_wait.add_argument("--width", type=int, help="Image width (Lumi Girl)")
    p_wait.add_argument("--height", type=int, help="Image height (Lumi Girl)")
    p_wait.add_argument("--start-frame", help="Start frame URL (MJ Video)")
    p_wait.add_argument("--end-frame", help="End frame URL (MJ Video)")
    p_wait.add_argument("--timeout", type=int, default=300, help="Max wait time in seconds (default: 300)")
    p_wait.add_argument("--interval", type=int, default=5, help="Polling interval in seconds (default: 5)")

    # status — check generation status
    p_status = subparsers.add_parser("status", help="Check generation status")
    p_status.add_argument("--id", required=True, help="Message ID to check")

    # upscale — upscale an image
    p_upscale = subparsers.add_parser("upscale", help="Upscale an image")
    p_upscale.add_argument("--id", help="Original Midjourney message ID")
    p_upscale.add_argument("--button", default="U1", help="Button action: U1-U4, V1-V4 (default: U1)")
    p_upscale.add_argument("--image", help="Image URL for Flux upscale")
    p_upscale.add_argument("--scale", type=int, default=2, help="Upscale factor 2-4 (default: 2)")

    # removebg — remove background
    p_removebg = subparsers.add_parser("removebg", help="Remove image background")
    p_removebg.add_argument("--image", required=True, help="Image URL")

    # enhance — enhance/expand prompt
    p_enhance = subparsers.add_parser("enhance", help="Enhance/expand a prompt (free)")
    p_enhance.add_argument("--prompt", "-p", required=True, help="Short prompt to enhance")

    # models — list available models
    subparsers.add_parser("models", help="List available models and credit costs")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    raw = getattr(args, "json", False)

    # ── Dispatch commands ─────────────────────────────────────────────────
    if args.command == "imagine":
        result = imagine(
            args.prompt,
            model=args.model,
            mode=args.mode,
            n=args.n,
            ref_images=args.ref_images,
            width=args.width,
            height=args.height,
            start_frame=args.start_frame,
            end_frame=args.end_frame,
        )
        output(result, raw)

    elif args.command == "wait":
        result = wait_for_result(
            args.prompt,
            model=args.model,
            mode=args.mode,
            n=args.n,
            ref_images=args.ref_images,
            width=args.width,
            height=args.height,
            start_frame=args.start_frame,
            end_frame=args.end_frame,
            timeout=args.timeout,
            interval=args.interval,
        )
        output(result, raw)

    elif args.command == "status":
        result = check_status(args.id)
        output(result, raw)

    elif args.command == "upscale":
        result = upscale_image(
            message_id=args.id,
            button=args.button,
            image_url=args.image,
            scale=args.scale,
        )
        output(result, raw)

    elif args.command == "removebg":
        result = remove_background(args.image)
        output(result, raw)

    elif args.command == "enhance":
        result = enhance_prompt(args.prompt)
        output(result, raw)

    elif args.command == "models":
        result = list_models()
        output(result, raw)


if __name__ == "__main__":
    main()
```

