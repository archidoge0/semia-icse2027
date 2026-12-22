---
name: fliz-ai-video-generator
version: 1.0.0
author: gregorybeyrouti
description: |
  Complete integration guide for the Fliz REST API - an AI-powered video generation platform that transforms text content into professional videos with voiceovers, AI-generated images, and subtitles.
  
  Use this skill when:
  - Creating integrations with Fliz API (WordPress, Zapier, Make, n8n, custom apps)
  - Building video generation workflows via API
  - Implementing webhook handlers for video completion notifications
  - Developing automation tools that create, manage, or translate videos
  - Troubleshooting Fliz API errors or authentication issues
  - Understanding video processing steps and status polling
  
  Key capabilities: video creation from text/Brief, video status monitoring, translation, duplication, voice/music listing, webhook notifications.
homepage: https://fliz.ai
tags: [video, ai, fliz, content-creation, automation, api]
metadata:
  clawdbot:
    emoji: "🎬"
    primaryEnv: FLIZ_API_KEY
---

# Fliz API Integration Skill

Transform text content into AI-generated videos programmatically.

## Quick Reference

| Item | Value |
|------|-------|
| Base URL | `https://app.fliz.ai` |
| Auth | Bearer Token (JWT) |
| Get Token | https://app.fliz.ai/api-keys |
| API Docs | https://app.fliz.ai/api-docs |
| Format | JSON |

## Authentication

All requests require Bearer token authentication:

```bash
curl -X GET "https://app.fliz.ai/api/rest/voices" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json"
```

Test connection by calling `GET /api/rest/voices` - returns 200 if token is valid.

## Core Endpoints

### 1. Create Video

```
POST /api/rest/video
```

**Minimal request:**
```json
{
  "fliz_video_create_input": {
    "name": "Video Title",
    "description": "Full content text to transform into video",
    "format": "size_16_9",
    "lang": "en"
  }
}
```

**Response:**
```json
{
  "fliz_video_create": {
    "video_id": "a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d"
  }
}
```

> **CRITICAL**: The `description` field must contain the FULL TEXT content. Fliz does NOT extract content from URLs - upstream systems must fetch/process content first.

### 2. Get Video Status

```
GET /api/rest/videos/{id}
```

Poll this endpoint to track video generation progress. Check the `step` field:

| Step | Status |
|------|--------|
| `pending` → `scrapping` → `script` → `image_*` → `speech` → `video_rendering` | Processing |
| `complete` | ✅ Ready - `url` field contains MP4 |
| `failed` / `failed_unrecoverable` | ❌ Error - check `error` field |
| `user_action` | ⚠️ Requires manual intervention |

### 3. List Videos

```
GET /api/rest/videos?limit=20&offset=0
```

### 4. Translate Video

```
POST /api/rest/videos/{from_video_id}/translate?new_lang=fr
```

Creates a new video in the target language.

### 5. Duplicate Video

```
POST /api/rest/videos/{from_video_id}/duplicate
```

### 6. List Voices / Musics

```
GET /api/rest/voices
GET /api/rest/musics
```

## Video Creation Parameters

### Required Fields
- `name` (string): Video title
- `description` (string): Full text content
- `format` (enum): `size_16_9` | `size_9_16` | `square`
- `lang` (string): ISO 639-1 code (en, fr, es, de, pt, etc.)

### Optional Customization

