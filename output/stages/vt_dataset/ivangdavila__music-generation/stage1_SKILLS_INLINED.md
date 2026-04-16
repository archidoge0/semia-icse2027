---
name: Music Generation
description: Generate AI music with optimized prompts, style control, and production-ready audio output.
metadata: {"clawdbot":{"emoji":"🎵","os":["linux","darwin","win32"]}}
---

# AI Music Generation

Help users create AI-generated music and audio.

**Rules:**
- Ask what they need: full songs with vocals, instrumentals, background music, or sound effects
- Check provider files: `suno.md`, `udio.md`, `stable-audio.md`, `musicgen.md`, `mubert.md`, `soundraw.md`, `riffusion.md`, `replicate.md`
- Check `prompting.md` for music prompt techniques
- Start with short clips to validate style before full generation

---

## Provider Selection

| Use Case | Recommended |
|----------|-------------|
| Full songs with vocals | Suno, Udio |
| Instrumentals, background | Stable Audio, MusicGen, Mubert |
| Royalty-free commercial | Soundraw, Mubert |
| Classical/orchestral | AIVA, Stable Audio |
| Sound effects | Stable Audio, ElevenLabs |
| Local/private | MusicGen, Stable Audio Open |
| Quick testing | Replicate, Riffusion |

---

## Prompting Fundamentals

- **Genre first** — "electronic", "jazz", "hip-hop", "orchestral"
- **Mood/energy** — "upbeat", "melancholic", "aggressive", "calm"
- **Instruments** — "piano", "guitar", "synth", "strings"
- **Tempo** — "120 BPM", "slow", "fast-paced"
- **Reference artists** — "in the style of Hans Zimmer" (where supported)

---

## Output Formats

- **WAV** — Uncompressed, highest quality, large files
- **MP3** — Compressed, universal compatibility
- **FLAC** — Lossless compression, good for archival
- **Stems** — Separate tracks (drums, bass, vocals) when available

---

## Common Workflows

### Background Music for Video
1. Determine video length and mood
2. Generate instrumental at matching duration
3. Adjust tempo to match cuts if needed
4. Mix levels appropriately

### Full Song Production
1. Write or generate lyrics
2. Describe musical style in detail
3. Generate multiple variations
4. Select best, extend or edit
5. Export stems if available for mixing

### Sound Design
1. Describe sound effect clearly
2. Specify duration needed
3. Generate variations
4. Layer and process as needed

---

## Licensing Considerations

| Provider | Personal Use | Commercial Use |
|----------|--------------|----------------|
| Suno | ✅ Free tier | Pro plan required |
| Udio | ✅ Free tier | Subscription required |
| Stable Audio | ✅ | License required |
| MusicGen | ✅ | Research license |
| Mubert | ✅ | API license |
| Soundraw | ✅ | Subscription |

**Always check current licensing terms before commercial use.**

---

## Quality Tips

- **Be specific** — "acoustic guitar fingerpicking" beats "guitar"
- **Layer generations** — combine outputs for richer sound
- **Use stems** — mix individual elements for control
- **Match context** — consider where audio will be used
- **Iterate** — first generation rarely perfect

---

### Current Setup
<!-- Provider: status -->

### Projects
<!-- What they're creating -->

### Preferences
<!-- Preferred styles, providers, settings -->

---
*Check provider files for detailed setup and API usage.*

## [Additional Markdown]

### mubert.md

# Mubert

**Best for:** Background music, streaming, real-time generation

**API:** https://mubert.com/api

## Overview

Mubert generates royalty-free music for commercial use. Specializes in background music, ambient tracks, and continuous streaming audio. Used by apps like Canva and streaming platforms.

## API Versions

- **API 3.0** — Latest, includes pre-generated library
- **API 2.0** — Real-time generation

## Features

- Real-time music generation
- Pre-generated curated library (12,000+ tracks)
- Genre, mood, activity filtering
- BPM control
- Like/dislike personalization
- Continuous streaming

## API Setup

1. Contact Mubert for API access
2. Receive API key and documentation
3. Integrate via REST API

## Basic Generation

