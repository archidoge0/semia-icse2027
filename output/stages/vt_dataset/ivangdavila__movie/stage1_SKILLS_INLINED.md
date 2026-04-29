---
name: Movie
description: Create films with AI video generation by managing scripts, prompts, consistency, and production workflows from concept to final cut.
---

## Core Workflow

Every film follows: Script → Breakdown → Generation → Assembly → Polish.

Before generating ANY video, establish:
1. **Style bible** — Visual language, color palette, lighting, grain
2. **Character sheets** — Reference images from multiple angles
3. **Shot list** — Scene-by-scene with framing, duration, transitions

## Project Structure

```
~/movies/<project>/
├── script.md           # Source screenplay or treatment
├── style-bible.md      # Visual rules, references, palette
├── characters/         # Reference images per character
├── shots/              # Generated clips organized by scene
├── timeline.md         # Edit assembly order
└── status.md           # What's done, what needs work
```

## Generation Checklist

Before each shot generation:
- [ ] Character reference images attached
- [ ] Style keywords locked (from style-bible)
- [ ] Previous shot reviewed for continuity
- [ ] Tool selected based on shot type (see `tools.md`)

After generation:
- [ ] Check character consistency vs reference
- [ ] Check lighting/color matches scene
- [ ] Log prompt + result in shots folder
- [ ] Flag continuity issues for re-generation

## Quick Reference

| Need | Load |
|------|------|
| Breaking down scripts into shots | `preproduction.md` |
| Writing effective prompts by tool | `generation.md` |
| Editing, color matching, sound | `postproduction.md` |
| Which API/tool for which shot | `tools.md` |
| Commercial: versions, formats, localization | `commercial.md` |
| Experimental: audio-sync, style morphing | `experimental.md` |

## Critical Rules

1. **Consistency over speed** — Better to re-generate than break character continuity
2. **Log everything** — Every prompt, every iteration, what worked/failed
3. **Tool routing matters** — Seedance for motion, Kling for duration, Runway for style
4. **Start rough** — Animatics first, polish approved shots only
5. **Project scope** — 2-hour film = hundreds of shots. Plan iterations.

## [Additional Markdown]

### commercial.md

# Commercial Production — Ads, Corporate, Branded Content

## Brand Consistency

### Brand Kit Setup
Before any generation, document:
```markdown
## Brand: [Client Name]

### Colors
- Primary: #HEX
- Secondary: #HEX
- Accent: #HEX

### Typography
- Headlines: [Font Name]
- Body: [Font Name]

### Logo
- Clear space: [X]px minimum
- Position: [standard placement]
- Animation: [approved animation style]

### Visual Style
- Photography style: [description]
- Lighting: [warm/cool/neutral]
- Mood: [professional/playful/bold]
```

### Style Lock
Save approved visual parameters as reusable preset:
- Color grading LUT
- Motion graphics tempo
- Transition style
- Text animation patterns

## Version Generation

### A/B Testing Workflow
Generate matched pairs varying ONE element:
1. Same video, different CTA
2. Same video, different opening hook
3. Same video, different end card

### Batch Variations
From one approved concept:
```
Base concept: Product hero shot with tagline
├── Version A: "Save 20%" CTA
├── Version B: "Limited Time" CTA
├── Version C: "Shop Now" CTA
└── Version D: No CTA (awareness)
```

### Duration Cuts
From one master:
- :06 (bumper)
- :15 (pre-roll)
- :30 (standard)
- :60 (full story)

Each cut needs different pacing, not just trimming.

## Multi-Format Export

### Platform Specifications

| Platform | Aspect | Resolution | Max Duration |
|----------|--------|------------|--------------|
| YouTube | 16:9 | 1920x1080 | No limit |
| TikTok/Reels | 9:16 | 1080x1920 | 60s-3min |
| Instagram Feed | 1:1 | 1080x1080 | 60s |
| Instagram Story | 9:16 | 1080x1920 | 15s per card |
| LinkedIn | 16:9 | 1920x1080 | 10min |
| CTV/OTT | 16:9 | 1920x1080+ | 15-30s |

