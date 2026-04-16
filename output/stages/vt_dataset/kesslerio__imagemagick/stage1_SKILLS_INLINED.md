# ImageMagick Moltbot Skill

Comprehensive ImageMagick operations for image manipulation in Moltbot.

## Installation

**macOS:**
```bash
brew install imagemagick
```

**Linux:**
```bash
sudo apt install imagemagick  # Debian/Ubuntu
sudo dnf install ImageMagick  # Fedora
```

**Verify:**
```bash
convert --version
```

## Available Operations

### 1. Remove Background (white/solid color → transparent)
```bash
./scripts/remove-bg.sh input.png output.png [tolerance] [color]
```

| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| input.png | — | — | Source image |
| output.png | — | — | Output transparent PNG |
| tolerance | 20 | 0-255 | Color matching fuzz factor |
| color | #FFFFFF | hex | Color to remove |

**Examples:**
```bash
./scripts/remove-bg.sh icon.png icon-clean.png              # default white
./scripts/remove-bg.sh icon.png icon-clean.png 30           # loose tolerance
./scripts/remove-bg.sh icon.png icon-clean.png 10 "#000000" # remove black
```

### 2. Resize Image
```bash
convert input.png -resize 256x256 output.png
```

### 3. Convert Format
```bash
convert input.png output.webp          # PNG → WebP
convert input.jpg output.png           # JPG → PNG
convert input.png -quality 80 output.jpg  # Compress
```

### 4. Rounded Corners (iOS style)
```bash
convert input.png -alpha set -virtual pixel transparent \
    -distort viewport 512x512+0+0 \
    -channel A -blur 0x10 -threshold 50% \
    output-rounded.png
```

### 5. Add Watermark
```bash
convert base.png watermark.png -gravity southeast -composite output.png
```

### 6. Batch Thumbnail Generation
```bash
for f in *.png; do convert "$f" -resize 128x128 "thumbs/$f"; done
```

### 7. Color Adjustments
```bash
convert input.png -brightness-contrast 10x0 output.png      # brighter
convert input.png -grayscale output.png                     # grayscale
convert input.png -modulate 100,150,100 output.png          # more saturation
```

## Common Patterns

### Flat Icon → Transparent Background
```bash
./scripts/remove-bg.sh icon.png icon-clean.png 15
```

### Generate App Icon Set (iOS)
```bash
for size in 1024 512 256 128 64 32 16; do
    convert icon.png -resize ${size}x${size} icon-${size}.png
done
```

### Optimize for Web
```bash
convert large.png -quality 85 -resize 2000x2000\> optimized.webp
```

## Tips

- **Higher tolerance (20-50):** Better for anti-aliased edges, may remove some foreground
- **Lower tolerance (5-15):** Preserves detail, may leave color fringes
- **For flat icons:** 10-20 usually works best
- Use `-quality` for JPEG/WebP compression (0-100)
- Use `-strip` to remove metadata for smaller files

## [Additional Markdown]

### README.md

# ImageMagick Moltbot Skill

Comprehensive ImageMagick operations for Moltbot — background removal, resizing, format conversion, watermarks, thumbnails, and more.

## Quick Start

```bash
# Install ImageMagick
brew install imagemagick  # macOS
sudo apt install imagemagick  # Linux

# Remove white background from an icon
./scripts/remove-bg.sh icon.png icon-clean.png
```

## Features

- 🖼️ **Background Removal** — Strip white/solid backgrounds with configurable tolerance
- 📐 **Resize** — Scale images to any dimension
- 🔄 **Format Conversion** — PNG ↔ WebP ↔ JPG ↔ GIF
- 💧 **Watermarks** — Overlay logos or text
- 📸 **Thumbnails** — Batch generate previews
- 🎨 **Color Adjustments** — Brightness, contrast, saturation, grayscale

## Documentation

See [SKILL.md](SKILL.md) for full usage examples and patterns.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "imagemagick",
  "displayName": "ImageMagick Operations",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769838094531,
    "commit": "https://github.com/clawdbot/skills/commit/aed4981e0899623fff218218dd56203b4cdd545d"
  },
  "history": []
}
```

### scripts/remove-bg.sh

```shell
#!/usr/bin/env bash
#
# Remove solid background color from image to create transparent PNG
#
# Usage: ./remove-bg.sh <input.png> <output.png> [tolerance] [target_color]
#
# Args:
#   input.png      - Source image
#   output.png     - Output transparent PNG
#   tolerance      - Color matching tolerance (default: 20, range: 0-255)
#   target_color   - Color to remove (default: white "#FFFFFF")
#
# Examples:
#   ./remove-bg.sh icon.png icon-clean.png                    # remove white
#   ./remove-bg.sh icon.png icon-clean.png 30                 # loose tolerance
#   ./remove-bg.sh icon.png icon-clean.png 10 "#000000"       # remove black

set -euo pipefail

INPUT="${1:-}"
OUTPUT="${2:-}"
TOLERANCE="${3:-20}"
TARGET_COLOR="${4:-#FFFFFF}"

if [[ -z "$INPUT" || -z "$OUTPUT" ]]; then
    echo "Usage: $0 <input.png> <output.png> [tolerance] [target_color]"
    echo ""
    echo "Args:"
    echo "  input.png       Source image"
    echo "  output.png      Output transparent PNG"
    echo "  tolerance       Color matching tolerance (default: 20, range: 0-255)"
    echo "  target_color    Color to remove (default: white #FFFFFF)"
    echo ""
    echo "Examples:"
    echo "  $0 icon.png icon-clean.png"
    echo "  $0 icon.png icon-clean.png 30"
    echo "  $0 icon.png icon-clean.png 10 \"#000000\""
    exit 1
fi

if ! command -v convert &> /dev/null; then
    echo "Error: ImageMagick 'convert' not found."
    echo "Install with: brew install imagemagick (macOS) or apt install imagemagick (Linux)"
    exit 1
fi

if [[ ! -f "$INPUT" ]]; then
    echo "Error: Input file '$INPUT' not found"
    exit 1
fi

echo "Removing background color: $TARGET_COLOR with tolerance $TOLERANCE"
echo "Input: $INPUT → Output: $OUTPUT"

convert "$INPUT" \
    -fuzz "${TOLERANCE}%" \
    -fill none \
    -draw "color 0,0 floodfill" \
    "$OUTPUT"

echo "Done! Transparency saved to $OUTPUT"

# Show file size comparison
INPUT_SIZE=$(stat -f%z "$INPUT" 2>/dev/null || stat -c%s "$INPUT" 2>/dev/null)
OUTPUT_SIZE=$(stat -f%z "$OUTPUT" 2>/dev/null || stat -c%s "$OUTPUT" 2>/dev/null)
echo "Size: $(($INPUT_SIZE / 1024))KB → $(($OUTPUT_SIZE / 1024))KB"
```

### skill.json

```json
{
  "name": "imagemagick-moltbot-skill",
  "description": "Comprehensive ImageMagick operations for Moltbot — bg removal, resizing, format conversion, color adjustments, watermarks, and more",
  "keywords": ["image", "imagemagick", "convert", "transparent", "resize", "convert", "watermark", "thumbnail", "icons"],
  "scripts": {
    "remove-bg": "./scripts/remove-bg.sh"
  },
  "requires": {
    "bins": ["convert"],
    "env": []
  },
  "install": {
    "macos": "brew install imagemagick",
    "linux": "sudo apt install imagemagick"
  }
}
```