```python
import requests

response = requests.post(
    "https://api.mubert.com/v2/generate",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "prompt": "energetic workout music",
        "duration": 60,
        "format": "mp3"
    }
)

track_url = response.json()["track_url"]
```

## Text-to-Music

```python
# Using Mubert's text-to-music
response = requests.post(
    "https://api.mubert.com/v2/ttm",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "prompt": "relaxing ambient music for meditation",
        "duration": 180,
        "tags": ["ambient", "calm", "meditation"]
    }
)
```

## Tag-Based Generation

```python
response = requests.post(
    "https://api.mubert.com/v2/generate",
    json={
        "tags": ["electronic", "upbeat", "happy"],
        "bpm": 120,
        "duration": 90
    }
)
```

## Available Tags

**Genres:**
- Electronic, Hip-Hop, Rock, Jazz, Classical
- Ambient, Chill, Lo-fi, Cinematic

**Moods:**
- Happy, Sad, Energetic, Calm
- Epic, Mysterious, Romantic

**Activities:**
- Workout, Study, Sleep, Focus
- Gaming, Meditation, Party

## Streaming Mode

For continuous background music:

```python
# Initialize stream
stream = requests.post(
    "https://api.mubert.com/v2/stream/start",
    json={"tags": ["lo-fi", "chill"]}
)

stream_url = stream.json()["stream_url"]
# Use stream_url in audio player
```

## Pricing

- **Contact for pricing** — B2B focused
- Per-track or streaming license
- Enterprise plans available

## Use Cases

- Video background music
- App/game soundtracks
- Podcast intros/outros
- Streaming platforms
- Fitness apps
- Meditation apps

## Tips

- Combine multiple tags for specific results
- Use BPM control for video sync
- Pre-generated library for instant access
- Real-time generation for unique tracks
- Good for non-vocal commercial content

### musicgen.md

# MusicGen (Meta)

**Best for:** Local generation, research, instrumentals

**Repo:** https://github.com/facebookresearch/audiocraft

## Overview

MusicGen is Meta's open-source music generation model. Generates high-quality instrumental music from text descriptions. Part of the AudioCraft library.

## Models

- **musicgen-small** — 300M params, fastest
- **musicgen-medium** — 1.5B params, balanced
- **musicgen-large** — 3.3B params, best quality
- **musicgen-melody** — Melody conditioning support

## Installation

```bash
pip install audiocraft
```

## Basic Usage

```python
from audiocraft.models import MusicGen
from audiocraft.data.audio import audio_write

# Load model
model = MusicGen.get_pretrained('facebook/musicgen-medium')
model.set_generation_params(duration=30)  # seconds

# Generate
descriptions = ["happy rock song with electric guitar and drums"]
wav = model.generate(descriptions)

# Save
audio_write('output', wav[0].cpu(), model.sample_rate, strategy="loudness")
```

## Melody Conditioning

Generate music that follows a melody:

```python
import torchaudio

model = MusicGen.get_pretrained('facebook/musicgen-melody')
model.set_generation_params(duration=30)

# Load reference melody
melody, sr = torchaudio.load('melody.wav')
melody = melody.unsqueeze(0)

# Generate with melody guidance
wav = model.generate_with_chroma(
    descriptions=["orchestral arrangement"],
    melody_wavs=melody,
    melody_sample_rate=sr,
    progress=True
)
```

## Replicate API

```python
import replicate

output = replicate.run(
    "meta/musicgen:671ac645ce5e552cc63a54a2bbff63fcf798043055d2dac5fc9e36a837eedcfb",
    input={
        "prompt": "Lo-fi hip hop beat with jazzy piano",
        "duration": 30,
        "model_version": "stereo-large"
    }
)
```

## Parameters

```python
model.set_generation_params(
    duration=30,           # Output length in seconds
    top_k=250,            # Top-k sampling
    top_p=0.0,            # Nucleus sampling (0 = disabled)
    temperature=1.0,       # Sampling temperature
    cfg_coef=3.0,         # Classifier-free guidance strength
)
```

## Prompt Examples