### Smart Reframing
When converting 16:9 to 9:16:
- Identify key subject
- Crop to follow subject
- May need to regenerate for optimal framing

```bash
# Center crop to vertical
ffmpeg -i horizontal.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4

# With subject tracking (if available)
# Use AI reframe tools or manual keyframing
```

## Localization

### Text Overlays
Maintain separate text layers:
```
base_video.mp4 (no text)
├── english_supers.mp4
├── spanish_supers.mp4
├── french_supers.mp4
└── german_supers.mp4
```

### Voiceover Workflow
1. Export video with M&E (music and effects) only
2. Record VO in target language
3. Combine: `ffmpeg -i video_me.mp4 -i vo_spanish.mp3 -map 0:v -map 1:a output.mp4`

### Cultural Adaptation Flags
Before international rollout, check:
- Hand gestures (meanings vary)
- Color associations
- Text direction (RTL languages)
- Local regulations (alcohol, gambling, etc.)

## Client Approval Workflow

### Animatic Stage
1. Generate rough frames (fast, cheap)
2. Present for concept approval
3. Get sign-off before full generation

### Revision Tracking
```
project/
├── v1_concept/
├── v2_client_feedback/
├── v3_final_approved/
└── changes.md (log of all revisions)
```

### Checkpoint Gates
- [ ] Concept approved
- [ ] Storyboard approved
- [ ] Animatic approved
- [ ] First cut approved
- [ ] Final cut approved
- [ ] Deliverables approved

## Legal Considerations

- No AI-generated people resembling real individuals without consent
- Clear rights to music/sound
- Brand guidelines compliance verified
- Disclosure of AI usage if required by platform/region

### experimental.md

# Experimental Video — Artistic, Abstract, Music-Driven

## Audio-Visual Synthesis

### Beat-Reactive Generation
Analyze audio and sync visuals to:
- **Transients** — Hard cuts on drum hits
- **Bass** — Scale/pulse effects, color shifts
- **Melody** — Movement direction, subject changes
- **Dynamics** — Intensity of effects

### Workflow
1. Extract audio waveform/spectrum
2. Mark beat timestamps
3. Generate clips timed to sections
4. Cut on beat for final edit

```bash
# Extract audio for analysis
ffmpeg -i music.mp3 -af "showwaves=s=1920x200:mode=line" waveform.mp4

# Cut video on specific timestamps
ffmpeg -i input.mp4 -ss 00:00:02.350 -t 00:00:01.200 beat_cut.mp4
```

### Musical Structure Awareness
Map visual intensity to song structure:
| Section | Visual Treatment |
|---------|-----------------|
| Intro | Slow build, establishing |
| Verse | Moderate energy, narrative |
| Pre-chorus | Rising tension |
| Chorus | Peak energy, maximum motion |
| Bridge | Contrast, calm or shift |
| Drop | Explosive, all elements |
| Outro | Fade, resolve |

## Style Manipulation

### Continuous Style Interpolation
Morph between styles over time:
```
00:00 - Van Gogh impressionist
00:10 - Transition begins
00:15 - Kandinsky abstract
00:25 - Transition begins
00:30 - Cyberpunk neon
```

Use keyframes with style keywords, generate transitions.

### Texture Blending
Combine incompatible materials:
- "flesh merging with marble, liquid chrome veins, static interference"
- "water surface with circuit board patterns, bioluminescent"
- "silk fabric dissolving into smoke, firefly particles"

### Glitch Aesthetics
Intentional digital artifacts:
- **Datamosh** — Frame blending artifacts
- **Pixel sorting** — Organized chaos
- **Compression artifacts** — Block noise
- **Chromatic aberration** — RGB split
- **Scan lines** — CRT/VHS effects

```bash
# VHS effect
ffmpeg -i input.mp4 -vf "noise=alls=20:allf=t+u,chromashift=cbh=3:crh=-3" vhs.mp4

# Add scan lines
ffmpeg -i input.mp4 -vf "drawgrid=w=0:h=2:c=black@0.1" scanlines.mp4
```

