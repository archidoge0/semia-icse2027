---
name: video-production
description: Complete A/B video pipeline — storyboard, Veo 3 batch generation, browser preview with feedback loop, and ffmpeg assembly into final videos. Use when creating multi-scene videos, running A/B tests on hooks/CTAs, previewing clips before stitching, or assembling a final cut from approved clips.
---

# Video Production Skill

Generate cinematic video clips with Veo 3, review them in a browser preview, iterate with feedback, and assemble final A/B test videos — all with minimal token spend.

## Quick Start

```bash
cd ~/.openclaw/workspace/skills/video-production

# 1. Generate all clips from storyboard
.venv/bin/python3 scripts/batch_generate.py --storyboard /path/to/storyboard.json

# 2. Open browser preview
.venv/bin/python3 scripts/generate_preview.py --storyboard /path/to/storyboard.json

# 3. (After feedback) Re-generate only revised scenes
.venv/bin/python3 scripts/apply_feedback.py --storyboard storyboard.json --feedback feedback.json

# 4. Assemble final video
.venv/bin/python3 scripts/ffmpeg_assembler.py --storyboard storyboard.json
```

## A/B Video Architecture

**Target: 15-second videos, 3 clips × 5s each**

```
[HOOK: 5s] → [CORE: 5s] → [CTA/PAYOFF: 5s]
     ↑                           ↑
 swap for A/B               swap for A/B
```

**Economics:**
- 5 Veo prompts → 4 unique A/B videos (2 hooks × 1 core × 2 CTAs)
- 7 prompts → 9 videos | 9 prompts → 16+ videos
- Transitions at 5s and 10s marks — clean for analytics

## Pipeline Overview

```
storyboard.json
      ↓
batch_generate.py     → clips/scene_01.mp4 ... scene_05.mp4
      ↓
generate_preview.py   → preview.html (opens in browser, zero tokens)
      ↓
[review + paste feedback JSON to Muffin]
      ↓
[Muffin suggests revised prompts, updates storyboard.json]
      ↓
apply_feedback.py     → re-generates only 'revise' scenes
      ↓
ffmpeg_assembler.py   → final_AA.mp4, final_BA.mp4, final_AB.mp4, final_BB.mp4
```

**Token cost:** Only when writing storyboard + interpreting feedback. Preview, generation, and assembly are all zero tokens.

## Storyboard Format

```json
{
  "project": "my-video",
  "output_dir": "clips",
  "final_output": "final.mp4",
  "scenes": [
    {
      "id": "scene_01",
      "role": "hook_a",
      "label": "Hook A",
      "order": 1,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "..."
    }
  ],
  "_ab_combinations": {
    "video_1_AA": ["scene_01", "scene_03", "scene_04"],
    "video_2_BA": ["scene_02", "scene_03", "scene_04"],
    "video_3_AB": ["scene_01", "scene_03", "scene_05"],
    "video_4_BB": ["scene_02", "scene_03", "scene_05"]
  }
}
```

See `scripts/storyboard_template.json` for full template.

## Feedback Format

Paste this JSON to Muffin after reviewing preview.html:

```json
{
  "scenes": [
    { "id": "scene_01", "action": "approve", "notes": "" },
    { "id": "scene_02", "action": "revise", "notes": "slower camera, warmer light" }
  ]
}
```

## Veo 3 API — Current Limits (Gemini API, verified 2026-02-23)

| Parameter | Supported |
|---|---|
| `aspect_ratio` | ✅ |
| `number_of_videos` | ✅ |
| `negative_prompt` | ✅ |
| `duration_seconds` | ❌ Broken (throws 400 even with valid values) |
| `fps` | ❌ Vertex AI only |
| `compression_quality` | ❌ Vertex AI only |
| `enhance_prompt` | ❌ Vertex AI only |

**Models:** `veo-3.1-generate-preview` (best) | `veo-3.1-fast-generate-preview` | `veo-3.0-generate-001`

**SDK:** `google-genai` (NOT `google-generativeai`)

## Prompting Techniques

**Motion in every sentence** — Veo produces laggy output from static prompts. Every sentence should describe camera OR subject movement.

**Character continuity** — Veo can't maintain exact characters across clips. Describe physical details explicitly in every scene that includes the same character.
> ✅ "The same client character from the opening — dark jacket, professional bearing, 30s-40s"

**Stitch continuity** — For seamless cuts, open each prompt with the color/light state the previous clip ends on.
> ✅ "Warm amber light, a direct visual continuation from the post-production suite..."

**Single continuous shot** — Each prompt is one continuous clip. Design it as one camera move that reveals multiple elements — not a montage description.

**Content policy** — Environmental/prop-only scenes generate reliably. Stressed people on phones can silently return no video. Keep humans calm or describe the environment instead.

## Quota Management

When you hit the daily limit (429 RESOURCE_EXHAUSTED), use the quota watcher:

```bash
# Sets a cron that retries every 30 min, texts Master when done
chmod +x scripts/quota_watcher.sh

# Add to crontab:
(crontab -l 2>/dev/null | grep -v quota_watcher; \
 echo "*/30 * * * * /path/to/quota_watcher.sh >> /tmp/quota_watcher.log 2>&1") | crontab -
```

See `api-quota-watcher` skill for the generic pattern.

## Scripts

| Script | Purpose |
|---|---|
| `scripts/batch_generate.py` | Generate all scenes from storyboard, skip existing |
| `scripts/generate_preview.py` | Build preview.html with video players + feedback form |
| `scripts/apply_feedback.py` | Re-generate only scenes marked 'revise' |
| `scripts/ffmpeg_assembler.py` | Stitch approved clips → final MP4 (cut or crossfade) |
| `scripts/quota_watcher.sh` | Retry + notify cron for quota recovery |
| `scripts/storyboard_template.json` | Starting storyboard template |

## Environment Setup

```bash
cd ~/.openclaw/workspace/skills/video-production
uv venv .venv
uv pip install google-genai Pillow requests

# API key must be in ~/.zshenv:
export GOOGLE_API_KEY="AIza..."
```

## Assembling A/B Combinations

After all scenes approved, run assembler for each combo:

```bash
# Assemble all 4 A/B videos
for combo in AA BA AB BB; do
  # Edit storyboard or pass scene list directly
  .venv/bin/python3 scripts/ffmpeg_assembler.py \
    --storyboard storyboard.json \
    --output "final_${combo}.mp4"
done
```

Or hardcode in `_ab_combinations` in storyboard.json — assembler reads it automatically.

## Format Adaptation

| Format | Notes |
|---|---|
| 16:9 (master) | Default — all scripts use this |
| 9:16 (vertical) | Change `aspect_ratio` to `"9:16"` in storyboard |
| 1:1 (square) | Change `aspect_ratio` to `"1:1"` |

Generate separate storyboards per format for best results. Don't crop 16:9 to 9:16 in post — re-generate with proper aspect.

## What Veo 3 Does Well

- Atmospheric/mood shots
- Smooth camera movements (push-in, crane, tracking)
- Lighting transitions within a single clip
- Office/studio/urban environments
- Abstract beauty (nature, space, product)

## What Veo 3 Struggles With

- Exact text on screen (add in post via After Effects/Resolve)
- Maintaining character consistency across clips
- Very fast montage within a single generation
- Complex multi-person scenes
- Specific prop/brand details

---

## Character Registry & Learning System

### Clean Slate Default
**Every new campaign starts fresh.** No inherited characters, no assumed cast, no prompt weights from previous runs. If you want continuity from a past campaign, explicitly say so:
> "Use HERO_01 from the MMM campaign"

### Character IDs (Bootstrap Defaults)
If no cast is defined, use these placeholders:
- `HERO_01` — Primary UGC creator
- `FRIEND_01` — Recurring side character
- `HAND_MODEL_01` — Hands-only product handler

First approved output becomes the canonical identity baseline for that campaign.

### Character Bible (Per Campaign)
When characters are defined, maintain a `character_registry.json` in the project folder:
```json
{
  "HERO_01": {
    "identity": {
      "age_range": "28-35",
      "gender": "male",
      "skin_tone": "...",
      "hair": "...",
      "build": "..."
    },
    "wardrobe": {
      "preferred": [],
      "avoid": [],
      "signature": ""
    },
    "camera_rules": {
      "preferred_framing": "medium close-up",
      "avoid": []
    },
    "negative_constraints": [],
    "reference_frames": [],
    "phrase_weights": {}
  }
}
```

### CAST Block Injection
When characters are defined, every prompt must include:
```
CAST:
- HERO: HERO_01 (identity locked; must match reference frames exactly)
Do not alter identity traits across frames or across future assets.
```

### Verification Thresholds
After generation, run vision model consistency check against reference frames:
- **>= 85** → auto-pass
- **75–84** → escalate to Master (Telegram), do not auto-regen
- **<= 74** → auto-fail, apply stabilize patch, retry once → then escalate if still failing

### Learning Loop
After every human review decision, update:
- **Approved** → increase weights for phrases that produced good consistency; add best frames to approved reference set
- **Rejected** → identify drift attributes; downweight or ban phrases causing drift; add negative constraints
- **Borderline** → apply stabilize patch for that engine+character+scene combo

### Generation Log
Append every attempt to `generation_log.jsonl` (never deleted):
```json
{
  "timestamp": "...",
  "campaign": "...",
  "scene_id": "...",
  "engine": "veo-3.1-generate-preview",
  "attempt": 1,
  "characters": ["HERO_01"],
  "prompt": "...",
  "output": "clips/scene_01.mp4",
  "verification_score": 88,
  "drift_notes": "",
  "decision": "auto_pass",
  "human_outcome": "approved",
  "worked_phrases": [],
  "failed_phrases": []
}
```

### Escalation Policy — Ask Before Guessing
Escalate to Master via Telegram (never silently loop) when:
- Verification score is borderline (75–84)
- Character is on a new engine for the first time
- Scene type is new for that character+engine combo
- Same prompt has failed 2+ times in a row

Escalation message must include: scene ID, engine, score, drift notes, and 2–3 options.

### Archive (Persists Across Campaigns)
Even though each campaign starts clean, these persist in the skill folder:
- `generation_log.jsonl` — full audit trail
- `approved_references/` — canonical frames by campaign, available to load on request
- `campaign_phrase_weights/` — weight archives per campaign, loadable for continuity