| Field | Description | Default |
|-------|-------------|---------|
| `category` | `article` \| `product` \| `ad` | `article` |
| `script_style` | Narrative style | auto |
| `image_style` | Visual style | `hyperrealistic` |
| `caption_style` | Subtitle style | `animated_background` |
| `caption_position` | `bottom` \| `center` | `bottom` |
| `caption_font` | Font family | `poppins` |
| `caption_color` | Hex color (#FFFFFF) | white |
| `caption_uppercase` | Boolean | false |
| `voice_id` | Custom voice ID | auto |
| `is_male_voice` | Boolean | auto |
| `music_id` | Music track ID | auto |
| `music_url` | Custom music URL | null |
| `music_volume` | 0-100 | 15 |
| `watermark_url` | Image URL | null |
| `site_url` | CTA URL | null |
| `site_name` | CTA text | null |
| `webhook_url` | Callback URL | null |
| `is_automatic` | Auto-process | true |
| `video_animation_mode` | `full_video` \| `hook_only` | `full_video` |
| `image_urls` | Array of URLs | null |

> **Note**: For `product` and `ad` categories, `image_urls` is required (3-10 images).

For complete enum values, see [references/enums-values.md](references/enums-values.md).

## Webhooks

Configure `webhook_url` to receive notifications when video is ready or fails:

```json
{
  "event": "video.complete",
  "video_id": "a1b2c3d4-...",
  "step": "complete",
  "url": "https://cdn.fliz.ai/videos/xxx.mp4"
}
```

## Error Handling

| HTTP Code | Meaning | Action |
|-----------|---------|--------|
| 200 | Success | Continue |
| 400 | Bad Request | Check params |
| 401 | Unauthorized | Invalid/expired token |
| 404 | Not Found | Invalid video ID |
| 429 | Rate Limited | Retry with backoff |
| 500 | Server Error | Retry later |

## Integration Patterns

### Polling Pattern (Recommended)
```
1. POST /api/rest/video → get video_id
2. Loop: GET /api/rest/videos/{id}
   - If step == "complete": done, get url
   - If step contains "failed": error
   - Else: wait 10-30s, retry
```

### Webhook Pattern
```
1. POST /api/rest/video with webhook_url
2. Process webhook callback when received
```

## Code Examples

See [assets/examples/](assets/examples/) for ready-to-use implementations:
- `python_client.py` - Full Python wrapper
- `nodejs_client.js` - Node.js implementation
- `curl_examples.sh` - cURL commands
- `webhook_handler.py` - Flask webhook server

## Scripts

| Script | Usage |
|--------|-------|
| `scripts/test_connection.py` | Validate API key |
| `scripts/create_video.py` | Create video from text file |
| `scripts/poll_status.py` | Monitor video generation |
| `scripts/list_resources.py` | Fetch voices/musics |

Run with: `python scripts/<script>.py --api-key YOUR_KEY`

## Common Issues

**"Invalid API response"**: Verify JSON structure matches documentation exactly.

**Video stuck in processing**: Check `step` field - some steps like `user_action` require manual intervention in Fliz dashboard.

**No URL extraction**: The API requires direct text input. Build content extraction into your integration.

## References

- [API Reference](references/api-reference.md) - Complete endpoint documentation
- [Enum Values](references/enums-values.md) - All valid parameter values
- [Integration Examples](assets/examples/) - Ready-to-use code

## [Additional Markdown]

### README.md

# 🎬 Fliz AI Video Generator — Agent Skill

Generate AI-powered videos from text using the [Fliz](https://fliz.ai) API. Works with **Claude Code**, **Clawdbot**, and any AI agent that supports SKILL.md.

## What is Fliz?

Fliz transforms text content into professional videos with AI-generated voiceovers, images, and subtitles. Perfect for:
- 📰 Turning articles into video content
- 🛒 Creating product showcase videos
- 📱 Generating social media shorts (TikTok, Reels, YouTube Shorts)
- 🌍 Translating videos into 15+ languages

## Quick Start

### 1. Get your API key
Sign up at [fliz.ai](https://fliz.ai) and get your key at [app.fliz.ai/api-keys](https://app.fliz.ai/api-keys).

### 2. Install the skill

**Clawdbot:**
```bash
clawdhub install fliz-ai-video-generator
```

**Claude Code:**
Copy the `SKILL.md` file into your project's `.claude/skills/` directory.

### 3. Set your API key

```bash
export FLIZ_API_KEY="your-key-here"
```

### 4. Create a video

```bash
python scripts/create_video.py --name "My Video" --description "Your content here..." --lang fr --format size_9_16
```

## Features

| Feature | Description |
|---------|-------------|
| 🎥 Video Creation | Text → AI video with voiceover, images & subtitles |
| 🌍 Translation | Translate videos into 15+ languages |
| 🎨 68 Image Styles | From hyperrealistic to anime, pixel art, watercolor... |
| 📝 16 Script Styles | News, tutorial, podcast, e-commerce, children's story... |
| 🎵 Custom Music | Choose from library or use your own |
| 🔊 Custom Voices | Male/female, multiple languages |
| 📐 3 Formats | 16:9 (YouTube), 9:16 (TikTok/Reels), 1:1 (Instagram) |
| 🔗 Webhooks | Get notified when your video is ready |

## File Structure

```
fliz-ai-video-generator/
├── SKILL.md                    # Agent skill definition (for AI agents)
├── README.md                   # This file (for humans)
├── LICENSE.txt                 # MIT License
├── references/
│   ├── api-reference.md        # Complete API documentation
│   └── enums-values.md         # All valid parameter values
├── scripts/
│   ├── create_video.py         # Create a video from text
│   ├── poll_status.py          # Monitor video generation
│   ├── list_resources.py       # List voices & music
│   └── test_connection.py      # Validate API key
└── assets/examples/
    ├── python_client.py        # Full Python wrapper
    ├── nodejs_client.js        # Node.js implementation
    ├── curl_examples.sh        # cURL commands
    └── webhook_handler.py      # Flask webhook server
```

## API Overview

```bash
# Create video
POST /api/rest/video

# Check status
GET /api/rest/videos/{id}

# List videos
GET /api/rest/videos?limit=20&offset=0

# Translate
POST /api/rest/videos/{id}/translate?new_lang=fr

# List voices & music
GET /api/rest/voices
GET /api/rest/musics
```

## Links

- 🌐 [Fliz Website](https://fliz.ai)
- 📖 [API Documentation](https://app.fliz.ai/api-docs)
- 🔑 [Get API Key](https://app.fliz.ai/api-keys)
- 📦 [ClawdHub](https://clawdhub.com/skills/fliz-ai-video-generator)

## License

MIT — see [LICENSE.txt](LICENSE.txt)

### references/api-reference.md

# Fliz API Reference

Complete technical documentation for all Fliz REST API endpoints.

## Base Configuration

```
Base URL: https://app.fliz.ai
Authentication: Bearer Token
Content-Type: application/json
```

## Authentication Header

```http
Authorization: Bearer <JWT_TOKEN>
Content-Type: application/json
```

Obtain your token at: https://app.fliz.ai/api-keys

---

## Endpoints

### POST /api/rest/video

Create a new AI-generated video.

**Request Body:**
```json
{
  "fliz_video_create_input": {
    "name": "string (required) - Video title",
    "description": "string (required) - Full text content",
    "format": "size_16_9|size_9_16|square (required)",
    "lang": "string (required) - ISO 639-1 code",
    "category": "article|product|ad",
    "script_style": "string - Narrative style enum",
    "image_style": "string - Visual style enum",
    "image_urls": ["string"] - Required for product/ad (3-10 URLs),
    "caption_style": "animated_background|bouncing_background|colored_words|scaling_words",
    "caption_position": "bottom|center",
    "caption_font": "poppins|roboto|montserrat|...",
    "caption_color": "#FFFFFF - Hex color",
    "caption_uppercase": "boolean",
    "voice_id": "string - Custom voice ID",
    "is_male_voice": "boolean",
    "music_id": "string - From /api/rest/musics",
    "music_url": "string - Custom music URL",
    "music_volume": "integer 0-100",
    "watermark_url": "string - Image URL",
    "site_url": "string - CTA URL",
    "site_name": "string - CTA display text",
    "webhook_url": "string - Callback URL",
    "is_automatic": "boolean - Auto-process to completion",
    "video_animation_mode": "full_video|hook_only"
  }
}
```

**Response 200:**
```json
{
  "fliz_video_create": {
    "video_id": "uuid"
  }
}
```

**Errors:**
- 400: Invalid parameters
- 401: Invalid/expired token
- 429: Rate limit exceeded

---

### GET /api/rest/videos/{id}

Retrieve video details and status.

**Path Parameters:**
- `id` (required): UUID format `[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}`

**Response 200:**
```json
{
  "fliz_video_by_pk": {
    "id": "uuid",
    "title": "string",
    "category": "article|product|ad",
    "format": "size_16_9|size_9_16|square",
    "lang": "string",
    "step": "string - Processing step enum",
    "url": "string|null - MP4 URL when complete",
    "error": "object|null - Error details if failed",
    "created_at": "ISO 8601 timestamp",
    "voice_id": "string|null",
    "music": {
      "id": "uuid",
      "url": "string"
    },
    "watermark": {
      "id": "uuid",
      "url": "string"
    },
    "remotion_configuration": "object - Video config"
  }
}
```

**Processing Steps (step field):**
```
pending → scrapping → script → image_prompt → image_generation → 
image_analysis → speech → transcribe → video → video_rendering → 
video_rendering_queue → complete

Error states: failed, failed_unrecoverable, failed_go_back_to_user_action
Special: user_action (requires manual intervention), block
```

---

### GET /api/rest/videos

List all videos with pagination.

**Query Parameters:**
- `limit` (integer): Number of results (default: 20)
- `offset` (integer): Pagination offset (default: 0)

**Response 200:**
```json
{
  "fliz_video": [
    {
      "id": "uuid",
      "title": "string",
      "category": "string",
      "format": "string",
      "lang": "string",
      "step": "string",
      "url": "string|null",
      "error": "object|null",
      "created_at": "timestamp"
    }
  ]
}
```

---

### POST /api/rest/videos/{from_video_id}/translate

Translate an existing video to a new language.

**Path Parameters:**
- `from_video_id` (required): Source video UUID

**Query/Body Parameters:**
- `new_lang` (required): Target language ISO 639-1 code
- `is_automatic` (optional): Boolean
- `webhook_url` (optional): Callback URL

**Response 200:**
```json
{
  "fliz_video_translate": {
    "new_video_id": "uuid"
  }
}
```

---

### POST /api/rest/videos/{from_video_id}/duplicate

Create a copy of an existing video.

**Path Parameters:**
- `from_video_id` (required): Source video UUID

**Response 200:**
```json
{
  "fliz_video_duplicate": {
    "new_video_id": "uuid"
  }
}
```

---

### GET /api/rest/voices

List available text-to-speech voices.

**Response 200:**
```json
{
  "fliz_list_voices": {
    "voices": [
      {
        "id": "string - Voice ID to use in create_video",
        "name": "string - Display name",
        "gender": "male|female",
        "samples": ["string"] - Sample audio URLs
      }
    ]
  }
}
```

---

### GET /api/rest/musics

List available background music tracks.

**Response 200:**
```json
{
  "fliz_list_musics": {
    "musics": [
      {
        "id": "string - Music ID to use in create_video",
        "name": "string - Track name",
        "theme": "string - Category (ambient, upbeat, etc.)",
        "url": "string - Preview URL"
      }
    ]
  }
}
```

---

## Webhook Payload

When `webhook_url` is configured, Fliz sends POST requests on video completion or failure:

**Success:**
```json
{
  "event": "video.complete",
  "video_id": "uuid",
  "step": "complete",
  "url": "https://cdn.fliz.ai/videos/xxx.mp4",
  "title": "string",
  "format": "string",
  "lang": "string"
}
```

**Error:**
```json
{
  "event": "video.failed",
  "video_id": "uuid",
  "step": "failed|failed_unrecoverable",
  "error": {
    "code": "string",
    "message": "string"
  }
}
```

---

## Rate Limits

- Respect 429 responses with exponential backoff
- Recommended: 1 request/second for polling
- Polling interval: 10-30 seconds for status checks

## UUID Format

All video IDs follow UUID v4 pattern:
```regex
[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}
```

Example: `a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d`

## Language Codes (ISO 639-1)

Common codes: `en`, `fr`, `es`, `de`, `it`, `pt`, `nl`, `pl`, `ru`, `ja`, `ko`, `zh`, `ar`, `hi`

### references/enums-values.md

# Fliz API Enum Values

Complete list of all valid enum values for Fliz API parameters.

## Video Format (`format`)

```
size_16_9   → Landscape 16:9 (YouTube, websites)
size_9_16   → Portrait 9:16 (TikTok, Reels, Shorts)
square      → Square 1:1 (Instagram, Facebook)
```

## Video Category (`category`)

```
article     → Blog posts, news articles (default)
product     → Product showcase (requires image_urls)
ad          → Advertisement (requires image_urls)
```

## Script Style (`script_style`)

```
classified_ad                       → Classified ad format
cooking_recipe                      → Recipe/cooking format
ecommerce_commercial_presentation   → E-commerce product showcase
ecommerce_product_test              → Product test/review format
health_wellness                     → Health & wellness content
history_culture                     → Historical/cultural content
news_narrative_podcast_style        → Podcast narrative style
news_social_media_style             → Social media optimized (default)
news_tv_style                       → TV news format
news_youtube_educational_style      → YouTube educational
psychology_personal_development     → Personal development
real_estate_listing                 → Real estate listing
science_future                      → Science & technology
step_by_step_tutorial               → Tutorial format
story_children                      → Children's story
story_paranormal                    → Paranormal/mystery story
```

## Image Style (`image_style`)

```
african_pattern              → African geometric patterns
australian_aboriginal_art    → Aboriginal dot art style
brazilian_cordel_art         → Brazilian woodcut style
charcoal                     → Charcoal drawing
classic_american_animation   → Classic Disney-style
classic_cartoon_1            → Cartoon style variant 1
classic_cartoon_2            → Cartoon style variant 2
classical_painting           → Renaissance/classical art
clay_animation               → Claymation style
color_pencil                 → Colored pencil drawing
comic_book                   → Comic book illustration
creative_collage             → Collage art style
cut_out_sticker              → Paper cutout style
cuteyukimix                  → Cute anime style
cyber_fantasy                → Cyberpunk fantasy
dark_cinematography          → Dark cinematic look
dark_digital                 → Dark digital art
dark_fantaisy                → Dark fantasy style
digital_art                  → Modern digital art
experimental_photography     → Experimental photo style
fantasy                      → Fantasy illustration
fine_art_monochrome          → Black & white fine art
future_vision                → Futuristic vision
futurism                     → Futurist art movement
horror                       → Horror style
hyperrealistic               → Photorealistic (default)
indigenous_amazonian_art     → Amazonian tribal art
ink_art                      → Ink illustration
japan_sumi_e_ink             → Japanese ink wash
japanese_animation           → Anime style
japanese_horror              → J-horror style
japanese_woodblock_print     → Ukiyo-e style
kawaii                       → Cute Japanese style
manga                        → Manga illustration
marker_art                   → Marker drawing
mexican_painting             → Mexican folk art
minimalist                   → Minimalist design
modern_gaming                → Video game style
neo_pop                      → Neo-pop art
neon_glow                    → Neon aesthetic
persian_art                  → Persian miniature
pixel_art                    → 8-bit pixel style
pop_art_1                    → Pop art variant 1
pop_art_2                    → Pop art variant 2
propaganda_style             → Propaganda poster
psychedelic_vision           → Psychedelic art
retro_gaming                 → Retro video game
retro_nostalgia              → Vintage/retro style
seventies_vibe               → 1970s aesthetic
silhouette_art               → Silhouette style
stick_figure_drawing         → Simple stick figures
storybook_1                  → Storybook style 1
storybook_2                  → Storybook style 2
storybook_3                  → Storybook style 3
style_3d_animation           → 3D rendered style
tarot_cards                  → Tarot card style
traditional_indian           → Traditional Indian art
vintage_decay                → Vintage distressed
vintage_illustration         → Vintage illustration
vintage_tattoo               → Traditional tattoo
watercolor                   → Watercolor painting
wool_felt_art                → Felt/textile art
```

## Caption Style (`caption_style`)

```
animated_background    → Animated highlight background (default)
bouncing_background    → Bouncing text animation
colored_words          → Colored word emphasis
scaling_words          → Scaling text animation
```

## Caption Position (`caption_position`)

```
bottom    → Bottom of screen (default)
center    → Center of screen
```

## Caption Font (`caption_font`)

```
cabin       → Cabin font
inter       → Inter font
lato        → Lato font
montserrat  → Montserrat font
nunito      → Nunito font
open_sans   → Open Sans font
oswald      → Oswald font
poppins     → Poppins font (default)
roboto      → Roboto font
ubuntu      → Ubuntu font
```

## Video Step (`step`) - Status Values

### Processing Steps (in order):
```
pending                 → Queued for processing
scrapping               → Extracting content
meta                    → Processing metadata
script                  → Generating script
image_prompt            → Creating image prompts
image_script            → Processing image script
image_generation        → Generating AI images
image_analysis          → Analyzing images
image_to_video          → Converting images to video
speech                  → Generating voiceover
transcribe              → Creating transcript
fix_transcribe          → Fixing transcription
translation             → Translating content
video                   → Assembling video
video_rendering         → Final rendering
video_rendering_queue   → In rendering queue
```

### Final States:
```
complete                        → ✅ Video ready (url field populated)
failed                          → ❌ Recoverable error
failed_unrecoverable            → ❌ Permanent failure
failed_go_back_to_user_action   → ⚠️ Needs user correction
user_action                     → ⚠️ Manual intervention required
block                           → ⛔ Processing blocked
```

## Video Animation Mode (`video_animation_mode`)

```
full_video    → Animate entire video (default)
hook_only     → Only animate the hook/intro
```

## Language Codes (`lang`)

ISO 639-1 codes. Common values:
```
en → English
fr → French
es → Spanish
de → German
it → Italian
pt → Portuguese
nl → Dutch
pl → Polish
ru → Russian
ja → Japanese
ko → Korean
zh → Chinese
ar → Arabic
hi → Hindi
tr → Turkish
vi → Vietnamese
th → Thai
id → Indonesian
```


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2025 Fliz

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
```

### _meta.json

```json
{
  "owner": "jb-fliz",
  "slug": "fliz-ai-video-generator",
  "displayName": "Fliz AI Video Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769532243020,
    "commit": "https://github.com/clawdbot/skills/commit/34bd4e0ba9a89462b527acd5ddcc8768ff21ccf2"
  },
  "history": []
}
```

### assets/examples/curl_examples.sh

```shell
#!/bin/bash
# ============================================================
# Fliz API cURL Examples
# ============================================================
# 
# Replace YOUR_API_KEY with your actual API key from:
# https://app.fliz.ai/api-keys
#
# Usage: Export your API key first:
#   export FLIZ_API_KEY="your-key-here"
#
# Then run individual commands or source this file.
# ============================================================

API_KEY="${FLIZ_API_KEY:-YOUR_API_KEY}"
BASE_URL="https://app.fliz.ai"

# ============================================================
# 1. TEST CONNECTION
# ============================================================
# Verify API key by fetching voices list

echo "Testing connection..."
curl -s -X GET "${BASE_URL}/api/rest/voices" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" | head -c 200

echo -e "\n"

# ============================================================
# 2. CREATE VIDEO (Minimal)
# ============================================================
# Create a video with minimum required parameters

echo "Creating video (minimal)..."
curl -s -X POST "${BASE_URL}/api/rest/video" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "fliz_video_create_input": {
      "name": "My Test Video",
      "description": "This is the full content that will be transformed into a video. The AI will generate a script, images, and voiceover based on this text.",
      "format": "size_16_9",
      "lang": "en"
    }
  }'

echo -e "\n"

# ============================================================
# 3. CREATE VIDEO (Full Options)
# ============================================================
# Create a video with all customization options

echo "Creating video (full options)..."
curl -s -X POST "${BASE_URL}/api/rest/video" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "fliz_video_create_input": {
      "name": "Customized Video",
      "description": "Your complete article or content goes here. This text will be transformed into an AI-generated video with voiceover, images, and subtitles.",
      "category": "article",
      "format": "size_9_16",
      "lang": "fr",
      "script_style": "news_social_media_style",
      "image_style": "digital_art",
      "caption_style": "animated_background",
      "caption_position": "bottom",
      "caption_font": "montserrat",
      "caption_color": "#FFFFFF",
      "caption_uppercase": false,
      "is_male_voice": false,
      "music_volume": 15,
      "site_url": "https://example.com",
      "site_name": "Example Site",
      "webhook_url": "https://your-webhook.com/fliz",
      "is_automatic": true
    }
  }'

echo -e "\n"

# ============================================================
# 4. GET VIDEO STATUS
# ============================================================
# Check video generation progress

VIDEO_ID="YOUR_VIDEO_UUID_HERE"

echo "Getting video status..."
curl -s -X GET "${BASE_URL}/api/rest/videos/${VIDEO_ID}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 5. LIST VIDEOS
# ============================================================
# Get list of videos with pagination

echo "Listing videos..."
curl -s -X GET "${BASE_URL}/api/rest/videos?limit=10&offset=0" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 6. TRANSLATE VIDEO
# ============================================================
# Translate existing video to new language

FROM_VIDEO_ID="YOUR_VIDEO_UUID_HERE"
NEW_LANG="es"

echo "Translating video to ${NEW_LANG}..."
curl -s -X POST "${BASE_URL}/api/rest/videos/${FROM_VIDEO_ID}/translate?new_lang=${NEW_LANG}" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 7. DUPLICATE VIDEO
# ============================================================
# Create a copy of existing video

echo "Duplicating video..."
curl -s -X POST "${BASE_URL}/api/rest/videos/${FROM_VIDEO_ID}/duplicate" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 8. LIST VOICES
# ============================================================
# Get available text-to-speech voices

echo "Listing voices..."
curl -s -X GET "${BASE_URL}/api/rest/voices" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 9. LIST MUSICS
# ============================================================
# Get available background music tracks

echo "Listing music tracks..."
curl -s -X GET "${BASE_URL}/api/rest/musics" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json"

echo -e "\n"

# ============================================================
# 10. POLLING SCRIPT
# ============================================================
# Poll video status until completion

poll_video() {
  local video_id="$1"
  local interval="${2:-15}"
  local max_attempts="${3:-40}"
  
  for i in $(seq 1 $max_attempts); do
    echo "Poll attempt $i/$max_attempts..."
    
    response=$(curl -s -X GET "${BASE_URL}/api/rest/videos/${video_id}" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json")
    
    step=$(echo "$response" | grep -o '"step":"[^"]*"' | cut -d'"' -f4)
    
    echo "  Status: $step"
    
    if [ "$step" = "complete" ]; then
      url=$(echo "$response" | grep -o '"url":"[^"]*"' | head -1 | cut -d'"' -f4)
      echo "✅ Video complete!"
      echo "   URL: $url"
      return 0
    fi
    
    if [[ "$step" == *"failed"* ]]; then
      echo "❌ Video failed: $step"
      return 1
    fi
    
    sleep $interval
  done
  
  echo "⏱️ Timeout reached"
  return 1
}

# Usage: poll_video "video-uuid-here" 15 40
```

### assets/examples/nodejs_client.js

```javascript
/**
 * Fliz API Node.js Client
 * 
 * A complete JavaScript/TypeScript wrapper for the Fliz REST API.
 * 
 * Installation:
 *   npm install axios
 * 
 * Usage:
 *   const FlizClient = require('./nodejs_client');
 *   const client = new FlizClient('YOUR_API_KEY');
 *   
 *   const result = await client.createVideo({
 *     name: 'My Video',
 *     description: 'Full article content...',
 *     format: 'size_16_9',
 *     lang: 'en'
 *   });
 */

const axios = require('axios');

class FlizAPIError extends Error {
  constructor(message, statusCode = null, response = null) {
    super(message);
    this.name = 'FlizAPIError';
    this.statusCode = statusCode;
    this.response = response;
  }
}

class FlizClient {
  static BASE_URL = 'https://app.fliz.ai';
  
  // Terminal states
  static COMPLETE_STATES = new Set(['complete']);
  static ERROR_STATES = new Set(['failed', 'failed_unrecoverable', 'failed_go_back_to_user_action']);
  static BLOCKED_STATES = new Set(['user_action', 'block']);

  /**
   * Create a new Fliz client
   * @param {string} apiKey - Your Fliz API key from https://app.fliz.ai/api-keys
   * @param {object} options - Optional configuration
   * @param {string} options.baseUrl - Custom base URL
   * @param {number} options.timeout - Request timeout in ms (default: 60000)
   */
  constructor(apiKey, options = {}) {
    this.apiKey = apiKey;
    this.baseUrl = options.baseUrl || FlizClient.BASE_URL;
    this.timeout = options.timeout || 60000;
    
    this.client = axios.create({
      baseURL: this.baseUrl,
      timeout: this.timeout,
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json'
      }
    });
  }

  /**
   * Make API request with error handling
   */
  async _request(method, endpoint, data = null, params = null) {
    try {
      const response = await this.client.request({
        method,
        url: endpoint,
        data,
        params
      });
      return response.data;
    } catch (error) {
      if (error.response) {
        const status = error.response.status;
        const message = error.response.data?.error || error.response.statusText;
        
        if (status === 401) {
          throw new FlizAPIError('Invalid or expired API key', 401);
        }
        if (status === 429) {
          throw new FlizAPIError('Rate limit exceeded', 429);
        }
        throw new FlizAPIError(message, status, error.response.data);
      }
      throw new FlizAPIError(error.message);
    }
  }

  /**
   * Test API connection
   * @returns {Promise<boolean>}
   */
  async testConnection() {
    await this.getVoices();
    return true;
  }

  // ========== Video Operations ==========

  /**
   * Create a new video
   * @param {object} options - Video creation options
   * @param {string} options.name - Video title (required)
   * @param {string} options.description - Full text content (required)
   * @param {string} options.format - size_16_9, size_9_16, or square
   * @param {string} options.lang - Language ISO code
   * @param {string} options.category - article, product, or ad
   * @param {string} options.scriptStyle - Narrative style
   * @param {string} options.imageStyle - Visual style
   * @param {string[]} options.imageUrls - Image URLs (required for product/ad)
   * @param {string} options.captionStyle - Subtitle style
   * @param {string} options.captionPosition - bottom or center
   * @param {string} options.captionFont - Font family
   * @param {string} options.captionColor - Hex color
   * @param {boolean} options.captionUppercase - Uppercase captions
   * @param {string} options.voiceId - Custom voice ID
   * @param {boolean} options.isMaleVoice - Use male voice
   * @param {string} options.musicId - Background music ID
   * @param {string} options.musicUrl - Custom music URL
   * @param {number} options.musicVolume - Volume 0-100
   * @param {string} options.watermarkUrl - Watermark image URL
   * @param {string} options.siteUrl - Call-to-action URL
   * @param {string} options.siteName - Call-to-action text
   * @param {string} options.webhookUrl - Callback URL
   * @param {boolean} options.isAutomatic - Auto-process (default: true)
   * @param {string} options.videoAnimationMode - full_video or hook_only
   * @returns {Promise<{video_id: string}>}
   */
  async createVideo(options) {
    const {
      name,
      description,
      format = 'size_16_9',
      lang = 'en',
      category = 'article',
      scriptStyle,
      imageStyle,
      imageUrls,
      captionStyle,
      captionPosition,
      captionFont,
      captionColor,
      captionUppercase,
      voiceId,
      isMaleVoice,
      musicId,
      musicUrl,
      musicVolume,
      watermarkUrl,
      siteUrl,
      siteName,
      webhookUrl,
      isAutomatic = true,
      videoAnimationMode
    } = options;

    // Build params object
    const params = {
      name,
      description,
      format,
      lang,
      category,
      is_automatic: isAutomatic
    };

    // Add optional params (convert camelCase to snake_case)
    const optionalMappings = {
      scriptStyle: 'script_style',
      imageStyle: 'image_style',
      imageUrls: 'image_urls',
      captionStyle: 'caption_style',
      captionPosition: 'caption_position',
      captionFont: 'caption_font',
      captionColor: 'caption_color',
      captionUppercase: 'caption_uppercase',
      voiceId: 'voice_id',
      isMaleVoice: 'is_male_voice',
      musicId: 'music_id',
      musicUrl: 'music_url',
      musicVolume: 'music_volume',
      watermarkUrl: 'watermark_url',
      siteUrl: 'site_url',
      siteName: 'site_name',
      webhookUrl: 'webhook_url',
      videoAnimationMode: 'video_animation_mode'
    };

    for (const [camel, snake] of Object.entries(optionalMappings)) {
      if (options[camel] !== undefined) {
        params[snake] = options[camel];
      }
    }

    const response = await this._request('POST', '/api/rest/video', {
      fliz_video_create_input: params
    });

    return response.fliz_video_create;
  }

  /**
   * Get video by ID
   * @param {string} videoId - Video UUID
   * @returns {Promise<object|null>}
   */
  async getVideo(videoId) {
    const response = await this._request('GET', `/api/rest/videos/${videoId}`);
    return response.fliz_video_by_pk;
  }

  /**
   * Get simplified video status
   * @param {string} videoId - Video UUID
   * @returns {Promise<object>}
   */
  async getVideoStatus(videoId) {
    const video = await this.getVideo(videoId);
    
    if (!video) {
      throw new FlizAPIError(`Video not found: ${videoId}`);
    }

    const step = video.step || 'unknown';

    return {
      step,
      url: video.url,
      error: video.error,
      isComplete: FlizClient.COMPLETE_STATES.has(step),
      isError: FlizClient.ERROR_STATES.has(step),
      isBlocked: FlizClient.BLOCKED_STATES.has(step),
      video
    };
  }

  /**
   * List videos with pagination
   * @param {number} limit - Number of results
   * @param {number} offset - Pagination offset
   * @returns {Promise<object[]>}
   */
  async listVideos(limit = 20, offset = 0) {
    const response = await this._request('GET', '/api/rest/videos', null, {
      limit,
      offset
    });
    return response.fliz_video || [];
  }

  /**
   * Wait for video completion
   * @param {string} videoId - Video UUID
   * @param {object} options - Polling options
   * @param {number} options.pollInterval - Seconds between polls (default: 15)
   * @param {number} options.timeout - Maximum wait time in seconds (default: 600)
   * @param {function} options.onProgress - Callback called on each poll
   * @returns {Promise<object>} - Final video object
   */
  async waitForVideo(videoId, options = {}) {
    const {
      pollInterval = 15,
      timeout = 600,
      onProgress = null
    } = options;

    const startTime = Date.now();

    while (true) {
      const elapsed = (Date.now() - startTime) / 1000;

      if (elapsed > timeout) {
        throw new FlizAPIError(`Timeout after ${Math.floor(elapsed)}s`, null, { videoId });
      }

      const status = await this.getVideoStatus(videoId);

      if (onProgress) {
        onProgress(status);
      }

      if (status.isComplete) {
        return status.video;
      }

      if (status.isError) {
        throw new FlizAPIError(`Video failed: ${status.step}`, null, status.video);
      }

      if (status.isBlocked) {
        throw new FlizAPIError(`Video blocked: ${status.step}`, null, status.video);
      }

      await this._sleep(pollInterval * 1000);
    }
  }

  /**
   * Translate video to new language
   * @param {string} videoId - Source video UUID
   * @param {string} newLang - Target language ISO code
   * @param {object} options - Additional options
   * @returns {Promise<{new_video_id: string}>}
   */
  async translateVideo(videoId, newLang, options = {}) {
    const params = { new_lang: newLang };
    
    if (options.isAutomatic !== undefined) {
      params.is_automatic = options.isAutomatic;
    }
    if (options.webhookUrl) {
      params.webhook_url = options.webhookUrl;
    }

    const response = await this._request(
      'POST',
      `/api/rest/videos/${videoId}/translate`,
      null,
      params
    );
    return response.fliz_video_translate;
  }

  /**
   * Duplicate video
   * @param {string} videoId - Source video UUID
   * @returns {Promise<{new_video_id: string}>}
   */
  async duplicateVideo(videoId) {
    const response = await this._request(
      'POST',
      `/api/rest/videos/${videoId}/duplicate`
    );
    return response.fliz_video_duplicate;
  }

  // ========== Resources ==========

  /**
   * Get available voices
   * @returns {Promise<object[]>}
   */
  async getVoices() {
    const response = await this._request('GET', '/api/rest/voices');
    return response.fliz_list_voices?.voices || [];
  }

  /**
   * Get available music tracks
   * @returns {Promise<object[]>}
   */
  async getMusics() {
    const response = await this._request('GET', '/api/rest/musics');
    return response.fliz_list_musics?.musics || [];
  }

  // ========== Utilities ==========

  _sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }
}

module.exports = FlizClient;
module.exports.FlizAPIError = FlizAPIError;


// ========== Example Usage ==========

if (require.main === module) {
  (async () => {
    const API_KEY = process.env.FLIZ_API_KEY || 'your-api-key-here';

    const client = new FlizClient(API_KEY);

    try {
      // Test connection
      await client.testConnection();
      console.log('✅ Connection successful!');

      // List voices
      const voices = await client.getVoices();
      console.log(`\n🎙️ Found ${voices.length} voices`);

      // Create video
      console.log('\n📹 Creating video...');
      const result = await client.createVideo({
        name: 'Test Video',
        description: 'This is a test video created via the Fliz API.',
        format: 'size_16_9',
        lang: 'en',
        imageStyle: 'digital_art'
      });
      console.log(`   Video ID: ${result.video_id}`);

      // Wait for completion
      console.log('\n⏳ Waiting for video...');
      const video = await client.waitForVideo(result.video_id, {
        pollInterval: 10,
        onProgress: (status) => console.log(`   Status: ${status.step}`)
      });
      console.log(`\n✅ Video ready: ${video.url}`);

    } catch (error) {
      console.error(`\n❌ Error: ${error.message}`);
      process.exit(1);
    }
  })();
}
```

### assets/examples/python_client.py

```python
"""
Fliz API Python Client

A complete Python wrapper for the Fliz REST API.
Supports video creation, status monitoring, translation, and resource listing.

Installation:
    pip install requests

Usage:
    from python_client import FlizClient
    
    client = FlizClient("YOUR_API_KEY")
    
    # Create video
    result = client.create_video(
        name="My Video",
        description="Full article content here...",
        format="size_16_9",
        lang="en"
    )
    
    # Wait for completion
    video = client.wait_for_video(result["video_id"])
    print(f"Video URL: {video['url']}")
"""

import time
from typing import Optional, Dict, List, Any
import requests


class FlizAPIError(Exception):
    """Custom exception for Fliz API errors."""
    
    def __init__(self, message: str, status_code: int = None, response: dict = None):
        self.message = message
        self.status_code = status_code
        self.response = response
        super().__init__(self.message)


class FlizClient:
    """
    Fliz API Client
    
    Attributes:
        api_key: Your Fliz API key from https://app.fliz.ai/api-keys
        base_url: API base URL (default: https://app.fliz.ai)
        timeout: Request timeout in seconds (default: 60)
    """
    
    BASE_URL = "https://app.fliz.ai"
    
    # Terminal states for video processing
    COMPLETE_STATES = {"complete"}
    ERROR_STATES = {"failed", "failed_unrecoverable", "failed_go_back_to_user_action"}
    BLOCKED_STATES = {"user_action", "block"}
    
    def __init__(self, api_key: str, base_url: str = None, timeout: int = 60):
        """
        Initialize Fliz client.
        
        Args:
            api_key: Your Fliz API key
            base_url: Optional custom base URL
            timeout: Request timeout in seconds
        """
        self.api_key = api_key
        self.base_url = base_url or self.BASE_URL
        self.timeout = timeout
        self._session = requests.Session()
        self._session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })
    
    def _request(self, method: str, endpoint: str, 
                 params: dict = None, json_data: dict = None) -> dict:
        """Make API request with error handling."""
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = self._session.request(
                method=method,
                url=url,
                params=params,
                json=json_data,
                timeout=self.timeout
            )
            
            if response.status_code == 401:
                raise FlizAPIError(
                    "Invalid or expired API key",
                    status_code=401
                )
            
            if response.status_code == 429:
                raise FlizAPIError(
                    "Rate limit exceeded. Please retry later.",
                    status_code=429
                )
            
            if response.status_code >= 400:
                raise FlizAPIError(
                    f"API error: {response.text}",
                    status_code=response.status_code,
                    response=response.json() if response.text else None
                )
            
            return response.json()
            
        except requests.exceptions.Timeout:
            raise FlizAPIError("Request timed out")
        except requests.exceptions.RequestException as e:
            raise FlizAPIError(f"Connection error: {str(e)}")
    
    def test_connection(self) -> bool:
        """
        Test API connection by fetching voices.
        
        Returns:
            True if connection successful
            
        Raises:
            FlizAPIError: If connection fails
        """
        self.get_voices()
        return True
    
    # ========== Video Operations ==========
    
    def create_video(
        self,
        name: str,
        description: str,
        format: str = "size_16_9",
        lang: str = "en",
        category: str = "article",
        script_style: str = None,
        image_style: str = None,
        image_urls: List[str] = None,
        caption_style: str = None,
        caption_position: str = None,
        caption_font: str = None,
        caption_color: str = None,
        caption_uppercase: bool = None,
        voice_id: str = None,
        is_male_voice: bool = None,
        music_id: str = None,
        music_url: str = None,
        music_volume: int = None,
        watermark_url: str = None,
        site_url: str = None,
        site_name: str = None,
        webhook_url: str = None,
        is_automatic: bool = True,
        video_animation_mode: str = None
    ) -> Dict[str, Any]:
        """
        Create a new video.
        
        Args:
            name: Video title (required)
            description: Full text content to transform (required)
            format: Video format - size_16_9, size_9_16, or square
            lang: Language ISO code (en, fr, es, etc.)
            category: article, product, or ad
            script_style: Narrative style enum
            image_style: Visual style enum
            image_urls: List of image URLs (required for product/ad)
            caption_style: Subtitle style
            caption_position: bottom or center
            caption_font: Font family
            caption_color: Hex color (#FFFFFF)
            caption_uppercase: Uppercase captions
            voice_id: Custom voice ID
            is_male_voice: Use male voice
            music_id: Background music ID
            music_url: Custom music URL
            music_volume: Volume 0-100
            watermark_url: Watermark image URL
            site_url: Call-to-action URL
            site_name: Call-to-action text
            webhook_url: Callback URL for completion
            is_automatic: Auto-process to completion
            video_animation_mode: full_video or hook_only
            
        Returns:
            dict with video_id
            
        Example:
            result = client.create_video(
                name="My Article",
                description="Full article text...",
                format="size_9_16",
                lang="fr",
                image_style="digital_art"
            )
        """
        # Build params dict, excluding None values
        params = {
            "name": name,
            "description": description,
            "format": format,
            "lang": lang,
            "category": category,
            "is_automatic": is_automatic
        }
        
        # Add optional params
        optional = {
            "script_style": script_style,
            "image_style": image_style,
            "image_urls": image_urls,
            "caption_style": caption_style,
            "caption_position": caption_position,
            "caption_font": caption_font,
            "caption_color": caption_color,
            "caption_uppercase": caption_uppercase,
            "voice_id": voice_id,
            "is_male_voice": is_male_voice,
            "music_id": music_id,
            "music_url": music_url,
            "music_volume": music_volume,
            "watermark_url": watermark_url,
            "site_url": site_url,
            "site_name": site_name,
            "webhook_url": webhook_url,
            "video_animation_mode": video_animation_mode
        }
        
        for key, value in optional.items():
            if value is not None:
                params[key] = value
        
        body = {"fliz_video_create_input": params}
        response = self._request("POST", "/api/rest/video", json_data=body)
        
        return response.get("fliz_video_create", {})
    
    def get_video(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        Get video details by ID.
        
        Args:
            video_id: Video UUID
            
        Returns:
            Video object or None if not found
        """
        response = self._request("GET", f"/api/rest/videos/{video_id}")
        return response.get("fliz_video_by_pk")
    
    def get_video_status(self, video_id: str) -> Dict[str, Any]:
        """
        Get simplified video status.
        
        Args:
            video_id: Video UUID
            
        Returns:
            dict with step, url, error, is_complete, is_error, is_blocked
        """
        video = self.get_video(video_id)
        
        if not video:
            raise FlizAPIError(f"Video not found: {video_id}")
        
        step = video.get("step", "unknown")
        
        return {
            "step": step,
            "url": video.get("url"),
            "error": video.get("error"),
            "is_complete": step in self.COMPLETE_STATES,
            "is_error": step in self.ERROR_STATES,
            "is_blocked": step in self.BLOCKED_STATES,
            "video": video
        }
    
    def list_videos(self, limit: int = 20, offset: int = 0) -> List[Dict[str, Any]]:
        """
        List videos with pagination.
        
        Args:
            limit: Number of results
            offset: Pagination offset
            
        Returns:
            List of video objects
        """
        response = self._request(
            "GET", "/api/rest/videos",
            params={"limit": limit, "offset": offset}
        )
        return response.get("fliz_video", [])
    
    def wait_for_video(
        self,
        video_id: str,
        poll_interval: int = 15,
        timeout: int = 600,
        callback: callable = None
    ) -> Dict[str, Any]:
        """
        Poll video status until completion or failure.
        
        Args:
            video_id: Video UUID
            poll_interval: Seconds between polls
            timeout: Maximum wait time
            callback: Optional function called on each poll with status dict
            
        Returns:
            Final video object
            
        Raises:
            FlizAPIError: If video fails or times out
        """
        start_time = time.time()
        
        while True:
            elapsed = time.time() - start_time
            
            if elapsed > timeout:
                raise FlizAPIError(
                    f"Timeout after {int(elapsed)}s waiting for video",
                    response={"video_id": video_id}
                )
            
            status = self.get_video_status(video_id)
            
            if callback:
                callback(status)
            
            if status["is_complete"]:
                return status["video"]
            
            if status["is_error"]:
                raise FlizAPIError(
                    f"Video failed: {status['step']}",
                    response=status["video"]
                )
            
            if status["is_blocked"]:
                raise FlizAPIError(
                    f"Video blocked: {status['step']} - manual intervention required",
                    response=status["video"]
                )
            
            time.sleep(poll_interval)
    
    def translate_video(
        self,
        video_id: str,
        new_lang: str,
        is_automatic: bool = True,
        webhook_url: str = None
    ) -> Dict[str, Any]:
        """
        Translate existing video to new language.
        
        Args:
            video_id: Source video UUID
            new_lang: Target language ISO code
            is_automatic: Auto-process
            webhook_url: Callback URL
            
        Returns:
            dict with new_video_id and cost
        """
        params = {"new_lang": new_lang}
        if is_automatic is not None:
            params["is_automatic"] = is_automatic
        if webhook_url:
            params["webhook_url"] = webhook_url
        
        response = self._request(
            "POST",
            f"/api/rest/videos/{video_id}/translate",
            params=params
        )
        return response.get("fliz_video_translate", {})
    
    def duplicate_video(self, video_id: str) -> Dict[str, Any]:
        """
        Duplicate existing video.
        
        Args:
            video_id: Source video UUID
            
        Returns:
            dict with new_video_id
        """
        response = self._request(
            "POST",
            f"/api/rest/videos/{video_id}/duplicate"
        )
        return response.get("fliz_video_duplicate", {})
    
    # ========== Resources ==========
    
    def get_voices(self) -> List[Dict[str, Any]]:
        """
        Get available text-to-speech voices.
        
        Returns:
            List of voice objects with id, name, gender, samples
        """
        response = self._request("GET", "/api/rest/voices")
        return response.get("fliz_list_voices", {}).get("voices", [])
    
    def get_musics(self) -> List[Dict[str, Any]]:
        """
        Get available background music tracks.
        
        Returns:
            List of music objects with id, name, theme, url
        """
        response = self._request("GET", "/api/rest/musics")
        return response.get("fliz_list_musics", {}).get("musics", [])


# ========== Example Usage ==========

if __name__ == "__main__":
    import os
    
    API_KEY = os.environ.get("FLIZ_API_KEY", "your-api-key-here")
    
    # Initialize client
    client = FlizClient(API_KEY)
    
    # Test connection
    try:
        client.test_connection()
        print("✅ Connection successful!")
    except FlizAPIError as e:
        print(f"❌ Connection failed: {e}")
        exit(1)
    
    # List available voices
    voices = client.get_voices()
    print(f"\n🎙️ Found {len(voices)} voices")
    
    # Create a video
    print("\n📹 Creating video...")
    result = client.create_video(
        name="Test Video",
        description="This is a test video created via the Fliz API.",
        format="size_16_9",
        lang="en",
        image_style="digital_art"
    )
    print(f"   Video ID: {result['video_id']}")
    
    # Wait for completion with progress callback
    def on_progress(status):
        print(f"   Status: {status['step']}")
    
    print("\n⏳ Waiting for video...")
    try:
        video = client.wait_for_video(
            result["video_id"],
            poll_interval=10,
            callback=on_progress
        )
        print(f"\n✅ Video ready: {video['url']}")
    except FlizAPIError as e:
        print(f"\n❌ Error: {e}")
```

### assets/examples/webhook_handler.py

```python
"""
Fliz Webhook Handler

A Flask server that receives webhook notifications from Fliz
when videos are completed or fail.

Installation:
    pip install flask

Usage:
    python webhook_handler.py
    
    # Or with custom port
    FLASK_PORT=8080 python webhook_handler.py

Configure your webhook URL in Fliz video creation:
    webhook_url: "https://your-domain.com/webhook/fliz"

Webhook Payload Examples:

Success:
{
    "event": "video.complete",
    "video_id": "uuid",
    "step": "complete",
    "url": "https://cdn.fliz.ai/videos/xxx.mp4",
    "title": "Video Title",
    "format": "size_16_9",
    "lang": "en"
}

Error:
{
    "event": "video.failed",
    "video_id": "uuid",
    "step": "failed",
    "error": {
        "code": "error_code",
        "message": "Error description"
    }
}
"""

import os
import json
import logging
from datetime import datetime
from flask import Flask, request, jsonify

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Store received webhooks (in-memory, use database in production)
webhook_history = []


@app.route('/webhook/fliz', methods=['POST'])
def handle_fliz_webhook():
    """
    Handle incoming Fliz webhook notifications.
    
    Fliz sends POST requests when:
    - Video generation completes successfully
    - Video generation fails
    """
    try:
        # Parse JSON payload
        payload = request.get_json()
        
        if not payload:
            logger.warning("Received empty webhook payload")
            return jsonify({"error": "Empty payload"}), 400
        
        # Extract key fields
        event = payload.get('event', 'unknown')
        video_id = payload.get('video_id')
        step = payload.get('step')
        
        # Log the webhook
        logger.info(f"Webhook received: {event} - Video: {video_id} - Step: {step}")
        
        # Store in history
        webhook_record = {
            "received_at": datetime.utcnow().isoformat(),
            "payload": payload
        }
        webhook_history.append(webhook_record)
        
        # Limit history size
        if len(webhook_history) > 100:
            webhook_history.pop(0)
        
        # Handle different events
        if step == 'complete':
            handle_video_complete(payload)
        elif 'failed' in step:
            handle_video_failed(payload)
        else:
            logger.info(f"Received status update: {step}")
        
        # Return success
        return jsonify({
            "status": "received",
            "video_id": video_id,
            "event": event
        }), 200
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON in webhook payload")
        return jsonify({"error": "Invalid JSON"}), 400
    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        return jsonify({"error": str(e)}), 500


def handle_video_complete(payload):
    """
    Process completed video webhook.
    
    Args:
        payload: Webhook payload with video details
    """
    video_id = payload.get('video_id')
    video_url = payload.get('url')
    title = payload.get('title', 'Untitled')
    
    logger.info(f"✅ Video complete: {title}")
    logger.info(f"   ID: {video_id}")
    logger.info(f"   URL: {video_url}")
    
    # TODO: Add your custom logic here
    # Examples:
    # - Send notification email
    # - Update database record
    # - Trigger downstream workflow
    # - Post to social media
    # - Update CMS with video URL
    
    # Example: Save to file
    save_video_record(payload)


def handle_video_failed(payload):
    """
    Process failed video webhook.
    
    Args:
        payload: Webhook payload with error details
    """
    video_id = payload.get('video_id')
    step = payload.get('step')
    error = payload.get('error', {})
    
    error_code = error.get('code', 'unknown')
    error_message = error.get('message', 'No details')
    
    logger.error(f"❌ Video failed: {video_id}")
    logger.error(f"   Step: {step}")
    logger.error(f"   Error: {error_code} - {error_message}")
    
    # TODO: Add your custom error handling
    # Examples:
    # - Send alert to admin
    # - Log to error tracking service
    # - Retry video creation
    # - Update status in database


def save_video_record(payload):
    """Save video record to file (example implementation)."""
    filename = f"videos_{datetime.utcnow().strftime('%Y%m%d')}.jsonl"
    
    with open(filename, 'a') as f:
        record = {
            "timestamp": datetime.utcnow().isoformat(),
            **payload
        }
        f.write(json.dumps(record) + '\n')
    
    logger.info(f"Saved to {filename}")


@app.route('/webhook/fliz/history', methods=['GET'])
def get_webhook_history():
    """Get recent webhook history (for debugging)."""
    return jsonify({
        "count": len(webhook_history),
        "webhooks": webhook_history[-20:]  # Last 20
    })


@app.route('/webhook/fliz/test', methods=['POST'])
def test_webhook():
    """Test endpoint to simulate a webhook."""
    test_payload = {
        "event": "video.complete",
        "video_id": "test-" + datetime.utcnow().strftime('%Y%m%d%H%M%S'),
        "step": "complete",
        "url": "https://example.com/test-video.mp4",
        "title": "Test Video",
        "format": "size_16_9",
        "lang": "en"
    }
    
    # Process like a real webhook
    webhook_history.append({
        "received_at": datetime.utcnow().isoformat(),
        "payload": test_payload,
        "test": True
    })
    
    return jsonify({
        "status": "test_received",
        "payload": test_payload
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    })


# ============================================================
# Alternative: Express.js Webhook Handler (Node.js)
# ============================================================
"""
const express = require('express');
const app = express();
app.use(express.json());

app.post('/webhook/fliz', (req, res) => {
    const { event, video_id, step, url, error } = req.body;
    
    console.log(`Webhook: ${event} - Video: ${video_id} - Step: ${step}`);
    
    if (step === 'complete') {
        console.log(`✅ Video ready: ${url}`);
        // Handle completion
    } else if (step.includes('failed')) {
        console.log(`❌ Video failed: ${error?.message}`);
        // Handle failure
    }
    
    res.json({ status: 'received', video_id });
});

app.listen(3000, () => console.log('Webhook server on port 3000'));
"""


# ============================================================
# Alternative: Serverless (AWS Lambda)
# ============================================================
"""
import json

def lambda_handler(event, context):
    body = json.loads(event['body'])
    
    video_id = body.get('video_id')
    step = body.get('step')
    
    if step == 'complete':
        # Handle completion
        print(f"Video complete: {body.get('url')}")
    elif 'failed' in step:
        # Handle failure
        print(f"Video failed: {body.get('error')}")
    
    return {
        'statusCode': 200,
        'body': json.dumps({'status': 'received', 'video_id': video_id})
    }
"""


if __name__ == '__main__':
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    
    print(f"""
╔════════════════════════════════════════════════════════════╗
║             Fliz Webhook Handler                           ║
╠════════════════════════════════════════════════════════════╣
║  Webhook URL:  http://localhost:{port}/webhook/fliz          ║
║  History:      http://localhost:{port}/webhook/fliz/history  ║
║  Test:         POST http://localhost:{port}/webhook/fliz/test║
║  Health:       http://localhost:{port}/health                ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
```

### scripts/create_video.py

```python
#!/usr/bin/env python3
"""
Create a Fliz video from text content.

Usage:
    python create_video.py --api-key KEY --name "Title" --description "Content..."
    python create_video.py --api-key KEY --file content.txt --name "Title"
    python create_video.py --api-key KEY --name "Title" --description "Content" --format size_9_16 --lang fr
"""

import argparse
import json
import os
import sys
import requests

BASE_URL = "https://app.fliz.ai"
TIMEOUT = 60


def create_video(api_key: str, params: dict) -> dict:
    """Create a new video via Fliz API."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Build request body
    body = {
        "fliz_video_create_input": params
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/rest/video",
            headers=headers,
            json=body,
            timeout=TIMEOUT
        )
        
        if response.status_code == 200:
            data = response.json()
            result = data.get("fliz_video_create", {})
            return {
                "success": True,
                "video_id": result.get("video_id")
            }
        else:
            return {
                "success": False,
                "status_code": response.status_code,
                "error": response.text
            }
            
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": str(e)
        }


def main():
    parser = argparse.ArgumentParser(description="Create Fliz video from text")
    parser.add_argument("--api-key", "-k", help="Fliz API key (or FLIZ_API_KEY env)")
    parser.add_argument("--name", "-n", required=True, help="Video title")
    parser.add_argument("--description", "-d", help="Video content text")
    parser.add_argument("--file", "-f", help="Read content from file")
    parser.add_argument("--format", default="size_16_9", 
                       choices=["size_16_9", "size_9_16", "square"],
                       help="Video format (default: size_16_9)")
    parser.add_argument("--lang", "-l", default="en", help="Language code (default: en)")
    parser.add_argument("--category", default="article",
                       choices=["article", "product", "ad"],
                       help="Video category (default: article)")
    parser.add_argument("--script-style", help="Script style enum")
    parser.add_argument("--image-style", help="Image style enum")
    parser.add_argument("--webhook-url", help="Webhook callback URL")
    parser.add_argument("--output", "-o", help="Save response to JSON file")
    
    args = parser.parse_args()
    
    api_key = args.api_key or os.environ.get("FLIZ_API_KEY")
    if not api_key:
        print("Error: API key required. Use --api-key or set FLIZ_API_KEY")
        sys.exit(1)
    
    # Get description from file or argument
    description = args.description
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                description = f.read()
        except IOError as e:
            print(f"Error reading file: {e}")
            sys.exit(1)
    
    if not description:
        print("Error: Description required. Use --description or --file")
        sys.exit(1)
    
    # Build parameters
    params = {
        "name": args.name,
        "description": description,
        "format": args.format,
        "lang": args.lang,
        "category": args.category,
        "is_automatic": True
    }
    
    # Add optional parameters
    if args.script_style:
        params["script_style"] = args.script_style
    if args.image_style:
        params["image_style"] = args.image_style
    if args.webhook_url:
        params["webhook_url"] = args.webhook_url
    
    print(f"Creating video: {args.name}")
    print(f"Format: {args.format}, Language: {args.lang}")
    print(f"Content length: {len(description)} characters")
    print()
    
    result = create_video(api_key, params)
    
    if result["success"]:
        print("✅ Video created successfully!")
        print(f"   Video ID: {result['video_id']}")
        print()
        print(f"Check status: GET /api/rest/videos/{result['video_id']}")
        
        if args.output:
            with open(args.output, "w") as f:
                json.dump(result, f, indent=2)
            print(f"Response saved to: {args.output}")
    else:
        print("❌ Failed to create video")
        print(f"   Error: {result.get('error', 'Unknown error')}")
        if "status_code" in result:
            print(f"   Status: {result['status_code']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/list_resources.py

```python
#!/usr/bin/env python3
"""
List available Fliz resources (voices and music tracks).

Usage:
    python list_resources.py --api-key KEY --voices
    python list_resources.py --api-key KEY --musics
    python list_resources.py --api-key KEY --all
    python list_resources.py --api-key KEY --voices --json
"""

import argparse
import json
import os
import sys
import requests

BASE_URL = "https://app.fliz.ai"
TIMEOUT = 30


def get_voices(api_key: str) -> dict:
    """Fetch available voices."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/api/rest/voices",
            headers=headers,
            timeout=TIMEOUT
        )
        
        if response.status_code == 200:
            data = response.json()
            voices = data.get("fliz_list_voices", {}).get("voices", [])
            return {"success": True, "voices": voices}
        else:
            return {
                "success": False,
                "status_code": response.status_code,
                "error": response.text
            }
            
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": str(e)}


def get_musics(api_key: str) -> dict:
    """Fetch available music tracks."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/api/rest/musics",
            headers=headers,
            timeout=TIMEOUT
        )
        
        if response.status_code == 200:
            data = response.json()
            musics = data.get("fliz_list_musics", {}).get("musics", [])
            return {"success": True, "musics": musics}
        else:
            return {
                "success": False,
                "status_code": response.status_code,
                "error": response.text
            }
            
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": str(e)}


def print_voices(voices: list, as_json: bool = False):
    """Display voices list."""
    if as_json:
        print(json.dumps(voices, indent=2))
        return
    
    print(f"\n🎙️ Available Voices ({len(voices)} total)")
    print("=" * 60)
    
    # Group by gender
    by_gender = {}
    for voice in voices:
        gender = voice.get("gender", "unknown")
        if gender not in by_gender:
            by_gender[gender] = []
        by_gender[gender].append(voice)
    
    for gender, items in sorted(by_gender.items()):
        print(f"\n{gender.upper()} ({len(items)})")
        print("-" * 40)
        for voice in items:
            vid = voice.get("id", "N/A")
            name = voice.get("name", "Unknown")
            print(f"  {vid:<30} {name}")


def print_musics(musics: list, as_json: bool = False):
    """Display music tracks list."""
    if as_json:
        print(json.dumps(musics, indent=2))
        return
    
    print(f"\n🎵 Available Music Tracks ({len(musics)} total)")
    print("=" * 60)
    
    # Group by theme
    by_theme = {}
    for music in musics:
        theme = music.get("theme", "unknown")
        if theme not in by_theme:
            by_theme[theme] = []
        by_theme[theme].append(music)
    
    for theme, items in sorted(by_theme.items()):
        print(f"\n{theme.upper()} ({len(items)})")
        print("-" * 40)
        for music in items:
            mid = music.get("id", "N/A")
            name = music.get("name", "Unknown")
            print(f"  {mid:<30} {name}")


def main():
    parser = argparse.ArgumentParser(description="List Fliz resources")
    parser.add_argument("--api-key", "-k", help="Fliz API key (or FLIZ_API_KEY env)")
    parser.add_argument("--voices", "-v", action="store_true", help="List voices")
    parser.add_argument("--musics", "-m", action="store_true", help="List music tracks")
    parser.add_argument("--all", "-a", action="store_true", help="List all resources")
    parser.add_argument("--json", "-j", action="store_true", help="Output as JSON")
    parser.add_argument("--output", "-o", help="Save to file")
    
    args = parser.parse_args()
    
    api_key = args.api_key or os.environ.get("FLIZ_API_KEY")
    if not api_key:
        print("Error: API key required. Use --api-key or set FLIZ_API_KEY")
        sys.exit(1)
    
    if not (args.voices or args.musics or args.all):
        print("Error: Specify --voices, --musics, or --all")
        sys.exit(1)
    
    output_data = {}
    
    if args.voices or args.all:
        result = get_voices(api_key)
        if result["success"]:
            output_data["voices"] = result["voices"]
            if not args.json:
                print_voices(result["voices"], args.json)
        else:
            print(f"❌ Failed to fetch voices: {result.get('error')}")
            sys.exit(1)
    
    if args.musics or args.all:
        result = get_musics(api_key)
        if result["success"]:
            output_data["musics"] = result["musics"]
            if not args.json:
                print_musics(result["musics"], args.json)
        else:
            print(f"❌ Failed to fetch musics: {result.get('error')}")
            sys.exit(1)
    
    if args.json:
        print(json.dumps(output_data, indent=2))
    
    if args.output:
        with open(args.output, "w") as f:
            json.dump(output_data, f, indent=2)
        print(f"\nSaved to: {args.output}")


if __name__ == "__main__":
    main()
```

### scripts/poll_status.py

```python
#!/usr/bin/env python3
"""
Poll Fliz video status until completion or failure.

Usage:
    python poll_status.py --api-key KEY --video-id UUID
    python poll_status.py --api-key KEY --video-id UUID --interval 20 --timeout 600
"""

import argparse
import os
import sys
import time
import requests

BASE_URL = "https://app.fliz.ai"
TIMEOUT = 30

# Terminal states
COMPLETE_STATES = {"complete"}
ERROR_STATES = {"failed", "failed_unrecoverable", "failed_go_back_to_user_action"}
BLOCKED_STATES = {"user_action", "block"}

# Processing steps in order
PROCESSING_STEPS = [
    "pending", "scrapping", "meta", "script", "image_prompt", "image_script",
    "image_generation", "image_analysis", "image_to_video", "speech",
    "transcribe", "fix_transcribe", "translation", "video",
    "video_rendering", "video_rendering_queue"
]


def get_video_status(api_key: str, video_id: str) -> dict:
    """Fetch video status from API."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/api/rest/videos/{video_id}",
            headers=headers,
            timeout=TIMEOUT
        )
        
        if response.status_code == 200:
            data = response.json()
            video = data.get("fliz_video_by_pk")
            if video:
                return {
                    "success": True,
                    "video": video
                }
            return {
                "success": False,
                "error": "Video not found"
            }
        else:
            return {
                "success": False,
                "status_code": response.status_code,
                "error": response.text
            }
            
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": str(e)
        }


