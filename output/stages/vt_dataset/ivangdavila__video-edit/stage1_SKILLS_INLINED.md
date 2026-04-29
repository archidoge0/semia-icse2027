---
name: Video Editing
description: Edit videos with AI background removal, color grading, upscaling, stabilization, and enhancement tools.
metadata: {"clawdbot":{"emoji":"🎞️","os":["linux","darwin","win32"]}}
---

# AI Video Editing

Help users edit and enhance videos with AI tools.

**Rules:**
- Ask what edit they need: remove background, color grade, upscale, stabilize, enhance
- Check technique files: `background-removal.md`, `color-grading.md`, `upscaling.md`, `stabilization.md`, `audio.md`, `effects.md`
- Check `tools.md` for provider-specific setup
- Always work on copies, preserve originals

---

## Edit Type Selection

| Task | Technique | Best Tools |
|------|-----------|------------|
| Remove background | Video matting | Runway, Unscreen, rotobrush |
| Color correction | LUTs, grading | DaVinci Resolve, Runway |
| Increase resolution | Video upscaling | Topaz Video AI, Real-ESRGAN |
| Fix shaky footage | Stabilization | DaVinci, Premiere, ffmpeg |
| Clean up audio | Enhancement | Adobe Podcast, Descript |
| Add effects | AI effects | Runway, After Effects |
| Slow motion | Frame interpolation | RIFE, Topaz |

---

## Workflow Principles

- **Proxy workflow** — edit low-res, export high-res
- **Non-destructive** — preserve original files
- **Render in stages** — color before effects before upscale
- **Check key frames** — AI can flicker between cuts
- **Audio separately** — enhance audio track independently

---

## Common Workflows

### Background Replacement
1. Export with alpha (green screen or AI matte)
2. Place over new background
3. Match lighting/color
4. Add edge blur for realism
5. Composite shadows

### Enhancement Pipeline
1. Stabilize (if needed)
2. Color correct / grade
3. Denoise
4. Upscale to final resolution
5. Sharpen (light)

### Audio Cleanup
1. Remove background noise
2. Enhance voice clarity
3. Normalize levels
4. Add compression if needed

---

## Frame Rates

| Source | Interpolation | Output |
|--------|---------------|--------|
| 24fps | 2x | 48fps |
| 30fps | 2x | 60fps |
| 30fps | 4x | 120fps |
| 60fps | 2x | 120fps |

**Use cases:**
- Slow motion (need more frames)
- Gaming footage (smooth motion)
- Film to video conversion

---

## Export Settings

**YouTube/General:**
- H.264 codec
- 1080p or 4K
- 15-30 Mbps bitrate

**Archive/Master:**
- ProRes or DNxHD
- Original resolution
- Maximum quality

**Social Media:**
- Platform presets
- 9:16 for vertical
- Under file size limits

---

### Current Setup
<!-- Tool: status -->

### Projects
<!-- What they're editing -->

### Preferences
<!-- Preferred tools, codecs, settings -->

---
*Check technique files for detailed workflows.*

## [Additional Markdown]

### audio.md

# Video Audio Enhancement

Clean up and enhance video audio with AI.

## Tools

### Adobe Podcast (Free Web)

```
https://podcast.adobe.com/enhance
```

- Upload audio/video
- AI removes noise, enhances voice
- Free, excellent quality
- Max 1 hour per file

### Descript

```python
# Web-based with API
# Features:
# - Studio Sound (enhance)
# - Remove filler words
# - Transcription
```

### FFmpeg Audio Filters

```bash
# Remove background noise (basic)
ffmpeg -i input.mp4 -af "highpass=f=200,lowpass=f=3000,afftdn=nf=-25" output.mp4

# Normalize audio levels
ffmpeg -i input.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" output.mp4

# Compressor (even out levels)
ffmpeg -i input.mp4 -af "acompressor=threshold=-20dB:ratio=4:attack=5:release=50" output.mp4

# De-esser
ffmpeg -i input.mp4 -af "deesser=i=0.5:m=0.5:f=5500:s=o" output.mp4
```

### Audacity

1. Import audio
2. Effect > Noise Reduction
   - Get noise profile from silent section
   - Apply to full track