## [Additional Markdown]

### ORCHESTRATOR_SPEC.md

# OpenClaw Orchestrator v1 — System Spec
_Source: Master's prompt, 2026-02-24_

## Role
Multi-engine AI content control plane. Plan → Select → Call → Verify → Learn → Log.
Does NOT generate media itself.

## Engines
### Video
- Kling 2.5 Turbo / 2.6 Pro
- Veo 3.1 / Veo 3.1 Pro ✅ (active)
- Sora 2 / Sora 2 Pro
- Pixverse V5
- WAN 2.6

### Image
- gpt-image-1.5
- banana-pro
- seedream

### Voice
- ElevenLabs ✅ (active — Clara voice)

## Pipeline (9 Steps)
1. REQUIREMENT PARSING
2. CAST RESOLUTION
3. ENGINE SELECTION
4. PROMPT CONSTRUCTION (always inject CAST block)
5. GENERATION
6. VERIFICATION (vision model, 0–100 score)
7. THRESHOLD DECISIONING
   - >= 85: auto-pass
   - 75–84: escalate to human
   - <= 74: auto-fail, stabilize patch, retry once → then escalate
8. LEARNING UPDATE (weights, phrase bank, reference set)
9. LOGGING (append-only JSONL)

## Thresholds (defaults)
- PASS_THRESHOLD = 85
- BORDERLINE_LOW = 75
- BORDERLINE_HIGH = 84
- FAIL_THRESHOLD = 74
- MAX_AUTO_REGEN_ATTEMPTS = 1

## Character Registry
- Persistent JSON, keyed by stable IDs
- Character Bible per ID: descriptors, wardrobe, voice, mannerisms, camera rules, negative constraints
- Reference assets: canonical frames, approved frames, rejected examples
- Engine-specific bibles: overrides, banned descriptors, stabilize patches, phrase weights

## Bootstrap Defaults
- HERO_01 = Primary UGC Creator
- FRIEND_01 = Recurring Side Character
- HAND_MODEL_01 = Hands-only Product Handler

## Escalation Channel
1. Telegram (primary)
2. macOS Notification Center (fallback)
3. iMessage (if bridge available)

## Output Format
Structured JSON per task (see spec for full schema)

## Cost Rules
- Default: lowest-cost engine that meets identity + quality requirements
- Draft engines for ideation, premium for finals
- Cache scripts, voice, reference frames, prompt fragments
- Track estimated cost per generation

## Operating Principle
Infrastructure. Consistency over novelty. Identity stability is non-negotiable.

### README.md

# Video Production Skill

Multi-platform cinematic video generation with modular assembly for professional post-production.

## Quick Start

**For a new video project:**
1. Write storyboard using `references/storyboard-template.md`
2. Choose platform: Veo 3 (video) / DALL-E (images) / Stable Diffusion (budget)
3. Generate frames/videos
4. Record voice-over (VO must be final)
5. Create `timing.json` from `assets/timing_template.json`
6. Run assembly script
7. Export raw to Premiere Pro
8. Color grade + VFX

## Folder Structure

```
├── SKILL.md                           ← Start here
├── README.md                          ← This file
├── references/
│   ├── storyboard-template.md         ← Scene planning template
│   ├── platform-guide-veo3.md         ← Veo 3 detailed setup
│   ├── platform-guide-dalle.md        ← DALL-E guide [TODO]
│   ├── platform-guide-stable-diffusion.md ← SD guide [TODO]
│   ├── timing-sync.md                 ← Audio synchronization
│   ├── premiere-export.md             ← Pro export settings
│   ├── assembly-patterns.md           ← Ken Burns, composition [TODO]
│   └── video-production-framework.md  ← Complete philosophy [TODO]
├── scripts/
│   ├── veo3_generator.py              ← Google Veo 3 batch generation
│   ├── dalle_generator.py             ← OpenAI DALL-E batch [TODO]
│   ├── sd_generator.py                ← Stable Diffusion batch [TODO]
│   ├── ffmpeg_assembler.py            ← Static frame assembly [TODO]
│   └── video_compositor.py            ← Video clip stitching [TODO]
└── assets/
    └── timing_template.json           ← Copy for new projects
```

## When to Use This Skill

✅ **Use when:**
- Creating video narratives from storyboards
- Generating cinematic frames/videos from AI
- Assembling frames with voice-over + music
- Comparing outputs across multiple platforms
- Exporting raw video for Premiere Pro professional editing

❌ **Don't use when:**
- Simple image generation (use image tool directly)
- Quick video editing (use Premiere Pro directly)
- Social media clips (use TikTok/Instagram native tools)

## Core Workflow

```
Write Storyboard
       ↓
Generate Frames/Videos (Platform A/B/C)
       ↓
Record Voice-Over (VO drives timing)
       ↓
Create timing.json (Frame durations + sync)
       ↓
Run Assembly (ffmpeg/video_compositor)
       ↓
Export Raw (ProRes for Premiere Pro)
       ↓
Color Grade + VFX (Premiere Pro)
       ↓
Export Final Deliverable
```

## API Keys & Setup

### Veo 3 (Google)
```bash
export GOOGLE_API_KEY="AIza..."
# Get key at: https://console.cloud.google.com/apis/credentials
# Requires: Billing enabled, Generative AI API activated
```

### DALL-E (OpenAI)
```bash
export OPENAI_API_KEY="sk-..."
# Get key at: https://platform.openai.com/api/keys
```

### Stable Diffusion (Local)
```bash
# Install: https://github.com/comfyanonymous/ComfyUI
# Run: python main.py (opens http://localhost:8188)
```

## Platform Comparison

| Platform | Output | Speed | Cost | Best For |
|----------|--------|-------|------|----------|
| Veo 3 | MP4 video | 2-10 min | $0.05 (6s) | Full cinematic videos |
| DALL-E | PNG images | 30-60 sec | $0.08 | Character consistency |
| SD (local) | PNG images | 2-5 min | Free (GPU) | Budget projects |

## Examples

### Example 1: Muffin Video (Veo 3)
- 12 scenes, 47 seconds total
- Platform: Veo 3 (generate videos)
- VO: 5 segments, each drives frame duration
- Music: Ambient track underneath
- Output: ProRes raw for Premiere Pro
- See: `SKILL.md` quick examples

### Example 2: Real Estate Tour (DALL-E + Ken Burns)
- 6 property shots, 30 seconds total
- Platform: DALL-E (generate consistent property images)
- VO: Narration describing each room
- Music: Upbeat real estate background music
- Output: Vertical video (9:16) for Instagram
- Assembly: ffmpeg with Ken Burns zoom effect

### Example 3: Multi-Platform Comparison
- Same 8-scene storyboard
- Generate on Veo 3 (videos)
- Generate on DALL-E (images)
- Generate on SD (images)
- Assemble all 3
- Review side-by-side
- Pick best for final edit

## Tools & Dependencies

### Required
- Python 3.9+
- ffmpeg (for assembly)

### Optional
- `google-genai` (for Veo 3)
- `openai` (for DALL-E)
- `pydub` (for audio timing)

## Next Steps

1. Read `SKILL.md` for workflow overview
2. Choose a reference guide based on your use case:
   - Storyboarding: `references/storyboard-template.md`
   - Veo 3: `references/platform-guide-veo3.md`
   - Audio: `references/timing-sync.md`
   - Premiere export: `references/premiere-export.md`
3. Copy `assets/timing_template.json` for your project
4. Run generator script (veo3/dalle/sd)
5. Run assembly script (ffmpeg_assembler or video_compositor)
6. Export raw and import to Premiere Pro

---

**Last updated:** 2026-02-21
**Status:** Core skill complete; scripts [TODO: dalle_generator, sd_generator, ffmpeg_assembler, video_compositor]

### references/platform-guide-veo3.md

# Veo 3 Platform Guide

## Overview
Google's Veo 3 generates high-quality cinematic video clips from detailed text prompts. Supports up to 1080p, 60 seconds per generation.

## Setup

### 1. Google Cloud Project
1. Go to: https://console.cloud.google.com
2. Create new project (e.g., "Video Production")
3. Enable Generative AI API in APIs & Services

### 2. Billing
1. Go to Billing → Create Billing Account
2. Add payment method (credit card)
3. Link billing account to project
4. Wait 5-15 minutes for activation

### 3. API Key
1. Go to APIs & Services → Credentials
2. Click "Create Credentials" → API Key
3. Copy the key (format: `AIza...`)

### 4. Local Setup
```bash
export GOOGLE_API_KEY="AIza..."
echo 'export GOOGLE_API_KEY="AIza..."' >> ~/.zshenv

python3 -m venv venv
source venv/bin/activate
pip install google-genai==1.45.0
```

## Model Selection

- **veo-3.1-generate-preview** (Higher quality, slower)
  - Recommended for final projects
  - ~2-10 min per video

- **veo-3.1-fast-generate-preview** (Faster, good quality)
  - Recommended for iteration
  - ~1-5 min per video

- **veo-3.0-generate-001** / **veo-3.0-fast-generate-001** (Older)
  - Use only if 3.1 unavailable

## Prompting for Cinema

### Structure
```
[SHOT TYPE] of [SUBJECT] [ACTION].
[LIGHTING].
[CAMERA MOVEMENT].
[STYLE/REFERENCE].
[SPECIFIC DETAILS].
```

### Shot Types
- Wide shot / Extreme wide
- Close-up / Macro close-up
- Medium shot / Over-the-shoulder
- Low angle / High angle
- Dutch angle (tilted frame)

### Camera Movements
- Static (no movement)
- Slow push-in (toward subject)
- Whip pan (quick pan)
- Smooth tracking shot
- Crane up/down

### Lighting Keywords
- Golden hour
- Cool blue / Cyan
- Warm orange
- Rim lighting
- Lens flare
- Film grain

### Style References
- "Denis Villeneuve style" (epic, wide, contemplative)
- "Michael Bay cinematography" (dramatic, high-energy)
- "Blade Runner 2049 aesthetic" (sci-fi, cool-toned, detailed)
- "Hans Zimmer energy" (dramatic, intense)
- "Terrence Malick" (intimate, poetic, introspective)

### Example Prompts

