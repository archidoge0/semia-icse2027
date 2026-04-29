---
name: grok-imagine-video
description: xAI Grok Imagine API integration for image generation, text-to-video, image-to-video, and editing via natural language. Use when you need to generate images or videos from text prompts, edit existing images, animate static images into videos, or edit existing videos with natural language instructions. Supports conversational generation across messaging platforms with async polling, progress updates, and automatic delivery.
metadata: {"openclaw": {"requires": {"env": ["XAI_API_KEY"]}, "primaryEnv": "XAI_API_KEY"}}
---

# Grok Imagine Video

Generate videos using xAI's Grok Imagine API directly from your messaging interface.

## Setup

**Important:** You need your own xAI API key. Get it from https://console.x.ai/

For full installation instructions, see [README.md](README.md)

Quick setup:
```bash
# Set your xAI API key (YOUR key, not pre-configured)
export XAI_API_KEY="your-api-key-here"
```

## Capabilities

- **Text-to-image**: Generate images from text descriptions (up to 10 variations)
- **Image editing**: Modify images using natural language
- **Text-to-video**: Create videos from text descriptions
- **Image-to-video**: Animate static images into motion
- **Video editing**: Modify videos using natural language
- **Async generation**: Handles long-running video jobs with polling
- **Auto-delivery**: Downloads and delivers images/videos via chat

## Workflow

### 1. Image Generation

User says: "Create an image of a cyberpunk cityscape at night"

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.generate_image("A cyberpunk cityscape at night, neon lights reflecting on wet streets")
print(f"Image URL: {result}")
EOF
```

Images are generated instantly (no polling needed). Download promptly as URLs are temporary.

### 1b. Image Editing

User says: "Edit this image — make it look like a watercolor"

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.edit_image(
    image_url="https://example.com/photo.jpg",
    prompt="Make it look like a watercolor painting"
)
print(f"Edited image: {result}")
EOF
```

### 2. Text-to-Video

User says: "Generate a video of a sunset over the ocean"

```bash
# Use the Python client
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.text_to_video("A beautiful sunset over the ocean", duration=10)
print(f"Job started: {result['job_id']}")
EOF
```

### 3. Wait for Video Completion

Video generation takes 1-3 minutes. Poll with progress:

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))

def progress(response):
    print(f"Polling... {'Done!' if 'video' in response else 'Pending'}")

final = client.wait_for_completion("request-id-here", progress_callback=progress)
print(f"Video ready: {final['video']['url']}")
EOF
```

### 4. Download and Deliver

Download the completed video to the workspace:

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
output = "/data/workspace/videos/sunset.mp4"
client.download_video(final, output)  # pass the full response dict
print(f"Downloaded: {output}")
EOF
```

## Image-to-Video

Animate an image:

```python
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(api_key)
result = client.image_to_video(
    image_url="https://example.com/photo.jpg",
    prompt="Make the clouds move slowly",
    duration=10
)
```

## Video Editing

Edit an existing video:

```python
result = client.edit_video(
    video_url="https://example.com/source.mp4",
    edit_prompt="Add a warm sunset filter and slow down to 50% speed"
)
```

## Configuration

**Important:** Get your own API key from https://console.x.ai/ - do NOT use pre-configured keys.

```bash
export XAI_API_KEY="sk-..."
```

For OpenClaw integration, add to workspace `.env` or manage via gateway config.

See [README.md](README.md) for complete setup instructions.

## Error Handling

Common errors and responses:

- **Unauthorized / API key not set**: → Get your key from https://console.x.ai/ and set `export XAI_API_KEY="your-key"` - See README.md for details
- **Rate limit**: "Too many requests" → Wait and retry
- **Content policy**: "Prompt violates content policies" → Rephrase prompt
- **Timeout**: Job took too long → Reduce duration or complexity

Always wrap API calls in try/except and provide user-friendly messages.

## Best Practices

**Prompt engineering (images):**
- Be descriptive: "A collage of London landmarks in a stenciled street-art style"
- Specify style: "Watercolor painting of a mountain lake at dawn"
- Use multiple variations (`n=4`) to explore interpretations

**Prompt engineering (videos):**
- Be specific: "A golden retriever running through a sunny meadow"
- Include camera movement: "Slow pan from left to right"
- Specify lighting: "Warm golden hour lighting"

**Performance:**
- Images generate instantly — no polling needed
- Use 480p for faster video generation, 720p for higher quality
- Keep videos under 10 seconds unless essential
- Start with text-to-video, then edit if needed