def get_step_progress(step: str) -> str:
    """Get progress indicator for step."""
    if step in COMPLETE_STATES:
        return "✅"
    if step in ERROR_STATES:
        return "❌"
    if step in BLOCKED_STATES:
        return "⚠️"
    
    try:
        idx = PROCESSING_STEPS.index(step)
        total = len(PROCESSING_STEPS)
        pct = int((idx + 1) / total * 100)
        return f"⏳ {pct}%"
    except ValueError:
        return "🔄"


def poll_until_complete(api_key: str, video_id: str, 
                        interval: int = 15, timeout: int = 600) -> dict:
    """Poll video status until terminal state reached."""
    start_time = time.time()
    last_step = None
    
    print(f"Polling video: {video_id}")
    print(f"Interval: {interval}s, Timeout: {timeout}s")
    print("-" * 50)
    
    while True:
        elapsed = time.time() - start_time
        
        if elapsed > timeout:
            print(f"\n⏱️ Timeout reached after {int(elapsed)}s")
            return {
                "success": False,
                "error": "Timeout",
                "elapsed": elapsed
            }
        
        result = get_video_status(api_key, video_id)
        
        if not result["success"]:
            print(f"\n❌ Error: {result.get('error')}")
            return result
        
        video = result["video"]
        step = video.get("step", "unknown")
        
        # Print progress
        progress = get_step_progress(step)
        if step != last_step:
            print(f"{progress} Step: {step}")
            last_step = step
        
        # Check terminal states
        if step in COMPLETE_STATES:
            url = video.get("url")
            print(f"\n✅ Video complete!")
            print(f"   URL: {url}")
            return {
                "success": True,
                "video": video,
                "url": url,
                "elapsed": elapsed
            }
        
        if step in ERROR_STATES:
            error = video.get("error", {})
            print(f"\n❌ Video failed: {step}")
            print(f"   Error: {error}")
            return {
                "success": False,
                "video": video,
                "error": error,
                "elapsed": elapsed
            }
        
        if step in BLOCKED_STATES:
            print(f"\n⚠️ Video blocked: {step}")
            print("   Manual intervention required in Fliz dashboard")
            return {
                "success": False,
                "video": video,
                "blocked": True,
                "elapsed": elapsed
            }
        
        # Wait before next poll
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Poll Fliz video status")
    parser.add_argument("--api-key", "-k", help="Fliz API key (or FLIZ_API_KEY env)")
    parser.add_argument("--video-id", "-v", required=True, help="Video UUID")
    parser.add_argument("--interval", "-i", type=int, default=15,
                       help="Polling interval in seconds (default: 15)")
    parser.add_argument("--timeout", "-t", type=int, default=600,
                       help="Maximum wait time in seconds (default: 600)")
    parser.add_argument("--once", action="store_true",
                       help="Check status once without polling")
    
    args = parser.parse_args()
    
    api_key = args.api_key or os.environ.get("FLIZ_API_KEY")
    if not api_key:
        print("Error: API key required. Use --api-key or set FLIZ_API_KEY")
        sys.exit(1)
    
    if args.once:
        result = get_video_status(api_key, args.video_id)
        if result["success"]:
            video = result["video"]
            step = video.get("step")
            progress = get_step_progress(step)
            print(f"{progress} Status: {step}")
            if video.get("url"):
                print(f"   URL: {video['url']}")
        else:
            print(f"❌ Error: {result.get('error')}")
            sys.exit(1)
    else:
        result = poll_until_complete(
            api_key, args.video_id,
            interval=args.interval,
            timeout=args.timeout
        )
        
        if not result["success"]:
            sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/test_connection.py