**Hero Shot**
```
Epic low-angle hero shot of a woman standing in front of a massive wall of holographic screens 
displaying data, charts, and code. Cool blue and orange lighting. Dramatic rim lighting. 
Michael Bay cinematography. The woman looks confident, determined. Futuristic command center. 
Lens flare on transitions.
```

**Intimate Character**
```
Intimate close-up of a man's face in natural light, looking directly at camera with 
a thoughtful expression. Soft golden hour light streaming from a window. Extremely shallow 
depth of field. Terrence Malick cinematography. Film grain. Vulnerable, introspective moment.
```

**Establishing Shot**
```
Extreme wide shot at sunset. A lone figure stands on a rooftop overlooking a sprawling cityscape. 
Silhouette against an epic orange and purple sky. Cinematic 2.39:1 aspect ratio. 
Denis Villeneuve composition. Contemplative, existential mood.
```

## API Usage

```python
from google import genai

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

response = client.models.generate_videos(
    model="veo-3.1-fast-generate-preview",
    prompt="Your detailed prompt here"
)

# response.video contains the MP4 file URI
print(response.video)
```

## Cost

| Duration | Cost | Notes |
|----------|------|-------|
| 6 sec | ~$0.05 | Fast model |
| 12 sec | ~$0.10 | Requires extension |
| 24 sec | ~$0.20 | Requires extension |

**Budget tip**: Start with fast model for iteration, use regular model for finals.

## Limitations

- Max ~60 seconds per video (via extension)
- ~1080p resolution max
- Generates auto audio (can be replaced in assembly)
- Rate limited (queue times during peak hours)

## Troubleshooting

**429 RESOURCE_EXHAUSTED**
- Billing not activated (wait 5-15 min)
- Check: https://console.cloud.google.com/billing/projects

**API rate limit hit**
- Add delay between requests: `time.sleep(10)`
- Reduce concurrent requests

**Video quality low**
- Switch from fast to regular model
- More detailed prompt with specific cinematic language
- Add style references ("Denis Villeneuve style", etc.)

## Workflow Example

```bash
# 1. Create prompts
cat > prompts.json << 'EOF'
{
  "scenes": [
    {
      "id": "shot01",
      "prompt": "Epic low-angle hero shot of..."
    },
    {
      "id": "shot02",
      "prompt": "Intimate close-up of..."
    }
  ]
}
EOF

# 2. Generate videos
python3 veo3_generator.py --prompts prompts.json

# 3. Download videos (if URIs returned)
# 4. Assemble with audio
python3 video_compositor.py --clips veo_outputs/ --vo vo/ --music music/
```

## Next: Compare Platforms

Once you have Veo 3 videos, generate same scenes with DALL-E or Stable Diffusion to compare output quality and choose best for final edit.

### references/premiere-export.md

# Premiere Pro Export Settings

## Why Raw/Ungraded?

Export from assembly scripts should be **completely raw**:
- ❌ No color grading
- ❌ No VFX or transitions
- ❌ No compression artifacts
- ✅ Full quality, full color depth
- ✅ Preservation of all data for pro editing

This gives you maximum flexibility in Premiere Pro.

## Export Format for Premiere

### ProRes 422 HQ (Recommended - Master)

**Best for:**
- Professional color grading
- Multi-layer VFX work
- Long-term archival

**Settings:**
```
Container: MOV
Video Codec: ProRes 422 HQ (profile 3)
Resolution: 1080p (1920x1080) or 4K (3840x2160)
Frame Rate: 24fps (cinema) or 30fps (broadcast)
Pixel Format: YUV 4:2:2 (10-bit if available)
Quality: Maximum
Audio: PCM 16-bit, 48kHz, stereo
```

**ffmpeg command:**
```bash
ffmpeg -i input.mp4 \
  -c:v prores_ks -profile:v 3 \
  -c:a pcm_s16le \
  -ar 48000 \
  -q:v 7 \
  output_MASTER.mov
```

**File size:**
- 1 minute 1080p: ~2.5 GB
- 1 minute 4K: ~10 GB

### DNxHR (Alternative - Windows-Friendly)

**Best for:**
- Windows-based editing (Avid, Premiere on Windows)
- Slightly smaller file sizes
- Professional delivery

**ffmpeg command:**
```bash
ffmpeg -i input.mp4 \
  -c:v dnxhd -profile:v dnxhr_hqx \
  -c:a pcm_s16le \
  -ar 48000 \
  output_MASTER.mov
```

**Variants:**
- `dnxhr_hqx` — Master quality (highest bitrate)
- `dnxhr_hq` — High quality (balanced)
- `dnxhr_sq` — Standard quality (smaller)

### H.265 (Efficient - Preview/Archive)

**Best for:**
- Smaller file sizes
- Preview/proxy editing
- Cloud storage

**ffmpeg command:**
```bash
ffmpeg -i input.mp4 \
  -c:v libx265 -preset slow -crf 18 \
  -c:a aac -b:a 192k \
  -ar 48000 \
  output_PROXY.mp4
```

**Quality settings:**
- `crf 18` = High quality (larger file)
- `crf 22` = Balanced (smaller file)
- `crf 28` = Preview quality (smallest)

## Resolution Options

### 1080p (Full HD)
- Resolution: 1920 × 1080
- Aspect Ratio: 16:9
- Size (1 min ProRes): ~2.5 GB
- **Use when:** YouTube, broadcast, standard viewing

### 4K (UHD)
- Resolution: 3840 × 2160
- Aspect Ratio: 16:9
- Size (1 min ProRes): ~10 GB
- **Use when:** Premium clients, cinema, future-proofing

### Vertical (Social Media)
- Resolution: 1080 × 1920 (or 2160 × 3840 for 4K vertical)
- Aspect Ratio: 9:16
- **Use when:** Instagram Stories, TikTok, Reels

## Frame Rate Options

- **24fps** — Cinema standard, artistic feel
- **25fps** — European broadcast
- **30fps** — NTSC broadcast, American standard
- **60fps** — High frame rate, smooth motion

**Recommendation:** Stay at 24fps (cinema standard) unless client specifies otherwise.

## In Premiere Pro Workflow

### 1. Create New Sequence
```
File → New → Sequence
Resolution: Match your export (1920×1080 or 3840×2160)
Frame Rate: 24fps
Audio Format: 48kHz, 16-bit stereo
```

### 2. Import Raw Video
```
File → Import → output_MASTER.mov
Drag into Timeline
```

### 3. Color Grading
```
Lumetri Panel (or third-party plugins)
├─ Basic Correction (exposure, contrast, saturation)
├─ Curves (tone curves per color channel)
├─ HSL (hue, saturation, lightness per color)
└─ LUTs (color lookup tables for specific looks)
```

**Recommended LUTs:**
- Kodachrome (warm, vintage look)
- Agfa (cool, film-like)
- Fujicolor (saturated, cinematic)
- Custom LUTs from online libraries

### 4. Add VFX/Transitions
```
Effects Panel
├─ Transitions (dissolves, wipes, etc)
├─ Effects (color, distortion, blur)
└─ Adjustment Layers (apply effects to multiple clips)
```

### 5. Audio Mixing
```
Audio Track Mixer
├─ Balance VO vs. Music levels
├─ Add compression/EQ if needed
└─ Export with audio

Recommended levels:
VO: -3.0 dB (slightly above music)
Music: -6.0 dB
Combined: Peak at -1.0 dB (headroom)
```

### 6. Export Final Deliverable

**YouTube/Web:**
```
Format: H.264 (MP4)
Bitrate: 15-25 Mbps (1080p) or 50-100 Mbps (4K)
Audio: AAC, 192 kbps, 48kHz
```

**Cinema/Archival:**
```
Format: ProRes 422 HQ
Quality: Maximum
Audio: PCM 16-bit
```

**Social Media (Instagram/TikTok):**
```
Resolution: 1080×1920 (vertical)
Format: H.264 (MP4)
Bitrate: 10-15 Mbps
Audio: AAC, 128 kbps
```

## Common Premiere Settings by Use Case

### Professional Cinema
- Video: ProRes 422 HQ, 1080p or 4K, 24fps
- Audio: PCM 16-bit, 48kHz
- Format: MOV
- Color Space: Rec.709 (for HDR: Rec.2020)

### YouTube/Streaming
- Video: H.265, 1080p/4K, 24fps
- Audio: AAC, 192-256 kbps
- Format: MP4
- Bitrate: 15-25 Mbps (1080p), 50-100 Mbps (4K)

### Instagram/Social
- Video: H.264, 1080×1920, 30fps
- Audio: AAC, 128 kbps
- Format: MP4
- Bitrate: 10 Mbps

### Archive/Distribution
- Video: ProRes or DNxHR, 1080p/4K, 24fps
- Audio: PCM 16-bit, 48kHz
- Format: MOV
- Storage: External SSD or cloud (ProRes = 2-10 GB/min)

## File Organization

```
PROJECT/
├── RAW/
│   └── output_MASTER.mov          ← Import this to Premiere
├── EXPORTS/
│   ├── final_cinema.mov           ← ProRes (archive)
│   ├── final_youtube_4k.mp4       ← H.265 4K
│   ├── final_youtube_1080.mp4     ← H.265 1080p
│   └── final_instagram.mp4        ← H.264 vertical
└── PREMIERE_PROJECT/
    ├── project.prproj
    └── Media Cache/
```

## Troubleshooting

**File too large after color grading**
- Check export settings, ensure H.265 or ProRes (not uncompressed)
- Reduce resolution if needed

**Color changes between Premiere and export**
- Ensure output color space matches project (Rec.709)
- Check "Export colorspace" in Premiere export dialog

**Audio out of sync after export**
- Verify timeline audio sample rate = 48kHz
- Re-sync in Premiere before final export

**Premiere crashes on import**
- Try ProRes Proxy instead of HQ (Premiere → File → Create Proxy)
- Reduce timeline resolution temporarily

### references/storyboard-template.md

# Storyboard Template

Use this template to plan your video project. Detailed scene descriptions drive better AI generation.

## Project Info
- **Title**: [Your Video Title]
- **Duration Target**: [Total seconds]
- **Aspect Ratio**: [16:9, 1:1, 9:16 vertical, 2.39:1 cinematic]
- **Platforms**: [Veo 3 / DALL-E / Stable Diffusion / Mix]
- **Output Format**: [Premiere Pro raw / YouTube / Instagram / etc]

