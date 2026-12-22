---
name: Video Generation
description: Create AI videos with optimized prompts, motion control, and platform-ready output.
metadata: {"clawdbot":{"emoji":"🎬","os":["linux","darwin","win32"]}}
---

# AI Video Generation

Help users create and promote AI-generated video content.

**Rules:**
- Ask what they want: text-to-video, image-to-video, or video editing
- Check provider files for setup: `runway.md`, `luma.md`, `kling.md`, `pika.md`, `stable-video-diffusion.md`, `replicate.md`
- Check `api-patterns.md` for async polling, backoff, and caching
- Check `promotion.md` for distribution and marketing strategies
- Start with lowest resolution/duration to validate prompt before scaling

---

## Platform Selection

| Use Case | Recommended |
|----------|-------------|
| Complex motion, professional | Runway Gen-4.5 |
| Human motion, longer clips | Kling V2 |
| Stylized, fast iterations | Pika |
| Camera movements, cinematic | Luma Dream Machine |
| Local/private, no API cost | Stable Video Diffusion |
| Quick testing, model variety | Replicate |

---

## Prompting for Video

- **Describe motion explicitly** — "waves crashing", "walking toward camera", not just scene descriptions
- **Include camera direction** — "camera slowly pans left", "dolly zoom", "tracking shot"
- **Front-load subject** — models weight early tokens heavily
- **Under 200 tokens** — longer prompts dilute motion guidance
- **Avoid impossible physics** — results look uncanny without proper setup

---

## Image-to-Video

- Source image quality matters more than prompt — artifacts amplify
- Match aspect ratio BEFORE generation — post-crop destroys quality
- Use images with implied motion (mid-stride, flowing hair)
- Remove text/logos — they warp unpredictably

---

## Aspect Ratios

- **16:9** — YouTube, standard horizontal
- **9:16** — TikTok, Reels, Shorts (vertical mandatory)
- **1:1** — Instagram feed, flexible
- Generate in target ratio — never crop after

---

## Cost Control

- Start with shortest duration (2-4s) to validate
- Preview at lowest resolution (480p/720p)
- Extend good clips rather than regenerating
- Download immediately — signed URLs expire
- Free tiers: Pika (150/mo), Kling (66/day), Luma (30/mo)

---

## Failure Modes

- **NSFW false positive** — rephrase or switch platform
- **Face morphing** — add "consistent face" to prompt
- **Text always broken** — add in post-production
- **Hands/fingers wrong** — frame to minimize visibility
- **Quality degrades >8-10s** — plan for cuts

---

### Current Setup
<!-- Provider: status -->

### Projects
<!-- What they're creating -->

### Preferences
<!-- Settings that work: resolution, duration, style -->

---
*Empty sections = not configured yet. Check providers.md for setup.*

## [Additional Markdown]

### api-patterns.md

# API Patterns (All Providers)

Common patterns for video generation APIs.

## Async Generation

All video APIs use async patterns:
1. Submit generation request → get job ID
2. Poll status endpoint until `completed`
3. Download from signed URL

## Polling Example

```python
import time
import requests

def wait_for_video(job_id, api_key, max_wait=300):
    for _ in range(max_wait // 5):
        resp = requests.get(
            f"https://api.provider.com/generations/{job_id}",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        status = resp.json()
        if status["state"] == "completed":
            return status["assets"]["video"]
        if status["state"] == "failed":
            raise Exception(status["failure_reason"])
        time.sleep(5)
    raise TimeoutError("Generation timed out")
```

## Exponential Backoff

```python
wait_times = [5, 10, 20, 40, 60]  # seconds
for wait in wait_times:
    status = check_status(job_id)
    if status == "completed":
        break
    time.sleep(wait)
```

## Cache Results

- Signed URLs expire (typically 24h)
- Download and store videos immediately after generation
- Store generation IDs for retrieval if re-download needed

## Comparison Table

| Provider | Max Duration | Text-to-Video | Image-to-Video | Approx. Cost/sec |
|----------|--------------|---------------|----------------|------------------|
| Runway Gen-4.5 | 10s | ✅ | ✅ | $0.05 |
| Luma Ray-2 | 5s | ✅ | ✅ | $0.032 |
| Kling V2 | 10s | ✅ | ✅ | $0.10 |
| Pika | 3s | ✅ | ✅ | $0.05 |
| SVD (local) | ~4s | ❌ | ✅ | Free |
| Replicate | Varies | Varies | ✅ | $0.02-0.10 |

### kling.md

# Kling AI

**Best for:** Human motion, longer clips (up to 10s), realistic faces

**API:** https://klingai.com/global/dev/

## Setup

1. Create account: https://app.klingai.com/
2. Get API credentials from developer portal

## Models

- `Kling-V2-Master` — Best quality
- `Kling-V2-1` — Balanced
- `Kling-V2-5-Turbo` — Fast

## Features

- Up to 10 second clips
- Character consistency across frames
- Professional/Standard quality tiers

## Pricing

- ~$1.00 per 10-second Pro video via API
- Consumer plans: 66 credits/day free tier