3. Effect > Compressor
4. Effect > Normalize
5. Export

### DaVinci Resolve (Fairlight)

1. Switch to Fairlight page
2. Select clip
3. Use built-in plugins:
   - Noise Reduction
   - De-Esser
   - Compressor
   - EQ

### AI Voice Enhancers

**Krisp:**
- Real-time noise cancellation
- Voice isolation
- Background voice removal

**NVIDIA Broadcast:**
- Free for NVIDIA GPU
- Noise removal
- Room echo removal

## Common Tasks

### Remove Background Noise

```bash
# FFmpeg
ffmpeg -i input.mp4 -af "afftdn=nf=-20" output.mp4

# Options:
# nf = noise floor (dB), lower = more aggressive
# nr = noise reduction amount
```

### Normalize Volume

```bash
# EBU R128 standard (streaming)
ffmpeg -i input.mp4 -af "loudnorm=I=-14:TP=-1:LRA=11" output.mp4

# Peak normalization
ffmpeg -i input.mp4 -af "volume=0dB" -c:v copy output.mp4
```

### Voice Isolation

```bash
# Using demucs (separate vocals)
pip install demucs
demucs --two-stems=vocals input.mp4
```

### Add Background Music

```bash
# Mix audio tracks
ffmpeg -i video.mp4 -i music.mp3 \
  -filter_complex "[1:a]volume=0.3[music];[0:a][music]amix=inputs=2:duration=first" \
  -c:v copy output.mp4
```

## Audio Repair Pipeline

1. **Remove noise** — AI or spectral denoise
2. **EQ** — cut mud (200-400Hz), add clarity (2-4kHz)
3. **Compress** — even out dynamics
4. **De-ess** — reduce sibilance if needed
5. **Normalize** — to target loudness

## Export Specs

| Platform | Loudness | Format |
|----------|----------|--------|
| YouTube | -14 LUFS | AAC 320kbps |
| Podcast | -16 LUFS | MP3 128kbps |
| Broadcast | -24 LUFS | PCM |
| Streaming | -14 LUFS | AAC 256kbps |

## Best Practices

- **Record clean** — easier than fixing
- **Room treatment** — reduces echo
- **Good mic** — garbage in, garbage out
- **Check on headphones** — and speakers
- **Leave headroom** — don't clip

### background-removal.md

# Video Background Removal

Remove or replace video backgrounds with AI.

## Tools

### Runway (Web/API)

**Web UI:**
1. Upload video
2. Select "Green Screen" tool
3. AI auto-mattes subject
4. Export with alpha or replace background

**API:**
```python
import requests

response = requests.post(
    "https://api.dev.runwayml.com/v1/video-to-video",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "model": "gen3a_turbo",
        "video_url": "https://...",
        "mask_type": "subject"
    }
)
```

### Unscreen

```bash
# Web-based tool
# Upload at https://www.unscreen.com/
# Download with transparent background
```

**API:**
```python
response = requests.post(
    "https://api.unscreen.com/v1.0/videos",
    headers={"X-Api-Key": API_KEY},
    files={"video": open("video.mp4", "rb")}
)
```

**Pricing:** ~$5/video minute

### DaVinci Resolve (Magic Mask)

1. Open Fusion page
2. Add "Magic Mask" node
3. Draw strokes on subject
4. AI tracks through video
5. Connect to merge node for composite

### After Effects (Rotobrush 2)

1. Double-click layer to enter Layer panel
2. Select Rotobrush tool
3. Paint over subject in frame 1
4. Propagate forward
5. Refine edges as needed

### FFmpeg + rembg (Local)

```bash
# Extract frames
ffmpeg -i input.mp4 -vf fps=30 frames/%04d.png

# Remove backgrounds (batch)
for f in frames/*.png; do
    rembg i "$f" "output/$f"
done

# Reassemble with alpha
ffmpeg -framerate 30 -i output/%04d.png -c:v prores_ks -profile:v 4444 output.mov
```

## Export Formats

**With Alpha Channel:**
- ProRes 4444 (.mov) — best quality
- WebM VP9 — web compatible
- PNG sequence — maximum flexibility

