---
name: color-palette
version: 1.1.1
description: Extract a color palette from an image and return HEX/RGB values with optional swatch image.
author: qrost
permissions:
  - shell:exec
---

# Color Palette

Extract dominant colors from a photo and get HEX/RGB values for use in design tools or mood boards.

## Dependencies

- `Pillow` (image handling; required)
- `colorgram` (optional; better dominant-color extraction; `pip install colorgram.py`)
- `matplotlib` (optional; only if generating swatch image with `--output`)

**Setup:** OpenClaw does not install Python packages automatically. After installing this skill, run once: `pip install -r requirements.txt` (from the skill folder or pass the path). If a script fails with `ModuleNotFoundError`, install the missing package.

## Usage

### Extract palette from an image

**Parameters:**

- `image`: Path to the image file (JPEG, PNG, etc.).
- `-n`, `--num-colors`: Number of colors to extract (default 5, max 20).
- `--output`: Optional path to save a swatch PNG.

```bash
python3 scripts/extract_palette.py /path/to/photo.jpg
python3 scripts/extract_palette.py /path/to/photo.jpg -n 8 --output palette_swatch.png
```

Output: one line per color with HEX and RGB (e.g. `#2A4B7C  RGB(42, 75, 124)`). If `--output` is set, a simple swatch image is saved.

## Sending images to Telegram

These skills are used from the OpenClaw Telegram conversation. To show the user a picture, the agent must (1) run the script with an **image output path** (PNG or JPG), then (2) **send that file** to the conversation using the OpenClaw message/media tool. For this skill: use `--output <path>.png` so you have an image to send; then send that PNG to the user.

**OpenClaw allowed paths:** The message tool only sends files from allowed dirs (`~/.openclaw/media/`, `~/.openclaw/agents/`, or system temp e.g. `/tmp`). Use e.g. `--output ~/.openclaw/media/palette.png` or `--output /tmp/palette.png`; do not use the skill install directory or sending will fail.

**Agent behavior:** When the user asks to extract colors from an image (or sends an image for a palette), **run the script directly** with `exec`: save the image to a temp path if needed, run `extract_palette.py <image_path> -n <N> --output <path>.png` with `<path>` under an allowed dir, return the HEX/RGB text and send the swatch PNG. Do not ask for confirmation; execute and return the palette and image.

## Examples

**User:** "Extract 5 colors from this image" (with image attached).  
**Action:** Save the image to a temp path, run `extract_palette.py <path> -n 5 --output /tmp/palette.png`, return the HEX/RGB list and send the swatch PNG.

**User:** "Give me a color palette from [image] and save the swatch as swatch.png."  
**Action:** Run with `--output swatch.png`, return the palette text and send the image.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qrost",
  "slug": "color-palette",
  "displayName": "Color Palette Generator",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771637608347,
    "commit": "https://github.com/openclaw/skills/commit/330b2b52acbd4a7f566dae3f63358a6aaee92f88"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "Color Palette",
  "tagline": "Extract dominant colors from an image; get HEX/RGB and optional swatch PNG for design and mood boards.",
  "description": "Extract a color palette from any photo: returns HEX and RGB values and optionally saves a swatch image (PNG). Uses Pillow with optional colorgram for better extraction. For designers and architects who need quick color extraction from reference images.",
  "category": "utility",
  "tags": ["color", "palette", "design", "image", "hex", "rgb"],
  "version": "1.1.1",
  "license": "MIT",
  "pricing": "free",
  "support_url": "https://github.com/QROST",
  "homepage": "https://github.com/QROST"
}
```

### requirements.txt

```text
Pillow
colorgram.py
matplotlib
```

### scripts/extract_palette.py

```python
#!/usr/bin/env python3
"""
Extract a color palette from an image. Outputs HEX and RGB for each dominant color.
Uses colorgram if available, else a Pillow-based fallback.
"""
import argparse
import sys

try:
    import colorgram
    HAS_COLORGRAM = True
except ImportError:
    HAS_COLORGRAM = False

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow", file=sys.stderr)
    sys.exit(1)


def extract_with_colorgram(image_path: str, n: int):
    colors = colorgram.extract(image_path, n)
    return [(c.rgb.r, c.rgb.g, c.rgb.b) for c in colors]


def extract_with_pillow(image_path: str, n: int):
    from collections import Counter
    img = Image.open(image_path).convert("RGB")
    img.thumbnail((150, 150))
    pixels = list(img.getdata())
    # Quantize to reduce distinct colors (e.g. 32 levels per channel)
    def q(c):
        return (c[0] // 32 * 32, c[1] // 32 * 32, c[2] // 32 * 32)
    counted = Counter(q(p) for p in pixels)
    return [c for c, _ in counted.most_common(n)]


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return "#{:02x}{:02x}{:02x}".format(r, g, b).upper()


def main():
    parser = argparse.ArgumentParser(description="Extract color palette from an image.")
    parser.add_argument("image", help="Path to image file")
    parser.add_argument("-n", "--num-colors", type=int, default=5, help="Number of colors (default 5)")
    parser.add_argument("--output", default="", help="Optional: save swatch PNG to this path")
    args = parser.parse_args()

    if args.num_colors < 1 or args.num_colors > 20:
        print("Error: --num-colors must be between 1 and 20", file=sys.stderr)
        sys.exit(1)

    try:
        if HAS_COLORGRAM:
            colors = extract_with_colorgram(args.image, args.num_colors)
        else:
            colors = extract_with_pillow(args.image, args.num_colors)
    except Exception as e:
        print(f"Error reading image: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"Palette ({len(colors)} colors) from {args.image}")
    print("-" * 40)
    for i, (r, g, b) in enumerate(colors, 1):
        hex_val = rgb_to_hex(r, g, b)
        print(f"  {i}. {hex_val}  RGB({r}, {g}, {b})")

    if args.output:
        try:
            import matplotlib.pyplot as plt
            import matplotlib.patches as mpatches
            fig, ax = plt.subplots(1, len(colors), figsize=(2 * len(colors), 2))
            if len(colors) == 1:
                ax = [ax]
            for i, (r, g, b) in enumerate(colors):
                ax[i].add_patch(mpatches.Rectangle((0, 0), 1, 1, facecolor=(r/255, g/255, b/255)))
                ax[i].set_title(rgb_to_hex(r, g, b), fontsize=10)
                ax[i].set_xlim(0, 1)
                ax[i].set_ylim(0, 1)
                ax[i].axis("off")
            plt.tight_layout()
            plt.savefig(args.output)
            print(f"Swatch saved to {args.output}")
        except Exception as e:
            print(f"Could not save swatch: {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
```