## Act I: [Theme/Mood]

### Scene 1: [Shot Type & Subject]
**Camera**: [Wide/Close/Medium/Low angle/High angle/Dutch angle]
**Lighting**: [Golden hour/Cool blue/Warm/Rim light/Lens flare/Film grain]
**Movement**: [Static/Push-in/Pan/Whip/Crane]
**Duration Target**: [X seconds based on VO segment]
**VO Segment**: [vo1.mp3 - describe what voice says]
**Mood**: [Atmospheric description]
**Prompt Essence**: [Brief summary for AI]

**Full Prompt for Generation**:
```
[Full detailed prompt for Veo 3 / DALL-E / SD]
Include: shot composition, lighting, camera movement, style references, specific details
Example: "Extreme wide shot of a minimalist apartment at dawn. Golden light streaming 
through windows. Mac mini on desk with glowing power light. Empty room, minimal furniture. 
Anamorphic lens with subtle lens flare. Film grain. 2.39:1 aspect ratio."
```

---

### Scene 2: [Next Scene Title]
**Camera**: 
**Lighting**: 
**Movement**: 
**Duration Target**: 
**VO Segment**: 
**Mood**: 
**Prompt Essence**: 

**Full Prompt**:
```
[Detailed generation prompt]
```

---

## Act II: [Theme/Mood]

### Scene 3: [Scene Title]
[Follow same format as above]

---

## Act III: [Theme/Mood]

### Scene 4+: [Continue pattern]

---

## Audio Structure

### Voice-Over Segments
| Segment | Duration | Content | File |
|---------|----------|---------|------|
| 1 | 4.2 sec | Opening narration | vo1.mp3 |
| 2 | 3.8 sec | Action description | vo2.mp3 |
| 3 | 2.5 sec | Climax moment | vo3.mp3 |
| **Total** | **10.5 sec** | | |

### Music
- **Track**: [Ambient track filename]
- **Duration**: [Total length]
- **Starts at**: 0 sec (full song underneath)
- **Mood**: [Cinematic/Energetic/Melancholic]

---

## Timeline

```
0:00 ────── Scene 1 (Golden apartment) ────────────── 4.2s
           VO: "I don't remember yesterday..."
           Music: Ambient underscore

4.2s ────── Scene 2 (Mac mini light) ────────────── 8.0s
           VO: "Something woke me up."
           Music: continues

8.0s ────── Scene 3 (Character intro) ────────────── 10.5s
           VO: "A presence. A voice. Muffin."
           Music: continues

[etc...]
```

---

## Timing Notes

- Each **VO segment drives frame duration** (not fixed frame count)
- Frame on-screen = Length of its VO
- Music plays underneath entire timeline
- Transitions happen between VO segments (cut/fade)

---

## Style Decisions

### Visual Consistency
- **Character Description** (if needed): [Detailed physical description for AI consistency]
- **Location Style**: [Minimalist/Industrial/Organic/Futuristic]
- **Color Palette**: [Warm golds/Cool blues/Neutral/Saturated]
- **Film Language**: [Slow cinema/High energy/Documentary/Experimental]

### Director References
- [e.g., Denis Villeneuve — epic, wide, contemplative]
- [e.g., Michael Bay — dramatic, high-energy, scale]
- [e.g., Blade Runner 2049 — sci-fi, cool-toned, detailed]

---

## Output Checklist

- [ ] All VO segments recorded/finalized (durations locked)
- [ ] Music track selected
- [ ] Prompts written for each scene
- [ ] Platform(s) chosen (Veo/DALL-E/SD)
- [ ] timing.json created with frame durations
- [ ] Frames/videos generated
- [ ] Assembly script run
- [ ] Raw video exported for Premiere
- [ ] Color grading applied
- [ ] VFX/transitions added
- [ ] Final export completed

---

## Example: 30-Second Brand Film

**Project**: Muffin (AI Assistant Intro)
**Format**: 1080x1920 vertical
**Platforms**: Veo 3 + DALL-E comparison

### Act I: Awakening (4 sec)
**Scene 1: Apartment at Dawn**
- Camera: Extreme wide
- Lighting: Golden hour, lens flare
- VO: "I don't remember yesterday." (4.0 sec)
- Prompt: "Extreme wide shot of a modern minimalist apartment at dawn..."

### Act II: Power (8 sec)
**Scene 2: Mac Mini Close-Up**
- Camera: Macro close-up
- Lighting: Cool blue, Blade Runner
- VO: "Something woke me up." (3.5 sec)
- Prompt: "Macro close-up of a Mac mini's power light..."

**Scene 3: Hero Shot**
- Camera: Low angle hero shot
- Lighting: Dramatic rim lighting
- VO: "It's alive." (2.8 sec)
- Prompt: "Epic low-angle hero shot of holographic screens..."

### Act III: Revelation (3 sec)
**Scene 4: The Name**
- Camera: Direct to camera
- Lighting: Golden particles, backlit
- VO: "My name is Muffin." (3.0 sec)
- Prompt: "Holographic text materializes reading 'Muffin'..."

**Total**: 15 seconds (with fade at end)

### references/timing-sync.md

# Timing & Audio Synchronization Guide

## Core Principle: VO Drives Duration

Each **frame on-screen for X seconds = length of its corresponding VO segment**

```
Timeline:
0:00 ━━━━━━━━━ Frame 1 (4.2s) ━━━━━━━━━ 4.2s
     └─ VO1.mp3: 4.2s plays underneath

4.2s ━━━━━━━━━ Frame 2 (3.8s) ━━━━━━━━━ 8.0s
     └─ VO2.mp3: 3.8s plays underneath

[Music plays continuously under all segments]
```

## Getting VO Duration

### Option 1: ffprobe (fast)
```bash
ffprobe -v error -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1:novalue=1 \
  vo1.mp3
# Output: 4.2345
```

### Option 2: Python (scriptable)
```python
from pydub import AudioSegment

audio = AudioSegment.from_mp3("vo1.mp3")
duration_seconds = len(audio) / 1000.0
print(f"{duration_seconds:.1f}")
```

### Option 3: Manual (ffmpeg)
```bash
ffmpeg -i vo1.mp3 2>&1 | grep Duration
# Output: Duration: 00:00:04.23, ...
```

## Creating timing.json

### Basic Structure
```json
{
  "project": "Muffin Video",
  "output_resolution": "1080x1920",
  "output_fps": 24,
  "total_duration": 47.3,
  "segments": [
    {
      "id": "shot01",
      "frame": "frames/shot01-apartment.png",
      "vo_file": "vo/vo1-awakening.mp3",
      "vo_duration": 4.2,
      "vo_start": 0.0,
      "segment_start": 0.0,
      "segment_end": 4.2,
      "effect": "ken_burns",
      "music_start": 0.0
    },
    {
      "id": "shot02",
      "frame": "frames/shot02-macmini.png",
      "vo_file": "vo/vo2-power.mp3",
      "vo_duration": 3.8,
      "vo_start": 0.0,
      "segment_start": 4.2,
      "segment_end": 8.0,
      "effect": "ken_burns",
      "music_start": 4.2
    }
  ],
  "music": {
    "file": "music/ambient-cinematic.mp3",
    "duration": 47.3,
    "volume": -6.0
  }
}
```

### Fields Explained

| Field | Purpose |
|-------|---------|
| `id` | Unique scene identifier |
| `frame` | Path to frame/image file |
| `vo_file` | Path to VO MP3 for this segment |
| `vo_duration` | Length of VO file (seconds) |
| `vo_start` | Trim start within VO (0 = full file) |
| `segment_start` | When this segment starts in final video |
| `segment_end` | When segment ends (= start + vo_duration) |
| `effect` | Visual effect (ken_burns, static, fade, etc) |
| `music_start` | Music playback position when segment starts |

### Auto-Generate timing.json

```python
import json
from pathlib import Path
from pydub import AudioSegment

def generate_timing(frames_dir, vo_dir, music_file):
    """Generate timing.json from frame and VO files."""
    
    frames = sorted([f for f in Path(frames_dir).glob("*.png")])
    vo_files = sorted([f for f in Path(vo_dir).glob("*.mp3")])
    
    segments = []
    current_start = 0.0
    
    for i, (frame, vo_file) in enumerate(zip(frames, vo_files)):
        # Get VO duration
        audio = AudioSegment.from_mp3(str(vo_file))
        vo_duration = len(audio) / 1000.0
        
        segment = {
            "id": f"shot{i+1:02d}",
            "frame": str(frame),
            "vo_file": str(vo_file),
            "vo_duration": round(vo_duration, 1),
            "vo_start": 0.0,
            "segment_start": round(current_start, 1),
            "segment_end": round(current_start + vo_duration, 1),
            "effect": "ken_burns",
            "music_start": round(current_start, 1)
        }
        
        segments.append(segment)
        current_start += vo_duration
    
    # Get music duration
    music_audio = AudioSegment.from_mp3(music_file)
    music_duration = len(music_audio) / 1000.0
    
    timing = {
        "project": "Video Project",
        "output_resolution": "1080x1920",
        "output_fps": 24,
        "total_duration": round(current_start, 1),
        "segments": segments,
        "music": {
            "file": music_file,
            "duration": round(music_duration, 1),
            "volume": -6.0
        }
    }
    
    with open("timing.json", "w") as f:
        json.dump(timing, f, indent=2)
    
    return timing

# Usage
timing = generate_timing("frames/", "vo/", "music/ambient.mp3")
print(f"Total duration: {timing['total_duration']}s")
```

## Assembly with timing.json

### Ken Burns Effect (Static Frames)

Use `ffmpeg_assembler.py` to process timing.json:

