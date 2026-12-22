---
name: bria-ai
description: Use when generating visual assets with Bria.ai - product photos, hero images, icons, backgrounds. Includes batch generation (multiple images concurrently), pipeline workflows (generate → edit → remove background), and parallel API patterns. Use for websites, presentations, e-commerce catalogs, or any task needing multiple AI-generated images.
---

# Bria Visual Asset Generator

Generate production-ready visual assets for websites, presentations, documents, and applications using Bria's commercially-safe AI models.

## When to Use This Skill

- **Website/App Development**: Hero images, product photos, backgrounds, illustrations
- **Presentations**: Slides visuals, diagrams, icons, cover images
- **Documents**: Report graphics, infographics, headers, decorative elements
- **Marketing**: Social media assets, banners, promotional images
- **E-commerce**: Product photography, lifestyle shots, catalog images
- **Batch Generation**: Multiple images with different prompts concurrently
- **Pipeline Workflows**: Chained operations (generate → edit → remove background → lifestyle shot)

## Core Capabilities

| Need | Capability | Use Case |
|------|------------|----------|
| Create new images | FIBO Generate | Hero images, product shots, illustrations |
| Edit by text | FIBO-Edit | Change colors, modify objects, transform scenes |
| Edit with mask | GenFill/Erase | Precise inpainting, add/replace specific regions |
| Add/Replace/Remove objects | Text-based editing | Add vase, replace apple with pear, remove table |
| Transparent backgrounds | RMBG-2.0 | Extract subjects for overlays, logos, cutouts |
| Background operations | Replace/Blur/Erase | Change, blur, or remove backgrounds |
| Expand images | Outpainting | Extend boundaries, change aspect ratios |
| Upscale images | Super Resolution | Increase resolution 2x or 4x |
| Enhance quality | Enhancement | Improve lighting, colors, details |
| Transform style | Restyle | Oil painting, anime, cartoon, 3D render |
| Change lighting | Relight | Golden hour, spotlight, dramatic lighting |
| Change season | Reseason | Spring, summer, autumn, winter |
| Blend/composite | Image Blending | Apply textures, logos, merge images |
| Text replacement | Rewrite | Change text in images |
| Restore photos | Restoration | Fix old/damaged photos |
| Colorize | Colorization | Add color to B&W, or convert to B&W |
| Sketch to photo | Sketch2Image | Convert drawings to realistic photos |
| Product photography | Lifestyle Shot | Place products in scenes |

## Quick Reference

### Generate an Image (FIBO)

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/generate" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "your description",
    "aspect_ratio": "16:9"
  }'
```

**Aspect ratios**: `1:1` (square), `16:9` (hero/banner), `4:3` (presentation), `9:16` (mobile/story), `3:4` (portrait)

> **Advanced**: For precise, deterministic control over generation, use **[VGL structured prompts](../vgl/SKILL.md)** instead of natural language. VGL defines every visual attribute (objects, lighting, composition) as explicit JSON.

### Remove Background (RMBG-2.0)

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/remove_background" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://..."}'
```

Returns PNG with transparency.

### Edit Image (FIBO-Edit) - No Mask Required

Edit any image with natural language instructions:

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "images": ["https://..."],
    "instruction": "change the mug to red"
  }'
```

**Python example:**
```python
from bria_client import BriaClient
client = BriaClient()
result = client.edit_image(image_url, "change the mug to red")
print(result['result']['image_url'])
```

### Edit Image Region with Mask (FIBO-Edit)

For precise control over which region to edit:

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/gen_fill" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://...",
    "mask": "https://...",
    "prompt": "what to generate in masked area"
  }'
```

### Expand Image (Outpainting)

Extend image boundaries to new aspect ratio:

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/expand" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "base64-or-url",
    "aspect_ratio": "16:9",
    "prompt": "coffee shop background, wooden table"
  }'
```

### Upscale Image

Increase image resolution 2x or 4x:

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/increase_resolution" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image": "https://...", "scale": 2}'
```

### Product Lifestyle Shot

Place a product in a lifestyle scene:

```bash
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/lifestyle_shot_by_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://product-with-transparent-bg.png",
    "prompt": "modern kitchen countertop, natural morning light"
  }'
```

---

## Asset Generation Workflows

### Website Hero Images

Generate wide banner images for landing pages:

```json
{
  "prompt": "Modern tech startup workspace with developers collaborating, bright natural lighting, clean minimal aesthetic",
  "aspect_ratio": "16:9",
  "negative_prompt": "cluttered, dark, low quality"
}
```

**Tips for hero images:**
- Use `16:9` for full-width banners
- Describe lighting and mood explicitly
- Include "professional", "high quality", "commercial" for polished results
- Specify "clean background" or "minimal" for text overlay space

### Product Photography

Generate e-commerce style product shots:

```json
{
  "prompt": "Professional product photo of [item] on white studio background, soft shadows, commercial photography lighting",
  "aspect_ratio": "1:1"
}
```

**Then remove background** for transparent PNG to composite anywhere:

```json
{"image": "generated_image_url"}
```

### Presentation Visuals

Generate slides-ready images:

```json
{
  "prompt": "Abstract visualization of data analytics, blue and purple gradient, modern corporate style, clean composition with space for text",
  "aspect_ratio": "16:9"
}
```

**Common presentation themes:**
- "Abstract technology background" - tech slides
- "Business team collaboration" - culture slides
- "Growth chart visualization" - metrics slides
- "Minimalist geometric patterns" - section dividers

### Document Graphics

Generate report or article images:

```json
{
  "prompt": "Isometric illustration of cloud computing infrastructure, flat design, vibrant colors, white background",
  "aspect_ratio": "4:3"
}
```

### Icons and Illustrations

For icons, generate then remove background:

```json
{
  "prompt": "3D icon of a shield with checkmark, glossy material, soft gradient background, app icon style",
  "aspect_ratio": "1:1"
}
```

Then use RMBG-2.0 to get transparent PNG.

### Social Media Assets

**Instagram post (1:1):**
```json
{
  "prompt": "Lifestyle photo of coffee and laptop on wooden desk, morning light, cozy atmosphere",
  "aspect_ratio": "1:1"
}
```

**Story/Reel (9:16):**
```json
{
  "prompt": "Vertical product showcase of smartphone, floating in gradient background, tech aesthetic",
  "aspect_ratio": "9:16"
}
```

---

## Prompt Engineering Tips

### Be Specific About Style
- "professional product photography" vs "casual snapshot"
- "flat design illustration" vs "3D rendered"
- "corporate modern" vs "playful colorful"

### Specify Technical Details
- Lighting: "soft natural light", "studio lighting", "dramatic shadows"
- Background: "white studio", "gradient", "blurred office", "transparent"
- Composition: "centered", "rule of thirds", "negative space on left for text"

### Quality Keywords
Add these for polished results:
- "high quality", "professional", "commercial grade"
- "4K", "detailed", "sharp focus"
- "award-winning photography" (for photos)

### Negative Prompts
Exclude unwanted elements:
- "blurry, low quality, pixelated"
- "text, watermark, logo"
- "cluttered, busy, messy"

---

## Async Response Handling

All endpoints return async responses:

```json
{
  "request_id": "uuid",
  "status_url": "https://engine.prod.bria-api.com/v2/status/uuid"
}
```

Poll the status_url until `status: "COMPLETED"`, then get `result.image_url`.

```python
import requests, time

def get_result(status_url, api_key):
    while True:
        r = requests.get(status_url, headers={"api_token": api_key})
        data = r.json()
        if data["status"] == "COMPLETED":
            return data["result"]["image_url"]
        if data["status"] == "FAILED":
            raise Exception(data.get("error"))
        time.sleep(2)
```

---

## Batch & Parallel Image Generation

### Generating Multiple Images Concurrently

For generating many images efficiently, launch requests in parallel and poll concurrently:

```python
import asyncio
import aiohttp

async def generate_image(session, api_key, prompt, aspect_ratio="1:1"):
    """Launch a single generation request."""
    async with session.post(
        "https://engine.prod.bria-api.com/v2/image/generate",
        headers={"api_token": api_key, "Content-Type": "application/json"},
        json={"prompt": prompt, "aspect_ratio": aspect_ratio}
    ) as resp:
        return await resp.json()

async def poll_status(session, api_key, status_url, timeout=120):
    """Poll until complete or failed."""
    for _ in range(timeout // 2):
        async with session.get(status_url, headers={"api_token": api_key}) as resp:
            data = await resp.json()
            if data["status"] == "COMPLETED":
                return data["result"]["image_url"]
            if data["status"] == "FAILED":
                raise Exception(data.get("error", "Generation failed"))
        await asyncio.sleep(2)
    raise TimeoutError(f"Timeout polling {status_url}")

async def generate_batch(api_key, prompts, aspect_ratio="1:1", max_concurrent=5):
    """Generate multiple images with different prompts concurrently."""
    semaphore = asyncio.Semaphore(max_concurrent)  # Rate limiting

    async def generate_one(prompt):
        async with semaphore:
            async with aiohttp.ClientSession() as session:
                # Launch request
                result = await generate_image(session, api_key, prompt, aspect_ratio)
                # Poll for completion
                return await poll_status(session, api_key, result["status_url"])

    # Run all concurrently
    results = await asyncio.gather(*[generate_one(p) for p in prompts], return_exceptions=True)
    return results

# Usage
prompts = [
    "Professional photo of running shoes on white background",
    "Professional photo of leather handbag on white background",
    "Professional photo of smartwatch on white background",
    "Professional photo of sunglasses on white background",
]
image_urls = asyncio.run(generate_batch("YOUR_API_KEY", prompts, max_concurrent=3))
```

**Key points:**
- Use `asyncio.Semaphore` to limit concurrent requests (recommended: 3-5)
- `return_exceptions=True` prevents one failure from canceling all requests
- Each result is either a URL string or an Exception object

### TypeScript/Node.js Parallel Generation

