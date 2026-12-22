---
name: nanobanana-pro-fallback
description: "Nano Banana Pro with auto model fallback — generate/edit images via Gemini Image API. Run via: uv run {baseDir}/scripts/generate_image.py --prompt 'desc' --filename 'out.png' [--resolution 1K|2K|4K] [-i input.png]. Supports text-to-image + image-to-image (up to 14); 1K/2K/4K. Fallback chain: gemini-2.5-flash-image → gemini-2.0-flash-exp. MUST use uv run, not python3."
version: 0.4.4
license: MIT
homepage: https://github.com/yazelin/nanobanana-pro
author: yazelin
compatibility:
  platforms:
    - openclaw
    - ching-tech-os
metadata:
  openclaw:
    emoji: "🍌"
    requires:
      bins: ["uv"]
      env: ["GEMINI_API_KEY"]
    primaryEnv: GEMINI_API_KEY
    install:
      - id: uv-brew
        kind: brew
        formula: uv
        bins: ["uv"]
        label: "Install uv (brew)"
  ctos:
    requires_app: ""
    mcp_servers: ""
---

# Nano Banana Pro with Fallback

Use the bundled script to generate or edit images. Automatically falls back through multiple Gemini models if one fails.

⚠️ **IMPORTANT: MUST use `uv run` or the `generate` wrapper. Do NOT use `python3` directly — dependencies won't be available.**

Generate (option A: wrapper script)

```bash
{baseDir}/scripts/generate --prompt "your image description" --filename "output.png" --resolution 1K
```

Generate (option B: uv run)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "your image description" --filename "output.png" --resolution 1K
```

Edit (single image)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "edit instructions" --filename "output.png" -i "/path/in.png" --resolution 2K
```

Multi-image composition (up to 14 images)

```bash
uv run {baseDir}/scripts/generate_image.py --prompt "combine these into one scene" --filename "output.png" -i img1.png -i img2.png -i img3.png
```

API key

- `GEMINI_API_KEY` env var
- Or set `skills."nanobanana-pro-fallback".apiKey` / `skills."nanobanana-pro-fallback".env.GEMINI_API_KEY` in `~/.openclaw/openclaw.json`

Notes

- Resolutions: `1K` (default), `2K`, `4K`.
- Models tried in order: `gemini-2.5-flash-image` → `gemini-2.0-flash-exp-image-generation` (configurable via `NANOBANANA_FALLBACK_MODELS` env var).
- Use timestamps in filenames: `yyyy-mm-dd-hh-mm-ss-name.png`.
- The script prints a `MEDIA:` line for OpenClaw to auto-attach on supported chat providers.
- Do not read the image back; report the saved path only.

## [Additional Markdown]

### README.md

# 🍌 Nano Banana Pro (Fallback Edition)

AI 圖片生成 Agent Skill，支援自動模型切換。