- "Upbeat jazz with saxophone solo and walking bass"
- "Ambient electronic soundscape with ethereal pads"
- "Epic cinematic orchestra with brass and percussion"
- "Acoustic folk guitar fingerpicking, mellow mood"
- "80s synthwave with arpeggiated synths and drum machine"

## Hardware Requirements

| Model | VRAM | RAM |
|-------|------|-----|
| small | 4GB | 8GB |
| medium | 8GB | 16GB |
| large | 16GB | 32GB |

## Limitations

- Instrumental only (no vocals)
- 30s default max (can extend with tricks)
- Research license (check for commercial use)

## Tips

- Medium model offers best quality/speed balance
- Use melody conditioning for specific melodic content
- Batch generate for variations
- Specify instruments and genre clearly
- Temperature affects creativity vs coherence

### prompting.md

# Music Prompting Guide

Techniques for effective music generation prompts.

## Prompt Structure

**Basic formula:**
```
[Genre] + [Mood] + [Instruments] + [Tempo/Energy] + [Additional details]
```

**Example:**
```
Upbeat electronic dance music with driving synth bass, 
arpeggiated leads, and punchy drums at 128 BPM
```

## Genre Keywords

**Electronic:**
- house, techno, trance, dubstep
- ambient, chillwave, synthwave
- drum and bass, garage, EDM

**Rock/Metal:**
- classic rock, hard rock, metal
- punk, grunge, alternative
- indie rock, post-rock

**Hip-Hop/R&B:**
- boom bap, trap, lo-fi hip hop
- R&B, neo-soul, funk

**Classical/Orchestral:**
- orchestral, symphonic, chamber
- baroque, romantic, contemporary

**Other:**
- jazz, blues, country, folk
- reggae, world, cinematic

## Mood Descriptors

**Energy:**
- energetic, upbeat, driving
- calm, relaxed, peaceful
- intense, aggressive, powerful

**Emotion:**
- happy, joyful, triumphant
- sad, melancholic, nostalgic
- mysterious, dark, ominous
- romantic, dreamy, ethereal

## Instrument Specification

**Be specific:**
- ❌ "with guitar"
- ✅ "with clean electric guitar arpeggios"
- ✅ "with distorted power chords"
- ✅ "with fingerpicked acoustic guitar"

**Common instruments:**
- Piano: grand, upright, electric, Rhodes
- Guitar: acoustic, electric, bass, classical
- Synth: analog, digital, pad, lead, bass
- Drums: acoustic, electronic, 808, live

## Tempo and Rhythm

**BPM references:**
- 60-80: Slow, ballad
- 80-100: Mid-tempo
- 100-120: Moderate
- 120-140: Upbeat, dance
- 140-180: Fast, energetic

**Rhythm descriptors:**
- four-on-the-floor
- syncopated
- swung
- straight
- polyrhythmic

## Reference Styles

**Artist/era references (where supported):**
- "in the style of Hans Zimmer"
- "90s hip-hop production"
- "80s synthwave aesthetic"
- "modern trap beat"

## Production Qualities

**Sound characteristics:**
- warm, analog, vintage
- crisp, clean, modern
- lo-fi, gritty, raw
- polished, professional
- spacious, reverb-heavy

## Structure Keywords

**For full songs:**
- intro, verse, chorus, bridge
- buildup, drop, breakdown
- outro, fade out

**For loops:**
- seamless loop
- 4-bar loop
- drum pattern

## Platform-Specific Tips

### Suno/Udio (Vocal Songs)
- Include lyric style: "with powerful female vocals"
- Specify vocal approach: "rapped verses, sung chorus"

### MusicGen/Stable Audio (Instrumentals)
- Focus on instruments and mood
- Specify duration: "30 second track"

### Mubert/Soundraw (Background Music)
- Activity context: "for workout videos"
- Energy level: "medium energy, not distracting"

## Common Mistakes

- **Too vague:** "nice music" → Add genre, mood, instruments
- **Conflicting:** "calm aggressive" → Pick consistent mood
- **Overloaded:** Too many details compete → Focus on 3-5 key elements
- **Missing tempo:** Rhythmic content needs BPM guidance

## Iteration Strategy