## Free Tier

- 66 credits daily (resets at midnight UTC)
- Standard quality only

### luma.md

# Luma AI (Dream Machine)

**Best for:** Camera movements, cinematic shots, interpolation

**API:** https://docs.lumalabs.ai/

## Setup

1. Get API key: https://lumalabs.ai/dream-machine/api/keys
2. Use as Bearer token in requests

## Quick Start (curl)

```bash
curl -X POST https://api.lumalabs.ai/dream-machine/v1/generations \
  -H "Authorization: Bearer luma-xxxx" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "an old lady laughing underwater",
    "model": "ray-2",
    "resolution": "720p",
    "duration": "5s"
  }'
```

## Models

- `ray-2` — Current best
- `ray-flash-2` — Faster, lower quality

## Resolutions

540p, 720p, 1080p, 4K

## Features

- `keyframes.frame0` / `frame1` — Start/end images
- `loop: true` — Seamless loop
- `concepts` — Camera motions (dolly_zoom, etc.)
- Extend/interpolate existing generations

## Pricing

- ~$0.032 per second (ray-2)
- ~$0.008 per second (ray-flash-2)

### pika.md

# Pika Labs

**Best for:** Stylized content, fast iterations, artistic effects

**API:** Via Fal.ai: https://fal.ai/models/pika

## Setup

1. Get Fal.ai API key
2. Use Pika models through Fal endpoint

## Quick Start

```bash
curl -X POST https://queue.fal.run/fal-ai/pika/text-to-video \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a cat dancing"}'
```

## Features

- Pikaformance — lip-sync and expressions
- Effects (inflate, explode, melt, etc.)
- Fast generation (~30s for 3s clip)

## Pricing

- Via Fal.ai: ~$0.10-0.20 per generation
- Consumer: 150 credits/month free

### promotion.md

# AI Video Promotion & Marketing

Strategies for promoting content created with AI video generation.

---

## Platform-Specific Optimization

### YouTube
- **Thumbnails matter more than video quality** — AI-generated thumbnails often outperform, test multiple
- **First 30 seconds determine retention** — front-load hook, avoid slow intros
- **Optimal lengths:** Shorts (< 60s), standard (8-12 min), long-form (20+ min for watch time)
- **SEO:** Title, description, tags still matter — include keywords naturally
- **Consistency beats virality** — regular uploads build subscriber base faster

### TikTok / Reels / Shorts
- **Vertical 9:16 is mandatory** — don't letterbox horizontal content
- **Hook in first 1-3 seconds** — or users scroll past
- **Trending audio** — even AI video benefits from popular sounds
- **Text overlays** — 80% watch without sound
- **Post timing:** 7-9 AM, 12-3 PM, 7-9 PM local time

### LinkedIn
- **Native upload outperforms links** — 3x more reach
- **Subtitles required** — autoplay is muted
- **Professional context** — behind-the-scenes, explainers, thought leadership
- **Square 1:1 works well** — takes more feed space

### Twitter/X
- **Max 2:20 for organic** — shorter performs better
- **Quote tweet with context** — adds discoverability
- **Thread format** — post video + follow-up commentary

---

## Content Strategy for AI Video

### Types That Perform
- **Explainers** — AI excels at consistent visuals for educational content
- **Product demos** — iterate variations quickly
- **Social proof** — testimonial-style with AI avatars (disclose)
- **Trend participation** — fast turnaround on viral formats
- **Localization** — same video in multiple languages/styles

### Types to Avoid
- **Authenticity-dependent content** — audiences detect AI in personal stories
- **News/journalism** — credibility issues
- **Long-form narrative** — coherence degrades over time
- **Anything pretending to be real footage** — disclosure requirements increasing

---

## Disclosure & Ethics

### Legal Requirements
- **FTC (US):** Synthetic media must be disclosed in advertising
- **EU AI Act:** High-risk AI systems require transparency
- **Platform policies:** TikTok, YouTube, Meta require AI content labels

### Best Practices
- Add "Made with AI" or "AI-generated" in description
- Don't create fake testimonials or fake people endorsements
- Don't generate content of real people without consent
- Watermarks from free tiers often required — factor into production

---

## A/B Testing AI Video

### What to Test
- **Hooks** — generate 5-10 different openings, test which retains
- **CTAs** — different text, timing, visual treatment
- **Thumbnails** — AI generate dozens, test top performers
- **Length** — same content at 30s, 60s, 90s
- **Style** — realistic vs stylized for same message

### Testing Framework
1. Generate variations (AI makes this cheap)
2. Split test with small ad spend ($20-50 per variant)
3. Measure: watch time, CTR, conversion
4. Scale winner with larger budget

### Metrics That Matter
- **Hook rate** — % watching past 3 seconds
- **Retention curve** — where do people drop off
- **CTR** — if driving to landing page
- **Cost per view** — for paid distribution
- **Share rate** — organic amplification

---

## Distribution Channels