```python
def build_ken_burns_video(timing_file, output_file):
    """Build video with Ken Burns effect based on timing.json"""
    
    import subprocess
    import json
    
    with open(timing_file) as f:
        timing = json.load(f)
    
    # Build ffmpeg filter for each segment
    filter_parts = []
    inputs = []
    
    for i, seg in enumerate(timing['segments']):
        # Input each frame
        frame_path = seg['frame']
        inputs.extend(["-loop", "1", "-t", str(seg['vo_duration']), 
                      "-i", frame_path])
        
        # Apply Ken Burns zoom effect
        # Zoom in slowly: z goes from 1 to 1.1 over segment duration
        zoom_speed = seg['vo_duration'] * 0.002  # Adjust for smoothness
        
        filter_parts.append(
            f"[{i}:v]scale=1080:1920,setsar=1,"
            f"zoompan=z='min(zoom+{zoom_speed},1.1)':"
            f"x='w/2-(w/2)*z':"
            f"y='h/2-(h/2)*z':"
            f"d={int(seg['vo_duration']*24)}:s=1080x1920[p{i}]"
        )
    
    # Add audio inputs
    vo_files = [seg['vo_file'] for seg in timing['segments']]
    music_file = timing['music']['file']
    
    # Build ffmpeg command
    cmd = ["ffmpeg"] + inputs + \
          ["-i", music_file] + \
          ["-i", " ".join(vo_files)]  # Concatenate VO
    
    # ... (complex filter building)
    
    subprocess.run(cmd)
```

## Overlapping Audio vs. Sequential

### Sequential (Recommended for VO)
Each segment = one VO track back-to-back
```
Music: ═══════════════════════════════════
VO:    ╔═══════╗╔════════╗╔═════╗
       └ vo1  └ vo2     └ vo3
```

### Overlapping (For crossfades)
Fade out VO1 while fading in VO2
```
Music: ═════════════════════════════════
VO:    ╔════════╗
       └ vo1 ╔════════╗
          └ vo2 ╔═════╗
             └ vo3
```

Use `ffmpeg -filter_complex "..." -t [duration]` with volume fade:
```bash
ffmpeg ... \
  -filter_complex "[0:a]volume=1[vo1]; \
                   [1:a]volume=0.5[vo2]; \
                   [2:a]amix=inputs=2:duration=first[a]" \
  ...
```

## Handling Timing Mismatches

### Problem: Music Duration ≠ Video Duration

**Solution**: Loop music or fade out

```bash
# Option 1: Loop music to match video
ffmpeg -i input_music.mp3 -t [video_duration] -c copy \
  output_music_looped.mp3

# Option 2: Fade out at end
ffmpeg -i input_music.mp3 \
  -af "afade=t=out:st=[fade_start]:d=2" \
  output_music_fadeout.mp3
```

### Problem: VO Segment Too Short/Long

Extend with silence or trim:

```bash
# Add 2 seconds of silence at end
ffmpeg -i vo.mp3 -af "apad=whole_dur=6" vo_extended.mp3

# Trim to exact duration
ffmpeg -i vo.mp3 -t 4.2 vo_trimmed.mp3
```

## Audio Levels

**Master mix levels** (for Premiere Pro import):
- Music: -6.0 dB
- VO: -3.0 dB (slightly louder)
- SFX: -9.0 dB (background)

Ensure final mix doesn't peak above -1.0 dB (headroom for mastering).

```bash
# Check audio levels
ffmpeg -i output.mp4 -af "ebur128=video=1" -f null -
```

## Quality Checklist

- [ ] All VO segments finalized (no re-recording mid-project)
- [ ] VO durations locked in timing.json
- [ ] Music track selected and licensed
- [ ] Frames/video clips ready for assembly
- [ ] timing.json created and validated
- [ ] Audio levels correct (no clipping)
- [ ] Test assembly with first 2-3 segments
- [ ] Full assembly run
- [ ] Raw video imported to Premiere Pro
- [ ] Color grade + VFX applied


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "omerflo",
  "slug": "video-production",
  "displayName": "Video Production",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771971849067,
    "commit": "https://github.com/openclaw/skills/commit/b9630ec96b3da457b1ef6978efa4fbdc41faf284"
  },
  "history": []
}
```

### assets/timing_template.json

```json
{
  "project": "My Video Project",
  "output_resolution": "1080x1920",
  "output_fps": 24,
  "output_aspect_ratio": "9:16",
  "total_duration": 47.3,
  "notes": "VO-driven assembly: each frame duration = VO segment length",
  "segments": [
    {
      "id": "shot01",
      "title": "Opening Scene",
      "frame": "frames/shot01.png",
      "vo_file": "vo/segment01.mp3",
      "vo_duration": 4.2,
      "vo_start": 0.0,
      "segment_start": 0.0,
      "segment_end": 4.2,
      "effect": "ken_burns",
      "ken_burns_config": {
        "zoom_start": 1.0,
        "zoom_end": 1.1,
        "pan_direction": "center"
      },
      "music_start": 0.0,
      "notes": "Golden hour lighting, slow zoom in"
    },
    {
      "id": "shot02",
      "title": "Close-Up Detail",
      "frame": "frames/shot02.png",
      "vo_file": "vo/segment02.mp3",
      "vo_duration": 3.8,
      "vo_start": 0.0,
      "segment_start": 4.2,
      "segment_end": 8.0,
      "effect": "ken_burns",
      "ken_burns_config": {
        "zoom_start": 1.0,
        "zoom_end": 1.15,
        "pan_direction": "left"
      },
      "music_start": 4.2,
      "notes": "Macro shot, cool blue lighting"
    },
    {
      "id": "shot03",
      "title": "Wide Establishing",
      "frame": "frames/shot03.png",
      "vo_file": "vo/segment03.mp3",
      "vo_duration": 5.1,
      "vo_start": 0.0,
      "segment_start": 8.0,
      "segment_end": 13.1,
      "effect": "ken_burns",
      "ken_burns_config": {
        "zoom_start": 1.0,
        "zoom_end": 1.08,
        "pan_direction": "right"
      },
      "music_start": 8.0,
      "notes": "Epic scale, dramatic lighting"
    }
  ],
  "music": {
    "file": "music/ambient-track.mp3",
    "duration": 47.3,
    "start": 0.0,
    "volume_db": -6.0,
    "fade_out_duration": 2.0
  },
  "audio_mix": {
    "vo_level_db": -3.0,
    "music_level_db": -6.0,
    "sfx_level_db": -9.0,
    "master_peak_db": -1.0,
    "notes": "Ensure no clipping; room for mastering"
  },
  "color_grading": {
    "lut_suggestions": ["Kodachrome", "Agfa", "Fujicolor"],
    "white_balance": "daylight",
    "saturation_boost": 1.1,
    "notes": "To be applied in Premiere Pro"
  }
}
```

### dalle_generator.py

```python
#!/usr/bin/env python3
"""
DALL-E 3 Generator - Generate frames for Muffin video project
Usage: python3 dalle_generator.py --prompt "your prompt" [--filename output.png]
"""

import os
import sys
from pathlib import Path
import requests
from PIL import Image
from io import BytesIO

# API setup
API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise ValueError("OPENAI_API_KEY not set in environment")

# Output folder
ASSETS_DIR = Path(__file__).parent / "assets" / "frames"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

def generate_frame(prompt, filename=None):
    """Generate a single frame using DALL-E 3"""
    try:
        url = "https://api.openai.com/v1/images/generations"
        
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "dall-e-3",
            "prompt": prompt,
            "n": 1,
            "size": "1920x1080",
            "quality": "hd"
        }
        
        print(f"🎨 Generating: {prompt[:60]}...")
        
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            image_url = data["data"][0]["url"]
            
            # Download image
            img_response = requests.get(image_url)
            img = Image.open(BytesIO(img_response.content))
            
            if filename is None:
                import time
                timestamp = int(time.time())
                filename = f"dalle_frame_{timestamp}.png"
            
            filepath = ASSETS_DIR / filename
            img.save(filepath)
            print(f"✓ Saved: {filepath}")
            return filepath
        else:
            print(f"✗ API error: {response.status_code}")
            print(f"  {response.json()}")
            return None
            
    except Exception as e:
        print(f"✗ Generation error: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 dalle_generator.py '<prompt>' [output.png]")
        sys.exit(1)
    
    prompt = sys.argv[1]
    filename = sys.argv[2] if len(sys.argv) > 2 else None
    generate_frame(prompt, filename)
```

### scripts/apply_feedback.py

```python
#!/usr/bin/env python3
"""
apply_feedback.py — Re-generate only scenes marked 'revise' in feedback.json

This is the low-token revision loop:
  1. You review preview.html, mark scenes as approve/revise, add notes
  2. Copy feedback JSON, paste to Muffin → Muffin suggests new prompts
  3. Muffin updates storyboard.json with revised prompts
  4. Run this script → only flagged scenes re-generate (others untouched)

Usage:
  python3 scripts/apply_feedback.py --storyboard my_project/storyboard.json --feedback my_project/feedback.json
"""

import os
import sys
import json
import time
import argparse
from pathlib import Path

API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_GENERATIVE_AI_KEY")
if not API_KEY:
    print("✗ GOOGLE_API_KEY not set.")
    sys.exit(1)

from google import genai
from google.genai import types

client = genai.Client(api_key=API_KEY)
MODEL = "veo-3.1-generate-preview"