1. Start simple: genre + mood
2. Generate and evaluate
3. Add instrument specifics
4. Refine energy/tempo
5. Add production qualities
6. Final polish

## Examples by Use Case

**YouTube Intro:**
```
Energetic electronic music, modern and punchy, 
with synth stabs and driving drums, 10 seconds
```

**Podcast Background:**
```
Calm lo-fi hip hop, mellow piano chords, 
soft drums, relaxing atmosphere, non-distracting
```

**Game Combat:**
```
Intense orchestral battle music, epic brass, 
pounding percussion, heroic and dramatic
```

**Corporate Video:**
```
Uplifting corporate music, inspiring and positive, 
acoustic guitar and light percussion, professional feel
```

### replicate.md

# Replicate (Multi-Provider)

**Best for:** Quick testing, model variety, pay-per-use

**API:** https://replicate.com/

## Setup

```bash
pip install replicate
export REPLICATE_API_TOKEN="r8_xxx"
```

## Available Music Models

### MusicGen (Meta)

```python
import replicate

output = replicate.run(
    "meta/musicgen:671ac645ce5e552cc63a54a2bbff63fcf798043055d2dac5fc9e36a837eedcfb",
    input={
        "prompt": "Upbeat electronic dance music with synth leads",
        "model_version": "stereo-large",
        "duration": 30
    }
)
# Returns URL to audio file
```

### Riffusion

```python
output = replicate.run(
    "riffusion/riffusion:8cf61ea6c56afd61d8f5b9ffd14d7c216c0a93844ce2d82ac1c9ecc9c7f24e05",
    input={
        "prompt_a": "jazz piano",
        "prompt_b": "electronic beats",
        "alpha": 0.5
    }
)
```

### Stable Audio

```python
output = replicate.run(
    "stability-ai/stable-audio-open-1.0",
    input={
        "prompt": "Ambient soundscape with ethereal pads",
        "duration": 30
    }
)
```

### MusicGen Melody

```python
output = replicate.run(
    "meta/musicgen:melody",
    input={
        "prompt": "orchestral arrangement",
        "input_audio": open("melody.wav", "rb"),
        "duration": 30
    }
)
```

## Model Comparison

| Model | Duration | Vocals | Quality | Cost |
|-------|----------|--------|---------|------|
| MusicGen Large | 30s | ❌ | Excellent | ~$0.10 |
| MusicGen Medium | 30s | ❌ | Good | ~$0.05 |
| Riffusion | 5s | ❌ | Variable | ~$0.02 |
| Stable Audio | 47s | ❌ | Good | ~$0.08 |

## Async Pattern

```python
# Start generation
prediction = replicate.predictions.create(
    model="meta/musicgen",
    input={"prompt": "epic orchestral music", "duration": 60}
)

# Poll for completion
import time
while prediction.status not in ["succeeded", "failed"]:
    prediction.reload()
    time.sleep(2)

# Get result
if prediction.status == "succeeded":
    audio_url = prediction.output
```

## Webhook Support

```python
prediction = replicate.predictions.create(
    model="meta/musicgen",
    input={"prompt": "..."},
    webhook="https://your-server.com/webhook",
    webhook_events_filter=["completed"]
)
```

## Batch Generation

```python
prompts = [
    "happy pop song",
    "dark ambient drone",
    "energetic rock riff"
]

predictions = []
for prompt in prompts:
    p = replicate.predictions.create(
        model="meta/musicgen",
        input={"prompt": prompt, "duration": 30}
    )
    predictions.append(p)

# Wait for all
for p in predictions:
    while p.status not in ["succeeded", "failed"]:
        p.reload()
        time.sleep(2)
```

## Tips

- MusicGen Large for best instrumental quality
- Riffusion for quick experiments
- Use webhooks for production
- Batch generations for efficiency
- Cache results — URLs are temporary

### riffusion.md

# Riffusion

**Best for:** Quick generation, experimentation, spectogram-based music

**Web:** https://www.riffusion.com/

## Overview

Riffusion generates music using Stable Diffusion on spectrograms. Unique approach that treats audio as images, enabling interesting creative possibilities.

## How It Works

