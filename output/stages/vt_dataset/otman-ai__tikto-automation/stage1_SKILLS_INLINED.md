# TikTok Carousel Generation Skill (openclaw-style)

Short description
-----------------
This skill generates a 6-slide TikTok carousel (portrait images + text overlays), drafts a TikTok post using a draft API (Postiz in this repository), and outputs a ready-to-review caption. The focus is cost-effective, reproducible content generation and automating as much of the drafting process as possible while keeping final publishing manual.

Quick install & run
-------------------
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Create environment variables: `OPENAI_API_KEY` (for image/text generation) and `POSTIZ_API_KEY` (optional, for uploading and creating drafts).
4. Run the generator (examples in `README.md` / `scripts/`).

What this skill contains
-----------------------
- `tiktok_content_gen.py` — orchestrator: creates hook, locked architecture, images, captions and can upload a draft.
- `postiz_api_integration.py` — small Postiz client used to upload media and create drafts (keeps drafts private by default).
- `scripts/generate.py` — thin CLI wrapper to run generation locally.
- `scripts/upload.py` — CLI wrapper to upload generated images and create a draft.
- `requirements.txt` — Python dependencies.

Inputs / outputs (contract)
--------------------------
- Inputs: target persona/topic, optional prompt seeds, number of slides (default 6), style hints.
- Outputs: `images/final_slide_{i}.png`, `caption.txt`, optional Postiz draft (returns draft id/url).

Security & cost notes
---------------------
- Keep API keys out of source control and use environment variables.
- Image generation costs depend on the model (DALL·E 3 or similar). Use batching or lower-res variants for cost savings.

Installation details and examples are in `README.md` inside this folder.

## [Additional Markdown]

### README.md

TikTok Skill (openclaw-style)
=================================

Purpose
-------
This folder contains a small skill for generating TikTok image carousels and drafting posts to a draft-upload service (Postiz). It's designed to be simple, cost-aware, and easy to extend.

Quick start
-----------
1. Install dependencies in a venv:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

2. Set environment variables (example):

```powershell
$env:OPENAI_API_KEY = 'sk-...'
$env:POSTIZ_API_KEY = 'postiz-...'
```

3. Generate locally (uses placeholder images if no OPENAI_API_KEY):

```powershell
python scripts\generate.py "small kitchen makeover" --out images --slides 6
```

4. Upload and create draft (Postiz service must be configured):

```powershell
python scripts\upload.py images\final_slide_*.png --caption "My AI-generated carousel"
```

Files
-----
- `tiktok_content_gen.py` — orchestrator and image/text utilities.
- `postiz_api_integration.py` — Postiz API client.
- `scripts/generate.py` — CLI wrapper for generation.
- `scripts/upload.py` — CLI wrapper for uploading images and creating draft.

Notes
-----
- Keep keys out of source control. Use environment variables or a secrets manager.
- The implementation includes placeholder behavior so you can test end-to-end without incurring API costs.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "otman-ai",
  "slug": "tikto-automation",
  "displayName": "tiktok-carousel",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771782291283,
    "commit": "https://github.com/openclaw/skills/commit/7ce03657ca82d5971bb05e96f602df797a103477"
  },
  "history": []
}
```

### postiz_api_integration.py

```python
import os
import requests
from pathlib import Path
from typing import List, Dict, Any, Optional

POSTIZ_API_KEY = os.getenv("POSTIZ_API_KEY")
POSTIZ_API_URL = os.getenv("POSTIZ_API_URL", "https://api.postiz.com/v1")


class PostizError(Exception):
    pass


def _auth_headers() -> Dict[str, str]:
    if not POSTIZ_API_KEY:
        raise PostizError("POSTIZ_API_KEY is not set in environment")
    return {"Authorization": f"Bearer {POSTIZ_API_KEY}"}


