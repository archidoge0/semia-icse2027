---
name: gemini-image-proxy
version: 1.0.0
description: Generate and edit images with Gemini API using the OpenAI Python SDK.
metadata:
  openclaw:
    emoji: "🎨"
    requires:
      env: ["GOOGLE_PROXY_API_KEY", "GOOGLE_PROXY_BASE_URL"]
---

# Gemini Image Simple

Generate and edit images using **Gemini 3 Pro Image** via the OpenAI Python SDK and an OpenAI-compatible API endpoint.

## Why This Skill

| Feature                  | This Skill                | Others (nano-banana-pro, etc.) |
| ------------------------ | ------------------------- | ------------------------------ |
| **Dependencies**         | openai (SDK)              | google-genai, pillow, etc.     |
| **Requires pip/uv**      | ✅ Yes                    | ✅ Yes                         |
| **Works on Fly.io free** | ✅ Yes (with pip)         | ❌ Fails                       |
| **Works in containers**  | ✅ Yes (with pip)         | ❌ Often fails                 |
| **Image generation**     | ✅ Full                   | ✅ Full                        |
| **Image editing**        | ✅ Yes                    | ✅ Yes                         |
| **Setup complexity**     | Install SDK + set API key | Install packages first         |

**Bottom line:** This skill uses the OpenAI SDK, so you must install `openai` once with pip.

## Install

```bash
python3 -m pip install openai
```

## Quick Start

```bash
# Set env
export GOOGLE_PROXY_API_KEY="your_api_key"
export GOOGLE_PROXY_BASE_URL="https://example.com/v1"

# Generate
python3 /data/clawd/skills/gemini-image-simple/scripts/generate.py "A cat wearing a tiny hat" cat.png

# Edit existing image
python3 /data/clawd/skills/gemini-image-simple/scripts/generate.py "Make it sunset lighting" edited.png --input original.png
```

## Usage

### Generate new image

```bash
python3 {baseDir}/scripts/generate.py "your prompt" output.png
```

### Edit existing image

```bash
python3 {baseDir}/scripts/generate.py "edit instructions" output.png --input source.png
```

Supported input formats: PNG, JPG, JPEG, GIF, WEBP

## Environment

Set these environment variables:

- `GOOGLE_PROXY_API_KEY` (your API key)
- `GOOGLE_PROXY_BASE_URL` (OpenAI-compatible base URL, e.g. https://example.com/v1)

## How It Works

Uses **Gemini 3 Pro Image** (`gemini-3-pro-image`) via the OpenAI Python SDK:

- `client.images.generate(...)` for new images
- `client.images.edits(...)` for edits
- Requires the `openai` package

That's it. Works on any Python 3.10+ installation with `openai` installed.

## Model

Currently using: `gemini-3-pro-image`

Other available models (can be changed in generate.py if needed):

- `gemini-3-pro-image-preview` - Preview variant
- `imagen-4.0-ultra-generate-001` - Imagen 4.0 Ultra
- `imagen-4.0-generate-001` - Imagen 4.0
- `gemini-2.5-flash-image` - Gemini 2.5 Flash with image gen

## Examples

```bash
# Landscape
python3 {baseDir}/scripts/generate.py "Misty mountains at sunrise, photorealistic" mountains.png

# Product shot
python3 {baseDir}/scripts/generate.py "Minimalist product photo of a coffee cup, white background" coffee.png

# Edit: change style
python3 {baseDir}/scripts/generate.py "Convert to watercolor painting style" watercolor.png --input photo.jpg

# Edit: add element
python3 {baseDir}/scripts/generate.py "Add a rainbow in the sky" rainbow.png --input landscape.png
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yspcoder",
  "slug": "gemini-image-proxy",
  "displayName": "Gemini Image Proxy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770029511296,
    "commit": "https://github.com/clawdbot/skills/commit/6b60e1a6ad8011debbff168e02176cb05b11d527"
  },
  "history": []
}
```

### scripts/generate.py

```python
#!/usr/bin/env python3
"""
Gemini Image Generation - OpenAI Python SDK.

Usage:
    python3 generate.py "prompt" output.png
    python3 generate.py "edit instructions" output.png --input original.png

Requires GOOGLE_PROXY_API_KEY and GOOGLE_PROXY_BASE_URL environment variables.
"""

import base64
import os
import sys
from pathlib import Path

from openai import OpenAI

MODEL = "gemini-3-pro-image"


def get_env_var(name):
    """Get required environment variable."""
    value = os.environ.get(name)
    if not value:
        print(f"Error: {name} environment variable not set", file=sys.stderr)
        sys.exit(1)
    return value


def get_api_key():
    """Get API key from environment."""
    return get_env_var("GOOGLE_PROXY_API_KEY")


def get_base_url():
    """Get base URL from environment."""
    return get_env_var("GOOGLE_PROXY_BASE_URL").rstrip("/")


def generate_image(prompt, output_path, input_image_path=None):
    """Generate or edit an image using OpenAI Python SDK."""
    api_key = get_api_key()
    base_url = get_base_url()

    client = OpenAI(api_key=api_key, base_url=base_url)

    if input_image_path:
        if not os.path.exists(input_image_path):
            print(f"Error: Input image not found: {input_image_path}", file=sys.stderr)
            sys.exit(1)

        with open(input_image_path, "rb") as image_file:
            response = client.images.edits(
                model=MODEL,
                prompt=prompt,
                image=image_file,
                response_format="b64_json",
                n=1,
            )
    else:
        response = client.images.generate(
            model=MODEL,
            prompt=prompt,
            response_format="b64_json",
            n=1,
        )

    # Extract image from response
    try:
        data_items = response.data or []
        if not data_items:
            print("Error: No image data in response", file=sys.stderr)
            sys.exit(1)

        b64_data = data_items[0].b64_json
        if not b64_data:
            print("Error: Missing b64_json in response", file=sys.stderr)
            sys.exit(1)

        img_data = base64.b64decode(b64_data)

        # Ensure output directory exists
        output_dir = Path(output_path).parent
        if output_dir and not output_dir.exists():
            output_dir.mkdir(parents=True, exist_ok=True)

        with open(output_path, "wb") as f:
            f.write(img_data)

        print(f"Saved: {output_path}")
        return output_path
    except (AttributeError, IndexError) as e:
        print(f"Error parsing response: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate or edit images using OpenAI Python SDK"
    )
    parser.add_argument("prompt", help="Image prompt or edit instructions")
    parser.add_argument("output", help="Output file path (e.g., output.png)")
    parser.add_argument("--input", "-i", help="Input image for editing (optional)")

    args = parser.parse_args()

    generate_image(args.prompt, args.output, args.input)


if __name__ == "__main__":
    main()
```