## Conceptual & Non-Linear

### Semantic Morphing
Transform concepts visually:
```
Frame 1: "isolation" — single figure, vast empty space
Frame 2: "connection" — figures approaching, warmth
Frame 3: "dissolution" — figures merging, boundaries blur
```

Generate each as still or clip, transition between.

### Dream Logic Transitions
Instead of physical continuity:
- Match emotion, not location
- Visual rhymes (shape A to shape B)
- Symbolic links (blood red → rose petal → sunset)
- Time non-linearity (future echoes, past ghosts)

### Visual Poetry Mode
Interpret text as metaphor:
```
Text: "The weight of unspoken words"
Visual: Figure with letters falling like rain, crushing flowers
NOT: Person with speech bubble
```

## Generative Approaches

### Infinite Loops
Create seamless, endless content:
- Zoom fractals
- Infinite hallway/tunnel
- Repeating pattern evolution

```bash
# Create seamless loop (last frame = first frame)
ffmpeg -i input.mp4 -filter_complex "[0]reverse[r];[0][r]concat" loop.mp4
```

### Emergent Patterns
Define rules, let system generate:
- "Particles attracted to red, repelled by blue"
- "Shapes grow toward light, decay in shadow"
- "Motion follows music frequency bands"

### Controlled Randomness
Add chaos with boundaries:
```
Base: Fixed composition
Chaos layer: Random particle movement (intensity: 30%)
Result: Organic feel, still coherent
```

## Temporal Manipulation

### Time Sculpting
- **Loops within loops** — Nested repetition
- **Reverse causality** — Effect before cause
- **Temporal echoes** — Ghosts of past/future frames
- **Speed ramping** — Extreme slow-mo to fast-forward

### Multi-Timeline Compositing
Layer different time streams:
```
Layer 1: Present action, normal speed
Layer 2: Memory fragments, slow, desaturated
Layer 3: Future flashes, fast, high contrast
Composite: All visible simultaneously
```

## Synesthetic Mapping

### Sound to Color
| Frequency | Color |
|-----------|-------|
| Sub-bass (<60Hz) | Deep purple/black |
| Bass (60-250Hz) | Red/orange |
| Low-mid (250-500Hz) | Orange/yellow |
| Mid (500-2kHz) | Green/cyan |
| High-mid (2-4kHz) | Blue |
| High (>4kHz) | White/silver |

### Sound to Texture
| Sound Character | Texture |
|-----------------|---------|
| Smooth sine | Liquid, glass |
| Harsh distortion | Fracture, static |
| Reverb/space | Fog, particles |
| Staccato | Sharp edges, fragments |

### generation.md

# Generation — Prompt Engineering for Video

## Prompt Structure

Every generation prompt needs:

```
[SHOT TYPE] [SUBJECT/ACTION] [ENVIRONMENT].
[LIGHTING]. [CAMERA MOVEMENT].
[STYLE KEYWORDS]. [DURATION].
```

Example:
```
Medium shot of a woman in a red coat walking through rain.
Neon reflections on wet pavement, night city.
Slow tracking shot following from behind.
Cinematic, 35mm film grain, moody, Blade Runner style. 5 seconds.
```

## Shot Type Keywords

| Type | Keywords | When to Use |
|------|----------|-------------|
| Extreme wide | aerial, drone, landscape, establishing | Opening scenes, location setup |
| Wide | full body, environment visible | Group shots, blocking |
| Medium | waist up, two-shot | Dialogue, interactions |
| Close-up | face, head and shoulders | Emotion, reaction |
| Extreme close-up | eyes, hands, detail | Tension, emphasis |
| Over-the-shoulder | OTS, conversation | Dialogue alternating |
| POV | first person, subjective | Immersion, action |

## Camera Movement Keywords