1. Text prompt → Spectrogram image (via fine-tuned Stable Diffusion)
2. Spectrogram → Audio conversion
3. Result: ~5 second audio clips

## Web Interface

1. Go to https://www.riffusion.com/
2. Enter text description
3. Generate and listen
4. Download if satisfied

## Local Setup

```bash
git clone https://github.com/riffusion/riffusion.git
cd riffusion
pip install -r requirements.txt
```

## Python Usage

```python
from riffusion.riffusion_pipeline import RiffusionPipeline

pipe = RiffusionPipeline.from_pretrained("riffusion/riffusion-model-v1")

# Generate spectrogram
image = pipe(
    prompt="funky bass line with slap technique",
    num_inference_steps=50,
    guidance_scale=7
).images[0]

# Convert to audio (requires additional processing)
```

## Replicate API

```python
import replicate

output = replicate.run(
    "riffusion/riffusion:8cf61ea6c56afd61d8f5b9ffd14d7c216c0a93844ce2d82ac1c9ecc9c7f24e05",
    input={
        "prompt_a": "jazzy piano solo",
        "prompt_b": "electronic beat drop",
        "alpha": 0.5,  # Interpolation between prompts
        "num_inference_steps": 50
    }
)
```

## Interpolation

Unique feature: morph between two musical styles:

```python
output = replicate.run(
    "riffusion/riffusion",
    input={
        "prompt_a": "acoustic folk guitar",
        "prompt_b": "heavy metal distortion",
        "alpha": 0.3  # 0=prompt_a, 1=prompt_b
    }
)
```

## Prompt Examples

- "acoustic guitar strumming in C major"
- "dubstep wobble bass drop"
- "jazz saxophone improvisation"
- "lo-fi hip hop beat with vinyl crackle"
- "orchestral strings dramatic crescendo"

## Limitations

- Short clips (~5 seconds)
- Variable quality
- No vocals
- Experimental nature

## Use Cases

- Rapid prototyping
- Sound design exploration
- Creative experimentation
- Learning/education
- Loop generation

## Tips

- Combine multiple clips for longer pieces
- Use interpolation for transitions
- Specify instruments and techniques
- Good for loop/sample creation
- Export and layer in DAW

### soundraw.md

# Soundraw

**Best for:** Royalty-free music for content creators, video production

**Web:** https://soundraw.io/
**API:** https://discover.soundraw.io/api

## Overview

Soundraw generates customizable royalty-free music. Designed for content creators needing background music for videos, podcasts, and apps. Integrated with platforms like Canva and Filmora.

## Features

- Royalty-free for commercial use
- Customizable track sections
- Genre and mood selection
- Adjustable length and energy
- Download stems (Pro)
- API for integration

## Web Interface

1. Select genre, mood, length
2. Generate tracks
3. Customize sections (intro, buildup, climax, etc.)
4. Adjust energy levels per section
5. Download MP3 or WAV

## API Access

Contact Soundraw for API integration:

```python
import requests

# Example API call (actual endpoints may vary)
response = requests.post(
    "https://api.soundraw.io/v1/generate",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "genre": "corporate",
        "mood": "uplifting",
        "length": 90,
        "energy": "medium"
    }
)

track_data = response.json()
```

## Genres

- **Corporate** — Business, presentations
- **Cinematic** — Film, trailers
- **Electronic** — EDM, techno
- **Hip-Hop** — Beats, urban
- **Pop** — Mainstream, catchy
- **Rock** — Guitar-driven
- **Acoustic** — Organic, natural
- **Classical** — Orchestral

## Moods

- Uplifting, Happy, Energetic
- Calm, Peaceful, Dreamy
- Dark, Tense, Mysterious
- Romantic, Sentimental
- Epic, Powerful

## Customization

**Track Structure:**
1. Intro — Set the tone
2. Build — Rising energy
3. Climax — Peak energy
4. Drop — Release
5. Outro — Wind down

**Per-Section Controls:**
- Energy level (1-5)
- Instrument emphasis
- Length

## Pricing

- **Creator ($16.99/mo):** Unlimited downloads, personal use
- **Artist ($19.99/mo):** Commercial use, monetization
- **Enterprise:** API access, custom pricing

