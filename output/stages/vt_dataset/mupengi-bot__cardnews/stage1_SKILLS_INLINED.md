---
name: cardnews
description: Generate Instagram-ready card news (카드뉴스) image sets. Use when creating a series of 5 slide images from a topic — includes content planning, image generation via nano-banana-pro, PNG→JPG conversion, caption writing, and Instagram upload preparation. Triggers on requests for card news, 카드뉴스, Instagram carousel posts, or slide-based visual content.
author: 무펭이 🐧
---

# Card News (카드뉴스) Pipeline 🐧

Topic → 5-slide plan → image generation → JPG conversion → caption → Instagram upload.

## Workflow

### 1. Content Planning

Given a topic, plan 5 slides:

| Slide | Role | Content |
|-------|------|---------|
| 1 | Hook | Bold question or surprising statement to stop scrolling |
| 2 | Problem/Context | Why this matters |
| 3 | Core insight | Key information or explanation |
| 4 | Detail/Example | Supporting evidence or practical example |
| 5 | CTA/Summary | Takeaway + follow/save prompt + 🐧 branding |

### 2. Image Generation (nano-banana-pro)

Generate each slide as 1024×1024 PNG using the nano-banana-pro skill:

```bash
# Path may vary based on installation
uv run <openclaw-install-dir>/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "<slide prompt>" --filename "cardnews-TOPIC-N.png" --resolution 1K
```

**Prompt structure per slide:**
- Include exact Korean text to render (in quotes)
- Specify: dark background, neon cyan (#00FFFF) accent text, white primary text
- Include 🐧 penguin emoji on slide 5
- No English unless the topic requires it

See `references/design-guide.md` for visual style rules.

### 3. PNG → JPG Conversion

Instagram rejects PNG frequently. Always convert:

```bash
python3 {baseDir}/scripts/convert_jpg.py cardnews-topic-1.png cardnews-topic-2.png ...
```

Outputs `*-ig.jpg` files (1024×1024, quality 92).

### 4. Caption Writing

Write an Instagram caption in Korean:
- 1-2 line hook matching slide 1
- 3-5 hashtags (mix of broad + niche)
- End with CTA: "저장하고 나중에 다시 보세요 📌"

### 5. Instagram Upload

Use the browser-based upload flow documented in TOOLS.md ("인스타그램 게시물 업로드" section). Upload all 5 JPG files as a carousel post.

---
> 🐧 Built by **무펭이** — [무펭이즘(Mupengism)](https://github.com/mupeng) 생태계 스킬

## [Additional Markdown]

### references/design-guide.md

# 카드뉴스 디자인 가이드

## Color Palette

| Role | Color | Hex |
|------|-------|-----|
| Background | Black/very dark | #000000–#0A0A0A |
| Primary text | White | #FFFFFF |
| Accent text | Neon cyan | #00FFFF |
| Highlight glow | Purple | #8B00FF |
| Secondary accent | Neon pink (optional) | #FF00FF |

## Typography Rules (in prompt)

- **Slide title (hook):** Large, bold, centered — specify "large bold Korean text"
- **Accent lines:** Neon cyan color, slightly smaller
- **Body text:** White, medium size
- **Maximum 3 lines of text per slide** — readability on mobile
- **No small text** — minimum perceived size ~40pt equivalent

## Layout Principles

- **Center-aligned text** vertically and horizontally
- **Dark background with subtle light effects** (purple glow streaks, lens flares)
- **No busy backgrounds** — text readability is priority #1
- **Slide 5:** Include 🐧 penguin at bottom center as brand mark
- **Consistent style across all 5 slides** — same background treatment, same text style

## Prompt Template

```
A 1024x1024 card news slide with pure black background and subtle purple light streaks.
Large bold centered Korean text: "텍스트 내용"
Below in neon cyan (#00FFFF) glowing text: "강조 텍스트"
Clean, modern, Instagram-ready. No other elements.
```

## Image Specs

- Resolution: 1024×1024 (1:1 square)
- Format: Generate as PNG, convert to JPG for upload
- Quality: JPG 92%
- File naming: `cardnews-{topic}-{N}.png` → `cardnews-{topic}-{N}-ig.jpg`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mupengi-bot",
  "slug": "cardnews",
  "displayName": "Cardnews",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771151219482,
    "commit": "https://github.com/openclaw/skills/commit/1372479bf0bff6d72fc5c75065d102939365972d"
  },
  "history": []
}
```

### scripts/convert_jpg.py

```python
#!/usr/bin/env python3
"""Convert PNG card news images to Instagram-ready JPG files.

Usage:
    python3 convert_jpg.py image1.png image2.png ...
    python3 convert_jpg.py *.png --size 1080
    python3 convert_jpg.py *.png --quality 95

Output: *-ig.jpg files in the same directory.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow", "-q"])
    from PIL import Image


def convert(src: str, size: int = 1024, quality: int = 92) -> str:
    img = Image.open(src).convert("RGB")
    if img.size != (size, size):
        img = img.resize((size, size), Image.LANCZOS)
    out = str(Path(src).with_suffix("")) + "-ig.jpg"
    img.save(out, "JPEG", quality=quality)
    print(f"✅ {Path(src).name} → {Path(out).name}")
    return out


def main():
    parser = argparse.ArgumentParser(description="PNG → JPG converter for Instagram")
    parser.add_argument("files", nargs="+", help="PNG files to convert")
    parser.add_argument("--size", type=int, default=1024, help="Output size (square, default 1024)")
    parser.add_argument("--quality", type=int, default=92, help="JPEG quality (default 92)")
    args = parser.parse_args()

    results = []
    for f in args.files:
        if not Path(f).exists():
            print(f"⚠️  {f} not found, skipping")
            continue
        results.append(convert(f, args.size, args.quality))

    print(f"\n🎉 Converted {len(results)} files")
    for r in results:
        print(f"   {r}")


if __name__ == "__main__":
    main()
```