def upload_media_to_postiz(file_path: str) -> Dict[str, Any]:
    """Uploads a local image file to Postiz and returns the parsed JSON response.

    Returns a dict with at least an `id` or `url` depending on API.
    """
    p = Path(file_path)
    if not p.exists():
        raise PostizError(f"file not found: {file_path}")

    url = f"{POSTIZ_API_URL}/media/upload"
    headers = _auth_headers()
    with p.open('rb') as fh:
        files = {'file': fh}
        resp = requests.post(url, headers=headers, files=files)
    try:
        resp.raise_for_status()
    except Exception as e:
        raise PostizError(f"upload failed: {e} - {resp.text}")
    return resp.json()


def create_tiktok_draft(media_ids: List[str], caption: str, privacy_level: str = "SELF_ONLY") -> Dict[str, Any]:
    url = f"{POSTIZ_API_URL}/tiktok/create_draft"
    headers = _auth_headers()
    headers.update({"Content-Type": "application/json"})
    payload = {
        "type": "carousel",
        "media_ids": media_ids,
        "caption": caption,
        "privacy_level": privacy_level,
    }
    resp = requests.post(url, headers=headers, json=payload)
    try:
        resp.raise_for_status()
    except Exception as e:
        raise PostizError(f"create_draft failed: {e} - {resp.text}")
    return resp.json()


def upload_images_and_create_draft(image_paths: List[str], caption: str) -> Dict[str, Any]:
    """Convenience: upload list of local images and create a draft. Returns draft response."""
    media_ids = []
    for p in image_paths:
        r = upload_media_to_postiz(p)
        # try common keys for media id
        mid = r.get('media_id') or r.get('id') or r.get('result', {}).get('id')
        if not mid:
            # if API returned a full object, append raw
            mid = r
        media_ids.append(mid)
    return create_tiktok_draft(media_ids, caption)


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Upload images to Postiz and create a TikTok draft')
    parser.add_argument('images', nargs='+')
    parser.add_argument('--caption', default='')
    args = parser.parse_args()
    print(upload_images_and_create_draft(args.images, args.caption))
```

### requirements.txt

```text
openai>=1.0.0
requests>=2.28.0
Pillow>=10.0.0
python-dotenv>=1.0.0
```

### scripts/generate.py

```python
import argparse
from tiktok_content_gen import generate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('topic')
    parser.add_argument('--out', default='images')
    parser.add_argument('--slides', type=int, default=6)
    parser.add_argument('--persona', default=None)
    args = parser.parse_args()
    result = generate(args.topic, out_dir=args.out, slides=args.slides, persona=args.persona)
    print('Generated:', result)


if __name__ == '__main__':
    main()
```

### scripts/upload.py

```python
import argparse
from postiz_api_integration import upload_images_and_create_draft


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('images', nargs='+', help='Paths to images to upload')
    parser.add_argument('--caption', default='')
    args = parser.parse_args()
    resp = upload_images_and_create_draft(args.images, args.caption)
    print('Draft response:', resp)


if __name__ == '__main__':
    main()
```

### tiktok_content_gen.py

```python
import os
import requests
from PIL import Image, ImageDraw, ImageFont
import openai
from typing import List, Optional
from pathlib import Path


# Simple utility helpers for image generation and overlay
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    # don't raise here; higher-level code can warn
    OPENAI_API_KEY = None

client = openai.OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


def generate_image(prompt: str, output_path: str, size: str = "1024x1536") -> str:
    """Generate a single image using the OpenAI images API and save to output_path.

    This function assumes the openai client is configured via env var.
    It will fall back to a placeholder image when no API key is available.
    """
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    if client is None:
        # create a simple placeholder image so local tests don't fail
        img = Image.new("RGB", (768, 1152), color=(30, 30, 30))
        draw = ImageDraw.Draw(img)
        draw.text((20, 20), "PLACEHOLDER IMAGE\n" + prompt[:200], fill=(255, 255, 255))
        img.save(out)
        return str(out)

    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size=size,
        n=1,
    )
    # response format: depending on client, may return a URL or b64; support common patterns
    image_url = None
    if hasattr(response, 'data') and response.data:
        item = response.data[0]
        image_url = getattr(item, 'url', None) or item.get('url') if isinstance(item, dict) else None
    if not image_url and isinstance(response, dict):
        # try known keys
        data = response.get('data')
        if data and isinstance(data, list) and data[0].get('url'):
            image_url = data[0]['url']

    if image_url:
        image_data = requests.get(image_url).content
        with open(out, 'wb') as f:
            f.write(image_data)
        return str(out)

    # If we reach here, create placeholder
    img = Image.new("RGB", (768, 1152), color=(30, 30, 30))
    draw = ImageDraw.Draw(img)
    draw.text((20, 20), "PLACEHOLDER (no url returned)" + prompt[:200], fill=(255, 255, 255))
    img.save(out)
    return str(out)