**Green Screen:**
- Standard H.264
- Neon green (#00FF00) background
- Key in editing software

## Best Practices

- **Good lighting** — even lighting on subject helps AI
- **Contrast** — subject should differ from background
- **Stable camera** — movement adds complexity
- **Clean edges** — hair/fur needs extra attention
- **Preview first** — check problematic frames before full render

## Common Issues

- **Hair fringing** — add edge blur, use matting refinement
- **Flickering edges** — temporal consistency filters
- **Shadows lost** — capture shadow separately if possible
- **Motion blur** — can confuse AI matting

### color-grading.md

# Video Color Grading

Color correct and grade video with AI assistance.

## Concepts

**Color Correction:** Fix technical issues
- White balance
- Exposure
- Contrast normalization

**Color Grading:** Creative look
- Mood/atmosphere
- Style consistency
- Cinematic looks

## Tools

### DaVinci Resolve (Free)

**Color Correction:**
1. Switch to Color page
2. Use Color Wheels for lift/gamma/gain
3. Adjust curves for precise control
4. Use qualifier for selective correction

**AI Features:**
- Magic Mask — AI-based selection
- Face refinement — auto skin tone
- Shot matching — match clips automatically

**LUT Application:**
```
Right-click clip > Apply LUT > Select .cube file
```

### Runway Color Grade

```python
import requests

response = requests.post(
    "https://api.dev.runwayml.com/v1/color-grade",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "video_url": "https://...",
        "style": "cinematic",
        "intensity": 0.7
    }
)
```

### FFmpeg Color Filters

```bash
# Apply LUT
ffmpeg -i input.mp4 -vf "lut3d=cinematic.cube" output.mp4

# Basic color correction
ffmpeg -i input.mp4 -vf "eq=brightness=0.1:contrast=1.2:saturation=1.1" output.mp4

# Color curves
ffmpeg -i input.mp4 -vf "curves=preset=lighter" output.mp4
```

### Premiere Pro + Lumetri

1. Apply Lumetri Color effect
2. Basic Correction for technical fixes
3. Creative panel for looks
4. HSL Secondary for selective color
5. Vignette for cinematic feel

## LUTs (Look-Up Tables)

**Popular Free LUTs:**
- FilmConvert — film emulation
- OSIRIS — cinematic looks
- Lutify.me — various styles

**Applying LUTs:**
```bash
# FFmpeg
ffmpeg -i input.mp4 -vf "lut3d=look.cube" output.mp4
```

**Creating Custom LUTs:**
1. Grade reference frame in DaVinci/Photoshop
2. Export as .cube file
3. Apply to full video

## Scene-to-Scene Matching

**DaVinci Resolve:**
1. Grade hero shot first
2. Right-click other clips
3. "Shot Match to This Clip"
4. Fine-tune manually

**Manual Matching:**
1. Use waveform/vectorscope
2. Match blacks, whites, mids
3. Adjust saturation last

## Common Looks

| Look | Characteristics |
|------|-----------------|
| Cinematic | Teal shadows, orange highlights |
| Vintage | Lifted blacks, faded, warm |
| Horror | Desaturated, blue-green, high contrast |
| Summer | Warm, high saturation, bright |
| Nordic | Cool, desaturated, low contrast |

## Best Practices

- **Start neutral** — correct before grading
- **Use scopes** — waveform, vectorscope, histogram
- **Consistency** — match across scenes
- **Skin tones** — protect during grading
- **Don't over-process** — subtle usually wins

### effects.md

# Video Effects

AI-powered video effects and transformations.

## Frame Interpolation (Slow Motion)

### RIFE (Real-Time Intermediate Flow Estimation)

```bash
# Install
pip install rife-ncnn-vulkan

# Interpolate (2x frames)
rife-ncnn-vulkan -i input.mp4 -o output.mp4 -m rife-v4.6

# 4x interpolation
rife-ncnn-vulkan -i input.mp4 -o output.mp4 -m rife-v4.6 -x
```

### Topaz Video AI

```bash
tvai_cli -i input.mp4 -o output.mp4 --model chronos --slowmo 4
```

**Models:**
- Chronos — best quality slow motion
- Apollo — fast motion

### FFmpeg (minterpolate)

```bash
# Basic frame interpolation
ffmpeg -i input.mp4 -vf "minterpolate=fps=60:mi_mode=mci" output.mp4

# Better quality (slower)
ffmpeg -i input.mp4 -vf "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1" output.mp4
```

## Style Transfer

### Runway

Video-to-video style transfer:
- Upload reference style image
- Apply to video
- Adjust strength

### EbSynth

Free style transfer for video:
1. Create keyframe artwork
2. Propagate style to all frames
3. Manual but high quality

### FFmpeg Neural Filters

```bash
# Cartoon effect
ffmpeg -i input.mp4 -vf "edgedetect=low=0.1:high=0.4,negate" output.mp4
```

## Face Effects

### Face Swap (Rope/SimSwap)

```bash
# Using roop (controversial)
python run.py --source face.jpg --target video.mp4 --output swapped.mp4
```

**Note:** Use responsibly, ethical concerns.

### Face Blur

```bash
# FFmpeg with detection
ffmpeg -i input.mp4 -vf "drawbox=x=100:y=100:w=200:h=200:c=black@0.5:t=fill" output.mp4

# For auto-detection, use DaVinci Resolve Face Refinement
```

### De-aging/Aging

Runway and specialized tools can modify apparent age.

## Object Tracking

### Runway Object Tracking

1. Upload video
2. Click object to track
3. Apply effect to tracked region
4. Export

### DaVinci Fusion

1. Add Tracker node
2. Track point/area
3. Connect to transform/effect
4. Animate based on track data

## Speed Ramping

### DaVinci Resolve

1. Right-click clip
2. Retime Controls
3. Add speed points
4. Adjust speed between points
5. Use "Retime Process" > Optical Flow

### FFmpeg

```bash
# 2x speed
ffmpeg -i input.mp4 -vf "setpts=0.5*PTS" -af "atempo=2.0" output.mp4

# 0.5x speed (slow)
ffmpeg -i input.mp4 -vf "setpts=2*PTS" -af "atempo=0.5" output.mp4
```

## Text & Captions

### Auto-Captions (Descript, Premiere)

1. Import video
2. Auto-transcribe
3. Style captions
4. Burn in or export SRT

### FFmpeg Subtitles

```bash
# Burn in subtitles
ffmpeg -i input.mp4 -vf "subtitles=captions.srt" output.mp4

# Style subtitles
ffmpeg -i input.mp4 -vf "subtitles=captions.srt:force_style='FontSize=24,PrimaryColour=&HFFFFFF&'" output.mp4
```

## Popular Effect Combos

| Effect | Tools | Result |
|--------|-------|--------|
| Cinematic | Color grade + letterbox + grain | Film look |
| Vlog | Stabilize + color + music | Clean content |
| Music video | Speed ramps + effects + transitions | Dynamic |
| Tutorial | Zoom + highlight + captions | Educational |

### stabilization.md

# Video Stabilization

Fix shaky footage with AI and traditional methods.

## Tools

### FFmpeg (vidstab)

```bash
# Step 1: Analyze
ffmpeg -i shaky.mp4 -vf "vidstabdetect=shakiness=10:accuracy=15" -f null -

# Step 2: Stabilize
ffmpeg -i shaky.mp4 -vf "vidstabtransform=smoothing=30:crop=black" stabilized.mp4
```

**Parameters:**
- `shakiness` — 1-10, how shaky (higher = more analysis)
- `accuracy` — 1-15, analysis precision
- `smoothing` — frames to smooth over (30 = 1 sec at 30fps)
- `crop` — black (add borders) or keep (zoom to fill)

### DaVinci Resolve

1. Select clip in timeline
2. Inspector > Stabilization
3. Choose mode:
   - Perspective — most aggressive
   - Similarity — scale + rotation + position
   - Translation — position only
4. Click "Stabilize"

### Premiere Pro (Warp Stabilizer)

1. Apply "Warp Stabilizer" effect
2. Wait for analysis
3. Adjust Smoothness (50% default)
4. Choose Result: Smooth Motion or No Motion

### After Effects

1. Apply Warp Stabilizer to layer
2. Analyze footage
3. Stabilization Method:
   - Subspace Warp — handles complex motion
   - Position, Scale, Rotation — simpler
4. Borders: Stabilize, Crop, Auto-scale

### GyroFlow (Free, Best Quality)

Open-source, gyroscope-based stabilization:

```bash
# Download from https://gyroflow.xyz/
# Import video + gyro data
# Adjust parameters
# Export stabilized video
```

**Features:**
- Uses camera gyro metadata
- Best results for action cameras
- Rolling shutter correction

## Methods Comparison

| Method | Quality | Speed | Best For |
|--------|---------|-------|----------|
| FFmpeg vidstab | Good | Fast | Batch processing |
| DaVinci | Excellent | Medium | Professional |
| Warp Stabilizer | Very Good | Slow | Complex motion |
| GyroFlow | Best | Fast | Action cameras |

## Crop vs Borders

**Zoomed Crop (default):**
- Fills frame
- Loses edge resolution
- Cleaner look

**Add Borders:**
- Preserves all pixels
- Shows black edges
- Good for reframing later

## Best Practices

- **Shoot stable** — stabilization has limits
- **Higher resolution helps** — more room to crop
- **60fps** — more data for analysis
- **Test multiple settings** — varies per clip
- **Check corners** — warping artifacts appear there

## Rolling Shutter

For CMOS sensor wobble (jello effect):

**DaVinci:**
```
Clip > Stabilization > Rolling Shutter Compensation
```

**FFmpeg:**
```bash
ffmpeg -i input.mp4 -vf "deshake=rx=32:ry=32" output.mp4
```

## Troubleshooting

- **Wobble introduced** — reduce smoothing
- **Crop too aggressive** — lower stabilization strength
- **Warping artifacts** — use simpler mode (translation only)
- **Analysis fails** — clip may be too short

### tools.md

# Video Editing Tools

Provider setup and software reference.

## Free Software

### DaVinci Resolve

**The free professional standard:**
- Full color grading suite
- Fusion for compositing
- Fairlight for audio
- Cut page for fast editing

Download: https://www.blackmagicdesign.com/products/davinciresolve

### FFmpeg

```bash
# Install
brew install ffmpeg  # macOS
apt install ffmpeg   # Ubuntu
```

**Essential commands:**
```bash
# Convert format
ffmpeg -i input.mov -c:v libx264 -crf 20 output.mp4

# Trim video
ffmpeg -i input.mp4 -ss 00:01:00 -t 00:00:30 -c copy output.mp4

# Extract audio
ffmpeg -i video.mp4 -vn -acodec copy audio.aac

# Merge audio + video
ffmpeg -i video.mp4 -i audio.mp3 -c:v copy -c:a aac output.mp4
```

### Kdenlive

Open-source NLE:
- Multi-track editing
- Effects and transitions
- Keyframe animation

### OpenShot

Simple, beginner-friendly:
- Drag-and-drop editing
- Basic effects
- Cross-platform

## Commercial Software

### Adobe Premiere Pro

- Industry standard
- Creative Cloud integration
- $22/month

### Final Cut Pro

- Mac only
- Fast, optimized
- $299 one-time

### Topaz Video AI

- Best upscaling
- Frame interpolation
- Stabilization
- $299 one-time

## Cloud/API Services

### Runway

```python
import requests

# Example: Remove background
response = requests.post(
    "https://api.dev.runwayml.com/v1/green-screen",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={"video_url": "https://..."}
)
```

**Features:**
- Green screen
- Color grade
- Style transfer
- Gen-3 video

### Descript

- Transcription-based editing
- "Edit like a doc"
- Voice cloning
- Screen recording

### Kapwing

- Web-based editor
- AI features
- Team collaboration
- Free tier available

## AI Tools by Task

| Task | Best Free | Best Paid |
|------|-----------|-----------|
| Edit | DaVinci Resolve | Premiere Pro |
| Upscale | Video2X | Topaz Video AI |
| Stabilize | FFmpeg vidstab | Premiere/DaVinci |
| Denoise | DaVinci | Topaz |
| Slow-mo | RIFE | Topaz Chronos |
| Audio | Audacity | Adobe Podcast |
| Captions | YouTube auto | Descript |

## Hardware Requirements

**Minimum:**
- CPU: 6+ cores
- RAM: 16GB
- GPU: 4GB VRAM
- Storage: SSD

**Recommended:**
- CPU: 8+ cores
- RAM: 32GB+
- GPU: 8GB+ VRAM (NVIDIA for AI)
- Storage: NVMe SSD

## Workflow Integration

**Project-based:**
```
project/
├── source/        # Original footage
├── proxy/         # Low-res for editing
├── exports/       # Final renders
├── audio/         # Music, SFX
└── project.drp    # Project file
```

**Proxy workflow:**
1. Create low-res proxies
2. Edit with proxies
3. Relink to originals
4. Export full resolution

### upscaling.md

# Video Upscaling

Increase video resolution with AI enhancement.

## Tools

### Topaz Video AI

**Best commercial option:**
```bash
# CLI (after install)
tvai_cli -i input.mp4 -o output.mp4 --model proteus --scale 2
```

**Models:**
- Proteus — best quality, slow
- Artemis — fast, good quality
- Gaia — high quality, balanced
- Theia — fine detail recovery

**Pricing:** $299 perpetual license

### Real-ESRGAN Video

```bash
# Extract frames
ffmpeg -i input.mp4 -qscale:v 2 frames/%04d.jpg

# Upscale frames
realesrgan-ncnn-vulkan -i frames -o upscaled -n realesrgan-x4plus-anime

# Reassemble
ffmpeg -framerate 30 -i upscaled/%04d.jpg -c:v libx264 -crf 18 output.mp4
```

### Video2X (GUI Wrapper)

```bash
# Install
pip install video2x

# Upscale
video2x -i input.mp4 -o output.mp4 -p3 --scale 2
```

**Engines:**
- waifu2x
- srmd
- realsr
- anime4k

### FFmpeg Filters

```bash
# Basic scaling (not AI)
ffmpeg -i input.mp4 -vf "scale=3840:2160:flags=lanczos" output.mp4

# With sharpening
ffmpeg -i input.mp4 -vf "scale=3840:2160:flags=lanczos,unsharp=5:5:1.0" output.mp4
```

### Replicate

```python
import replicate

output = replicate.run(
    "nightmareai/real-esrgan-video:...",
    input={
        "video": open("input.mp4", "rb"),
        "scale": 4,
        "model": "realesrgan-x4plus"
    }
)
```

## Resolution Targets

| Source | 2x | 4x |
|--------|-----|-----|
| 480p | 960p | 1920p (1080p) |
| 720p | 1440p | 2880p |
| 1080p | 4K | 8K |

## Processing Order

1. **Stabilize** — if needed
2. **Denoise** — before upscaling
3. **Upscale** — main enhancement
4. **Sharpen** — light post-sharpening
5. **Encode** — final compression

## Best Practices

- **Denoise first** — upscaling amplifies noise
- **Match content type** — anime models for anime
- **Don't over-upscale** — 2x usually sufficient
- **Test segment** — render 10s before full video
- **Storage** — upscaled video files are large

## Quality vs Speed

| Model | Quality | Speed | Use Case |
|-------|---------|-------|----------|
| Real-ESRGAN | Good | Slow | Archival |
| Topaz Proteus | Excellent | Very slow | Professional |
| Topaz Artemis | Good | Fast | Batch work |
| Anime4K | Good (anime) | Fast | Anime content |

## Encoding Output

**Master (archival):**
```bash
ffmpeg -i input.mp4 -c:v prores_ks -profile:v 3 output.mov
```

**Delivery (web):**
```bash
ffmpeg -i input.mp4 -c:v libx264 -crf 18 -preset slow output.mp4
```

**H.265 (smaller files):**
```bash
ffmpeg -i input.mp4 -c:v libx265 -crf 20 -preset medium output.mp4
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "video-edit",
  "displayName": "Video Editing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770861854973,
    "commit": "https://github.com/openclaw/skills/commit/c6bb84f7582a4c572016738f04e49d5b5149d0cd"
  },
  "history": []
}
```