```python
#!/usr/bin/env python3
"""
Test Fliz API connection and validate API key.

Usage:
    python test_connection.py --api-key YOUR_API_KEY
    python test_connection.py  # Uses FLIZ_API_KEY env var
"""

import argparse
import os
import sys
import requests

BASE_URL = "https://app.fliz.ai"
TIMEOUT = 30


def test_connection(api_key: str) -> dict:
    """Test API connection by fetching voices list."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/api/rest/voices",
            headers=headers,
            timeout=TIMEOUT
        )
        
        if response.status_code == 200:
            data = response.json()
            voices = data.get("fliz_list_voices", {}).get("voices", [])
            return {
                "success": True,
                "message": "Connection successful!",
                "voices_count": len(voices),
                "status_code": 200
            }
        elif response.status_code == 401:
            return {
                "success": False,
                "message": "Invalid or expired API key",
                "status_code": 401
            }
        else:
            return {
                "success": False,
                "message": f"Unexpected response: {response.status_code}",
                "status_code": response.status_code,
                "body": response.text[:500]
            }
            
    except requests.exceptions.Timeout:
        return {
            "success": False,
            "message": "Request timed out"
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "message": f"Connection error: {str(e)}"
        }


def main():
    parser = argparse.ArgumentParser(description="Test Fliz API connection")
    parser.add_argument(
        "--api-key", "-k",
        help="Fliz API key (or set FLIZ_API_KEY env var)"
    )
    args = parser.parse_args()
    
    api_key = args.api_key or os.environ.get("FLIZ_API_KEY")
    
    if not api_key:
        print("Error: API key required. Use --api-key or set FLIZ_API_KEY env var")
        print("Get your API key at: https://app.fliz.ai/api-keys")
        sys.exit(1)
    
    print(f"Testing connection to {BASE_URL}...")
    print(f"API key: {api_key[:8]}...{api_key[-4:]}")
    print()
    
    result = test_connection(api_key)
    
    if result["success"]:
        print("✅ " + result["message"])
        print(f"   Found {result['voices_count']} available voices")
    else:
        print("❌ " + result["message"])
        if "body" in result:
            print(f"   Response: {result['body']}")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

