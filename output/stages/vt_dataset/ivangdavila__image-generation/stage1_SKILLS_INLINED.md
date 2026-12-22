---
name: Image Generation
slug: image-generation
version: 1.0.2
homepage: https://clawic.com/skills/image-generation
description: Create AI images with prompt engineering, style control, and provider guides for Midjourney, DALL-E, Stable Diffusion, Flux, and Leonardo.
changelog: Added detailed provider endpoints documentation and feedback section
metadata: {"clawdbot":{"emoji":"🎨","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs AI-generated images. Agent handles text-to-image, image editing, style transfer, upscaling, and provider selection.

## Architecture

User preferences persist in `~/image-generation/`. See `memory-template.md` for setup.

```
~/image-generation/
├── memory.md      # Current provider, style, projects
└── history.md     # Past generations (optional)
```

## Quick Reference

| Topic | File |
|-------|------|
| Memory setup | `memory-template.md` |
| Prompt techniques | `prompting.md` |
| API handling | `api-patterns.md` |
| OpenAI/DALL-E | `openai.md` |
| Midjourney | `midjourney.md` |
| Stable Diffusion | `stable-diffusion.md` |
| Flux | `flux.md` |
| Leonardo | `leonardo.md` |
| Ideogram | `ideogram.md` |
| Replicate | `replicate.md` |

## Core Rules

### 1. Check Memory First
Read `~/image-generation/memory.md` for user's provider, preferred styles, and project context.

### 2. Draft Before Final
- Start at 512x512 or 1024x1024 to validate prompt
- Generate 4+ variations
- Only upscale the winner

### 3. Provider Selection by Task

| Task | Best Provider |
|------|---------------|
| Photorealism | Midjourney, Flux Pro |
| Text in images | Ideogram, DALL-E 3 |
| Fast iteration | Flux Schnell, Leonardo |
| Maximum control | Stable Diffusion |
| Inpainting/editing | DALL-E 3, Stable Diffusion |
| Budget API | Replicate, Leonardo |

### 4. Prompt Structure
- Subject first: "A red fox" not "In the forest there is a red fox"
- Style keywords: "cinematic lighting", "oil painting", "studio photography"
- Be specific: "golden hour sunlight" not "good lighting"
- Match aspect ratio to content: 1:1 portraits, 16:9 landscapes

### 5. Update Memory
| Event | Action |
|-------|--------|
| User chooses provider | Save to memory.md |
| Style works well | Note in memory.md |
| New project started | Add to memory.md |

## Common Traps

- **Hands/fingers wrong** → regenerate or use inpainting
- **Text garbled** → use Ideogram or add text in post-production
- **Faces distorted** → add "detailed face" to prompt, use face-fix models
- **Style inconsistent** → lock seed, use reference images
- **Watermarks appearing** → check model training, use clean models

## Security & Privacy

**Data that leaves your machine:**
- Prompts sent to chosen AI provider for generation

**Data that stays local:**
- Provider preferences in `~/image-generation/`
- No telemetry or analytics

**This skill does NOT:**
- Store generated images (provider handles storage)
- Access files outside `~/image-generation/`

## External Endpoints

| Provider | Endpoint | Data Sent | Purpose |
|----------|----------|-----------|---------|
| OpenAI | api.openai.com | Prompt text | DALL-E generation |
| Midjourney | discord.com | Prompt text | Image generation |
| Stability AI | api.stability.ai | Prompt text | Stable Diffusion |
| Replicate | api.replicate.com | Prompt text | Flux, SD models |
| Leonardo | cloud.leonardo.ai | Prompt text | Leonardo generation |
| Ideogram | api.ideogram.ai | Prompt text | Text-in-image |

Endpoints depend on chosen provider. No other data is sent externally.

## Trust

By using this skill, prompts are sent to third-party AI providers (OpenAI, Midjourney, Stability AI, etc.).
Only install if you trust these services with your prompts.

## Feedback

- If useful: `clawhub star image-generation`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### api-patterns.md

# API Patterns (All Providers)

Common patterns for image generation APIs.

## Sync vs Async

**Synchronous (blocking):**
- OpenAI, some Replicate calls
- Returns image directly
- Simpler but can timeout on slow generations

**Asynchronous (polling):**
- Leonardo, most production APIs
- Submit job → get ID → poll until complete
- Required for reliability at scale

## Polling Pattern

```python
import time
import requests

def wait_for_image(job_id, api_key, max_wait=120):
    for _ in range(max_wait // 2):
        resp = requests.get(
            f"https://api.provider.com/generations/{job_id}",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        result = resp.json()
        if result["status"] == "COMPLETE":
            return result["images"]
        if result["status"] == "FAILED":
            raise Exception(result.get("error", "Generation failed"))
        time.sleep(2)
    raise TimeoutError("Generation timed out")
```

## Webhook Pattern

```python
# Submit with webhook
response = requests.post(
    "https://api.provider.com/generate",
    json={
        "prompt": "...",
        "webhook_url": "https://your-server.com/callback"
    }
)

# Your webhook receives:
# POST /callback
# {"job_id": "xxx", "status": "complete", "images": [...]}
```

## Error Handling

```python
try:
    result = generate_image(prompt)
except RateLimitError:
    time.sleep(60)
    result = generate_image(prompt)
except ContentPolicyError:
    # Prompt was flagged
    result = generate_image(sanitize_prompt(prompt))
except TimeoutError:
    # Try with simpler prompt or different model
    pass
```

## Batch Processing

```python
import asyncio

async def generate_batch(prompts, max_concurrent=5):
    semaphore = asyncio.Semaphore(max_concurrent)
    
    async def generate_one(prompt):
        async with semaphore:
            return await async_generate(prompt)
    
    return await asyncio.gather(*[generate_one(p) for p in prompts])
```

## Caching Results

- Store images locally after generation
- Use content-hash as filename for deduplication
- Cache prompt → result mapping for identical prompts
- APIs may provide temporary URLs (download immediately)

## Cost Tracking

```python
# Track per-generation costs
costs = {
    "dalle3_hd": 0.08,
    "dalle3_standard": 0.04,
    "sdxl": 0.01,
    "flux_schnell": 0.003
}

def track_generation(model, count=1):
    cost = costs.get(model, 0.05) * count
    log_cost(model, cost)
    return cost
```

## Comparison Table

| Provider | Sync/Async | Webhook | Batch | Avg Time |
|----------|------------|---------|-------|----------|
| OpenAI | Sync | ❌ | ❌ | 10-20s |
| Leonardo | Async | ✅ | ✅ | 15-30s |
| Replicate | Both | ✅ | ✅ | 5-30s |
| Midjourney | N/A | ❌ | ❌ | 30-60s |
| Flux API | Async | ✅ | ✅ | 5-15s |

### flux.md

# Flux (Black Forest Labs)

**Best for:** Photorealism, prompt adherence, fast generation

**API:** https://docs.bfl.ai/

## Models

- **Flux Pro** — Best quality, API only
- **Flux Dev** — High quality, non-commercial license
- **Flux Schnell** — 1-4 steps, Apache 2.0 license, fastest

## Setup (Local - Diffusers)

```bash
pip install diffusers transformers accelerate sentencepiece
```

## Quick Start (Flux Schnell)

```python
import torch
from diffusers import FluxPipeline

pipe = FluxPipeline.from_pretrained(
    "black-forest-labs/FLUX.1-schnell",
    torch_dtype=torch.bfloat16
)
pipe.enable_model_cpu_offload()

image = pipe(
    prompt="A cat holding a sign that says hello world",
    height=1024,
    width=1024,
    guidance_scale=0,  # Schnell doesn't use guidance
    num_inference_steps=4,
    max_sequence_length=256
).images[0]

image.save("flux-output.png")
```

## Quick Start (Flux Dev)

```python
pipe = FluxPipeline.from_pretrained(
    "black-forest-labs/FLUX.1-dev",
    torch_dtype=torch.bfloat16
)
pipe.to("cuda")

image = pipe(
    prompt="A detailed portrait of an astronaut",
    height=1024,
    width=1024,
    guidance_scale=3.5,
    num_inference_steps=50,
    max_sequence_length=512
).images[0]
```

## BFL API (Flux Pro)

```bash
curl -X POST https://api.bfl.ai/v1/image \
  -H "Authorization: Bearer $BFL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A serene mountain landscape",
    "width": 1024,
    "height": 1024
  }'
```

## Requirements

- Schnell: 12GB+ VRAM
- Dev: 24GB+ VRAM (or CPU offload with 16GB)

## Pricing (API)

- Flux Pro: ~$0.05/image
- Via Replicate/fal.ai: varies

## Tips

- Flux excels at text in images
- Schnell is best for rapid iteration
- Dev/Pro for final production quality
- Use longer prompts for better results (up to 512 tokens)

### ideogram.md

# Ideogram

**Best for:** Text rendering in images, typography, logos

**API:** https://ideogram.ai/api

## Why Ideogram

Ideogram is specifically trained for accurate text rendering — it handles:
- Signs and posters
- Logos with text
- Book covers
- T-shirt designs
- Any image requiring readable text

## Setup

1. Create account: https://ideogram.ai/
2. Get API key from settings

```bash
export IDEOGRAM_API_KEY="your-key"
```

## Quick Start

```python
import requests

response = requests.post(
    "https://api.ideogram.ai/generate",
    headers={
        "Api-Key": IDEOGRAM_API_KEY,
        "Content-Type": "application/json"
    },
    json={
        "image_request": {
            "prompt": "A coffee shop sign that says 'Morning Brew'",
            "model": "V_2",
            "magic_prompt_option": "AUTO",
            "aspect_ratio": "ASPECT_1_1"
        }
    }
)
```

## Models

- `V_2` — Latest, best text rendering
- `V_1_TURBO` — Faster, slightly lower quality
- `V_1` — Original model

## Aspect Ratios

- `ASPECT_1_1` — Square
- `ASPECT_16_9` — Landscape
- `ASPECT_9_16` — Portrait
- `ASPECT_4_3`, `ASPECT_3_4` — Standard photo

## Magic Prompt

- `AUTO` — AI enhances prompt (recommended)
- `ON` — Always enhance
- `OFF` — Use exact prompt

## Pricing

- Free tier: 25 images/day
- Basic: $7/mo (400 images)
- Plus: $16/mo (1000 images)
- Pro: $48/mo (3000 images)
- API: Pay per image

## Tips

- Put text in quotes: `A sign that says "Hello World"`
- Ideogram is the go-to for any text-in-image needs
- Use for logos, signage, typography-heavy designs
- Combine with other models: generate with Ideogram, upscale elsewhere

### leonardo.md

# Leonardo AI

**Best for:** Game assets, character design, consistent styles

**API:** https://docs.leonardo.ai/

## Setup

1. Create account: https://leonardo.ai/
2. Get API key from dashboard
3. $5 free credit to start

```bash
export LEONARDO_API_KEY="your-key"
```

## Quick Start

```python
import requests

response = requests.post(
    "https://cloud.leonardo.ai/api/rest/v1/generations",
    headers={
        "Authorization": f"Bearer {LEONARDO_API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "prompt": "A fantasy warrior character",
        "modelId": "6bef9f1b-29cb-40c7-b9df-32b51c1f67d3",  # Leonardo Creative
        "width": 1024,
        "height": 1024,
        "num_images": 4
    }
)
generation_id = response.json()["sdGenerationJob"]["generationId"]
```

## Poll for Results

```python
import time

while True:
    result = requests.get(
        f"https://cloud.leonardo.ai/api/rest/v1/generations/{generation_id}",
        headers={"Authorization": f"Bearer {LEONARDO_API_KEY}"}
    ).json()
    
    if result["generations_by_pk"]["status"] == "COMPLETE":
        images = result["generations_by_pk"]["generated_images"]
        break
    time.sleep(2)
```

## Models

- **Leonardo Creative** — General purpose
- **Leonardo Diffusion XL** — Photorealistic
- **Leonardo Vision XL** — Photography
- **PhotoReal** — Hyper-realistic photos
- **DreamShaper** — Artistic/fantasy

## Features

- **Alchemy** — Enhanced quality pipeline
- **Phoenix** — Latest model with best prompt adherence
- **Elements** — Style modifiers
- **Motion** — Video from images

## Pricing

- Free: 150 tokens/day
- API: Pay-as-you-go (~$0.02-0.10/image depending on settings)

## Tips

- Use Alchemy for best quality (costs more tokens)
- Leonardo excels at consistent character generation
- Great for game assets and concept art

### memory-template.md

# Memory Setup — Image Generation

## Initial Setup

Create directory on first use:
```bash
mkdir -p ~/image-generation
touch ~/image-generation/memory.md
```

## memory.md Template

Copy to `~/image-generation/memory.md`:

```markdown
# Image Generation Memory

## Provider
<!-- Preferred provider. Format: "provider: status" -->
<!-- Examples: midjourney: active subscription, dall-e: api configured -->

## Projects
<!-- What they're creating. Format: "project: description" -->
<!-- Examples: product shots: e-commerce catalog, book covers: fantasy series -->

## Preferences
<!-- Settings that work. Format: "setting: value" -->
<!-- Examples: style: cinematic lighting, resolution: 1024x1024 draft -->

---
*Last updated: YYYY-MM-DD*
```

## Optional: history.md

For users who want to track past generations:

```markdown
# Generation History

## Recent
<!-- Last 10 generations. Format: "date | prompt | provider | result" -->

## Successful Prompts
<!-- Prompts that worked well for reuse -->
```

### midjourney.md

# Midjourney

**Best for:** Artistic quality, photorealism, aesthetic output

**Access:** Discord bot or web app (no official API)

## Usage (Discord)

```
/imagine prompt: a serene japanese garden at sunset --ar 16:9 --v 6.1
```

## Key Parameters

- `--ar X:Y` — Aspect ratio (16:9, 1:1, 9:16, etc.)
- `--v 6.1` — Model version (6.1 is latest)
- `--style raw` — Less Midjourney aesthetic, more literal
- `--stylize N` — Style strength 0-1000 (default 100)
- `--chaos N` — Variation 0-100 (higher = more diverse)
- `--no X` — Negative prompt (exclude elements)
- `--seed N` — Reproducible results
- `--tile` — Seamless tiling pattern

## Quality Settings

- `--q .25` — Draft quality (fastest)
- `--q .5` — Low quality
- `--q 1` — Standard quality (default)

## Image Reference

```
/imagine prompt: [image_url] a portrait in this style --iw 1.5
```

- `--iw N` — Image weight 0.5-2 (higher = more influence)

## Unofficial APIs

- ImagineAPI.dev — REST API wrapper
- ttapi.io — Third-party API service
- GoAPI — Alternative wrapper

**Note:** Unofficial APIs may violate ToS and can be unreliable.

## Pricing (Subscription)

- Basic: $10/mo (~200 images)
- Standard: $30/mo (~unlimited relaxed)
- Pro: $60/mo (fast hours, stealth mode)

## Tips

- Midjourney excels at aesthetic interpretation
- Use `--style raw` for more prompt-literal results
- Describe mood, lighting, and atmosphere
- Reference artists or art movements for style

### openai.md

# OpenAI (DALL-E 3 / GPT Image)

**Best for:** Text rendering, instruction following, editing

**API:** https://platform.openai.com/docs/guides/images

## Models

- `gpt-image-1` — Latest, multimodal, best instruction following
- `dall-e-3` — High quality, good text rendering
- `dall-e-2` — Faster, lower quality, supports editing

## Setup

```python
from openai import OpenAI
client = OpenAI()  # Uses OPENAI_API_KEY env var
```

## Text-to-Image (DALL-E 3)

```python
response = client.images.generate(
    model="dall-e-3",
    prompt="A white siamese cat wearing a beret",
    size="1024x1024",
    quality="hd",  # "standard" or "hd"
    n=1  # DALL-E 3 only supports n=1
)
image_url = response.data[0].url
```

## Image Editing (DALL-E 2)

```python
response = client.images.edit(
    model="dall-e-2",
    image=open("image.png", "rb"),
    mask=open("mask.png", "rb"),  # Transparent areas = edit zone
    prompt="A sunlit indoor lounge area with a pool",
    size="1024x1024",
    n=1
)
```

## Sizes

- DALL-E 3: 1024x1024, 1024x1792, 1792x1024
- DALL-E 2: 256x256, 512x512, 1024x1024

## Pricing

- DALL-E 3 HD 1024x1024: $0.080/image
- DALL-E 3 Standard: $0.040/image
- DALL-E 2 1024x1024: $0.020/image

## Tips

- DALL-E 3 rewrites prompts for safety — check `revised_prompt` in response
- Use `style="natural"` or `style="vivid"` to control output style
- For consistent characters, describe in extreme detail

### prompting.md

# Image Prompting Guide

Techniques for writing effective image generation prompts.

## Prompt Structure

**Basic formula:**
```
[Subject] + [Style] + [Lighting] + [Composition] + [Quality modifiers]
```

**Example:**
```
A red fox in a snowy forest, digital art style, golden hour lighting, 
close-up portrait, highly detailed, 8k resolution
```

## Subject Description

- Start with the main subject
- Be specific: "a tabby cat" not "a cat"
- Include pose/action: "sitting", "running", "looking at camera"
- Describe clothing/accessories if relevant

## Style Keywords

**Art Styles:**
- photorealistic, hyperrealistic
- digital art, concept art
- oil painting, watercolor
- anime, manga style
- 3D render, CGI

**Photography Styles:**
- portrait photography
- street photography
- product photography
- macro photography
- cinematic still

**Artist References:**
- "in the style of [artist]"
- "inspired by Studio Ghibli"
- "art nouveau style"

## Lighting

- golden hour, sunset lighting
- studio lighting, soft box
- dramatic lighting, chiaroscuro
- neon lighting, cyberpunk
- natural light, overcast
- backlit, rim lighting

## Composition

- close-up, extreme close-up
- full body shot
- wide angle, panoramic
- bird's eye view, top down
- low angle, worm's eye view
- rule of thirds

## Quality Modifiers

**Positive:**
- highly detailed, intricate details
- sharp focus, crisp
- 8k, 4k resolution
- professional photography
- award winning

**Avoid (often overused):**
- "beautiful" (too vague)
- "amazing" (doesn't help)
- "perfect" (triggers nothing specific)

## Negative Prompts

Tell the model what to avoid:

```
Negative: blurry, low quality, distorted, disfigured, 
bad anatomy, wrong proportions, watermark, signature,
text, logo, ugly, duplicate, morbid, mutilated
```

**Per-model support:**
- Stable Diffusion: Full support
- Midjourney: `--no [element]`
- DALL-E: Not supported
- Flux: Limited support

## Prompt Length

| Model | Optimal Length |
|-------|---------------|
| DALL-E 3 | 20-100 words |
| Midjourney | 20-60 words |
| Stable Diffusion | 75-150 tokens |
| Flux | Up to 512 tokens |

Longer isn't always better — be concise and specific.

## Weights & Emphasis

**Stable Diffusion / ComfyUI:**
```
(important element:1.5)  # More weight
[less important:0.5]     # Less weight
```

**Midjourney:**
```
element:: 2  # Double weight
```

## Seeds for Consistency

Lock the seed to reproduce results:
- Same seed + same prompt = same image
- Useful for character consistency
- Change seed to explore variations

## Iterative Refinement

1. Start with simple prompt
2. Generate, evaluate
3. Add specificity where needed
4. Remove elements that don't help
5. Repeat until satisfied

## Common Mistakes

- **Too vague:** "a nice picture" → "a serene lake at sunset, reflection"
- **Too long:** Models ignore later tokens
- **Conflicting styles:** "realistic anime" confuses models
- **Missing context:** "a person" → "a young woman with red hair, wearing..."
- **Overloading:** Too many concepts compete for attention

### replicate.md

# Replicate (Multi-Provider)

**Best for:** Quick testing, model variety, pay-per-use

**API:** https://replicate.com/

## Setup

```bash
pip install replicate
export REPLICATE_API_TOKEN="r8_xxx"
```

## Quick Start

```python
import replicate

output = replicate.run(
    "stability-ai/sdxl:7762fd07cf82c948538e41f63f77d685e02b063e37e496e96eefd46c929f9bdc",
    input={
        "prompt": "A majestic eagle soaring over mountains",
        "negative_prompt": "blurry, low quality",
        "width": 1024,
        "height": 1024
    }
)
# output is a list of URLs
print(output[0])
```

## Popular Models

| Model | Use Case | Cost |
|-------|----------|------|
| `stability-ai/sdxl` | General purpose | ~$0.01 |
| `black-forest-labs/flux-schnell` | Fast iteration | ~$0.003 |
| `black-forest-labs/flux-dev` | High quality | ~$0.03 |
| `lucataco/flux-dev-lora` | LoRA support | ~$0.03 |
| `bytedance/sdxl-lightning-4step` | Ultra fast | ~$0.005 |

## Async Pattern

```python
# Start generation
prediction = replicate.predictions.create(
    model="stability-ai/sdxl",
    input={"prompt": "A sunset over the ocean"}
)

# Poll for completion
while prediction.status not in ["succeeded", "failed"]:
    prediction.reload()
    time.sleep(1)

# Get result
if prediction.status == "succeeded":
    image_url = prediction.output[0]
```

## Webhook Support

```python
prediction = replicate.predictions.create(
    model="stability-ai/sdxl",
    input={"prompt": "..."},
    webhook="https://your-server.com/webhook",
    webhook_events_filter=["completed"]
)
```

## Pricing

- Pay per second of compute
- Most image models: $0.003-0.05 per image
- No monthly commitment
- Check model page for exact pricing

## Tips

- Great for testing different models quickly
- Use webhooks for production instead of polling
- Replicate hosts most popular open-source models
- Easy to switch between models

### stable-diffusion.md

# Stable Diffusion (Local)

**Best for:** Full control, privacy, fine-tuning, no API costs

## Models

- **SDXL 1.0** — Best quality, 1024x1024 native
- **SD 1.5** — Faster, huge ecosystem of fine-tunes
- **SDXL Turbo** — 1-4 steps, real-time generation
- **SD 3.5** — Latest, improved text rendering

## Requirements

- GPU: 8GB+ VRAM (12GB+ recommended for SDXL)
- CUDA 11.8+ or ROCm for AMD
- Python 3.10+

## Setup (Diffusers)

```bash
pip install diffusers transformers accelerate torch
```

## Quick Start

```python
import torch
from diffusers import StableDiffusionXLPipeline

pipe = StableDiffusionXLPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16
)
pipe.to("cuda")

image = pipe(
    prompt="A majestic lion in a field of flowers",
    negative_prompt="blurry, low quality, distorted",
    num_inference_steps=30,
    guidance_scale=7.5,
    width=1024,
    height=1024
).images[0]

image.save("lion.png")
```

## Key Parameters

- `num_inference_steps` — Quality vs speed (20-50)
- `guidance_scale` — Prompt adherence (5-15, default 7.5)
- `negative_prompt` — What to avoid
- `seed` — Reproducibility via `generator=torch.Generator().manual_seed(N)`

## img2img (Image Editing)

```python
from diffusers import StableDiffusionXLImg2ImgPipeline

pipe = StableDiffusionXLImg2ImgPipeline.from_pretrained(...)
image = pipe(
    prompt="A painting in impressionist style",
    image=init_image,
    strength=0.5,  # 0=no change, 1=full regeneration
).images[0]
```

## Inpainting

```python
from diffusers import StableDiffusionXLInpaintPipeline

pipe = StableDiffusionXLInpaintPipeline.from_pretrained(...)
image = pipe(
    prompt="A cat sitting on the couch",
    image=init_image,
    mask_image=mask,  # White = inpaint, black = keep
).images[0]
```

## Web UIs

- **ComfyUI** — Node-based, powerful workflows
- **Automatic1111** — Feature-rich, extensions
- **Fooocus** — Simple, Midjourney-like experience

## Tips

- Use LoRAs for specific styles/characters
- VAE affects color saturation
- Higher steps ≠ always better (diminishing returns after 30-40)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "image-generation",
  "displayName": "Image Generation",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771447797134,
    "commit": "https://github.com/openclaw/skills/commit/f304dfe8e5b11371448d7cbdb2d0f0034f9c2003"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770860921673,
      "commit": "https://github.com/openclaw/skills/commit/47c8a896eaabc304dfc7876c398d216c5e5e07b0"
    }
  ]
}
```