**User experience:**
- Images: deliver immediately after generation
- Videos: send progress updates: "Generating video... 45% complete"
- Estimate time for videos: "This takes about 2-3 minutes"
- Confirm delivery: "Here's your image/video!"

## Limits

- Images per request: 1-10
- Video duration: 1-15 seconds
- Video resolution: 480p (default) or 720p
- Rate limit: 60 requests/minute
- Max concurrent jobs: 15

See [references/api_reference.md](references/api_reference.md) for full API documentation.

## Integration with Other Skills

- Combine with `ffmpeg-video-editor` for post-processing (trimming, concatenation, filters)
- Use `fal-ai` for additional video effects
- Integrate with `image-generation` skills for source images

## Troubleshooting

**Job stuck in "pending"**: Check API key and quota

**Video generation slow**: Try 720p instead of 1080p

**Failed jobs**: Check error_code in response; see API reference

**Download errors**: Verify video_url is accessible and has not expired

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Grok Imagine Video skill will be documented in this file.

## [1.0.3] - 2026-02-11

### Fixed
- Fixed SKILL.md frontmatter to use correct OpenClaw registry metadata format (`metadata.openclaw.requires.env` and `metadata.openclaw.primaryEnv`) so the platform properly advertises the `XAI_API_KEY` requirement — resolves credential metadata mismatch flagged by security scan
- Removed unrelated Bash permissions from `.claude/settings.local.json` (`npx next build`, `gh auth`, `git init/add/commit`, `gh repo create`) that were left over from development and unrelated to the skill's purpose

## [1.0.1] - 2026-02-11

### Fixed
- `edit_video()` in `grok_video_api.py` referenced undefined variable `prompt` instead of the `edit_prompt` parameter, causing a `NameError` when editing videos
- `SKILL.md` documented `download_video()` with a raw URL string argument instead of the expected response dict

## [1.0.0] - 2026-02-11

### Added
- Initial release of Grok Imagine Video skill
- Text-to-video generation via xAI Grok Imagine API
- Image-to-video animation with configurable motion strength
- Video editing via natural language instructions
- Async job polling with progress callbacks
- Video download utility
- Full API reference documentation

### README.md

# Grok Imagine Video & Image