def add_text_overlay(image_path: str, text: str, output_path: str, font_size_percent: float = 0.065) -> str:
    """Add centered wrapped text over an image and save result.

    Keeps text away from top/bottom 10% to avoid UI elements.
    """
    img = Image.open(image_path).convert('RGBA')
    draw = ImageDraw.Draw(img)
    width, height = img.size

    font_size = int(height * font_size_percent)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", font_size)
    except Exception:
        try:
            font = ImageFont.truetype("arial.ttf", font_size)
        except Exception:
            font = ImageFont.load_default()

    # simple wrap
    words = text.split()
    lines = []
    cur = []
    for w in words:
        cur.append(w)
        sample = " ".join(cur)
        bbox = draw.textbbox((0, 0), sample, font=font)
        if bbox[2] - bbox[0] > width * 0.8:
            cur.pop()
            lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))

    y_text = int(height * 0.35)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        line_w = bbox[2] - bbox[0]
        line_h = bbox[3] - bbox[1]
        x = (width - line_w) // 2
        draw.text((x, y_text), line, font=font, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        y_text += line_h + 6

    # Save as PNG
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert('RGB').save(out)
    return str(out)


def generate_slides(hook: str, locked_architecture: str, out_dir: str = "images", slides: int = 6, style_hint: Optional[str] = None) -> List[str]:
    """Generate `slides` images and overlay text on the first slide.

    Returns list of saved file paths.
    """
    out_dir_p = Path(out_dir)
    out_dir_p.mkdir(parents=True, exist_ok=True)
    saved = []
    for i in range(1, slides + 1):
        prompt = f"{locked_architecture}\n\nStyle hints: {style_hint or 'iPhone photo, natural lighting, realistic'}\nSlide {i} of {slides}."
        img_path = str(out_dir_p / f"slide_{i}.png")
        final_path = str(out_dir_p / f"final_slide_{i}.png")
        generate_image(prompt, img_path)
        if i == 1:
            add_text_overlay(img_path, hook, final_path)
            saved.append(final_path)
        else:
            # For other slides, keep as-is or lightly process
            Path(img_path).rename(final_path)
            saved.append(final_path)
    return saved


def simple_hook_generator(topic: str, persona: Optional[str] = None) -> str:
    """Return a short 'hook' for a TikTok carousel. This is a placeholder
    implementation; integrate with a text model for production.
    """
    if persona:
        return f"{persona} tried this with {topic} — you won't believe the result."
    return f"I tried {topic} one week and this happened..."


def generate(topic: str, out_dir: str = "images", slides: int = 6, persona: Optional[str] = None, style_hint: Optional[str] = None):
    """High-level orchestrator: create hook, locked architecture, slides and caption.

    Returns dict with paths and caption.
    """
    hook = simple_hook_generator(topic, persona)
    locked = f"A realistic photo series about {topic}. Keep camera: iPhone, natural lighting, shallow depth of field."
    images = generate_slides(hook, locked, out_dir=out_dir, slides=slides, style_hint=style_hint)
    caption = f"{hook} Read the full story in the comments. #ai #tiktok"
    # save caption
    Path(out_dir).joinpath('caption.txt').write_text(caption, encoding='utf-8')
    return {"hook": hook, "locked_architecture": locked, "images": images, "caption": caption}


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Generate TikTok carousel slides locally')
    parser.add_argument('topic')
    parser.add_argument('--out', default='images')
    parser.add_argument('--slides', type=int, default=6)
    parser.add_argument('--persona', default=None)
    args = parser.parse_args()
    result = generate(args.topic, out_dir=args.out, slides=args.slides, persona=args.persona)
    print('Generated:', result)
```

