---
name: venice-api-kit
description: Complete Venice AI API toolkit - image generation, video, audio, embeddings, transcription, characters, models, and admin functions. Privacy-focused inference with zero data retention.
homepage: https://venice.ai
metadata:
  {
    "openclaw":
      {
        "emoji": "🏛️",
        "requires": { "bins": ["uv", "python3"], "env": ["VENICE_API_KEY"] },
        "primaryEnv": "VENICE_API_KEY",
        "install":
          [
            {
              "id": "uv-brew",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uv"],
              "label": "Install uv (brew)",
            },
            {
              "id": "python-brew",
              "kind": "brew",
              "formula": "python@3.12",
              "bins": ["python3"],
              "label": "Install Python 3.12 (brew)",
            },
            {
              "id": "httpx-pip",
              "kind": "pip",
              "package": "httpx",
              "label": "Install httpx (pip)",
            },
          ],
      },
  }
---

# Venice API Kit

Complete toolkit for the entire Venice AI API. Includes all inference endpoints (image, video, audio, embeddings), discovery tools (models, characters), and admin functions (billing, usage, API keys).

**API Base URL:** `https://api.venice.ai/api/v1`
**Documentation:** [docs.venice.ai](https://docs.venice.ai)

## Setup

1. Get your API key from [venice.ai](https://venice.ai) → Settings → API Keys
2. Set the environment variable:

```bash
export VENICE_API_KEY="your_api_key_here"
```

Or configure in `~/.openclaw/openclaw.json`:

```json5
{
  skills: {
    entries: {
      "venice-api-kit": {
        apiKey: "your_api_key_here"
      }
    }
  }
}
```

---

## Image Generation

Generate images using Venice's image models. Returns base64 image data.

```bash
uv run {baseDir}/scripts/image_generate.py --prompt "a serene mountain landscape at sunset"
```

**Options:**

- `--prompt` (required): Description of the image (max 7500 chars, model-dependent)
- `--output`: Output filename (default: auto-generated timestamp)
- `--model`: Model ID (default: `flux-2-max`)
- `--size`: Image size: `1024x1024`, `1536x1024`, `1024x1536`, `1792x1024`, `1024x1792` (default: `1024x1024`)
- `--style-id`: Style preset ID (use `--list-styles` to see available)
- `--negative-prompt`: What to avoid in the image
- `--seed`: Seed for reproducible generation

**List available styles:**

```bash
uv run {baseDir}/scripts/image_generate.py --list-styles
```

---

## Image Upscaling

Upscale images 1-4x with optional AI enhancement. Returns binary PNG.

```bash
uv run {baseDir}/scripts/image_upscale.py --image input.png --scale 2
```

**Options:**

- `--image` (required): Input image path or URL
- `--output`: Output filename (default: `upscaled-{timestamp}.png`)
- `--scale`: Scale factor 1-4 (default: `2`). Scale of 1 requires `--enhance`
- `--enhance`: Enable AI enhancement during upscaling
- `--enhance-creativity`: How much AI can change (0-1, higher = more creative)
- `--enhance-prompt`: Style to apply (e.g., "gold", "marble", "cinematic")
- `--replication`: Preserve original lines/noise (0-1, higher = less hallucination)

**Example with enhancement:**

```bash
uv run {baseDir}/scripts/image_upscale.py --image photo.png --scale 2 --enhance --enhance-prompt "cinematic lighting"
```

---

## Image Editing

Edit images with AI using text prompts. Returns binary PNG.

```bash
uv run {baseDir}/scripts/image_edit.py --image photo.png --prompt "add sunglasses"
```

**Options:**

- `--image` (required): Input image path or URL
- `--prompt` (required): Edit instructions (e.g., "remove the tree", "change sky to sunset")
- `--output`: Output filename (default: `edited-{timestamp}.png`)
- `--model`: Edit model (default: `qwen-edit`). Available: `qwen-edit`, `flux-2-max-edit`, `gpt-image-1-5-edit`, `nano-banana-pro-edit`, `seedream-v4-edit`
- `--aspect-ratio`: Output aspect ratio: `auto`, `1:1`, `3:2`, `16:9`, `21:9`, `9:16`, `2:3`, `3:4`

---

## Background Removal

Remove backgrounds from images. Returns binary PNG with transparency.

```bash
uv run {baseDir}/scripts/image_background_remove.py --image photo.png
```

**Options:**

- `--image` (required): Input image path or URL
- `--output`: Output filename (default: `no-background-{timestamp}.png`)

---

## Text-to-Speech

Convert text to speech with multiple voices and formats. Returns binary audio.

```bash
uv run {baseDir}/scripts/audio_speech.py --text "Hello, welcome to Venice AI"
```

**Options:**

- `--text` (required): Text to convert (max 4096 characters)
- `--output`: Output filename (default: `speech-{timestamp}.{format}`)
- `--voice`: Voice ID (default: `af_nicole`)
- `--model`: TTS model (default: `tts-kokoro`)
- `--speed`: Speed multiplier 0.25-4.0 (default: `1.0`)
- `--format`: Audio format: `mp3`, `opus`, `aac`, `flac`, `wav`, `pcm` (default: `mp3`)
- `--streaming`: Stream audio sentence by sentence

**Available voices:**

- American Female: `af_alloy`, `af_aoede`, `af_bella`, `af_heart`, `af_jadzia`, `af_jessica`, `af_kore`, `af_nicole`, `af_nova`, `af_river`, `af_sarah`, `af_sky`
- American Male: `am_adam`, `am_echo`, `am_eric`
- British Female: `bf_emma`, `bf_isabella`, `bf_alice`
- British Male: `bm_george`, `bm_lewis`, `bm_daniel`

---

## Audio Transcription

Transcribe audio files to text using Whisper-based speech recognition.

```bash
uv run {baseDir}/scripts/transcribe.py --file audio.mp3
```

**Options:**

- `--file` (required): Audio file to transcribe (WAV, MP3, FLAC, M4A, AAC)
- `--output`: Save transcription to file
- `--model`: ASR model (default: `openai/whisper-large-v3`)
- `--format`: Output format: `json` or `text` (default: `json`)
- `--timestamps`: Include word/segment timestamps
- `--language`: Language hint (ISO 639-1: en, es, fr, etc.)

---

## Embeddings

Generate vector embeddings for RAG applications.

```bash
uv run {baseDir}/scripts/embeddings.py --text "Your text to embed"
```

**Options:**

- `--text`: Text to embed (use this OR `--file`)
- `--file`: Read text from file
- `--output`: Save embeddings to JSON file
- `--model`: Embedding model (default: `text-embedding-3-small`)

---

## Video Generation

Generate videos from text prompts. Some models require a reference image. Async with polling.

**Text-to-video:**

```bash
uv run {baseDir}/scripts/video_generate.py --prompt "a cat playing piano"
```

**Image-to-video (requires reference image):**

```bash
uv run {baseDir}/scripts/video_generate.py --prompt "a cat playing piano" --image reference.png
```

**Options:**

- `--prompt` (required): Video description (max 2500 characters)
- `--image`: Reference image (path or URL) - required for image-to-video models
- `--output`: Output filename (default: `venice-video-{timestamp}.mp4`)
- `--model`: Video model (default: `wan-2.6-image-to-video`). Also: `wan-2.6-text-to-video`, `wan-2.6-flash-image-to-video`
- `--duration`: Video duration: `5s` or `10s` (default: `5s`)
- `--resolution`: Resolution: `480p`, `720p`, `1080p` (default: `720p`)
- `--aspect-ratio`: Aspect ratio (e.g., `16:9`, `9:16`, `1:1`)
- `--negative-prompt`: What to avoid in the video
- `--max-wait`: Max seconds to wait for completion (default: `600`)

---

## Models Explorer

List and explore all available Venice AI models. No API key required.

```bash
uv run {baseDir}/scripts/models.py
```

**Options:**

- `--type`: Filter by type: `all`, `text`, `image`, `video`, `tts`, `asr`, `embedding`, `code`, `upscale`, `inpaint` (default: `all`)
- `--format`: Output format: `table`, `json`, `names` (default: `table`)
- `--output`: Save to file

**Examples:**

```bash
uv run {baseDir}/scripts/models.py --type image
uv run {baseDir}/scripts/models.py --format json --output models.json
```

---

## Characters Browser

Browse and discover Venice AI character personas.

```bash
uv run {baseDir}/scripts/characters.py
```

**Options:**

- `--search`: Search by name or description
- `--tag`: Filter by tag
- `--limit`: Max results (default: 20)
- `--format`: Output format: `table`, `json`, `list` (default: `table`)
- `--output`: Save to file

**Examples:**

```bash
uv run {baseDir}/scripts/characters.py --search "coding"
uv run {baseDir}/scripts/characters.py --tag "assistant" --format json
```

---

## Admin: Check Balance

Check your DIEM and USD balances. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/balance.py
```

Shows current balance, consumption currency, and DIEM epoch allocation.

---

## Admin: Usage History

View detailed usage history with filtering. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/usage.py
```

**Options:**

- `--currency`: Filter by currency: `DIEM`, `USD`, `VCU` (default: `DIEM`)
- `--start-date`: Start date (ISO format: 2024-01-01)
- `--end-date`: End date (ISO format: 2024-12-31)
- `--limit`: Results per page, max 200 (default: 50)
- `--page`: Page number (default: 1)
- `--sort`: Sort order: `asc`, `desc` (default: `desc`)
- `--format`: Output format: `json`, `csv` (default: `json`)
- `--output`: Save to file

**Examples:**

```bash
uv run {baseDir}/scripts/usage.py --currency USD --limit 100
uv run {baseDir}/scripts/usage.py --start-date 2024-01-01 --format csv --output usage.csv
```

---

## Admin: List API Keys

List all your API keys with metadata. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/api_keys_list.py
```

Shows key ID, name, type, creation date, last used date, and rate limits.

---

## Admin: Get API Key Details

Get detailed information for a specific API key. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/api_key_get.py --id "key_abc123"
```

**Options:**

- `--id` (required): API key ID to get details for

---

## Admin: Create API Key

Create a new API key. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/api_key_create.py --name "My New Key"
```

**Options:**

- `--name` (required): Name for the new API key
- `--type`: Key type: `INFERENCE` (default) or `ADMIN`

**Important:** The full key is only shown once on creation. Save it immediately.

---

## Admin: Update API Key

Update an existing API key's settings. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/api_key_update.py --id "key_abc123" --name "New Name"
```

**Options:**

- `--id` (required): API key ID to update
- `--name`: New name for the key

---

## Admin: Delete API Key

Delete an API key. This action is **irreversible**. **Requires Admin API key.**

```bash
uv run {baseDir}/scripts/api_key_delete.py --id "key_abc123" --force
```

**Options:**

- `--id` (required): API key ID to delete
- `--force` (required): Confirm deletion

---

## Rate Limits

Get current rate limits and balance information.

```bash
uv run {baseDir}/scripts/rate_limits.py
```

Shows requests/minute, tokens/minute, tokens/day limits and current usage.

---

## Runtime Note

This skill uses `uv run` which automatically installs Python dependencies (httpx) via [PEP 723](https://peps.python.org/pep-0723/) inline script metadata. No manual Python package installation required - `uv` handles everything.

---

## Security Notes

- **Privacy:** All inference is private—no logging, no training on your data
- **API Key:** Store securely, never commit to version control
- **Admin vs Inference Keys:** Admin keys can access billing/usage—use inference keys for everyday work
- **Data:** Venice does not retain request/response data
- **Trust:** Verify you trust Venice.ai before sending sensitive data

## API Reference

| Endpoint | Description | Response |
|----------|-------------|----------|
| `/image/generate` | Full image generation | JSON with base64 images |
| `/images/generations` | OpenAI-compatible generation | JSON with base64 |
| `/image/upscale` | Image upscaling with enhancement | Binary PNG |
| `/image/edit` | AI image editing | Binary PNG |
| `/image/background-remove` | Background removal | Binary PNG (transparent) |
| `/audio/speech` | Text-to-speech | Binary audio |
| `/audio/transcriptions` | Speech-to-text | JSON with text |
| `/embeddings` | Vector embeddings | JSON |
| `/video/queue` | Queue video generation | JSON with queue_id |
| `/video/retrieve` | Retrieve completed video | Binary MP4 or JSON status |
| `/models` | List available models | JSON |
| `/characters` | List character personas | JSON |
| `/billing/balance` | Check account balance | JSON (Admin key) |
| `/billing/usage` | View usage history | JSON (Admin key) |
| `/api_keys` | List API keys | JSON (Admin key) |
| `/api_keys/{id}` | Get/Update/Delete API key | JSON (Admin key) |
| `/api_keys/rate_limits` | Get rate limits & balances | JSON |

Full API docs: [docs.venice.ai](https://docs.venice.ai)

## [Additional Markdown]

### README.md

# Venice AI Skill for OpenClaw

A comprehensive skill that adds Venice.ai's extended API capabilities to OpenClaw:

- **Image Generation** - Generate images with multiple models and styles
- **Image Upscaling** - 2x or 4x image upscaling
- **Image Editing** - AI-powered image editing with text prompts
- **Background Removal** - Remove backgrounds from images
- **Text-to-Speech** - 60+ voices for speech synthesis  
- **Embeddings** - Vector embeddings for RAG applications
- **Video Generation** - Text-to-video generation

All with Venice.ai's privacy-focused inference (no logging, no data retention).

## Publishing to ClawHub

### Prerequisites

1. A GitHub account (at least 1 week old)
2. Venice AI API key from [venice.ai](https://venice.ai)

### Steps

1. **Install the ClawHub CLI:**

```bash
npm i -g clawhub
```

2. **Login to ClawHub:**

```bash
clawhub login
```

This opens a browser for GitHub OAuth.

3. **Publish the skill:**

```bash
cd "C:\Users\sabri\OneDrive\Trabalho\venice\interface-outerface\venice-aiskill"

clawhub publish . \
  --slug venice-ai-extended \
  --name "Venice AI Extended" \
  --version 1.0.0 \
  --changelog "Initial release: image generation/editing/upscaling, background removal, TTS, embeddings, video generation" \
  --tags latest
```

4. **Verify on ClawHub:**

Visit [clawhub.ai](https://clawhub.ai) to see your published skill.

## Local Testing

To test the skill locally with OpenClaw before publishing:

1. Copy the `venice-aiskill` folder to `~/.openclaw/skills/venice-ai/` or your workspace `skills/` folder:

```bash
# On macOS/Linux
cp -r venice-aiskill ~/.openclaw/skills/venice-ai

# On Windows (PowerShell)
Copy-Item -Recurse venice-aiskill $env:USERPROFILE\.openclaw\skills\venice-ai
```

2. Set your API key:

```bash
export VENICE_API_KEY="your_api_key_here"
```

3. Start a new OpenClaw session - the skill will be automatically loaded

## Files

```
venice-aiskill/
├── SKILL.md                           # Main skill definition
├── README.md                          # This file
└── scripts/
    ├── image_generate.py              # Image generation
    ├── image_upscale.py               # Image upscaling (2x/4x)
    ├── image_edit.py                  # AI image editing
    ├── image_background_remove.py     # Background removal
    ├── audio_speech.py                # Text-to-speech
    ├── embeddings.py                  # Vector embeddings
    └── video_generate.py              # Video generation
```

## API Endpoints Used

All scripts use the official Venice.ai API (`https://api.venice.ai/api/v1`):

| Script | Endpoint | Description |
|--------|----------|-------------|
| `image_generate.py` | `/image/generate` | Full image generation |
| `image_upscale.py` | `/image/upscale` | Image upscaling |
| `image_edit.py` | `/image/edit` | AI image editing |
| `image_background_remove.py` | `/image/background-remove` | Background removal |
| `audio_speech.py` | `/audio/speech` | Text-to-speech |
| `embeddings.py` | `/embeddings` | Vector embeddings |
| `video_generate.py` | `/video/queue`, `/video/retrieve` | Video generation |

## Security Notes

- **API Key**: Store securely in environment variables, never commit to version control
- **Privacy**: Venice.ai does not log or retain request/response data
- **Trust**: Verify you trust Venice.ai before sending sensitive data
- **Scope**: This skill only requests `VENICE_API_KEY` - no additional permissions

## Comparison to Existing ClawHub Skills

This skill is designed to complement the existing `venice-ai` skill at [clawhub.ai/jonisjongithub/venice-ai](https://clawhub.ai/jonisjongithub/venice-ai) by providing:

1. **Updated endpoints** matching Venice.ai's current API (as of Feb 2026)
2. **Additional capabilities** (video generation, background removal, image editing)
3. **Cleaner script organization** with consistent naming conventions
4. **Better error handling** and status reporting

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sabrinaaquino",
  "slug": "venice-api-kit",
  "displayName": "Venice API Kit",
  "latest": {
    "version": "2.0.2",
    "publishedAt": 1771617459772,
    "commit": "https://github.com/openclaw/skills/commit/c08d8e3965100cecbd59e90b93d22a4e9d075500"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771549796236,
      "commit": "https://github.com/openclaw/skills/commit/267e6911943dd6961f87c9a12f9167bf121e69c2"
    }
  ]
}
```

### scripts/api_key_create.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Create API Key

Create a new API key.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

VALID_KEY_TYPES = ["INFERENCE", "ADMIN"]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def create_api_key(
    name: str,
    key_type: str = "INFERENCE",
) -> dict:
    """Create a new API key."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "name": name,
        "apiKeyType": key_type,
    }

    print(f"Creating {key_type} API key: {name}...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/api_keys",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            
            print("\n" + "=" * 60, file=sys.stderr)
            print("NEW API KEY CREATED", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            
            print(f"\nID: {data.get('id', 'unknown')}", file=sys.stderr)
            print(f"Name: {data.get('name', 'Unnamed')}", file=sys.stderr)
            print(f"Type: {data.get('apiKeyType', 'unknown')}", file=sys.stderr)
            
            # The full key is only shown once on creation
            full_key = data.get("key")
            if full_key:
                print(f"\n⚠️  SAVE THIS KEY - IT WILL NOT BE SHOWN AGAIN:", file=sys.stderr)
                print(f"\n    {full_key}\n", file=sys.stderr)
            
            print("=" * 60 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2, default=str))
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        elif e.response.status_code == 400:
            print("Error: Invalid request. Check key name and type.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Create a new Venice AI API key"
    )
    parser.add_argument(
        "--name", "-n",
        required=True,
        help="Name for the new API key"
    )
    parser.add_argument(
        "--type", "-t",
        dest="key_type",
        choices=VALID_KEY_TYPES,
        default="INFERENCE",
        help="Key type: INFERENCE (default) or ADMIN"
    )

    args = parser.parse_args()
    
    create_api_key(
        name=args.name,
        key_type=args.key_type,
    )


if __name__ == "__main__":
    main()
```

### scripts/api_key_delete.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Delete API Key

Delete an API key. This action is irreversible.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import argparse
import os
import sys

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def delete_api_key(key_id: str, force: bool = False) -> bool:
    """Delete an API key."""
    api_key = get_api_key()

    if not force:
        print(f"\n⚠️  WARNING: You are about to delete API key: {key_id}", file=sys.stderr)
        print("This action is IRREVERSIBLE.", file=sys.stderr)
        print("\nUse --force to confirm deletion.\n", file=sys.stderr)
        sys.exit(1)

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print(f"Deleting API key: {key_id}...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.delete(
                f"{VENICE_BASE_URL}/api_keys/{key_id}",
                headers=headers
            )
            response.raise_for_status()
            
            print("\n" + "=" * 60, file=sys.stderr)
            print("API KEY DELETED", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            print(f"\n✓ Successfully deleted key: {key_id}", file=sys.stderr)
            print("\n" + "=" * 60 + "\n", file=sys.stderr)
            
            return True

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        elif e.response.status_code == 404:
            print(f"Error: API key not found: {key_id}", file=sys.stderr)
        elif e.response.status_code == 400:
            print("Error: Cannot delete this key. It may be protected or in use.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Delete a Venice AI API key (irreversible)"
    )
    parser.add_argument(
        "--id", "-i",
        required=True,
        help="API key ID to delete"
    )
    parser.add_argument(
        "--force", "-f",
        action="store_true",
        help="Confirm deletion (required)"
    )

    args = parser.parse_args()
    delete_api_key(args.id, args.force)


if __name__ == "__main__":
    main()
```

### scripts/api_key_get.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Get API Key Details

Get details for a specific API key.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys
from datetime import datetime

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def format_date(date_str: str | None) -> str:
    """Format ISO date string for display."""
    if not date_str:
        return "Never"
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return date_str


def get_key_details(key_id: str) -> dict:
    """Get details for a specific API key."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print(f"Fetching details for key: {key_id}...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/api_keys/{key_id}",
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            
            print("\n" + "=" * 60, file=sys.stderr)
            print("API KEY DETAILS", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            
            print(f"\nID: {data.get('id', 'unknown')}", file=sys.stderr)
            print(f"Name: {data.get('name', 'Unnamed')}", file=sys.stderr)
            print(f"Type: {data.get('apiKeyType', 'unknown')}", file=sys.stderr)
            
            key_prefix = data.get("keyPrefix", "")
            if key_prefix:
                print(f"Key Prefix: {key_prefix}...", file=sys.stderr)
            
            print(f"Created: {format_date(data.get('createdAt'))}", file=sys.stderr)
            print(f"Last Used: {format_date(data.get('lastUsedAt'))}", file=sys.stderr)
            
            rate_limits = data.get("rateLimits")
            if rate_limits:
                print(f"\nRate Limits:", file=sys.stderr)
                for key, value in rate_limits.items():
                    print(f"  • {key}: {value}", file=sys.stderr)
            
            print("\n" + "=" * 60 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2, default=str))
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        elif e.response.status_code == 404:
            print(f"Error: API key not found: {key_id}", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Get details for a specific Venice AI API key"
    )
    parser.add_argument(
        "--id", "-i",
        required=True,
        help="API key ID to get details for"
    )

    args = parser.parse_args()
    get_key_details(args.id)


if __name__ == "__main__":
    main()
```

### scripts/api_key_update.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Update API Key

Update an existing API key's settings.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def update_api_key(
    key_id: str,
    name: str | None = None,
) -> dict:
    """Update an API key."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {}
    if name:
        payload["name"] = name

    if not payload:
        print("Error: No updates specified. Use --name to update the key name.", file=sys.stderr)
        sys.exit(1)

    print(f"Updating API key: {key_id}...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.patch(
                f"{VENICE_BASE_URL}/api_keys/{key_id}",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            
            print("\n" + "=" * 60, file=sys.stderr)
            print("API KEY UPDATED", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            
            print(f"\nID: {data.get('id', 'unknown')}", file=sys.stderr)
            print(f"Name: {data.get('name', 'Unnamed')}", file=sys.stderr)
            print(f"Type: {data.get('apiKeyType', 'unknown')}", file=sys.stderr)
            
            print("\n" + "=" * 60 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2, default=str))
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        elif e.response.status_code == 404:
            print(f"Error: API key not found: {key_id}", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Update a Venice AI API key"
    )
    parser.add_argument(
        "--id", "-i",
        required=True,
        help="API key ID to update"
    )
    parser.add_argument(
        "--name", "-n",
        help="New name for the API key"
    )

    args = parser.parse_args()
    
    update_api_key(
        key_id=args.id,
        name=args.name,
    )


if __name__ == "__main__":
    main()
```

### scripts/api_keys_list.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI API Keys List

List all your API keys.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import json
import os
import sys
from datetime import datetime

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def format_date(date_str: str | None) -> str:
    """Format ISO date string for display."""
    if not date_str:
        return "Never"
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M")
    except Exception:
        return date_str


def list_api_keys() -> list:
    """List all API keys."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print("Fetching API keys...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/api_keys",
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            keys = data.get("data", [])
            
            print("\n" + "=" * 70, file=sys.stderr)
            print("VENICE AI API KEYS", file=sys.stderr)
            print("=" * 70, file=sys.stderr)
            
            if not keys:
                print("\nNo API keys found.", file=sys.stderr)
            else:
                print(f"\nFound {len(keys)} API key(s):\n", file=sys.stderr)
                
                for i, key in enumerate(keys, 1):
                    key_id = key.get("id", "unknown")
                    name = key.get("name", "Unnamed")
                    key_type = key.get("apiKeyType", "unknown")
                    created = format_date(key.get("createdAt"))
                    last_used = format_date(key.get("lastUsedAt"))
                    
                    key_prefix = key.get("keyPrefix", "")
                    if key_prefix:
                        masked_key = f"{key_prefix}..."
                    else:
                        masked_key = "***"
                    
                    print(f"[{i}] {name}", file=sys.stderr)
                    print(f"    ID: {key_id}", file=sys.stderr)
                    print(f"    Type: {key_type}", file=sys.stderr)
                    print(f"    Key: {masked_key}", file=sys.stderr)
                    print(f"    Created: {created}", file=sys.stderr)
                    print(f"    Last Used: {last_used}", file=sys.stderr)
                    
                    rate_limits = key.get("rateLimits")
                    if rate_limits:
                        print(f"    Rate Limits: {rate_limits}", file=sys.stderr)
                    
                    print("", file=sys.stderr)
            
            print("=" * 70 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2, default=str))
            
            return keys

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    list_api_keys()


if __name__ == "__main__":
    main()
```

### scripts/audio_speech.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Text-to-Speech

Convert text to speech using Venice's /audio/speech endpoint.
Returns binary audio directly.
API docs: https://docs.venice.ai
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

# Voice IDs from swagger - Venice supports many voices
AVAILABLE_VOICES = [
    # American Female
    "af_alloy", "af_aoede", "af_bella", "af_heart", "af_jadzia",
    "af_jessica", "af_kore", "af_nicole", "af_nova", "af_river",
    "af_sarah", "af_sky",
    # American Male
    "am_adam", "am_echo", "am_eric",
    # British Female
    "bf_emma", "bf_isabella", "bf_alice",
    # British Male
    "bm_george", "bm_lewis", "bm_daniel",
]

AVAILABLE_FORMATS = ["mp3", "opus", "aac", "flac", "wav", "pcm"]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def text_to_speech(
    text: str,  # This is the 'input' parameter in the API
    output: str | None = None,
    voice: str = "af_nicole",
    model: str = "tts-kokoro",
    speed: float = 1.0,
    response_format: str = "mp3",
    streaming: bool = False,
) -> Path:
    """Convert text to speech using Venice AI.
    
    Returns binary audio directly.
    """
    api_key = get_api_key()

    # Validate parameters
    if not 0.25 <= speed <= 4.0:
        print(f"Warning: Speed {speed} out of range (0.25-4.0). Using 1.0.", file=sys.stderr)
        speed = 1.0
    
    if len(text) > 4096:
        print(f"Warning: Text exceeds 4096 chars, truncating.", file=sys.stderr)
        text = text[:4096]

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # API uses 'input' not 'text'
    payload = {
        "model": model,
        "input": text,
        "voice": voice,
        "speed": speed,
        "response_format": response_format,
        "streaming": streaming,
    }

    print(f"Generating speech with voice '{voice}'...", file=sys.stderr)
    print(f"Text: {text[:80]}{'...' if len(text) > 80 else ''}", file=sys.stderr)

    try:
        with httpx.Client(timeout=120.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/audio/speech",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            # Response is binary audio
            if not output:
                timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                output = f"speech-{timestamp}.{response_format}"
            
            output_path = Path(output).resolve()
            output_path.write_bytes(response.content)
            
            print(f"Audio saved to: {output_path}", file=sys.stderr)
            print(f"MEDIA:{output_path}")
            
            return output_path

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Convert text to speech using Venice AI"
    )
    parser.add_argument(
        "--text", "-t",
        required=True,
        help="Text to convert to speech (max 4096 characters)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: speech-{timestamp}.{format})"
    )
    parser.add_argument(
        "--voice", "-v",
        default="af_nicole",
        help=f"Voice ID (default: af_nicole). Options: {', '.join(AVAILABLE_VOICES[:8])}..."
    )
    parser.add_argument(
        "--model", "-m",
        default="tts-kokoro",
        help="TTS model (default: tts-kokoro)"
    )
    parser.add_argument(
        "--speed", "-s",
        type=float,
        default=1.0,
        help="Speed multiplier 0.25-4.0 (default: 1.0)"
    )
    parser.add_argument(
        "--format", "-f",
        dest="response_format",
        choices=AVAILABLE_FORMATS,
        default="mp3",
        help="Audio format (default: mp3)"
    )
    parser.add_argument(
        "--streaming",
        action="store_true",
        help="Stream audio sentence by sentence"
    )

    args = parser.parse_args()
    
    text_to_speech(
        text=args.text,
        output=args.output,
        voice=args.voice,
        model=args.model,
        speed=args.speed,
        response_format=args.response_format,
        streaming=args.streaming,
    )


if __name__ == "__main__":
    main()
```

### scripts/balance.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Balance Check

Check your DIEM and USD balances.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import json
import os
import sys

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def check_balance() -> dict:
    """Check current balance."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print("Checking balance...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/billing/balance",
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            
            print("\n" + "=" * 50, file=sys.stderr)
            print("VENICE AI BALANCE", file=sys.stderr)
            print("=" * 50, file=sys.stderr)
            
            can_consume = data.get("canConsume", False)
            currency = data.get("consumptionCurrency", "None")
            balances = data.get("balances", {})
            diem_allocation = data.get("diemEpochAllocation", 0)
            
            print(f"\n✓ Can Consume: {'Yes' if can_consume else 'No'}", file=sys.stderr)
            print(f"✓ Active Currency: {currency or 'None'}", file=sys.stderr)
            
            print("\nBalances:", file=sys.stderr)
            diem_balance = balances.get("diem")
            usd_balance = balances.get("usd")
            
            if diem_balance is not None:
                print(f"  • DIEM: {diem_balance:.4f}", file=sys.stderr)
            else:
                print("  • DIEM: -", file=sys.stderr)
                
            if usd_balance is not None:
                print(f"  • USD: ${usd_balance:.2f}", file=sys.stderr)
            else:
                print("  • USD: -", file=sys.stderr)
            
            if diem_allocation:
                print(f"\nDIEM Epoch Allocation: {diem_allocation:.4f}", file=sys.stderr)
            
            print("=" * 50 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2))
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    check_balance()


if __name__ == "__main__":
    main()
```

### scripts/characters.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Characters Browser

Browse and discover Venice AI character personas.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def list_characters(
    search: str | None = None,
    tag: str | None = None,
    limit: int = 20,
    output_format: str = "table",
    output_file: str | None = None,
) -> list:
    """List available Venice AI characters."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print("Fetching characters...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/characters",
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            characters = data.get("data", [])
            
            if search:
                search_lower = search.lower()
                characters = [
                    c for c in characters
                    if search_lower in c.get("name", "").lower()
                    or search_lower in c.get("description", "").lower()
                ]
            
            if tag:
                tag_lower = tag.lower()
                characters = [
                    c for c in characters
                    if any(tag_lower in t.lower() for t in c.get("tags", []))
                ]
            
            characters = characters[:limit]
            
            print(f"Found {len(characters)} characters\n", file=sys.stderr)
            
            if output_format == "json":
                output = json.dumps({"data": characters, "object": "list"}, indent=2)
            elif output_format == "list":
                output = "\n".join(
                    f"{c.get('name', 'Unknown')} ({c.get('slug', '')})"
                    for c in characters
                )
            else:
                output = format_table(characters)
            
            if output_file:
                output_path = Path(output_file).resolve()
                output_path.write_text(output)
                print(f"Saved to: {output_path}", file=sys.stderr)
            else:
                print(output)
            
            return characters

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def format_table(characters: list) -> str:
    """Format characters as a readable table."""
    if not characters:
        return "No characters found."
    
    lines = []
    
    lines.append(f"{'NAME':<25} {'SLUG':<25} {'MODEL':<20} {'TAGS'}")
    lines.append("-" * 90)
    
    for char in characters:
        name = char.get("name", "Unknown")[:24]
        slug = char.get("slug", "-")[:24]
        model = char.get("modelId", "-")[:19]
        tags = ", ".join(char.get("tags", [])[:3])
        if len(char.get("tags", [])) > 3:
            tags += "..."
        
        lines.append(f"{name:<25} {slug:<25} {model:<20} {tags}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Browse Venice AI characters"
    )
    parser.add_argument(
        "--search", "-s",
        help="Search by name or description"
    )
    parser.add_argument(
        "--tag", "-t",
        help="Filter by tag"
    )
    parser.add_argument(
        "--limit", "-l",
        type=int,
        default=20,
        help="Max results (default: 20)"
    )
    parser.add_argument(
        "--format", "-f",
        dest="output_format",
        choices=["table", "json", "list"],
        default="table",
        help="Output format (default: table)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Save output to file"
    )

    args = parser.parse_args()
    
    list_characters(
        search=args.search,
        tag=args.tag,
        limit=args.limit,
        output_format=args.output_format,
        output_file=args.output,
    )


if __name__ == "__main__":
    main()
```

### scripts/embeddings.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Embeddings

Generate vector embeddings using Venice's /embeddings endpoint.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

AVAILABLE_MODELS = [
    "text-embedding-3-small",
    "text-embedding-3-large",
    "text-embedding-ada-002",
]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def generate_embeddings(
    text: str | None = None,
    file_path: str | None = None,
    output: str | None = None,
    model: str = "text-embedding-3-small",
) -> list[float]:
    """Generate embeddings using Venice AI."""
    api_key = get_api_key()

    # Get text from file if specified
    if file_path:
        try:
            text = Path(file_path).read_text(encoding="utf-8")
            print(f"Read {len(text)} characters from {file_path}", file=sys.stderr)
        except Exception as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            sys.exit(1)
    
    if not text:
        print("Error: Either --text or --file must be provided", file=sys.stderr)
        sys.exit(1)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "input": text,
    }

    print(f"Generating embeddings with {model}...", file=sys.stderr)
    print(f"Text length: {len(text)} characters", file=sys.stderr)

    try:
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/embeddings",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            
            if "data" not in data or len(data["data"]) == 0:
                print("Error: No embedding data in response", file=sys.stderr)
                sys.exit(1)
            
            embedding = data["data"][0]["embedding"]
            dimensions = len(embedding)
            
            print(f"Generated embedding with {dimensions} dimensions", file=sys.stderr)
            
            result = {
                "model": model,
                "dimensions": dimensions,
                "embedding": embedding,
                "text_length": len(text),
            }
            
            if output:
                output_path = Path(output).resolve()
                output_path.write_text(json.dumps(result, indent=2))
                print(f"Embeddings saved to: {output_path}", file=sys.stderr)
            else:
                # Print just the embedding array for piping
                print(json.dumps(embedding))
            
            return embedding

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Generate vector embeddings using Venice AI"
    )
    parser.add_argument(
        "--text", "-t",
        help="Text to embed (use this OR --file)"
    )
    parser.add_argument(
        "--file", "-f",
        dest="file_path",
        help="File to read text from"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output JSON file for embeddings (prints to stdout if not set)"
    )
    parser.add_argument(
        "--model", "-m",
        default="text-embedding-3-small",
        choices=AVAILABLE_MODELS,
        help="Embedding model (default: text-embedding-3-small)"
    )

    args = parser.parse_args()
    
    if not args.text and not args.file_path:
        parser.error("Either --text or --file must be provided")
    
    generate_embeddings(
        text=args.text,
        file_path=args.file_path,
        output=args.output,
        model=args.model,
    )


if __name__ == "__main__":
    main()
```

### scripts/image_background_remove.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Background Removal

Remove backgrounds from images using Venice's /image/background-remove endpoint.
Returns binary PNG with transparent background.
API docs: https://docs.venice.ai
"""

import argparse
import base64
import os
import sys
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def load_image_as_base64(image_path: str) -> str:
    """Load an image file and convert to base64."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}", file=sys.stderr)
        sys.exit(1)
    
    image_bytes = path.read_bytes()
    return base64.b64encode(image_bytes).decode("utf-8")


def remove_background(
    image: str,
    output: str | None = None,
) -> Path:
    """Remove background from an image using Venice AI.
    
    Returns binary PNG with transparent background.
    """
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Handle image input - API supports image (base64) or image_url
    payload: dict = {}
    
    if image.startswith("http://") or image.startswith("https://"):
        payload["image_url"] = image
    else:
        payload["image"] = load_image_as_base64(image)

    print("Removing background...", file=sys.stderr)

    try:
        with httpx.Client(timeout=120.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/image/background-remove",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            # Response is binary PNG with transparent background
            if not output:
                timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                output = f"no-background-{timestamp}.png"
            
            output_path = Path(output).resolve()
            output_path.write_bytes(response.content)
            
            print(f"Image saved to: {output_path}", file=sys.stderr)
            print(f"MEDIA:{output_path}")
            
            return output_path

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Remove background from images using Venice AI"
    )
    parser.add_argument(
        "--image", "-i",
        required=True,
        help="Input image path or URL"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: no-background-{timestamp}.png)"
    )

    args = parser.parse_args()
    
    remove_background(
        image=args.image,
        output=args.output,
    )


if __name__ == "__main__":
    main()
```

### scripts/image_edit.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Image Editing

Edit images using Venice's /image/edit endpoint.
Returns binary PNG directly.
API docs: https://docs.venice.ai
"""

import argparse
import base64
import os
import sys
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

# Available edit models from swagger
AVAILABLE_MODELS = [
    "qwen-edit",           # default
    "flux-2-max-edit",
    "gpt-image-1-5-edit",
    "nano-banana-pro-edit",
    "seedream-v4-edit",
]

AVAILABLE_ASPECT_RATIOS = [
    "auto", "1:1", "3:2", "16:9", "21:9", "9:16", "2:3", "3:4"
]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def load_image_as_base64(image_path: str) -> str:
    """Load an image file and convert to base64."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}", file=sys.stderr)
        sys.exit(1)
    
    image_bytes = path.read_bytes()
    return base64.b64encode(image_bytes).decode("utf-8")


def edit_image(
    image: str,
    prompt: str,
    output: str | None = None,
    model_id: str = "qwen-edit",
    aspect_ratio: str | None = None,
) -> Path:
    """Edit an image using Venice AI.
    
    Returns binary PNG directly from the API.
    """
    api_key = get_api_key()

    if model_id not in AVAILABLE_MODELS:
        print(f"Warning: Unknown model '{model_id}'. Available: {', '.join(AVAILABLE_MODELS)}", file=sys.stderr)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Handle image input (file path or URL)
    if image.startswith("http://") or image.startswith("https://"):
        image_input = image
    else:
        image_input = load_image_as_base64(image)

    payload: dict = {
        "image": image_input,
        "prompt": prompt[:32768],  # Max 32768 chars per API spec
        "modelId": model_id,  # NOTE: API uses modelId, not model!
    }

    if aspect_ratio:
        if aspect_ratio not in AVAILABLE_ASPECT_RATIOS:
            print(f"Warning: Invalid aspect ratio '{aspect_ratio}'", file=sys.stderr)
        else:
            payload["aspect_ratio"] = aspect_ratio

    print(f"Editing image with {model_id}...", file=sys.stderr)
    print(f"Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}", file=sys.stderr)

    try:
        with httpx.Client(timeout=180.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/image/edit",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            # Response is binary PNG directly
            if not output:
                timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                output = f"edited-{timestamp}.png"
            
            output_path = Path(output).resolve()
            output_path.write_bytes(response.content)
            
            # Log model info from headers if available
            model_name = response.headers.get("x-venice-model-name", model_id)
            print(f"Edited with: {model_name}", file=sys.stderr)
            print(f"Image saved to: {output_path}", file=sys.stderr)
            print(f"MEDIA:{output_path}")
            
            return output_path

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Edit images using Venice AI"
    )
    parser.add_argument(
        "--image", "-i",
        required=True,
        help="Input image path or URL"
    )
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="Edit instructions (e.g., 'remove the tree', 'change sky to sunset')"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: edited-{timestamp}.png)"
    )
    parser.add_argument(
        "--model", "-m",
        dest="model_id",
        default="qwen-edit",
        choices=AVAILABLE_MODELS,
        help="Model to use (default: qwen-edit)"
    )
    parser.add_argument(
        "--aspect-ratio", "-a",
        choices=AVAILABLE_ASPECT_RATIOS,
        help="Output aspect ratio (default: same as input)"
    )

    args = parser.parse_args()
    
    edit_image(
        image=args.image,
        prompt=args.prompt,
        output=args.output,
        model_id=args.model_id,
        aspect_ratio=args.aspect_ratio,
    )


if __name__ == "__main__":
    main()
```

### scripts/image_generate.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Image Generation

Generate images using Venice's /image/generate endpoint.
API docs: https://docs.venice.ai
"""

import argparse
import base64
import os
import sys
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

# Standard sizes supported by Venice (OpenAI-compatible endpoint)
VALID_SIZES = [
    "auto", "256x256", "512x512", "1024x1024",
    "1536x1024", "1024x1536", "1792x1024", "1024x1792"
]

# Output formats
VALID_FORMATS = ["jpeg", "png", "webp"]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def list_styles(api_key: str) -> list[dict]:
    """List available image styles."""
    headers = {"Authorization": f"Bearer {api_key}"}
    
    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(f"{VENICE_BASE_URL}/image/styles", headers=headers)
            response.raise_for_status()
            data = response.json()
            styles = data.get("data", data.get("styles", []))
            
            print("\nAvailable Image Styles:\n")
            for style in styles:
                style_id = style.get("id", "unknown")
                name = style.get("name", style_id)
                print(f"  {style_id}: {name}")
            print()
            return styles
    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        sys.exit(1)


def generate_image(
    prompt: str,
    output: str | None = None,
    model: str = "flux-2-max",
    width: int = 1024,
    height: int = 1024,
    output_format: str = "webp",
    negative_prompt: str | None = None,
    seed: int | None = None,
    cfg_scale: float | None = None,
    steps: int | None = None,
    safe_mode: bool = True,
    hide_watermark: bool = False,
    embed_exif: bool = False,
) -> Path:
    """Generate an image using Venice AI's full /image/generate endpoint."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Build payload with all supported parameters
    payload: dict = {
        "model": model,
        "prompt": prompt[:7500],  # Max 7500 chars per API spec
        "width": width,
        "height": height,
        "format": output_format,
        "safe_mode": safe_mode,
        "hide_watermark": hide_watermark,
        "embed_exif_metadata": embed_exif,
    }

    # Optional parameters
    if negative_prompt:
        payload["negative_prompt"] = negative_prompt[:7500]
    if seed is not None:
        payload["seed"] = seed
    if cfg_scale is not None:
        payload["cfg_scale"] = cfg_scale
    if steps is not None:
        payload["steps"] = steps

    print(f"Generating image with {model}...", file=sys.stderr)
    print(f"Size: {width}x{height}, Format: {output_format}", file=sys.stderr)
    print(f"Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}", file=sys.stderr)

    try:
        with httpx.Client(timeout=180.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/image/generate",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            
            # Response format: { id, images: [base64_string, ...], timing }
            images = data.get("images", [])
            if not images:
                print("Error: No images in response", file=sys.stderr)
                sys.exit(1)
            
            # Get the first image (base64 encoded)
            image_b64 = images[0]
            image_bytes = base64.b64decode(image_b64)
            
            # Generate output filename if not provided
            if not output:
                timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                ext = output_format if output_format != "jpeg" else "jpg"
                output = f"venice-image-{timestamp}.{ext}"
            
            output_path = Path(output).resolve()
            output_path.write_bytes(image_bytes)
            
            # Log timing info if available
            timing = data.get("timing", {})
            if timing:
                total_ms = timing.get("total", 0)
                print(f"Generation time: {total_ms}ms", file=sys.stderr)
            
            print(f"Image saved to: {output_path}", file=sys.stderr)
            # MEDIA line for OpenClaw auto-attach
            print(f"MEDIA:{output_path}")
            
            return output_path

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Venice AI"
    )
    parser.add_argument(
        "--prompt", "-p",
        help="Description of the image to generate (max 7500 chars)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: auto-generated)"
    )
    parser.add_argument(
        "--model", "-m",
        default="flux-2-max",
        help="Model to use (default: flux-2-max)"
    )
    parser.add_argument(
        "--width", "-W",
        type=int,
        default=1024,
        help="Image width in pixels (default: 1024, max: 1280)"
    )
    parser.add_argument(
        "--height", "-H",
        type=int,
        default=1024,
        help="Image height in pixels (default: 1024, max: 1280)"
    )
    parser.add_argument(
        "--format", "-f",
        dest="output_format",
        choices=VALID_FORMATS,
        default="webp",
        help="Output format (default: webp)"
    )
    parser.add_argument(
        "--negative-prompt",
        help="What to avoid in the image"
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Seed for reproducible generation (-999999999 to 999999999)"
    )
    parser.add_argument(
        "--cfg-scale",
        type=float,
        help="CFG scale 0-20 (higher = more prompt adherence)"
    )
    parser.add_argument(
        "--steps",
        type=int,
        help="Number of inference steps (model-dependent)"
    )
    parser.add_argument(
        "--unsafe",
        action="store_true",
        help="Disable safe mode (may return unblurred adult content)"
    )
    parser.add_argument(
        "--hide-watermark",
        action="store_true",
        help="Hide Venice watermark (may be ignored for some content)"
    )
    parser.add_argument(
        "--embed-exif",
        action="store_true",
        help="Embed prompt info in image EXIF metadata"
    )
    parser.add_argument(
        "--list-styles",
        action="store_true",
        help="List available styles and exit"
    )

    args = parser.parse_args()
    
    if args.list_styles:
        list_styles(get_api_key())
        return
    
    if not args.prompt:
        parser.error("--prompt is required (unless using --list-styles)")
    
    generate_image(
        prompt=args.prompt,
        output=args.output,
        model=args.model,
        width=args.width,
        height=args.height,
        output_format=args.output_format,
        negative_prompt=args.negative_prompt,
        seed=args.seed,
        cfg_scale=args.cfg_scale,
        steps=args.steps,
        safe_mode=not args.unsafe,
        hide_watermark=args.hide_watermark,
        embed_exif=args.embed_exif,
    )


if __name__ == "__main__":
    main()
```

### scripts/image_upscale.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Image Upscaling

Upscale images using Venice's /image/upscale endpoint.
Returns binary PNG directly.
API docs: https://docs.venice.ai
"""

import argparse
import base64
import os
import sys
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def load_image_as_base64(image_path: str) -> str:
    """Load an image file and convert to base64."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}", file=sys.stderr)
        sys.exit(1)
    
    image_bytes = path.read_bytes()
    return base64.b64encode(image_bytes).decode("utf-8")


def upscale_image(
    image: str,
    output: str | None = None,
    scale: float = 2,
    enhance: bool = False,
    enhance_creativity: float | None = None,
    enhance_prompt: str | None = None,
    replication: float | None = None,
) -> Path:
    """Upscale an image using Venice AI.
    
    Returns binary PNG directly from the API.
    """
    api_key = get_api_key()

    # Validate scale
    if not 1 <= scale <= 4:
        print(f"Warning: Invalid scale {scale}. Using 2.", file=sys.stderr)
        scale = 2
    
    # Scale of 1 requires enhance=true
    if scale == 1 and not enhance:
        print("Note: Scale of 1 requires enhance=true, enabling enhance.", file=sys.stderr)
        enhance = True

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    # Handle image input (file path or URL)
    if image.startswith("http://") or image.startswith("https://"):
        image_input = image
    else:
        # It's a file path, convert to base64
        image_input = load_image_as_base64(image)

    payload: dict = {
        "image": image_input,
        "scale": scale,
        "enhance": enhance,  # API accepts boolean or string "true"/"false"
    }

    # Optional parameters
    if enhance_creativity is not None:
        payload["enhanceCreativity"] = enhance_creativity
    if enhance_prompt:
        payload["enhancePrompt"] = enhance_prompt
    if replication is not None:
        payload["replication"] = replication

    print(f"Upscaling image {scale}x (enhance={enhance})...", file=sys.stderr)

    try:
        with httpx.Client(timeout=180.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/image/upscale",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            # Response is binary PNG directly
            if not output:
                timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                output = f"upscaled-{timestamp}.png"
            
            output_path = Path(output).resolve()
            output_path.write_bytes(response.content)
            
            print(f"Upscaled image saved to: {output_path}", file=sys.stderr)
            print(f"MEDIA:{output_path}")
            
            return output_path

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Upscale images using Venice AI"
    )
    parser.add_argument(
        "--image", "-i",
        required=True,
        help="Input image path or URL"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: upscaled-{timestamp}.png)"
    )
    parser.add_argument(
        "--scale", "-s",
        type=float,
        default=2,
        help="Scale factor 1-4 (default: 2). Scale of 1 requires --enhance"
    )
    parser.add_argument(
        "--enhance", "-e",
        action="store_true",
        help="Enhance image using Venice's image engine during upscaling"
    )
    parser.add_argument(
        "--enhance-creativity",
        type=float,
        help="Enhancement creativity 0-1 (higher = more AI changes, 1 = new image)"
    )
    parser.add_argument(
        "--enhance-prompt",
        help="Style to apply during enhancement (e.g., 'gold', 'marble', 'cinematic')"
    )
    parser.add_argument(
        "--replication",
        type=float,
        help="How strongly to preserve lines/noise 0-1 (higher = less AI hallucination)"
    )

    args = parser.parse_args()
    
    upscale_image(
        image=args.image,
        output=args.output,
        scale=args.scale,
        enhance=args.enhance,
        enhance_creativity=args.enhance_creativity,
        enhance_prompt=args.enhance_prompt,
        replication=args.replication,
    )


if __name__ == "__main__":
    main()
```

### scripts/models.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Models Explorer

List and explore available Venice AI models.
No API key required - this endpoint is public.
API docs: https://docs.venice.ai
"""

import argparse
import json
import sys
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

VALID_TYPES = ["all", "text", "image", "video", "tts", "asr", "embedding", "code", "upscale", "inpaint"]


def list_models(
    model_type: str = "all",
    output_format: str = "table",
    output_file: str | None = None,
) -> list:
    """List available Venice AI models."""

    params = {}
    if model_type != "all":
        params["type"] = model_type

    print(f"Fetching {model_type} models...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/models",
                params=params
            )
            response.raise_for_status()
            
            data = response.json()
            models = data.get("data", [])
            
            print(f"Found {len(models)} models\n", file=sys.stderr)
            
            if output_format == "json":
                output = json.dumps(data, indent=2)
            elif output_format == "names":
                output = "\n".join(m.get("id", "unknown") for m in models)
            else:
                output = format_table(models)
            
            if output_file:
                output_path = Path(output_file).resolve()
                output_path.write_text(output)
                print(f"Saved to: {output_path}", file=sys.stderr)
            else:
                print(output)
            
            return models

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def format_table(models: list) -> str:
    """Format models as a readable table."""
    if not models:
        return "No models found."
    
    lines = []
    
    lines.append(f"{'MODEL ID':<35} {'TYPE':<10} {'CONTEXT':<10} {'PRICING'}")
    lines.append("-" * 80)
    
    for model in models:
        model_id = model.get("id", "unknown")[:34]
        model_type = model.get("type", "-")[:9]
        
        context = model.get("model_spec", {}).get("context", {})
        ctx_len = context.get("total") or context.get("max") or context.get("input")
        if ctx_len:
            if ctx_len >= 1000:
                ctx_str = f"{ctx_len // 1000}K"
            else:
                ctx_str = str(ctx_len)
        else:
            ctx_str = "-"
        
        pricing = model.get("pricing", {})
        pricing_str = format_pricing(pricing, model_type)
        
        lines.append(f"{model_id:<35} {model_type:<10} {ctx_str:<10} {pricing_str}")
    
    return "\n".join(lines)


def format_pricing(pricing: dict, model_type: str) -> str:
    """Format pricing info for display."""
    if not pricing:
        return "-"
    
    input_price = pricing.get("input")
    output_price = pricing.get("output")
    if input_price is not None and output_price is not None:
        return f"${input_price}/M in, ${output_price}/M out"
    
    per_image = pricing.get("perImage")
    if per_image is not None:
        return f"${per_image}/image"
    
    per_char = pricing.get("perCharacter")
    if per_char is not None:
        return f"${per_char}/char"
    
    per_minute = pricing.get("perMinute")
    if per_minute is not None:
        return f"${per_minute}/minute"
    
    per_second = pricing.get("perSecond")
    if per_second is not None:
        return f"${per_second}/second"
    
    return "-"


def main():
    parser = argparse.ArgumentParser(
        description="Explore Venice AI models"
    )
    parser.add_argument(
        "--type", "-t",
        choices=VALID_TYPES,
        default="all",
        help="Filter by model type (default: all)"
    )
    parser.add_argument(
        "--format", "-f",
        dest="output_format",
        choices=["table", "json", "names"],
        default="table",
        help="Output format (default: table)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Save output to file"
    )

    args = parser.parse_args()
    
    list_models(
        model_type=args.type,
        output_format=args.output_format,
        output_file=args.output,
    )


if __name__ == "__main__":
    main()
```

### scripts/rate_limits.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Rate Limits and Balances

Get current rate limits and balance information.
API docs: https://docs.venice.ai
"""

import json
import os
import sys

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def get_rate_limits() -> dict:
    """Get rate limits and balances."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    print("Fetching rate limits...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/api_keys/rate_limits",
                headers=headers
            )
            response.raise_for_status()
            
            data = response.json()
            
            print("\n" + "=" * 60, file=sys.stderr)
            print("RATE LIMITS & BALANCES", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            
            # Rate limits
            rate_limits = data.get("rateLimits", {})
            if rate_limits:
                print("\nRate Limits:", file=sys.stderr)
                
                rpm = rate_limits.get("requestsPerMinute")
                if rpm:
                    print(f"  • Requests/minute: {rpm.get('limit', '-')} (used: {rpm.get('used', 0)}, remaining: {rpm.get('remaining', '-')})", file=sys.stderr)
                
                tpm = rate_limits.get("tokensPerMinute")
                if tpm:
                    print(f"  • Tokens/minute: {tpm.get('limit', '-')} (used: {tpm.get('used', 0)}, remaining: {tpm.get('remaining', '-')})", file=sys.stderr)
                
                tpd = rate_limits.get("tokensPerDay")
                if tpd:
                    print(f"  • Tokens/day: {tpd.get('limit', '-')} (used: {tpd.get('used', 0)}, remaining: {tpd.get('remaining', '-')})", file=sys.stderr)
            
            # Balances
            balances = data.get("balances", {})
            if balances:
                print("\nBalances:", file=sys.stderr)
                diem = balances.get("diem")
                usd = balances.get("usd")
                if diem is not None:
                    print(f"  • DIEM: {diem:.4f}", file=sys.stderr)
                if usd is not None:
                    print(f"  • USD: ${usd:.2f}", file=sys.stderr)
            
            # Consumption info
            can_consume = data.get("canConsume")
            currency = data.get("consumptionCurrency")
            if can_consume is not None:
                print(f"\nCan Consume: {'Yes' if can_consume else 'No'}", file=sys.stderr)
            if currency:
                print(f"Consumption Currency: {currency}", file=sys.stderr)
            
            print("\n" + "=" * 60 + "\n", file=sys.stderr)
            
            print(json.dumps(data, indent=2, default=str))
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    get_rate_limits()


if __name__ == "__main__":
    main()
```

### scripts/transcribe.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Audio Transcription

Transcribe audio files to text using Whisper-based speech recognition.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

SUPPORTED_EXTENSIONS = [".wav", ".wave", ".mp3", ".flac", ".m4a", ".aac", ".mp4"]

MIME_TYPES = {
    ".wav": "audio/wav",
    ".wave": "audio/wav",
    ".mp3": "audio/mpeg",
    ".flac": "audio/flac",
    ".m4a": "audio/mp4",
    ".aac": "audio/aac",
    ".mp4": "audio/mp4",
}


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def transcribe_audio(
    file_path: str,
    output: str | None = None,
    model: str = "openai/whisper-large-v3",
    response_format: str = "json",
    timestamps: bool = False,
    language: str | None = None,
) -> dict | str:
    """Transcribe an audio file to text."""
    api_key = get_api_key()

    path = Path(file_path)
    if not path.exists():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    ext = path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        print(f"Error: Unsupported format '{ext}'", file=sys.stderr)
        print(f"Supported: {', '.join(SUPPORTED_EXTENSIONS)}", file=sys.stderr)
        sys.exit(1)

    mime_type = MIME_TYPES.get(ext, "audio/mpeg")

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    files = {
        "file": (path.name, path.read_bytes(), mime_type),
    }
    
    data: dict = {
        "model": model,
        "response_format": response_format,
        "timestamps": str(timestamps).lower(),
    }
    
    if language:
        data["language"] = language

    file_size_mb = path.stat().st_size / (1024 * 1024)
    print(f"Transcribing: {path.name} ({file_size_mb:.1f} MB)", file=sys.stderr)
    print(f"Model: {model}", file=sys.stderr)

    try:
        with httpx.Client(timeout=300.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/audio/transcriptions",
                headers=headers,
                files=files,
                data=data
            )
            response.raise_for_status()
            
            if response_format == "text":
                result = response.text
                print(f"\nTranscription complete!", file=sys.stderr)
                
                if output:
                    output_path = Path(output).resolve()
                    output_path.write_text(result)
                    print(f"Saved to: {output_path}", file=sys.stderr)
                else:
                    print(result)
                
                return result
            else:
                result = response.json()
                
                text = result.get("text", "")
                duration = result.get("duration")
                
                print(f"\nTranscription complete!", file=sys.stderr)
                if duration:
                    print(f"Audio duration: {duration:.1f}s", file=sys.stderr)
                print(f"Text length: {len(text)} characters", file=sys.stderr)
                
                if output:
                    output_path = Path(output).resolve()
                    output_path.write_text(json.dumps(result, indent=2, ensure_ascii=False))
                    print(f"Saved to: {output_path}", file=sys.stderr)
                else:
                    print(json.dumps(result, indent=2, ensure_ascii=False))
                
                return result

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using Venice AI"
    )
    parser.add_argument(
        "--file", "-f",
        required=True,
        help="Audio file to transcribe (WAV, MP3, FLAC, M4A, AAC)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Save transcription to file (default: print to stdout)"
    )
    parser.add_argument(
        "--model", "-m",
        default="openai/whisper-large-v3",
        help="ASR model (default: openai/whisper-large-v3)"
    )
    parser.add_argument(
        "--format",
        dest="response_format",
        choices=["json", "text"],
        default="json",
        help="Output format (default: json)"
    )
    parser.add_argument(
        "--timestamps", "-t",
        action="store_true",
        help="Include word/segment timestamps"
    )
    parser.add_argument(
        "--language", "-l",
        help="Language hint (ISO 639-1: en, es, fr, etc.)"
    )

    args = parser.parse_args()
    
    transcribe_audio(
        file_path=args.file,
        output=args.output,
        model=args.model,
        response_format=args.response_format,
        timestamps=args.timestamps,
        language=args.language,
    )


if __name__ == "__main__":
    main()
```

### scripts/usage.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Usage History

View detailed usage history with filtering and pagination.
Requires an Admin API key.
API docs: https://docs.venice.ai
"""

import argparse
import json
import os
import sys
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

VALID_CURRENCIES = ["DIEM", "USD", "VCU"]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your ADMIN API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def get_usage(
    currency: str = "DIEM",
    start_date: str | None = None,
    end_date: str | None = None,
    limit: int = 50,
    page: int = 1,
    sort_order: str = "desc",
    output_format: str = "json",
    output_file: str | None = None,
) -> dict:
    """Get usage history."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
    }

    params: dict = {
        "currency": currency,
        "limit": min(limit, 200),
        "page": page,
        "sortOrder": sort_order,
    }

    if start_date:
        params["startDate"] = start_date
    if end_date:
        params["endDate"] = end_date

    print(f"Fetching {currency} usage (page {page}, limit {limit})...", file=sys.stderr)

    try:
        with httpx.Client(timeout=60.0) as client:
            response = client.get(
                f"{VENICE_BASE_URL}/billing/usage",
                headers=headers,
                params=params
            )
            response.raise_for_status()
            
            data = response.json()
            
            total = data.get("total", 0)
            results = data.get("data", [])
            
            print(f"\nFound {total} total records", file=sys.stderr)
            print(f"Showing {len(results)} records (page {page})", file=sys.stderr)
            
            if data.get("warning"):
                print(f"\n⚠️  {data['warning']}", file=sys.stderr)
            
            if output_format == "csv":
                output = format_csv(results)
            else:
                output = json.dumps(data, indent=2, default=str)
            
            if output_file:
                output_path = Path(output_file).resolve()
                output_path.write_text(output)
                print(f"\nSaved to: {output_path}", file=sys.stderr)
            else:
                print(output)
            
            return data

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            print("Error: Authentication failed. Make sure you're using an ADMIN API key.", file=sys.stderr)
        else:
            print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def format_csv(results: list) -> str:
    """Format results as CSV."""
    if not results:
        return "No data"
    
    headers = list(results[0].keys())
    lines = [",".join(headers)]
    
    for row in results:
        values = []
        for h in headers:
            val = row.get(h, "")
            if isinstance(val, str) and ("," in val or '"' in val):
                val = f'"{val.replace(chr(34), chr(34)+chr(34))}"'
            values.append(str(val) if val is not None else "")
        lines.append(",".join(values))
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="View Venice AI usage history"
    )
    parser.add_argument(
        "--currency", "-c",
        choices=VALID_CURRENCIES,
        default="DIEM",
        help="Currency to filter by (default: DIEM)"
    )
    parser.add_argument(
        "--start-date",
        help="Start date filter (ISO format: 2024-01-01)"
    )
    parser.add_argument(
        "--end-date",
        help="End date filter (ISO format: 2024-12-31)"
    )
    parser.add_argument(
        "--limit", "-l",
        type=int,
        default=50,
        help="Results per page, max 200 (default: 50)"
    )
    parser.add_argument(
        "--page", "-p",
        type=int,
        default=1,
        help="Page number (default: 1)"
    )
    parser.add_argument(
        "--sort", "-s",
        choices=["asc", "desc"],
        default="desc",
        help="Sort order (default: desc)"
    )
    parser.add_argument(
        "--format", "-f",
        dest="output_format",
        choices=["json", "csv"],
        default="json",
        help="Output format (default: json)"
    )
    parser.add_argument(
        "--output", "-o",
        help="Save output to file"
    )

    args = parser.parse_args()
    
    get_usage(
        currency=args.currency,
        start_date=args.start_date,
        end_date=args.end_date,
        limit=args.limit,
        page=args.page,
        sort_order=args.sort,
        output_format=args.output_format,
        output_file=args.output,
    )


if __name__ == "__main__":
    main()
```

### scripts/video_generate.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["httpx"]
# ///
"""
Venice AI Video Generation

Generate videos using Venice's /video/queue and /video/retrieve endpoints.
Video generation is asynchronous - queue returns immediately, then poll for completion.
API docs: https://docs.venice.ai
"""

import argparse
import base64
import os
import sys
import time
from datetime import datetime
from pathlib import Path

import httpx

VENICE_BASE_URL = "https://api.venice.ai/api/v1"

# Duration must be string per swagger
AVAILABLE_DURATIONS = ["5s", "10s"]

AVAILABLE_RESOLUTIONS = ["480p", "720p", "1080p"]


def get_api_key() -> str:
    """Get Venice API key from environment."""
    api_key = os.environ.get("VENICE_API_KEY")
    if not api_key:
        print("Error: VENICE_API_KEY environment variable is not set", file=sys.stderr)
        print("Get your API key at https://venice.ai → Settings → API Keys", file=sys.stderr)
        sys.exit(1)
    return api_key


def load_image_as_data_url(image_path: str) -> str:
    """Load an image file and convert to data URL."""
    path = Path(image_path)
    if not path.exists():
        print(f"Error: Image file not found: {image_path}", file=sys.stderr)
        sys.exit(1)
    
    image_bytes = path.read_bytes()
    b64_data = base64.b64encode(image_bytes).decode("utf-8")
    
    ext = path.suffix.lower()
    mime_type = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }.get(ext, "image/png")
    
    return f"data:{mime_type};base64,{b64_data}"


def queue_video(
    prompt: str,
    model: str,
    image_url: str | None = None,  # Required for image-to-video models only
    duration: str = "5s",
    resolution: str = "720p",
    aspect_ratio: str | None = None,
    negative_prompt: str | None = None,
) -> str:
    """Queue a video generation job and return the queue_id."""
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload: dict = {
        "model": model,
        "prompt": prompt[:2500],  # Max 2500 chars
        "duration": duration,
    }

    # Handle image input - required for image-to-video models
    if image_url:
        if image_url.startswith("http://") or image_url.startswith("https://") or image_url.startswith("data:"):
            payload["image_url"] = image_url
        else:
            payload["image_url"] = load_image_as_data_url(image_url)

    if resolution:
        payload["resolution"] = resolution
    if aspect_ratio:
        payload["aspect_ratio"] = aspect_ratio
    if negative_prompt:
        payload["negative_prompt"] = negative_prompt[:2500]

    print(f"Queuing video generation...", file=sys.stderr)
    print(f"Model: {model}", file=sys.stderr)
    print(f"Duration: {duration}, Resolution: {resolution}", file=sys.stderr)
    print(f"Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}", file=sys.stderr)

    try:
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                f"{VENICE_BASE_URL}/video/queue",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            
            data = response.json()
            # Response has queue_id per swagger
            queue_id = data.get("queue_id")
            
            if not queue_id:
                print("Error: No queue_id in response", file=sys.stderr)
                print(f"Response: {data}", file=sys.stderr)
                sys.exit(1)
            
            print(f"Video queued with ID: {queue_id}", file=sys.stderr)
            return queue_id

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def retrieve_video(queue_id: str, model: str, output: str, max_wait: int = 600) -> Path:
    """Poll for video completion and download when ready.
    
    /video/retrieve is a POST with queue_id and model in body.
    Returns binary video when complete, or JSON status when processing.
    """
    api_key = get_api_key()

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    start_time = time.time()
    poll_interval = 5  # Start with 5 seconds
    
    print(f"Waiting for video generation (max {max_wait}s)...", file=sys.stderr)

    try:
        with httpx.Client(timeout=30.0) as client:
            while time.time() - start_time < max_wait:
                # POST with queue_id and model in body
                response = client.post(
                    f"{VENICE_BASE_URL}/video/retrieve",
                    headers=headers,
                    json={"queue_id": queue_id, "model": model}
                )
                response.raise_for_status()
                
                content_type = response.headers.get("content-type", "")
                
                # Check if we got video or JSON status
                if "video" in content_type or "application/octet-stream" in content_type:
                    # Video is ready!
                    print("Video ready! Saving...", file=sys.stderr)
                    
                    output_path = Path(output).resolve()
                    output_path.write_bytes(response.content)
                    
                    print(f"Video saved to: {output_path}", file=sys.stderr)
                    print(f"MEDIA:{output_path}")
                    return output_path
                
                # Still processing - parse JSON status
                try:
                    data = response.json()
                except Exception:
                    # Might be video data with wrong content-type
                    if len(response.content) > 1000:
                        output_path = Path(output).resolve()
                        output_path.write_bytes(response.content)
                        print(f"Video saved to: {output_path}", file=sys.stderr)
                        print(f"MEDIA:{output_path}")
                        return output_path
                    raise
                
                status = data.get("status", "unknown")
                
                if status == "PROCESSING":
                    elapsed = int(time.time() - start_time)
                    exec_duration = data.get("execution_duration", 0) / 1000  # ms to s
                    avg_time = data.get("average_execution_time", 0) / 1000
                    
                    if avg_time > 0:
                        progress = min(99, int(exec_duration / avg_time * 100))
                        print(f"  Processing: ~{progress}% [{elapsed}s elapsed, ~{int(avg_time)}s typical]", file=sys.stderr)
                    else:
                        print(f"  Processing... [{elapsed}s elapsed]", file=sys.stderr)
                    
                    time.sleep(poll_interval)
                    if poll_interval < 15:
                        poll_interval += 2
                
                else:
                    print(f"Unexpected status: {status}", file=sys.stderr)
                    print(f"Response: {data}", file=sys.stderr)
                    sys.exit(1)
            
            print(f"Timeout: Video not ready after {max_wait}s", file=sys.stderr)
            print(f"Queue ID: {queue_id}, Model: {model} - you can retrieve it later", file=sys.stderr)
            sys.exit(1)

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}", file=sys.stderr)
        try:
            error_data = e.response.json()
            print(f"Details: {error_data}", file=sys.stderr)
        except Exception:
            print(f"Response: {e.response.text[:500]}", file=sys.stderr)
        sys.exit(1)
    except httpx.RequestError as e:
        print(f"Request Error: {e}", file=sys.stderr)
        sys.exit(1)


def generate_video(
    prompt: str,
    output: str | None = None,
    model: str = "wan-2.6-image-to-video",
    image: str | None = None,  # Required for image-to-video models only
    duration: str = "5s",
    resolution: str = "720p",
    aspect_ratio: str | None = None,
    negative_prompt: str | None = None,
    max_wait: int = 600,
) -> Path:
    """Generate a video from a text prompt, optionally with a reference image."""
    # Queue the job
    queue_id = queue_video(
        prompt=prompt,
        model=model,
        image_url=image,
        duration=duration,
        resolution=resolution,
        aspect_ratio=aspect_ratio,
        negative_prompt=negative_prompt,
    )
    
    # Generate output filename if not provided
    if not output:
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        output = f"venice-video-{timestamp}.mp4"
    
    # Wait and retrieve
    return retrieve_video(queue_id, model, output, max_wait)


def main():
    parser = argparse.ArgumentParser(
        description="Generate videos using Venice AI"
    )
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="Video description (max 2500 characters)"
    )
    parser.add_argument(
        "--image", "-i",
        help="Reference image (path or URL) - required for image-to-video models"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output filename (default: venice-video-{timestamp}.mp4)"
    )
    parser.add_argument(
        "--model", "-m",
        default="wan-2.6-image-to-video",
        help="Video model (default: wan-2.6-image-to-video). Also: wan-2.6-text-to-video, wan-2.6-flash-image-to-video"
    )
    parser.add_argument(
        "--duration", "-d",
        choices=AVAILABLE_DURATIONS,
        default="5s",
        help="Video duration (default: 5s)"
    )
    parser.add_argument(
        "--resolution", "-r",
        choices=AVAILABLE_RESOLUTIONS,
        default="720p",
        help="Video resolution (default: 720p)"
    )
    parser.add_argument(
        "--aspect-ratio", "-a",
        help="Aspect ratio (e.g., 16:9, 9:16, 1:1)"
    )
    parser.add_argument(
        "--negative-prompt",
        help="What to avoid in the video"
    )
    parser.add_argument(
        "--max-wait",
        type=int,
        default=600,
        help="Maximum seconds to wait for completion (default: 600)"
    )

    args = parser.parse_args()
    
    generate_video(
        prompt=args.prompt,
        output=args.output,
        model=args.model,
        image=args.image,
        duration=args.duration,
        resolution=args.resolution,
        aspect_ratio=args.aspect_ratio,
        negative_prompt=args.negative_prompt,
        max_wait=args.max_wait,
    )


if __name__ == "__main__":
    main()
```