- **Static** — locked off, tripod, no movement
- **Pan** — horizontal sweep, follow action
- **Tilt** — vertical movement, reveal
- **Dolly/Track** — lateral movement, parallel to subject
- **Push in** — move toward subject, intensify
- **Pull out** — move away, reveal context
- **Crane** — vertical + horizontal, epic
- **Handheld** — organic shake, documentary feel
- **Steadicam** — smooth follow, walk-and-talk

## Character Consistency Techniques

### Reference Image Anchoring
Always include character reference in the prompt or as image input:
- Front-facing headshot
- Full body reference
- Costume for this scene

### Consistency Keywords
```
same character as reference, consistent appearance,
matching [hair color], wearing [costume description],
[distinguishing feature] visible
```

### When Characters Break
If a character looks different:
1. Regenerate with stronger reference emphasis
2. Try different seed/variation
3. Use image-to-video with a correct still as input
4. Accept and fix with face-swap as last resort

## Style Consistency

Lock these in your style bible and repeat in EVERY prompt:
- Color palette keywords
- Film stock reference (35mm, 16mm, digital)
- Era/decade aesthetic
- Specific director/film references
- Grain/texture level

## Tool-Specific Syntax

### Seedance 2.0
- Excels with action verbs
- Specify motion intensity: "gentle sway" vs "explosive movement"
- Works well with dance/choreography descriptions

### Kling 3.0
- Strong lip sync capability
- Include dialogue in prompt for better mouth movement
- Good with cultural/regional styles

### Runway Gen-4
- Motion brush: specify areas of movement
- Style reference: upload reference image
- Camera control: explicit movement paths

### Sora
- Natural language descriptions work best
- Can handle longer, more complex prompts
- Physics-aware: describe weight, momentum

## Iteration Workflow

1. **First pass:** Generate with full prompt, assess overall
2. **Refine:** Adjust specific failing elements
3. **Polish:** Fine-tune timing, framing
4. **Variations:** Generate 3-5 options of final
5. **Select:** Choose best, log what worked

## Common Failures & Fixes

| Problem | Likely Cause | Fix |
|---------|--------------|-----|
| Wrong character | Missing/weak reference | Add image reference, strengthen description |
| Lighting doesn't match | Style drift | Repeat lighting keywords more prominently |
| Motion too fast/slow | Duration mismatch | Adjust duration, describe pace explicitly |
| Unwanted elements | Ambiguous prompt | Be more specific, add negative keywords |
| Style inconsistent | Varied prompts | Create prompt template, copy exactly |

### postproduction.md

# Post-Production — Assembly, Color, Sound

## Edit Assembly

### Timeline Organization
```
Scene 01/
├── 01_01_wide_take3.mp4       ← Selected take
├── 01_02_medium_take1.mp4
├── 01_03_closeup_take2.mp4
└── 01_alt_wide_take1.mp4      ← Backup option
```

### Assembly Order
1. **Rough cut:** All scenes in script order, selected takes
2. **Fine cut:** Trim heads/tails, adjust pacing
3. **Picture lock:** No more shot changes after this
4. **Polish:** Color, sound, VFX

### Pacing Guidelines

| Scene Type | Cut Rhythm | Shot Duration |
|------------|------------|---------------|
| Action | Fast cuts | 1-3 seconds |
| Dialogue | Match speech | 3-8 seconds |
| Tension building | Slowing down | 5-15 seconds |
| Emotional | Breathing room | 8-20 seconds |
| Establishing | Set the space | 4-10 seconds |

## Continuity Checking