```typescript
type AspectRatio = "1:1" | "4:3" | "16:9" | "3:4" | "9:16";

interface BriaResponse {
  request_id: string;
  status_url: string;
}

interface BriaStatusResponse {
  status: "IN_PROGRESS" | "COMPLETED" | "FAILED";
  result?: { image_url: string };
  error?: string;
}

interface GenerateBatchResult {
  prompt: string;
  imageUrl: string | null;
  error: string | null;
}

async function generateBatch(
  apiKey: string,
  prompts: string[],
  aspectRatio: AspectRatio = "1:1",
  maxConcurrent = 5
): Promise<GenerateBatchResult[]> {
  const semaphore = { count: 0, max: maxConcurrent };

  async function withLimit<T>(fn: () => Promise<T>): Promise<T> {
    while (semaphore.count >= semaphore.max) {
      await new Promise(r => setTimeout(r, 100));
    }
    semaphore.count++;
    try {
      return await fn();
    } finally {
      semaphore.count--;
    }
  }

  async function generateOne(prompt: string): Promise<string> {
    return withLimit(async () => {
      // Launch request
      const res = await fetch("https://engine.prod.bria-api.com/v2/image/generate", {
        method: "POST",
        headers: { "api_token": apiKey, "Content-Type": "application/json" },
        body: JSON.stringify({ prompt, aspect_ratio: aspectRatio })
      });
      const { status_url } = (await res.json()) as BriaResponse;

      // Poll for result
      for (let i = 0; i < 60; i++) {
        const statusRes = await fetch(status_url, { headers: { "api_token": apiKey } });
        const data = (await statusRes.json()) as BriaStatusResponse;
        if (data.status === "COMPLETED") return data.result!.image_url;
        if (data.status === "FAILED") throw new Error(data.error || "Generation failed");
        await new Promise(r => setTimeout(r, 2000));
      }
      throw new Error("Timeout waiting for generation");
    });
  }

  const results = await Promise.allSettled(prompts.map(generateOne));

  return results.map((result, i) => ({
    prompt: prompts[i],
    imageUrl: result.status === "fulfilled" ? result.value : null,
    error: result.status === "rejected" ? result.reason.message : null
  }));
}

// Usage
const results = await generateBatch(process.env.BRIA_API_KEY!, [
  "Modern office workspace with natural lighting",
  "Abstract tech background with blue gradient",
  "Professional headshot studio setup"
], "16:9", 3);

results.forEach(r => {
  if (r.imageUrl) console.log(`✓ ${r.prompt}: ${r.imageUrl}`);
  else console.log(`✗ ${r.prompt}: ${r.error}`);
});
```
```

---

## Pipeline Workflows

Chain multiple operations on images (generate → edit → remove background).

### Complete Pipeline Example

```python
async def product_pipeline(api_key, product_descriptions, scene_prompt):
    """
    Pipeline: Generate product → Remove background → Place in lifestyle scene
    """
    async with aiohttp.ClientSession() as session:
        results = []

        for desc in product_descriptions:
            # Step 1: Generate product image
            gen_result = await generate_image(session, api_key,
                f"Professional product photo of {desc} on white background, studio lighting",
                aspect_ratio="1:1")
            product_url = await poll_status(session, api_key, gen_result["status_url"])

            # Step 2: Remove background
            async with session.post(
                "https://engine.prod.bria-api.com/v2/image/edit/remove_background",
                headers={"api_token": api_key, "Content-Type": "application/json"},
                json={"image": product_url}
            ) as resp:
                rmbg_result = await resp.json()
            transparent_url = await poll_status(session, api_key, rmbg_result["status_url"])

            # Step 3: Place in lifestyle scene
            async with session.post(
                "https://engine.prod.bria-api.com/v2/image/edit/lifestyle_shot_by_text",
                headers={"api_token": api_key, "Content-Type": "application/json"},
                json={"image": transparent_url, "prompt": scene_prompt}
            ) as resp:
                lifestyle_result = await resp.json()
            final_url = await poll_status(session, api_key, lifestyle_result["status_url"])

            results.append({
                "product": desc,
                "original": product_url,
                "transparent": transparent_url,
                "lifestyle": final_url
            })

        return results

# Usage
products = ["coffee mug", "water bottle", "notebook"]
scene = "modern minimalist desk, natural morning light, plants in background"
results = asyncio.run(product_pipeline("YOUR_API_KEY", products, scene))
```

### Parallel Pipeline (Advanced)

Process multiple products through the pipeline concurrently:

```python
async def parallel_pipeline(api_key, products, scene_prompt, max_concurrent=3):
    """Run full pipeline for multiple products in parallel."""
    semaphore = asyncio.Semaphore(max_concurrent)

    async def process_one(product):
        async with semaphore:
            return await single_product_pipeline(api_key, product, scene_prompt)

    return await asyncio.gather(*[process_one(p) for p in products], return_exceptions=True)
```

### Common Pipeline Patterns

| Pipeline | Steps | Use Case |
|----------|-------|----------|
| Product → Transparent | generate → remove_background | E-commerce cutouts |
| Product → Lifestyle | generate → remove_background → lifestyle_shot | Marketing photos |
| Edit → Upscale | edit → increase_resolution | High-res edited images |
| Generate → Restyle | generate → restyle | Artistic variations |
| Generate → Variations | generate (num_results=4) | A/B testing options |

---

## Integration Examples

### React/Next.js Component

```jsx
// Generate and display a hero image
const [imageUrl, setImageUrl] = useState(null);

async function generateHero(prompt) {
  const res = await fetch('/api/bria/generate', {
    method: 'POST',
    body: JSON.stringify({ prompt, aspect_ratio: '16:9' })
  });
  const { image_url } = await res.json();
  setImageUrl(image_url);
}
```

### Python Script for Batch Generation

```python
import asyncio

# See "Batch & Parallel Image Generation" section for generate_batch function

async def main():
    api_key = "YOUR_API_KEY"
    products = ["running shoes", "leather bag", "smart watch"]
    prompts = [f"Professional product photo of {p} on white background" for p in products]

    results = await generate_batch(api_key, prompts, aspect_ratio="1:1", max_concurrent=3)

    for product, result in zip(products, results):
        if isinstance(result, Exception):
            print(f"{product}: FAILED - {result}")
        else:
            print(f"{product}: {result}")

asyncio.run(main())
```

---

## API Reference

See `references/api-endpoints.md` for complete endpoint documentation.

### Key Endpoints

**Generation**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/generate` | Generate images from text (FIBO) |

**Edit by Text (No Mask)**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit` | Edit image with natural language instruction |
| `POST /v2/image/edit/add_object_by_text` | Add objects to image |
| `POST /v2/image/edit/replace_object_by_text` | Replace objects in image |
| `POST /v2/image/edit/erase_by_text` | Remove objects by name |

**Edit with Mask**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit/gen_fill` | Inpaint/generate in masked region |
| `POST /v2/image/edit/erase` | Erase masked region |

**Background Operations**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit/remove_background` | Remove background (RMBG-2.0) |
| `POST /v2/image/edit/replace_background` | Replace with AI-generated background |
| `POST /v2/image/edit/blur_background` | Apply blur to background |
| `POST /v2/image/edit/erase_foreground` | Remove foreground, fill background |
| `POST /v2/image/edit/crop_foreground` | Crop tightly around subject |

**Image Transformation**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit/expand` | Outpaint to new aspect ratio |
| `POST /v2/image/edit/enhance` | Enhance quality and details |
| `POST /v2/image/edit/increase_resolution` | Upscale 2x or 4x |
| `POST /v2/image/edit/blend` | Blend/merge images or textures |
| `POST /v2/image/edit/reseason` | Change season/weather |
| `POST /v2/image/edit/restyle` | Transform artistic style |
| `POST /v2/image/edit/relight` | Modify lighting |

**Text & Restoration**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit/replace_text` | Replace text in image |
| `POST /v2/image/edit/sketch_to_image` | Convert sketch to photo |
| `POST /v2/image/edit/restore` | Restore old/damaged photos |
| `POST /v2/image/edit/colorize` | Colorize B&W or convert to B&W |

**Product Photography**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/image/edit/lifestyle_shot_by_text` | Place product in scene by text |
| `POST /v2/image/edit/shot_by_image` | Place product on reference background |

**Utilities**
| Endpoint | Purpose |
|----------|---------|
| `POST /v2/structured_instruction/generate` | Generate JSON instruction (no image) |
| `GET /v2/status/{id}` | Check async request status |

### Authentication

All requests need `api_token` header:
```
api_token: YOUR_BRIA_API_KEY
```

---

## Related Skills

- **[vgl](../vgl/SKILL.md)** - Write structured VGL (Visual Generation Language) JSON prompts for precise, deterministic control over FIBO image generation. Use VGL for reproducible outputs with explicit visual attributes.
- **[image-utils](../image-utils/SKILL.md)** - Classic image manipulation (resize, crop, composite, watermarks) for post-processing Bria outputs

## [Additional Markdown]

### references/api-endpoints.md

# Bria.ai API Reference

## Base URL & Authentication

**Base URL:** `https://engine.prod.bria-api.com`

**Authentication:** Include `api_token` header in all requests:
```
api_token: YOUR_BRIA_API_KEY
Content-Type: application/json
```

---

## FIBO - Image Generation

### POST /v2/image/generate

Generate images from text prompts using FIBO's structured prompt system.

**Request:**
```json
{
  "prompt": "string (required)",
  "aspect_ratio": "1:1",
  "negative_prompt": "string",
  "num_results": 1,
  "seed": null
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Image description |
| `aspect_ratio` | string | "1:1" | "1:1", "4:3", "16:9", "3:4", "9:16" |
| `negative_prompt` | string | - | What to exclude |
| `num_results` | int | 1 | Number of images (1-4) |
| `seed` | int | random | For reproducibility |
| `structured_prompt` | string | - | JSON from previous generation (for refinement) |
| `image_url` | string | - | Reference image (for inspire mode) |

**Response:**
```json
{
  "request_id": "uuid",
  "status_url": "https://engine.prod.bria-api.com/v2/status/uuid"
}
```

**Completed Result:**
```json
{
  "status": "COMPLETED",
  "result": {
    "image_url": "https://...",
    "structured_prompt": "{...}",
    "seed": 12345
  }
}
```

---

## RMBG-2.0 - Background Removal

### POST /v2/image/edit/remove_background

Remove background from image. Returns PNG with transparency.

**Request:**
```json
{
  "image": "https://publicly-accessible-image-url"
}
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `image` | string | Source image URL (JPEG, PNG, WEBP) |

**Response:**
```json
{
  "request_id": "uuid",
  "status_url": "https://..."
}
```

**Completed Result:**
```json
{
  "status": "COMPLETED",
  "result": {
    "image_url": "https://...png"
  }
}
```

---

## FIBO-Edit - Image Editing

### POST /v2/image/edit

Edit an image using natural language instructions. No mask required.