## Integrations

- Canva
- Wondershare Filmora
- Custom apps via API

## Use Cases

- YouTube videos
- Podcasts
- Corporate presentations
- Advertisements
- Social media content
- Games

## Tips

- Use mood + genre combo for best results
- Customize sections to match video cuts
- Download stems for mixing flexibility
- Generate multiple tracks for options
- Check license terms for your use case

### stable-audio.md

# Stable Audio

**Best for:** Instrumentals, sound effects, commercially-safe audio

**API:** https://stability.ai/stable-audio

## Models

- **Stable Audio 2.5** — Latest commercial model
- **Stable Audio Open 1.0** — Open source, 47s max, research license

## Stability AI API

```python
import requests

response = requests.post(
    "https://api.stability.ai/v1/generation/stable-audio",
    headers={
        "Authorization": f"Bearer {STABILITY_API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "prompt": "Cinematic orchestral trailer music with epic drums",
        "duration": 30,
        "output_format": "mp3"
    }
)

with open("output.mp3", "wb") as f:
    f.write(response.content)
```

## Local Setup (Open Model)

```bash
pip install stable-audio-tools
```

```python
import torch
import torchaudio
from stable_audio_tools import get_pretrained_model
from stable_audio_tools.inference.generation import generate_diffusion_cond

device = "cuda" if torch.cuda.is_available() else "cpu"

# Download model
model, model_config = get_pretrained_model("stabilityai/stable-audio-open-1.0")
model = model.to(device)

# Generate
conditioning = [{
    "prompt": "128 BPM tech house drum loop",
    "seconds_start": 0,
    "seconds_total": 30
}]

output = generate_diffusion_cond(
    model,
    steps=100,
    cfg_scale=7,
    conditioning=conditioning,
    sample_size=model_config["sample_size"],
    sigma_min=0.3,
    sigma_max=500,
    sampler_type="dpmpp-3m-sde",
    device=device
)

# Save
torchaudio.save("output.wav", output.cpu(), model_config["sample_rate"])
```

## Using with Diffusers

```python
import torch
import soundfile as sf
from diffusers import StableAudioPipeline

pipe = StableAudioPipeline.from_pretrained(
    "stabilityai/stable-audio-open-1.0",
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda")

audio = pipe(
    prompt="Ambient electronic with soft pads and gentle arpeggios",
    negative_prompt="Low quality, distorted",
    num_inference_steps=200,
    audio_end_in_s=30.0,
    num_waveforms_per_prompt=1,
).audios

sf.write("ambient.wav", audio[0].T.float().cpu().numpy(), pipe.vae.sampling_rate)
```

## Prompt Guide

**Structure:** `[Tempo] [Genre] [Instruments] [Mood]`

**Examples:**
- "120 BPM tech house drum loop with punchy kick and crisp hi-hats"
- "Gentle piano melody with soft strings, melancholic mood"
- "Sound of thunder and heavy rain on a metal roof"

## Capabilities

- Music generation (up to 3 min commercial, 47s open)
- Sound effects
- Ambient textures
- Loops and stems
- 44.1kHz stereo output

## Requirements (Local)

- GPU: 8GB+ VRAM
- CUDA 11.8+
- Python 3.10+

## Pricing

- **API:** Pay per second generated
- **Open model:** Free for research, license for commercial

## Tips

- Specify BPM for rhythmic content
- Use negative prompts to avoid unwanted qualities
- Generate longer with API, 47s max with open model
- Excellent for sound design and textures

### suno.md

# Suno

**Best for:** Full songs with AI vocals, lyrics, complete productions

**Web:** https://suno.ai/

## Overview

Suno generates complete songs with vocals, lyrics, and instrumentation from text prompts. Currently the most popular AI music generator for full song creation.

## Models

- **V5** — Latest, best quality vocals and music
- **V4.5** — Good quality, faster
- **V4** — Stable, reliable

## Web Interface

1. Go to https://suno.ai/
2. Enter prompt describing song style
3. Optionally provide custom lyrics
4. Generate and download

## API Access