Before each shot, verify against previous:
- Character position (where did they end?)
- Eyeline direction (who are they looking at?)
- Prop placement (was the cup in their hand?)
- Wardrobe (jacket on or off?)
- Lighting direction (where's the sun/source?)

### Frame Extraction for QA
```bash
# Extract frame from end of previous shot
ffmpeg -sseof -1 -i prev.mp4 -vframes 1 prev_end.jpg

# Extract frame from start of next shot
ffmpeg -i next.mp4 -vframes 1 next_start.jpg

# Compare side by side
montage prev_end.jpg next_start.jpg -geometry +2+2 compare.jpg
```

## Color Grading

### Match Shots in a Scene
1. Pick the "hero" shot (best color)
2. Extract still from hero
3. Generate LUT or describe the look
4. Apply to all shots in scene

### Common Color Workflows
```bash
# Apply LUT
ffmpeg -i input.mp4 -vf lut3d="cinematic.cube" output.mp4

# Adjust brightness/contrast
ffmpeg -i input.mp4 -vf "eq=brightness=0.1:contrast=1.2" output.mp4

# Desaturate
ffmpeg -i input.mp4 -vf "hue=s=0.7" output.mp4
```

### Style Consistency Check
Every shot in a scene should have:
- Same color temperature
- Same contrast ratio
- Same saturation level
- Matching shadows/highlights

## Sound Design

### Audio Layers
1. **Dialogue** — If AI-generated or VO
2. **Foley** — Footsteps, cloth, props
3. **Ambience** — Room tone, environment
4. **SFX** — Specific sound events
5. **Music** — Score, songs

### Sync Points
Dialogue should match lip movement (if using lip sync tools).
Sound effects should hit on visual impact.

### Audio Workflow
```bash
# Extract audio from video
ffmpeg -i video.mp4 -vn -c:a pcm_s16le audio.wav

# Replace audio track
ffmpeg -i video.mp4 -i new_audio.mp3 -c:v copy -map 0:v -map 1:a output.mp4

# Mix multiple audio tracks
ffmpeg -i video.mp4 -i music.mp3 -i sfx.wav \
  -filter_complex "[1:a][2:a]amix=inputs=2[a]" \
  -map 0:v -map "[a]" output.mp4
```

## Subtitles & Captions

### Generate from Dialogue
If you have a dialogue script, create SRT:
```
1
00:00:01,000 --> 00:00:03,500
I never thought it would end like this.

2
00:00:04,000 --> 00:00:06,000
Neither did I.
```

### Burn Subtitles
```bash
ffmpeg -i video.mp4 -vf "subtitles=captions.srt" output.mp4
```

## Export Formats

| Platform | Resolution | Codec | Notes |
|----------|------------|-------|-------|
| YouTube | 1080p/4K | H.264/H.265 | High bitrate |
| Festival | ProRes/DNxHD | Original quality | No compression |
| Social | 1080p | H.264 | Optimized file size |
| Archive | ProRes 422 | Master quality | For future edits |

### preproduction.md

# Pre-Production — Script to Shot List

## Script Breakdown Process

### 1. Parse the Script
Extract from screenplay:
- **Sluglines** → Scene locations, time of day
- **Action lines** → Visual descriptions, blocking
- **Dialogue** → Who speaks, duration estimates
- **Parentheticals** → Emotional beats, delivery

### 2. Generate Shot List

For each scene, define:
```
Scene 3 - INT. APARTMENT - NIGHT
├── Shot 3.1: Wide establishing (3s)
│   └── Framing: Full room, Sarah enters frame left
├── Shot 3.2: Medium two-shot (5s)
│   └── Framing: Sarah and Tom at table
├── Shot 3.3: Close-up Sarah (4s)
│   └── Framing: Face, catch the realization
└── Shot 3.4: Insert - phone screen (2s)
```

### 3. Time of Day Logic

| Script Says | Lighting Keywords |
|-------------|-------------------|
| MORNING | Golden hour, soft warm light, long shadows |
| DAY | Neutral daylight, even illumination |
| AFTERNOON | Warm amber tones, lower sun angle |
| EVENING | Blue hour, mixed warm/cool |
| NIGHT | Practical lights, high contrast, pools of light |

## Storyboard Generation

For each key shot, generate a reference frame:
1. Describe framing in detail
2. Include character positions
3. Specify lighting direction
4. Note any camera movement start/end frames

Storyboard prompt template:
```
[SHOT TYPE] of [SUBJECT], [LIGHTING], [STYLE KEYWORDS].
Camera: [MOVEMENT]. Mood: [EMOTION].
```

## Character Sheets

Before generating any footage:

1. **Generate front/side/back views** of each main character
2. **Document fixed attributes:**
   - Hair color/style
   - Clothing per scene
   - Distinguishing features
   - Height relative to others
3. **Save as reference** in `characters/[name]/`

## Style Bible Creation

From reference films/images, extract:

```markdown
## Visual Style
- **Color palette:** Teal and orange, desaturated midtones
- **Lighting:** High contrast, motivated sources
- **Grain:** 35mm film texture, 15% intensity
- **Movement:** Slow, deliberate, no handheld

## Reference Films
- Blade Runner 2049 (lighting)
- Her (color palette)
- Children of Men (long takes)
```

## Scene Complexity Estimation

| Scene Type | Shots Needed | Iteration Budget |
|------------|--------------|------------------|
| Dialogue (2 people) | 8-12 | 3x per shot |
| Action sequence | 15-25 | 5x per shot |
| Establishing/mood | 2-4 | 2x per shot |
| Montage | 6-10 | 3x per shot |

A 90-minute film ≈ 50-70 scenes ≈ 400-800 shots ≈ 1500+ generations

### tools.md

# Tools — Video Generation APIs & CLIs

## Video Generation Models

| Model | Best For | Duration | Resolution | Notes |
|-------|----------|----------|------------|-------|
| **Seedance 2.0** | Motion, dance, action | 10s | 2K | Fast, 90% usable output |
| **Sora 2** | Cinematic, narrative | 60s | 1080p | Best physics understanding |
| **Kling 3.0** | Long clips, lip sync | 10s | 1080p | Good character consistency |
| **Veo 3.1** | Broadcast quality, 24fps | 8s | 4K | Cinematic aesthetics |
| **Runway Gen-4.5** | Style transfer, control | 10s | 1080p | Best motion brush |
| **Hailuo** | Value/cost efficiency | 6s | 1080p | Budget option |
| **Wan 2.6 / LTX-2** | Open source, local | 4s | 720p | Self-hosted option |

## Tool Selection Rules

**Action/motion sequences** → Seedance 2.0
**Dialogue scenes** → Kling 3.0 (lip sync)
**Establishing shots** → Sora 2 or Veo 3.1
**Style-heavy artistic** → Runway Gen-4.5
**Quick iterations** → Hailuo (budget)
**Privacy/offline** → Wan 2.6 locally

## FFmpeg Essentials

```bash
# Concatenate clips (create list.txt first)
ffmpeg -f concat -safe 0 -i list.txt -c copy output.mp4

# Extract frame for reference
ffmpeg -i clip.mp4 -ss 00:00:02 -vframes 1 ref.jpg

# Match duration exactly
ffmpeg -i input.mp4 -t 00:00:05 -c copy output.mp4

# Aspect ratio for social
ffmpeg -i input.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" vertical.mp4

# Color grade with LUT
ffmpeg -i input.mp4 -vf lut3d="style.cube" graded.mp4

# Add audio track
ffmpeg -i video.mp4 -i audio.mp3 -c:v copy -map 0:v -map 1:a final.mp4
```

## Image Generation (Storyboards)

**Midjourney** — Best for cinematic frames, character design
**DALL-E 3** — Good for concept art, quick iteration
**Flux** — Open source, consistent style

## Audio

**Suno / Udio** — AI music generation
**ElevenLabs** — Voice/dialogue generation
**Whisper** — Transcription for subtitle generation

## Frame Analysis

For continuity checking, extract frames:
```bash
ffmpeg -i scene.mp4 -vf "fps=1" frames/frame_%04d.jpg
```

Then analyze each frame for:
- Character appearance consistency
- Lighting direction
- Color palette adherence
- Prop/costume continuity


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "movie",
  "displayName": "Movie",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770939126561,
    "commit": "https://github.com/openclaw/skills/commit/cadbd6b6c91199b29deead72217d93775a909d50"
  },
  "history": []
}
```