[![GitHub stars](https://img.shields.io/github/stars/DevvGwardo/grok-imagine-video?style=flat&logo=github)](https://github.com/DevvGwardo/grok-imagine-video)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A Python client and [OpenClaw](https://docs.openclaw.ai) skill for generating images and videos using [xAI's Grok Imagine APIs](https://docs.x.ai/developers/model-capabilities).

## Features

- **Text-to-Image** — Generate images from text (up to 10 variations)
- **Image Editing** — Edit images with natural language instructions
- **Text-to-Video** — Generate video clips from text descriptions
- **Image-to-Video** — Animate static images into motion video
- **Video Editing** — Apply filters, speed changes, color grading, and effects
- **Async Polling** — Non-blocking job management with progress callbacks
- **OpenClaw Integration** — Drop-in skill for Discord, Telegram, and WhatsApp bots

## Quick Start

1. **Get an API key** at [console.x.ai](https://console.x.ai/)

2. **Set your key**
   ```bash
   export XAI_API_KEY="your-key-here"
   ```

3. **Run it**
   ```python
   from scripts.grok_video_api import GrokImagineVideoClient

   client = GrokImagineVideoClient(api_key="your-key")

   # Generate a video
   result = client.text_to_video("A golden retriever running through a sunny meadow", duration=10)
   final = client.wait_for_completion(result["request_id"])
   client.download_video(final, "output.mp4")
   ```

## Usage

### Image Generation

```python
result = client.generate_image(
    prompt="A collage of London landmarks in a stenciled street-art style",
    n=4,                       # 1-10 variations
    aspect_ratio="16:9",
    response_format="b64_json" # or "url" (default)
)
```

### Image Editing

```python
result = client.edit_image(
    image_url="https://example.com/photo.jpg",
    prompt="Change the sky to a dramatic sunset"
)
```

### Text-to-Video

```python
result = client.text_to_video(
    prompt="Slow pan across a cyberpunk cityscape at night",
    duration=10,          # 1-15 seconds
    aspect_ratio="16:9",  # 16:9, 9:16, 1:1, 4:3, 3:4, 3:2, 2:3
    resolution="720p"     # 480p (faster) or 720p (higher quality)
)
```

### Image-to-Video

```python
result = client.image_to_video(
    image_url="https://example.com/landscape.jpg",
    prompt="Make the clouds drift slowly across the sky",
    duration=10
)
```

### Video Editing

```python
result = client.edit_video(
    video_url="https://example.com/clip.mp4",
    edit_prompt="Add a warm sunset filter and slow down to 50% speed"
)
```

## OpenClaw Skill Installation

```bash
mkdir -p ~/.openclaw/skills
cp grok-imagine-video.skill ~/.openclaw/skills/
cd ~/.openclaw/skills && unzip grok-imagine-video.skill
openclaw gateway restart
```

Then tell your bot things like *"Generate a video of a sunset over the ocean"* or *"Edit this image — make it look like a watercolor painting"*.

## API Limits

| Constraint | Value |
|---|---|
| Images per request | 1-10 |
| Video duration | 1-15 seconds |
| Video editing input limit | 8.7 seconds |
| Video resolution | 480p or 720p |
| Rate limit | 60 requests/min |
| Concurrent jobs | 15 per account |

Image and video URLs are **temporary** — download promptly after generation.

## Prompt Tips

- **Be descriptive** — *"A collage of London landmarks in a stenciled street-art style"*
- **Specify style/lighting** — *"Watercolor painting of a mountain lake at dawn with golden hour lighting"*
- **Include camera direction** for videos — *"Slow pan from left to right over a mountain range"*
- Use `n=4` to explore image variations; use 480p for fast video iteration, 720p for finals

## Project Structure

```
grok-imagine-video/
├── scripts/
│   └── grok_video_api.py      # Python client library
├── references/
│   └── api_reference.md       # Full API documentation
├── SKILL.md                   # OpenClaw skill definition
├── CHANGELOG.md               # Version history
└── README.md
```

## Requirements

- Python 3.8+
- [`requests`](https://pypi.org/project/requests/) library
- xAI API key ([console.x.ai](https://console.x.ai/))
- [OpenClaw](https://docs.openclaw.ai) (only for chatbot integration)

## License

MIT

### references/api_reference.md

# xAI Grok Imagine API Reference

Based on:
- https://docs.x.ai/developers/model-capabilities/images/generation
- https://docs.x.ai/developers/model-capabilities/video/generation

## Base URL
```
https://api.x.ai/v1
```

## Authentication
All requests require an Authorization header with your xAI API key:
```
Authorization: Bearer YOUR_XAI_API_KEY
```

Get your API key from: https://console.x.ai/

## Endpoints

---

## Image Generation

### Generate Images

**POST** `/images/generations`

Generate one or more images from a text prompt.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `model` | string | Yes | Must be `"grok-imagine-image"` |
| `prompt` | string | Yes | Text description of desired image |
| `n` | integer | No | Number of variations (1-10). Default: 1 |
| `aspect_ratio` | string | No | `"1:1"`, `"16:9"`, `"9:16"`, `"4:3"`, `"3:4"`, `"3:2"`, `"2:3"`, `"2:1"`, `"1:2"`, `"19.5:9"`, `"9:19.5"`, `"20:9"`, `"9:20"`, or `"auto"`. Default: `"1:1"` |
| `response_format` | string | No | `"url"` for temporary URL or `"b64_json"` for base64 data. Default: `"url"` |

**Example:**
```json
{
  "model": "grok-imagine-image",
  "prompt": "A collage of London landmarks in a stenciled street-art style",
  "n": 1,
  "aspect_ratio": "16:9"
}
```

**Response:**
```json
{
  "data": [
    {
      "url": "https://...",
      "respect_moderation": true
    }
  ],
  "model": "grok-imagine-image"
}
```

### Edit Images

**POST** `/images/edits`

Edit an existing image via natural language instruction.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `model` | string | Yes | Must be `"grok-imagine-image"` |
| `prompt` | string | Yes | Natural language edit instruction |
| `image` | object | Yes | `{"url": "...", "type": "image_url"}` with a public URL or base64 data URI |
| `n` | integer | No | Number of variations (1-10). Default: 1 |
| `response_format` | string | No | `"url"` or `"b64_json"`. Default: `"url"` |

**Example:**
```json
{
  "model": "grok-imagine-image",
  "prompt": "Change the landmarks to be New York City landmarks",
  "image": {"url": "https://example.com/london.jpg", "type": "image_url"}
}
```

---

## Video Generation

### Start Video Generation

**POST** `/videos/generations`

Single endpoint for all video generation modes: text-to-video, image-to-video, and video editing. The mode is determined by which fields are provided.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `model` | string | Yes | Must be `"grok-imagine-video"` |
| `prompt` | string | Yes | Text description or edit instruction |
| `duration` | integer | No | Duration in seconds (1-15). Default: 10. Ignored for video editing. |
| `aspect_ratio` | string | No | `"16:9"`, `"9:16"`, `"1:1"`, `"4:3"`, `"3:4"`, `"3:2"`, `"2:3"`. Default: `"16:9"` for text-to-video; editing uses source dimensions. |
| `resolution` | string | No | `"480p"` or `"720p"`. Default: `"480p"`. Editing capped at 720p. |
| `image` | object | No | For image-to-video: `{"url": "..."}` with a public URL or base64 data URI |
| `video_url` | string | No | For video editing: URL of the source video |

**Mode selection:**
- Text-to-video: provide `prompt` only (no `image` or `video_url`)
- Image-to-video: provide `prompt` + `image`
- Video editing: provide `prompt` + `video_url`

**Example — Text-to-video:**
```json
{
  "model": "grok-imagine-video",
  "prompt": "A beautiful sunset over the ocean",
  "duration": 10,
  "aspect_ratio": "16:9",
  "resolution": "720p"
}
```

**Example — Image-to-video:**
```json
{
  "model": "grok-imagine-video",
  "prompt": "Make the clouds move gently",
  "image": {"url": "https://example.com/image.jpg"},
  "duration": 10
}
```

**Example — Video editing:**
```json
{
  "model": "grok-imagine-video",
  "prompt": "Add a warm sunset filter and slow down the motion",
  "video_url": "https://example.com/video.mp4"
}
```

**Response:**
```json
{
  "request_id": "d97415a1-5796-b7ec-379f-4e6819e08fdf"
}
```

### Check Generation Status

**GET** `/videos/{request_id}`

Poll this endpoint to check if your video is ready.

**Response (pending):**
```json
{
  "status": "pending",
  "model": "grok-imagine-video"
}
```

**Response (done):**
```json
{
  "status": "done",
  "video": {
    "url": "https://vidgen.x.ai/.../video.mp4",
    "duration": 8,
    "respect_moderation": true
  },
  "model": "grok-imagine-video"
}
```

**Response (expired):**
```json
{
  "status": "expired",
  "model": "grok-imagine-video"
}
```

**Status values:**
- `pending`: Job is queued or processing
- `done`: Video is ready — download promptly as URLs are temporary
- `expired`: Request has expired

## Error Codes

| Code | Description |
|------|-------------|
| `unauthorized` | Invalid or missing API key |
| `rate_limit_exceeded` | Too many requests (60/min) |
| `invalid_prompt` | Prompt format or content is invalid |
| `content_policy_violation` | Prompt violates content policies |
| `invalid_image_url` | Image URL is inaccessible or invalid |
| `invalid_video_url` | Video URL is inaccessible or invalid |
| `invalid_parameters` | One or more parameters are out of range |
| `internal_error` | Server-side error |

## Rate Limits

- 60 requests per minute per API key
- Max 15 concurrent jobs per account

## Key Constraints

### Images
- Maximum 10 images per request
- Image URLs are temporary — download promptly after generation
- Image editing charges for both input and output images
- All images subject to content moderation

### Videos
- Text/image-to-video duration: 1-15 seconds
- Video editing: max 8.7 seconds input video
- Video editing output matches source aspect ratio and resolution (capped at 720p)
- Video URLs are temporary — download promptly after generation
- All videos subject to content moderation

## Content Policy

The API rejects prompts containing:
- Explicit sexual content
- Hate speech or harassment
- Violence or gore
- Illegal activities
- Copyrighted material

## Image Specifications

### Supported Aspect Ratios
- 1:1: Square (default)
- 16:9, 9:16: Landscape/Portrait
- 4:3, 3:4, 3:2, 2:3: Standard ratios
- 2:1, 1:2: Wide/Tall
- 19.5:9, 9:19.5, 20:9, 9:20: Ultra-wide/tall
- auto: Automatic selection

### Output Formats
- URL: Temporary download link (default)
- b64_json: Base64-encoded image data

---

## Video Specifications

### Supported Resolutions
- 480p (default, faster generation)
- 720p (higher quality)

### Aspect Ratios
- 16:9: Landscape (default for text-to-video)
- 9:16: Portrait
- 1:1: Square
- 4:3, 3:4, 3:2, 2:3: Additional ratios

### Duration Range
- Minimum: 1 second
- Maximum: 15 seconds
- Recommended: 5-10 seconds

### File Formats
- Output: MP4 (H.264 codec, AAC audio)
- Audio: Auto-generated with dialogue, ambience, and SFX


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "devvgwardo",
  "slug": "grok-imagine-video",
  "displayName": "Grok Imagine Video Generation",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770911599741,
    "commit": "https://github.com/openclaw/skills/commit/69d050c4c2fe34f1336f9eb60d5291ce405beb66"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770854352880,
      "commit": "https://github.com/openclaw/skills/commit/b8a9b4fe19bb17e1c07725aa6efbcd2ea6b6ad99"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770852721926,
      "commit": "https://github.com/openclaw/skills/commit/258683c79b7aff6aa04d887f7403f716107c22ea"
    }
  ]
}
```

### scripts/grok_video_api.py

```python
#!/usr/bin/env python3
"""
xAI Grok Imagine Video API Client
Handles text-to-video, image-to-video, and video editing via natural language.
"""

import requests
import time
import json
import os
from typing import Optional, Dict, Any


class GrokImagineVideoClient:
    """Client for interacting with xAI Grok Imagine Video API."""

    def __init__(self, api_key: str, base_url: str = "https://api.x.ai/v1"):
        """
        Initialize the client.

        Args:
            api_key: xAI API key from environment or config
            base_url: API base URL (default: https://api.x.ai/v1)
        """
        self.api_key = api_key
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

    def text_to_video(
        self,
        prompt: str,
        duration: int = 10,
        aspect_ratio: str = "16:9",
        resolution: str = "480p"
    ) -> Dict[str, Any]:
        """
        Generate video from text prompt.

        Args:
            prompt: Text description of the video to generate
            duration: Video duration in seconds (1-15)
            aspect_ratio: Aspect ratio (16:9, 9:16, 1:1, 4:3, 3:4, 3:2, 2:3)
            resolution: Resolution (480p, 720p)

        Returns:
            API response with request_id
        """
        url = f"{self.base_url}/videos/generations"
        payload = {
            "model": "grok-imagine-video",
            "prompt": prompt,
            "duration": duration,
            "aspect_ratio": aspect_ratio,
            "resolution": resolution
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()

    def image_to_video(
        self,
        image_url: str,
        prompt: str = "",
        duration: int = 10
    ) -> Dict[str, Any]:
        """
        Animate a static image into video.

        Args:
            image_url: Public URL of the source image OR base64 data URI
            prompt: Optional text prompt to guide animation
            duration: Video duration in seconds (1-15)

        Returns:
            API response with request_id
        """
        url = f"{self.base_url}/videos/generations"
        payload = {
            "model": "grok-imagine-video",
            "prompt": prompt,
            "image": {"url": image_url},
            "duration": duration
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()

    def edit_video(
        self,
        video_url: str,
        edit_prompt: str
    ) -> Dict[str, Any]:
        """
        Edit an existing video via natural language instruction.

        Args:
            video_url: Public URL of the source video
            edit_prompt: Natural language instruction for the edit

        Returns:
            API response with request_id
        """
        url = f"{self.base_url}/videos/generations"
        payload = {
            "model": "grok-imagine-video",
            "prompt": edit_prompt,
            "video_url": video_url
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()

    def generate_image(
        self,
        prompt: str,
        n: int = 1,
        aspect_ratio: str = "1:1",
        response_format: str = "url"
    ) -> Dict[str, Any]:
        """
        Generate images from a text prompt.

        Args:
            prompt: Text description of the image to generate
            n: Number of image variations (1-10)
            aspect_ratio: Aspect ratio (1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, etc.)
            response_format: "url" for temporary URL or "b64_json" for base64 data

        Returns:
            API response with image URL(s) or base64 data
        """
        url = f"{self.base_url}/images/generations"
        payload = {
            "model": "grok-imagine-image",
            "prompt": prompt,
            "n": n,
            "aspect_ratio": aspect_ratio,
            "response_format": response_format
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()

    def edit_image(
        self,
        image_url: str,
        prompt: str,
        n: int = 1,
        response_format: str = "url"
    ) -> Dict[str, Any]:
        """
        Edit an existing image via natural language instruction.

        Args:
            image_url: Public URL or base64 data URI of the source image
            prompt: Natural language instruction for the edit
            n: Number of variations (1-10)
            response_format: "url" for temporary URL or "b64_json" for base64 data

        Returns:
            API response with edited image URL(s) or base64 data
        """
        url = f"{self.base_url}/images/edits"
        payload = {
            "model": "grok-imagine-image",
            "prompt": prompt,
            "image": {"url": image_url, "type": "image_url"},
            "n": n,
            "response_format": response_format
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        return response.json()

    def download_image(self, image_url: str, output_path: str) -> str:
        """
        Download a generated image file.

        Args:
            image_url: URL of the generated image
            output_path: Local path to save the image

        Returns:
            Path to the downloaded file
        """
        response = requests.get(image_url, stream=True)
        response.raise_for_status()

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return output_path

    def get_job_status(self, request_id: str) -> Dict[str, Any]:
        """
        Check the status of a video generation request.

        Args:
            request_id: The request ID from the initial generation request

        Returns:
            Job status with fields: status (if pending), video (if done)
        """
        url = f"{self.base_url}/videos/{request_id}"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def wait_for_completion(
        self,
        request_id: str,
        poll_interval: int = 10,
        timeout: int = 600,
        progress_callback: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Poll job status until completion or timeout.

        Args:
            request_id: The request ID to poll
            poll_interval: Seconds between status checks
            timeout: Maximum seconds to wait
            progress_callback: Optional function called with progress updates

        Returns:
            Final response with video_url if successful

        Raises:
            TimeoutError: If job doesn't complete within timeout
        """
        start_time = time.time()

        while time.time() - start_time < timeout:
            response = self.get_job_status(request_id)

            if progress_callback:
                progress_callback(response)

            # Check if video is done (response has video object)
            if "video" in response and response.get("video", {}).get("url"):
                return response

            # If not done, wait and retry
            time.sleep(poll_interval)

        raise TimeoutError(f"Request {request_id} timed out after {timeout} seconds")

    def download_video(self, response_data: Dict[str, Any], output_path: str) -> str:
        """
        Download a completed video file.

        Args:
            response_data: Response from get_job_status (contains video.url)
            output_path: Local path to save the video

        Returns:
            Path to the downloaded file
        """
        video_url = response_data.get("video", {}).get("url")
        if not video_url:
            raise ValueError("No video URL in response")

        response = requests.get(video_url, stream=True)
        response.raise_for_status()

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        return output_path


def main():
    """Example usage."""
    api_key = os.getenv("XAI_API_KEY")
    if not api_key:
        print("Error: XAI_API_KEY environment variable not set")
        return 1

    client = GrokImagineVideoClient(api_key)

    # Choose mode:
    # 1. Text-to-video
    # 2. Image-to-video
    # 3. Video editing

    mode = "text"  # Change to "image" or "edit" for other modes

    if mode == "text":
        # Example: Text-to-video
        print("Starting text-to-video generation...")
        result = client.text_to_video("A beautiful sunset over the ocean", duration=10)
        request_id = result.get("request_id")
        print(f"Job started: {request_id}")

    elif mode == "image":
        # Example: Image-to-video
        print("Starting image-to-video generation...")
        result = client.image_to_video(
            image_url="https://example.com/landscape.jpg",
            prompt="Animate the clouds and add gentle wind",
            duration=10
        )
        request_id = result.get("request_id")
        print(f"Job started: {request_id}")

    elif mode == "edit":
        # Example: Video editing
        print("Starting video edit...")
        result = client.edit_video(
            video_url="https://example.com/source.mp4",
            edit_prompt="Add a warm sunset filter"
        )
        request_id = result.get("request_id")
        print(f"Job started: {request_id}")

    # Wait for completion
    print("Waiting for completion...")
    final_response = client.wait_for_completion(
        request_id,
        progress_callback=lambda r: print(f"Polling... {'Done!' if 'video' in r else 'Pending'}")
    )

    video_url = final_response.get("video", {}).get("url")
    print(f"Video ready: {video_url}")

    # Download
    output_path = "/tmp/video_output.mp4"
    client.download_video(final_response, output_path)
    print(f"Downloaded to: {output_path}")

    return 0


if __name__ == "__main__":
    exit(main())
```