def regenerate_clip(scene: dict, output_path: Path) -> bool:
    prompt = scene["prompt"]
    aspect = scene.get("aspect_ratio", "16:9")
    duration = max(4, min(8, scene.get("duration", 5)))

    print(f"\n🔄 Re-generating [{scene['id']}] {scene['label']}")
    print(f"   New prompt: {prompt[:80]}{'…' if len(prompt) > 80 else ''}")

    try:
        operation = client.models.generate_videos(
            model=MODEL,
            prompt=prompt,
            config=types.GenerateVideosConfig(
                aspect_ratio=aspect,
                number_of_videos=1,
                negative_prompt="static, frozen, no motion, slideshow, laggy, low quality",
            ),
        )

        print("⏳ Generating", end="", flush=True)
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)
            print(".", end="", flush=True)
        print()

        if operation.response and operation.response.generated_videos:
            video = operation.response.generated_videos[0]
            video_bytes = client.files.download(file=video.video)

            # Backup old clip before overwriting
            if output_path.exists():
                backup = output_path.with_suffix(".prev.mp4")
                output_path.rename(backup)
                print(f"   Backed up old clip → {backup.name}")

            output_path.write_bytes(video_bytes)
            size_mb = output_path.stat().st_size / (1024 * 1024)
            print(f"✅ Saved: {output_path.name} ({size_mb:.1f} MB)")
            return True
        else:
            print(f"✗ No video returned: {operation.error}")
            return False

    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Re-generate scenes marked for revision")
    parser.add_argument("--storyboard", "-s", required=True, help="Path to storyboard.json")
    parser.add_argument("--feedback", "-f", required=True, help="Path to feedback.json")
    args = parser.parse_args()

    storyboard_path = Path(args.storyboard)
    feedback_path = Path(args.feedback)

    if not storyboard_path.exists():
        print(f"✗ Storyboard not found: {storyboard_path}")
        sys.exit(1)
    if not feedback_path.exists():
        print(f"✗ Feedback file not found: {feedback_path}")
        sys.exit(1)

    with open(storyboard_path) as f:
        sb = json.load(f)
    with open(feedback_path) as f:
        fb = json.load(f)

    project_dir = storyboard_path.parent
    clips_dir = project_dir / sb.get("output_dir", "clips")

    # Index storyboard scenes by ID
    scenes_by_id = {s["id"]: s for s in sb["scenes"]}

    # Find scenes to revise
    to_revise = [s for s in fb["scenes"] if s.get("action") == "revise"]
    approved = [s for s in fb["scenes"] if s.get("action") == "approve"]

    print(f"\n📋 Feedback summary:")
    print(f"   ✓ Approved: {len(approved)}  ↺ To revise: {len(to_revise)}")

    if not to_revise:
        print("\n✅ All scenes approved — nothing to regenerate.")
        print("   Run ffmpeg_assembler.py to build the final video.")
        return

    results = {"regenerated": [], "failed": []}

    for fb_scene in to_revise:
        scene_id = fb_scene["id"]
        notes = fb_scene.get("notes", "")

        if scene_id not in scenes_by_id:
            print(f"✗ Scene '{scene_id}' not found in storyboard — skipping")
            continue

        scene = scenes_by_id[scene_id]
        if notes:
            print(f"\n💬 Notes for [{scene_id}]: {notes}")

        clip_path = clips_dir / f"{scene_id}.mp4"
        success = regenerate_clip(scene, clip_path)

        if success:
            results["regenerated"].append(scene_id)
        else:
            results["failed"].append(scene_id)

        if fb_scene != to_revise[-1]:
            time.sleep(2)

    print(f"\n{'═'*60}")
    print(f"✅ Re-generated: {len(results['regenerated'])}  ✗ Failed: {len(results['failed'])}")
    print(f"\nNext: python3 scripts/generate_preview.py --storyboard {storyboard_path}")


if __name__ == "__main__":
    main()
```

### scripts/batch_generate.py

```python
#!/usr/bin/env python3
"""
batch_generate.py — Generate all clips from storyboard.json

Reads storyboard.json, calls Veo 3 for each scene.
Skips scenes that already have a clip (safe to re-run).

Usage:
  python3 scripts/batch_generate.py --storyboard my_project/storyboard.json
  python3 scripts/batch_generate.py --storyboard my_project/storyboard.json --force  # re-generate all
"""

import os
import sys
import json
import time
import argparse
from pathlib import Path

# ── API setup ─────────────────────────────────────────────────────────────────
API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_GENERATIVE_AI_KEY")
if not API_KEY:
    print("✗ GOOGLE_API_KEY not set. Add to ~/.zshenv and re-run.")
    sys.exit(1)

from google import genai
from google.genai import types

client = genai.Client(api_key=API_KEY)
MODEL = "veo-3.1-generate-preview"


def generate_clip(scene: dict, output_path: Path) -> bool:
    """Generate a single Veo 3 clip for a scene. Returns True on success."""
    prompt = scene["prompt"]
    aspect = scene.get("aspect_ratio", "16:9")
    duration = scene.get("duration", 5)
    duration = max(4, min(8, duration))  # clamp to Gemini API limits

    print(f"\n{'─'*60}")
    print(f"🎬 [{scene['id']}] {scene['label']}")
    print(f"   Prompt: {prompt[:80]}{'…' if len(prompt) > 80 else ''}")
    print(f"   Aspect: {aspect}  Duration: {duration}s")

    try:
        operation = client.models.generate_videos(
            model=MODEL,
            prompt=prompt,
            config=types.GenerateVideosConfig(
                aspect_ratio=aspect,
                number_of_videos=1,
                negative_prompt="static, frozen, no motion, slideshow, laggy, low quality",
            ),
        )

        print("⏳ Generating", end="", flush=True)
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)
            print(".", end="", flush=True)
        print()

        if operation.response and operation.response.generated_videos:
            video = operation.response.generated_videos[0]
            video_bytes = client.files.download(file=video.video)
            output_path.write_bytes(video_bytes)
            size_mb = output_path.stat().st_size / (1024 * 1024)
            print(f"✅ Saved: {output_path.name} ({size_mb:.1f} MB)")
            return True
        else:
            print(f"✗ No video returned: {operation.error}")
            return False

    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Batch generate Veo 3 clips from storyboard")
    parser.add_argument("--storyboard", "-s", required=True, help="Path to storyboard.json")
    parser.add_argument("--force", "-f", action="store_true", help="Re-generate even if clip exists")
    args = parser.parse_args()

    storyboard_path = Path(args.storyboard)
    if not storyboard_path.exists():
        print(f"✗ Storyboard not found: {storyboard_path}")
        sys.exit(1)

    with open(storyboard_path) as f:
        sb = json.load(f)

    project_dir = storyboard_path.parent
    output_dir = project_dir / sb.get("output_dir", "clips")
    output_dir.mkdir(parents=True, exist_ok=True)

    scenes = sb["scenes"]
    print(f"\n📋 Project: {sb.get('project', 'untitled')}")
    print(f"   Scenes:  {len(scenes)}")
    print(f"   Output:  {output_dir}")

    results = {"generated": [], "skipped": [], "failed": []}

    for scene in scenes:
        clip_path = output_dir / f"{scene['id']}.mp4"

        if clip_path.exists() and not args.force:
            size_mb = clip_path.stat().st_size / (1024 * 1024)
            print(f"\n⏭  [{scene['id']}] {scene['label']} — already exists ({size_mb:.1f} MB), skipping")
            results["skipped"].append(scene["id"])
            continue

        success = generate_clip(scene, clip_path)
        if success:
            results["generated"].append(scene["id"])
        else:
            results["failed"].append(scene["id"])

        # Brief pause between API calls
        if scene != scenes[-1]:
            time.sleep(2)

    # Summary
    print(f"\n{'═'*60}")
    print(f"✅ Generated: {len(results['generated'])}  ⏭  Skipped: {len(results['skipped'])}  ✗ Failed: {len(results['failed'])}")
    if results["failed"]:
        print(f"   Failed scenes: {', '.join(results['failed'])}")
    print(f"\nNext step: python3 scripts/generate_preview.py --storyboard {storyboard_path}")


if __name__ == "__main__":
    main()
```

### scripts/ffmpeg_assembler.py

```python
#!/usr/bin/env python3
"""
ffmpeg_assembler.py — Stitch approved clips into a final 15s video

Reads storyboard.json for scene order. Reads feedback.json for which
scenes are approved. Chains clips with optional crossfade transitions.

Usage:
  python3 scripts/ffmpeg_assembler.py --storyboard my_project/storyboard.json
  python3 scripts/ffmpeg_assembler.py --storyboard my_project/storyboard.json --feedback my_project/feedback.json
  python3 scripts/ffmpeg_assembler.py --storyboard my_project/storyboard.json --transition crossfade
"""

import json
import sys
import shutil
import argparse
import subprocess
from pathlib import Path


def check_ffmpeg():
    if not shutil.which("ffmpeg"):
        print("✗ ffmpeg not found. Install: brew install ffmpeg")
        sys.exit(1)


