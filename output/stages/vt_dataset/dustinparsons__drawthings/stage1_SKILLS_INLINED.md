---
name: drawthings
description: Generate images with DrawThings (Stable Diffusion) via API. Use when creating images from text prompts, running image generation workflows, or batch generating images. DrawThings runs locally on Mac with MLX/CoreML acceleration.
metadata:
  openclaw:
    emoji: "🎨"
    requires:
      env: ["DRAWTHINGS_URL"]
---

# DrawThings Image Generation

Generate images using DrawThings, a local Stable Diffusion implementation for Mac with MLX/CoreML acceleration. DrawThings exposes an Automatic1111-compatible API for programmatic image generation.

## When to Use

Use this skill when you need to:
- Generate images from text prompts
- Create variations of a concept
- Batch generate multiple images
- Test different models/samplers/settings
- Generate images with specific dimensions or quality settings

## Configuration

Set the `DRAWTHINGS_URL` environment variable (defaults to http://127.0.0.1:7860):

```bash
export DRAWTHINGS_URL="http://127.0.0.1:7860"
```

Or configure in OpenClaw:
```bash
openclaw config set env.DRAWTHINGS_URL "http://127.0.0.1:7860"
```

## Quick Start

Generate a single image:
```bash
python3 scripts/generate.py "a cyberpunk cat in neon city"
```

With custom settings:
```bash
python3 scripts/generate.py "a cyberpunk cat" \
  --steps 20 \
  --cfg-scale 7.5 \
  --width 768 \
  --height 768 \
  --sampler "DPM++ 2M Karras"
```

Batch generation (5 variations):
```bash
python3 scripts/generate.py "a fantasy landscape" --batch-size 5
```

Save to specific location:
```bash
python3 scripts/generate.py "portrait photo" --output ./outputs/portrait.png
```

## API Usage

The skill provides a Python script that wraps the DrawThings API (Automatic1111-compatible):

**Main endpoint:** `POST /sdapi/v1/txt2img`

**Common parameters:**
- `prompt` - Text description of the image
- `negative_prompt` - What to avoid in the image
- `steps` - Number of diffusion steps (8-50, default: 20)
- `sampler_name` - Sampler algorithm (default: "DPM++ 2M Karras")
- `cfg_scale` - Classifier-free guidance scale (1.0-20.0, default: 7.0)
- `width` / `height` - Image dimensions (default: 512x512)
- `batch_size` - Number of images to generate (default: 1)
- `seed` - Random seed for reproducibility (-1 for random)

See `references/api-reference.md` for complete API documentation.

## Presets

**Fast (8 steps, UniPC Trailing):**
```bash
python3 scripts/generate.py "your prompt" --preset fast
```

**Quality (30 steps, DPM++ 2M Karras):**
```bash
python3 scripts/generate.py "your prompt" --preset quality
```

**NFT (optimized for 512x512 with good detail):**
```bash
python3 scripts/generate.py "your prompt" --preset nft
```

## Workflow Examples

**Character variations:**
```bash
python3 scripts/generate.py "electric sheep, glowing wool, cyberpunk" \
  --batch-size 10 \
  --steps 20 \
  --cfg-scale 7.5
```

**High-res output:**
```bash
python3 scripts/generate.py "detailed portrait" \
  --width 1024 \
  --height 1024 \
  --steps 30 \
  --sampler "DPM++ 2M Karras"
```

**Reproducible generation:**
```bash
python3 scripts/generate.py "landscape" --seed 42
# Re-run with same seed for identical output
```

## Output

Images are saved as PNG files with metadata embedded:
- Prompt, negative prompt
- Generation parameters (steps, sampler, cfg_scale, etc.)
- Timestamp and seed

Default location: `./drawthings_output_YYYYMMDD_HHMMSS.png`

## Troubleshooting

**"Connection refused"**
- Ensure DrawThings is running
- Check the API server is enabled in DrawThings preferences
- Verify the port matches (default: 7860)

**"Generation failed"**
- Check prompt length (max ~75 tokens per CLIP model)
- Reduce dimensions if out of memory
- Try a different sampler

**Slow generation**
- Use fewer steps (8-12 for drafts)
- Reduce image dimensions (512x512)
- Use faster samplers (UniPC, Euler A)

**Canvas display quirk (visual only)**
- DrawThings UI doesn't clear the canvas between generations
- New images appear to render on top of previous ones in the app
- This is purely cosmetic - API outputs are unaffected

## Tips

- **CFG Scale**: Lower (1-3) for creative/artistic, higher (7-12) for prompt adherence
- **Steps**: 8-12 for drafts, 20-30 for final images, 50+ rarely needed
- **Samplers**: UniPC/Euler A are fast, DPM++ 2M Karras is quality, LCM for ultra-fast
- **Dimensions**: Keep to multiples of 64 (512, 768, 1024)
- **Batch processing**: Use `--batch-size` for variations, not multiple script calls

## Models

DrawThings supports Stable Diffusion models. To change models:
1. Open DrawThings app
2. Select model from the UI
3. The API will use the currently selected model

See `references/models.md` for recommended models and download sources.

## [Additional Markdown]

### references/api-reference.md

## DrawThings API Reference

DrawThings exposes an Automatic1111-compatible REST API for programmatic image generation.

### Base URL

Default: `http://127.0.0.1:7860`

Configure via `$DRAWTHINGS_URL` environment variable.

### Text-to-Image Generation

**Endpoint:** `POST /sdapi/v1/txt2img`

**Request Body:**

```json
{
  "prompt": "a cute cat in a cyberpunk city",
  "negative_prompt": "blurry, low quality",
  "steps": 20,
  "sampler_name": "DPM++ 2M Karras",
  "cfg_scale": 7.0,
  "width": 512,
  "height": 512,
  "batch_size": 1,
  "seed": -1
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Text description of the image to generate |
| `negative_prompt` | string | `""` | What to avoid in the image |
| `steps` | integer | `20` | Number of diffusion steps (8-150) |
| `sampler_name` | string | `"DPM++ 2M Karras"` | Sampling algorithm |
| `cfg_scale` | float | `7.0` | Classifier-free guidance scale (1.0-30.0) |
| `width` | integer | `512` | Image width (64-2048, multiples of 64) |
| `height` | integer | `512` | Image height (64-2048, multiples of 64) |
| `batch_size` | integer | `1` | Number of images to generate (1-8) |
| `seed` | integer | `-1` | Random seed (-1 for random) |

**Available Samplers:**

- `"DPM++ 2M Karras"` - High quality, balanced speed
- `"DPM++ 2M"` - Similar to Karras, slightly different noise schedule
- `"Euler A"` - Fast, good for drafts
- `"Euler"` - Deterministic version of Euler A
- `"UniPC Trailing"` - Very fast, 8-12 steps
- `"LCM"` - Ultra-fast, requires LCM models
- `"DDIM"` - Classic sampler
- `"PLMS"` - Classic sampler

**Response:**

```json
{
  "images": ["base64_encoded_png_1", "base64_encoded_png_2"],
  "parameters": {
    "prompt": "a cute cat in a cyberpunk city",
    "steps": 20,
    "sampler_name": "DPM++ 2M Karras",
    "cfg_scale": 7.0,
    "seed": 1234567890,
    "width": 512,
    "height": 512
  },
  "info": "{\"seed\": 1234567890, \"all_prompts\": [...], ...}"
}
```

The `images` array contains base64-encoded PNG data. The `info` field is a JSON string with detailed generation metadata.

### Get Options

**Endpoint:** `GET /sdapi/v1/options`

Returns current DrawThings configuration including available models, samplers, and settings.

### Set Options

**Endpoint:** `POST /sdapi/v1/options`

Update DrawThings configuration (e.g., change active model).

**Example:**
```json
{
  "sd_model_checkpoint": "model_name.safetensors"
}
```

### Get Models

**Endpoint:** `GET /sdapi/v1/sd-models`

Returns list of available Stable Diffusion models.

**Response:**
```json
[
  {
    "title": "sd_xl_base_1.0",
    "model_name": "sd_xl_base_1.0",
    "hash": "..."
  }
]
```

### Get Samplers

**Endpoint:** `GET /sdapi/v1/samplers`

Returns list of available sampling algorithms.

**Response:**
```json
[
  {"name": "DPM++ 2M Karras"},
  {"name": "Euler A"},
  {"name": "UniPC Trailing"}
]
```

### Progress Polling

**Endpoint:** `GET /sdapi/v1/progress`

Check generation progress for long-running operations.

**Response:**
```json
{
  "progress": 0.65,
  "eta_relative": 12.5,
  "state": {
    "sampling_step": 13,
    "sampling_steps": 20
  }
}
```

### Interrupt Generation

**Endpoint:** `POST /sdapi/v1/interrupt`

Stop the current generation.

## Tips

**CFG Scale Guidelines:**
- 1.0-3.0: Highly creative, may drift from prompt
- 5.0-8.0: Balanced (recommended)
- 10.0-15.0: Very literal interpretation
- 15.0+: Often over-saturated

**Steps Guidelines:**
- 8-12: Fast drafts (UniPC/Euler A)
- 20-30: Standard quality (DPM++ 2M Karras)
- 50+: Diminishing returns

**Dimension Guidelines:**
- Use multiples of 64 (512, 576, 640, 768, 1024)
- SD 1.5 models trained on 512x512
- SDXL models trained on 1024x1024
- Non-square ratios supported (e.g., 768x512 for landscape)

**Batch Size:**
- Generates variations with different seeds
- Uses same prompt/settings for all images
- Faster than multiple separate requests

### references/models.md

## Recommended Models for DrawThings

DrawThings supports Stable Diffusion 1.5, SDXL, and custom fine-tuned models.

### Stable Diffusion 1.5 Models

**Base Models:**
- **sd-v1-5.safetensors** - Original SD 1.5, good all-rounder
- **realisticVision** - Photorealistic images
- **dreamshaper** - Artistic/creative style
- **deliberate** - Balanced realism and creativity

**Resolution:** 512x512 native (can upscale)

### SDXL Models

**Base Models:**
- **sd_xl_base_1.0.safetensors** - Base SDXL model
- **juggernautXL** - Photorealistic SDXL variant
- **dreamshaper-xl** - Artistic SDXL variant

**Resolution:** 1024x1024 native (better quality at higher res)

### Specialized Models

**Art Styles:**
- **midjourney-v6** - Midjourney-like aesthetic
- **stable-diffusion-v2-aesthetic** - Aesthetic scoring

**Anime/Illustration:**
- **anything-v5** - Anime style
- **waifu-diffusion** - Anime characters

**Architecture/Design:**
- **openjourney** - Architectural visualization
- **redshift-diffusion** - 3D rendered look

### LoRA Models

DrawThings supports LoRA (Low-Rank Adaptation) models for style transfer and fine-tuning:

- Place LoRA files in DrawThings LoRA directory
- Select via UI before generation
- Typically use weight 0.5-1.0

**Popular LoRAs:**
- **detail-tweaker** - Enhance details
- **add-more-details** - Increase image complexity
- **film-grain** - Analog photography look

### Model Downloads

**CivitAI:** https://civitai.com
- Largest community model repository
- Rating system and examples
- Download `.safetensors` format

**Hugging Face:** https://huggingface.co/models
- Official model hub
- Stable Diffusion 1.5: `runwayml/stable-diffusion-v1-5`
- SDXL: `stabilityai/stable-diffusion-xl-base-1.0`

### Installation

1. Download model file (`.safetensors` or `.ckpt`)
2. Open DrawThings app
3. Go to Model Manager
4. Import model file
5. Select model from dropdown

### Model Selection Tips

**For speed:** SD 1.5 models (512x512)
**For quality:** SDXL models (1024x1024)
**For photorealism:** realisticVision, juggernautXL
**For art/illustration:** dreamshaper, anything-v5
**For specific styles:** Use LoRAs on base models

### Memory Usage

| Model Type | VRAM/RAM | Generation Time (M2) |
|------------|----------|---------------------|
| SD 1.5 (512x512) | ~4GB | 10-15s @ 20 steps |
| SDXL (1024x1024) | ~8GB | 30-45s @ 20 steps |
| SD 1.5 + LoRA | ~4.5GB | 12-18s @ 20 steps |

DrawThings uses MLX/CoreML on Mac, so RAM is shared with GPU.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dustinparsons",
  "slug": "drawthings",
  "displayName": "DrawThings Image Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770524587708,
    "commit": "https://github.com/openclaw/skills/commit/b87583315e584838d742cb726cdce694238e2f19"
  },
  "history": []
}
```

### scripts/generate.py

```python
#!/usr/bin/env python3
"""
DrawThings Image Generation Script

Generate images using the DrawThings API (Automatic1111-compatible).
"""

import argparse
import base64
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip3 install requests", file=sys.stderr)
    sys.exit(1)


PRESETS = {
    "fast": {
        "steps": 8,
        "sampler_name": "UniPC Trailing",
        "cfg_scale": 1.0,
    },
    "quality": {
        "steps": 30,
        "sampler_name": "DPM++ 2M Karras",
        "cfg_scale": 7.5,
    },
    "nft": {
        "steps": 20,
        "sampler_name": "DPM++ 2M Karras",
        "cfg_scale": 7.0,
        "width": 512,
        "height": 512,
    },
}


def generate_image(
    prompt: str,
    negative_prompt: str = "",
    steps: int = 20,
    sampler_name: str = "DPM++ 2M Karras",
    cfg_scale: float = 7.0,
    width: int = 512,
    height: int = 512,
    batch_size: int = 1,
    seed: int = -1,
    api_url: Optional[str] = None,
) -> dict:
    """Generate image(s) using DrawThings API."""
    
    if api_url is None:
        api_url = os.environ.get("DRAWTHINGS_URL", "http://127.0.0.1:7860")
    
    endpoint = f"{api_url.rstrip('/')}/sdapi/v1/txt2img"
    
    payload = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "steps": steps,
        "sampler_name": sampler_name,
        "cfg_scale": cfg_scale,
        "width": width,
        "height": height,
        "batch_size": batch_size,
        "seed": seed,
    }
    
    try:
        response = requests.post(endpoint, json=payload, timeout=300)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        print(f"Error: Cannot connect to DrawThings at {api_url}", file=sys.stderr)
        print("Make sure DrawThings is running and API server is enabled.", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.Timeout:
        print("Error: Request timed out (>300s). Try reducing steps or dimensions.", file=sys.stderr)
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP {e.response.status_code}", file=sys.stderr)
        print(e.response.text, file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def save_images(result: dict, output_path: Optional[str] = None, prompt: str = "") -> list[str]:
    """Save generated images to disk."""
    
    images = result.get("images", [])
    if not images:
        print("Error: No images in response", file=sys.stderr)
        sys.exit(1)
    
    saved_paths = []
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    for idx, img_base64 in enumerate(images):
        # Decode base64 image
        img_data = base64.b64decode(img_base64)
        
        # Determine output path
        if output_path:
            if len(images) == 1:
                path = Path(output_path)
            else:
                # Multiple images: append index
                path = Path(output_path)
                path = path.parent / f"{path.stem}_{idx+1}{path.suffix}"
        else:
            # Default naming
            suffix = f"_{idx+1}" if len(images) > 1 else ""
            path = Path(f"drawthings_output_{timestamp}{suffix}.png")
        
        # Create parent directory if needed
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write image
        path.write_bytes(img_data)
        saved_paths.append(str(path))
        print(f"Saved: {path}")
    
    # Save generation info
    info = result.get("info", {})
    if isinstance(info, str):
        try:
            info = json.loads(info)
        except:
            pass
    
    if info and saved_paths:
        info_path = Path(saved_paths[0]).with_suffix(".json")
        info_data = {
            "prompt": prompt,
            "parameters": info,
            "timestamp": timestamp,
            "files": saved_paths,
        }
        info_path.write_text(json.dumps(info_data, indent=2))
        print(f"Info: {info_path}")
    
    return saved_paths


def main():
    parser = argparse.ArgumentParser(
        description="Generate images with DrawThings",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "a cute cat"
  %(prog)s "cyberpunk city" --steps 30 --cfg-scale 8
  %(prog)s "landscape" --preset quality --width 1024 --height 1024
  %(prog)s "character design" --batch-size 5 --output ./outputs/character.png
        """
    )
    
    parser.add_argument("prompt", help="Text prompt describing the image")
    parser.add_argument("--negative-prompt", default="", help="Negative prompt (what to avoid)")
    parser.add_argument("--steps", type=int, default=20, help="Number of diffusion steps (default: 20)")
    parser.add_argument("--sampler", "--sampler-name", dest="sampler_name", 
                        default="DPM++ 2M Karras", help="Sampler algorithm (default: DPM++ 2M Karras)")
    parser.add_argument("--cfg-scale", type=float, default=7.0, 
                        help="Classifier-free guidance scale (default: 7.0)")
    parser.add_argument("--width", type=int, default=512, help="Image width (default: 512)")
    parser.add_argument("--height", type=int, default=512, help="Image height (default: 512)")
    parser.add_argument("--batch-size", type=int, default=1, help="Number of images to generate (default: 1)")
    parser.add_argument("--seed", type=int, default=-1, help="Random seed (-1 for random)")
    parser.add_argument("--output", "-o", help="Output file path (default: auto-generated)")
    parser.add_argument("--api-url", help="DrawThings API URL (default: $DRAWTHINGS_URL or http://127.0.0.1:7860)")
    parser.add_argument("--preset", choices=PRESETS.keys(), help="Use preset configuration")
    parser.add_argument("--json", action="store_true", help="Output raw JSON response")
    
    args = parser.parse_args()
    
    # Apply preset if specified
    if args.preset:
        preset = PRESETS[args.preset]
        for key, value in preset.items():
            # Only override if not explicitly set
            if key == "steps" and args.steps == 20:  # default
                args.steps = value
            elif key == "sampler_name" and args.sampler_name == "DPM++ 2M Karras":  # default
                args.sampler_name = value
            elif key == "cfg_scale" and args.cfg_scale == 7.0:  # default
                args.cfg_scale = value
            elif key == "width" and args.width == 512:  # default
                args.width = value
            elif key == "height" and args.height == 512:  # default
                args.height = value
    
    # Generate
    print(f"Generating {args.batch_size} image(s) with prompt: {args.prompt[:60]}...")
    print(f"Settings: {args.steps} steps, {args.sampler_name}, CFG {args.cfg_scale}, {args.width}x{args.height}")
    
    result = generate_image(
        prompt=args.prompt,
        negative_prompt=args.negative_prompt,
        steps=args.steps,
        sampler_name=args.sampler_name,
        cfg_scale=args.cfg_scale,
        width=args.width,
        height=args.height,
        batch_size=args.batch_size,
        seed=args.seed,
        api_url=args.api_url,
    )
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        save_images(result, args.output, args.prompt)
    
    print("Done!")


if __name__ == "__main__":
    main()
```