**Request:**
```json
{
  "images": ["https://source-image-url"],
  "instruction": "change the mug color to red"
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `images` | array | required | Array of image URLs or base64 data URLs |
| `instruction` | string | required | Edit instruction in natural language |

### POST /v2/image/edit/gen_fill

Generate content in a masked region (inpainting).

**Request:**
```json
{
  "image": "https://source-image-url",
  "mask": "https://mask-image-url",
  "prompt": "what to generate",
  "mask_type": "manual",
  "negative_prompt": "string",
  "num_results": 1
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image` | string | required | Source image URL |
| `mask` | string | required | Mask URL (white=edit, black=keep) |
| `prompt` | string | required | What to generate in masked area |
| `mask_type` | string | "manual" | "manual" or "automatic" |
| `negative_prompt` | string | - | What to avoid |
| `num_results` | int | 1 | Number of variations |

**Mask Requirements:**
- White pixels (255) = area to edit
- Black pixels (0) = area to preserve
- Same aspect ratio as source image

### POST /v2/image/edit/erase

Remove objects defined by mask.

**Request:**
```json
{
  "image": "https://source-image-url",
  "mask": "https://mask-image-url"
}
```

### POST /v2/image/edit/erase_foreground

Remove primary subject and fill with background.

**Request:**
```json
{
  "image": "https://source-image-url"
}
```

### POST /v2/image/edit/replace_background

Replace background with AI-generated content.

**Request:**
```json
{
  "image": "https://source-image-url",
  "prompt": "new background description"
}
```

### POST /v2/image/edit/blur_background

Apply blur effect to image background.

**Request:**
```json
{
  "image": "https://source-image-url"
}
```

### POST /v2/image/edit/expand

Expand/outpaint an image to extend its boundaries.

**Request:**
```json
{
  "image": "base64-string-or-url",
  "aspect_ratio": "16:9",
  "prompt": "optional description for new content"
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image` | string | required | Source image URL or base64 string |
| `aspect_ratio` | string | required | Target ratio: "1:1", "4:3", "16:9", "3:4", "9:16" |
| `prompt` | string | - | Optional - describe content to generate |

### POST /v2/image/edit/enhance

Enhance image quality (lighting, colors, details).

**Request:**
```json
{
  "image": "https://source-image-url"
}
```

### POST /v2/image/edit/increase_resolution

Upscale image resolution.

**Request:**
```json
{
  "image": "https://source-image-url",
  "scale": 2
}
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image` | string | required | Source image URL |
| `scale` | int | 2 | Upscale factor (2 or 4) |

### POST /v2/image/edit/lifestyle_shot_by_text

Place a product in a lifestyle scene using text description.

**Request:**
```json
{
  "image": "https://product-image-url",
  "prompt": "modern kitchen countertop, natural lighting",
  "placement_type": "automatic"
}
```

### POST /v2/image/edit/shot_by_image

Place a product on a reference background image.

**Request:**
```json
{
  "image": "https://product-image-url",
  "background": "https://background-image-url",
  "placement_type": "automatic"
}
```

---

## Text-Based Object Editing

### POST /v2/image/edit/add_object_by_text

Add a new object to an image using natural language.

**Request:**
```json
{
  "image": "base64-or-url",
  "instruction": "Place a red vase with flowers on the table"
}
```

### POST /v2/image/edit/replace_object_by_text

Replace an existing object with a new one.

**Request:**
```json
{
  "image": "base64-or-url",
  "instruction": "Replace the red apple with a green pear"
}
```

### POST /v2/image/edit/erase_by_text

Remove a specific object by name.

**Request:**
```json
{
  "image": "base64-or-url",
  "object_name": "table"
}
```

---

## Image Transformation

### POST /v2/image/edit/blend

Blend/merge images or apply textures.

**Request:**
```json
{
  "image": "base64-or-url",
  "overlay": "texture-or-art-url",
  "instruction": "Place the art on the shirt, keep the art exactly the same"
}
```

### POST /v2/image/edit/reseason

Change the season or weather of an image.

**Request:**
```json
{
  "image": "base64-or-url",
  "season": "winter"
}
```

**Seasons:** `spring`, `summer`, `autumn`, `winter`

### POST /v2/image/edit/restyle

Transform the artistic style of an image.

**Request:**
```json
{
  "image": "base64-or-url",
  "style": "oil_painting"
}
```

**Style IDs:** `render_3d`, `cubism`, `oil_painting`, `anime`, `cartoon`, `coloring_book`, `retro_ad`, `pop_art_halftone`, `vector_art`, `story_board`, `art_nouveau`, `cross_etching`, `wood_cut`

### POST /v2/image/edit/relight

Modify the lighting setup of an image.

**Request:**
```json
{
  "image": "base64-or-url",
  "light_type": "spotlight on subject, keep background settings"
}
```

---

## Text in Images

### POST /v2/image/edit/replace_text

Replace existing text in an image with new text.

**Request:**
```json
{
  "image": "base64-or-url",
  "new_text": "FIBO Edit!"
}
```

---

## Image Restoration & Conversion

### POST /v2/image/edit/sketch_to_image

Convert a sketch or line drawing to a photorealistic image.

**Request:**
```json
{
  "image": "sketch-base64-or-url",
  "prompt": "optional description"
}
```

### POST /v2/image/edit/restore

Restore old/damaged photos by removing noise, scratches, and blur.

**Request:**
```json
{
  "image": "base64-or-url"
}
```

### POST /v2/image/edit/colorize

Add color to B&W photos or convert to B&W.

**Request:**
```json
{
  "image": "base64-or-url",
  "style": "color_contemporary"
}
```

**Styles:** `color_contemporary`, `bw`

### POST /v2/image/edit/crop_foreground

Remove background and crop tightly around the foreground.

**Request:**
```json
{
  "image": "base64-or-url"
}
```

---

## Structured Instructions

### POST /v2/structured_instruction/generate

Generate a structured JSON instruction from natural language (no image generated).

**Request:**
```json
{
  "images": ["base64-or-url"],
  "instruction": "change to golden hour lighting",
  "mask": "optional-mask-url"
}
```

**Returns:** `structured_instruction` JSON that can be passed to `/v2/image/edit`

---

## Status Polling

### GET /v2/status/{request_id}

Check async request status.

**Response:**
```json
{
  "status": "IN_PROGRESS | COMPLETED | FAILED",
  "result": {
    "image_url": "https://..."
  },
  "request_id": "uuid"
}
```

**Status Values:**
- `IN_PROGRESS` - Still processing
- `COMPLETED` - Success, result available
- `FAILED` - Error occurred

**Polling Pattern:**
```python
import requests, time

def poll(status_url, api_key, timeout=120):
    for _ in range(timeout // 2):
        r = requests.get(status_url, headers={"api_token": api_key})
        data = r.json()
        if data["status"] == "COMPLETED":
            return data["result"]["image_url"]
        if data["status"] == "FAILED":
            raise Exception(data.get("error"))
        time.sleep(2)
    raise TimeoutError()
```

---

## Error Handling

### HTTP Status Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad request |
| 401 | Unauthorized - invalid API key |
| 415 | Unsupported media type |
| 422 | Validation failed / Content moderation blocked |
| 429 | Rate limited |
| 500 | Server error |

### Supported Image Formats

- **Input:** JPEG, JPG, PNG, WEBP (RGB, RGBA, CMYK)
- **Output:** PNG (with transparency where applicable)

### references/guide.md

# Bria AI Visual Asset Generator - Complete Guide

This guide covers all capabilities of the Bria AI skill for generating and editing visual assets.

## Table of Contents

1. [Setup](#setup)
2. [Image Generation (FIBO)](#image-generation-fibo)
3. [Image Editing](#image-editing)
4. [Text-Based Object Editing](#text-based-object-editing)
5. [Background Operations](#background-operations)
6. [Image Enhancement](#image-enhancement)
7. [Image Transformation](#image-transformation)
8. [Text & Restoration](#text--restoration)
9. [Product Photography](#product-photography)
10. [Best Practices](#best-practices)

---

## Setup

### Authentication

All Bria API requests require an API key. Set it as an environment variable:

```bash
export BRIA_API_KEY="your-api-key-here"
```

### Using the Python Client

```python
from bria_client import BriaClient

client = BriaClient()  # Uses BRIA_API_KEY env var
# or
client = BriaClient(api_key="your-key")
```

### Input Formats

Bria accepts images in two formats:
- **URL**: Publicly accessible image URL
- **Base64**: Raw base64 encoded string (for most edit endpoints) or data URL `data:image/png;base64,...` (for `/v2/image/edit`)

---

## Image Generation (FIBO)

FIBO is Bria's text-to-image model that generates high-quality, commercially-safe images.

### Basic Generation

```python
result = client.generate(
    prompt="Modern coffee shop interior, warm lighting, minimalist design",
    aspect_ratio="16:9"
)
print(result['result']['image_url'])
```

### Aspect Ratios

| Ratio | Use Case |
|-------|----------|
| `1:1` | Social media posts, product photos, icons |
| `4:3` | Presentations, documents |
| `16:9` | Hero banners, website headers, videos |
| `3:4` | Portrait photos, mobile content |
| `9:16` | Stories, reels, mobile-first content |

### Using Negative Prompts

Exclude unwanted elements:

```python
result = client.generate(
    prompt="Professional headshot, studio lighting",
    aspect_ratio="1:1",
    negative_prompt="blurry, low quality, distorted, watermark"
)
```

### Refining Generated Images

Use the `structured_prompt` from a previous generation to make modifications:

```python
# First generation
result = client.generate("Red sports car in desert")
structured_prompt = result['result']['structured_prompt']

# Refine it
refined = client.refine(
    structured_prompt=structured_prompt,
    instruction="change to blue color, add mountains in background",
    aspect_ratio="16:9"
)
```

### Inspire Mode (Image-to-Image)

Generate variations based on a reference image:

```python
result = client.inspire(
    image_url="https://example.com/reference.jpg",
    prompt="same style but with autumn colors",
    aspect_ratio="1:1"
)
```

---

## Image Editing

### Edit by Instruction (No Mask Required)

The simplest way to edit - just describe what you want to change:

```python
result = client.edit_image(
    image_url="data:image/png;base64,{base64_string}",
    instruction="change the mug color to red"
)
```

**Example instructions:**
- "make the sky more dramatic"
- "change the car to silver"
- "add sunglasses to the person"
- "make it look like winter"

### Edit with Mask (Precise Control)

For precise edits, use a mask to define the region:

```python
result = client.gen_fill(
    image_url="https://example.com/image.jpg",
    mask_url="https://example.com/mask.png",  # White = edit, Black = keep
    prompt="red leather armchair",
    mask_type="manual"
)
```

**Mask requirements:**
- Same dimensions as source image
- White pixels (255) = area to edit
- Black pixels (0) = area to preserve

### Erase Objects

Remove unwanted objects from an image:

```python
result = client.erase(
    image_url="https://example.com/image.jpg",
    mask_url="https://example.com/mask.png"  # White = area to erase
)
```

---

## Text-Based Object Editing

Edit images by describing what to add, replace, or remove - no mask required.

### Add Object

Add new objects to an image using natural language:

```python
result = client.add_object(
    image_url="https://example.com/room.jpg",
    instruction="Place a red vase with flowers on the table"
)
```

**Example instructions:**
- "Add a laptop on the desk"
- "Place a cat sleeping on the couch"
- "Add a plant in the corner"

### Replace Object

Replace existing objects with new ones:

```python
result = client.replace_object(
    image_url="https://example.com/fruit.jpg",
    instruction="Replace the red apple with a green pear"
)
```

**Example instructions:**
- "Replace the wooden chair with a modern office chair"
- "Change the coffee mug to a wine glass"
- "Replace the landscape painting with abstract art"

### Erase Object by Name

Remove specific objects without needing a mask:

```python
result = client.erase_object(
    image_url="https://example.com/scene.jpg",
    object_name="table"
)
```

**Common removals:**
- "person", "car", "text", "watermark"
- "shadow", "reflection"
- Specific objects: "lamp", "chair", "tree"

---

## Background Operations

### Remove Background (RMBG-2.0)

Extract subjects with transparent backgrounds:

```python
result = client.remove_background("https://example.com/product.jpg")
# Returns PNG with transparency
```

**Use cases:**
- Product cutouts for e-commerce
- Logo extraction
- Creating stickers/overlays
- Compositing subjects into new scenes

### Replace Background

Replace the background with AI-generated content:

```python
result = client.replace_background(
    image_url="https://example.com/portrait.jpg",
    prompt="professional office environment, soft lighting"
)
```

### Blur Background

Apply a blur effect to the background (portrait mode):

```python
result = client.blur_background("https://example.com/photo.jpg")
```

### Erase Foreground

Remove the main subject and fill with background:

```python
result = client.erase_foreground("https://example.com/image.jpg")
```

---

## Image Enhancement

### Expand Image (Outpainting)

Extend image boundaries to a new aspect ratio:

```python
# Convert a 1:1 image to 16:9 banner
result = client.expand_image(
    image_url=base64_string,
    aspect_ratio="16:9",
    prompt="continue the scene with similar style"
)
```

**Common workflows:**
- Square product photo → 16:9 hero banner
- Portrait → landscape for presentations
- Add space for text overlays

### Enhance Quality

Improve lighting, colors, and details:

```python
result = client.enhance_image(base64_string)
```

### Increase Resolution (Upscale)

Upscale images 2x or 4x:

```python
result = client.increase_resolution(
    image_url=base64_string,
    scale=2  # or 4
)
```

---

## Image Transformation

Transform the style, lighting, season, or composition of images.

### Blend Images

Merge images or apply textures/overlays:

```python
result = client.blend_images(
    image_url="https://example.com/tshirt.jpg",
    overlay_url="https://example.com/design.png",
    instruction="Place the art on the shirt, keep the art exactly the same"
)
```

**Use cases:**
- Apply logos or designs to products
- Add textures to surfaces
- Composite multiple images together

### Change Season (Reseason)

Transform the season or weather atmosphere:

```python
result = client.reseason(
    image_url="https://example.com/landscape.jpg",
    season="winter"  # spring, summer, autumn, winter
)
```

**Seasons:** `spring`, `summer`, `autumn`, `winter`

### Change Style (Restyle)

Transform the artistic style of an image:

```python
result = client.restyle(
    image_url="https://example.com/photo.jpg",
    style="oil_painting"
)
```

**Available styles:**
- `render_3d` - 3D rendered look
- `oil_painting` - Classic oil painting
- `anime` - Anime/manga style
- `cartoon` - Cartoon illustration
- `coloring_book` - Line art for coloring
- `retro_ad` - Vintage advertisement
- `pop_art_halftone` - Pop art with halftone dots
- `vector_art` - Flat vector graphics
- `story_board` - Storyboard sketch
- `art_nouveau` - Art nouveau style
- `cross_etching` - Cross-hatched etching
- `wood_cut` - Woodcut print
- `cubism` - Cubist art style

### Change Lighting (Relight)

Modify the lighting setup of an image:

```python
result = client.relight(
    image_url="https://example.com/portrait.jpg",
    light_type="spotlight on subject, keep background settings"
)
```

**Lighting descriptions:**
- "golden hour warm lighting"
- "dramatic spotlight from above"
- "soft diffused studio lighting"
- "neon blue and pink rim lighting"

---

## Text & Restoration

Work with text in images and restore old photos.

### Replace Text

Replace existing text in images with new text:

```python
result = client.replace_text(
    image_url="https://example.com/sign.jpg",
    new_text="SALE 50% OFF"
)
```

**Use cases:**
- Update signage in photos
- Localize marketing materials
- Change product labels

### Sketch to Image

Convert sketches or line drawings to photorealistic images:

```python
result = client.sketch_to_image(
    image_url="https://example.com/sketch.png",
    prompt="modern living room interior, natural lighting"
)
```

**Tips:**
- Clear, well-defined sketches work best
- Use prompt to guide style and details
- Great for architectural concepts, product designs

### Restore Old Photos

Repair damaged, noisy, or blurry photos:

```python
result = client.restore_image("https://example.com/old-photo.jpg")
```

**Fixes:**
- Scratches and tears
- Noise and grain
- Blur and degradation
- Fading and discoloration

### Colorize

Add color to black & white photos or convert to B&W:

```python
# Colorize B&W photo
result = client.colorize(
    image_url="https://example.com/bw-photo.jpg",
    style="color_contemporary"  # Modern color palette
)

# Convert to B&W
result = client.colorize(
    image_url="https://example.com/color-photo.jpg",
    style="bw"
)
```

**Styles:** `color_contemporary`, `bw`

---

## Product Photography

### Lifestyle Shot by Text

Place a product in a scene using text description:

```python
# First, remove background from product
product = client.remove_background("https://example.com/product.jpg")
product_url = product['result']['image_url']

# Then place in lifestyle scene
result = client.lifestyle_shot(
    image_url=product_url,
    prompt="modern kitchen countertop, morning sunlight, minimalist style",
    placement_type="automatic"
)
```

**Example prompts:**
- "wooden desk in home office, natural lighting"
- "marble bathroom vanity, luxury spa atmosphere"
- "outdoor picnic setting, summer day"
- "gym environment, energetic atmosphere"

### Shot by Reference Image

Place a product using a reference background:

```python
result = client.shot_by_image(
    image_url=product_url,
    background_url="https://example.com/background.jpg",
    placement_type="automatic"
)
```

---

## Best Practices

### Prompt Engineering

**Be specific about style:**
```
Good: "professional product photo, white studio background, soft shadows"
Bad:  "product photo"
```

**Include technical details:**
- Lighting: "soft natural light", "dramatic studio lighting", "golden hour"
- Composition: "centered", "rule of thirds", "negative space on left"
- Style: "minimalist", "luxurious", "rustic", "modern"

**Quality keywords:**
- "high quality", "professional", "commercial grade"
- "sharp focus", "detailed", "4K"
- "award-winning photography" (for realistic photos)

### Workflow Examples

#### Website Hero Image
```python
# Generate hero banner
hero = client.generate(
    prompt="Modern tech startup office, diverse team collaborating, bright natural light, clean aesthetic",
    aspect_ratio="16:9",
    negative_prompt="cluttered, dark, low quality"
)
```

#### E-commerce Product
```python
# 1. Generate product photo
product = client.generate(
    prompt="Professional product photo of wireless headphones, white studio background",
    aspect_ratio="1:1"
)

# 2. Remove background for flexibility
transparent = client.remove_background(product['result']['image_url'])

# 3. Create lifestyle shot
lifestyle = client.lifestyle_shot(
    image_url=transparent['result']['image_url'],
    prompt="modern desk setup, morning coffee, work from home aesthetic"
)
```

#### Social Media Content
```python
# Instagram post (1:1)
post = client.generate(
    prompt="Flat lay coffee and notebook, cozy morning vibes",
    aspect_ratio="1:1"
)

# Story/Reel (9:16)
story = client.generate(
    prompt="Vertical product showcase, floating smartphone, gradient background",
    aspect_ratio="9:16"
)
```

#### Image Transformation Pipeline
```python
# Start with any image
original_url = "https://example.com/photo.jpg"

# 1. Enhance quality
enhanced = client.enhance_image(base64_encoded_image)

# 2. Expand to banner format
expanded = client.expand_image(
    enhanced['result']['image_url'],
    aspect_ratio="16:9"
)

# 3. Upscale for print
final = client.increase_resolution(
    expanded['result']['image_url'],
    scale=2
)
```

### Handling Async Responses

All Bria endpoints return async responses. The Python client handles polling automatically when `wait=True` (default).

For manual handling:
```python
result = client.generate("...", wait=False)
status_url = result['status_url']

# Poll manually
import requests, time
while True:
    status = requests.get(status_url, headers={"api_token": API_KEY}).json()
    if status['status'] == 'COMPLETED':
        image_url = status['result']['image_url']
        break
    elif status['status'] == 'FAILED':
        raise Exception(status.get('error'))
    time.sleep(2)
```

### Error Handling

Common errors and solutions:

| Error | Cause | Solution |
|-------|-------|----------|
| 401 | Invalid API key | Check BRIA_API_KEY |
| 422 | Invalid parameters | Check required fields and formats |
| 422 | Content moderation | Modify prompt to avoid prohibited content |
| 460 | Failed to download | Use base64 instead of URL |
| 429 | Rate limited | Add delays between requests |

---

## Quick Reference

### Generation
| Task | Method | Key Parameters |
|------|--------|----------------|
| Generate image | `generate()` | prompt, aspect_ratio |
| Refine generation | `refine()` | structured_prompt, instruction |
| Image variation | `inspire()` | image_url, prompt |

### Edit by Text (No Mask)
| Task | Method | Key Parameters |
|------|--------|----------------|
| Edit by instruction | `edit_image()` | image_url, instruction |
| Add object | `add_object()` | image_url, instruction |
| Replace object | `replace_object()` | image_url, instruction |
| Erase object by name | `erase_object()` | image_url, object_name |

### Edit with Mask
| Task | Method | Key Parameters |
|------|--------|----------------|
| Generative fill | `gen_fill()` | image, mask, prompt |
| Erase region | `erase()` | image_url, mask_url |

### Background Operations
| Task | Method | Key Parameters |
|------|--------|----------------|
| Remove background | `remove_background()` | image_url |
| Replace background | `replace_background()` | image_url, prompt |
| Blur background | `blur_background()` | image_url |
| Erase foreground | `erase_foreground()` | image_url |
| Crop foreground | `crop_foreground()` | image_url |

### Image Transformation
| Task | Method | Key Parameters |
|------|--------|----------------|
| Expand/outpaint | `expand_image()` | image_url, aspect_ratio |
| Enhance quality | `enhance_image()` | image_url |
| Upscale resolution | `increase_resolution()` | image_url, scale |
| Blend images | `blend_images()` | image_url, overlay_url, instruction |
| Change season | `reseason()` | image_url, season |
| Change style | `restyle()` | image_url, style |
| Change lighting | `relight()` | image_url, light_type |

### Text & Restoration
| Task | Method | Key Parameters |
|------|--------|----------------|
| Replace text | `replace_text()` | image_url, new_text |
| Sketch to image | `sketch_to_image()` | image_url, prompt |
| Restore photo | `restore_image()` | image_url |
| Colorize | `colorize()` | image_url, style |

### Product Photography
| Task | Method | Key Parameters |
|------|--------|----------------|
| Lifestyle shot | `lifestyle_shot()` | image_url, prompt |
| Shot by reference | `shot_by_image()` | image_url, background_url |

### Utilities
| Task | Method | Key Parameters |
|------|--------|----------------|
| Get JSON instruction | `generate_structured_instruction()` | image_url, instruction |

---

## Support

- **API Documentation**: https://docs.bria.ai/
- **API Reference**: See `api-endpoints.md`
- **Python Client**: See `code-examples/bria_client.py`


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

Note: This skill integrates with Bria.ai's API. Usage of the Bria.ai API is
subject to Bria.ai's Terms of Service and API usage policies. The Bria.ai
API and associated models are commercial products - please refer to
https://bria.ai for licensing and pricing information.
```

### _meta.json

```json
{
  "owner": "galbria",
  "slug": "bria-ai-api-skill",
  "displayName": "image generation and editing",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770313164368,
    "commit": "https://github.com/openclaw/skills/commit/73eabc8170749f171696624ca9094717e0e2efb9"
  },
  "history": []
}
```

### references/code-examples/bria_client.py

```python
#!/usr/bin/env python3
"""
Bria Visual Asset Generator

Generate production-ready visual assets for websites, presentations,
documents, and applications using Bria's AI models.

Usage:
    from bria_client import BriaClient

    client = BriaClient()

    # Generate hero image for website
    result = client.generate("Modern office workspace, natural lighting", aspect_ratio="16:9")

    # Remove background for transparent PNG
    result = client.remove_background(image_url)

    # Edit specific region
    result = client.gen_fill(image_url, mask_url, "red leather chair")
"""

import os
import time
import requests
from typing import Optional, Dict, Any


class BriaClient:
    """Client for Bria.ai Visual Asset Generation APIs."""

    BASE_URL = "https://engine.prod.bria-api.com"

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Bria client.

        Args:
            api_key: Bria API key. Reads from BRIA_API_KEY env var if not provided.
        """
        self.api_key = api_key or os.environ.get("BRIA_API_KEY")
        if not self.api_key:
            raise ValueError("API key required. Set BRIA_API_KEY or pass api_key.")

    def _headers(self) -> Dict[str, str]:
        return {
            "api_token": self.api_key,
            "Content-Type": "application/json"
        }

    def _request(self, endpoint: str, data: Dict, wait: bool = True) -> Dict[str, Any]:
        """Make API request with optional polling."""
        url = f"{self.BASE_URL}{endpoint}"
        response = requests.post(url, json=data, headers=self._headers())
        response.raise_for_status()
        result = response.json()

        if wait and "status_url" in result:
            return self._poll(result["status_url"])
        return result

    def _poll(self, status_url: str, timeout: int = 120) -> Dict[str, Any]:
        """Poll status URL until completion."""
        for _ in range(timeout // 2):
            response = requests.get(status_url, headers=self._headers())
            response.raise_for_status()
            data = response.json()

            if data["status"] == "COMPLETED":
                return data
            elif data["status"] == "FAILED":
                raise Exception(f"Request failed: {data.get('error', 'Unknown')}")

            time.sleep(2)

        raise TimeoutError("Request timed out")

    # ==================== FIBO - Image Generation ====================

    def generate(
        self,
        prompt: str,
        aspect_ratio: str = "1:1",
        negative_prompt: Optional[str] = None,
        num_results: int = 1,
        seed: Optional[int] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Generate images from text prompt.

        Args:
            prompt: Description of desired image
            aspect_ratio: "1:1", "4:3", "16:9", "3:4", "9:16"
            negative_prompt: What to exclude
            num_results: Number of images (1-4)
            seed: For reproducibility
            wait: Wait for completion

        Returns:
            Dict with image_url and structured_prompt
        """
        data = {"prompt": prompt, "aspect_ratio": aspect_ratio, "num_results": num_results}
        if negative_prompt:
            data["negative_prompt"] = negative_prompt
        if seed is not None:
            data["seed"] = seed

        return self._request("/v2/image/generate", data, wait)

    def refine(
        self,
        structured_prompt: str,
        instruction: str,
        aspect_ratio: str = "1:1",
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Refine a previous generation with modifications.

        Args:
            structured_prompt: JSON from previous generation
            instruction: What to change (e.g., "warmer lighting")
            aspect_ratio: Output aspect ratio
            wait: Wait for completion

        Returns:
            Dict with refined image_url
        """
        data = {
            "structured_prompt": structured_prompt,
            "prompt": instruction,
            "aspect_ratio": aspect_ratio
        }
        return self._request("/v2/image/generate", data, wait)

    def inspire(
        self,
        image_url: str,
        prompt: str,
        aspect_ratio: str = "1:1",
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Generate variations inspired by a reference image.

        Args:
            image_url: Reference image URL
            prompt: Creative direction
            aspect_ratio: Output aspect ratio
            wait: Wait for completion

        Returns:
            Dict with image_url
        """
        data = {"image_url": image_url, "prompt": prompt, "aspect_ratio": aspect_ratio}
        return self._request("/v2/image/generate", data, wait)

    # ==================== RMBG-2.0 - Background Removal ====================

    def remove_background(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Remove background from image.

        Args:
            image_url: Source image URL
            wait: Wait for completion

        Returns:
            Dict with transparent PNG image_url
        """
        return self._request("/v2/image/edit/remove_background", {"image": image_url}, wait)

    # ==================== FIBO-Edit - Image Editing ====================

    def gen_fill(
        self,
        image_url: str,
        mask_url: str,
        prompt: str,
        mask_type: str = "manual",
        negative_prompt: Optional[str] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Generate content in masked region (inpainting).

        Args:
            image_url: Source image URL
            mask_url: Mask URL (white=edit, black=keep)
            prompt: What to generate
            mask_type: "manual" or "automatic"
            negative_prompt: What to avoid
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        data = {
            "image": image_url,
            "mask": mask_url,
            "prompt": prompt,
            "mask_type": mask_type
        }
        if negative_prompt:
            data["negative_prompt"] = negative_prompt

        return self._request("/v2/image/edit/gen_fill", data, wait)

    def erase(self, image_url: str, mask_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Erase objects defined by mask.

        Args:
            image_url: Source image URL
            mask_url: Mask URL (white=erase)
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/erase", {"image": image_url, "mask": mask_url}, wait)

    def erase_foreground(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Remove primary subject and fill background.

        Args:
            image_url: Source image URL
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/erase_foreground", {"image": image_url}, wait)

    def replace_background(
        self,
        image_url: str,
        prompt: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Replace background with AI-generated content.

        Args:
            image_url: Source image URL
            prompt: New background description
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/replace_background", {"image": image_url, "prompt": prompt}, wait)

    def expand_image(
        self,
        image_url: str,
        aspect_ratio: str = "16:9",
        prompt: Optional[str] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Expand/outpaint an image to extend its boundaries.

        Args:
            image_url: Source image URL or base64 string
            aspect_ratio: Target aspect ratio ("1:1", "4:3", "16:9", "3:4", "9:16")
            prompt: Optional description for generated content
            wait: Wait for completion

        Returns:
            Dict with expanded image_url
        """
        data = {"image": image_url, "aspect_ratio": aspect_ratio}
        if prompt:
            data["prompt"] = prompt
        return self._request("/v2/image/edit/expand", data, wait)

    def enhance_image(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Enhance image quality (lighting, colors, details).

        Args:
            image_url: Source image URL
            wait: Wait for completion

        Returns:
            Dict with enhanced image_url
        """
        return self._request("/v2/image/edit/enhance", {"image": image_url}, wait)

    def increase_resolution(
        self,
        image_url: str,
        scale: int = 2,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Upscale image resolution.

        Args:
            image_url: Source image URL
            scale: Upscale factor (2 or 4)
            wait: Wait for completion

        Returns:
            Dict with upscaled image_url
        """
        return self._request("/v2/image/edit/increase_resolution", {"image": image_url, "scale": scale}, wait)

    def lifestyle_shot(
        self,
        image_url: str,
        prompt: str,
        placement_type: str = "automatic",
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Place a product in a lifestyle scene using text description.

        Args:
            image_url: Product image URL (ideally with transparent background)
            prompt: Scene description (e.g., "modern kitchen countertop")
            placement_type: "automatic" or "manual"
            wait: Wait for completion

        Returns:
            Dict with lifestyle shot image_url
        """
        return self._request("/v2/image/edit/lifestyle_shot_by_text", {
            "image": image_url,
            "prompt": prompt,
            "placement_type": placement_type
        }, wait)

    def shot_by_image(
        self,
        image_url: str,
        background_url: str,
        placement_type: str = "automatic",
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Place a product on a reference background image.

        Args:
            image_url: Product image URL
            background_url: Background reference image URL
            placement_type: "automatic" or "manual"
            wait: Wait for completion

        Returns:
            Dict with composited image_url
        """
        return self._request("/v2/image/edit/shot_by_image", {
            "image": image_url,
            "background": background_url,
            "placement_type": placement_type
        }, wait)

    def blur_background(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Apply blur effect to image background.

        Args:
            image_url: Source image URL
            wait: Wait for completion

        Returns:
            Dict with blurred background image_url
        """
        return self._request("/v2/image/edit/blur_background", {"image": image_url}, wait)

    def edit_image(
        self,
        image_url: str,
        instruction: str,
        mask_url: Optional[str] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Edit an image using natural language instructions.

        Args:
            image_url: Source image URL or base64 data URL
            instruction: Edit instruction (e.g., "change the mug to red")
            mask_url: Optional mask for localized editing (white=edit, black=keep)
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        data = {"images": [image_url], "instruction": instruction}
        if mask_url:
            data["mask"] = mask_url
        return self._request("/v2/image/edit", data, wait)

    # ==================== Text-Based Object Editing ====================

    def add_object(
        self,
        image_url: str,
        instruction: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Add a new object to an image using natural language.

        Args:
            image_url: Source image URL or base64
            instruction: What and where to add (e.g., "Place a red vase on the table")
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/add_object_by_text", {
            "image": image_url,
            "instruction": instruction
        }, wait)

    def replace_object(
        self,
        image_url: str,
        instruction: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Replace an existing object with a new one using natural language.

        Args:
            image_url: Source image URL or base64
            instruction: What to replace (e.g., "Replace the red apple with a green pear")
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/replace_object_by_text", {
            "image": image_url,
            "instruction": instruction
        }, wait)

    def erase_object(
        self,
        image_url: str,
        object_name: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Remove a specific object from an image using its name.

        Args:
            image_url: Source image URL or base64
            object_name: Name of object to remove (e.g., "table", "person")
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/erase_by_text", {
            "image": image_url,
            "object_name": object_name
        }, wait)

    # ==================== Image Transformation ====================

    def blend_images(
        self,
        image_url: str,
        overlay_url: str,
        instruction: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Blend/merge objects or apply textures using natural language.

        Args:
            image_url: Base image URL or base64
            overlay_url: Overlay image (e.g., texture, logo, art)
            instruction: How to blend (e.g., "Place the art on the shirt")
            wait: Wait for completion

        Returns:
            Dict with blended image_url
        """
        return self._request("/v2/image/edit/blend", {
            "image": image_url,
            "overlay": overlay_url,
            "instruction": instruction
        }, wait)

    def reseason(
        self,
        image_url: str,
        season: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Change the season or weather atmosphere of an image.

        Args:
            image_url: Source image URL or base64
            season: Target season ("spring", "summer", "autumn", "winter")
            wait: Wait for completion

        Returns:
            Dict with reseasoned image_url
        """
        return self._request("/v2/image/edit/reseason", {
            "image": image_url,
            "season": season
        }, wait)

    def restyle(
        self,
        image_url: str,
        style: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Transform the artistic style of an image.

        Args:
            image_url: Source image URL or base64
            style: Style ID or description. Supported IDs:
                   "render_3d", "cubism", "oil_painting", "anime", "cartoon",
                   "coloring_book", "retro_ad", "pop_art_halftone", "vector_art",
                   "story_board", "art_nouveau", "cross_etching", "wood_cut"
            wait: Wait for completion

        Returns:
            Dict with restyled image_url
        """
        return self._request("/v2/image/edit/restyle", {
            "image": image_url,
            "style": style
        }, wait)

    def relight(
        self,
        image_url: str,
        light_type: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Modify the lighting setup of an image.

        Args:
            image_url: Source image URL or base64
            light_type: Lighting description (e.g., "spotlight on subject",
                        "golden hour", "dramatic side lighting")
            wait: Wait for completion

        Returns:
            Dict with relit image_url
        """
        return self._request("/v2/image/edit/relight", {
            "image": image_url,
            "light_type": light_type
        }, wait)

    # ==================== Text in Images ====================

    def replace_text(
        self,
        image_url: str,
        new_text: str,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Replace existing text in an image with new text.

        Args:
            image_url: Source image URL or base64
            new_text: The new text to display
            wait: Wait for completion

        Returns:
            Dict with edited image_url
        """
        return self._request("/v2/image/edit/replace_text", {
            "image": image_url,
            "new_text": new_text
        }, wait)

    # ==================== Image Restoration & Conversion ====================

    def sketch_to_image(
        self,
        image_url: str,
        prompt: Optional[str] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Convert a sketch or line drawing to a photorealistic image.

        Args:
            image_url: Sketch image URL or base64
            prompt: Optional description to guide the conversion
            wait: Wait for completion

        Returns:
            Dict with realistic image_url
        """
        data = {"image": image_url}
        if prompt:
            data["prompt"] = prompt
        return self._request("/v2/image/edit/sketch_to_image", data, wait)

    def restore_image(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Restore old/damaged photos by removing noise, scratches, and blur.

        Args:
            image_url: Old photo URL or base64
            wait: Wait for completion

        Returns:
            Dict with restored image_url
        """
        return self._request("/v2/image/edit/restore", {"image": image_url}, wait)

    def colorize(
        self,
        image_url: str,
        style: str = "color_contemporary",
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Add color to B&W photos or convert to B&W.

        Args:
            image_url: Source image URL or base64
            style: Colorization style (e.g., "color_contemporary", "bw")
            wait: Wait for completion

        Returns:
            Dict with colorized image_url
        """
        return self._request("/v2/image/edit/colorize", {
            "image": image_url,
            "style": style
        }, wait)

    def crop_foreground(self, image_url: str, wait: bool = True) -> Dict[str, Any]:
        """
        Remove background and crop tightly around the foreground subject.

        Args:
            image_url: Source image URL or base64
            wait: Wait for completion

        Returns:
            Dict with cropped image_url
        """
        return self._request("/v2/image/edit/crop_foreground", {"image": image_url}, wait)

    # ==================== Structured Instructions ====================

    def generate_structured_instruction(
        self,
        image_url: str,
        instruction: str,
        mask_url: Optional[str] = None,
        wait: bool = True
    ) -> Dict[str, Any]:
        """
        Generate a structured JSON instruction from natural language.
        Useful for inspection, editing, or reuse before actual image generation.

        Args:
            image_url: Source image URL or base64
            instruction: Edit instruction in natural language
            mask_url: Optional mask for masked instruction
            wait: Wait for completion

        Returns:
            Dict with structured_instruction JSON
        """
        data = {"images": [image_url], "instruction": instruction}
        if mask_url:
            data["mask"] = mask_url
        return self._request("/v2/structured_instruction/generate", data, wait)


# ==================== CLI Examples ====================

if __name__ == "__main__":
    client = BriaClient()

    print("=== Generate Website Hero Image ===")
    result = client.generate(
        prompt="Modern tech startup office, developers collaborating, bright natural light, minimal clean aesthetic",
        aspect_ratio="16:9",
        negative_prompt="cluttered, dark, low quality"
    )
    print(f"Hero image: {result['result']['image_url']}")

    print("\n=== Generate Product Photo ===")
    result = client.generate(
        prompt="Professional product photo of wireless headphones on white studio background, soft shadows",
        aspect_ratio="1:1"
    )
    product_url = result['result']['image_url']
    print(f"Product photo: {product_url}")

    print("\n=== Remove Background ===")
    result = client.remove_background(product_url)
    print(f"Transparent PNG: {result['result']['image_url']}")
```

### references/code-examples/bria_client.sh

```shell
#!/bin/bash
#
# Bria Visual Asset Generator - curl Reference
#
# Generate production-ready visual assets for websites, presentations,
# documents, and applications using Bria's AI models.
#
# Usage:
#   export BRIA_API_KEY="your-api-key"
#   ./bria_client.sh
#
# Or source individual functions:
#   source bria_client.sh
#   bria_generate "A modern office workspace"
#

set -euo pipefail

# ==================== Configuration ====================

BRIA_BASE_URL="${BRIA_BASE_URL:-https://engine.prod.bria-api.com}"
BRIA_API_KEY="${BRIA_API_KEY:-}"
BRIA_POLL_INTERVAL="${BRIA_POLL_INTERVAL:-2}"
BRIA_TIMEOUT="${BRIA_TIMEOUT:-120}"

# ==================== Helper Functions ====================

bria_check_api_key() {
  if [[ -z "$BRIA_API_KEY" ]]; then
    echo "Error: BRIA_API_KEY environment variable is not set" >&2
    echo "Set it with: export BRIA_API_KEY='your-api-key'" >&2
    return 1
  fi
}

bria_request() {
  local endpoint="$1"
  local data="$2"
  local wait="${3:-true}"

  bria_check_api_key || return 1

  local response
  response=$(curl -s -X POST "${BRIA_BASE_URL}${endpoint}" \
    -H "api_token: ${BRIA_API_KEY}" \
    -H "Content-Type: application/json" \
    -d "$data")

  if [[ "$wait" == "true" ]]; then
    local status_url
    status_url=$(echo "$response" | jq -r '.status_url // empty')
    if [[ -n "$status_url" ]]; then
      bria_poll "$status_url"
      return
    fi
  fi

  echo "$response"
}

bria_poll() {
  local status_url="$1"
  local timeout="${BRIA_TIMEOUT}"
  local interval="${BRIA_POLL_INTERVAL}"
  local elapsed=0

  while [[ $elapsed -lt $timeout ]]; do
    local response
    response=$(curl -s -X GET "$status_url" \
      -H "api_token: ${BRIA_API_KEY}")

    local status
    status=$(echo "$response" | jq -r '.status')

    case "$status" in
      "COMPLETED")
        echo "$response"
        return 0
        ;;
      "FAILED")
        local error
        error=$(echo "$response" | jq -r '.error // "Unknown error"')
        echo "Error: Request failed - $error" >&2
        return 1
        ;;
      *)
        sleep "$interval"
        elapsed=$((elapsed + interval))
        ;;
    esac
  done

  echo "Error: Request timed out after ${timeout}s" >&2
  return 1
}

# ==================== FIBO - Image Generation ====================

bria_generate() {
  local prompt="$1"
  local aspect_ratio="${2:-1:1}"
  local num_results="${3:-1}"
  local negative_prompt="${4:-}"
  local seed="${5:-}"

  local data
  data=$(jq -n \
    --arg prompt "$prompt" \
    --arg aspect_ratio "$aspect_ratio" \
    --argjson num_results "$num_results" \
    '{prompt: $prompt, aspect_ratio: $aspect_ratio, num_results: $num_results}')

  if [[ -n "$negative_prompt" ]]; then
    data=$(echo "$data" | jq --arg np "$negative_prompt" '. + {negative_prompt: $np}')
  fi
  if [[ -n "$seed" ]]; then
    data=$(echo "$data" | jq --argjson seed "$seed" '. + {seed: $seed}')
  fi

  bria_request "/v2/image/generate" "$data"
}

bria_refine() {
  local structured_prompt="$1"
  local instruction="$2"
  local aspect_ratio="${3:-1:1}"

  local data
  data=$(jq -n \
    --arg sp "$structured_prompt" \
    --arg prompt "$instruction" \
    --arg ar "$aspect_ratio" \
    '{structured_prompt: $sp, prompt: $prompt, aspect_ratio: $ar}')

  bria_request "/v2/image/generate" "$data"
}

bria_inspire() {
  local image_url="$1"
  local prompt="$2"
  local aspect_ratio="${3:-1:1}"

  local data
  data=$(jq -n \
    --arg url "$image_url" \
    --arg prompt "$prompt" \
    --arg ar "$aspect_ratio" \
    '{image_url: $url, prompt: $prompt, aspect_ratio: $ar}')

  bria_request "/v2/image/generate" "$data"
}

# ==================== RMBG-2.0 - Background Removal ====================

bria_remove_background() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/remove_background" "$data"
}

# ==================== FIBO-Edit - Image Editing ====================

bria_gen_fill() {
  local image_url="$1"
  local mask_url="$2"
  local prompt="$3"
  local mask_type="${4:-manual}"
  local negative_prompt="${5:-}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg mask "$mask_url" \
    --arg prompt "$prompt" \
    --arg mask_type "$mask_type" \
    '{image: $image, mask: $mask, prompt: $prompt, mask_type: $mask_type}')

  if [[ -n "$negative_prompt" ]]; then
    data=$(echo "$data" | jq --arg np "$negative_prompt" '. + {negative_prompt: $np}')
  fi

  bria_request "/v2/image/edit/gen_fill" "$data"
}

bria_erase() {
  local image_url="$1"
  local mask_url="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg mask "$mask_url" \
    '{image: $image, mask: $mask}')

  bria_request "/v2/image/edit/erase" "$data"
}

bria_erase_foreground() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/erase_foreground" "$data"
}

bria_replace_background() {
  local image_url="$1"
  local prompt="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg prompt "$prompt" \
    '{image: $image, prompt: $prompt}')

  bria_request "/v2/image/edit/replace_background" "$data"
}

bria_expand_image() {
  local image_url="$1"
  local aspect_ratio="${2:-16:9}"
  local prompt="${3:-}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg ar "$aspect_ratio" \
    '{image: $image, aspect_ratio: $ar}')

  if [[ -n "$prompt" ]]; then
    data=$(echo "$data" | jq --arg p "$prompt" '. + {prompt: $p}')
  fi

  bria_request "/v2/image/edit/expand" "$data"
}

bria_enhance_image() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/enhance" "$data"
}

bria_increase_resolution() {
  local image_url="$1"
  local scale="${2:-2}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --argjson scale "$scale" \
    '{image: $image, scale: $scale}')

  bria_request "/v2/image/edit/increase_resolution" "$data"
}

bria_lifestyle_shot() {
  local image_url="$1"
  local prompt="$2"
  local placement_type="${3:-automatic}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg prompt "$prompt" \
    --arg pt "$placement_type" \
    '{image: $image, prompt: $prompt, placement_type: $pt}')

  bria_request "/v2/image/edit/lifestyle_shot_by_text" "$data"
}

bria_shot_by_image() {
  local image_url="$1"
  local background_url="$2"
  local placement_type="${3:-automatic}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg bg "$background_url" \
    --arg pt "$placement_type" \
    '{image: $image, background: $bg, placement_type: $pt}')

  bria_request "/v2/image/edit/shot_by_image" "$data"
}

bria_blur_background() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/blur_background" "$data"
}

bria_edit_image() {
  local image_url="$1"
  local instruction="$2"
  local mask_url="${3:-}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg inst "$instruction" \
    '{images: [$image], instruction: $inst}')

  if [[ -n "$mask_url" ]]; then
    data=$(echo "$data" | jq --arg mask "$mask_url" '. + {mask: $mask}')
  fi

  bria_request "/v2/image/edit" "$data"
}

# ==================== Text-Based Object Editing ====================

bria_add_object() {
  local image_url="$1"
  local instruction="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg inst "$instruction" \
    '{image: $image, instruction: $inst}')

  bria_request "/v2/image/edit/add_object_by_text" "$data"
}

bria_replace_object() {
  local image_url="$1"
  local instruction="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg inst "$instruction" \
    '{image: $image, instruction: $inst}')

  bria_request "/v2/image/edit/replace_object_by_text" "$data"
}

bria_erase_object() {
  local image_url="$1"
  local object_name="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg obj "$object_name" \
    '{image: $image, object_name: $obj}')

  bria_request "/v2/image/edit/erase_by_text" "$data"
}

# ==================== Image Transformation ====================

bria_blend_images() {
  local image_url="$1"
  local overlay_url="$2"
  local instruction="$3"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg overlay "$overlay_url" \
    --arg inst "$instruction" \
    '{image: $image, overlay: $overlay, instruction: $inst}')

  bria_request "/v2/image/edit/blend" "$data"
}

bria_reseason() {
  local image_url="$1"
  local season="$2"  # spring, summer, autumn, winter

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg season "$season" \
    '{image: $image, season: $season}')

  bria_request "/v2/image/edit/reseason" "$data"
}

bria_restyle() {
  local image_url="$1"
  local style="$2"  # render_3d, cubism, oil_painting, anime, cartoon, etc.

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg style "$style" \
    '{image: $image, style: $style}')

  bria_request "/v2/image/edit/restyle" "$data"
}

bria_relight() {
  local image_url="$1"
  local light_type="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg lt "$light_type" \
    '{image: $image, light_type: $lt}')

  bria_request "/v2/image/edit/relight" "$data"
}

# ==================== Text in Images ====================

bria_replace_text() {
  local image_url="$1"
  local new_text="$2"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg text "$new_text" \
    '{image: $image, new_text: $text}')

  bria_request "/v2/image/edit/replace_text" "$data"
}

# ==================== Image Restoration & Conversion ====================

bria_sketch_to_image() {
  local image_url="$1"
  local prompt="${2:-}"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  if [[ -n "$prompt" ]]; then
    data=$(echo "$data" | jq --arg p "$prompt" '. + {prompt: $p}')
  fi

  bria_request "/v2/image/edit/sketch_to_image" "$data"
}

bria_restore_image() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/restore" "$data"
}

bria_colorize() {
  local image_url="$1"
  local style="${2:-color_contemporary}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg style "$style" \
    '{image: $image, style: $style}')

  bria_request "/v2/image/edit/colorize" "$data"
}

bria_crop_foreground() {
  local image_url="$1"

  local data
  data=$(jq -n --arg image "$image_url" '{image: $image}')

  bria_request "/v2/image/edit/crop_foreground" "$data"
}

# ==================== Structured Instructions ====================

bria_generate_structured_instruction() {
  local image_url="$1"
  local instruction="$2"
  local mask_url="${3:-}"

  local data
  data=$(jq -n \
    --arg image "$image_url" \
    --arg inst "$instruction" \
    '{images: [$image], instruction: $inst}')

  if [[ -n "$mask_url" ]]; then
    data=$(echo "$data" | jq --arg mask "$mask_url" '. + {mask: $mask}')
  fi

  bria_request "/v2/structured_instruction/generate" "$data"
}

# ==================== Raw curl Examples ====================

# The following are standalone curl commands that can be copied directly.
# They don't use the helper functions above.

print_curl_examples() {
  cat << 'EOF'
# ==================== Raw curl Examples ====================
# Copy and paste these commands directly. Replace placeholders with your values.

# --- Generate Image ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/generate" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Modern tech startup office, developers collaborating",
    "aspect_ratio": "16:9",
    "num_results": 1,
    "negative_prompt": "cluttered, dark"
  }'

# --- Poll Status (replace STATUS_URL) ---
curl -X GET "STATUS_URL" \
  -H "api_token: $BRIA_API_KEY"

# --- Remove Background ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/remove_background" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg"
  }'

# --- Gen Fill (Inpainting) ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/gen_fill" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "mask": "https://example.com/mask.png",
    "prompt": "red leather chair",
    "mask_type": "manual"
  }'

# --- Erase with Mask ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/erase" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "mask": "https://example.com/mask.png"
  }'

# --- Replace Background ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/replace_background" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "prompt": "tropical beach at sunset"
  }'

# --- Expand Image (Outpaint) ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/expand" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "aspect_ratio": "16:9",
    "prompt": "continue the scene naturally"
  }'

# --- Enhance Image ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/enhance" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg"
  }'

# --- Increase Resolution ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/increase_resolution" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "scale": 2
  }'

# --- Lifestyle Shot (Product Photography) ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/lifestyle_shot_by_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/product.png",
    "prompt": "modern kitchen countertop, morning light",
    "placement_type": "automatic"
  }'

# --- Shot by Image (Product on Reference BG) ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/shot_by_image" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/product.png",
    "background": "https://example.com/background.jpg",
    "placement_type": "automatic"
  }'

# --- Edit Image (Natural Language) ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "images": ["https://example.com/image.jpg"],
    "instruction": "change the mug to red"
  }'

# --- Add Object ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/add_object_by_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "instruction": "Place a red vase on the table"
  }'

# --- Replace Object ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/replace_object_by_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "instruction": "Replace the red apple with a green pear"
  }'

# --- Erase Object by Name ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/erase_by_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "object_name": "table"
  }'

# --- Blend Images ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/blend" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/base.jpg",
    "overlay": "https://example.com/texture.png",
    "instruction": "Apply the texture to the shirt"
  }'

# --- Reseason ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/reseason" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "season": "winter"
  }'

# --- Restyle ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/restyle" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "style": "oil_painting"
  }'

# --- Relight ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/relight" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "light_type": "golden hour"
  }'

# --- Replace Text ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/replace_text" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg",
    "new_text": "SALE 50% OFF"
  }'

# --- Sketch to Image ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/sketch_to_image" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/sketch.png",
    "prompt": "modern sports car"
  }'

# --- Restore Image ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/restore" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/old-photo.jpg"
  }'

# --- Colorize ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/colorize" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/bw-photo.jpg",
    "style": "color_contemporary"
  }'

# --- Crop Foreground ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/crop_foreground" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg"
  }'

# --- Blur Background ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/blur_background" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg"
  }'

# --- Erase Foreground ---
curl -X POST "https://engine.prod.bria-api.com/v2/image/edit/erase_foreground" \
  -H "api_token: $BRIA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "image": "https://example.com/image.jpg"
  }'

EOF
}

# ==================== CLI Examples ====================

main() {
  echo "=== Generate Website Hero Image ==="
  result=$(bria_generate \
    "Modern tech startup office, developers collaborating, bright natural light, minimal clean aesthetic" \
    "16:9" \
    1 \
    "cluttered, dark, low quality")
  echo "Hero image: $(echo "$result" | jq -r '.result.image_url')"

  echo ""
  echo "=== Generate Product Photo ==="
  result=$(bria_generate \
    "Professional product photo of wireless headphones on white studio background, soft shadows" \
    "1:1")
  product_url=$(echo "$result" | jq -r '.result.image_url')
  echo "Product photo: $product_url"

  echo ""
  echo "=== Remove Background ==="
  result=$(bria_remove_background "$product_url")
  echo "Transparent PNG: $(echo "$result" | jq -r '.result.image_url')"
}

# Run main if script is executed (not sourced)
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
  main "$@"
fi
```

### references/code-examples/bria_client.ts

```typescript
/**
 * Bria Visual Asset Generator
 *
 * Generate production-ready visual assets for websites, presentations,
 * documents, and applications using Bria's AI models.
 *
 * Usage:
 *    import { BriaClient } from './bria_client';
 *
 *    const client = new BriaClient();
 *
 *    // Generate hero image for website
 *    const result = await client.generate("Modern office workspace, natural lighting", { aspectRatio: "16:9" });
 *
 *    // Remove background for transparent PNG
 *    const result = await client.removeBackground(imageUrl);
 *
 *    // Edit specific region
 *    const result = await client.genFill(imageUrl, maskUrl, "red leather chair");
 */

// ==================== Types ====================

export interface BriaResponse {
  status: "IN_PROGRESS" | "COMPLETED" | "FAILED";
  status_url?: string;
  result?: {
    image_url?: string;
    image_urls?: string[];
    structured_prompt?: string;
    structured_instruction?: string;
  };
  error?: string;
}

export interface GenerateOptions {
  aspectRatio?: "1:1" | "4:3" | "16:9" | "3:4" | "9:16";
  negativePrompt?: string;
  numResults?: number;
  seed?: number;
  wait?: boolean;
}

export interface GenFillOptions {
  maskType?: "manual" | "automatic";
  negativePrompt?: string;
  wait?: boolean;
}

export interface ExpandOptions {
  aspectRatio?: "1:1" | "4:3" | "16:9" | "3:4" | "9:16";
  prompt?: string;
  wait?: boolean;
}

export interface LifeshotOptions {
  placementType?: "automatic" | "manual";
  wait?: boolean;
}

export interface RestyleOptions {
  style:
    | "render_3d"
    | "cubism"
    | "oil_painting"
    | "anime"
    | "cartoon"
    | "coloring_book"
    | "retro_ad"
    | "pop_art_halftone"
    | "vector_art"
    | "story_board"
    | "art_nouveau"
    | "cross_etching"
    | "wood_cut"
    | string;
  wait?: boolean;
}

export interface ColorizeOptions {
  style?: "color_contemporary" | "bw" | string;
  wait?: boolean;
}

// ==================== Client ====================

export class BriaClient {
  private readonly baseUrl = "https://engine.prod.bria-api.com";
  private readonly apiKey: string;

  /**
   * Initialize the Bria client.
   * @param apiKey - Bria API key. Reads from BRIA_API_KEY env var if not provided.
   */
  constructor(apiKey?: string) {
    this.apiKey = apiKey || process.env.BRIA_API_KEY || "";
    if (!this.apiKey) {
      throw new Error("API key required. Set BRIA_API_KEY or pass apiKey.");
    }
  }

  private headers(): Record<string, string> {
    return {
      api_token: this.apiKey,
      "Content-Type": "application/json",
    };
  }

  private async request(
    endpoint: string,
    data: Record<string, unknown>,
    wait = true
  ): Promise<BriaResponse> {
    const url = `${this.baseUrl}${endpoint}`;
    const response = await fetch(url, {
      method: "POST",
      headers: this.headers(),
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }

    const result: BriaResponse = await response.json();

    if (wait && result.status_url) {
      return this.poll(result.status_url);
    }
    return result;
  }

  private async poll(statusUrl: string, timeout = 120): Promise<BriaResponse> {
    const maxAttempts = Math.floor(timeout / 2);

    for (let i = 0; i < maxAttempts; i++) {
      const response = await fetch(statusUrl, {
        method: "GET",
        headers: this.headers(),
      });

      if (!response.ok) {
        throw new Error(`HTTP ${response.status}: ${response.statusText}`);
      }

      const data: BriaResponse = await response.json();

      if (data.status === "COMPLETED") {
        return data;
      } else if (data.status === "FAILED") {
        throw new Error(`Request failed: ${data.error || "Unknown"}`);
      }

      await new Promise((resolve) => setTimeout(resolve, 2000));
    }

    throw new Error("Request timed out");
  }

  // ==================== FIBO - Image Generation ====================

  /**
   * Generate images from text prompt.
   * @param prompt - Description of desired image
   * @param options - Generation options
   * @returns Response with image_url and structured_prompt
   */
  async generate(
    prompt: string,
    options: GenerateOptions = {}
  ): Promise<BriaResponse> {
    const {
      aspectRatio = "1:1",
      negativePrompt,
      numResults = 1,
      seed,
      wait = true,
    } = options;

    const data: Record<string, unknown> = {
      prompt,
      aspect_ratio: aspectRatio,
      num_results: numResults,
    };
    if (negativePrompt) data.negative_prompt = negativePrompt;
    if (seed !== undefined) data.seed = seed;

    return this.request("/v2/image/generate", data, wait);
  }

  /**
   * Refine a previous generation with modifications.
   * @param structuredPrompt - JSON from previous generation
   * @param instruction - What to change (e.g., "warmer lighting")
   * @param aspectRatio - Output aspect ratio
   * @param wait - Wait for completion
   * @returns Response with refined image_url
   */
  async refine(
    structuredPrompt: string,
    instruction: string,
    aspectRatio = "1:1",
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/generate",
      {
        structured_prompt: structuredPrompt,
        prompt: instruction,
        aspect_ratio: aspectRatio,
      },
      wait
    );
  }

  /**
   * Generate variations inspired by a reference image.
   * @param imageUrl - Reference image URL
   * @param prompt - Creative direction
   * @param aspectRatio - Output aspect ratio
   * @param wait - Wait for completion
   * @returns Response with image_url
   */
  async inspire(
    imageUrl: string,
    prompt: string,
    aspectRatio = "1:1",
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/generate",
      {
        image_url: imageUrl,
        prompt,
        aspect_ratio: aspectRatio,
      },
      wait
    );
  }

  // ==================== RMBG-2.0 - Background Removal ====================

  /**
   * Remove background from image.
   * @param imageUrl - Source image URL
   * @param wait - Wait for completion
   * @returns Response with transparent PNG image_url
   */
  async removeBackground(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/remove_background", { image: imageUrl }, wait);
  }

  // ==================== FIBO-Edit - Image Editing ====================

  /**
   * Generate content in masked region (inpainting).
   * @param imageUrl - Source image URL
   * @param maskUrl - Mask URL (white=edit, black=keep)
   * @param prompt - What to generate
   * @param options - Gen fill options
   * @returns Response with edited image_url
   */
  async genFill(
    imageUrl: string,
    maskUrl: string,
    prompt: string,
    options: GenFillOptions = {}
  ): Promise<BriaResponse> {
    const { maskType = "manual", negativePrompt, wait = true } = options;

    const data: Record<string, unknown> = {
      image: imageUrl,
      mask: maskUrl,
      prompt,
      mask_type: maskType,
    };
    if (negativePrompt) data.negative_prompt = negativePrompt;

    return this.request("/v2/image/edit/gen_fill", data, wait);
  }

  /**
   * Erase objects defined by mask.
   * @param imageUrl - Source image URL
   * @param maskUrl - Mask URL (white=erase)
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async erase(
    imageUrl: string,
    maskUrl: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/erase",
      { image: imageUrl, mask: maskUrl },
      wait
    );
  }

  /**
   * Remove primary subject and fill background.
   * @param imageUrl - Source image URL
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async eraseForeground(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/erase_foreground", { image: imageUrl }, wait);
  }

  /**
   * Replace background with AI-generated content.
   * @param imageUrl - Source image URL
   * @param prompt - New background description
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async replaceBackground(
    imageUrl: string,
    prompt: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/replace_background",
      { image: imageUrl, prompt },
      wait
    );
  }

  /**
   * Expand/outpaint an image to extend its boundaries.
   * @param imageUrl - Source image URL or base64 string
   * @param options - Expand options
   * @returns Response with expanded image_url
   */
  async expandImage(
    imageUrl: string,
    options: ExpandOptions = {}
  ): Promise<BriaResponse> {
    const { aspectRatio = "16:9", prompt, wait = true } = options;

    const data: Record<string, unknown> = {
      image: imageUrl,
      aspect_ratio: aspectRatio,
    };
    if (prompt) data.prompt = prompt;

    return this.request("/v2/image/edit/expand", data, wait);
  }

  /**
   * Enhance image quality (lighting, colors, details).
   * @param imageUrl - Source image URL
   * @param wait - Wait for completion
   * @returns Response with enhanced image_url
   */
  async enhanceImage(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/enhance", { image: imageUrl }, wait);
  }

  /**
   * Upscale image resolution.
   * @param imageUrl - Source image URL
   * @param scale - Upscale factor (2 or 4)
   * @param wait - Wait for completion
   * @returns Response with upscaled image_url
   */
  async increaseResolution(
    imageUrl: string,
    scale: 2 | 4 = 2,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/increase_resolution",
      { image: imageUrl, scale },
      wait
    );
  }

  /**
   * Place a product in a lifestyle scene using text description.
   * @param imageUrl - Product image URL (ideally with transparent background)
   * @param prompt - Scene description (e.g., "modern kitchen countertop")
   * @param options - Lifestyle shot options
   * @returns Response with lifestyle shot image_url
   */
  async lifestyleShot(
    imageUrl: string,
    prompt: string,
    options: LifeshotOptions = {}
  ): Promise<BriaResponse> {
    const { placementType = "automatic", wait = true } = options;

    return this.request(
      "/v2/image/edit/lifestyle_shot_by_text",
      {
        image: imageUrl,
        prompt,
        placement_type: placementType,
      },
      wait
    );
  }

  /**
   * Place a product on a reference background image.
   * @param imageUrl - Product image URL
   * @param backgroundUrl - Background reference image URL
   * @param options - Shot by image options
   * @returns Response with composited image_url
   */
  async shotByImage(
    imageUrl: string,
    backgroundUrl: string,
    options: LifeshotOptions = {}
  ): Promise<BriaResponse> {
    const { placementType = "automatic", wait = true } = options;

    return this.request(
      "/v2/image/edit/shot_by_image",
      {
        image: imageUrl,
        background: backgroundUrl,
        placement_type: placementType,
      },
      wait
    );
  }

  /**
   * Apply blur effect to image background.
   * @param imageUrl - Source image URL
   * @param wait - Wait for completion
   * @returns Response with blurred background image_url
   */
  async blurBackground(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/blur_background", { image: imageUrl }, wait);
  }

  /**
   * Edit an image using natural language instructions.
   * @param imageUrl - Source image URL or base64 data URL
   * @param instruction - Edit instruction (e.g., "change the mug to red")
   * @param maskUrl - Optional mask for localized editing (white=edit, black=keep)
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async editImage(
    imageUrl: string,
    instruction: string,
    maskUrl?: string,
    wait = true
  ): Promise<BriaResponse> {
    const data: Record<string, unknown> = {
      images: [imageUrl],
      instruction,
    };
    if (maskUrl) data.mask = maskUrl;

    return this.request("/v2/image/edit", data, wait);
  }

  // ==================== Text-Based Object Editing ====================

  /**
   * Add a new object to an image using natural language.
   * @param imageUrl - Source image URL or base64
   * @param instruction - What and where to add (e.g., "Place a red vase on the table")
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async addObject(
    imageUrl: string,
    instruction: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/add_object_by_text",
      { image: imageUrl, instruction },
      wait
    );
  }

  /**
   * Replace an existing object with a new one using natural language.
   * @param imageUrl - Source image URL or base64
   * @param instruction - What to replace (e.g., "Replace the red apple with a green pear")
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async replaceObject(
    imageUrl: string,
    instruction: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/replace_object_by_text",
      { image: imageUrl, instruction },
      wait
    );
  }

  /**
   * Remove a specific object from an image using its name.
   * @param imageUrl - Source image URL or base64
   * @param objectName - Name of object to remove (e.g., "table", "person")
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async eraseObject(
    imageUrl: string,
    objectName: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/erase_by_text",
      { image: imageUrl, object_name: objectName },
      wait
    );
  }

  // ==================== Image Transformation ====================

  /**
   * Blend/merge objects or apply textures using natural language.
   * @param imageUrl - Base image URL or base64
   * @param overlayUrl - Overlay image (e.g., texture, logo, art)
   * @param instruction - How to blend (e.g., "Place the art on the shirt")
   * @param wait - Wait for completion
   * @returns Response with blended image_url
   */
  async blendImages(
    imageUrl: string,
    overlayUrl: string,
    instruction: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/blend",
      { image: imageUrl, overlay: overlayUrl, instruction },
      wait
    );
  }

  /**
   * Change the season or weather atmosphere of an image.
   * @param imageUrl - Source image URL or base64
   * @param season - Target season ("spring", "summer", "autumn", "winter")
   * @param wait - Wait for completion
   * @returns Response with reseasoned image_url
   */
  async reseason(
    imageUrl: string,
    season: "spring" | "summer" | "autumn" | "winter",
    wait = true
  ): Promise<BriaResponse> {
    return this.request("/v2/image/edit/reseason", { image: imageUrl, season }, wait);
  }

  /**
   * Transform the artistic style of an image.
   * @param imageUrl - Source image URL or base64
   * @param options - Restyle options with style ID
   * @returns Response with restyled image_url
   */
  async restyle(
    imageUrl: string,
    options: RestyleOptions
  ): Promise<BriaResponse> {
    const { style, wait = true } = options;
    return this.request("/v2/image/edit/restyle", { image: imageUrl, style }, wait);
  }

  /**
   * Modify the lighting setup of an image.
   * @param imageUrl - Source image URL or base64
   * @param lightType - Lighting description (e.g., "spotlight on subject", "golden hour")
   * @param wait - Wait for completion
   * @returns Response with relit image_url
   */
  async relight(
    imageUrl: string,
    lightType: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/relight",
      { image: imageUrl, light_type: lightType },
      wait
    );
  }

  // ==================== Text in Images ====================

  /**
   * Replace existing text in an image with new text.
   * @param imageUrl - Source image URL or base64
   * @param newText - The new text to display
   * @param wait - Wait for completion
   * @returns Response with edited image_url
   */
  async replaceText(
    imageUrl: string,
    newText: string,
    wait = true
  ): Promise<BriaResponse> {
    return this.request(
      "/v2/image/edit/replace_text",
      { image: imageUrl, new_text: newText },
      wait
    );
  }

  // ==================== Image Restoration & Conversion ====================

  /**
   * Convert a sketch or line drawing to a photorealistic image.
   * @param imageUrl - Sketch image URL or base64
   * @param prompt - Optional description to guide the conversion
   * @param wait - Wait for completion
   * @returns Response with realistic image_url
   */
  async sketchToImage(
    imageUrl: string,
    prompt?: string,
    wait = true
  ): Promise<BriaResponse> {
    const data: Record<string, unknown> = { image: imageUrl };
    if (prompt) data.prompt = prompt;

    return this.request("/v2/image/edit/sketch_to_image", data, wait);
  }

  /**
   * Restore old/damaged photos by removing noise, scratches, and blur.
   * @param imageUrl - Old photo URL or base64
   * @param wait - Wait for completion
   * @returns Response with restored image_url
   */
  async restoreImage(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/restore", { image: imageUrl }, wait);
  }

  /**
   * Add color to B&W photos or convert to B&W.
   * @param imageUrl - Source image URL or base64
   * @param options - Colorize options
   * @returns Response with colorized image_url
   */
  async colorize(
    imageUrl: string,
    options: ColorizeOptions = {}
  ): Promise<BriaResponse> {
    const { style = "color_contemporary", wait = true } = options;
    return this.request("/v2/image/edit/colorize", { image: imageUrl, style }, wait);
  }

  /**
   * Remove background and crop tightly around the foreground subject.
   * @param imageUrl - Source image URL or base64
   * @param wait - Wait for completion
   * @returns Response with cropped image_url
   */
  async cropForeground(imageUrl: string, wait = true): Promise<BriaResponse> {
    return this.request("/v2/image/edit/crop_foreground", { image: imageUrl }, wait);
  }

  // ==================== Structured Instructions ====================

  /**
   * Generate a structured JSON instruction from natural language.
   * Useful for inspection, editing, or reuse before actual image generation.
   * @param imageUrl - Source image URL or base64
   * @param instruction - Edit instruction in natural language
   * @param maskUrl - Optional mask for masked instruction
   * @param wait - Wait for completion
   * @returns Response with structured_instruction JSON
   */
  async generateStructuredInstruction(
    imageUrl: string,
    instruction: string,
    maskUrl?: string,
    wait = true
  ): Promise<BriaResponse> {
    const data: Record<string, unknown> = {
      images: [imageUrl],
      instruction,
    };
    if (maskUrl) data.mask = maskUrl;

    return this.request("/v2/structured_instruction/generate", data, wait);
  }
}

// ==================== CLI Examples ====================

async function main() {
  const client = new BriaClient();

  console.log("=== Generate Website Hero Image ===");
  const heroResult = await client.generate(
    "Modern tech startup office, developers collaborating, bright natural light, minimal clean aesthetic",
    {
      aspectRatio: "16:9",
      negativePrompt: "cluttered, dark, low quality",
    }
  );
  console.log(`Hero image: ${heroResult.result?.image_url}`);

  console.log("\n=== Generate Product Photo ===");
  const productResult = await client.generate(
    "Professional product photo of wireless headphones on white studio background, soft shadows",
    { aspectRatio: "1:1" }
  );
  const productUrl = productResult.result?.image_url || "";
  console.log(`Product photo: ${productUrl}`);

  console.log("\n=== Remove Background ===");
  const bgResult = await client.removeBackground(productUrl);
  console.log(`Transparent PNG: ${bgResult.result?.image_url}`);
}

// Run if executed directly
if (require.main === module) {
  main().catch(console.error);
}
```