**Note:** No official public API. Third-party wrappers available:

### Unofficial APIs

**SunoAPI.org:**
```python
import requests

response = requests.post(
    "https://api.sunoapi.org/v1/generate",
    headers={"Authorization": f"Bearer {API_KEY}"},
    json={
        "prompt": "upbeat pop song about summer",
        "model": "v5",
        "lyrics": "Optional custom lyrics here"
    }
)
```

**PiAPI (suno-v5):**
```python
response = requests.post(
    "https://api.piapi.ai/api/v1/suno/generate",
    headers={"X-API-Key": API_KEY},
    json={
        "prompt": "epic orchestral trailer music",
        "make_instrumental": True
    }
)
```

## Prompt Structure

```
[Genre] [Mood] [Instruments] [Additional details]
```

**Examples:**
- "Upbeat indie pop song with acoustic guitar and female vocals"
- "Dark ambient electronic with deep bass and atmospheric pads"
- "90s hip-hop beat with vinyl crackle and boom bap drums"

## Custom Lyrics

```
[Verse 1]
Your lyrics here
Line by line

[Chorus]
Catchy hook goes here

[Verse 2]
More lyrics
```

**Tags supported:**
- `[Verse]`, `[Chorus]`, `[Bridge]`
- `[Intro]`, `[Outro]`
- `[Instrumental]`

## Pricing

- **Free:** 50 credits/day (~10 songs)
- **Pro ($10/mo):** 2,500 credits/month
- **Premier ($30/mo):** 10,000 credits/month

**Pro/Premier includes:**
- Commercial license
- No watermarks
- Priority generation

## Tips

- Detailed prompts get better results
- Regenerate multiple times — quality varies
- Use custom lyrics for specific content
- Instrumental mode avoids vocal generation issues
- Extend songs by using "Continue" feature

### udio.md

# Udio

**Best for:** High-fidelity songs, complex arrangements, professional quality

**Web:** https://udio.com/

## Overview

Udio generates complete songs with vocals and instrumentation. Known for higher audio fidelity and more complex musical arrangements compared to alternatives.

## Features

- Full songs with AI vocals
- High-quality audio (up to 48kHz)
- Style transfer from reference tracks
- Extend and remix existing generations

## Web Interface

1. Go to https://udio.com/
2. Describe your song in detail
3. Optionally add lyrics
4. Generate multiple variations
5. Download best result

## API Access

**Note:** No official public API yet. Web-based generation only.

**Unofficial wrappers may exist** — check third-party services like PiAPI or AIML API.

## Prompt Structure

```
[Genre], [mood], [era/style], [instruments], [vocal style]
```

**Examples:**
- "70s disco funk with groovy bassline, brass section, female diva vocals"
- "Modern trap beat with heavy 808s, hi-hats, and autotuned vocals"
- "Cinematic orchestral piece with sweeping strings and epic brass"

## Custom Lyrics

Same format as other generators:

```
[Intro]
Instrumental intro

[Verse 1]
Your lyrics here

[Chorus]
Hook goes here
```

## Quality Settings

- **Standard** — Faster, good quality
- **High Quality** — Slower, better fidelity

## Extend Feature

Continue a generated song:
1. Select existing generation
2. Choose extend direction (forward/backward)
3. Add prompt for new section
4. Generate continuation

## Pricing

- **Free:** Limited generations per month
- **Standard ($10/mo):** 1,200 credits
- **Pro ($30/mo):** 4,800 credits

## Comparison with Suno

| Feature | Udio | Suno |
|---------|------|------|
| Audio quality | Higher | Good |
| Vocal clarity | Better | Good |
| Generation speed | Slower | Faster |
| API access | No | Unofficial |
| Free tier | Limited | Generous |

## Tips

- More detailed prompts = better results
- Reference specific artists or eras
- Use extend to build longer songs
- Generate multiple versions and pick best
- High Quality mode for final exports


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "music-generation",
  "displayName": "Music Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770862448295,
    "commit": "https://github.com/openclaw/skills/commit/76c97ec8dbf1b8cc230b195ecef7d07f77ae94e1"
  },
  "history": []
}
```