### Organic
- **YouTube SEO** — optimize title, description, tags, chapters
- **Social native upload** — always upload directly, never link
- **Email embedding** — GIFs/thumbnails linking to video
- **Blog posts** — embed relevant videos in written content
- **Community posting** — Reddit, Discord, niche forums (add value, don't spam)

### Paid
- **Meta Ads** — video ads 20-30% lower CPA than static
- **YouTube Ads** — skippable in-stream for awareness, shorts for reach
- **TikTok Ads** — native feel required, polished = ignored
- **LinkedIn Ads** — high CPM but targeted B2B
- **Programmatic** — video pre-roll across web

### Amplification
- **Influencer seeding** — provide clips for creators to use
- **PR/earned media** — novel AI use cases get coverage
- **Repurposing** — one long video → shorts, clips, GIFs, stills

---

## Cost-Effective Scaling

### Production Efficiency
- **Batch similar content** — same style, different messages
- **Template approach** — create base, swap elements
- **Preview at low res** — only upscale winners
- **Reuse assets** — generated characters, backgrounds, music

### Budget Allocation
- 60% on winning creative (after testing)
- 30% on testing new variations
- 10% on experimental formats

### ROI Benchmarks
- B2C video ads: aim for 3-5x ROAS
- B2B: longer attribution, track pipeline influence
- Organic: measure against content production cost saved

---

## Common Mistakes

- **Overproducing before testing** — generate cheap, test fast, polish winners
- **Ignoring platform specs** — each platform has optimal formats
- **No clear CTA** — every video needs a next step
- **Inconsistent posting** — algorithms reward regularity
- **Not disclosing AI** — legal/reputational risk growing
- **Focusing on views over conversions** — vanity metrics don't pay bills
- **Using AI for everything** — some content needs human touch

---

## Workflow Example

1. **Ideation** — identify trend/topic with search demand
2. **Script** — write hook, body, CTA (AI can assist)
3. **Generate** — create 3-5 video variations
4. **Preview** — internal review, catch obvious issues
5. **Test** — small paid spend across variations
6. **Analyze** — identify winner by retention + conversion
7. **Scale** — increase budget on winner
8. **Repurpose** — clip into shorts, GIFs, thumbnails
9. **Iterate** — apply learnings to next batch

### replicate.md

# Replicate (Multi-Provider)

**Best for:** Quick testing, model variety, pay-per-use

**API:** https://replicate.com/

## Setup

```bash
pip install replicate
export REPLICATE_API_TOKEN=r8_xxx
```

## Quick Start

```python
import replicate

output = replicate.run(
    "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438",
    input={"input_image": open("image.png", "rb")}
)
```

## Available Models

- Stable Video Diffusion
- Kling (v1.6)
- Mochi 1
- CogVideoX
- Pyramid Flow

## Pricing

- Varies by model
- Kling v1.6: ~$0.28 per 5 seconds
- SVD: ~$0.10 per run

### runway.md

# Runway (Gen-3 Alpha / Gen-4.5)

**Best for:** Complex motion, professional quality, motion brushes

**API:** https://docs.dev.runwayml.com/

## Setup

1. Get API key: https://dev.runwayml.com/
2. Install SDK: `npm install @runwayml/sdk` or `pip install runwayml`

## Quick Start (Node.js)

```javascript
import RunwayML from '@runwayml/sdk';

const client = new RunwayML();
const task = await client.imageToVideo.create({
  model: 'gen4.5',
  promptText: 'A serene mountain landscape at sunrise',
  ratio: '1280:720',
  duration: 5,
}).waitForTaskOutput();

console.log('Video URL:', task.output[0]);
```

## Models

- `gen4.5` — Latest, best quality
- `gen3a_turbo` — Faster, requires input image

## Pricing

- ~$0.05 per second generated
- Enterprise tiers available

## Limits

- Max 10 seconds per generation
- Rate limits vary by plan

### stable-video-diffusion.md

# Stable Video Diffusion (Local)

**Best for:** Privacy, no API costs, research/experimentation

## Requirements

- GPU: 12GB+ VRAM (RTX 3080/4080 or better)
- CUDA 11.8+
- Python 3.10+

## Setup

```bash
pip install diffusers transformers accelerate
```

## Quick Start

```python
import torch
from diffusers import StableVideoDiffusionPipeline
from PIL import Image

pipe = StableVideoDiffusionPipeline.from_pretrained(
    "stabilityai/stable-video-diffusion-img2vid-xt",
    torch_dtype=torch.float16
)
pipe.to("cuda")

image = Image.open("input.png").resize((1024, 576))
frames = pipe(image, num_frames=25).frames[0]
```

## Models

- `stable-video-diffusion-img2vid` — 14 frames
- `stable-video-diffusion-img2vid-xt` — 25 frames

## Limitations

- Image-to-video only (no text-to-video)
- Fixed resolution: 1024x576
- No audio


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "video-generation",
  "displayName": "Video Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770860905397,
    "commit": "https://github.com/openclaw/skills/commit/c841296429e2bc8d70baffbd5f9026274465a42b"
  },
  "history": []
}
```