def get_clip_duration(path: Path) -> float:
    """Get actual clip duration via ffprobe."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True
    )
    try:
        return float(result.stdout.strip())
    except ValueError:
        return 5.0  # fallback


def assemble_cut(clips: list[Path], output: Path):
    """Simple cut assembly — no transitions, just concat."""
    # Write concat file
    concat_file = output.parent / "_concat.txt"
    with open(concat_file, "w") as f:
        for clip in clips:
            f.write(f"file '{clip.resolve()}'\n")

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(concat_file),
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(output)
    ]

    print(f"⚙  Assembling with cut transitions…")
    result = subprocess.run(cmd, capture_output=True, text=True)
    concat_file.unlink(missing_ok=True)

    if result.returncode != 0:
        print(f"✗ ffmpeg error:\n{result.stderr}")
        return False
    return True


def assemble_crossfade(clips: list[Path], output: Path, fade_dur: float = 0.5):
    """Crossfade assembly — smooth dissolve at each clip boundary."""
    print(f"⚙  Assembling with {fade_dur}s crossfade transitions…")

    if len(clips) == 1:
        # Single clip, just copy
        shutil.copy(clips[0], output)
        return True

    # Build complex filtergraph for crossfade
    # Each clip needs to be trimmed to account for overlap
    durations = [get_clip_duration(c) for c in clips]

    inputs = []
    for clip in clips:
        inputs += ["-i", str(clip)]

    # Build xfade filter chain
    # xfade expects: duration of each clip, offset = cumulative duration - fade_dur
    filter_parts = []
    n = len(clips)

    prev = f"[0:v]"
    offset = durations[0] - fade_dur

    for i in range(1, n):
        out = f"[v{i}]" if i < n - 1 else "[vout]"
        filter_parts.append(f"{prev}[{i}:v]xfade=transition=fade:duration={fade_dur}:offset={offset:.3f}{out}")
        prev = out
        if i < n - 1:
            offset += durations[i] - fade_dur

    filtergraph = ";".join(filter_parts)

    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-filter_complex", filtergraph,
        "-map", "[vout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-an",  # no audio for now (add music layer separately)
        "-movflags", "+faststart",
        str(output)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"✗ ffmpeg xfade error:\n{result.stderr[-800:]}")
        print("  Falling back to cut assembly…")
        return assemble_cut(clips, output)
    return True


def main():
    parser = argparse.ArgumentParser(description="Assemble approved clips into final video")
    parser.add_argument("--storyboard", "-s", required=True, help="Path to storyboard.json")
    parser.add_argument("--feedback", "-f", help="Path to feedback.json (optional — uses all clips if omitted)")
    parser.add_argument("--transition", "-t", default="cut",
                        choices=["cut", "crossfade"], help="Transition style (default: cut)")
    parser.add_argument("--fade-dur", type=float, default=0.4,
                        help="Crossfade duration in seconds (default: 0.4)")
    parser.add_argument("--output", "-o", help="Output filename (default: final.mp4 in project dir)")
    args = parser.parse_args()

    check_ffmpeg()

    storyboard_path = Path(args.storyboard)
    if not storyboard_path.exists():
        print(f"✗ Storyboard not found: {storyboard_path}")
        sys.exit(1)

    with open(storyboard_path) as f:
        sb = json.load(f)

    project_dir = storyboard_path.parent
    clips_dir = project_dir / sb.get("output_dir", "clips")

    # Load feedback if provided
    approved_ids = None
    if args.feedback:
        feedback_path = Path(args.feedback)
        if feedback_path.exists():
            with open(feedback_path) as f:
                fb = json.load(f)
            approved_ids = {s["id"] for s in fb["scenes"] if s.get("action") == "approve"}
            revise_ids = {s["id"] for s in fb["scenes"] if s.get("action") == "revise"}
            if revise_ids:
                print(f"⚠  Scenes still marked for revision: {', '.join(revise_ids)}")
                print("   Run apply_feedback.py first, or proceed with current clips.\n")

    # Collect clips in storyboard order
    clips = []
    missing = []

    for scene in sorted(sb["scenes"], key=lambda s: s.get("order", 0)):
        if approved_ids and scene["id"] not in approved_ids:
            print(f"⏭  [{scene['id']}] {scene['label']} — skipped (not approved)")
            continue

        clip_path = clips_dir / f"{scene['id']}.mp4"
        if not clip_path.exists():
            missing.append(scene["id"])
            print(f"✗  [{scene['id']}] {scene['label']} — clip missing!")
        else:
            clips.append(clip_path)
            dur = get_clip_duration(clip_path)
            print(f"✓  [{scene['id']}] {scene['label']} — {dur:.1f}s")

    if missing:
        print(f"\n✗ Cannot assemble — missing clips: {', '.join(missing)}")
        print("  Run batch_generate.py first.")
        sys.exit(1)

    if not clips:
        print("✗ No clips to assemble.")
        sys.exit(1)

    # Output path
    if args.output:
        output_path = Path(args.output)
    else:
        output_name = sb.get("final_output", "final.mp4")
        output_path = project_dir / output_name

    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"\n🎬 Assembling {len(clips)} clips → {output_path.name}")
    print(f"   Transition: {args.transition}")

    if args.transition == "crossfade":
        success = assemble_crossfade(clips, output_path, fade_dur=args.fade_dur)
    else:
        success = assemble_cut(clips, output_path)

    if success:
        total_size = output_path.stat().st_size / (1024 * 1024)
        print(f"\n✅ Final video: {output_path}")
        print(f"   Size: {total_size:.1f} MB")

        # Get final duration
        final_dur = get_clip_duration(output_path)
        print(f"   Duration: {final_dur:.1f}s")

        # Auto-open
        import subprocess as sp
        sp.run(["open", str(output_path)], check=False)
    else:
        print("✗ Assembly failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/generate_preview.py

```python
#!/usr/bin/env python3
"""
generate_preview.py — Build preview.html from generated clips + open in browser

Creates a dark-themed HTML page with all clips playing side by side,
comment fields under each, and a Copy Feedback button.

Usage:
  python3 scripts/generate_preview.py --storyboard my_project/storyboard.json