Fork of [OpenClaw's nano-banana-pro](https://clawhub.com) — same interface, added **automatic model fallback**.

## Features

- 🔄 **Auto Fallback** — `gemini-2.5-flash-image` → `gemini-2.0-flash-exp-image-generation`
- 🖼️ **Generate** — Text-to-image
- ✏️ **Edit** — Image-to-image, up to 14 input images
- 📐 **Auto Resolution** — Detects optimal resolution from input image size
- 📦 **Zero Config** — Just set `GEMINI_API_KEY` and go

## Install

```bash
# Via ClawHub
clawhub install nanobanana-pro-fallback

# Or clone directly
git clone https://github.com/yazelin/nanobanana-pro.git
```

## Usage

```bash
# Generate
uv run scripts/generate_image.py --prompt "a cat in a garden" --filename "cat.png"

# Edit
uv run scripts/generate_image.py --prompt "make it sunset" --filename "out.png" -i input.png

# Multi-image composition
uv run scripts/generate_image.py --prompt "combine these" --filename "out.png" -i a.png -i b.png

# Resolution options: 1K (default), 2K, 4K
uv run scripts/generate_image.py --prompt "hi-res landscape" --filename "out.png" --resolution 2K
```

## Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) (auto-installs dependencies)
- `GEMINI_API_KEY` environment variable

## Configuration

| Env Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Gemini API key (required) |
| `NANOBANANA_FALLBACK_MODELS` | Custom model chain, comma-separated |

## vs Original

| | nano-banana-pro | nanobanana-pro-fallback |
|---|---|---|
| Model | Fixed `gemini-3-pro-image-preview` | Auto fallback chain |
| Resolution detect | Manual only | Auto from input |
| ClawHub slug | `nanobanana-pro` | `nanobanana-pro-fallback` |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yazelin",
  "slug": "nanobanana-pro-fallback",
  "displayName": "Nanobanana Pro",
  "latest": {
    "version": "0.4.4",
    "publishedAt": 1770656011661,
    "commit": "https://github.com/openclaw/skills/commit/1461ad6fe1f3688630de79748123333213222a46"
  },
  "history": [
    {
      "version": "0.4.0",
      "publishedAt": 1770634895010,
      "commit": "https://github.com/openclaw/skills/commit/a89ea21fe353edd40ae4c4afb3c0aae5566b2e53"
    }
  ]
}
```

### scripts/generate_image.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-genai>=1.0.0",
#     "pillow>=10.0.0",
# ]
# ///
"""
Generate images using Gemini Image API with automatic model fallback.

Usage:
    uv run generate_image.py --prompt "your image description" --filename "output.png" [--resolution 1K|2K|4K] [--api-key KEY]

Multi-image editing (up to 14 images):
    uv run generate_image.py --prompt "combine these images" --filename "output.png" -i img1.png -i img2.png -i img3.png

Fork of OpenClaw's nano-banana-pro with auto model fallback.
"""

import argparse
import os
import sys
from pathlib import Path

# Fallback model chain (configurable via NANOBANANA_FALLBACK_MODELS env var, comma-separated)
DEFAULT_FALLBACK_MODELS = [
    "gemini-2.5-flash-image",
    "gemini-2.0-flash-exp-image-generation",
]


def get_api_key(provided_key: str | None) -> str | None:
    """Get API key from argument first, then environment."""
    if provided_key:
        return provided_key
    return os.environ.get("GEMINI_API_KEY")


def get_fallback_models() -> list[str]:
    """Get model fallback chain from env or defaults."""
    env = os.getenv("NANOBANANA_FALLBACK_MODELS")
    if env:
        return [m.strip() for m in env.split(",") if m.strip()]
    return DEFAULT_FALLBACK_MODELS.copy()


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Gemini with auto model fallback"
    )
    parser.add_argument(
        "--prompt", "-p",
        required=True,
        help="Image description/prompt"
    )
    parser.add_argument(
        "--filename", "-f",
        required=True,
        help="Output filename (e.g., sunset-mountains.png)"
    )
    parser.add_argument(
        "--input-image", "-i",
        action="append",
        dest="input_images",
        metavar="IMAGE",
        help="Input image path(s) for editing/composition. Can be specified multiple times (up to 14 images)."
    )
    parser.add_argument(
        "--resolution", "-r",
        choices=["1K", "2K", "4K"],
        default="1K",
        help="Output resolution: 1K (default), 2K, or 4K"
    )
    parser.add_argument(
        "--api-key", "-k",
        help="Gemini API key (overrides GEMINI_API_KEY env var)"
    )

    args = parser.parse_args()

    # Get API key
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Please either:", file=sys.stderr)
        print("  1. Provide --api-key argument", file=sys.stderr)
        print("  2. Set GEMINI_API_KEY environment variable", file=sys.stderr)
        sys.exit(1)

    # Import here after checking API key to avoid slow import on error
    from google import genai
    from google.genai import types
    from PIL import Image as PILImage

    # Initialise client
    client = genai.Client(api_key=api_key)

    # Set up output path
    output_path = Path(args.filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Load input images if provided (up to 14 supported)
    input_images = []
    output_resolution = args.resolution
    if args.input_images:
        if len(args.input_images) > 14:
            print(f"Error: Too many input images ({len(args.input_images)}). Maximum is 14.", file=sys.stderr)
            sys.exit(1)

        max_input_dim = 0
        for img_path in args.input_images:
            try:
                img = PILImage.open(img_path)
                input_images.append(img)
                print(f"Loaded input image: {img_path}")

                # Track largest dimension for auto-resolution
                width, height = img.size
                max_input_dim = max(max_input_dim, width, height)
            except Exception as e:
                print(f"Error loading input image '{img_path}': {e}", file=sys.stderr)
                sys.exit(1)

        # Auto-detect resolution from largest input if not explicitly set
        if args.resolution == "1K" and max_input_dim > 0:  # Default value
            if max_input_dim >= 3000:
                output_resolution = "4K"
            elif max_input_dim >= 1500:
                output_resolution = "2K"
            else:
                output_resolution = "1K"
            print(f"Auto-detected resolution: {output_resolution} (from max input dimension {max_input_dim})")

    # Build contents (images first if editing, prompt only if generating)
    if input_images:
        contents = [*input_images, args.prompt]
        img_count = len(input_images)
        print(f"Processing {img_count} image{'s' if img_count > 1 else ''} with resolution {output_resolution}...")
    else:
        contents = args.prompt
        print(f"Generating image with resolution {output_resolution}...")

    # Try each model in fallback chain
    fallback_models = get_fallback_models()
    last_error = None
    response = None

    for model_name in fallback_models:
        print(f"Trying model: {model_name}...")
        try:
            # Only gemini-3 models support image_size; others use aspectRatio only
            is_gemini3 = "gemini-3" in model_name
            if is_gemini3:
                image_config = types.ImageConfig(image_size=output_resolution)
            else:
                image_config = types.ImageConfig()

            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    response_modalities=["TEXT", "IMAGE"],
                    image_config=image_config,
                )
            )

            # Check if response has image
            has_image = False
            if response.parts:
                for part in response.parts:
                    if part.inline_data is not None:
                        has_image = True
                        break

            if has_image:
                print(f"  ✓ Success with {model_name}")
                break
            else:
                print(f"  {model_name}: no image in response, trying next...")
                last_error = "No image in response"
                response = None
                continue

        except Exception as e:
            print(f"  {model_name} failed: {e}")
            last_error = e
            response = None
            continue

    if response is None:
        print(f"Error: All models failed. Last error: {last_error}", file=sys.stderr)
        sys.exit(1)

    # Process response and convert to PNG
    image_saved = False
    for part in response.parts:
        if part.text is not None:
            print(f"Model response: {part.text}")
        elif part.inline_data is not None:
            # Convert inline data to PIL Image and save as PNG
            from io import BytesIO

            # inline_data.data is already bytes, not base64
            image_data = part.inline_data.data
            if isinstance(image_data, str):
                # If it's a string, it might be base64
                import base64
                image_data = base64.b64decode(image_data)

            image = PILImage.open(BytesIO(image_data))

            # Ensure RGB mode for PNG (convert RGBA to RGB with white background if needed)
            if image.mode == 'RGBA':
                rgb_image = PILImage.new('RGB', image.size, (255, 255, 255))
                rgb_image.paste(image, mask=image.split()[3])
                rgb_image.save(str(output_path), 'PNG')
            elif image.mode == 'RGB':
                image.save(str(output_path), 'PNG')
            else:
                image.convert('RGB').save(str(output_path), 'PNG')
            image_saved = True

    if image_saved:
        full_path = output_path.resolve()
        print(f"\nImage saved: {full_path}")
        # OpenClaw parses MEDIA tokens and will attach the file on supported providers.
        print(f"MEDIA: {full_path}")
    else:
        print("Error: No image was generated in the response.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