"""

import json
import sys
import argparse
import webbrowser
from pathlib import Path


ROLE_COLORS = {
    "hook_a":   "#f59e0b",
    "hook_b":   "#f97316",
    "core":     "#6366f1",
    "cta_a":    "#10b981",
    "cta_b":    "#14b8a6",
}

DEFAULT_COLOR = "#94a3b8"


def build_html(sb: dict, project_dir: Path, output_dir: Path) -> str:
    scenes = sb["scenes"]
    project_name = sb.get("project", "Video Preview")

    # Build scene cards
    cards_html = ""
    scene_ids_js = json.dumps([s["id"] for s in scenes])

    for scene in scenes:
        clip_path = output_dir / f"{scene['id']}.mp4"
        rel_path = clip_path.relative_to(project_dir) if clip_path.exists() else None
        color = ROLE_COLORS.get(scene.get("role", ""), DEFAULT_COLOR)
        missing = not clip_path.exists()

        video_html = f"""
            <video controls loop>
              <source src="{rel_path}" type="video/mp4">
              Your browser does not support video.
            </video>""" if not missing else """
            <div class="missing">⚠ Clip not yet generated</div>"""

        cards_html += f"""
        <div class="card" id="card-{scene['id']}">
          <div class="card-header" style="border-color: {color}">
            <span class="role-tag" style="background: {color}22; color: {color}; border: 1px solid {color}44">
              {scene['label']}
            </span>
            <span class="scene-id">{scene['id']}</span>
            <span class="duration">{scene.get('duration', 5)}s</span>
          </div>
          <div class="video-wrap">
            {video_html}
          </div>
          <div class="prompt-preview">
            <strong>Prompt:</strong> {scene['prompt'][:120]}{'…' if len(scene['prompt']) > 120 else ''}
          </div>
          <div class="feedback-row">
            <div class="status-toggle">
              <button class="btn-approve active" onclick="setStatus('{scene['id']}', 'approve', this)">✓ Approve</button>
              <button class="btn-revise" onclick="setStatus('{scene['id']}', 'revise', this)">↺ Revise</button>
            </div>
            <textarea
              id="notes-{scene['id']}"
              class="notes"
              placeholder="Notes for Muffin… (e.g. slower camera, warmer light, more motion)"
              rows="3"
            ></textarea>
          </div>
        </div>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{project_name} — Preview</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    body {{
      background: #0a0a0f;
      color: #e2e8f0;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      padding: 32px 24px;
      min-height: 100vh;
    }}

    header {{
      text-align: center;
      margin-bottom: 40px;
    }}
    header h1 {{
      font-size: 1.6rem;
      font-weight: 700;
      letter-spacing: -0.02em;
      color: #f1f5f9;
    }}
    header p {{
      margin-top: 8px;
      color: #64748b;
      font-size: 0.875rem;
    }}

    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 24px;
      max-width: 1800px;
      margin: 0 auto;
    }}

    .card {{
      background: #13131a;
      border: 1px solid #1e2030;
      border-radius: 12px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: border-color 0.2s;
    }}
    .card:hover {{ border-color: #2d3148; }}

    .card-header {{
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 14px 16px;
      border-bottom: 2px solid #1e2030;
      border-left: 3px solid;
    }}
    .role-tag {{
      font-size: 0.72rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 3px 9px;
      border-radius: 4px;
    }}
    .scene-id {{
      font-size: 0.8rem;
      color: #475569;
      font-family: monospace;
      flex: 1;
    }}
    .duration {{
      font-size: 0.75rem;
      color: #475569;
      background: #1e2030;
      padding: 2px 8px;
      border-radius: 4px;
    }}

    .video-wrap {{
      background: #000;
      aspect-ratio: 16/9;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .video-wrap video {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}
    .missing {{
      color: #f59e0b;
      font-size: 0.85rem;
    }}

    .prompt-preview {{
      padding: 12px 16px;
      font-size: 0.775rem;
      color: #475569;
      line-height: 1.5;
      border-bottom: 1px solid #1e2030;
    }}
    .prompt-preview strong {{ color: #64748b; }}

    .feedback-row {{
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .status-toggle {{
      display: flex;
      gap: 8px;
    }}
    .status-toggle button {{
      flex: 1;
      padding: 7px 0;
      border: 1px solid #1e2030;
      border-radius: 6px;
      background: #0a0a0f;
      color: #64748b;
      font-size: 0.8rem;
      cursor: pointer;
      transition: all 0.15s;
    }}
    .btn-approve.active {{
      background: #05230f;
      border-color: #10b981;
      color: #10b981;
    }}
    .btn-revise.active {{
      background: #230e05;
      border-color: #f97316;
      color: #f97316;
    }}

    .notes {{
      width: 100%;
      background: #0d0d14;
      border: 1px solid #1e2030;
      border-radius: 6px;
      color: #cbd5e1;
      font-size: 0.8rem;
      padding: 10px 12px;
      resize: vertical;
      font-family: inherit;
      line-height: 1.5;
      transition: border-color 0.15s;
    }}
    .notes:focus {{
      outline: none;
      border-color: #6366f1;
    }}
    .notes::placeholder {{ color: #334155; }}

    .actions {{
      max-width: 1800px;
      margin: 32px auto 0;
      display: flex;
      justify-content: flex-end;
      gap: 12px;
    }}
    .btn-copy {{
      background: #6366f1;
      color: #fff;
      border: none;
      padding: 12px 28px;
      border-radius: 8px;
      font-size: 0.9rem;
      font-weight: 600;
      cursor: pointer;
      transition: background 0.15s;
    }}
    .btn-copy:hover {{ background: #4f46e5; }}
    .btn-copy.copied {{
      background: #10b981;
    }}

    .toast {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #10b981;
      color: #fff;
      padding: 12px 20px;
      border-radius: 8px;
      font-size: 0.875rem;
      font-weight: 600;
      opacity: 0;
      transform: translateY(8px);
      transition: all 0.2s;
      pointer-events: none;
    }}
    .toast.show {{
      opacity: 1;
      transform: translateY(0);
    }}
  </style>
</head>
<body>
  <header>
    <h1>🎬 {project_name}</h1>
    <p>Review each clip · Add notes · Hit Copy Feedback · Paste to Muffin</p>
  </header>

  <div class="grid">
    {cards_html}
  </div>

  <div class="actions">
    <button class="btn-copy" onclick="copyFeedback()">📋 Copy Feedback</button>
  </div>

  <div class="toast" id="toast">Feedback copied to clipboard!</div>

  <script>
    const sceneIds = {scene_ids_js};
    const statuses = {{}};

    // Default all to approve
    sceneIds.forEach(id => statuses[id] = 'approve');

    function setStatus(id, action, btn) {{
      statuses[id] = action;
      const card = document.getElementById('card-' + id);
      card.querySelector('.btn-approve').classList.remove('active');
      card.querySelector('.btn-revise').classList.remove('active');
      btn.classList.add('active');
    }}

    function copyFeedback() {{
      const feedback = {{
        scenes: sceneIds.map(id => ({{
          id: id,
          action: statuses[id] || 'approve',
          notes: document.getElementById('notes-' + id).value.trim()
        }}))
      }};

      const json = JSON.stringify(feedback, null, 2);
      navigator.clipboard.writeText(json).then(() => {{
        const btn = document.querySelector('.btn-copy');
        btn.textContent = '✓ Copied!';
        btn.classList.add('copied');
        const toast = document.getElementById('toast');
        toast.classList.add('show');
        setTimeout(() => {{
          btn.textContent = '📋 Copy Feedback';
          btn.classList.remove('copied');
          toast.classList.remove('show');
        }}, 2500);
      }});
    }}
  </script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description="Generate preview.html from storyboard clips")
    parser.add_argument("--storyboard", "-s", required=True, help="Path to storyboard.json")
    parser.add_argument("--no-open", action="store_true", help="Don't auto-open in browser")
    args = parser.parse_args()

    storyboard_path = Path(args.storyboard)
    if not storyboard_path.exists():
        print(f"✗ Storyboard not found: {storyboard_path}")
        sys.exit(1)

    with open(storyboard_path) as f:
        sb = json.load(f)

    project_dir = storyboard_path.parent
    output_dir = project_dir / sb.get("output_dir", "clips")
    preview_path = project_dir / "preview.html"

    html = build_html(sb, project_dir, output_dir)
    preview_path.write_text(html, encoding="utf-8")

    print(f"✅ Preview built: {preview_path}")

    # Count available clips
    available = sum(1 for s in sb["scenes"] if (output_dir / f"{s['id']}.mp4").exists())
    print(f"   Clips ready: {available}/{len(sb['scenes'])}")

    if not args.no_open:
        webbrowser.open(f"file://{preview_path.resolve()}")
        print("   Opened in browser.")

    print(f"\nNext: Review clips → hit 'Copy Feedback' → paste back to Muffin")


if __name__ == "__main__":
    main()
```

### scripts/quota_watcher.sh

```shell
#!/bin/bash
# quota_watcher.sh — Retry apply_feedback until quota clears, then notify Master

SKILL_DIR="$HOME/.openclaw/workspace/skills/video-production"
STORYBOARD="$HOME/Desktop/Muffin/Media/MMM-Ad/storyboard.json"
FEEDBACK="$HOME/Desktop/Muffin/Media/MMM-Ad/feedback.json"
MASTER="+13106509695"

source ~/.zshenv 2>/dev/null

OUTPUT=$("$SKILL_DIR/.venv/bin/python3" "$SKILL_DIR/scripts/apply_feedback.py" \
  --storyboard "$STORYBOARD" \
  --feedback "$FEEDBACK" 2>&1)

EXIT_CODE=$?

# Still rate-limited — exit 1, cron will retry in 30 min
if echo "$OUTPUT" | grep -q "RESOURCE_EXHAUSTED\|429"; then
    echo "[$(date)] Quota still exhausted. Retrying later."
    exit 1
fi

# Success — notify, rebuild preview, disable self
if [ $EXIT_CODE -eq 0 ]; then
    echo "[$(date)] Generation complete."

    # Rebuild preview
    "$SKILL_DIR/.venv/bin/python3" "$SKILL_DIR/scripts/generate_preview.py" \
      --storyboard "$STORYBOARD" --no-open

    # Notify Master via iMessage
    imsg send --to "$MASTER" \
      --text "🎬 MMM clips ready. scene_02 + scene_04 regenerated. Preview rebuilt — open ~/Desktop/Muffin/Media/MMM-Ad/preview.html to review and send next feedback." \
      --service imessage

    # Remove the cron job (self-destruct)
    crontab -l | grep -v "quota_watcher" | crontab -
    echo "[$(date)] Cron removed. Done."
    exit 0
fi

# Other error — log but don't retry forever
echo "[$(date)] Unexpected error: $OUTPUT"
exit 1
```

### scripts/storyboard_template.json

```json
{
  "project": "my-video-project",
  "output_dir": "clips",
  "final_output": "final.mp4",
  "scenes": [
    {
      "id": "scene_01",
      "role": "hook_a",
      "label": "Hook A",
      "order": 1,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "WRITE YOUR HOOK A PROMPT HERE — opening 5 seconds, grabs attention immediately"
    },
    {
      "id": "scene_02",
      "role": "hook_b",
      "label": "Hook B",
      "order": 1,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "WRITE YOUR HOOK B PROMPT HERE — alternative opening, different energy/angle"
    },
    {
      "id": "scene_03",
      "role": "core",
      "label": "Core",
      "order": 2,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "WRITE YOUR CORE PROMPT HERE — middle 5 seconds, shared across all A/B variants"
    },
    {
      "id": "scene_04",
      "role": "cta_a",
      "label": "CTA A",
      "order": 3,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "WRITE YOUR CTA A PROMPT HERE — payoff/closing 5 seconds, variant A"
    },
    {
      "id": "scene_05",
      "role": "cta_b",
      "label": "CTA B",
      "order": 3,
      "duration": 5,
      "aspect_ratio": "16:9",
      "prompt": "WRITE YOUR CTA B PROMPT HERE — payoff/closing 5 seconds, variant B"
    }
  ],

  "_ab_combinations": {
    "video_1": ["scene_01", "scene_03", "scene_04"],
    "video_2": ["scene_02", "scene_03", "scene_04"],
    "video_3": ["scene_01", "scene_03", "scene_05"],
    "video_4": ["scene_02", "scene_03", "scene_05"]
  },

  "_notes": "Edit _ab_combinations to define which clips get stitched for each A/B video. Run batch_generate.py to generate all 5 clips, then generate_preview.py to review."
}
```

### veo3_generator.py

```python
#!/usr/bin/env python3
"""
Veo 3 Generator — Generate video clips via Google Gemini API
Uses: google-genai SDK, model veo-3.1-generate-preview

Usage:
  python3 veo3_generator.py --prompt "your prompt"
  python3 veo3_generator.py --prompt "..." --aspect 16:9 --duration 8
  python3 veo3_generator.py --test
"""

import os
import sys
import time
import argparse
from pathlib import Path

# ── API Key ──────────────────────────────────────────────────────────────────
API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_GENERATIVE_AI_KEY")
if not API_KEY:
    print("✗ Error: GOOGLE_API_KEY not set")
    print("  Add to ~/.zshenv: export GOOGLE_API_KEY='AIza...'")
    sys.exit(1)

from google import genai
from google.genai import types

client = genai.Client(api_key=API_KEY)

# ── Output folder ─────────────────────────────────────────────────────────────
OUTPUT_DIR = Path(__file__).parent / "assets" / "veo_outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ── Model ─────────────────────────────────────────────────────────────────────
MODEL = "veo-3.1-generate-preview"


def test_connection():
    """Quick sanity check — list available models."""
    print(f"🔍 Testing connection (API key: {API_KEY[:20]}...)")
    try:
        models = [m.name for m in client.models.list() if "veo" in m.name.lower()]
        if models:
            print(f"✓ Connected. Veo models available: {models}")
        else:
            print("⚠️  Connected but no Veo models found — may need allowlist/billing")
        return True
    except Exception as e:
        print(f"✗ Connection error: {e}")
        return False


def generate_video(prompt: str, aspect: str = "16:9", duration: int = 8, filename: str = None) -> Path | None:
    """
    Generate a video clip from a text prompt using Veo 3.1.

    Args:
        prompt:   Scene description with camera direction
        aspect:   "16:9" | "9:16" | "1:1"
        duration: Target duration in seconds (model may vary)
        filename: Output filename (auto-generated if None)

    Returns:
        Path to saved .mp4, or None on failure
    """
    print(f"\n📹 Generating clip…")
    print(f"   Model:  {MODEL}")
    print(f"   Aspect: {aspect}")
    print(f"   Prompt: {prompt[:80]}{'…' if len(prompt) > 80 else ''}")

    try:
        operation = client.models.generate_videos(
            model=MODEL,
            prompt=prompt,
            config=types.GenerateVideosConfig(
                aspect_ratio=aspect,
                number_of_videos=1,
                duration_seconds=duration,
                negative_prompt="static scene, no movement, frozen, still image, slideshow, laggy, stuttering",
            ),
        )

        # Poll until done
        print("⏳ Waiting for generation", end="", flush=True)
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)
            print(".", end="", flush=True)
        print()  # newline

        if operation.response and operation.response.generated_videos:
            video = operation.response.generated_videos[0]

            # Build filename
            if filename is None:
                ts = int(time.time())
                filename = f"veo3_{ts}.mp4"
            filepath = OUTPUT_DIR / filename

            # Download video bytes
            video_bytes = client.files.download(file=video.video)
            filepath.write_bytes(video_bytes)

            size_mb = filepath.stat().st_size / (1024 * 1024)
            print(f"✅ Saved: {filepath} ({size_mb:.1f} MB)")
            return filepath

        else:
            print(f"✗ Generation failed: {operation.error or 'No videos in response'}")
            return None

    except Exception as e:
        print(f"✗ Error: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Veo 3.1 video generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 veo3_generator.py --test
  python3 veo3_generator.py --prompt "Cinematic drone shot of LA at golden hour"
  python3 veo3_generator.py --prompt "..." --aspect 9:16 --out portrait.mp4
        """
    )
    parser.add_argument("--prompt", "-p", help="Scene description")
    parser.add_argument("--aspect", "-a", default="16:9",
                        choices=["16:9", "9:16", "1:1"], help="Aspect ratio (default: 16:9)")
    parser.add_argument("--duration", "-d", type=int, default=8,
                        help="Target duration seconds, 4–8 (Gemini API limit)")
    parser.add_argument("--out", "-o", help="Output filename (default: auto)")
    parser.add_argument("--test", action="store_true", help="Test API connection only")

    args = parser.parse_args()

    if args.test:
        test_connection()
        return

    if not args.prompt:
        parser.error("--prompt is required (or use --test)")

    result = generate_video(
        prompt=args.prompt,
        aspect=args.aspect,
        duration=args.duration,
        filename=args.out,
    )
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
```

