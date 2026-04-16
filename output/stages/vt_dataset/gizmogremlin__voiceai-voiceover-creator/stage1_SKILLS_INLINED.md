---
name: voiceai-creator-voiceover-pipeline
description: "Turn scripts into publishable voiceovers with Voice.ai TTS, including segments, chapters, captions, and video muxing."
version: 0.2.1
env:
  - VOICE_AI_API_KEY
required_env:
  - VOICE_AI_API_KEY
credentials:
  - VOICE_AI_API_KEY
setup: "none — single file, runs directly with Node.js"
runtime: "node>=20"
optional_deps: "ffmpeg"
---

# Voice.ai Creator Voiceover Pipeline

> This skill follows the [Agent Skills specification](https://agentskills.io/specification).

Turn any script into a **publish-ready voiceover** — complete with numbered segments, a stitched master, YouTube chapters, SRT captions, and a beautiful review page. Optionally, replace the audio track on an existing video.

Built for creators who want studio-quality voiceovers without the studio. Powered by [Voice.ai](https://voice.ai).

---

## When to use this skill

| Scenario | Why it fits |
|---|---|
| **YouTube long-form** | Full narration with chapter markers and captions |
| **YouTube Shorts** | Quick hooks with the `shortform` template |
| **Podcasts** | Consistent host voice, intro/outro templates |
| **Course content** | Professional narration for educational videos |
| **Quick iteration** | Smart caching — edit one section, only that segment re-renders |
| **Video audio replacement** | Drop AI voiceover onto screen recordings or B-roll |

---

## The one-command workflow

Have a script and a video? Turn them into a finished video with AI voiceover in one shot:

```bash
node voiceai-vo.cjs build \
  --input my-script.md \
  --voice oliver \
  --title "My Video" \
  --video ./my-recording.mp4 \
  --mux
```

This renders the voiceover, stitches the master audio, and drops it onto your video — all in one command. Output:

- `out/my-video/muxed.mp4` — your video with the new voiceover
- `out/my-video/master.wav` — the standalone audio
- `out/my-video/review.html` — listen and review each segment
- `out/my-video/chapters.txt` — YouTube-ready chapter timestamps
- `out/my-video/captions.srt` — SRT captions

Use `--sync pad` if the audio is shorter than the video, or `--sync trim` to cut it to match.

---

## Requirements

- **Node.js 20+** — runtime (no npm install needed — the CLI is a single bundled file)
- **VOICE_AI_API_KEY** — set as environment variable or in a `.env` file in the skill root. Get a key at [voice.ai/dashboard](https://voice.ai/dashboard).
- **ffmpeg** (optional) — needed for master stitching, MP3 encoding, loudness normalization, and video muxing. The pipeline still produces individual segments, the review page, chapters, and captions without it.

---

## Configuration

The skill reads `VOICE_AI_API_KEY` from (in order):

1. Environment variable `VOICE_AI_API_KEY`
2. Environment variable `VOICEAI_API_KEY` (alternate)
3. `.env` file in the skill root

```bash
echo 'VOICE_AI_API_KEY=your-key-here' > .env
```

Use `--mock` on any command to run the full pipeline without an API key (produces placeholder audio).

---

## Commands

### `build` — Generate a voiceover from a script

```bash
node voiceai-vo.cjs build \
  --input <script.md or script.txt> \
  --voice <voice-alias-or-uuid> \
  --title "My Project" \
  [--template youtube|podcast|shortform] \
  [--language en] \
  [--video input.mp4 --mux --sync shortest] \
  [--force] [--mock]
```

**What it does:**

1. Reads the script and splits it into segments (by `##` headings for `.md`, or by sentence boundaries for `.txt`)
2. Optionally prepends/appends template intro/outro segments
3. Renders each segment via Voice.ai TTS as a numbered WAV file
4. Stitches a master audio file (if ffmpeg is available)
5. Generates chapters, captions, a review page, and metadata files
6. Optionally muxes the voiceover into an existing video

**Full options:**

| Option | Description |
|---|---|
| `-i, --input <path>` | Script file (.txt or .md) — **required** |
| `-v, --voice <id>` | Voice alias or UUID — **required** |
| `-t, --title <title>` | Project title (defaults to filename) |
| `--template <name>` | `youtube`, `podcast`, or `shortform` |
| `--mode <mode>` | `headings` or `auto` (default: headings for .md) |
| `--max-chars <n>` | Max characters per auto-chunk (default: 1500) |
| `--language <code>` | Language code (default: en) |
| `--video <path>` | Input video for muxing |
| `--mux` | Enable video muxing (requires --video) |
| `--sync <policy>` | `shortest`, `pad`, or `trim` (default: shortest) |
| `--force` | Re-render all segments (ignore cache) |
| `--mock` | Mock mode — no API calls, placeholder audio |
| `-o, --out <dir>` | Custom output directory |

### `replace-audio` — Swap the audio track on a video

```bash
node voiceai-vo.cjs replace-audio \
  --video ./input.mp4 \
  --audio ./out/my-project/master.wav \
  [--out ./out/my-project/muxed.mp4] \
  [--sync shortest|pad|trim]
```

Requires ffmpeg. If not installed, generates helper shell/PowerShell scripts instead.

| Sync policy | Behavior |
|---|---|
| `shortest` (default) | Output ends when the shorter track ends |
| `pad` | Pad audio with silence to match video duration |
| `trim` | Trim audio to match video duration |

Video stream is copied without re-encoding (`-c:v copy`). Audio is encoded as AAC. A mux report is saved alongside the output.

**Privacy:** Video processing is entirely local. Only script text is sent to Voice.ai for TTS.

### `voices` — List available voices

```bash
node voiceai-vo.cjs voices [--limit 20] [--query "deep"] [--mock]
```

---

## Available voices

Use short aliases or full UUIDs with `--voice`:

| Alias    | Voice                | Gender | Style                    |
|----------|----------------------|--------|--------------------------|
| `ellie`  | Ellie                | F      | Youthful, vibrant vlogger|
| `oliver` | Oliver               | M      | Friendly British         |
| `lilith` | Lilith               | F      | Soft, feminine           |
| `smooth` | Smooth Calm Voice    | M      | Deep, smooth narrator    |
| `corpse` | Corpse Husband       | M      | Deep, distinctive        |
| `skadi`  | Skadi                | F      | Anime character          |
| `zhongli`| Zhongli              | M      | Deep, authoritative      |
| `flora`  | Flora                | F      | Cheerful, high pitch     |
| `chief`  | Master Chief         | M      | Heroic, commanding       |

The `voices` command also returns any additional voices available on the API. Voice list is cached for 10 minutes.

---

## Build outputs

After a build, the output directory contains:

```
out/<title-slug>/
  segments/           # Numbered WAV files (001-intro.wav, 002-section.wav, …)
  master.wav          # Stitched audio (requires ffmpeg)
  master.mp3          # MP3 encode (requires ffmpeg)
  manifest.json       # Build metadata: voice, template, segment list, hashes
  timeline.json       # Segment durations and start times
  review.html         # Interactive review page with audio players
  chapters.txt        # YouTube-friendly chapter timestamps
  captions.srt        # SRT captions using segment boundaries
  description.txt     # YouTube description with chapters + Voice.ai credit
```

### review.html

A standalone HTML page with:
- Master audio player (if stitched)
- Individual segment players with titles and durations
- Collapsible script text for each segment
- Regeneration command hints

---

## Templates

Templates auto-inject intro/outro segments around the script content:

| Template | Prepends | Appends |
|---|---|---|
| `youtube` | `templates/youtube_intro.txt` | `templates/youtube_outro.txt` |
| `podcast` | `templates/podcast_intro.txt` | — |
| `shortform` | `templates/shortform_hook.txt` | — |

Edit the files in `templates/` to customize the intro/outro text.

---

## Caching

Segments are cached by a hash of: `text content + voice ID + language`.

- Unchanged segments are **skipped** on rebuild — fast iteration
- Modified segments are **re-rendered** automatically
- Use `--force` to re-render everything
- Cache manifest is stored in `segments/.cache.json`

---

## Multilingual support

Voice.ai supports 11 languages. Use `--language <code>` to switch:

`en`, `es`, `fr`, `de`, `it`, `pt`, `pl`, `ru`, `nl`, `sv`, `ca`

The pipeline auto-selects the multilingual TTS model for non-English languages.

---

## Troubleshooting

| Issue | Solution |
|---|---|
| **ffmpeg missing** | Pipeline still works — you get segments, review page, chapters, captions. Install ffmpeg for master stitching and video muxing. |
| **Rate limits (429)** | Segments render sequentially, which stays under most limits. Wait and retry. |
| **Insufficient credits (402)** | Top up at [voice.ai/dashboard](https://voice.ai/dashboard). Cached segments won't re-use credits on retry. |
| **Long scripts** | Caching makes rebuilds fast. Text over 490 chars per segment is automatically split across API calls. |
| **Windows paths** | Wrap paths with spaces in quotes: `--input "C:\My Scripts\script.md"` |

See [`references/TROUBLESHOOTING.md`](references/TROUBLESHOOTING.md) for more.

---

## References

- [Agent Skills Specification](https://agentskills.io/specification)
- [Voice.ai](https://voice.ai)
- [`references/VOICEAI_API.md`](references/VOICEAI_API.md) — API endpoints, audio formats, models
- [`references/TROUBLESHOOTING.md`](references/TROUBLESHOOTING.md) — Common issues and fixes

## [Additional Markdown]

### README.md

# voiceai-creator-voiceover-pipeline

> Turn scripts into publishable voiceovers with Voice.ai — segments, chapters, captions, review page, and video muxing.

**📖 Skill documentation: [SKILL.md](SKILL.md)**

---

## Quick start

No install needed — just Node.js 20+ and the bundled CLI file.

```bash
# Set your API key
echo 'VOICE_AI_API_KEY=your-key-here' > .env

# Script + video → finished video with AI voiceover
node voiceai-vo.cjs build \
  --input my-script.md \
  --voice oliver \
  --title "My Video" \
  --video ./my-recording.mp4 \
  --mux

# Or just build the voiceover (no video)
node voiceai-vo.cjs build --input examples/youtube_script.md --voice ellie --title "My Video"

# List available voices
node voiceai-vo.cjs voices

# Test without an API key
node voiceai-vo.cjs build --input examples/youtube_script.md --voice ellie --title "My Video" --mock
```

Get your API key at [voice.ai/dashboard](https://voice.ai/dashboard).

## What it produces

```
out/<title>/
  segments/        # Numbered WAV files
  master.wav       # Stitched master (ffmpeg)
  master.mp3       # MP3 encode (ffmpeg)
  review.html      # Interactive review page
  chapters.txt     # YouTube chapters
  captions.srt     # SRT captions
  description.txt  # YouTube description
  manifest.json    # Build metadata
  timeline.json    # Segment timing
```

## Developer setup

To modify the source code:

```bash
git clone https://github.com/gizmoGremlin/VoiceAi-voiceover-creator.git
cd VoiceAi-voiceover-creator

# Install dev dependencies
npm install

# Build TypeScript
npm run build

# Re-bundle the CLI
npx esbuild src/cli.ts --bundle --platform=node --target=node20 --format=cjs --outfile=voiceai-vo.cjs

# Run tests
npm test
```

### FFmpeg (optional but recommended)

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg

# Windows
choco install ffmpeg
```

## Learn more

- **[SKILL.md](SKILL.md)** — Full skill documentation: commands, voices, outputs, configuration
- **[references/VOICEAI_API.md](references/VOICEAI_API.md)** — Voice.ai API endpoints and formats
- **[references/TROUBLESHOOTING.md](references/TROUBLESHOOTING.md)** — Common issues and fixes

---

*Powered by [Voice.ai](https://voice.ai) · Follows the [Agent Skills specification](https://agentskills.io/specification)*

### examples/podcast_script.md

# Deep Dive: Building a Content Empire with AI Tools

## Welcome to the Show

Hey everyone, welcome back to Creator Stack — the podcast where we break down the tools, tactics, and workflows that top creators use to scale their content.

I'm your host, and today we're talking about something I've been testing for the last few weeks that honestly blew my mind: AI-powered voiceover pipelines.

## The Problem Every Creator Faces

Let me paint a picture. You've got five video ideas, three blog posts to turn into audio, and a course module that needs narration. But you've only got two hours.

In the old world, that's impossible. Recording, editing, mixing — each piece of content takes at least an hour of audio work alone.

But what if you could write the scripts, hit a command, and have all of them rendered as professional voiceovers in minutes?

## Enter Voice.ai

Voice.ai is doing something really interesting in the TTS space. Instead of those robotic, flat text-to-speech outputs we're all used to, their neural voices actually sound like real people.

I'm talking natural pauses, proper emphasis, emotional range. The kind of audio that your listeners won't immediately clock as AI-generated.

And the variety is impressive — warm narrators, energetic hosts, calm storytellers, even sports commentator styles. You can genuinely match the voice to your brand.

## The Workflow I'm Using

Here's my actual workflow, step by step:

First, I write my podcast scripts in Markdown. Each section gets an H2 heading — that becomes a segment in the final output.

Then I run the voiceover pipeline with my preferred voice. It chunks the script, renders each segment, stitches them together, and generates a master audio file.

I also get chapters for YouTube uploads, SRT captions, and a beautiful review page where I can listen to each segment and decide if I want to regenerate any of them.

The caching is smart too — if I edit one section, only that segment gets re-rendered. Everything else stays cached.

## Tips for Best Results

A few things I've learned:

Keep your sentences conversational. Write like you talk, not like you're writing an essay. The AI voices handle natural speech patterns much better than formal prose.

Use the template system. The intro and outro templates give your content consistent branding without you having to copy-paste the same lines every time.

Experiment with voices. Don't just pick the first one that sounds good. Try a few different voices for the same script — you might be surprised which one resonates best.

## Wrapping Up

If you're a creator who's been putting off audio content because of the production overhead, this is your sign to start.

The tools are here. The quality is there. And the time savings are genuinely life-changing.

That's all for today's episode. If you enjoyed this, leave a review wherever you listen — it really helps the show. See you next week!

### examples/youtube_script.md

# The Future of AI-Generated Voiceovers

## Introduction

Welcome back to the channel! Today we're diving into one of the most exciting shifts happening in content creation right now — AI-powered voiceovers.

Whether you're a YouTuber, a podcaster, or a brand building video content at scale, the tools available today are nothing short of incredible. And the best part? You don't need a studio, a microphone, or even your own voice to create polished, professional audio.

## Why Creators Are Switching to AI Voice

Let's be honest — recording voiceovers the traditional way is painful. You need a quiet room, decent gear, and the patience to do multiple takes. Then there's editing, noise removal, and leveling.

AI voiceover changes the game. You write your script, pick a voice, and in seconds you have broadcast-ready audio. No retakes. No background noise. Consistent quality every single time.

Platforms like Voice.ai give you access to dozens of natural-sounding voices — from warm narrators to energetic hosts — so you can find the perfect match for your content style.

## How the Pipeline Works

Here's the workflow we're demonstrating today:

1. Write your script in Markdown or plain text
2. Choose a voice from the Voice.ai catalog
3. Run the build command
4. Get individual segments, a stitched master file, chapters, captions, and a review page
5. Optionally drop that audio onto an existing video

That's it. Five steps from script to publish-ready content.

## Real-World Use Cases

This pipeline is perfect for:

- **YouTube long-form** — full narration with chapter markers
- **YouTube Shorts** — quick hooks with punchy delivery
- **Podcasts** — consistent co-host voice or solo narration
- **Course content** — professional audio for educational videos
- **Product demos** — clean voiceover for walkthroughs

## What About Video?

One of the coolest features is the ability to replace audio on an existing video. Got a screen recording with bad mic audio? Just run `replace-audio` and drop in your AI voiceover. The video stays untouched — only the audio changes.

You can even control sync behavior: trim to match video length, pad with silence, or use the default "shortest" policy.

## Closing Thoughts

AI voiceover isn't replacing human creativity — it's amplifying it. You still write the script. You still choose the voice. You still decide the pacing and structure.

What changes is the barrier to entry. Now anyone can produce professional audio content, regardless of their setup or vocal abilities.

Thanks for watching! If you found this helpful, smash that like button and subscribe for more creator tech breakdowns.

### references/TROUBLESHOOTING.md

# Troubleshooting

Common issues and solutions for the voiceai-creator-voiceover-pipeline.

---

## FFmpeg not found

**Symptom:** Warning about skipping master stitch or video muxing.

**Solution:** Install ffmpeg for your platform:

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt update && sudo apt install ffmpeg

# Windows (Chocolatey)
choco install ffmpeg

# Windows (winget)
winget install ffmpeg

# Windows (manual)
# Download from https://ffmpeg.org/download.html
# Add the bin/ folder to your PATH
```

After installing, verify:
```bash
ffmpeg -version
ffprobe -version
```

> **Note:** The pipeline still works without ffmpeg — you get individual segments, the review page, chapters, and captions. Only master stitching and video muxing require ffmpeg.

---

## Rate limits / API errors

**Symptom:** `Voice.ai TTS error 429` or similar.

**Solutions:**
- Wait a few minutes and retry
- Use `--mock` mode for pipeline testing
- For large scripts, the pipeline renders segments sequentially — this naturally stays under most rate limits
- If you hit limits frequently, consider adding retry logic in `src/api.ts` (a TODO for production use)

---

## Long scripts

**Symptom:** Script has many segments and takes a long time.

**Solutions:**
- Segments are cached by content hash — subsequent builds only re-render changed segments
- Use `--max-chars` to control segment size (larger = fewer API calls, but longer per-segment)
- Split very long scripts into separate build runs
- Use `--mock` mode for testing the pipeline before using real API credits

---

## Windows path quoting

**Symptom:** Paths with spaces cause errors.

**Solutions:**
```powershell
# PowerShell — wrap in quotes
voiceai-vo build --input "C:\Users\Me\My Scripts\script.md" --voice v-warm-narrator --mock

# Or use short paths / avoid spaces
voiceai-vo build --input C:\scripts\video.md --voice v-warm-narrator --mock
```

---

## "Real API not yet configured" error

**Symptom:** Error when running without `--mock` and without setting up real API endpoints.

**Explanation:** The current release uses placeholder API endpoints. The full pipeline works in `--mock` mode.

**Solutions:**
- Always use `--mock` flag until real API endpoints are configured
- See `references/VOICEAI_API.md` for what endpoints to fill in
- Contact the Voice.ai team for production API access

---

## Audio playback issues in review.html

**Symptom:** Audio players don't work in review.html.

**Solutions:**
- Open `review.html` directly in your browser (file:// protocol works)
- Make sure the `segments/` folder is next to `review.html`
- Some browsers block file:// audio — try a local server:
  ```bash
  cd out/my-project/
  python3 -m http.server 8000
  # Then open http://localhost:8000/review.html
  ```

---

## Segment caching

**How it works:**
- Each segment is hashed based on: text content + voice ID + language
- Hashes are stored in `segments/.cache.json`
- On rebuild, unchanged segments are skipped
- Use `--force` to regenerate everything

**To clear cache manually:**
```bash
rm out/my-project/segments/.cache.json
```

### references/VOICEAI_API.md

# Voice.ai API Reference

Production API endpoints used by this pipeline.
Based on the [Voice.ai TTS SDK](https://github.com/gizmoGremlin/openclaw-skill-voice-ai-voices).

## Authentication

Bearer token in the `Authorization` header:

```
Authorization: Bearer <VOICE_AI_API_KEY>
```

Get your key at [voice.ai/dashboard](https://voice.ai/dashboard).

## Base URL

```
https://dev.voice.ai
```

Override via `VOICEAI_API_BASE` environment variable.

API path prefix: `/api/v1`

---

## Endpoints

### `GET /api/v1/tts/voices` — List available voices

**Query Parameters:**

| Param        | Type    | Default | Description                |
|--------------|---------|---------|----------------------------|
| `limit`      | integer | 10      | Max voices to return       |
| `offset`     | integer | 0       | Pagination offset          |
| `visibility` | string  | —       | `PUBLIC` or `PRIVATE`      |

**Response:**

```json
{
  "voices": [
    {
      "voice_id": "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513",
      "name": "Ellie",
      "language": "en",
      "visibility": "PUBLIC",
      "status": "AVAILABLE"
    }
  ]
}
```

### `POST /api/v1/tts/speech` — Generate speech

**Request Body:**

```json
{
  "text": "Hello, world!",
  "voice_id": "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513",
  "audio_format": "wav",
  "temperature": 1.0,
  "top_p": 0.8,
  "model": "voiceai-tts-v1-latest",
  "language": "en"
}
```

| Field          | Type   | Required | Default                     | Description                         |
|----------------|--------|----------|-----------------------------|-------------------------------------|
| `text`         | string | ✅       | —                           | Text to synthesize (max 5000 chars) |
| `voice_id`     | string | No       | built-in default            | Voice UUID or omit for default      |
| `audio_format` | string | No       | `mp3`                       | `mp3`, `wav`, `pcm`, etc.           |
| `temperature`  | number | No       | 1.0                         | Variation (0.0–2.0)                 |
| `top_p`        | number | No       | 0.8                         | Nucleus sampling (0.0–1.0)          |
| `model`        | string | No       | auto-selected by language   | `voiceai-tts-v1-latest` or `voiceai-tts-multilingual-v1-latest` |
| `language`     | string | No       | `en`                        | ISO 639-1 code                      |

**Response:** Binary audio data in the requested format.

### `POST /api/v1/tts/speech/stream` — Streaming speech

Same body as `/tts/speech`. Returns chunked transfer-encoded audio for low-latency playback.

---

## Audio Formats

| Format            | Description                |
|-------------------|----------------------------|
| `mp3`             | MP3 at 32kHz (default)     |
| `wav`             | WAV at 32kHz               |
| `pcm`             | Raw PCM 16-bit             |
| `mp3_44100_128`   | MP3 44.1kHz 128kbps        |
| `mp3_44100_192`   | MP3 44.1kHz 192kbps        |
| `wav_22050`       | WAV 22.05kHz               |
| `wav_24000`       | WAV 24kHz                  |
| `opus_48000_128`  | Opus 48kHz 128kbps         |

## Models

| Model ID                                    | Languages |
|---------------------------------------------|-----------|
| `voiceai-tts-v1-latest`                     | English   |
| `voiceai-tts-multilingual-v1-latest`        | 11 langs  |

Multilingual model supports: en, es, fr, de, it, pt, pl, ru, nl, sv, ca.

## Popular Voices

| Alias    | Voice ID (UUID)                              | Gender | Style                    |
|----------|----------------------------------------------|--------|--------------------------|
| `ellie`  | `d1bf0f33-8e0e-4fbf-acf8-45c3c6262513`      | F      | Youthful, vibrant vlogger|
| `oliver` | `f9e6a5eb-a7fd-4525-9e92-75125249c933`      | M      | Friendly British         |
| `lilith` | `4388040c-8812-42f4-a264-f457a6b2b5b9`      | F      | Soft, feminine           |
| `smooth` | `dbb271df-db25-4225-abb0-5200ba1426bc`      | M      | Deep, smooth narrator    |
| `corpse` | `72d2a864-b236-402e-a166-a838ccc2c273`      | M      | Deep, distinctive        |
| `skadi`  | `559d3b72-3e79-4f11-9b62-9ec702a6c057`      | F      | Anime character          |
| `zhongli`| `ed751d4d-e633-4bb0-8f5e-b5c8ddb04402`      | M      | Deep, authoritative      |
| `flora`  | `a931a6af-fb01-42f0-a8c0-bd14bc302bb1`      | F      | Cheerful, high pitch     |
| `chief`  | `bd35e4e6-6283-46b9-86b6-7cfa3dd409b9`      | M      | Heroic, commanding       |

The CLI accepts both aliases (`--voice ellie`) and full UUIDs (`--voice d1bf0f33-...`).

---

## Error Codes

| Code | Meaning            | Action                           |
|------|--------------------|----------------------------------|
| 401  | Invalid API key    | Check `VOICE_AI_API_KEY`         |
| 402  | Out of credits     | Top up at voice.ai/dashboard     |
| 422  | Validation error   | Check text length, voice_id      |
| 429  | Rate limited       | Wait and retry                   |

---

## Mock Mode

When `--mock` is passed, the pipeline runs end-to-end without any network calls:

- Voice listing returns the 9 popular voices above
- TTS returns generated WAV files with an audible test tone
- No API key required
- All output files (review.html, chapters, captions, etc.) are produced identically


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gizmogremlin",
  "slug": "voiceai-voiceover-creator",
  "displayName": "Voice.ai: Creator Voiceover Forge",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770758451510,
    "commit": "https://github.com/openclaw/skills/commit/3561b710c025c48edd00e390f2c03a7bd485d956"
  },
  "history": []
}
```

### eslint.config.js

```javascript
import tseslint from 'typescript-eslint';

export default tseslint.config(
  ...tseslint.configs.recommended,
  {
    rules: {
      '@typescript-eslint/no-unused-vars': ['warn', { argsIgnorePattern: '^_' }],
      '@typescript-eslint/no-explicit-any': 'warn',
    },
  },
  {
    ignores: ['dist/', 'out/', 'tmp/', 'node_modules/'],
  },
);
```

### examples/shorts_script.txt

```text
Stop recording your own voiceovers. Seriously.

I used to spend 45 minutes recording a single YouTube intro. Setting up the mic, doing five takes, editing out the ums and background noise.

Now? I write the script, pick a voice, and run one command. Done. Professional audio in seconds.

The secret? Voice.ai's neural TTS. It sounds so natural that my audience can't tell the difference.

And the best part — I can try ten different voices before breakfast. No studio. No mic. No excuses.

Link in the description if you want to try it yourself.
```

### package.json

```json
{
  "name": "voiceai-creator-voiceover-pipeline",
  "version": "0.2.1",
  "description": "Turn scripts into publishable voiceovers with Voice.ai TTS — creator-grade pipeline with segments, chapters, captions, and video muxing via ffmpeg.",
  "type": "module",
  "bin": {
    "voiceai-vo": "./dist/cli.js"
  },
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "start": "node dist/cli.js",
    "test": "vitest run",
    "test:watch": "vitest",
    "lint": "eslint src/",
    "format": "prettier --write \"src/**/*.ts\""
  },
  "engines": {
    "node": ">=20"
  },
  "keywords": [
    "voice.ai",
    "tts",
    "voiceover",
    "creator",
    "youtube",
    "podcast",
    "ffmpeg",
    "text-to-speech",
    "agent-skill"
  ],
  "author": "Voice.ai",
  "license": "MIT",
  "dependencies": {
    "chalk": "^5.3.0",
    "commander": "^12.1.0",
    "dotenv": "^16.4.7"
  },
  "devDependencies": {
    "@types/node": "^20.17.0",
    "esbuild": "^0.27.3",
    "eslint": "^9.14.0",
    "prettier": "^3.4.0",
    "typescript": "^5.6.0",
    "typescript-eslint": "^8.13.0",
    "vitest": "^2.1.0"
  }
}
```

### src/api.ts

```typescript
/**
 * Voice.ai API client — all HTTP calls in one place.
 *
 * Real endpoints from https://dev.voice.ai/api/v1
 * Includes --mock mode for full pipeline testing without API key.
 *
 * Reference: https://github.com/gizmoGremlin/openclaw-skill-voice-ai-voices
 */
import { probeDuration } from './ffmpeg.js';

/* ------------------------------------------------------------------ */
/*  Constants                                                          */
/* ------------------------------------------------------------------ */

const BASE_URL = 'https://dev.voice.ai';
const API_VERSION = 'v1';

export const AUDIO_FORMATS = {
  MP3: 'mp3',
  WAV: 'wav',
  PCM: 'pcm',
  MP3_44100_128: 'mp3_44100_128',
  MP3_44100_192: 'mp3_44100_192',
  WAV_22050: 'wav_22050',
  WAV_24000: 'wav_24000',
} as const;

export const MODELS = {
  TTS_V1_LATEST: 'voiceai-tts-v1-latest',
  MULTILINGUAL_V1_LATEST: 'voiceai-tts-multilingual-v1-latest',
} as const;

export const LANGUAGES = {
  en: 'English', es: 'Spanish', fr: 'French', de: 'German',
  it: 'Italian', pt: 'Portuguese', pl: 'Polish', ru: 'Russian',
  nl: 'Dutch', sv: 'Swedish', ca: 'Catalan',
} as const;

/* ------------------------------------------------------------------ */
/*  Types                                                              */
/* ------------------------------------------------------------------ */

export interface Voice {
  id: string;           // voice_id from API, normalized to `id`
  name: string;
  language: string;
  visibility?: string;  // PUBLIC | PRIVATE
  status?: string;      // PENDING | PROCESSING | AVAILABLE | FAILED
  gender?: string;
  style?: string;
  description?: string;
}

export interface TTSRequest {
  text: string;
  voice_id: string;
  audio_format?: string;
  temperature?: number;
  top_p?: number;
  model?: string;
  language?: string;
}

export interface TTSResponse {
  audio_data: Buffer;
  duration_seconds: number;
  sample_rate: number;
  format: string;
}

export interface VoiceListResponse {
  voices: Voice[];
  total: number;
}

/* ------------------------------------------------------------------ */
/*  Popular voices (real Voice.ai IDs)                                 */
/* ------------------------------------------------------------------ */

export const POPULAR_VOICES: Voice[] = [
  { id: 'd1bf0f33-8e0e-4fbf-acf8-45c3c6262513', name: 'Ellie', language: 'en', gender: 'female', style: 'Youthful, vibrant fashion vlogger', description: 'Youthful, vibrant — perfect for vlogs and social content.' },
  { id: 'f9e6a5eb-a7fd-4525-9e92-75125249c933', name: 'Oliver', language: 'en', gender: 'male', style: 'Friendly British, conversational', description: 'Friendly British tone — great for narration and tutorials.' },
  { id: '4388040c-8812-42f4-a264-f457a6b2b5b9', name: 'Lilith', language: 'en', gender: 'female', style: 'Soft, feminine', description: 'Soft, feminine — ideal for ASMR and calm content.' },
  { id: 'dbb271df-db25-4225-abb0-5200ba1426bc', name: 'Smooth Calm Voice', language: 'en', gender: 'male', style: 'Deep, smooth narrator', description: 'Deep, smooth narrator — documentaries and audiobooks.' },
  { id: '72d2a864-b236-402e-a166-a838ccc2c273', name: 'Corpse Husband', language: 'en', gender: 'male', style: 'Deep, distinctive YouTuber', description: 'Deep, distinctive — gaming and entertainment.' },
  { id: '559d3b72-3e79-4f11-9b62-9ec702a6c057', name: 'Skadi', language: 'en', gender: 'female', style: 'Anime, Arknights character', description: 'Anime-style character voice.' },
  { id: 'ed751d4d-e633-4bb0-8f5e-b5c8ddb04402', name: 'Zhongli', language: 'en', gender: 'male', style: 'Deep, Genshin Impact character', description: 'Deep, authoritative — gaming and dramatic content.' },
  { id: 'a931a6af-fb01-42f0-a8c0-bd14bc302bb1', name: 'Flora', language: 'en', gender: 'female', style: 'High pitch, cheerful', description: 'Cheerful, upbeat — kids content and bright promos.' },
  { id: 'bd35e4e6-6283-46b9-86b6-7cfa3dd409b9', name: 'Master Chief', language: 'en', gender: 'male', style: 'Deep heroic, Halo character', description: 'Heroic, commanding — gaming and action content.' },
];

/** Shorthand name → real voice_id lookup. */
export const VOICE_ALIASES: Record<string, string> = {
  ellie: 'd1bf0f33-8e0e-4fbf-acf8-45c3c6262513',
  oliver: 'f9e6a5eb-a7fd-4525-9e92-75125249c933',
  lilith: '4388040c-8812-42f4-a264-f457a6b2b5b9',
  smooth: 'dbb271df-db25-4225-abb0-5200ba1426bc',
  corpse: '72d2a864-b236-402e-a166-a838ccc2c273',
  skadi: '559d3b72-3e79-4f11-9b62-9ec702a6c057',
  zhongli: 'ed751d4d-e633-4bb0-8f5e-b5c8ddb04402',
  flora: 'a931a6af-fb01-42f0-a8c0-bd14bc302bb1',
  chief: 'bd35e4e6-6283-46b9-86b6-7cfa3dd409b9',
};

/** Resolve a voice alias ("ellie") or pass through a UUID unchanged. */
export function resolveVoiceId(input: string): string {
  return VOICE_ALIASES[input.toLowerCase()] ?? input;
}

/* ------------------------------------------------------------------ */
/*  WAV generator (mock mode)                                          */
/* ------------------------------------------------------------------ */

function generateMockWav(durationSeconds: number, sampleRate = 22050): Buffer {
  const numChannels = 1;
  const bitsPerSample = 16;
  const bytesPerSample = bitsPerSample / 8;
  const numSamples = Math.floor(sampleRate * durationSeconds);
  const dataSize = numSamples * numChannels * bytesPerSample;
  const headerSize = 44;
  const buffer = Buffer.alloc(headerSize + dataSize);

  // RIFF header
  buffer.write('RIFF', 0);
  buffer.writeUInt32LE(36 + dataSize, 4);
  buffer.write('WAVE', 8);

  // fmt sub-chunk (PCM)
  buffer.write('fmt ', 12);
  buffer.writeUInt32LE(16, 16);
  buffer.writeUInt16LE(1, 20);
  buffer.writeUInt16LE(numChannels, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(sampleRate * numChannels * bytesPerSample, 28);
  buffer.writeUInt16LE(numChannels * bytesPerSample, 32);
  buffer.writeUInt16LE(bitsPerSample, 34);

  // data sub-chunk
  buffer.write('data', 36);
  buffer.writeUInt32LE(dataSize, 40);

  // Generate an audible "mock speech" pattern
  const amp = 6000;
  const TWO_PI = 2 * Math.PI;

  for (let i = 0; i < numSamples; i++) {
    const t = i / sampleRate;
    const progress = i / numSamples;

    let envelope = 1.0;
    if (t < 0.05) envelope = t / 0.05;
    else if (progress > 0.9) envelope = (1.0 - progress) / 0.1;

    const vibrato = 1 + 0.15 * Math.sin(TWO_PI * 4.0 * t);
    const baseFreq = 180 * vibrato;
    let sample = Math.sin(TWO_PI * baseFreq * t);
    sample += 0.3 * Math.sin(TWO_PI * baseFreq * 1.5 * t);
    const cadence = 0.6 + 0.4 * Math.sin(TWO_PI * 2.0 * t);

    let cue = 0;
    if (t < 0.15) {
      const cueEnv = t < 0.02 ? t / 0.02 : (0.15 - t) / 0.13;
      cue = 0.7 * cueEnv * Math.sin(TWO_PI * 440 * t);
    }

    const value = Math.round(amp * envelope * (cadence * sample + cue));
    const clamped = Math.max(-32768, Math.min(32767, value));
    buffer.writeInt16LE(clamped, headerSize + i * 2);
  }

  return buffer;
}

/* ------------------------------------------------------------------ */
/*  Voice cache (in-memory, with TTL)                                  */
/* ------------------------------------------------------------------ */

interface CacheEntry<T> {
  data: T;
  expiresAt: number;
}

const voiceCache: { entry?: CacheEntry<VoiceListResponse> } = {};
const CACHE_TTL_MS = 10 * 60 * 1000; // 10 minutes

/* ------------------------------------------------------------------ */
/*  Helpers                                                            */
/* ------------------------------------------------------------------ */

/** Voice.ai per-request text length limit. */
const MAX_TEXT_LENGTH = 490; // API limit is 500; keep a small margin

/** Read the Voice.ai API key from environment (supports both naming conventions). */
export function getApiKey(): string | undefined {
  return process.env.VOICE_AI_API_KEY ?? process.env.VOICEAI_API_KEY;
}

/** Split text into chunks ≤ maxLen, respecting sentence boundaries. */
function splitTextForApi(text: string, maxLen = MAX_TEXT_LENGTH): string[] {
  if (text.length <= maxLen) return [text];

  const sentences = text.match(/[^.!?]+[.!?]+[\s]*/g);
  if (!sentences) {
    // No sentence boundaries — split by words
    const words = text.split(/\s+/);
    const chunks: string[] = [];
    let current = '';
    for (const word of words) {
      if ((current + ' ' + word).trim().length > maxLen && current) {
        chunks.push(current.trim());
        current = '';
      }
      current += (current ? ' ' : '') + word;
    }
    if (current.trim()) chunks.push(current.trim());
    return chunks.length ? chunks : [text.slice(0, maxLen)];
  }

  const chunks: string[] = [];
  let current = '';
  for (const sentence of sentences) {
    if ((current + sentence).length > maxLen && current) {
      chunks.push(current.trim());
      current = '';
    }
    current += sentence;
  }
  if (current.trim()) chunks.push(current.trim());
  return chunks;
}

/** Concatenate WAV buffers (all must share the same format). */
function concatWavBuffers(buffers: Buffer[]): Buffer {
  if (buffers.length === 1) return buffers[0];

  // Extract PCM data from each WAV (skip 44-byte header)
  const headerSize = 44;
  const dataParts = buffers.map((b) => b.subarray(headerSize));
  const totalDataSize = dataParts.reduce((s, d) => s + d.length, 0);

  // Build a new WAV with combined data, using header from first buffer
  const out = Buffer.alloc(headerSize + totalDataSize);
  buffers[0].copy(out, 0, 0, headerSize); // copy header from first
  out.writeUInt32LE(36 + totalDataSize, 4); // RIFF chunk size
  out.writeUInt32LE(totalDataSize, 40);      // data chunk size

  let offset = headerSize;
  for (const part of dataParts) {
    part.copy(out, offset);
    offset += part.length;
  }
  return out;
}

/** Concatenate raw audio buffers (MP3/other — just concat frames). */
function concatAudioBuffers(buffers: Buffer[]): Buffer {
  return buffers.length === 1 ? buffers[0] : Buffer.concat(buffers);
}

/** Estimate duration from audio buffer by writing to tmp and probing with ffprobe.
 *  Falls back to word-count heuristic if ffprobe unavailable. */
async function estimateDuration(audioBuffer: Buffer, text: string, tmpPath?: string): Promise<number> {
  if (tmpPath) {
    const { writeFile, unlink } = await import('node:fs/promises');
    try {
      await writeFile(tmpPath, audioBuffer);
      const dur = await probeDuration(tmpPath);
      await unlink(tmpPath).catch(() => {});
      if (dur !== null) return dur;
    } catch {
      // fall through
    }
  }
  // Heuristic: ~2.5 words/sec
  const words = text.split(/\s+/).filter(Boolean).length;
  return Math.max(0.5, words / 2.5);
}

/* ------------------------------------------------------------------ */
/*  API Client                                                         */
/* ------------------------------------------------------------------ */

export class VoiceAIClient {
  private apiKey: string | null;
  readonly mock: boolean;
  private baseUrl: string;

  constructor(options: { apiKey?: string; mock?: boolean }) {
    this.apiKey = options.apiKey ?? null;
    this.mock = options.mock ?? false;
    this.baseUrl = process.env.VOICEAI_API_BASE ?? BASE_URL;
  }

  private endpoint(path: string): string {
    return `${this.baseUrl}/api/${API_VERSION}${path}`;
  }

  /* ---------- Voices ------------------------------------------------ */

  async listVoices(options?: { limit?: number; query?: string; offset?: number }): Promise<VoiceListResponse> {
    if (this.mock) return this.mockListVoices(options);

    // Check cache
    if (voiceCache.entry && Date.now() < voiceCache.entry.expiresAt) {
      return this.filterVoices(voiceCache.entry.data, options);
    }

    const params = new URLSearchParams();
    if (options?.limit) params.set('limit', String(options.limit));
    if (options?.offset) params.set('offset', String(options.offset));

    const url = `${this.endpoint('/tts/voices')}?${params.toString()}`;

    const res = await fetch(url, {
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        'User-Agent': 'voiceai-creator-voiceover-pipeline/0.1.0',
      },
    });

    if (!res.ok) {
      const body = await res.text().catch(() => '');
      throw new Error(`Voice.ai API error ${res.status}: ${body}`);
    }

    const json = (await res.json()) as { voices: Array<Record<string, unknown>> };

    // Normalize voice_id → id
    const voices: Voice[] = (json.voices ?? []).map((v) => ({
      id: String(v.voice_id ?? v.id ?? ''),
      name: String(v.name ?? 'Unnamed'),
      language: String(v.language ?? 'en'),
      visibility: String(v.visibility ?? ''),
      status: String(v.status ?? ''),
    }));

    const data: VoiceListResponse = { voices, total: voices.length };
    voiceCache.entry = { data, expiresAt: Date.now() + CACHE_TTL_MS };
    return this.filterVoices(data, options);
  }

  /* ---------- TTS --------------------------------------------------- */

  async generateSpeech(request: TTSRequest, tmpDir?: string): Promise<TTSResponse> {
    if (this.mock) return this.mockGenerateSpeech(request);

    const audioFormat = request.audio_format ?? 'mp3';
    const language = request.language ?? 'en';

    // Auto-select model: multilingual for non-English
    const model = request.model ?? (
      language !== 'en' ? MODELS.MULTILINGUAL_V1_LATEST : MODELS.TTS_V1_LATEST
    );

    // Split long text into API-safe chunks
    const textChunks = splitTextForApi(request.text);
    const audioBuffers: Buffer[] = [];

    for (const chunk of textChunks) {
      const buf = await this.callTtsEndpoint(chunk, {
        voice_id: request.voice_id,
        audio_format: audioFormat,
        language,
        model,
        temperature: request.temperature,
        top_p: request.top_p,
      });
      audioBuffers.push(buf);
    }

    // Concatenate audio parts
    const audioBuffer = audioFormat === 'wav'
      ? concatWavBuffers(audioBuffers)
      : concatAudioBuffers(audioBuffers);

    // Estimate duration via ffprobe or heuristic
    const tmpPath = tmpDir ? `${tmpDir}/_probe_tmp.${audioFormat}` : undefined;
    const duration = await estimateDuration(audioBuffer, request.text, tmpPath);

    return {
      audio_data: audioBuffer,
      duration_seconds: duration,
      sample_rate: 32000,
      format: audioFormat,
    };
  }

  /** Single TTS API call (text must be ≤ 500 chars). */
  private async callTtsEndpoint(
    text: string,
    opts: {
      voice_id: string;
      audio_format: string;
      language: string;
      model: string;
      temperature?: number;
      top_p?: number;
    },
  ): Promise<Buffer> {
    const body: Record<string, unknown> = {
      text,
      audio_format: opts.audio_format,
      language: opts.language,
      model: opts.model,
    };
    if (opts.voice_id) body.voice_id = opts.voice_id;
    if (opts.temperature !== undefined) body.temperature = opts.temperature;
    if (opts.top_p !== undefined) body.top_p = opts.top_p;

    const res = await fetch(this.endpoint('/tts/speech'), {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json',
        'User-Agent': 'voiceai-creator-voiceover-pipeline/0.1.0',
      },
      body: JSON.stringify(body),
    });

    if (!res.ok) {
      const errBody = await res.text().catch(() => '');
      if (res.status === 401) throw new Error('Voice.ai: Invalid or missing API key (401).');
      if (res.status === 402) throw new Error('Voice.ai: Insufficient credits (402). Check your dashboard.');
      if (res.status === 429) throw new Error('Voice.ai: Rate limited (429). Wait and retry.');
      throw new Error(`Voice.ai TTS error ${res.status}: ${errBody}`);
    }

    return Buffer.from(await res.arrayBuffer());
  }

  /* ---------- Mock implementations ---------------------------------- */

  private mockListVoices(options?: { limit?: number; query?: string }): VoiceListResponse {
    return this.filterVoices(
      { voices: POPULAR_VOICES, total: POPULAR_VOICES.length },
      options,
    );
  }

  private filterVoices(
    data: VoiceListResponse,
    options?: { limit?: number; query?: string },
  ): VoiceListResponse {
    let voices = [...data.voices];
    if (options?.query) {
      const q = options.query.toLowerCase();
      voices = voices.filter(
        (v) =>
          v.name.toLowerCase().includes(q) ||
          (v.style ?? '').toLowerCase().includes(q) ||
          (v.description ?? '').toLowerCase().includes(q) ||
          (v.gender ?? '').toLowerCase().includes(q),
      );
    }
    const total = voices.length;
    if (options?.limit) voices = voices.slice(0, options.limit);
    return { voices, total };
  }

  private mockGenerateSpeech(request: TTSRequest): TTSResponse {
    const wordCount = request.text.split(/\s+/).filter(Boolean).length;
    const duration = Math.max(0.5, wordCount / 2.5);
    const sampleRate = 22050;
    const audio = generateMockWav(duration, sampleRate);
    return {
      audio_data: audio,
      duration_seconds: duration,
      sample_rate: sampleRate,
      format: 'wav',
    };
  }
}
```

### src/chunking.test.ts

```typescript
/**
 * Tests for chunking module — markdown parsing, auto-chunking, segment hashing.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdownHeadings, autoChunk, chunkScript } from './chunking.js';

/* ------------------------------------------------------------------ */
/*  parseMarkdownHeadings                                              */
/* ------------------------------------------------------------------ */

describe('parseMarkdownHeadings', () => {
  it('splits markdown by ## headings', () => {
    const md = `# Title

Some preamble text.

## Introduction

This is the intro paragraph.

## Main Content

This is the main body with details.

## Conclusion

Wrapping up here.
`;
    const sections = parseMarkdownHeadings(md);
    expect(sections).toHaveLength(4); // preamble + 3 sections
    expect(sections[0].title).toBe('Title');
    expect(sections[0].text).toContain('preamble');
    expect(sections[1].title).toBe('Introduction');
    expect(sections[1].text).toContain('intro paragraph');
    expect(sections[2].title).toBe('Main Content');
    expect(sections[3].title).toBe('Conclusion');
  });

  it('returns empty array for markdown with no content', () => {
    const sections = parseMarkdownHeadings('');
    expect(sections).toHaveLength(0);
  });

  it('handles markdown with only headings and no body text', () => {
    const md = `## First

## Second

Some text here.
`;
    const sections = parseMarkdownHeadings(md);
    // "First" heading with empty text should be filtered out
    expect(sections.length).toBeGreaterThanOrEqual(1);
    expect(sections.some((s) => s.title === 'Second')).toBe(true);
  });

  it('handles single section with no headings', () => {
    const text = 'Just a plain paragraph of text without any markdown headings.';
    const sections = parseMarkdownHeadings(text);
    expect(sections).toHaveLength(1);
    expect(sections[0].title).toBe('Preamble');
    expect(sections[0].text).toBe(text);
  });

  it('uses H1 as preamble title', () => {
    const md = `# My Video Title

Some preamble text.

## First Section

Content here.
`;
    const sections = parseMarkdownHeadings(md);
    expect(sections[0].title).toBe('My Video Title');
    expect(sections[0].text).toContain('preamble');
    expect(sections[1].title).toBe('First Section');
  });
});

/* ------------------------------------------------------------------ */
/*  autoChunk                                                          */
/* ------------------------------------------------------------------ */

describe('autoChunk', () => {
  it('returns single chunk for short text', () => {
    const text = 'This is a short sentence.';
    const chunks = autoChunk(text, 1500);
    expect(chunks).toHaveLength(1);
    expect(chunks[0].title).toBe('Segment 1');
    expect(chunks[0].text).toBe(text);
  });

  it('chunks long text by sentence boundaries', () => {
    const sentences = Array.from({ length: 20 }, (_, i) =>
      `This is sentence number ${i + 1} with some padding text to make it longer.`
    );
    const text = sentences.join(' ');
    const chunks = autoChunk(text, 200);
    expect(chunks.length).toBeGreaterThan(1);

    // Each chunk should be under maxChars (approximately)
    for (const chunk of chunks) {
      // Allow some overshoot due to sentence boundaries
      expect(chunk.text.length).toBeLessThan(400);
    }
  });

  it('handles text with no sentence-ending punctuation', () => {
    const text = 'This is a very long text without proper punctuation ' +
      'that just keeps going and going and going and should still be handled';
    const chunks = autoChunk(text, 50);
    expect(chunks.length).toBeGreaterThanOrEqual(1);
  });

  it('assigns sequential titles', () => {
    const text = 'First sentence. Second sentence. Third sentence. Fourth sentence. Fifth sentence.';
    const chunks = autoChunk(text, 30);
    for (let i = 0; i < chunks.length; i++) {
      expect(chunks[i].title).toBe(`Segment ${i + 1}`);
    }
  });
});

/* ------------------------------------------------------------------ */
/*  chunkScript (integration)                                          */
/* ------------------------------------------------------------------ */

describe('chunkScript', () => {
  it('chunks markdown with headings mode', async () => {
    const md = `## Part One

First part content here.

## Part Two

Second part content here.
`;
    const segments = await chunkScript(md, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'test-voice',
      templateDir: '/nonexistent',
    });

    expect(segments).toHaveLength(2);
    expect(segments[0].index).toBe(1);
    expect(segments[0].title).toBe('Part One');
    expect(segments[0].slug).toBe('part-one');
    expect(segments[0].source).toBe('heading');
    expect(segments[0].hash).toBeTruthy();
    expect(segments[1].index).toBe(2);
    expect(segments[1].title).toBe('Part Two');
  });

  it('falls back to auto when no headings found', async () => {
    const text = 'Just some text without headings. It should auto-chunk.';
    const segments = await chunkScript(text, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'test-voice',
      templateDir: '/nonexistent',
    });

    expect(segments.length).toBeGreaterThanOrEqual(1);
    expect(segments[0].source).toBe('auto');
  });

  it('produces deterministic hashes for same input', async () => {
    const md = `## Section

Same text content.
`;
    const run1 = await chunkScript(md, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'voice-a',
      templateDir: '/nonexistent',
    });
    const run2 = await chunkScript(md, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'voice-a',
      templateDir: '/nonexistent',
    });

    expect(run1[0].hash).toBe(run2[0].hash);
  });

  it('produces different hashes for different voices', async () => {
    const md = `## Section

Same text content.
`;
    const run1 = await chunkScript(md, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'voice-a',
      templateDir: '/nonexistent',
    });
    const run2 = await chunkScript(md, {
      mode: 'headings',
      maxChars: 1500,
      voiceId: 'voice-b',
      templateDir: '/nonexistent',
    });

    expect(run1[0].hash).not.toBe(run2[0].hash);
  });
});
```

### src/chunking.ts

```typescript
/**
 * Script ingestion and chunking — turns raw scripts into numbered segments.
 * Supports markdown heading mode and auto-chunking for plain text.
 */
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { slugify, contentHash, fileExists } from './utils.js';

/* ------------------------------------------------------------------ */
/*  Types                                                              */
/* ------------------------------------------------------------------ */

export interface Segment {
  index: number;
  title: string;
  slug: string;
  text: string;
  source: 'heading' | 'auto' | 'template';
  hash: string;
}

export type ChunkMode = 'headings' | 'auto';
export type TemplateName = 'youtube' | 'podcast' | 'shortform';

export interface ChunkOptions {
  mode: ChunkMode;
  maxChars: number;
  language?: string;
  template?: TemplateName;
  templateDir: string;
  voiceId: string;
}

/* ------------------------------------------------------------------ */
/*  Markdown heading parser                                            */
/* ------------------------------------------------------------------ */

/** Split markdown by ## headings into segments. */
export function parseMarkdownHeadings(content: string): { title: string; text: string }[] {
  const lines = content.split('\n');
  const sections: { title: string; text: string }[] = [];
  let currentTitle = '';
  let currentLines: string[] = [];
  let h1Title = ''; // Track H1 for preamble naming

  for (const line of lines) {
    const h2Match = line.match(/^##\s+(.+)$/);
    const h1Match = line.match(/^#\s+(.+)$/);

    if (h2Match) {
      // Save previous section if it has content
      if (currentTitle || currentLines.some((l) => l.trim())) {
        const fallbackTitle = h1Title || 'Preamble';
        sections.push({
          title: currentTitle || fallbackTitle,
          text: currentLines.join('\n').trim(),
        });
      }
      currentTitle = h2Match[1].trim();
      currentLines = [];
    } else if (h1Match && !currentTitle && sections.length === 0) {
      // Capture H1 as the preamble title (don't add H1 text to body)
      h1Title = h1Match[1].trim();
    } else {
      currentLines.push(line);
    }
  }

  // Push final section
  if (currentTitle || currentLines.some((l) => l.trim())) {
    const fallbackTitle = h1Title || 'Preamble';
    sections.push({
      title: currentTitle || fallbackTitle,
      text: currentLines.join('\n').trim(),
    });
  }

  // Filter out empty sections
  return sections.filter((s) => s.text.length > 0);
}

/* ------------------------------------------------------------------ */
/*  Auto-chunking by sentence boundaries                               */
/* ------------------------------------------------------------------ */

/** Split text into chunks of ~maxChars, respecting sentence boundaries. */
export function autoChunk(content: string, maxChars: number): { title: string; text: string }[] {
  const text = content.trim();
  if (text.length <= maxChars) {
    return [{ title: 'Segment 1', text }];
  }

  // Split on sentence endings
  const sentences = text.match(/[^.!?]+[.!?]+[\s]*/g) ?? [text];
  const chunks: { title: string; text: string }[] = [];
  let current = '';
  let chunkNum = 1;

  for (const sentence of sentences) {
    if (current.length + sentence.length > maxChars && current.length > 0) {
      chunks.push({ title: `Segment ${chunkNum}`, text: current.trim() });
      chunkNum++;
      current = '';
    }
    current += sentence;
  }

  if (current.trim()) {
    chunks.push({ title: `Segment ${chunkNum}`, text: current.trim() });
  }

  return chunks;
}

/* ------------------------------------------------------------------ */
/*  Template loading                                                   */
/* ------------------------------------------------------------------ */

const TEMPLATE_MAP: Record<TemplateName, { intro?: string; outro?: string }> = {
  youtube: { intro: 'youtube_intro.txt', outro: 'youtube_outro.txt' },
  podcast: { intro: 'podcast_intro.txt' },
  shortform: { intro: 'shortform_hook.txt' },
};

async function loadTemplate(
  templateDir: string,
  filename: string,
): Promise<string | null> {
  const filePath = join(templateDir, filename);
  if (await fileExists(filePath)) {
    const content = await readFile(filePath, 'utf-8');
    return content.trim();
  }
  return null;
}

/* ------------------------------------------------------------------ */
/*  Main chunking pipeline                                             */
/* ------------------------------------------------------------------ */

/** Full chunking pipeline: parse → chunk → apply templates → number & hash. */
export async function chunkScript(content: string, options: ChunkOptions): Promise<Segment[]> {
  // 1. Parse into raw sections
  let rawSections: { title: string; text: string; source: 'heading' | 'auto' | 'template' }[];

  if (options.mode === 'headings') {
    const headingSections = parseMarkdownHeadings(content);
    const hasRealHeadings = headingSections.some(
      (s) => s.title !== 'Preamble' && s.title !== 'Untitled Section',
    );

    if (hasRealHeadings && headingSections.length > 0) {
      rawSections = headingSections.map((s) => ({ ...s, source: 'heading' as const }));
    } else {
      // Fallback to auto if no real ## headings found
      rawSections = autoChunk(content, options.maxChars).map((s) => ({
        ...s,
        source: 'auto' as const,
      }));
    }
  } else {
    rawSections = autoChunk(content, options.maxChars).map((s) => ({
      ...s,
      source: 'auto' as const,
    }));
  }

  // 2. Apply template intro/outro
  if (options.template && TEMPLATE_MAP[options.template]) {
    const tmpl = TEMPLATE_MAP[options.template];
    if (tmpl.intro) {
      const introText = await loadTemplate(options.templateDir, tmpl.intro);
      if (introText) {
        rawSections.unshift({ title: 'Intro', text: introText, source: 'template' });
      }
    }
    if (tmpl.outro) {
      const outroText = await loadTemplate(options.templateDir, tmpl.outro);
      if (outroText) {
        rawSections.push({ title: 'Outro', text: outroText, source: 'template' });
      }
    }
  }

  // 3. Number, slug, and hash each segment
  const segments: Segment[] = rawSections.map((section, i) => {
    const index = i + 1;
    const slug = slugify(section.title);
    const hash = contentHash(section.text, options.voiceId, options.language ?? 'en');
    return {
      index,
      title: section.title,
      slug,
      text: section.text,
      source: section.source,
      hash,
    };
  });

  return segments;
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node
/**
 * voiceai-vo — Voice.ai Creator Voiceover Pipeline
 * Turn scripts into publishable voiceovers with one command.
 */
import { config } from 'dotenv';
import { Command } from 'commander';
import { buildCommand } from './commands/build.js';
import { replaceAudioCommand } from './commands/replace-audio.js';
import { voicesCommand } from './commands/voices.js';

// Load .env from project root
config();

const program = new Command();

program
  .name('voiceai-vo')
  .description('Voice.ai Creator Voiceover Pipeline — script → segments → master → video')
  .version('0.1.0');

/* ------------------------------------------------------------------ */
/*  build                                                              */
/* ------------------------------------------------------------------ */

program
  .command('build')
  .description('Build a voiceover from a script file')
  .requiredOption('-i, --input <path>', 'Path to script file (.txt or .md)')
  .requiredOption('-v, --voice <id>', 'Voice ID (run `voices` to discover)')
  .option('-t, --title <title>', 'Project title (defaults to filename)')
  .option('--template <name>', 'Template: youtube, podcast, or shortform')
  .option('--mode <mode>', 'Chunk mode: headings or auto (default: headings for .md)')
  .option('--max-chars <n>', 'Max characters per auto-chunk (default: 1500)')
  .option('--language <code>', 'Language code (default: en)')
  .option('--video <path>', 'Input video file for muxing')
  .option('--mux', 'Enable video muxing (requires --video)')
  .option('--sync <policy>', 'Sync policy: shortest, pad, trim (default: shortest)')
  .option('--force', 'Force re-render all segments (ignore cache)')
  .option('--mock', 'Run in mock mode (no real API calls)')
  .option('-o, --out <dir>', 'Custom output directory')
  .action(buildCommand);

/* ------------------------------------------------------------------ */
/*  replace-audio                                                      */
/* ------------------------------------------------------------------ */

program
  .command('replace-audio')
  .description('Replace the audio track of a video with a voiceover')
  .requiredOption('--video <path>', 'Input video file')
  .requiredOption('--audio <path>', 'Audio file to mux in (e.g. master.wav)')
  .option('--out <path>', 'Output video path (default: muxed.mp4 next to audio)')
  .option('--sync <policy>', 'Sync policy: shortest, pad, trim (default: shortest)')
  .action(replaceAudioCommand);

/* ------------------------------------------------------------------ */
/*  voices                                                             */
/* ------------------------------------------------------------------ */

program
  .command('voices')
  .description('List available Voice.ai voices')
  .option('-l, --limit <n>', 'Max voices to show (default: 20)')
  .option('-q, --query <term>', 'Search voices by name or description')
  .option('--mock', 'Use mock voice catalog')
  .action(voicesCommand);

/* ------------------------------------------------------------------ */
/*  Parse + run                                                        */
/* ------------------------------------------------------------------ */

program.parse();
```

### src/commands/build.ts

```typescript
/**
 * `voiceai-vo build` — the main "wow" command.
 * Reads a script, chunks it, renders TTS, stitches master, generates outputs.
 */
import { resolve, extname, dirname, join } from 'node:path';
import chalk from 'chalk';
import { VoiceAIClient, getApiKey, resolveVoiceId } from '../api.js';
import { chunkScript, type ChunkMode, type TemplateName } from '../chunking.js';
import { renderSegments } from '../render.js';
import {
  checkFfmpeg,
  stitchSegments,
  encodeToMp3,
  normalizeLoudness,
  muxAudioVideo,
  generateMuxScripts,
  type SyncPolicy,
  type MuxResult,
} from '../ffmpeg.js';
import { writeAllOutputs } from '../outputs.js';
import { slugify, ensureDir, readTextFile, fileExists } from '../utils.js';

/* ------------------------------------------------------------------ */
/*  Option types                                                       */
/* ------------------------------------------------------------------ */

export interface BuildOptions {
  input: string;
  voice: string;
  title?: string;
  template?: string;
  mode?: string;
  maxChars?: string;
  language?: string;
  video?: string;
  mux?: boolean;
  sync?: string;
  force?: boolean;
  mock?: boolean;
  out?: string;
}

/* ------------------------------------------------------------------ */
/*  Command handler                                                    */
/* ------------------------------------------------------------------ */

export async function buildCommand(opts: BuildOptions): Promise<void> {
  const startTime = Date.now();

  // ── Validate inputs ────────────────────────────────────────────────
  if (!opts.input) {
    console.error(chalk.red('✗ --input is required. Pass a .txt or .md script file.'));
    process.exit(1);
  }

  const inputPath = resolve(opts.input);
  if (!(await fileExists(inputPath))) {
    console.error(chalk.red(`✗ Script not found: ${inputPath}`));
    process.exit(1);
  }

  const rawVoice = opts.voice;
  if (!rawVoice) {
    console.error(chalk.red('✗ --voice is required. Run `voiceai-vo voices` to see options.'));
    process.exit(1);
  }
  // Resolve alias ("ellie") or pass through UUID
  const voiceId = resolveVoiceId(rawVoice);

  const isMock = opts.mock ?? false;

  // API key check (only when not in mock mode)
  const apiKey = getApiKey();
  if (!isMock && !apiKey) {
    console.error(
      chalk.red('✗ VOICE_AI_API_KEY not set.\n') +
        chalk.yellow('  Set it in .env or your environment, or use --mock for testing.\n') +
        chalk.gray('  Get your key at https://voice.ai/dashboard'),
    );
    process.exit(1);
  }

  // ── Resolve settings ──────────────────────────────────────────────
  const ext = extname(inputPath).toLowerCase();
  const template = opts.template as TemplateName | undefined;
  const mode: ChunkMode = (opts.mode as ChunkMode) ?? (ext === '.md' ? 'headings' : 'auto');
  const maxChars = parseInt(opts.maxChars ?? '1500', 10);
  const language = opts.language ?? 'en';
  const force = opts.force ?? false;
  const syncPolicy: SyncPolicy = (opts.sync as SyncPolicy) ?? 'shortest';

  // Title → slug → output dir
  const rawTitle = opts.title ?? inputPath.replace(/^.*[\\/]/, '').replace(/\.[^.]+$/, '');
  const titleSlug = slugify(rawTitle);
  const outputDir = opts.out ? resolve(opts.out) : resolve('out', titleSlug);
  await ensureDir(outputDir);

  // Template directory (look for templates/ relative to cwd, or fallback to script location)
  const templateDir = resolve(process.cwd(), 'templates');

  // ── Print header ──────────────────────────────────────────────────
  console.log(chalk.bold('\n╔══════════════════════════════════════════════════╗'));
  console.log(chalk.bold('║') + chalk.cyan.bold('   Voice.ai Creator Voiceover Pipeline             ') + chalk.bold('║'));
  console.log(chalk.bold('╚══════════════════════════════════════════════════╝'));
  if (isMock) console.log(chalk.yellow.bold('   ⚡ Mock mode — no API calls will be made\n'));

  console.log(chalk.gray(`   Script:   ${inputPath}`));
  console.log(chalk.gray(`   Voice:    ${voiceId}`));
  console.log(chalk.gray(`   Mode:     ${mode} (max ${maxChars} chars)`));
  if (template) console.log(chalk.gray(`   Template: ${template}`));
  console.log(chalk.gray(`   Output:   ${outputDir}`));
  if (opts.video) console.log(chalk.gray(`   Video:    ${opts.video}`));

  // ── Initialize client ─────────────────────────────────────────────
  const client = new VoiceAIClient({ apiKey: apiKey ?? undefined, mock: isMock });

  // ── Read & chunk script ───────────────────────────────────────────
  console.log(chalk.cyan('\n📄 Reading script…'));
  const scriptContent = await readTextFile(inputPath);

  const segments = await chunkScript(scriptContent, {
    mode,
    maxChars,
    language,
    template,
    templateDir,
    voiceId,
  });

  console.log(chalk.green(`   ✅ ${segments.length} segments extracted`));
  for (const seg of segments) {
    const tag = seg.source === 'template' ? chalk.yellow(' [template]') : '';
    console.log(chalk.gray(`      ${String(seg.index).padStart(2)}. ${seg.title}${tag}`));
  }

  // ── Render segments via TTS ───────────────────────────────────────
  const results = await renderSegments(segments, client, {
    voiceId,
    outputDir,
    force,
    mock: isMock,
    language,
  });

  // ── Check ffmpeg availability ─────────────────────────────────────
  const ffAvail = await checkFfmpeg();
  let hasMaster = false;

  // ── Stitch master ─────────────────────────────────────────────────
  if (ffAvail.ffmpeg) {
    console.log(chalk.cyan('\n🎶 Stitching master audio…'));
    const segPaths = results.map((r) => r.filePath);
    const masterWav = join(outputDir, 'master.wav');

    const stitched = await stitchSegments(segPaths, masterWav);
    if (stitched) {
      hasMaster = true;
      console.log(chalk.green(`   ✅ master.wav`));

      // Try mp3 encode
      const masterMp3 = join(outputDir, 'master.mp3');
      const mp3Ok = await encodeToMp3(masterWav, masterMp3);
      if (mp3Ok) console.log(chalk.green(`   ✅ master.mp3`));

      // Try loudness normalization
      const normalizedWav = join(outputDir, 'master_normalized.wav');
      const normOk = await normalizeLoudness(masterWav, normalizedWav);
      if (normOk) console.log(chalk.green(`   ✅ master_normalized.wav (loudnorm -16 LUFS)`));
    } else {
      console.log(chalk.yellow('   ⚠ Stitching failed — segments are still available individually.'));
    }
  } else {
    console.log(
      chalk.yellow('\n⚠ ffmpeg not found — skipping master stitch.') +
        chalk.gray('\n   Segments are available individually in segments/.') +
        chalk.gray('\n   Install ffmpeg for stitching: https://ffmpeg.org/download.html'),
    );
  }

  // ── Video muxing (if requested) ──────────────────────────────────
  let muxResult: MuxResult | undefined;

  if (opts.video || opts.mux) {
    const videoPath = opts.video ? resolve(opts.video) : undefined;

    if (!videoPath || !(await fileExists(videoPath))) {
      console.error(chalk.red(`\n✗ Video file not found: ${videoPath ?? '(not specified)'}`));
    } else if (!hasMaster) {
      console.log(chalk.yellow('\n⚠ No master audio to mux. Skipping video muxing.'));
    } else if (ffAvail.ffmpeg) {
      const muxedPath = join(outputDir, 'muxed.mp4');
      muxResult = await muxAudioVideo({
        videoPath,
        audioPath: join(outputDir, 'master.wav'),
        outputPath: muxedPath,
        syncPolicy,
      });
    } else {
      console.log(chalk.yellow('\n⚠ ffmpeg required for muxing. Generating helper scripts…'));
      const masterPath = join(outputDir, 'master.wav');
      const muxedPath = join(outputDir, 'muxed.mp4');
      await generateMuxScripts(videoPath, masterPath, muxedPath, syncPolicy, outputDir);
      console.log(chalk.green('   ✅ Helper scripts generated in ffmpeg/'));
    }
  }

  // ── Generate all output files ─────────────────────────────────────
  console.log(chalk.cyan('\n📦 Generating output files…'));

  await writeAllOutputs({
    outputDir,
    title: rawTitle,
    voiceId,
    template: template,
    language,
    mock: isMock,
    results,
    segments,
    hasMaster,
    muxResult,
  });

  console.log(chalk.green('   ✅ manifest.json'));
  console.log(chalk.green('   ✅ timeline.json'));
  console.log(chalk.green('   ✅ review.html'));
  console.log(chalk.green('   ✅ description.txt'));
  if (results.some((r) => r.duration > 0)) {
    console.log(chalk.green('   ✅ chapters.txt'));
    console.log(chalk.green('   ✅ captions.srt'));
  }

  // ── Summary ───────────────────────────────────────────────────────
  const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
  const totalDur = results.reduce((s, r) => s + r.duration, 0).toFixed(1);

  console.log(chalk.bold('\n╔══════════════════════════════════════════════════╗'));
  console.log(chalk.bold('║') + chalk.green.bold('   ✅ Build complete!                              ') + chalk.bold('║'));
  console.log(chalk.bold('╚══════════════════════════════════════════════════╝'));
  console.log(chalk.gray(`   Output:    ${outputDir}`));
  console.log(chalk.gray(`   Segments:  ${results.length}`));
  console.log(chalk.gray(`   Duration:  ${totalDur}s`));
  console.log(chalk.gray(`   Time:      ${elapsed}s`));
  if (muxResult?.success) console.log(chalk.gray(`   Video:     ${muxResult.outputPath}`));
  console.log(chalk.gray(`   Review:    ${join(outputDir, 'review.html')}`));
  console.log('');
}
```

### src/commands/replace-audio.ts

```typescript
/**
 * `voiceai-vo replace-audio` — mux audio into an existing video.
 */
import { resolve, join, dirname } from 'node:path';
import chalk from 'chalk';
import {
  checkFfmpeg,
  muxAudioVideo,
  generateMuxScripts,
  type SyncPolicy,
} from '../ffmpeg.js';
import { fileExists, writeOutputFile, ensureDir } from '../utils.js';

/* ------------------------------------------------------------------ */
/*  Option types                                                       */
/* ------------------------------------------------------------------ */

export interface ReplaceAudioOptions {
  video: string;
  audio: string;
  out?: string;
  sync?: string;
}

/* ------------------------------------------------------------------ */
/*  Command handler                                                    */
/* ------------------------------------------------------------------ */

export async function replaceAudioCommand(opts: ReplaceAudioOptions): Promise<void> {
  // ── Validate inputs ────────────────────────────────────────────────
  if (!opts.video) {
    console.error(chalk.red('✗ --video is required. Pass the input video file.'));
    process.exit(1);
  }

  if (!opts.audio) {
    console.error(chalk.red('✗ --audio is required. Pass the audio file to mux in.'));
    process.exit(1);
  }

  const videoPath = resolve(opts.video);
  const audioPath = resolve(opts.audio);

  if (!(await fileExists(videoPath))) {
    console.error(chalk.red(`✗ Video not found: ${videoPath}`));
    process.exit(1);
  }

  if (!(await fileExists(audioPath))) {
    console.error(chalk.red(`✗ Audio not found: ${audioPath}`));
    process.exit(1);
  }

  const syncPolicy: SyncPolicy = (opts.sync as SyncPolicy) ?? 'shortest';
  if (!['shortest', 'pad', 'trim'].includes(syncPolicy)) {
    console.error(
      chalk.red(`✗ Invalid sync policy: "${syncPolicy}". Use: shortest, pad, or trim.`),
    );
    process.exit(1);
  }

  const outputPath = opts.out ? resolve(opts.out) : resolve(dirname(audioPath), 'muxed.mp4');
  await ensureDir(dirname(outputPath));

  // ── Check ffmpeg ──────────────────────────────────────────────────
  console.log(chalk.bold('\n╔══════════════════════════════════════════════════╗'));
  console.log(chalk.bold('║') + chalk.cyan.bold('   Voice.ai — Replace Audio                        ') + chalk.bold('║'));
  console.log(chalk.bold('╚══════════════════════════════════════════════════╝'));

  const ffAvail = await checkFfmpeg();

  if (ffAvail.ffmpeg) {
    const result = await muxAudioVideo({
      videoPath,
      audioPath,
      outputPath,
      syncPolicy,
    });

    // Save mux report next to output
    const reportPath = outputPath.replace(/\.[^.]+$/, '') + '_mux_report.json';
    await writeOutputFile(reportPath, JSON.stringify(result, null, 2));
    console.log(chalk.gray(`   Report:  ${reportPath}`));

    if (result.success) {
      console.log(
        chalk.bold('\n✅ Done!') + chalk.gray(` → ${result.outputPath}`),
      );
    } else {
      console.error(chalk.red('\n✗ Mux failed. Check the report for details.'));
      process.exit(1);
    }
  } else {
    console.log(
      chalk.yellow('\n⚠ ffmpeg not found — cannot mux directly.') +
        chalk.gray('\n   Generating helper scripts instead…'),
    );

    const scriptDir = dirname(outputPath);
    await generateMuxScripts(videoPath, audioPath, outputPath, syncPolicy, scriptDir);

    console.log(chalk.green('\n   ✅ Helper scripts generated:'));
    console.log(chalk.gray(`      ${join(scriptDir, 'ffmpeg', 'replace-audio.sh')}`));
    console.log(chalk.gray(`      ${join(scriptDir, 'ffmpeg', 'replace-audio.ps1')}`));
    console.log(
      chalk.gray(
        '\n   Install ffmpeg, then run the script for your platform.',
      ),
    );
  }
  console.log('');
}
```

### src/commands/voices.ts

```typescript
/**
 * `voiceai-vo voices` — discover available Voice.ai voices.
 */
import chalk from 'chalk';
import { VoiceAIClient, getApiKey } from '../api.js';

/* ------------------------------------------------------------------ */
/*  Option types                                                       */
/* ------------------------------------------------------------------ */

export interface VoicesOptions {
  limit?: string;
  query?: string;
  mock?: boolean;
}

/* ------------------------------------------------------------------ */
/*  Command handler                                                    */
/* ------------------------------------------------------------------ */

export async function voicesCommand(opts: VoicesOptions): Promise<void> {
  const isMock = opts.mock ?? false;

  // API key check (only when not in mock mode)
  const apiKey = getApiKey();
  if (!isMock && !apiKey) {
    console.error(
      chalk.red('✗ VOICE_AI_API_KEY not set.\n') +
        chalk.yellow('  Set it in .env or your environment, or use --mock for testing.\n') +
        chalk.gray('  Get your key at https://voice.ai/dashboard'),
    );
    process.exit(1);
  }

  const client = new VoiceAIClient({ apiKey, mock: isMock });
  const limit = opts.limit ? parseInt(opts.limit, 10) : 20;
  const query = opts.query;

  console.log(chalk.bold('\n╔══════════════════════════════════════════════════╗'));
  console.log(chalk.bold('║') + chalk.cyan.bold('   Voice.ai — Available Voices                     ') + chalk.bold('║'));
  console.log(chalk.bold('╚══════════════════════════════════════════════════╝'));
  if (isMock) console.log(chalk.yellow('   ⚡ Mock mode\n'));

  try {
    const { voices, total } = await client.listVoices({ limit, query });

    if (voices.length === 0) {
      console.log(chalk.yellow('   No voices found.'));
      if (query) console.log(chalk.gray(`   Try a different search: --query "narrator"`));
      console.log('');
      return;
    }

    // Column widths
    const idW = Math.max(4, ...voices.map((v) => v.id.length));
    const nameW = Math.max(4, ...voices.map((v) => v.name.length));

    // Header
    console.log(
      chalk.gray(
        `   ${'ID'.padEnd(idW)}  ${'NAME'.padEnd(nameW)}  LANG  DESCRIPTION`,
      ),
    );
    console.log(chalk.gray(`   ${'─'.repeat(idW)}  ${'─'.repeat(nameW)}  ────  ─────────────`));

    // Rows
    for (const v of voices) {
      const id = chalk.cyan(v.id.padEnd(idW));
      const name = chalk.white.bold(v.name.padEnd(nameW));
      const lang = chalk.gray((v.language ?? '').padEnd(4));
      const desc = chalk.gray(v.description ?? v.style ?? '');
      console.log(`   ${id}  ${name}  ${lang}  ${desc}`);
    }

    console.log(chalk.gray(`\n   Showing ${voices.length} of ${total} voices.`));
    if (query) console.log(chalk.gray(`   Filter: "${query}"`));
    console.log(
      chalk.gray('\n   💡 Use a voice ID with: voiceai-vo build --voice <ID> --input <script>'),
    );
  } catch (err) {
    console.error(chalk.red(`\n✗ Failed to fetch voices: ${err}`));
    console.error(chalk.yellow('   Try --mock to see available mock voices.'));
    process.exit(1);
  }
  console.log('');
}
```

### src/ffmpeg.ts

```typescript
/**
 * FFmpeg/FFprobe integration — probing, stitching, muxing, encoding.
 * Falls back to generating helper scripts when ffmpeg is not installed.
 */
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { join } from 'node:path';
import { writeFile } from 'node:fs/promises';
import chalk from 'chalk';
import { ensureDir, writeOutputFile } from './utils.js';

const exec = promisify(execFile);

/* ------------------------------------------------------------------ */
/*  Types                                                              */
/* ------------------------------------------------------------------ */

export type SyncPolicy = 'shortest' | 'pad' | 'trim';

export interface MuxOptions {
  videoPath: string;
  audioPath: string;
  outputPath: string;
  syncPolicy: SyncPolicy;
}

export interface MuxResult {
  success: boolean;
  outputPath: string;
  videoDuration: number | null;
  audioDuration: number | null;
  syncPolicy: SyncPolicy;
  ffmpegCommand: string;
  error?: string;
}

export interface FfmpegAvailability {
  ffmpeg: boolean;
  ffprobe: boolean;
}

/* ------------------------------------------------------------------ */
/*  Availability check                                                 */
/* ------------------------------------------------------------------ */

export async function checkFfmpeg(): Promise<FfmpegAvailability> {
  const check = async (bin: string): Promise<boolean> => {
    try {
      await exec(bin, ['-version']);
      return true;
    } catch {
      return false;
    }
  };

  const [ffmpeg, ffprobe] = await Promise.all([check('ffmpeg'), check('ffprobe')]);
  return { ffmpeg, ffprobe };
}

/* ------------------------------------------------------------------ */
/*  Probe duration                                                     */
/* ------------------------------------------------------------------ */

export async function probeDuration(filePath: string): Promise<number | null> {
  try {
    const { stdout } = await exec('ffprobe', [
      '-v', 'quiet',
      '-print_format', 'json',
      '-show_format',
      filePath,
    ]);
    const data = JSON.parse(stdout);
    const dur = parseFloat(data?.format?.duration);
    return isNaN(dur) ? null : dur;
  } catch {
    return null;
  }
}

/* ------------------------------------------------------------------ */
/*  Stitch segments into master                                        */
/* ------------------------------------------------------------------ */

export async function stitchSegments(
  segmentPaths: string[],
  outputPath: string,
): Promise<boolean> {
  // Build concat file list
  const concatDir = join(outputPath, '..', '..');
  const concatFile = join(concatDir, 'tmp', 'concat.txt');
  await ensureDir(join(concatDir, 'tmp'));

  const concatContent = segmentPaths
    .map((p) => `file '${p.replace(/'/g, "'\\''")}'`)
    .join('\n');
  await writeFile(concatFile, concatContent);

  try {
    await exec('ffmpeg', [
      '-y',
      '-f', 'concat',
      '-safe', '0',
      '-i', concatFile,
      '-c', 'copy',
      outputPath,
    ]);
    return true;
  } catch (err) {
    console.error(chalk.yellow(`   ⚠ Stitch failed, trying re-encode…`));
    try {
      // Fallback: re-encode with consistent format
      await exec('ffmpeg', [
        '-y',
        '-f', 'concat',
        '-safe', '0',
        '-i', concatFile,
        '-ar', '22050',
        '-ac', '1',
        '-sample_fmt', 's16',
        outputPath,
      ]);
      return true;
    } catch {
      return false;
    }
  }
}

/* ------------------------------------------------------------------ */
/*  Encode to mp3                                                      */
/* ------------------------------------------------------------------ */

export async function encodeToMp3(inputPath: string, outputPath: string): Promise<boolean> {
  try {
    await exec('ffmpeg', ['-y', '-i', inputPath, '-codec:a', 'libmp3lame', '-q:a', '2', outputPath]);
    return true;
  } catch {
    return false;
  }
}

/* ------------------------------------------------------------------ */
/*  Simple loudness normalization                                      */
/* ------------------------------------------------------------------ */

export async function normalizeLoudness(inputPath: string, outputPath: string): Promise<boolean> {
  try {
    // Two-pass loudnorm (integrated -16 LUFS for YouTube/podcast)
    const { stdout: analysisJson } = await exec('ffmpeg', [
      '-y', '-i', inputPath,
      '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json',
      '-f', 'null', '-',
    ]);

    // Simple single-pass normalization (good enough for MVP)
    await exec('ffmpeg', [
      '-y', '-i', inputPath,
      '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
      outputPath,
    ]);
    return true;
  } catch {
    return false;
  }
}

/* ------------------------------------------------------------------ */
/*  Mux audio into video                                               */
/* ------------------------------------------------------------------ */

function buildMuxArgs(opts: MuxOptions): string[] {
  const args = ['-y', '-i', opts.videoPath, '-i', opts.audioPath];

  switch (opts.syncPolicy) {
    case 'shortest':
      args.push('-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-map', '0:v:0', '-map', '1:a:0', '-shortest');
      break;
    case 'pad':
      // Pad audio with silence to match video — we add an apad filter
      args.push('-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-map', '0:v:0', '-map', '1:a:0', '-af', 'apad', '-shortest');
      break;
    case 'trim':
      // Trim audio to video duration — shortest does this naturally
      args.push('-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-map', '0:v:0', '-map', '1:a:0', '-shortest');
      break;
  }

  args.push(opts.outputPath);
  return args;
}

export async function muxAudioVideo(opts: MuxOptions): Promise<MuxResult> {
  const ffmpegArgs = buildMuxArgs(opts);
  const command = `ffmpeg ${ffmpegArgs.map((a) => (a.includes(' ') ? `"${a}"` : a)).join(' ')}`;

  const videoDuration = await probeDuration(opts.videoPath);
  const audioDuration = await probeDuration(opts.audioPath);

  console.log(chalk.cyan('\n🎬 Muxing audio into video…'));
  console.log(chalk.gray(`   Video: ${opts.videoPath} (${videoDuration?.toFixed(1) ?? '?'}s)`));
  console.log(chalk.gray(`   Audio: ${opts.audioPath} (${audioDuration?.toFixed(1) ?? '?'}s)`));
  console.log(chalk.gray(`   Sync:  ${opts.syncPolicy}`));

  try {
    await exec('ffmpeg', ffmpegArgs);
    console.log(chalk.green(`   ✅ Muxed → ${opts.outputPath}`));
    return {
      success: true,
      outputPath: opts.outputPath,
      videoDuration,
      audioDuration,
      syncPolicy: opts.syncPolicy,
      ffmpegCommand: command,
    };
  } catch (err) {
    const errMsg = err instanceof Error ? err.message : String(err);
    console.error(chalk.red(`   ✗ Mux failed: ${errMsg}`));
    return {
      success: false,
      outputPath: opts.outputPath,
      videoDuration,
      audioDuration,
      syncPolicy: opts.syncPolicy,
      ffmpegCommand: command,
      error: errMsg,
    };
  }
}

/* ------------------------------------------------------------------ */
/*  Fallback helper scripts (when ffmpeg not installed)                 */
/* ------------------------------------------------------------------ */

export async function generateMuxScripts(
  videoPath: string,
  audioPath: string,
  outputPath: string,
  syncPolicy: SyncPolicy,
  outDir: string,
): Promise<void> {
  const ffmpegDir = join(outDir, 'ffmpeg');
  await ensureDir(ffmpegDir);

  const args = buildMuxArgs({ videoPath, audioPath, outputPath, syncPolicy });
  const cmdString = `ffmpeg ${args.map((a) => (a.includes(' ') ? `"${a}"` : a)).join(' ')}`;

  // Bash script
  const bash = `#!/usr/bin/env bash
# Replace Audio — generated by voiceai-creator-voiceover-pipeline
# Sync policy: ${syncPolicy}
#
# Prerequisites: Install ffmpeg (https://ffmpeg.org/download.html)
#   macOS:   brew install ffmpeg
#   Ubuntu:  sudo apt install ffmpeg
#   Windows: choco install ffmpeg  OR  download from https://ffmpeg.org
#
# Usage: bash replace-audio.sh

set -euo pipefail

VIDEO_INPUT="${videoPath}"
AUDIO_INPUT="${audioPath}"
OUTPUT="${outputPath}"

echo "🎬 Muxing audio into video…"
echo "   Video: \$VIDEO_INPUT"
echo "   Audio: \$AUDIO_INPUT"
echo "   Sync:  ${syncPolicy}"
echo ""

${cmdString}

echo ""
echo "✅ Done → \$OUTPUT"
`;

  // PowerShell script
  const ps1 = `# Replace Audio — generated by voiceai-creator-voiceover-pipeline
# Sync policy: ${syncPolicy}
#
# Prerequisites: Install ffmpeg (https://ffmpeg.org/download.html)
#   Windows: choco install ffmpeg  OR  winget install ffmpeg
#
# Usage: .\\replace-audio.ps1

$ErrorActionPreference = "Stop"

$VideoInput = "${videoPath.replace(/\\/g, '\\\\')}"
$AudioInput = "${audioPath.replace(/\\/g, '\\\\')}"
$Output = "${outputPath.replace(/\\/g, '\\\\')}"

Write-Host "🎬 Muxing audio into video…"
Write-Host "   Video: $VideoInput"
Write-Host "   Audio: $AudioInput"
Write-Host "   Sync:  ${syncPolicy}"
Write-Host ""

${cmdString}

Write-Host ""
Write-Host "✅ Done → $Output"
`;

  await writeOutputFile(join(ffmpegDir, 'replace-audio.sh'), bash);
  await writeOutputFile(join(ffmpegDir, 'replace-audio.ps1'), ps1);
}
```

### src/outputs.ts

```typescript
/**
 * Output file generators — manifest, timeline, review page, chapters, captions, description.
 */
import { join } from 'node:path';
import { type Segment } from './chunking.js';
import { type RenderResult } from './render.js';
import { type MuxResult } from './ffmpeg.js';
import {
  writeOutputFile,
  youtubeTimestamp,
  srtTimestamp,
  formatDuration,
} from './utils.js';

/* ------------------------------------------------------------------ */
/*  Manifest                                                           */
/* ------------------------------------------------------------------ */

export interface ManifestData {
  title: string;
  voice_id: string;
  voice_name?: string;
  template?: string;
  language: string;
  mock: boolean;
  segments: {
    index: number;
    title: string;
    source_text: string;
    text_hash: string;
    file_path: string;
    duration_seconds: number;
  }[];
  created_at: string;
  total_duration_seconds: number;
}

export function buildManifest(
  title: string,
  voiceId: string,
  voiceName: string | undefined,
  template: string | undefined,
  language: string,
  mock: boolean,
  results: RenderResult[],
): ManifestData {
  const totalDuration = results.reduce((s, r) => s + r.duration, 0);
  return {
    title,
    voice_id: voiceId,
    voice_name: voiceName,
    template,
    language,
    mock,
    segments: results.map((r) => ({
      index: r.segment.index,
      title: r.segment.title,
      source_text: r.segment.text,
      text_hash: r.segment.hash,
      file_path: r.fileName,
      duration_seconds: r.duration,
    })),
    created_at: new Date().toISOString(),
    total_duration_seconds: totalDuration,
  };
}

/* ------------------------------------------------------------------ */
/*  Timeline                                                           */
/* ------------------------------------------------------------------ */

export interface TimelineEntry {
  index: number;
  title: string;
  start_seconds: number;
  duration_seconds: number;
  end_seconds: number;
}

export interface TimelineData {
  segments: TimelineEntry[];
  total_duration_seconds: number;
  has_durations: boolean;
}

export function buildTimeline(results: RenderResult[]): TimelineData {
  const hasDurations = results.every((r) => r.duration > 0);
  let cursor = 0;
  const segments: TimelineEntry[] = results.map((r) => {
    const entry: TimelineEntry = {
      index: r.segment.index,
      title: r.segment.title,
      start_seconds: cursor,
      duration_seconds: r.duration,
      end_seconds: cursor + r.duration,
    };
    cursor += r.duration;
    return entry;
  });

  return {
    segments,
    total_duration_seconds: cursor,
    has_durations: hasDurations,
  };
}

/* ------------------------------------------------------------------ */
/*  Chapters (YouTube-friendly)                                        */
/* ------------------------------------------------------------------ */

export function buildChapters(timeline: TimelineData): string | null {
  if (!timeline.has_durations) return null;

  const lines = timeline.segments.map(
    (s) => `${youtubeTimestamp(s.start_seconds)} ${s.title}`,
  );
  return lines.join('\n');
}

/* ------------------------------------------------------------------ */
/*  Captions (SRT)                                                     */
/* ------------------------------------------------------------------ */

export function buildCaptionsSrt(
  timeline: TimelineData,
  segments: Segment[],
): string | null {
  if (!timeline.has_durations) return null;

  const blocks = timeline.segments.map((t, i) => {
    const segText = segments[i]?.text ?? '';
    // Truncate very long segments to a summary line for caption blocks
    const captionText =
      segText.length > 200 ? segText.slice(0, 197) + '...' : segText;
    return `${i + 1}\n${srtTimestamp(t.start_seconds)} --> ${srtTimestamp(t.end_seconds)}\n${captionText}`;
  });

  return blocks.join('\n\n');
}

/* ------------------------------------------------------------------ */
/*  Description (YouTube/podcast)                                      */
/* ------------------------------------------------------------------ */

export function buildDescription(
  title: string,
  chapters: string | null,
): string {
  let desc = `${title}\n${'='.repeat(title.length)}\n\n`;

  if (chapters) {
    desc += `Chapters:\n${chapters}\n\n`;
  }

  desc += `---\nVoiceover generated with Voice.ai — https://voice.ai\n`;
  return desc;
}

/* ------------------------------------------------------------------ */
/*  Review HTML (the "wow" deliverable)                                */
/* ------------------------------------------------------------------ */

export function buildReviewHtml(
  title: string,
  results: RenderResult[],
  timeline: TimelineData,
  hasMaster: boolean,
  voiceId: string,
  mock: boolean,
): string {
  const segmentCards = results
    .map((r) => {
      const t = timeline.segments.find((s) => s.index === r.segment.index);
      const dur = t ? formatDuration(t.duration_seconds) : '—';
      return `
      <div class="segment-card">
        <div class="segment-header">
          <span class="segment-num">${String(r.segment.index).padStart(2, '0')}</span>
          <h3>${escapeHtml(r.segment.title)}</h3>
          <span class="segment-dur">${dur}</span>
        </div>
        <audio controls preload="metadata" src="segments/${escapeHtml(r.fileName)}"></audio>
        <details>
          <summary>View script text</summary>
          <p class="segment-text">${escapeHtml(r.segment.text)}</p>
        </details>
        <code class="regen-hint">voiceai-vo build --input &lt;script&gt; --voice ${escapeHtml(voiceId)} --force</code>
      </div>`;
    })
    .join('\n');

  const masterSection = hasMaster
    ? `
    <section class="master-section">
      <h2>🎧 Master Audio</h2>
      <audio controls preload="metadata" src="master.wav" style="width:100%"></audio>
    </section>`
    : '';

  const totalDur = formatDuration(timeline.total_duration_seconds);
  const mockBadge = mock
    ? '<span class="badge badge-mock">MOCK MODE</span>'
    : '';

  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(title)} — Voiceover Review</title>
  <style>
    :root {
      --bg: #0f0f13;
      --surface: #1a1a24;
      --border: #2a2a3a;
      --text: #e8e8f0;
      --text-dim: #8888a0;
      --accent: #6c5ce7;
      --accent-glow: #7c6cf7;
      --success: #00d2a0;
      --radius: 12px;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 2rem 1rem;
    }
    .container { max-width: 800px; margin: 0 auto; }
    header {
      text-align: center;
      margin-bottom: 2.5rem;
      padding: 2rem 1rem;
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
      border-radius: var(--radius);
      border: 1px solid var(--border);
    }
    header h1 {
      font-size: 1.8rem;
      font-weight: 700;
      margin-bottom: 0.5rem;
      background: linear-gradient(135deg, var(--accent-glow), var(--success));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    header .meta {
      color: var(--text-dim);
      font-size: 0.9rem;
    }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-left: 0.5rem;
    }
    .badge-mock { background: #ff9f43; color: #000; }
    .master-section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.5rem;
      margin-bottom: 2rem;
    }
    .master-section h2 { margin-bottom: 1rem; font-size: 1.2rem; }
    .segment-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.25rem;
      margin-bottom: 1rem;
      transition: border-color 0.2s;
    }
    .segment-card:hover { border-color: var(--accent); }
    .segment-header {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 0.75rem;
    }
    .segment-num {
      background: var(--accent);
      color: #fff;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.8rem;
      font-weight: 700;
      flex-shrink: 0;
    }
    .segment-header h3 { flex: 1; font-size: 1rem; font-weight: 600; }
    .segment-dur { color: var(--text-dim); font-size: 0.85rem; }
    audio {
      width: 100%;
      height: 36px;
      margin-bottom: 0.5rem;
      border-radius: 6px;
    }
    details { margin-top: 0.5rem; }
    details summary {
      cursor: pointer;
      color: var(--text-dim);
      font-size: 0.85rem;
      user-select: none;
    }
    details summary:hover { color: var(--text); }
    .segment-text {
      margin-top: 0.75rem;
      padding: 1rem;
      background: var(--bg);
      border-radius: 8px;
      font-size: 0.9rem;
      line-height: 1.7;
      white-space: pre-wrap;
    }
    .regen-hint {
      display: block;
      margin-top: 0.5rem;
      padding: 0.5rem 0.75rem;
      background: var(--bg);
      border-radius: 6px;
      font-size: 0.75rem;
      color: var(--text-dim);
      overflow-x: auto;
    }
    footer {
      text-align: center;
      margin-top: 3rem;
      padding-top: 1.5rem;
      border-top: 1px solid var(--border);
      color: var(--text-dim);
      font-size: 0.85rem;
    }
    footer a { color: var(--accent-glow); text-decoration: none; }
    footer a:hover { text-decoration: underline; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>${escapeHtml(title)}</h1>
      <p class="meta">
        ${results.length} segments · ${totalDur} total · voice: <code>${escapeHtml(voiceId)}</code>
        ${mockBadge}
      </p>
    </header>

    ${masterSection}

    <section>
      <h2 style="margin-bottom: 1rem; font-size: 1.2rem;">📝 Segments</h2>
      ${segmentCards}
    </section>

    <footer>
      <p>Generated by <a href="https://voice.ai">Voice.ai</a> Creator Voiceover Pipeline</p>
    </footer>
  </div>
</body>
</html>`;
}

function escapeHtml(text: string): string {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/* ------------------------------------------------------------------ */
/*  Write all output files                                             */
/* ------------------------------------------------------------------ */

export interface WriteOutputsOptions {
  outputDir: string;
  title: string;
  voiceId: string;
  voiceName?: string;
  template?: string;
  language: string;
  mock: boolean;
  results: RenderResult[];
  segments: Segment[];
  hasMaster: boolean;
  muxResult?: MuxResult;
}

export async function writeAllOutputs(opts: WriteOutputsOptions): Promise<void> {
  const {
    outputDir,
    title,
    voiceId,
    voiceName,
    template,
    language,
    mock,
    results,
    segments,
    hasMaster,
    muxResult,
  } = opts;

  // Manifest
  const manifest = buildManifest(title, voiceId, voiceName, template, language, mock, results);
  await writeOutputFile(join(outputDir, 'manifest.json'), JSON.stringify(manifest, null, 2));

  // Timeline
  const timeline = buildTimeline(results);
  await writeOutputFile(join(outputDir, 'timeline.json'), JSON.stringify(timeline, null, 2));

  // Chapters
  const chapters = buildChapters(timeline);
  if (chapters) {
    await writeOutputFile(join(outputDir, 'chapters.txt'), chapters);
  }

  // Captions (SRT)
  const captions = buildCaptionsSrt(timeline, segments);
  if (captions) {
    await writeOutputFile(join(outputDir, 'captions.srt'), captions);
  }

  // Description
  const description = buildDescription(title, chapters);
  await writeOutputFile(join(outputDir, 'description.txt'), description);

  // Review HTML
  const reviewHtml = buildReviewHtml(title, results, timeline, hasMaster, voiceId, mock);
  await writeOutputFile(join(outputDir, 'review.html'), reviewHtml);

  // Mux report (if applicable)
  if (muxResult) {
    await writeOutputFile(join(outputDir, 'mux_report.json'), JSON.stringify(muxResult, null, 2));
  }
}
```

### src/render.ts

```typescript
/**
 * TTS rendering pipeline — sends segments to Voice.ai and manages caching.
 */
import { join } from 'node:path';
import { readFile } from 'node:fs/promises';
import chalk from 'chalk';
import { type Segment } from './chunking.js';
import { type VoiceAIClient, type TTSResponse } from './api.js';
import { probeDuration } from './ffmpeg.js';
import { zeroPad, slugify, contentHash, ensureDir, writeOutputFile, fileExists } from './utils.js';

/* ------------------------------------------------------------------ */
/*  Types                                                              */
/* ------------------------------------------------------------------ */

export interface RenderOptions {
  voiceId: string;
  outputDir: string;
  force: boolean;
  mock: boolean;
  language?: string;
}

export interface RenderResult {
  segment: Segment;
  filePath: string;
  fileName: string;
  cached: boolean;
  duration: number;
}

interface CacheManifest {
  [segmentKey: string]: {
    hash: string;
    file: string;
    duration: number;
  };
}

/* ------------------------------------------------------------------ */
/*  Cache management                                                   */
/* ------------------------------------------------------------------ */

function cacheManifestPath(outputDir: string): string {
  return join(outputDir, 'segments', '.cache.json');
}

async function loadCacheManifest(outputDir: string): Promise<CacheManifest> {
  const path = cacheManifestPath(outputDir);
  if (await fileExists(path)) {
    try {
      const raw = await readFile(path, 'utf-8');
      return JSON.parse(raw) as CacheManifest;
    } catch {
      return {};
    }
  }
  return {};
}

async function saveCacheManifest(outputDir: string, manifest: CacheManifest): Promise<void> {
  await writeOutputFile(cacheManifestPath(outputDir), JSON.stringify(manifest, null, 2));
}

/* ------------------------------------------------------------------ */
/*  Segment rendering                                                  */
/* ------------------------------------------------------------------ */

function segmentFileName(segment: Segment): string {
  return `${zeroPad(segment.index)}-${segment.slug || slugify(segment.title)}.wav`;
}

function segmentCacheKey(segment: Segment): string {
  return `${zeroPad(segment.index)}-${segment.slug}`;
}

export async function renderSegments(
  segments: Segment[],
  client: VoiceAIClient,
  options: RenderOptions,
): Promise<RenderResult[]> {
  const segDir = join(options.outputDir, 'segments');
  await ensureDir(segDir);

  // Load cache
  const cache = options.force ? {} : await loadCacheManifest(options.outputDir);
  const results: RenderResult[] = [];
  let cachedCount = 0;
  let newCount = 0;

  // Determine what needs rendering
  for (const segment of segments) {
    const key = segmentCacheKey(segment);
    const fileName = segmentFileName(segment);
    const filePath = join(segDir, fileName);
    const currentHash = segment.hash;

    // Check cache: hash match + file exists
    if (
      !options.force &&
      cache[key]?.hash === currentHash &&
      cache[key]?.file === fileName &&
      (await fileExists(filePath))
    ) {
      cachedCount++;
      results.push({
        segment,
        filePath,
        fileName,
        cached: true,
        duration: cache[key].duration,
      });
    } else {
      newCount++;
      results.push({
        segment,
        filePath,
        fileName,
        cached: false,
        duration: 0,
      });
    }
  }

  // Progress header
  const mockLabel = options.mock ? chalk.yellow(' [mock]') : '';
  console.log(
    chalk.cyan(`\n🎙  Rendering ${segments.length} segments…`) +
      chalk.gray(` (${cachedCount} cached, ${newCount} new)`) +
      mockLabel,
  );

  // Render new segments
  const updatedCache: CacheManifest = { ...cache };

  for (const result of results) {
    if (result.cached) {
      console.log(chalk.gray(`   ✓ ${result.fileName} (cached)`));
      continue;
    }

    const { segment } = result;
    process.stdout.write(chalk.white(`   ⏳ ${result.fileName}…`));

    try {
      const ttsResponse: TTSResponse = await client.generateSpeech({
        text: segment.text,
        voice_id: options.voiceId,
        audio_format: 'wav',
        language: options.language,
      });

      await writeOutputFile(result.filePath, ttsResponse.audio_data);

      // Get accurate duration from ffprobe if available, else use API estimate
      const probed = await probeDuration(result.filePath);
      result.duration = probed ?? ttsResponse.duration_seconds;

      // Update cache
      updatedCache[segmentCacheKey(segment)] = {
        hash: segment.hash,
        file: result.fileName,
        duration: ttsResponse.duration_seconds,
      };

      process.stdout.write(
        `\r   ${chalk.green('✓')} ${result.fileName} ${chalk.gray(`(${ttsResponse.duration_seconds.toFixed(1)}s)`)}\n`,
      );
    } catch (err) {
      process.stdout.write(`\r   ${chalk.red('✗')} ${result.fileName}\n`);
      throw new Error(`Failed to render segment "${segment.title}": ${err}`);
    }
  }

  // Save updated cache
  await saveCacheManifest(options.outputDir, updatedCache);

  const totalDuration = results.reduce((sum, r) => sum + r.duration, 0);
  console.log(
    chalk.green(`\n   ✅ All segments rendered`) +
      chalk.gray(` — total duration: ${totalDuration.toFixed(1)}s`),
  );

  return results;
}
```

### src/utils.test.ts

```typescript
/**
 * Tests for utility functions — slugify, hashing, formatting.
 */
import { describe, it, expect } from 'vitest';
import {
  slugify,
  zeroPad,
  contentHash,
  formatDuration,
  youtubeTimestamp,
  srtTimestamp,
} from './utils.js';

/* ------------------------------------------------------------------ */
/*  slugify                                                            */
/* ------------------------------------------------------------------ */

describe('slugify', () => {
  it('converts simple text to slug', () => {
    expect(slugify('Hello World')).toBe('hello-world');
  });

  it('removes special characters', () => {
    expect(slugify('What!? A Test...')).toBe('what-a-test');
  });

  it('handles apostrophes', () => {
    expect(slugify("It's a Creator's Life")).toBe('its-a-creators-life');
  });

  it('collapses multiple hyphens', () => {
    expect(slugify('too   many   spaces')).toBe('too-many-spaces');
  });

  it('strips leading and trailing hyphens', () => {
    expect(slugify('---hello---')).toBe('hello');
  });

  it('truncates to 60 characters', () => {
    const long = 'a'.repeat(100);
    expect(slugify(long).length).toBeLessThanOrEqual(60);
  });

  it('handles empty string', () => {
    expect(slugify('')).toBe('');
  });

  it('handles unicode characters', () => {
    const result = slugify('Über Cool Ñoño');
    expect(result).toBe('ber-cool-o-o');
  });
});

/* ------------------------------------------------------------------ */
/*  zeroPad                                                            */
/* ------------------------------------------------------------------ */

describe('zeroPad', () => {
  it('pads single digit', () => {
    expect(zeroPad(3)).toBe('003');
  });

  it('pads double digit', () => {
    expect(zeroPad(42)).toBe('042');
  });

  it('does not pad triple digit', () => {
    expect(zeroPad(100)).toBe('100');
  });

  it('supports custom width', () => {
    expect(zeroPad(5, 5)).toBe('00005');
  });
});

/* ------------------------------------------------------------------ */
/*  contentHash                                                        */
/* ------------------------------------------------------------------ */

describe('contentHash', () => {
  it('produces consistent hash for same input', () => {
    const h1 = contentHash('hello', 'world');
    const h2 = contentHash('hello', 'world');
    expect(h1).toBe(h2);
  });

  it('produces different hash for different input', () => {
    const h1 = contentHash('hello', 'world');
    const h2 = contentHash('hello', 'earth');
    expect(h1).not.toBe(h2);
  });

  it('returns 16-char hex string', () => {
    const h = contentHash('test');
    expect(h).toMatch(/^[0-9a-f]{16}$/);
  });

  it('handles single argument', () => {
    const h = contentHash('single');
    expect(h).toMatch(/^[0-9a-f]{16}$/);
  });

  it('handles many arguments', () => {
    const h = contentHash('a', 'b', 'c', 'd', 'e');
    expect(h).toMatch(/^[0-9a-f]{16}$/);
  });
});

/* ------------------------------------------------------------------ */
/*  formatDuration                                                     */
/* ------------------------------------------------------------------ */

describe('formatDuration', () => {
  it('formats seconds under a minute', () => {
    expect(formatDuration(45)).toBe('0:45');
  });

  it('formats minutes', () => {
    expect(formatDuration(125)).toBe('2:05');
  });

  it('formats hours', () => {
    expect(formatDuration(3661)).toBe('1:01:01');
  });

  it('handles zero', () => {
    expect(formatDuration(0)).toBe('0:00');
  });
});

/* ------------------------------------------------------------------ */
/*  youtubeTimestamp                                                    */
/* ------------------------------------------------------------------ */

describe('youtubeTimestamp', () => {
  it('formats zero as 0:00', () => {
    expect(youtubeTimestamp(0)).toBe('0:00');
  });

  it('formats minutes correctly', () => {
    expect(youtubeTimestamp(90)).toBe('1:30');
  });

  it('formats hours correctly', () => {
    expect(youtubeTimestamp(7200)).toBe('2:00:00');
  });
});

/* ------------------------------------------------------------------ */
/*  srtTimestamp                                                        */
/* ------------------------------------------------------------------ */

describe('srtTimestamp', () => {
  it('formats zero', () => {
    expect(srtTimestamp(0)).toBe('00:00:00,000');
  });

  it('formats fractional seconds', () => {
    expect(srtTimestamp(1.5)).toBe('00:00:01,500');
  });

  it('formats minutes and hours', () => {
    expect(srtTimestamp(3723.25)).toBe('01:02:03,250');
  });
});
```

### src/utils.ts

```typescript
/**
 * Shared utilities: slugify, hashing, formatting, file helpers.
 */
import { createHash } from 'node:crypto';
import { mkdir, writeFile, readFile, stat } from 'node:fs/promises';
import { dirname } from 'node:path';

/* ------------------------------------------------------------------ */
/*  String helpers                                                     */
/* ------------------------------------------------------------------ */

/** Slugify a string for safe filenames and directory names. */
export function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/['']/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 60);
}

/** Zero-pad a number (e.g. 3 → "003"). */
export function zeroPad(n: number, width = 3): string {
  return String(n).padStart(width, '0');
}

/* ------------------------------------------------------------------ */
/*  Hashing                                                            */
/* ------------------------------------------------------------------ */

/** SHA-256 content hash (first 16 hex chars). */
export function contentHash(...parts: string[]): string {
  const h = createHash('sha256');
  for (const p of parts) h.update(p);
  return h.digest('hex').slice(0, 16);
}

/* ------------------------------------------------------------------ */
/*  Duration / timestamp formatting                                    */
/* ------------------------------------------------------------------ */

/** Format seconds → "M:SS" or "H:MM:SS". */
export function formatDuration(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = Math.floor(seconds % 60);
  if (h > 0) return `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  return `${m}:${String(s).padStart(2, '0')}`;
}

/** Format seconds → "HH:MM:SS" (YouTube chapter format). */
export function formatTimestamp(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = Math.floor(seconds % 60);
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
}

/** Format seconds → YouTube-friendly "M:SS" or "H:MM:SS" (no leading zero on hours). */
export function youtubeTimestamp(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = Math.floor(seconds % 60);
  if (h > 0) return `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  return `${m}:${String(s).padStart(2, '0')}`;
}

/** Format seconds → SRT timestamp "HH:MM:SS,mmm". */
export function srtTimestamp(seconds: number): string {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  const s = Math.floor(seconds % 60);
  const ms = Math.round((seconds % 1) * 1000);
  return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(ms).padStart(3, '0')}`;
}

/* ------------------------------------------------------------------ */
/*  File system helpers                                                */
/* ------------------------------------------------------------------ */

/** Create directory (recursive). */
export async function ensureDir(dirPath: string): Promise<void> {
  await mkdir(dirPath, { recursive: true });
}

/** Write file, creating parent directories as needed. */
export async function writeOutputFile(filePath: string, content: string | Buffer): Promise<void> {
  await ensureDir(dirname(filePath));
  await writeFile(filePath, content);
}

/** Check if a path exists. */
export async function fileExists(filePath: string): Promise<boolean> {
  try {
    await stat(filePath);
    return true;
  } catch {
    return false;
  }
}

/** Read a text file to string. */
export async function readTextFile(filePath: string): Promise<string> {
  return readFile(filePath, 'utf-8');
}
```

### templates/podcast_intro.txt

```text
Welcome to the show! I'm really excited about today's topic. If you're new here, this is where we break down the tools and strategies that help creators level up. Let's dive right in.
```

### templates/shortform_hook.txt

```text
Wait — before you scroll, you need to hear this.
```

### templates/youtube_intro.txt

```text
Hey there! Welcome to the video. Before we jump in, make sure you hit that subscribe button and turn on notifications — you won't want to miss what's coming up. Alright, let's get into it.
```

### templates/youtube_outro.txt

```text
And that's a wrap! If you found this valuable, drop a like and leave a comment letting me know your biggest takeaway. I read every single one. Don't forget to subscribe, and I'll see you in the next video. Peace!
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "sourceMap": true,
    "resolveJsonModule": true,
    "isolatedModules": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "out", "tmp"]
}
```

### vitest.config.ts

```typescript
import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    include: ['src/**/*.test.ts'],
    environment: 'node',
  },
});
```

### voiceai-vo.cjs

```
#!/usr/bin/env node
"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __commonJS = (cb, mod) => function __require() {
  return mod || (0, cb[__getOwnPropNames(cb)[0]])((mod = { exports: {} }).exports, mod), mod.exports;
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));

// node_modules/dotenv/package.json
var require_package = __commonJS({
  "node_modules/dotenv/package.json"(exports2, module2) {
    module2.exports = {
      name: "dotenv",
      version: "16.6.1",
      description: "Loads environment variables from .env file",
      main: "lib/main.js",
      types: "lib/main.d.ts",
      exports: {
        ".": {
          types: "./lib/main.d.ts",
          require: "./lib/main.js",
          default: "./lib/main.js"
        },
        "./config": "./config.js",
        "./config.js": "./config.js",
        "./lib/env-options": "./lib/env-options.js",
        "./lib/env-options.js": "./lib/env-options.js",
        "./lib/cli-options": "./lib/cli-options.js",
        "./lib/cli-options.js": "./lib/cli-options.js",
        "./package.json": "./package.json"
      },
      scripts: {
        "dts-check": "tsc --project tests/types/tsconfig.json",
        lint: "standard",
        pretest: "npm run lint && npm run dts-check",
        test: "tap run --allow-empty-coverage --disable-coverage --timeout=60000",
        "test:coverage": "tap run --show-full-coverage --timeout=60000 --coverage-report=text --coverage-report=lcov",
        prerelease: "npm test",
        release: "standard-version"
      },
      repository: {
        type: "git",
        url: "git://github.com/motdotla/dotenv.git"
      },
      homepage: "https://github.com/motdotla/dotenv#readme",
      funding: "https://dotenvx.com",
      keywords: [
        "dotenv",
        "env",
        ".env",
        "environment",
        "variables",
        "config",
        "settings"
      ],
      readmeFilename: "README.md",
      license: "BSD-2-Clause",
      devDependencies: {
        "@types/node": "^18.11.3",
        decache: "^4.6.2",
        sinon: "^14.0.1",
        standard: "^17.0.0",
        "standard-version": "^9.5.0",
        tap: "^19.2.0",
        typescript: "^4.8.4"
      },
      engines: {
        node: ">=12"
      },
      browser: {
        fs: false
      }
    };
  }
});

// node_modules/dotenv/lib/main.js
var require_main = __commonJS({
  "node_modules/dotenv/lib/main.js"(exports2, module2) {
    var fs = require("fs");
    var path = require("path");
    var os2 = require("os");
    var crypto = require("crypto");
    var packageJson = require_package();
    var version = packageJson.version;
    var LINE = /(?:^|^)\s*(?:export\s+)?([\w.-]+)(?:\s*=\s*?|:\s+?)(\s*'(?:\\'|[^'])*'|\s*"(?:\\"|[^"])*"|\s*`(?:\\`|[^`])*`|[^#\r\n]+)?\s*(?:#.*)?(?:$|$)/mg;
    function parse(src) {
      const obj = {};
      let lines = src.toString();
      lines = lines.replace(/\r\n?/mg, "\n");
      let match;
      while ((match = LINE.exec(lines)) != null) {
        const key = match[1];
        let value = match[2] || "";
        value = value.trim();
        const maybeQuote = value[0];
        value = value.replace(/^(['"`])([\s\S]*)\1$/mg, "$2");
        if (maybeQuote === '"') {
          value = value.replace(/\\n/g, "\n");
          value = value.replace(/\\r/g, "\r");
        }
        obj[key] = value;
      }
      return obj;
    }
    function _parseVault(options) {
      options = options || {};
      const vaultPath = _vaultPath(options);
      options.path = vaultPath;
      const result = DotenvModule.configDotenv(options);
      if (!result.parsed) {
        const err = new Error(`MISSING_DATA: Cannot parse ${vaultPath} for an unknown reason`);
        err.code = "MISSING_DATA";
        throw err;
      }
      const keys = _dotenvKey(options).split(",");
      const length = keys.length;
      let decrypted;
      for (let i = 0; i < length; i++) {
        try {
          const key = keys[i].trim();
          const attrs = _instructions(result, key);
          decrypted = DotenvModule.decrypt(attrs.ciphertext, attrs.key);
          break;
        } catch (error) {
          if (i + 1 >= length) {
            throw error;
          }
        }
      }
      return DotenvModule.parse(decrypted);
    }
    function _warn(message) {
      console.log(`[dotenv@${version}][WARN] ${message}`);
    }
    function _debug(message) {
      console.log(`[dotenv@${version}][DEBUG] ${message}`);
    }
    function _log(message) {
      console.log(`[dotenv@${version}] ${message}`);
    }
    function _dotenvKey(options) {
      if (options && options.DOTENV_KEY && options.DOTENV_KEY.length > 0) {
        return options.DOTENV_KEY;
      }
      if (process.env.DOTENV_KEY && process.env.DOTENV_KEY.length > 0) {
        return process.env.DOTENV_KEY;
      }
      return "";
    }
    function _instructions(result, dotenvKey) {
      let uri;
      try {
        uri = new URL(dotenvKey);
      } catch (error) {
        if (error.code === "ERR_INVALID_URL") {
          const err = new Error("INVALID_DOTENV_KEY: Wrong format. Must be in valid uri format like dotenv://:key_1234@dotenvx.com/vault/.env.vault?environment=development");
          err.code = "INVALID_DOTENV_KEY";
          throw err;
        }
        throw error;
      }
      const key = uri.password;
      if (!key) {
        const err = new Error("INVALID_DOTENV_KEY: Missing key part");
        err.code = "INVALID_DOTENV_KEY";
        throw err;
      }
      const environment = uri.searchParams.get("environment");
      if (!environment) {
        const err = new Error("INVALID_DOTENV_KEY: Missing environment part");
        err.code = "INVALID_DOTENV_KEY";
        throw err;
      }
      const environmentKey = `DOTENV_VAULT_${environment.toUpperCase()}`;
      const ciphertext = result.parsed[environmentKey];
      if (!ciphertext) {
        const err = new Error(`NOT_FOUND_DOTENV_ENVIRONMENT: Cannot locate environment ${environmentKey} in your .env.vault file.`);
        err.code = "NOT_FOUND_DOTENV_ENVIRONMENT";
        throw err;
      }
      return { ciphertext, key };
    }
    function _vaultPath(options) {
      let possibleVaultPath = null;
      if (options && options.path && options.path.length > 0) {
        if (Array.isArray(options.path)) {
          for (const filepath of options.path) {
            if (fs.existsSync(filepath)) {
              possibleVaultPath = filepath.endsWith(".vault") ? filepath : `${filepath}.vault`;
            }
          }
        } else {
          possibleVaultPath = options.path.endsWith(".vault") ? options.path : `${options.path}.vault`;
        }
      } else {
        possibleVaultPath = path.resolve(process.cwd(), ".env.vault");
      }
      if (fs.existsSync(possibleVaultPath)) {
        return possibleVaultPath;
      }
      return null;
    }
    function _resolveHome(envPath) {
      return envPath[0] === "~" ? path.join(os2.homedir(), envPath.slice(1)) : envPath;
    }
    function _configVault(options) {
      const debug = Boolean(options && options.debug);
      const quiet = options && "quiet" in options ? options.quiet : true;
      if (debug || !quiet) {
        _log("Loading env from encrypted .env.vault");
      }
      const parsed = DotenvModule._parseVault(options);
      let processEnv = process.env;
      if (options && options.processEnv != null) {
        processEnv = options.processEnv;
      }
      DotenvModule.populate(processEnv, parsed, options);
      return { parsed };
    }
    function configDotenv(options) {
      const dotenvPath = path.resolve(process.cwd(), ".env");
      let encoding = "utf8";
      const debug = Boolean(options && options.debug);
      const quiet = options && "quiet" in options ? options.quiet : true;
      if (options && options.encoding) {
        encoding = options.encoding;
      } else {
        if (debug) {
          _debug("No encoding is specified. UTF-8 is used by default");
        }
      }
      let optionPaths = [dotenvPath];
      if (options && options.path) {
        if (!Array.isArray(options.path)) {
          optionPaths = [_resolveHome(options.path)];
        } else {
          optionPaths = [];
          for (const filepath of options.path) {
            optionPaths.push(_resolveHome(filepath));
          }
        }
      }
      let lastError;
      const parsedAll = {};
      for (const path2 of optionPaths) {
        try {
          const parsed = DotenvModule.parse(fs.readFileSync(path2, { encoding }));
          DotenvModule.populate(parsedAll, parsed, options);
        } catch (e) {
          if (debug) {
            _debug(`Failed to load ${path2} ${e.message}`);
          }
          lastError = e;
        }
      }
      let processEnv = process.env;
      if (options && options.processEnv != null) {
        processEnv = options.processEnv;
      }
      DotenvModule.populate(processEnv, parsedAll, options);
      if (debug || !quiet) {
        const keysCount = Object.keys(parsedAll).length;
        const shortPaths = [];
        for (const filePath of optionPaths) {
          try {
            const relative = path.relative(process.cwd(), filePath);
            shortPaths.push(relative);
          } catch (e) {
            if (debug) {
              _debug(`Failed to load ${filePath} ${e.message}`);
            }
            lastError = e;
          }
        }
        _log(`injecting env (${keysCount}) from ${shortPaths.join(",")}`);
      }
      if (lastError) {
        return { parsed: parsedAll, error: lastError };
      } else {
        return { parsed: parsedAll };
      }
    }
    function config2(options) {
      if (_dotenvKey(options).length === 0) {
        return DotenvModule.configDotenv(options);
      }
      const vaultPath = _vaultPath(options);
      if (!vaultPath) {
        _warn(`You set DOTENV_KEY but you are missing a .env.vault file at ${vaultPath}. Did you forget to build it?`);
        return DotenvModule.configDotenv(options);
      }
      return DotenvModule._configVault(options);
    }
    function decrypt(encrypted, keyStr) {
      const key = Buffer.from(keyStr.slice(-64), "hex");
      let ciphertext = Buffer.from(encrypted, "base64");
      const nonce = ciphertext.subarray(0, 12);
      const authTag = ciphertext.subarray(-16);
      ciphertext = ciphertext.subarray(12, -16);
      try {
        const aesgcm = crypto.createDecipheriv("aes-256-gcm", key, nonce);
        aesgcm.setAuthTag(authTag);
        return `${aesgcm.update(ciphertext)}${aesgcm.final()}`;
      } catch (error) {
        const isRange = error instanceof RangeError;
        const invalidKeyLength = error.message === "Invalid key length";
        const decryptionFailed = error.message === "Unsupported state or unable to authenticate data";
        if (isRange || invalidKeyLength) {
          const err = new Error("INVALID_DOTENV_KEY: It must be 64 characters long (or more)");
          err.code = "INVALID_DOTENV_KEY";
          throw err;
        } else if (decryptionFailed) {
          const err = new Error("DECRYPTION_FAILED: Please check your DOTENV_KEY");
          err.code = "DECRYPTION_FAILED";
          throw err;
        } else {
          throw error;
        }
      }
    }
    function populate(processEnv, parsed, options = {}) {
      const debug = Boolean(options && options.debug);
      const override = Boolean(options && options.override);
      if (typeof parsed !== "object") {
        const err = new Error("OBJECT_REQUIRED: Please check the processEnv argument being passed to populate");
        err.code = "OBJECT_REQUIRED";
        throw err;
      }
      for (const key of Object.keys(parsed)) {
        if (Object.prototype.hasOwnProperty.call(processEnv, key)) {
          if (override === true) {
            processEnv[key] = parsed[key];
          }
          if (debug) {
            if (override === true) {
              _debug(`"${key}" is already defined and WAS overwritten`);
            } else {
              _debug(`"${key}" is already defined and was NOT overwritten`);
            }
          }
        } else {
          processEnv[key] = parsed[key];
        }
      }
    }
    var DotenvModule = {
      configDotenv,
      _configVault,
      _parseVault,
      config: config2,
      decrypt,
      parse,
      populate
    };
    module2.exports.configDotenv = DotenvModule.configDotenv;
    module2.exports._configVault = DotenvModule._configVault;
    module2.exports._parseVault = DotenvModule._parseVault;
    module2.exports.config = DotenvModule.config;
    module2.exports.decrypt = DotenvModule.decrypt;
    module2.exports.parse = DotenvModule.parse;
    module2.exports.populate = DotenvModule.populate;
    module2.exports = DotenvModule;
  }
});

// node_modules/commander/lib/error.js
var require_error = __commonJS({
  "node_modules/commander/lib/error.js"(exports2) {
    var CommanderError2 = class extends Error {
      /**
       * Constructs the CommanderError class
       * @param {number} exitCode suggested exit code which could be used with process.exit
       * @param {string} code an id string representing the error
       * @param {string} message human-readable description of the error
       */
      constructor(exitCode, code, message) {
        super(message);
        Error.captureStackTrace(this, this.constructor);
        this.name = this.constructor.name;
        this.code = code;
        this.exitCode = exitCode;
        this.nestedError = void 0;
      }
    };
    var InvalidArgumentError2 = class extends CommanderError2 {
      /**
       * Constructs the InvalidArgumentError class
       * @param {string} [message] explanation of why argument is invalid
       */
      constructor(message) {
        super(1, "commander.invalidArgument", message);
        Error.captureStackTrace(this, this.constructor);
        this.name = this.constructor.name;
      }
    };
    exports2.CommanderError = CommanderError2;
    exports2.InvalidArgumentError = InvalidArgumentError2;
  }
});

// node_modules/commander/lib/argument.js
var require_argument = __commonJS({
  "node_modules/commander/lib/argument.js"(exports2) {
    var { InvalidArgumentError: InvalidArgumentError2 } = require_error();
    var Argument2 = class {
      /**
       * Initialize a new command argument with the given name and description.
       * The default is that the argument is required, and you can explicitly
       * indicate this with <> around the name. Put [] around the name for an optional argument.
       *
       * @param {string} name
       * @param {string} [description]
       */
      constructor(name, description) {
        this.description = description || "";
        this.variadic = false;
        this.parseArg = void 0;
        this.defaultValue = void 0;
        this.defaultValueDescription = void 0;
        this.argChoices = void 0;
        switch (name[0]) {
          case "<":
            this.required = true;
            this._name = name.slice(1, -1);
            break;
          case "[":
            this.required = false;
            this._name = name.slice(1, -1);
            break;
          default:
            this.required = true;
            this._name = name;
            break;
        }
        if (this._name.length > 3 && this._name.slice(-3) === "...") {
          this.variadic = true;
          this._name = this._name.slice(0, -3);
        }
      }
      /**
       * Return argument name.
       *
       * @return {string}
       */
      name() {
        return this._name;
      }
      /**
       * @package
       */
      _concatValue(value, previous) {
        if (previous === this.defaultValue || !Array.isArray(previous)) {
          return [value];
        }
        return previous.concat(value);
      }
      /**
       * Set the default value, and optionally supply the description to be displayed in the help.
       *
       * @param {*} value
       * @param {string} [description]
       * @return {Argument}
       */
      default(value, description) {
        this.defaultValue = value;
        this.defaultValueDescription = description;
        return this;
      }
      /**
       * Set the custom handler for processing CLI command arguments into argument values.
       *
       * @param {Function} [fn]
       * @return {Argument}
       */
      argParser(fn) {
        this.parseArg = fn;
        return this;
      }
      /**
       * Only allow argument value to be one of choices.
       *
       * @param {string[]} values
       * @return {Argument}
       */
      choices(values) {
        this.argChoices = values.slice();
        this.parseArg = (arg, previous) => {
          if (!this.argChoices.includes(arg)) {
            throw new InvalidArgumentError2(
              `Allowed choices are ${this.argChoices.join(", ")}.`
            );
          }
          if (this.variadic) {
            return this._concatValue(arg, previous);
          }
          return arg;
        };
        return this;
      }
      /**
       * Make argument required.
       *
       * @returns {Argument}
       */
      argRequired() {
        this.required = true;
        return this;
      }
      /**
       * Make argument optional.
       *
       * @returns {Argument}
       */
      argOptional() {
        this.required = false;
        return this;
      }
    };
    function humanReadableArgName(arg) {
      const nameOutput = arg.name() + (arg.variadic === true ? "..." : "");
      return arg.required ? "<" + nameOutput + ">" : "[" + nameOutput + "]";
    }
    exports2.Argument = Argument2;
    exports2.humanReadableArgName = humanReadableArgName;
  }
});

// node_modules/commander/lib/help.js
var require_help = __commonJS({
  "node_modules/commander/lib/help.js"(exports2) {
    var { humanReadableArgName } = require_argument();
    var Help2 = class {
      constructor() {
        this.helpWidth = void 0;
        this.sortSubcommands = false;
        this.sortOptions = false;
        this.showGlobalOptions = false;
      }
      /**
       * Get an array of the visible subcommands. Includes a placeholder for the implicit help command, if there is one.
       *
       * @param {Command} cmd
       * @returns {Command[]}
       */
      visibleCommands(cmd) {
        const visibleCommands = cmd.commands.filter((cmd2) => !cmd2._hidden);
        const helpCommand = cmd._getHelpCommand();
        if (helpCommand && !helpCommand._hidden) {
          visibleCommands.push(helpCommand);
        }
        if (this.sortSubcommands) {
          visibleCommands.sort((a, b) => {
            return a.name().localeCompare(b.name());
          });
        }
        return visibleCommands;
      }
      /**
       * Compare options for sort.
       *
       * @param {Option} a
       * @param {Option} b
       * @returns {number}
       */
      compareOptions(a, b) {
        const getSortKey = (option) => {
          return option.short ? option.short.replace(/^-/, "") : option.long.replace(/^--/, "");
        };
        return getSortKey(a).localeCompare(getSortKey(b));
      }
      /**
       * Get an array of the visible options. Includes a placeholder for the implicit help option, if there is one.
       *
       * @param {Command} cmd
       * @returns {Option[]}
       */
      visibleOptions(cmd) {
        const visibleOptions = cmd.options.filter((option) => !option.hidden);
        const helpOption = cmd._getHelpOption();
        if (helpOption && !helpOption.hidden) {
          const removeShort = helpOption.short && cmd._findOption(helpOption.short);
          const removeLong = helpOption.long && cmd._findOption(helpOption.long);
          if (!removeShort && !removeLong) {
            visibleOptions.push(helpOption);
          } else if (helpOption.long && !removeLong) {
            visibleOptions.push(
              cmd.createOption(helpOption.long, helpOption.description)
            );
          } else if (helpOption.short && !removeShort) {
            visibleOptions.push(
              cmd.createOption(helpOption.short, helpOption.description)
            );
          }
        }
        if (this.sortOptions) {
          visibleOptions.sort(this.compareOptions);
        }
        return visibleOptions;
      }
      /**
       * Get an array of the visible global options. (Not including help.)
       *
       * @param {Command} cmd
       * @returns {Option[]}
       */
      visibleGlobalOptions(cmd) {
        if (!this.showGlobalOptions) return [];
        const globalOptions = [];
        for (let ancestorCmd = cmd.parent; ancestorCmd; ancestorCmd = ancestorCmd.parent) {
          const visibleOptions = ancestorCmd.options.filter(
            (option) => !option.hidden
          );
          globalOptions.push(...visibleOptions);
        }
        if (this.sortOptions) {
          globalOptions.sort(this.compareOptions);
        }
        return globalOptions;
      }
      /**
       * Get an array of the arguments if any have a description.
       *
       * @param {Command} cmd
       * @returns {Argument[]}
       */
      visibleArguments(cmd) {
        if (cmd._argsDescription) {
          cmd.registeredArguments.forEach((argument) => {
            argument.description = argument.description || cmd._argsDescription[argument.name()] || "";
          });
        }
        if (cmd.registeredArguments.find((argument) => argument.description)) {
          return cmd.registeredArguments;
        }
        return [];
      }
      /**
       * Get the command term to show in the list of subcommands.
       *
       * @param {Command} cmd
       * @returns {string}
       */
      subcommandTerm(cmd) {
        const args = cmd.registeredArguments.map((arg) => humanReadableArgName(arg)).join(" ");
        return cmd._name + (cmd._aliases[0] ? "|" + cmd._aliases[0] : "") + (cmd.options.length ? " [options]" : "") + // simplistic check for non-help option
        (args ? " " + args : "");
      }
      /**
       * Get the option term to show in the list of options.
       *
       * @param {Option} option
       * @returns {string}
       */
      optionTerm(option) {
        return option.flags;
      }
      /**
       * Get the argument term to show in the list of arguments.
       *
       * @param {Argument} argument
       * @returns {string}
       */
      argumentTerm(argument) {
        return argument.name();
      }
      /**
       * Get the longest command term length.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {number}
       */
      longestSubcommandTermLength(cmd, helper) {
        return helper.visibleCommands(cmd).reduce((max, command) => {
          return Math.max(max, helper.subcommandTerm(command).length);
        }, 0);
      }
      /**
       * Get the longest option term length.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {number}
       */
      longestOptionTermLength(cmd, helper) {
        return helper.visibleOptions(cmd).reduce((max, option) => {
          return Math.max(max, helper.optionTerm(option).length);
        }, 0);
      }
      /**
       * Get the longest global option term length.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {number}
       */
      longestGlobalOptionTermLength(cmd, helper) {
        return helper.visibleGlobalOptions(cmd).reduce((max, option) => {
          return Math.max(max, helper.optionTerm(option).length);
        }, 0);
      }
      /**
       * Get the longest argument term length.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {number}
       */
      longestArgumentTermLength(cmd, helper) {
        return helper.visibleArguments(cmd).reduce((max, argument) => {
          return Math.max(max, helper.argumentTerm(argument).length);
        }, 0);
      }
      /**
       * Get the command usage to be displayed at the top of the built-in help.
       *
       * @param {Command} cmd
       * @returns {string}
       */
      commandUsage(cmd) {
        let cmdName = cmd._name;
        if (cmd._aliases[0]) {
          cmdName = cmdName + "|" + cmd._aliases[0];
        }
        let ancestorCmdNames = "";
        for (let ancestorCmd = cmd.parent; ancestorCmd; ancestorCmd = ancestorCmd.parent) {
          ancestorCmdNames = ancestorCmd.name() + " " + ancestorCmdNames;
        }
        return ancestorCmdNames + cmdName + " " + cmd.usage();
      }
      /**
       * Get the description for the command.
       *
       * @param {Command} cmd
       * @returns {string}
       */
      commandDescription(cmd) {
        return cmd.description();
      }
      /**
       * Get the subcommand summary to show in the list of subcommands.
       * (Fallback to description for backwards compatibility.)
       *
       * @param {Command} cmd
       * @returns {string}
       */
      subcommandDescription(cmd) {
        return cmd.summary() || cmd.description();
      }
      /**
       * Get the option description to show in the list of options.
       *
       * @param {Option} option
       * @return {string}
       */
      optionDescription(option) {
        const extraInfo = [];
        if (option.argChoices) {
          extraInfo.push(
            // use stringify to match the display of the default value
            `choices: ${option.argChoices.map((choice) => JSON.stringify(choice)).join(", ")}`
          );
        }
        if (option.defaultValue !== void 0) {
          const showDefault = option.required || option.optional || option.isBoolean() && typeof option.defaultValue === "boolean";
          if (showDefault) {
            extraInfo.push(
              `default: ${option.defaultValueDescription || JSON.stringify(option.defaultValue)}`
            );
          }
        }
        if (option.presetArg !== void 0 && option.optional) {
          extraInfo.push(`preset: ${JSON.stringify(option.presetArg)}`);
        }
        if (option.envVar !== void 0) {
          extraInfo.push(`env: ${option.envVar}`);
        }
        if (extraInfo.length > 0) {
          return `${option.description} (${extraInfo.join(", ")})`;
        }
        return option.description;
      }
      /**
       * Get the argument description to show in the list of arguments.
       *
       * @param {Argument} argument
       * @return {string}
       */
      argumentDescription(argument) {
        const extraInfo = [];
        if (argument.argChoices) {
          extraInfo.push(
            // use stringify to match the display of the default value
            `choices: ${argument.argChoices.map((choice) => JSON.stringify(choice)).join(", ")}`
          );
        }
        if (argument.defaultValue !== void 0) {
          extraInfo.push(
            `default: ${argument.defaultValueDescription || JSON.stringify(argument.defaultValue)}`
          );
        }
        if (extraInfo.length > 0) {
          const extraDescripton = `(${extraInfo.join(", ")})`;
          if (argument.description) {
            return `${argument.description} ${extraDescripton}`;
          }
          return extraDescripton;
        }
        return argument.description;
      }
      /**
       * Generate the built-in help text.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {string}
       */
      formatHelp(cmd, helper) {
        const termWidth = helper.padWidth(cmd, helper);
        const helpWidth = helper.helpWidth || 80;
        const itemIndentWidth = 2;
        const itemSeparatorWidth = 2;
        function formatItem(term, description) {
          if (description) {
            const fullText = `${term.padEnd(termWidth + itemSeparatorWidth)}${description}`;
            return helper.wrap(
              fullText,
              helpWidth - itemIndentWidth,
              termWidth + itemSeparatorWidth
            );
          }
          return term;
        }
        function formatList(textArray) {
          return textArray.join("\n").replace(/^/gm, " ".repeat(itemIndentWidth));
        }
        let output = [`Usage: ${helper.commandUsage(cmd)}`, ""];
        const commandDescription = helper.commandDescription(cmd);
        if (commandDescription.length > 0) {
          output = output.concat([
            helper.wrap(commandDescription, helpWidth, 0),
            ""
          ]);
        }
        const argumentList = helper.visibleArguments(cmd).map((argument) => {
          return formatItem(
            helper.argumentTerm(argument),
            helper.argumentDescription(argument)
          );
        });
        if (argumentList.length > 0) {
          output = output.concat(["Arguments:", formatList(argumentList), ""]);
        }
        const optionList = helper.visibleOptions(cmd).map((option) => {
          return formatItem(
            helper.optionTerm(option),
            helper.optionDescription(option)
          );
        });
        if (optionList.length > 0) {
          output = output.concat(["Options:", formatList(optionList), ""]);
        }
        if (this.showGlobalOptions) {
          const globalOptionList = helper.visibleGlobalOptions(cmd).map((option) => {
            return formatItem(
              helper.optionTerm(option),
              helper.optionDescription(option)
            );
          });
          if (globalOptionList.length > 0) {
            output = output.concat([
              "Global Options:",
              formatList(globalOptionList),
              ""
            ]);
          }
        }
        const commandList = helper.visibleCommands(cmd).map((cmd2) => {
          return formatItem(
            helper.subcommandTerm(cmd2),
            helper.subcommandDescription(cmd2)
          );
        });
        if (commandList.length > 0) {
          output = output.concat(["Commands:", formatList(commandList), ""]);
        }
        return output.join("\n");
      }
      /**
       * Calculate the pad width from the maximum term length.
       *
       * @param {Command} cmd
       * @param {Help} helper
       * @returns {number}
       */
      padWidth(cmd, helper) {
        return Math.max(
          helper.longestOptionTermLength(cmd, helper),
          helper.longestGlobalOptionTermLength(cmd, helper),
          helper.longestSubcommandTermLength(cmd, helper),
          helper.longestArgumentTermLength(cmd, helper)
        );
      }
      /**
       * Wrap the given string to width characters per line, with lines after the first indented.
       * Do not wrap if insufficient room for wrapping (minColumnWidth), or string is manually formatted.
       *
       * @param {string} str
       * @param {number} width
       * @param {number} indent
       * @param {number} [minColumnWidth=40]
       * @return {string}
       *
       */
      wrap(str, width, indent, minColumnWidth = 40) {
        const indents = " \\f\\t\\v\xA0\u1680\u2000-\u200A\u202F\u205F\u3000\uFEFF";
        const manualIndent = new RegExp(`[\\n][${indents}]+`);
        if (str.match(manualIndent)) return str;
        const columnWidth = width - indent;
        if (columnWidth < minColumnWidth) return str;
        const leadingStr = str.slice(0, indent);
        const columnText = str.slice(indent).replace("\r\n", "\n");
        const indentString = " ".repeat(indent);
        const zeroWidthSpace = "\u200B";
        const breaks = `\\s${zeroWidthSpace}`;
        const regex = new RegExp(
          `
|.{1,${columnWidth - 1}}([${breaks}]|$)|[^${breaks}]+?([${breaks}]|$)`,
          "g"
        );
        const lines = columnText.match(regex) || [];
        return leadingStr + lines.map((line, i) => {
          if (line === "\n") return "";
          return (i > 0 ? indentString : "") + line.trimEnd();
        }).join("\n");
      }
    };
    exports2.Help = Help2;
  }
});

// node_modules/commander/lib/option.js
var require_option = __commonJS({
  "node_modules/commander/lib/option.js"(exports2) {
    var { InvalidArgumentError: InvalidArgumentError2 } = require_error();
    var Option2 = class {
      /**
       * Initialize a new `Option` with the given `flags` and `description`.
       *
       * @param {string} flags
       * @param {string} [description]
       */
      constructor(flags, description) {
        this.flags = flags;
        this.description = description || "";
        this.required = flags.includes("<");
        this.optional = flags.includes("[");
        this.variadic = /\w\.\.\.[>\]]$/.test(flags);
        this.mandatory = false;
        const optionFlags = splitOptionFlags(flags);
        this.short = optionFlags.shortFlag;
        this.long = optionFlags.longFlag;
        this.negate = false;
        if (this.long) {
          this.negate = this.long.startsWith("--no-");
        }
        this.defaultValue = void 0;
        this.defaultValueDescription = void 0;
        this.presetArg = void 0;
        this.envVar = void 0;
        this.parseArg = void 0;
        this.hidden = false;
        this.argChoices = void 0;
        this.conflictsWith = [];
        this.implied = void 0;
      }
      /**
       * Set the default value, and optionally supply the description to be displayed in the help.
       *
       * @param {*} value
       * @param {string} [description]
       * @return {Option}
       */
      default(value, description) {
        this.defaultValue = value;
        this.defaultValueDescription = description;
        return this;
      }
      /**
       * Preset to use when option used without option-argument, especially optional but also boolean and negated.
       * The custom processing (parseArg) is called.
       *
       * @example
       * new Option('--color').default('GREYSCALE').preset('RGB');
       * new Option('--donate [amount]').preset('20').argParser(parseFloat);
       *
       * @param {*} arg
       * @return {Option}
       */
      preset(arg) {
        this.presetArg = arg;
        return this;
      }
      /**
       * Add option name(s) that conflict with this option.
       * An error will be displayed if conflicting options are found during parsing.
       *
       * @example
       * new Option('--rgb').conflicts('cmyk');
       * new Option('--js').conflicts(['ts', 'jsx']);
       *
       * @param {(string | string[])} names
       * @return {Option}
       */
      conflicts(names) {
        this.conflictsWith = this.conflictsWith.concat(names);
        return this;
      }
      /**
       * Specify implied option values for when this option is set and the implied options are not.
       *
       * The custom processing (parseArg) is not called on the implied values.
       *
       * @example
       * program
       *   .addOption(new Option('--log', 'write logging information to file'))
       *   .addOption(new Option('--trace', 'log extra details').implies({ log: 'trace.txt' }));
       *
       * @param {object} impliedOptionValues
       * @return {Option}
       */
      implies(impliedOptionValues) {
        let newImplied = impliedOptionValues;
        if (typeof impliedOptionValues === "string") {
          newImplied = { [impliedOptionValues]: true };
        }
        this.implied = Object.assign(this.implied || {}, newImplied);
        return this;
      }
      /**
       * Set environment variable to check for option value.
       *
       * An environment variable is only used if when processed the current option value is
       * undefined, or the source of the current value is 'default' or 'config' or 'env'.
       *
       * @param {string} name
       * @return {Option}
       */
      env(name) {
        this.envVar = name;
        return this;
      }
      /**
       * Set the custom handler for processing CLI option arguments into option values.
       *
       * @param {Function} [fn]
       * @return {Option}
       */
      argParser(fn) {
        this.parseArg = fn;
        return this;
      }
      /**
       * Whether the option is mandatory and must have a value after parsing.
       *
       * @param {boolean} [mandatory=true]
       * @return {Option}
       */
      makeOptionMandatory(mandatory = true) {
        this.mandatory = !!mandatory;
        return this;
      }
      /**
       * Hide option in help.
       *
       * @param {boolean} [hide=true]
       * @return {Option}
       */
      hideHelp(hide = true) {
        this.hidden = !!hide;
        return this;
      }
      /**
       * @package
       */
      _concatValue(value, previous) {
        if (previous === this.defaultValue || !Array.isArray(previous)) {
          return [value];
        }
        return previous.concat(value);
      }
      /**
       * Only allow option value to be one of choices.
       *
       * @param {string[]} values
       * @return {Option}
       */
      choices(values) {
        this.argChoices = values.slice();
        this.parseArg = (arg, previous) => {
          if (!this.argChoices.includes(arg)) {
            throw new InvalidArgumentError2(
              `Allowed choices are ${this.argChoices.join(", ")}.`
            );
          }
          if (this.variadic) {
            return this._concatValue(arg, previous);
          }
          return arg;
        };
        return this;
      }
      /**
       * Return option name.
       *
       * @return {string}
       */
      name() {
        if (this.long) {
          return this.long.replace(/^--/, "");
        }
        return this.short.replace(/^-/, "");
      }
      /**
       * Return option name, in a camelcase format that can be used
       * as a object attribute key.
       *
       * @return {string}
       */
      attributeName() {
        return camelcase(this.name().replace(/^no-/, ""));
      }
      /**
       * Check if `arg` matches the short or long flag.
       *
       * @param {string} arg
       * @return {boolean}
       * @package
       */
      is(arg) {
        return this.short === arg || this.long === arg;
      }
      /**
       * Return whether a boolean option.
       *
       * Options are one of boolean, negated, required argument, or optional argument.
       *
       * @return {boolean}
       * @package
       */
      isBoolean() {
        return !this.required && !this.optional && !this.negate;
      }
    };
    var DualOptions = class {
      /**
       * @param {Option[]} options
       */
      constructor(options) {
        this.positiveOptions = /* @__PURE__ */ new Map();
        this.negativeOptions = /* @__PURE__ */ new Map();
        this.dualOptions = /* @__PURE__ */ new Set();
        options.forEach((option) => {
          if (option.negate) {
            this.negativeOptions.set(option.attributeName(), option);
          } else {
            this.positiveOptions.set(option.attributeName(), option);
          }
        });
        this.negativeOptions.forEach((value, key) => {
          if (this.positiveOptions.has(key)) {
            this.dualOptions.add(key);
          }
        });
      }
      /**
       * Did the value come from the option, and not from possible matching dual option?
       *
       * @param {*} value
       * @param {Option} option
       * @returns {boolean}
       */
      valueFromOption(value, option) {
        const optionKey = option.attributeName();
        if (!this.dualOptions.has(optionKey)) return true;
        const preset = this.negativeOptions.get(optionKey).presetArg;
        const negativeValue = preset !== void 0 ? preset : false;
        return option.negate === (negativeValue === value);
      }
    };
    function camelcase(str) {
      return str.split("-").reduce((str2, word) => {
        return str2 + word[0].toUpperCase() + word.slice(1);
      });
    }
    function splitOptionFlags(flags) {
      let shortFlag;
      let longFlag;
      const flagParts = flags.split(/[ |,]+/);
      if (flagParts.length > 1 && !/^[[<]/.test(flagParts[1]))
        shortFlag = flagParts.shift();
      longFlag = flagParts.shift();
      if (!shortFlag && /^-[^-]$/.test(longFlag)) {
        shortFlag = longFlag;
        longFlag = void 0;
      }
      return { shortFlag, longFlag };
    }
    exports2.Option = Option2;
    exports2.DualOptions = DualOptions;
  }
});

// node_modules/commander/lib/suggestSimilar.js
var require_suggestSimilar = __commonJS({
  "node_modules/commander/lib/suggestSimilar.js"(exports2) {
    var maxDistance = 3;
    function editDistance(a, b) {
      if (Math.abs(a.length - b.length) > maxDistance)
        return Math.max(a.length, b.length);
      const d = [];
      for (let i = 0; i <= a.length; i++) {
        d[i] = [i];
      }
      for (let j = 0; j <= b.length; j++) {
        d[0][j] = j;
      }
      for (let j = 1; j <= b.length; j++) {
        for (let i = 1; i <= a.length; i++) {
          let cost = 1;
          if (a[i - 1] === b[j - 1]) {
            cost = 0;
          } else {
            cost = 1;
          }
          d[i][j] = Math.min(
            d[i - 1][j] + 1,
            // deletion
            d[i][j - 1] + 1,
            // insertion
            d[i - 1][j - 1] + cost
            // substitution
          );
          if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) {
            d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
          }
        }
      }
      return d[a.length][b.length];
    }
    function suggestSimilar(word, candidates) {
      if (!candidates || candidates.length === 0) return "";
      candidates = Array.from(new Set(candidates));
      const searchingOptions = word.startsWith("--");
      if (searchingOptions) {
        word = word.slice(2);
        candidates = candidates.map((candidate) => candidate.slice(2));
      }
      let similar = [];
      let bestDistance = maxDistance;
      const minSimilarity = 0.4;
      candidates.forEach((candidate) => {
        if (candidate.length <= 1) return;
        const distance = editDistance(word, candidate);
        const length = Math.max(word.length, candidate.length);
        const similarity = (length - distance) / length;
        if (similarity > minSimilarity) {
          if (distance < bestDistance) {
            bestDistance = distance;
            similar = [candidate];
          } else if (distance === bestDistance) {
            similar.push(candidate);
          }
        }
      });
      similar.sort((a, b) => a.localeCompare(b));
      if (searchingOptions) {
        similar = similar.map((candidate) => `--${candidate}`);
      }
      if (similar.length > 1) {
        return `
(Did you mean one of ${similar.join(", ")}?)`;
      }
      if (similar.length === 1) {
        return `
(Did you mean ${similar[0]}?)`;
      }
      return "";
    }
    exports2.suggestSimilar = suggestSimilar;
  }
});

// node_modules/commander/lib/command.js
var require_command = __commonJS({
  "node_modules/commander/lib/command.js"(exports2) {
    var EventEmitter = require("node:events").EventEmitter;
    var childProcess = require("node:child_process");
    var path = require("node:path");
    var fs = require("node:fs");
    var process3 = require("node:process");
    var { Argument: Argument2, humanReadableArgName } = require_argument();
    var { CommanderError: CommanderError2 } = require_error();
    var { Help: Help2 } = require_help();
    var { Option: Option2, DualOptions } = require_option();
    var { suggestSimilar } = require_suggestSimilar();
    var Command2 = class _Command extends EventEmitter {
      /**
       * Initialize a new `Command`.
       *
       * @param {string} [name]
       */
      constructor(name) {
        super();
        this.commands = [];
        this.options = [];
        this.parent = null;
        this._allowUnknownOption = false;
        this._allowExcessArguments = true;
        this.registeredArguments = [];
        this._args = this.registeredArguments;
        this.args = [];
        this.rawArgs = [];
        this.processedArgs = [];
        this._scriptPath = null;
        this._name = name || "";
        this._optionValues = {};
        this._optionValueSources = {};
        this._storeOptionsAsProperties = false;
        this._actionHandler = null;
        this._executableHandler = false;
        this._executableFile = null;
        this._executableDir = null;
        this._defaultCommandName = null;
        this._exitCallback = null;
        this._aliases = [];
        this._combineFlagAndOptionalValue = true;
        this._description = "";
        this._summary = "";
        this._argsDescription = void 0;
        this._enablePositionalOptions = false;
        this._passThroughOptions = false;
        this._lifeCycleHooks = {};
        this._showHelpAfterError = false;
        this._showSuggestionAfterError = true;
        this._outputConfiguration = {
          writeOut: (str) => process3.stdout.write(str),
          writeErr: (str) => process3.stderr.write(str),
          getOutHelpWidth: () => process3.stdout.isTTY ? process3.stdout.columns : void 0,
          getErrHelpWidth: () => process3.stderr.isTTY ? process3.stderr.columns : void 0,
          outputError: (str, write) => write(str)
        };
        this._hidden = false;
        this._helpOption = void 0;
        this._addImplicitHelpCommand = void 0;
        this._helpCommand = void 0;
        this._helpConfiguration = {};
      }
      /**
       * Copy settings that are useful to have in common across root command and subcommands.
       *
       * (Used internally when adding a command using `.command()` so subcommands inherit parent settings.)
       *
       * @param {Command} sourceCommand
       * @return {Command} `this` command for chaining
       */
      copyInheritedSettings(sourceCommand) {
        this._outputConfiguration = sourceCommand._outputConfiguration;
        this._helpOption = sourceCommand._helpOption;
        this._helpCommand = sourceCommand._helpCommand;
        this._helpConfiguration = sourceCommand._helpConfiguration;
        this._exitCallback = sourceCommand._exitCallback;
        this._storeOptionsAsProperties = sourceCommand._storeOptionsAsProperties;
        this._combineFlagAndOptionalValue = sourceCommand._combineFlagAndOptionalValue;
        this._allowExcessArguments = sourceCommand._allowExcessArguments;
        this._enablePositionalOptions = sourceCommand._enablePositionalOptions;
        this._showHelpAfterError = sourceCommand._showHelpAfterError;
        this._showSuggestionAfterError = sourceCommand._showSuggestionAfterError;
        return this;
      }
      /**
       * @returns {Command[]}
       * @private
       */
      _getCommandAndAncestors() {
        const result = [];
        for (let command = this; command; command = command.parent) {
          result.push(command);
        }
        return result;
      }
      /**
       * Define a command.
       *
       * There are two styles of command: pay attention to where to put the description.
       *
       * @example
       * // Command implemented using action handler (description is supplied separately to `.command`)
       * program
       *   .command('clone <source> [destination]')
       *   .description('clone a repository into a newly created directory')
       *   .action((source, destination) => {
       *     console.log('clone command called');
       *   });
       *
       * // Command implemented using separate executable file (description is second parameter to `.command`)
       * program
       *   .command('start <service>', 'start named service')
       *   .command('stop [service]', 'stop named service, or all if no name supplied');
       *
       * @param {string} nameAndArgs - command name and arguments, args are `<required>` or `[optional]` and last may also be `variadic...`
       * @param {(object | string)} [actionOptsOrExecDesc] - configuration options (for action), or description (for executable)
       * @param {object} [execOpts] - configuration options (for executable)
       * @return {Command} returns new command for action handler, or `this` for executable command
       */
      command(nameAndArgs, actionOptsOrExecDesc, execOpts) {
        let desc = actionOptsOrExecDesc;
        let opts = execOpts;
        if (typeof desc === "object" && desc !== null) {
          opts = desc;
          desc = null;
        }
        opts = opts || {};
        const [, name, args] = nameAndArgs.match(/([^ ]+) *(.*)/);
        const cmd = this.createCommand(name);
        if (desc) {
          cmd.description(desc);
          cmd._executableHandler = true;
        }
        if (opts.isDefault) this._defaultCommandName = cmd._name;
        cmd._hidden = !!(opts.noHelp || opts.hidden);
        cmd._executableFile = opts.executableFile || null;
        if (args) cmd.arguments(args);
        this._registerCommand(cmd);
        cmd.parent = this;
        cmd.copyInheritedSettings(this);
        if (desc) return this;
        return cmd;
      }
      /**
       * Factory routine to create a new unattached command.
       *
       * See .command() for creating an attached subcommand, which uses this routine to
       * create the command. You can override createCommand to customise subcommands.
       *
       * @param {string} [name]
       * @return {Command} new command
       */
      createCommand(name) {
        return new _Command(name);
      }
      /**
       * You can customise the help with a subclass of Help by overriding createHelp,
       * or by overriding Help properties using configureHelp().
       *
       * @return {Help}
       */
      createHelp() {
        return Object.assign(new Help2(), this.configureHelp());
      }
      /**
       * You can customise the help by overriding Help properties using configureHelp(),
       * or with a subclass of Help by overriding createHelp().
       *
       * @param {object} [configuration] - configuration options
       * @return {(Command | object)} `this` command for chaining, or stored configuration
       */
      configureHelp(configuration) {
        if (configuration === void 0) return this._helpConfiguration;
        this._helpConfiguration = configuration;
        return this;
      }
      /**
       * The default output goes to stdout and stderr. You can customise this for special
       * applications. You can also customise the display of errors by overriding outputError.
       *
       * The configuration properties are all functions:
       *
       *     // functions to change where being written, stdout and stderr
       *     writeOut(str)
       *     writeErr(str)
       *     // matching functions to specify width for wrapping help
       *     getOutHelpWidth()
       *     getErrHelpWidth()
       *     // functions based on what is being written out
       *     outputError(str, write) // used for displaying errors, and not used for displaying help
       *
       * @param {object} [configuration] - configuration options
       * @return {(Command | object)} `this` command for chaining, or stored configuration
       */
      configureOutput(configuration) {
        if (configuration === void 0) return this._outputConfiguration;
        Object.assign(this._outputConfiguration, configuration);
        return this;
      }
      /**
       * Display the help or a custom message after an error occurs.
       *
       * @param {(boolean|string)} [displayHelp]
       * @return {Command} `this` command for chaining
       */
      showHelpAfterError(displayHelp = true) {
        if (typeof displayHelp !== "string") displayHelp = !!displayHelp;
        this._showHelpAfterError = displayHelp;
        return this;
      }
      /**
       * Display suggestion of similar commands for unknown commands, or options for unknown options.
       *
       * @param {boolean} [displaySuggestion]
       * @return {Command} `this` command for chaining
       */
      showSuggestionAfterError(displaySuggestion = true) {
        this._showSuggestionAfterError = !!displaySuggestion;
        return this;
      }
      /**
       * Add a prepared subcommand.
       *
       * See .command() for creating an attached subcommand which inherits settings from its parent.
       *
       * @param {Command} cmd - new subcommand
       * @param {object} [opts] - configuration options
       * @return {Command} `this` command for chaining
       */
      addCommand(cmd, opts) {
        if (!cmd._name) {
          throw new Error(`Command passed to .addCommand() must have a name
- specify the name in Command constructor or using .name()`);
        }
        opts = opts || {};
        if (opts.isDefault) this._defaultCommandName = cmd._name;
        if (opts.noHelp || opts.hidden) cmd._hidden = true;
        this._registerCommand(cmd);
        cmd.parent = this;
        cmd._checkForBrokenPassThrough();
        return this;
      }
      /**
       * Factory routine to create a new unattached argument.
       *
       * See .argument() for creating an attached argument, which uses this routine to
       * create the argument. You can override createArgument to return a custom argument.
       *
       * @param {string} name
       * @param {string} [description]
       * @return {Argument} new argument
       */
      createArgument(name, description) {
        return new Argument2(name, description);
      }
      /**
       * Define argument syntax for command.
       *
       * The default is that the argument is required, and you can explicitly
       * indicate this with <> around the name. Put [] around the name for an optional argument.
       *
       * @example
       * program.argument('<input-file>');
       * program.argument('[output-file]');
       *
       * @param {string} name
       * @param {string} [description]
       * @param {(Function|*)} [fn] - custom argument processing function
       * @param {*} [defaultValue]
       * @return {Command} `this` command for chaining
       */
      argument(name, description, fn, defaultValue) {
        const argument = this.createArgument(name, description);
        if (typeof fn === "function") {
          argument.default(defaultValue).argParser(fn);
        } else {
          argument.default(fn);
        }
        this.addArgument(argument);
        return this;
      }
      /**
       * Define argument syntax for command, adding multiple at once (without descriptions).
       *
       * See also .argument().
       *
       * @example
       * program.arguments('<cmd> [env]');
       *
       * @param {string} names
       * @return {Command} `this` command for chaining
       */
      arguments(names) {
        names.trim().split(/ +/).forEach((detail) => {
          this.argument(detail);
        });
        return this;
      }
      /**
       * Define argument syntax for command, adding a prepared argument.
       *
       * @param {Argument} argument
       * @return {Command} `this` command for chaining
       */
      addArgument(argument) {
        const previousArgument = this.registeredArguments.slice(-1)[0];
        if (previousArgument && previousArgument.variadic) {
          throw new Error(
            `only the last argument can be variadic '${previousArgument.name()}'`
          );
        }
        if (argument.required && argument.defaultValue !== void 0 && argument.parseArg === void 0) {
          throw new Error(
            `a default value for a required argument is never used: '${argument.name()}'`
          );
        }
        this.registeredArguments.push(argument);
        return this;
      }
      /**
       * Customise or override default help command. By default a help command is automatically added if your command has subcommands.
       *
       * @example
       *    program.helpCommand('help [cmd]');
       *    program.helpCommand('help [cmd]', 'show help');
       *    program.helpCommand(false); // suppress default help command
       *    program.helpCommand(true); // add help command even if no subcommands
       *
       * @param {string|boolean} enableOrNameAndArgs - enable with custom name and/or arguments, or boolean to override whether added
       * @param {string} [description] - custom description
       * @return {Command} `this` command for chaining
       */
      helpCommand(enableOrNameAndArgs, description) {
        if (typeof enableOrNameAndArgs === "boolean") {
          this._addImplicitHelpCommand = enableOrNameAndArgs;
          return this;
        }
        enableOrNameAndArgs = enableOrNameAndArgs ?? "help [command]";
        const [, helpName, helpArgs] = enableOrNameAndArgs.match(/([^ ]+) *(.*)/);
        const helpDescription = description ?? "display help for command";
        const helpCommand = this.createCommand(helpName);
        helpCommand.helpOption(false);
        if (helpArgs) helpCommand.arguments(helpArgs);
        if (helpDescription) helpCommand.description(helpDescription);
        this._addImplicitHelpCommand = true;
        this._helpCommand = helpCommand;
        return this;
      }
      /**
       * Add prepared custom help command.
       *
       * @param {(Command|string|boolean)} helpCommand - custom help command, or deprecated enableOrNameAndArgs as for `.helpCommand()`
       * @param {string} [deprecatedDescription] - deprecated custom description used with custom name only
       * @return {Command} `this` command for chaining
       */
      addHelpCommand(helpCommand, deprecatedDescription) {
        if (typeof helpCommand !== "object") {
          this.helpCommand(helpCommand, deprecatedDescription);
          return this;
        }
        this._addImplicitHelpCommand = true;
        this._helpCommand = helpCommand;
        return this;
      }
      /**
       * Lazy create help command.
       *
       * @return {(Command|null)}
       * @package
       */
      _getHelpCommand() {
        const hasImplicitHelpCommand = this._addImplicitHelpCommand ?? (this.commands.length && !this._actionHandler && !this._findCommand("help"));
        if (hasImplicitHelpCommand) {
          if (this._helpCommand === void 0) {
            this.helpCommand(void 0, void 0);
          }
          return this._helpCommand;
        }
        return null;
      }
      /**
       * Add hook for life cycle event.
       *
       * @param {string} event
       * @param {Function} listener
       * @return {Command} `this` command for chaining
       */
      hook(event, listener) {
        const allowedValues = ["preSubcommand", "preAction", "postAction"];
        if (!allowedValues.includes(event)) {
          throw new Error(`Unexpected value for event passed to hook : '${event}'.
Expecting one of '${allowedValues.join("', '")}'`);
        }
        if (this._lifeCycleHooks[event]) {
          this._lifeCycleHooks[event].push(listener);
        } else {
          this._lifeCycleHooks[event] = [listener];
        }
        return this;
      }
      /**
       * Register callback to use as replacement for calling process.exit.
       *
       * @param {Function} [fn] optional callback which will be passed a CommanderError, defaults to throwing
       * @return {Command} `this` command for chaining
       */
      exitOverride(fn) {
        if (fn) {
          this._exitCallback = fn;
        } else {
          this._exitCallback = (err) => {
            if (err.code !== "commander.executeSubCommandAsync") {
              throw err;
            } else {
            }
          };
        }
        return this;
      }
      /**
       * Call process.exit, and _exitCallback if defined.
       *
       * @param {number} exitCode exit code for using with process.exit
       * @param {string} code an id string representing the error
       * @param {string} message human-readable description of the error
       * @return never
       * @private
       */
      _exit(exitCode, code, message) {
        if (this._exitCallback) {
          this._exitCallback(new CommanderError2(exitCode, code, message));
        }
        process3.exit(exitCode);
      }
      /**
       * Register callback `fn` for the command.
       *
       * @example
       * program
       *   .command('serve')
       *   .description('start service')
       *   .action(function() {
       *      // do work here
       *   });
       *
       * @param {Function} fn
       * @return {Command} `this` command for chaining
       */
      action(fn) {
        const listener = (args) => {
          const expectedArgsCount = this.registeredArguments.length;
          const actionArgs = args.slice(0, expectedArgsCount);
          if (this._storeOptionsAsProperties) {
            actionArgs[expectedArgsCount] = this;
          } else {
            actionArgs[expectedArgsCount] = this.opts();
          }
          actionArgs.push(this);
          return fn.apply(this, actionArgs);
        };
        this._actionHandler = listener;
        return this;
      }
      /**
       * Factory routine to create a new unattached option.
       *
       * See .option() for creating an attached option, which uses this routine to
       * create the option. You can override createOption to return a custom option.
       *
       * @param {string} flags
       * @param {string} [description]
       * @return {Option} new option
       */
      createOption(flags, description) {
        return new Option2(flags, description);
      }
      /**
       * Wrap parseArgs to catch 'commander.invalidArgument'.
       *
       * @param {(Option | Argument)} target
       * @param {string} value
       * @param {*} previous
       * @param {string} invalidArgumentMessage
       * @private
       */
      _callParseArg(target, value, previous, invalidArgumentMessage) {
        try {
          return target.parseArg(value, previous);
        } catch (err) {
          if (err.code === "commander.invalidArgument") {
            const message = `${invalidArgumentMessage} ${err.message}`;
            this.error(message, { exitCode: err.exitCode, code: err.code });
          }
          throw err;
        }
      }
      /**
       * Check for option flag conflicts.
       * Register option if no conflicts found, or throw on conflict.
       *
       * @param {Option} option
       * @private
       */
      _registerOption(option) {
        const matchingOption = option.short && this._findOption(option.short) || option.long && this._findOption(option.long);
        if (matchingOption) {
          const matchingFlag = option.long && this._findOption(option.long) ? option.long : option.short;
          throw new Error(`Cannot add option '${option.flags}'${this._name && ` to command '${this._name}'`} due to conflicting flag '${matchingFlag}'
-  already used by option '${matchingOption.flags}'`);
        }
        this.options.push(option);
      }
      /**
       * Check for command name and alias conflicts with existing commands.
       * Register command if no conflicts found, or throw on conflict.
       *
       * @param {Command} command
       * @private
       */
      _registerCommand(command) {
        const knownBy = (cmd) => {
          return [cmd.name()].concat(cmd.aliases());
        };
        const alreadyUsed = knownBy(command).find(
          (name) => this._findCommand(name)
        );
        if (alreadyUsed) {
          const existingCmd = knownBy(this._findCommand(alreadyUsed)).join("|");
          const newCmd = knownBy(command).join("|");
          throw new Error(
            `cannot add command '${newCmd}' as already have command '${existingCmd}'`
          );
        }
        this.commands.push(command);
      }
      /**
       * Add an option.
       *
       * @param {Option} option
       * @return {Command} `this` command for chaining
       */
      addOption(option) {
        this._registerOption(option);
        const oname = option.name();
        const name = option.attributeName();
        if (option.negate) {
          const positiveLongFlag = option.long.replace(/^--no-/, "--");
          if (!this._findOption(positiveLongFlag)) {
            this.setOptionValueWithSource(
              name,
              option.defaultValue === void 0 ? true : option.defaultValue,
              "default"
            );
          }
        } else if (option.defaultValue !== void 0) {
          this.setOptionValueWithSource(name, option.defaultValue, "default");
        }
        const handleOptionValue = (val, invalidValueMessage, valueSource) => {
          if (val == null && option.presetArg !== void 0) {
            val = option.presetArg;
          }
          const oldValue = this.getOptionValue(name);
          if (val !== null && option.parseArg) {
            val = this._callParseArg(option, val, oldValue, invalidValueMessage);
          } else if (val !== null && option.variadic) {
            val = option._concatValue(val, oldValue);
          }
          if (val == null) {
            if (option.negate) {
              val = false;
            } else if (option.isBoolean() || option.optional) {
              val = true;
            } else {
              val = "";
            }
          }
          this.setOptionValueWithSource(name, val, valueSource);
        };
        this.on("option:" + oname, (val) => {
          const invalidValueMessage = `error: option '${option.flags}' argument '${val}' is invalid.`;
          handleOptionValue(val, invalidValueMessage, "cli");
        });
        if (option.envVar) {
          this.on("optionEnv:" + oname, (val) => {
            const invalidValueMessage = `error: option '${option.flags}' value '${val}' from env '${option.envVar}' is invalid.`;
            handleOptionValue(val, invalidValueMessage, "env");
          });
        }
        return this;
      }
      /**
       * Internal implementation shared by .option() and .requiredOption()
       *
       * @return {Command} `this` command for chaining
       * @private
       */
      _optionEx(config2, flags, description, fn, defaultValue) {
        if (typeof flags === "object" && flags instanceof Option2) {
          throw new Error(
            "To add an Option object use addOption() instead of option() or requiredOption()"
          );
        }
        const option = this.createOption(flags, description);
        option.makeOptionMandatory(!!config2.mandatory);
        if (typeof fn === "function") {
          option.default(defaultValue).argParser(fn);
        } else if (fn instanceof RegExp) {
          const regex = fn;
          fn = (val, def) => {
            const m = regex.exec(val);
            return m ? m[0] : def;
          };
          option.default(defaultValue).argParser(fn);
        } else {
          option.default(fn);
        }
        return this.addOption(option);
      }
      /**
       * Define option with `flags`, `description`, and optional argument parsing function or `defaultValue` or both.
       *
       * The `flags` string contains the short and/or long flags, separated by comma, a pipe or space. A required
       * option-argument is indicated by `<>` and an optional option-argument by `[]`.
       *
       * See the README for more details, and see also addOption() and requiredOption().
       *
       * @example
       * program
       *     .option('-p, --pepper', 'add pepper')
       *     .option('-p, --pizza-type <TYPE>', 'type of pizza') // required option-argument
       *     .option('-c, --cheese [CHEESE]', 'add extra cheese', 'mozzarella') // optional option-argument with default
       *     .option('-t, --tip <VALUE>', 'add tip to purchase cost', parseFloat) // custom parse function
       *
       * @param {string} flags
       * @param {string} [description]
       * @param {(Function|*)} [parseArg] - custom option processing function or default value
       * @param {*} [defaultValue]
       * @return {Command} `this` command for chaining
       */
      option(flags, description, parseArg, defaultValue) {
        return this._optionEx({}, flags, description, parseArg, defaultValue);
      }
      /**
       * Add a required option which must have a value after parsing. This usually means
       * the option must be specified on the command line. (Otherwise the same as .option().)
       *
       * The `flags` string contains the short and/or long flags, separated by comma, a pipe or space.
       *
       * @param {string} flags
       * @param {string} [description]
       * @param {(Function|*)} [parseArg] - custom option processing function or default value
       * @param {*} [defaultValue]
       * @return {Command} `this` command for chaining
       */
      requiredOption(flags, description, parseArg, defaultValue) {
        return this._optionEx(
          { mandatory: true },
          flags,
          description,
          parseArg,
          defaultValue
        );
      }
      /**
       * Alter parsing of short flags with optional values.
       *
       * @example
       * // for `.option('-f,--flag [value]'):
       * program.combineFlagAndOptionalValue(true);  // `-f80` is treated like `--flag=80`, this is the default behaviour
       * program.combineFlagAndOptionalValue(false) // `-fb` is treated like `-f -b`
       *
       * @param {boolean} [combine] - if `true` or omitted, an optional value can be specified directly after the flag.
       * @return {Command} `this` command for chaining
       */
      combineFlagAndOptionalValue(combine = true) {
        this._combineFlagAndOptionalValue = !!combine;
        return this;
      }
      /**
       * Allow unknown options on the command line.
       *
       * @param {boolean} [allowUnknown] - if `true` or omitted, no error will be thrown for unknown options.
       * @return {Command} `this` command for chaining
       */
      allowUnknownOption(allowUnknown = true) {
        this._allowUnknownOption = !!allowUnknown;
        return this;
      }
      /**
       * Allow excess command-arguments on the command line. Pass false to make excess arguments an error.
       *
       * @param {boolean} [allowExcess] - if `true` or omitted, no error will be thrown for excess arguments.
       * @return {Command} `this` command for chaining
       */
      allowExcessArguments(allowExcess = true) {
        this._allowExcessArguments = !!allowExcess;
        return this;
      }
      /**
       * Enable positional options. Positional means global options are specified before subcommands which lets
       * subcommands reuse the same option names, and also enables subcommands to turn on passThroughOptions.
       * The default behaviour is non-positional and global options may appear anywhere on the command line.
       *
       * @param {boolean} [positional]
       * @return {Command} `this` command for chaining
       */
      enablePositionalOptions(positional = true) {
        this._enablePositionalOptions = !!positional;
        return this;
      }
      /**
       * Pass through options that come after command-arguments rather than treat them as command-options,
       * so actual command-options come before command-arguments. Turning this on for a subcommand requires
       * positional options to have been enabled on the program (parent commands).
       * The default behaviour is non-positional and options may appear before or after command-arguments.
       *
       * @param {boolean} [passThrough] for unknown options.
       * @return {Command} `this` command for chaining
       */
      passThroughOptions(passThrough = true) {
        this._passThroughOptions = !!passThrough;
        this._checkForBrokenPassThrough();
        return this;
      }
      /**
       * @private
       */
      _checkForBrokenPassThrough() {
        if (this.parent && this._passThroughOptions && !this.parent._enablePositionalOptions) {
          throw new Error(
            `passThroughOptions cannot be used for '${this._name}' without turning on enablePositionalOptions for parent command(s)`
          );
        }
      }
      /**
       * Whether to store option values as properties on command object,
       * or store separately (specify false). In both cases the option values can be accessed using .opts().
       *
       * @param {boolean} [storeAsProperties=true]
       * @return {Command} `this` command for chaining
       */
      storeOptionsAsProperties(storeAsProperties = true) {
        if (this.options.length) {
          throw new Error("call .storeOptionsAsProperties() before adding options");
        }
        if (Object.keys(this._optionValues).length) {
          throw new Error(
            "call .storeOptionsAsProperties() before setting option values"
          );
        }
        this._storeOptionsAsProperties = !!storeAsProperties;
        return this;
      }
      /**
       * Retrieve option value.
       *
       * @param {string} key
       * @return {object} value
       */
      getOptionValue(key) {
        if (this._storeOptionsAsProperties) {
          return this[key];
        }
        return this._optionValues[key];
      }
      /**
       * Store option value.
       *
       * @param {string} key
       * @param {object} value
       * @return {Command} `this` command for chaining
       */
      setOptionValue(key, value) {
        return this.setOptionValueWithSource(key, value, void 0);
      }
      /**
       * Store option value and where the value came from.
       *
       * @param {string} key
       * @param {object} value
       * @param {string} source - expected values are default/config/env/cli/implied
       * @return {Command} `this` command for chaining
       */
      setOptionValueWithSource(key, value, source) {
        if (this._storeOptionsAsProperties) {
          this[key] = value;
        } else {
          this._optionValues[key] = value;
        }
        this._optionValueSources[key] = source;
        return this;
      }
      /**
       * Get source of option value.
       * Expected values are default | config | env | cli | implied
       *
       * @param {string} key
       * @return {string}
       */
      getOptionValueSource(key) {
        return this._optionValueSources[key];
      }
      /**
       * Get source of option value. See also .optsWithGlobals().
       * Expected values are default | config | env | cli | implied
       *
       * @param {string} key
       * @return {string}
       */
      getOptionValueSourceWithGlobals(key) {
        let source;
        this._getCommandAndAncestors().forEach((cmd) => {
          if (cmd.getOptionValueSource(key) !== void 0) {
            source = cmd.getOptionValueSource(key);
          }
        });
        return source;
      }
      /**
       * Get user arguments from implied or explicit arguments.
       * Side-effects: set _scriptPath if args included script. Used for default program name, and subcommand searches.
       *
       * @private
       */
      _prepareUserArgs(argv, parseOptions) {
        if (argv !== void 0 && !Array.isArray(argv)) {
          throw new Error("first parameter to parse must be array or undefined");
        }
        parseOptions = parseOptions || {};
        if (argv === void 0 && parseOptions.from === void 0) {
          if (process3.versions?.electron) {
            parseOptions.from = "electron";
          }
          const execArgv = process3.execArgv ?? [];
          if (execArgv.includes("-e") || execArgv.includes("--eval") || execArgv.includes("-p") || execArgv.includes("--print")) {
            parseOptions.from = "eval";
          }
        }
        if (argv === void 0) {
          argv = process3.argv;
        }
        this.rawArgs = argv.slice();
        let userArgs;
        switch (parseOptions.from) {
          case void 0:
          case "node":
            this._scriptPath = argv[1];
            userArgs = argv.slice(2);
            break;
          case "electron":
            if (process3.defaultApp) {
              this._scriptPath = argv[1];
              userArgs = argv.slice(2);
            } else {
              userArgs = argv.slice(1);
            }
            break;
          case "user":
            userArgs = argv.slice(0);
            break;
          case "eval":
            userArgs = argv.slice(1);
            break;
          default:
            throw new Error(
              `unexpected parse option { from: '${parseOptions.from}' }`
            );
        }
        if (!this._name && this._scriptPath)
          this.nameFromFilename(this._scriptPath);
        this._name = this._name || "program";
        return userArgs;
      }
      /**
       * Parse `argv`, setting options and invoking commands when defined.
       *
       * Use parseAsync instead of parse if any of your action handlers are async.
       *
       * Call with no parameters to parse `process.argv`. Detects Electron and special node options like `node --eval`. Easy mode!
       *
       * Or call with an array of strings to parse, and optionally where the user arguments start by specifying where the arguments are `from`:
       * - `'node'`: default, `argv[0]` is the application and `argv[1]` is the script being run, with user arguments after that
       * - `'electron'`: `argv[0]` is the application and `argv[1]` varies depending on whether the electron application is packaged
       * - `'user'`: just user arguments
       *
       * @example
       * program.parse(); // parse process.argv and auto-detect electron and special node flags
       * program.parse(process.argv); // assume argv[0] is app and argv[1] is script
       * program.parse(my-args, { from: 'user' }); // just user supplied arguments, nothing special about argv[0]
       *
       * @param {string[]} [argv] - optional, defaults to process.argv
       * @param {object} [parseOptions] - optionally specify style of options with from: node/user/electron
       * @param {string} [parseOptions.from] - where the args are from: 'node', 'user', 'electron'
       * @return {Command} `this` command for chaining
       */
      parse(argv, parseOptions) {
        const userArgs = this._prepareUserArgs(argv, parseOptions);
        this._parseCommand([], userArgs);
        return this;
      }
      /**
       * Parse `argv`, setting options and invoking commands when defined.
       *
       * Call with no parameters to parse `process.argv`. Detects Electron and special node options like `node --eval`. Easy mode!
       *
       * Or call with an array of strings to parse, and optionally where the user arguments start by specifying where the arguments are `from`:
       * - `'node'`: default, `argv[0]` is the application and `argv[1]` is the script being run, with user arguments after that
       * - `'electron'`: `argv[0]` is the application and `argv[1]` varies depending on whether the electron application is packaged
       * - `'user'`: just user arguments
       *
       * @example
       * await program.parseAsync(); // parse process.argv and auto-detect electron and special node flags
       * await program.parseAsync(process.argv); // assume argv[0] is app and argv[1] is script
       * await program.parseAsync(my-args, { from: 'user' }); // just user supplied arguments, nothing special about argv[0]
       *
       * @param {string[]} [argv]
       * @param {object} [parseOptions]
       * @param {string} parseOptions.from - where the args are from: 'node', 'user', 'electron'
       * @return {Promise}
       */
      async parseAsync(argv, parseOptions) {
        const userArgs = this._prepareUserArgs(argv, parseOptions);
        await this._parseCommand([], userArgs);
        return this;
      }
      /**
       * Execute a sub-command executable.
       *
       * @private
       */
      _executeSubCommand(subcommand, args) {
        args = args.slice();
        let launchWithNode = false;
        const sourceExt = [".js", ".ts", ".tsx", ".mjs", ".cjs"];
        function findFile(baseDir, baseName) {
          const localBin = path.resolve(baseDir, baseName);
          if (fs.existsSync(localBin)) return localBin;
          if (sourceExt.includes(path.extname(baseName))) return void 0;
          const foundExt = sourceExt.find(
            (ext) => fs.existsSync(`${localBin}${ext}`)
          );
          if (foundExt) return `${localBin}${foundExt}`;
          return void 0;
        }
        this._checkForMissingMandatoryOptions();
        this._checkForConflictingOptions();
        let executableFile = subcommand._executableFile || `${this._name}-${subcommand._name}`;
        let executableDir = this._executableDir || "";
        if (this._scriptPath) {
          let resolvedScriptPath;
          try {
            resolvedScriptPath = fs.realpathSync(this._scriptPath);
          } catch (err) {
            resolvedScriptPath = this._scriptPath;
          }
          executableDir = path.resolve(
            path.dirname(resolvedScriptPath),
            executableDir
          );
        }
        if (executableDir) {
          let localFile = findFile(executableDir, executableFile);
          if (!localFile && !subcommand._executableFile && this._scriptPath) {
            const legacyName = path.basename(
              this._scriptPath,
              path.extname(this._scriptPath)
            );
            if (legacyName !== this._name) {
              localFile = findFile(
                executableDir,
                `${legacyName}-${subcommand._name}`
              );
            }
          }
          executableFile = localFile || executableFile;
        }
        launchWithNode = sourceExt.includes(path.extname(executableFile));
        let proc;
        if (process3.platform !== "win32") {
          if (launchWithNode) {
            args.unshift(executableFile);
            args = incrementNodeInspectorPort(process3.execArgv).concat(args);
            proc = childProcess.spawn(process3.argv[0], args, { stdio: "inherit" });
          } else {
            proc = childProcess.spawn(executableFile, args, { stdio: "inherit" });
          }
        } else {
          args.unshift(executableFile);
          args = incrementNodeInspectorPort(process3.execArgv).concat(args);
          proc = childProcess.spawn(process3.execPath, args, { stdio: "inherit" });
        }
        if (!proc.killed) {
          const signals = ["SIGUSR1", "SIGUSR2", "SIGTERM", "SIGINT", "SIGHUP"];
          signals.forEach((signal) => {
            process3.on(signal, () => {
              if (proc.killed === false && proc.exitCode === null) {
                proc.kill(signal);
              }
            });
          });
        }
        const exitCallback = this._exitCallback;
        proc.on("close", (code) => {
          code = code ?? 1;
          if (!exitCallback) {
            process3.exit(code);
          } else {
            exitCallback(
              new CommanderError2(
                code,
                "commander.executeSubCommandAsync",
                "(close)"
              )
            );
          }
        });
        proc.on("error", (err) => {
          if (err.code === "ENOENT") {
            const executableDirMessage = executableDir ? `searched for local subcommand relative to directory '${executableDir}'` : "no directory for search for local subcommand, use .executableDir() to supply a custom directory";
            const executableMissing = `'${executableFile}' does not exist
 - if '${subcommand._name}' is not meant to be an executable command, remove description parameter from '.command()' and use '.description()' instead
 - if the default executable name is not suitable, use the executableFile option to supply a custom name or path
 - ${executableDirMessage}`;
            throw new Error(executableMissing);
          } else if (err.code === "EACCES") {
            throw new Error(`'${executableFile}' not executable`);
          }
          if (!exitCallback) {
            process3.exit(1);
          } else {
            const wrappedError = new CommanderError2(
              1,
              "commander.executeSubCommandAsync",
              "(error)"
            );
            wrappedError.nestedError = err;
            exitCallback(wrappedError);
          }
        });
        this.runningCommand = proc;
      }
      /**
       * @private
       */
      _dispatchSubcommand(commandName, operands, unknown) {
        const subCommand = this._findCommand(commandName);
        if (!subCommand) this.help({ error: true });
        let promiseChain;
        promiseChain = this._chainOrCallSubCommandHook(
          promiseChain,
          subCommand,
          "preSubcommand"
        );
        promiseChain = this._chainOrCall(promiseChain, () => {
          if (subCommand._executableHandler) {
            this._executeSubCommand(subCommand, operands.concat(unknown));
          } else {
            return subCommand._parseCommand(operands, unknown);
          }
        });
        return promiseChain;
      }
      /**
       * Invoke help directly if possible, or dispatch if necessary.
       * e.g. help foo
       *
       * @private
       */
      _dispatchHelpCommand(subcommandName) {
        if (!subcommandName) {
          this.help();
        }
        const subCommand = this._findCommand(subcommandName);
        if (subCommand && !subCommand._executableHandler) {
          subCommand.help();
        }
        return this._dispatchSubcommand(
          subcommandName,
          [],
          [this._getHelpOption()?.long ?? this._getHelpOption()?.short ?? "--help"]
        );
      }
      /**
       * Check this.args against expected this.registeredArguments.
       *
       * @private
       */
      _checkNumberOfArguments() {
        this.registeredArguments.forEach((arg, i) => {
          if (arg.required && this.args[i] == null) {
            this.missingArgument(arg.name());
          }
        });
        if (this.registeredArguments.length > 0 && this.registeredArguments[this.registeredArguments.length - 1].variadic) {
          return;
        }
        if (this.args.length > this.registeredArguments.length) {
          this._excessArguments(this.args);
        }
      }
      /**
       * Process this.args using this.registeredArguments and save as this.processedArgs!
       *
       * @private
       */
      _processArguments() {
        const myParseArg = (argument, value, previous) => {
          let parsedValue = value;
          if (value !== null && argument.parseArg) {
            const invalidValueMessage = `error: command-argument value '${value}' is invalid for argument '${argument.name()}'.`;
            parsedValue = this._callParseArg(
              argument,
              value,
              previous,
              invalidValueMessage
            );
          }
          return parsedValue;
        };
        this._checkNumberOfArguments();
        const processedArgs = [];
        this.registeredArguments.forEach((declaredArg, index) => {
          let value = declaredArg.defaultValue;
          if (declaredArg.variadic) {
            if (index < this.args.length) {
              value = this.args.slice(index);
              if (declaredArg.parseArg) {
                value = value.reduce((processed, v) => {
                  return myParseArg(declaredArg, v, processed);
                }, declaredArg.defaultValue);
              }
            } else if (value === void 0) {
              value = [];
            }
          } else if (index < this.args.length) {
            value = this.args[index];
            if (declaredArg.parseArg) {
              value = myParseArg(declaredArg, value, declaredArg.defaultValue);
            }
          }
          processedArgs[index] = value;
        });
        this.processedArgs = processedArgs;
      }
      /**
       * Once we have a promise we chain, but call synchronously until then.
       *
       * @param {(Promise|undefined)} promise
       * @param {Function} fn
       * @return {(Promise|undefined)}
       * @private
       */
      _chainOrCall(promise, fn) {
        if (promise && promise.then && typeof promise.then === "function") {
          return promise.then(() => fn());
        }
        return fn();
      }
      /**
       *
       * @param {(Promise|undefined)} promise
       * @param {string} event
       * @return {(Promise|undefined)}
       * @private
       */
      _chainOrCallHooks(promise, event) {
        let result = promise;
        const hooks = [];
        this._getCommandAndAncestors().reverse().filter((cmd) => cmd._lifeCycleHooks[event] !== void 0).forEach((hookedCommand) => {
          hookedCommand._lifeCycleHooks[event].forEach((callback) => {
            hooks.push({ hookedCommand, callback });
          });
        });
        if (event === "postAction") {
          hooks.reverse();
        }
        hooks.forEach((hookDetail) => {
          result = this._chainOrCall(result, () => {
            return hookDetail.callback(hookDetail.hookedCommand, this);
          });
        });
        return result;
      }
      /**
       *
       * @param {(Promise|undefined)} promise
       * @param {Command} subCommand
       * @param {string} event
       * @return {(Promise|undefined)}
       * @private
       */
      _chainOrCallSubCommandHook(promise, subCommand, event) {
        let result = promise;
        if (this._lifeCycleHooks[event] !== void 0) {
          this._lifeCycleHooks[event].forEach((hook) => {
            result = this._chainOrCall(result, () => {
              return hook(this, subCommand);
            });
          });
        }
        return result;
      }
      /**
       * Process arguments in context of this command.
       * Returns action result, in case it is a promise.
       *
       * @private
       */
      _parseCommand(operands, unknown) {
        const parsed = this.parseOptions(unknown);
        this._parseOptionsEnv();
        this._parseOptionsImplied();
        operands = operands.concat(parsed.operands);
        unknown = parsed.unknown;
        this.args = operands.concat(unknown);
        if (operands && this._findCommand(operands[0])) {
          return this._dispatchSubcommand(operands[0], operands.slice(1), unknown);
        }
        if (this._getHelpCommand() && operands[0] === this._getHelpCommand().name()) {
          return this._dispatchHelpCommand(operands[1]);
        }
        if (this._defaultCommandName) {
          this._outputHelpIfRequested(unknown);
          return this._dispatchSubcommand(
            this._defaultCommandName,
            operands,
            unknown
          );
        }
        if (this.commands.length && this.args.length === 0 && !this._actionHandler && !this._defaultCommandName) {
          this.help({ error: true });
        }
        this._outputHelpIfRequested(parsed.unknown);
        this._checkForMissingMandatoryOptions();
        this._checkForConflictingOptions();
        const checkForUnknownOptions = () => {
          if (parsed.unknown.length > 0) {
            this.unknownOption(parsed.unknown[0]);
          }
        };
        const commandEvent = `command:${this.name()}`;
        if (this._actionHandler) {
          checkForUnknownOptions();
          this._processArguments();
          let promiseChain;
          promiseChain = this._chainOrCallHooks(promiseChain, "preAction");
          promiseChain = this._chainOrCall(
            promiseChain,
            () => this._actionHandler(this.processedArgs)
          );
          if (this.parent) {
            promiseChain = this._chainOrCall(promiseChain, () => {
              this.parent.emit(commandEvent, operands, unknown);
            });
          }
          promiseChain = this._chainOrCallHooks(promiseChain, "postAction");
          return promiseChain;
        }
        if (this.parent && this.parent.listenerCount(commandEvent)) {
          checkForUnknownOptions();
          this._processArguments();
          this.parent.emit(commandEvent, operands, unknown);
        } else if (operands.length) {
          if (this._findCommand("*")) {
            return this._dispatchSubcommand("*", operands, unknown);
          }
          if (this.listenerCount("command:*")) {
            this.emit("command:*", operands, unknown);
          } else if (this.commands.length) {
            this.unknownCommand();
          } else {
            checkForUnknownOptions();
            this._processArguments();
          }
        } else if (this.commands.length) {
          checkForUnknownOptions();
          this.help({ error: true });
        } else {
          checkForUnknownOptions();
          this._processArguments();
        }
      }
      /**
       * Find matching command.
       *
       * @private
       * @return {Command | undefined}
       */
      _findCommand(name) {
        if (!name) return void 0;
        return this.commands.find(
          (cmd) => cmd._name === name || cmd._aliases.includes(name)
        );
      }
      /**
       * Return an option matching `arg` if any.
       *
       * @param {string} arg
       * @return {Option}
       * @package
       */
      _findOption(arg) {
        return this.options.find((option) => option.is(arg));
      }
      /**
       * Display an error message if a mandatory option does not have a value.
       * Called after checking for help flags in leaf subcommand.
       *
       * @private
       */
      _checkForMissingMandatoryOptions() {
        this._getCommandAndAncestors().forEach((cmd) => {
          cmd.options.forEach((anOption) => {
            if (anOption.mandatory && cmd.getOptionValue(anOption.attributeName()) === void 0) {
              cmd.missingMandatoryOptionValue(anOption);
            }
          });
        });
      }
      /**
       * Display an error message if conflicting options are used together in this.
       *
       * @private
       */
      _checkForConflictingLocalOptions() {
        const definedNonDefaultOptions = this.options.filter((option) => {
          const optionKey = option.attributeName();
          if (this.getOptionValue(optionKey) === void 0) {
            return false;
          }
          return this.getOptionValueSource(optionKey) !== "default";
        });
        const optionsWithConflicting = definedNonDefaultOptions.filter(
          (option) => option.conflictsWith.length > 0
        );
        optionsWithConflicting.forEach((option) => {
          const conflictingAndDefined = definedNonDefaultOptions.find(
            (defined) => option.conflictsWith.includes(defined.attributeName())
          );
          if (conflictingAndDefined) {
            this._conflictingOption(option, conflictingAndDefined);
          }
        });
      }
      /**
       * Display an error message if conflicting options are used together.
       * Called after checking for help flags in leaf subcommand.
       *
       * @private
       */
      _checkForConflictingOptions() {
        this._getCommandAndAncestors().forEach((cmd) => {
          cmd._checkForConflictingLocalOptions();
        });
      }
      /**
       * Parse options from `argv` removing known options,
       * and return argv split into operands and unknown arguments.
       *
       * Examples:
       *
       *     argv => operands, unknown
       *     --known kkk op => [op], []
       *     op --known kkk => [op], []
       *     sub --unknown uuu op => [sub], [--unknown uuu op]
       *     sub -- --unknown uuu op => [sub --unknown uuu op], []
       *
       * @param {string[]} argv
       * @return {{operands: string[], unknown: string[]}}
       */
      parseOptions(argv) {
        const operands = [];
        const unknown = [];
        let dest = operands;
        const args = argv.slice();
        function maybeOption(arg) {
          return arg.length > 1 && arg[0] === "-";
        }
        let activeVariadicOption = null;
        while (args.length) {
          const arg = args.shift();
          if (arg === "--") {
            if (dest === unknown) dest.push(arg);
            dest.push(...args);
            break;
          }
          if (activeVariadicOption && !maybeOption(arg)) {
            this.emit(`option:${activeVariadicOption.name()}`, arg);
            continue;
          }
          activeVariadicOption = null;
          if (maybeOption(arg)) {
            const option = this._findOption(arg);
            if (option) {
              if (option.required) {
                const value = args.shift();
                if (value === void 0) this.optionMissingArgument(option);
                this.emit(`option:${option.name()}`, value);
              } else if (option.optional) {
                let value = null;
                if (args.length > 0 && !maybeOption(args[0])) {
                  value = args.shift();
                }
                this.emit(`option:${option.name()}`, value);
              } else {
                this.emit(`option:${option.name()}`);
              }
              activeVariadicOption = option.variadic ? option : null;
              continue;
            }
          }
          if (arg.length > 2 && arg[0] === "-" && arg[1] !== "-") {
            const option = this._findOption(`-${arg[1]}`);
            if (option) {
              if (option.required || option.optional && this._combineFlagAndOptionalValue) {
                this.emit(`option:${option.name()}`, arg.slice(2));
              } else {
                this.emit(`option:${option.name()}`);
                args.unshift(`-${arg.slice(2)}`);
              }
              continue;
            }
          }
          if (/^--[^=]+=/.test(arg)) {
            const index = arg.indexOf("=");
            const option = this._findOption(arg.slice(0, index));
            if (option && (option.required || option.optional)) {
              this.emit(`option:${option.name()}`, arg.slice(index + 1));
              continue;
            }
          }
          if (maybeOption(arg)) {
            dest = unknown;
          }
          if ((this._enablePositionalOptions || this._passThroughOptions) && operands.length === 0 && unknown.length === 0) {
            if (this._findCommand(arg)) {
              operands.push(arg);
              if (args.length > 0) unknown.push(...args);
              break;
            } else if (this._getHelpCommand() && arg === this._getHelpCommand().name()) {
              operands.push(arg);
              if (args.length > 0) operands.push(...args);
              break;
            } else if (this._defaultCommandName) {
              unknown.push(arg);
              if (args.length > 0) unknown.push(...args);
              break;
            }
          }
          if (this._passThroughOptions) {
            dest.push(arg);
            if (args.length > 0) dest.push(...args);
            break;
          }
          dest.push(arg);
        }
        return { operands, unknown };
      }
      /**
       * Return an object containing local option values as key-value pairs.
       *
       * @return {object}
       */
      opts() {
        if (this._storeOptionsAsProperties) {
          const result = {};
          const len = this.options.length;
          for (let i = 0; i < len; i++) {
            const key = this.options[i].attributeName();
            result[key] = key === this._versionOptionName ? this._version : this[key];
          }
          return result;
        }
        return this._optionValues;
      }
      /**
       * Return an object containing merged local and global option values as key-value pairs.
       *
       * @return {object}
       */
      optsWithGlobals() {
        return this._getCommandAndAncestors().reduce(
          (combinedOptions, cmd) => Object.assign(combinedOptions, cmd.opts()),
          {}
        );
      }
      /**
       * Display error message and exit (or call exitOverride).
       *
       * @param {string} message
       * @param {object} [errorOptions]
       * @param {string} [errorOptions.code] - an id string representing the error
       * @param {number} [errorOptions.exitCode] - used with process.exit
       */
      error(message, errorOptions) {
        this._outputConfiguration.outputError(
          `${message}
`,
          this._outputConfiguration.writeErr
        );
        if (typeof this._showHelpAfterError === "string") {
          this._outputConfiguration.writeErr(`${this._showHelpAfterError}
`);
        } else if (this._showHelpAfterError) {
          this._outputConfiguration.writeErr("\n");
          this.outputHelp({ error: true });
        }
        const config2 = errorOptions || {};
        const exitCode = config2.exitCode || 1;
        const code = config2.code || "commander.error";
        this._exit(exitCode, code, message);
      }
      /**
       * Apply any option related environment variables, if option does
       * not have a value from cli or client code.
       *
       * @private
       */
      _parseOptionsEnv() {
        this.options.forEach((option) => {
          if (option.envVar && option.envVar in process3.env) {
            const optionKey = option.attributeName();
            if (this.getOptionValue(optionKey) === void 0 || ["default", "config", "env"].includes(
              this.getOptionValueSource(optionKey)
            )) {
              if (option.required || option.optional) {
                this.emit(`optionEnv:${option.name()}`, process3.env[option.envVar]);
              } else {
                this.emit(`optionEnv:${option.name()}`);
              }
            }
          }
        });
      }
      /**
       * Apply any implied option values, if option is undefined or default value.
       *
       * @private
       */
      _parseOptionsImplied() {
        const dualHelper = new DualOptions(this.options);
        const hasCustomOptionValue = (optionKey) => {
          return this.getOptionValue(optionKey) !== void 0 && !["default", "implied"].includes(this.getOptionValueSource(optionKey));
        };
        this.options.filter(
          (option) => option.implied !== void 0 && hasCustomOptionValue(option.attributeName()) && dualHelper.valueFromOption(
            this.getOptionValue(option.attributeName()),
            option
          )
        ).forEach((option) => {
          Object.keys(option.implied).filter((impliedKey) => !hasCustomOptionValue(impliedKey)).forEach((impliedKey) => {
            this.setOptionValueWithSource(
              impliedKey,
              option.implied[impliedKey],
              "implied"
            );
          });
        });
      }
      /**
       * Argument `name` is missing.
       *
       * @param {string} name
       * @private
       */
      missingArgument(name) {
        const message = `error: missing required argument '${name}'`;
        this.error(message, { code: "commander.missingArgument" });
      }
      /**
       * `Option` is missing an argument.
       *
       * @param {Option} option
       * @private
       */
      optionMissingArgument(option) {
        const message = `error: option '${option.flags}' argument missing`;
        this.error(message, { code: "commander.optionMissingArgument" });
      }
      /**
       * `Option` does not have a value, and is a mandatory option.
       *
       * @param {Option} option
       * @private
       */
      missingMandatoryOptionValue(option) {
        const message = `error: required option '${option.flags}' not specified`;
        this.error(message, { code: "commander.missingMandatoryOptionValue" });
      }
      /**
       * `Option` conflicts with another option.
       *
       * @param {Option} option
       * @param {Option} conflictingOption
       * @private
       */
      _conflictingOption(option, conflictingOption) {
        const findBestOptionFromValue = (option2) => {
          const optionKey = option2.attributeName();
          const optionValue = this.getOptionValue(optionKey);
          const negativeOption = this.options.find(
            (target) => target.negate && optionKey === target.attributeName()
          );
          const positiveOption = this.options.find(
            (target) => !target.negate && optionKey === target.attributeName()
          );
          if (negativeOption && (negativeOption.presetArg === void 0 && optionValue === false || negativeOption.presetArg !== void 0 && optionValue === negativeOption.presetArg)) {
            return negativeOption;
          }
          return positiveOption || option2;
        };
        const getErrorMessage = (option2) => {
          const bestOption = findBestOptionFromValue(option2);
          const optionKey = bestOption.attributeName();
          const source = this.getOptionValueSource(optionKey);
          if (source === "env") {
            return `environment variable '${bestOption.envVar}'`;
          }
          return `option '${bestOption.flags}'`;
        };
        const message = `error: ${getErrorMessage(option)} cannot be used with ${getErrorMessage(conflictingOption)}`;
        this.error(message, { code: "commander.conflictingOption" });
      }
      /**
       * Unknown option `flag`.
       *
       * @param {string} flag
       * @private
       */
      unknownOption(flag) {
        if (this._allowUnknownOption) return;
        let suggestion = "";
        if (flag.startsWith("--") && this._showSuggestionAfterError) {
          let candidateFlags = [];
          let command = this;
          do {
            const moreFlags = command.createHelp().visibleOptions(command).filter((option) => option.long).map((option) => option.long);
            candidateFlags = candidateFlags.concat(moreFlags);
            command = command.parent;
          } while (command && !command._enablePositionalOptions);
          suggestion = suggestSimilar(flag, candidateFlags);
        }
        const message = `error: unknown option '${flag}'${suggestion}`;
        this.error(message, { code: "commander.unknownOption" });
      }
      /**
       * Excess arguments, more than expected.
       *
       * @param {string[]} receivedArgs
       * @private
       */
      _excessArguments(receivedArgs) {
        if (this._allowExcessArguments) return;
        const expected = this.registeredArguments.length;
        const s = expected === 1 ? "" : "s";
        const forSubcommand = this.parent ? ` for '${this.name()}'` : "";
        const message = `error: too many arguments${forSubcommand}. Expected ${expected} argument${s} but got ${receivedArgs.length}.`;
        this.error(message, { code: "commander.excessArguments" });
      }
      /**
       * Unknown command.
       *
       * @private
       */
      unknownCommand() {
        const unknownName = this.args[0];
        let suggestion = "";
        if (this._showSuggestionAfterError) {
          const candidateNames = [];
          this.createHelp().visibleCommands(this).forEach((command) => {
            candidateNames.push(command.name());
            if (command.alias()) candidateNames.push(command.alias());
          });
          suggestion = suggestSimilar(unknownName, candidateNames);
        }
        const message = `error: unknown command '${unknownName}'${suggestion}`;
        this.error(message, { code: "commander.unknownCommand" });
      }
      /**
       * Get or set the program version.
       *
       * This method auto-registers the "-V, --version" option which will print the version number.
       *
       * You can optionally supply the flags and description to override the defaults.
       *
       * @param {string} [str]
       * @param {string} [flags]
       * @param {string} [description]
       * @return {(this | string | undefined)} `this` command for chaining, or version string if no arguments
       */
      version(str, flags, description) {
        if (str === void 0) return this._version;
        this._version = str;
        flags = flags || "-V, --version";
        description = description || "output the version number";
        const versionOption = this.createOption(flags, description);
        this._versionOptionName = versionOption.attributeName();
        this._registerOption(versionOption);
        this.on("option:" + versionOption.name(), () => {
          this._outputConfiguration.writeOut(`${str}
`);
          this._exit(0, "commander.version", str);
        });
        return this;
      }
      /**
       * Set the description.
       *
       * @param {string} [str]
       * @param {object} [argsDescription]
       * @return {(string|Command)}
       */
      description(str, argsDescription) {
        if (str === void 0 && argsDescription === void 0)
          return this._description;
        this._description = str;
        if (argsDescription) {
          this._argsDescription = argsDescription;
        }
        return this;
      }
      /**
       * Set the summary. Used when listed as subcommand of parent.
       *
       * @param {string} [str]
       * @return {(string|Command)}
       */
      summary(str) {
        if (str === void 0) return this._summary;
        this._summary = str;
        return this;
      }
      /**
       * Set an alias for the command.
       *
       * You may call more than once to add multiple aliases. Only the first alias is shown in the auto-generated help.
       *
       * @param {string} [alias]
       * @return {(string|Command)}
       */
      alias(alias) {
        if (alias === void 0) return this._aliases[0];
        let command = this;
        if (this.commands.length !== 0 && this.commands[this.commands.length - 1]._executableHandler) {
          command = this.commands[this.commands.length - 1];
        }
        if (alias === command._name)
          throw new Error("Command alias can't be the same as its name");
        const matchingCommand = this.parent?._findCommand(alias);
        if (matchingCommand) {
          const existingCmd = [matchingCommand.name()].concat(matchingCommand.aliases()).join("|");
          throw new Error(
            `cannot add alias '${alias}' to command '${this.name()}' as already have command '${existingCmd}'`
          );
        }
        command._aliases.push(alias);
        return this;
      }
      /**
       * Set aliases for the command.
       *
       * Only the first alias is shown in the auto-generated help.
       *
       * @param {string[]} [aliases]
       * @return {(string[]|Command)}
       */
      aliases(aliases) {
        if (aliases === void 0) return this._aliases;
        aliases.forEach((alias) => this.alias(alias));
        return this;
      }
      /**
       * Set / get the command usage `str`.
       *
       * @param {string} [str]
       * @return {(string|Command)}
       */
      usage(str) {
        if (str === void 0) {
          if (this._usage) return this._usage;
          const args = this.registeredArguments.map((arg) => {
            return humanReadableArgName(arg);
          });
          return [].concat(
            this.options.length || this._helpOption !== null ? "[options]" : [],
            this.commands.length ? "[command]" : [],
            this.registeredArguments.length ? args : []
          ).join(" ");
        }
        this._usage = str;
        return this;
      }
      /**
       * Get or set the name of the command.
       *
       * @param {string} [str]
       * @return {(string|Command)}
       */
      name(str) {
        if (str === void 0) return this._name;
        this._name = str;
        return this;
      }
      /**
       * Set the name of the command from script filename, such as process.argv[1],
       * or require.main.filename, or __filename.
       *
       * (Used internally and public although not documented in README.)
       *
       * @example
       * program.nameFromFilename(require.main.filename);
       *
       * @param {string} filename
       * @return {Command}
       */
      nameFromFilename(filename) {
        this._name = path.basename(filename, path.extname(filename));
        return this;
      }
      /**
       * Get or set the directory for searching for executable subcommands of this command.
       *
       * @example
       * program.executableDir(__dirname);
       * // or
       * program.executableDir('subcommands');
       *
       * @param {string} [path]
       * @return {(string|null|Command)}
       */
      executableDir(path2) {
        if (path2 === void 0) return this._executableDir;
        this._executableDir = path2;
        return this;
      }
      /**
       * Return program help documentation.
       *
       * @param {{ error: boolean }} [contextOptions] - pass {error:true} to wrap for stderr instead of stdout
       * @return {string}
       */
      helpInformation(contextOptions) {
        const helper = this.createHelp();
        if (helper.helpWidth === void 0) {
          helper.helpWidth = contextOptions && contextOptions.error ? this._outputConfiguration.getErrHelpWidth() : this._outputConfiguration.getOutHelpWidth();
        }
        return helper.formatHelp(this, helper);
      }
      /**
       * @private
       */
      _getHelpContext(contextOptions) {
        contextOptions = contextOptions || {};
        const context = { error: !!contextOptions.error };
        let write;
        if (context.error) {
          write = (arg) => this._outputConfiguration.writeErr(arg);
        } else {
          write = (arg) => this._outputConfiguration.writeOut(arg);
        }
        context.write = contextOptions.write || write;
        context.command = this;
        return context;
      }
      /**
       * Output help information for this command.
       *
       * Outputs built-in help, and custom text added using `.addHelpText()`.
       *
       * @param {{ error: boolean } | Function} [contextOptions] - pass {error:true} to write to stderr instead of stdout
       */
      outputHelp(contextOptions) {
        let deprecatedCallback;
        if (typeof contextOptions === "function") {
          deprecatedCallback = contextOptions;
          contextOptions = void 0;
        }
        const context = this._getHelpContext(contextOptions);
        this._getCommandAndAncestors().reverse().forEach((command) => command.emit("beforeAllHelp", context));
        this.emit("beforeHelp", context);
        let helpInformation = this.helpInformation(context);
        if (deprecatedCallback) {
          helpInformation = deprecatedCallback(helpInformation);
          if (typeof helpInformation !== "string" && !Buffer.isBuffer(helpInformation)) {
            throw new Error("outputHelp callback must return a string or a Buffer");
          }
        }
        context.write(helpInformation);
        if (this._getHelpOption()?.long) {
          this.emit(this._getHelpOption().long);
        }
        this.emit("afterHelp", context);
        this._getCommandAndAncestors().forEach(
          (command) => command.emit("afterAllHelp", context)
        );
      }
      /**
       * You can pass in flags and a description to customise the built-in help option.
       * Pass in false to disable the built-in help option.
       *
       * @example
       * program.helpOption('-?, --help' 'show help'); // customise
       * program.helpOption(false); // disable
       *
       * @param {(string | boolean)} flags
       * @param {string} [description]
       * @return {Command} `this` command for chaining
       */
      helpOption(flags, description) {
        if (typeof flags === "boolean") {
          if (flags) {
            this._helpOption = this._helpOption ?? void 0;
          } else {
            this._helpOption = null;
          }
          return this;
        }
        flags = flags ?? "-h, --help";
        description = description ?? "display help for command";
        this._helpOption = this.createOption(flags, description);
        return this;
      }
      /**
       * Lazy create help option.
       * Returns null if has been disabled with .helpOption(false).
       *
       * @returns {(Option | null)} the help option
       * @package
       */
      _getHelpOption() {
        if (this._helpOption === void 0) {
          this.helpOption(void 0, void 0);
        }
        return this._helpOption;
      }
      /**
       * Supply your own option to use for the built-in help option.
       * This is an alternative to using helpOption() to customise the flags and description etc.
       *
       * @param {Option} option
       * @return {Command} `this` command for chaining
       */
      addHelpOption(option) {
        this._helpOption = option;
        return this;
      }
      /**
       * Output help information and exit.
       *
       * Outputs built-in help, and custom text added using `.addHelpText()`.
       *
       * @param {{ error: boolean }} [contextOptions] - pass {error:true} to write to stderr instead of stdout
       */
      help(contextOptions) {
        this.outputHelp(contextOptions);
        let exitCode = process3.exitCode || 0;
        if (exitCode === 0 && contextOptions && typeof contextOptions !== "function" && contextOptions.error) {
          exitCode = 1;
        }
        this._exit(exitCode, "commander.help", "(outputHelp)");
      }
      /**
       * Add additional text to be displayed with the built-in help.
       *
       * Position is 'before' or 'after' to affect just this command,
       * and 'beforeAll' or 'afterAll' to affect this command and all its subcommands.
       *
       * @param {string} position - before or after built-in help
       * @param {(string | Function)} text - string to add, or a function returning a string
       * @return {Command} `this` command for chaining
       */
      addHelpText(position, text) {
        const allowedValues = ["beforeAll", "before", "after", "afterAll"];
        if (!allowedValues.includes(position)) {
          throw new Error(`Unexpected value for position to addHelpText.
Expecting one of '${allowedValues.join("', '")}'`);
        }
        const helpEvent = `${position}Help`;
        this.on(helpEvent, (context) => {
          let helpStr;
          if (typeof text === "function") {
            helpStr = text({ error: context.error, command: context.command });
          } else {
            helpStr = text;
          }
          if (helpStr) {
            context.write(`${helpStr}
`);
          }
        });
        return this;
      }
      /**
       * Output help information if help flags specified
       *
       * @param {Array} args - array of options to search for help flags
       * @private
       */
      _outputHelpIfRequested(args) {
        const helpOption = this._getHelpOption();
        const helpRequested = helpOption && args.find((arg) => helpOption.is(arg));
        if (helpRequested) {
          this.outputHelp();
          this._exit(0, "commander.helpDisplayed", "(outputHelp)");
        }
      }
    };
    function incrementNodeInspectorPort(args) {
      return args.map((arg) => {
        if (!arg.startsWith("--inspect")) {
          return arg;
        }
        let debugOption;
        let debugHost = "127.0.0.1";
        let debugPort = "9229";
        let match;
        if ((match = arg.match(/^(--inspect(-brk)?)$/)) !== null) {
          debugOption = match[1];
        } else if ((match = arg.match(/^(--inspect(-brk|-port)?)=([^:]+)$/)) !== null) {
          debugOption = match[1];
          if (/^\d+$/.test(match[3])) {
            debugPort = match[3];
          } else {
            debugHost = match[3];
          }
        } else if ((match = arg.match(/^(--inspect(-brk|-port)?)=([^:]+):(\d+)$/)) !== null) {
          debugOption = match[1];
          debugHost = match[3];
          debugPort = match[4];
        }
        if (debugOption && debugPort !== "0") {
          return `${debugOption}=${debugHost}:${parseInt(debugPort) + 1}`;
        }
        return arg;
      });
    }
    exports2.Command = Command2;
  }
});

// node_modules/commander/index.js
var require_commander = __commonJS({
  "node_modules/commander/index.js"(exports2) {
    var { Argument: Argument2 } = require_argument();
    var { Command: Command2 } = require_command();
    var { CommanderError: CommanderError2, InvalidArgumentError: InvalidArgumentError2 } = require_error();
    var { Help: Help2 } = require_help();
    var { Option: Option2 } = require_option();
    exports2.program = new Command2();
    exports2.createCommand = (name) => new Command2(name);
    exports2.createOption = (flags, description) => new Option2(flags, description);
    exports2.createArgument = (name, description) => new Argument2(name, description);
    exports2.Command = Command2;
    exports2.Option = Option2;
    exports2.Argument = Argument2;
    exports2.Help = Help2;
    exports2.CommanderError = CommanderError2;
    exports2.InvalidArgumentError = InvalidArgumentError2;
    exports2.InvalidOptionArgumentError = InvalidArgumentError2;
  }
});

// src/cli.ts
var import_dotenv = __toESM(require_main(), 1);

// node_modules/commander/esm.mjs
var import_index = __toESM(require_commander(), 1);
var {
  program,
  createCommand,
  createArgument,
  createOption,
  CommanderError,
  InvalidArgumentError,
  InvalidOptionArgumentError,
  // deprecated old name
  Command,
  Argument,
  Option,
  Help
} = import_index.default;

// src/commands/build.ts
var import_node_path6 = require("node:path");

// node_modules/chalk/source/vendor/ansi-styles/index.js
var ANSI_BACKGROUND_OFFSET = 10;
var wrapAnsi16 = (offset = 0) => (code) => `\x1B[${code + offset}m`;
var wrapAnsi256 = (offset = 0) => (code) => `\x1B[${38 + offset};5;${code}m`;
var wrapAnsi16m = (offset = 0) => (red, green, blue) => `\x1B[${38 + offset};2;${red};${green};${blue}m`;
var styles = {
  modifier: {
    reset: [0, 0],
    // 21 isn't widely supported and 22 does the same thing
    bold: [1, 22],
    dim: [2, 22],
    italic: [3, 23],
    underline: [4, 24],
    overline: [53, 55],
    inverse: [7, 27],
    hidden: [8, 28],
    strikethrough: [9, 29]
  },
  color: {
    black: [30, 39],
    red: [31, 39],
    green: [32, 39],
    yellow: [33, 39],
    blue: [34, 39],
    magenta: [35, 39],
    cyan: [36, 39],
    white: [37, 39],
    // Bright color
    blackBright: [90, 39],
    gray: [90, 39],
    // Alias of `blackBright`
    grey: [90, 39],
    // Alias of `blackBright`
    redBright: [91, 39],
    greenBright: [92, 39],
    yellowBright: [93, 39],
    blueBright: [94, 39],
    magentaBright: [95, 39],
    cyanBright: [96, 39],
    whiteBright: [97, 39]
  },
  bgColor: {
    bgBlack: [40, 49],
    bgRed: [41, 49],
    bgGreen: [42, 49],
    bgYellow: [43, 49],
    bgBlue: [44, 49],
    bgMagenta: [45, 49],
    bgCyan: [46, 49],
    bgWhite: [47, 49],
    // Bright color
    bgBlackBright: [100, 49],
    bgGray: [100, 49],
    // Alias of `bgBlackBright`
    bgGrey: [100, 49],
    // Alias of `bgBlackBright`
    bgRedBright: [101, 49],
    bgGreenBright: [102, 49],
    bgYellowBright: [103, 49],
    bgBlueBright: [104, 49],
    bgMagentaBright: [105, 49],
    bgCyanBright: [106, 49],
    bgWhiteBright: [107, 49]
  }
};
var modifierNames = Object.keys(styles.modifier);
var foregroundColorNames = Object.keys(styles.color);
var backgroundColorNames = Object.keys(styles.bgColor);
var colorNames = [...foregroundColorNames, ...backgroundColorNames];
function assembleStyles() {
  const codes = /* @__PURE__ */ new Map();
  for (const [groupName, group] of Object.entries(styles)) {
    for (const [styleName, style] of Object.entries(group)) {
      styles[styleName] = {
        open: `\x1B[${style[0]}m`,
        close: `\x1B[${style[1]}m`
      };
      group[styleName] = styles[styleName];
      codes.set(style[0], style[1]);
    }
    Object.defineProperty(styles, groupName, {
      value: group,
      enumerable: false
    });
  }
  Object.defineProperty(styles, "codes", {
    value: codes,
    enumerable: false
  });
  styles.color.close = "\x1B[39m";
  styles.bgColor.close = "\x1B[49m";
  styles.color.ansi = wrapAnsi16();
  styles.color.ansi256 = wrapAnsi256();
  styles.color.ansi16m = wrapAnsi16m();
  styles.bgColor.ansi = wrapAnsi16(ANSI_BACKGROUND_OFFSET);
  styles.bgColor.ansi256 = wrapAnsi256(ANSI_BACKGROUND_OFFSET);
  styles.bgColor.ansi16m = wrapAnsi16m(ANSI_BACKGROUND_OFFSET);
  Object.defineProperties(styles, {
    rgbToAnsi256: {
      value(red, green, blue) {
        if (red === green && green === blue) {
          if (red < 8) {
            return 16;
          }
          if (red > 248) {
            return 231;
          }
          return Math.round((red - 8) / 247 * 24) + 232;
        }
        return 16 + 36 * Math.round(red / 255 * 5) + 6 * Math.round(green / 255 * 5) + Math.round(blue / 255 * 5);
      },
      enumerable: false
    },
    hexToRgb: {
      value(hex) {
        const matches = /[a-f\d]{6}|[a-f\d]{3}/i.exec(hex.toString(16));
        if (!matches) {
          return [0, 0, 0];
        }
        let [colorString] = matches;
        if (colorString.length === 3) {
          colorString = [...colorString].map((character) => character + character).join("");
        }
        const integer = Number.parseInt(colorString, 16);
        return [
          /* eslint-disable no-bitwise */
          integer >> 16 & 255,
          integer >> 8 & 255,
          integer & 255
          /* eslint-enable no-bitwise */
        ];
      },
      enumerable: false
    },
    hexToAnsi256: {
      value: (hex) => styles.rgbToAnsi256(...styles.hexToRgb(hex)),
      enumerable: false
    },
    ansi256ToAnsi: {
      value(code) {
        if (code < 8) {
          return 30 + code;
        }
        if (code < 16) {
          return 90 + (code - 8);
        }
        let red;
        let green;
        let blue;
        if (code >= 232) {
          red = ((code - 232) * 10 + 8) / 255;
          green = red;
          blue = red;
        } else {
          code -= 16;
          const remainder = code % 36;
          red = Math.floor(code / 36) / 5;
          green = Math.floor(remainder / 6) / 5;
          blue = remainder % 6 / 5;
        }
        const value = Math.max(red, green, blue) * 2;
        if (value === 0) {
          return 30;
        }
        let result = 30 + (Math.round(blue) << 2 | Math.round(green) << 1 | Math.round(red));
        if (value === 2) {
          result += 60;
        }
        return result;
      },
      enumerable: false
    },
    rgbToAnsi: {
      value: (red, green, blue) => styles.ansi256ToAnsi(styles.rgbToAnsi256(red, green, blue)),
      enumerable: false
    },
    hexToAnsi: {
      value: (hex) => styles.ansi256ToAnsi(styles.hexToAnsi256(hex)),
      enumerable: false
    }
  });
  return styles;
}
var ansiStyles = assembleStyles();
var ansi_styles_default = ansiStyles;

// node_modules/chalk/source/vendor/supports-color/index.js
var import_node_process = __toESM(require("node:process"), 1);
var import_node_os = __toESM(require("node:os"), 1);
var import_node_tty = __toESM(require("node:tty"), 1);
function hasFlag(flag, argv = globalThis.Deno ? globalThis.Deno.args : import_node_process.default.argv) {
  const prefix = flag.startsWith("-") ? "" : flag.length === 1 ? "-" : "--";
  const position = argv.indexOf(prefix + flag);
  const terminatorPosition = argv.indexOf("--");
  return position !== -1 && (terminatorPosition === -1 || position < terminatorPosition);
}
var { env } = import_node_process.default;
var flagForceColor;
if (hasFlag("no-color") || hasFlag("no-colors") || hasFlag("color=false") || hasFlag("color=never")) {
  flagForceColor = 0;
} else if (hasFlag("color") || hasFlag("colors") || hasFlag("color=true") || hasFlag("color=always")) {
  flagForceColor = 1;
}
function envForceColor() {
  if ("FORCE_COLOR" in env) {
    if (env.FORCE_COLOR === "true") {
      return 1;
    }
    if (env.FORCE_COLOR === "false") {
      return 0;
    }
    return env.FORCE_COLOR.length === 0 ? 1 : Math.min(Number.parseInt(env.FORCE_COLOR, 10), 3);
  }
}
function translateLevel(level) {
  if (level === 0) {
    return false;
  }
  return {
    level,
    hasBasic: true,
    has256: level >= 2,
    has16m: level >= 3
  };
}
function _supportsColor(haveStream, { streamIsTTY, sniffFlags = true } = {}) {
  const noFlagForceColor = envForceColor();
  if (noFlagForceColor !== void 0) {
    flagForceColor = noFlagForceColor;
  }
  const forceColor = sniffFlags ? flagForceColor : noFlagForceColor;
  if (forceColor === 0) {
    return 0;
  }
  if (sniffFlags) {
    if (hasFlag("color=16m") || hasFlag("color=full") || hasFlag("color=truecolor")) {
      return 3;
    }
    if (hasFlag("color=256")) {
      return 2;
    }
  }
  if ("TF_BUILD" in env && "AGENT_NAME" in env) {
    return 1;
  }
  if (haveStream && !streamIsTTY && forceColor === void 0) {
    return 0;
  }
  const min = forceColor || 0;
  if (env.TERM === "dumb") {
    return min;
  }
  if (import_node_process.default.platform === "win32") {
    const osRelease = import_node_os.default.release().split(".");
    if (Number(osRelease[0]) >= 10 && Number(osRelease[2]) >= 10586) {
      return Number(osRelease[2]) >= 14931 ? 3 : 2;
    }
    return 1;
  }
  if ("CI" in env) {
    if (["GITHUB_ACTIONS", "GITEA_ACTIONS", "CIRCLECI"].some((key) => key in env)) {
      return 3;
    }
    if (["TRAVIS", "APPVEYOR", "GITLAB_CI", "BUILDKITE", "DRONE"].some((sign) => sign in env) || env.CI_NAME === "codeship") {
      return 1;
    }
    return min;
  }
  if ("TEAMCITY_VERSION" in env) {
    return /^(9\.(0*[1-9]\d*)\.|\d{2,}\.)/.test(env.TEAMCITY_VERSION) ? 1 : 0;
  }
  if (env.COLORTERM === "truecolor") {
    return 3;
  }
  if (env.TERM === "xterm-kitty") {
    return 3;
  }
  if (env.TERM === "xterm-ghostty") {
    return 3;
  }
  if (env.TERM === "wezterm") {
    return 3;
  }
  if ("TERM_PROGRAM" in env) {
    const version = Number.parseInt((env.TERM_PROGRAM_VERSION || "").split(".")[0], 10);
    switch (env.TERM_PROGRAM) {
      case "iTerm.app": {
        return version >= 3 ? 3 : 2;
      }
      case "Apple_Terminal": {
        return 2;
      }
    }
  }
  if (/-256(color)?$/i.test(env.TERM)) {
    return 2;
  }
  if (/^screen|^xterm|^vt100|^vt220|^rxvt|color|ansi|cygwin|linux/i.test(env.TERM)) {
    return 1;
  }
  if ("COLORTERM" in env) {
    return 1;
  }
  return min;
}
function createSupportsColor(stream, options = {}) {
  const level = _supportsColor(stream, {
    streamIsTTY: stream && stream.isTTY,
    ...options
  });
  return translateLevel(level);
}
var supportsColor = {
  stdout: createSupportsColor({ isTTY: import_node_tty.default.isatty(1) }),
  stderr: createSupportsColor({ isTTY: import_node_tty.default.isatty(2) })
};
var supports_color_default = supportsColor;

// node_modules/chalk/source/utilities.js
function stringReplaceAll(string, substring, replacer) {
  let index = string.indexOf(substring);
  if (index === -1) {
    return string;
  }
  const substringLength = substring.length;
  let endIndex = 0;
  let returnValue = "";
  do {
    returnValue += string.slice(endIndex, index) + substring + replacer;
    endIndex = index + substringLength;
    index = string.indexOf(substring, endIndex);
  } while (index !== -1);
  returnValue += string.slice(endIndex);
  return returnValue;
}
function stringEncaseCRLFWithFirstIndex(string, prefix, postfix, index) {
  let endIndex = 0;
  let returnValue = "";
  do {
    const gotCR = string[index - 1] === "\r";
    returnValue += string.slice(endIndex, gotCR ? index - 1 : index) + prefix + (gotCR ? "\r\n" : "\n") + postfix;
    endIndex = index + 1;
    index = string.indexOf("\n", endIndex);
  } while (index !== -1);
  returnValue += string.slice(endIndex);
  return returnValue;
}

// node_modules/chalk/source/index.js
var { stdout: stdoutColor, stderr: stderrColor } = supports_color_default;
var GENERATOR = /* @__PURE__ */ Symbol("GENERATOR");
var STYLER = /* @__PURE__ */ Symbol("STYLER");
var IS_EMPTY = /* @__PURE__ */ Symbol("IS_EMPTY");
var levelMapping = [
  "ansi",
  "ansi",
  "ansi256",
  "ansi16m"
];
var styles2 = /* @__PURE__ */ Object.create(null);
var applyOptions = (object, options = {}) => {
  if (options.level && !(Number.isInteger(options.level) && options.level >= 0 && options.level <= 3)) {
    throw new Error("The `level` option should be an integer from 0 to 3");
  }
  const colorLevel = stdoutColor ? stdoutColor.level : 0;
  object.level = options.level === void 0 ? colorLevel : options.level;
};
var chalkFactory = (options) => {
  const chalk2 = (...strings) => strings.join(" ");
  applyOptions(chalk2, options);
  Object.setPrototypeOf(chalk2, createChalk.prototype);
  return chalk2;
};
function createChalk(options) {
  return chalkFactory(options);
}
Object.setPrototypeOf(createChalk.prototype, Function.prototype);
for (const [styleName, style] of Object.entries(ansi_styles_default)) {
  styles2[styleName] = {
    get() {
      const builder = createBuilder(this, createStyler(style.open, style.close, this[STYLER]), this[IS_EMPTY]);
      Object.defineProperty(this, styleName, { value: builder });
      return builder;
    }
  };
}
styles2.visible = {
  get() {
    const builder = createBuilder(this, this[STYLER], true);
    Object.defineProperty(this, "visible", { value: builder });
    return builder;
  }
};
var getModelAnsi = (model, level, type, ...arguments_) => {
  if (model === "rgb") {
    if (level === "ansi16m") {
      return ansi_styles_default[type].ansi16m(...arguments_);
    }
    if (level === "ansi256") {
      return ansi_styles_default[type].ansi256(ansi_styles_default.rgbToAnsi256(...arguments_));
    }
    return ansi_styles_default[type].ansi(ansi_styles_default.rgbToAnsi(...arguments_));
  }
  if (model === "hex") {
    return getModelAnsi("rgb", level, type, ...ansi_styles_default.hexToRgb(...arguments_));
  }
  return ansi_styles_default[type][model](...arguments_);
};
var usedModels = ["rgb", "hex", "ansi256"];
for (const model of usedModels) {
  styles2[model] = {
    get() {
      const { level } = this;
      return function(...arguments_) {
        const styler = createStyler(getModelAnsi(model, levelMapping[level], "color", ...arguments_), ansi_styles_default.color.close, this[STYLER]);
        return createBuilder(this, styler, this[IS_EMPTY]);
      };
    }
  };
  const bgModel = "bg" + model[0].toUpperCase() + model.slice(1);
  styles2[bgModel] = {
    get() {
      const { level } = this;
      return function(...arguments_) {
        const styler = createStyler(getModelAnsi(model, levelMapping[level], "bgColor", ...arguments_), ansi_styles_default.bgColor.close, this[STYLER]);
        return createBuilder(this, styler, this[IS_EMPTY]);
      };
    }
  };
}
var proto = Object.defineProperties(() => {
}, {
  ...styles2,
  level: {
    enumerable: true,
    get() {
      return this[GENERATOR].level;
    },
    set(level) {
      this[GENERATOR].level = level;
    }
  }
});
var createStyler = (open, close, parent) => {
  let openAll;
  let closeAll;
  if (parent === void 0) {
    openAll = open;
    closeAll = close;
  } else {
    openAll = parent.openAll + open;
    closeAll = close + parent.closeAll;
  }
  return {
    open,
    close,
    openAll,
    closeAll,
    parent
  };
};
var createBuilder = (self, _styler, _isEmpty) => {
  const builder = (...arguments_) => applyStyle(builder, arguments_.length === 1 ? "" + arguments_[0] : arguments_.join(" "));
  Object.setPrototypeOf(builder, proto);
  builder[GENERATOR] = self;
  builder[STYLER] = _styler;
  builder[IS_EMPTY] = _isEmpty;
  return builder;
};
var applyStyle = (self, string) => {
  if (self.level <= 0 || !string) {
    return self[IS_EMPTY] ? "" : string;
  }
  let styler = self[STYLER];
  if (styler === void 0) {
    return string;
  }
  const { openAll, closeAll } = styler;
  if (string.includes("\x1B")) {
    while (styler !== void 0) {
      string = stringReplaceAll(string, styler.close, styler.open);
      styler = styler.parent;
    }
  }
  const lfIndex = string.indexOf("\n");
  if (lfIndex !== -1) {
    string = stringEncaseCRLFWithFirstIndex(string, closeAll, openAll, lfIndex);
  }
  return openAll + string + closeAll;
};
Object.defineProperties(createChalk.prototype, styles2);
var chalk = createChalk();
var chalkStderr = createChalk({ level: stderrColor ? stderrColor.level : 0 });
var source_default = chalk;

// src/ffmpeg.ts
var import_node_child_process = require("node:child_process");
var import_node_util = require("node:util");
var import_node_path2 = require("node:path");
var import_promises2 = require("node:fs/promises");

// src/utils.ts
var import_node_crypto = require("node:crypto");
var import_promises = require("node:fs/promises");
var import_node_path = require("node:path");
function slugify(text) {
  return text.toLowerCase().replace(/['']/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60);
}
function zeroPad(n, width = 3) {
  return String(n).padStart(width, "0");
}
function contentHash(...parts) {
  const h = (0, import_node_crypto.createHash)("sha256");
  for (const p of parts) h.update(p);
  return h.digest("hex").slice(0, 16);
}
function formatDuration(seconds) {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor(seconds % 3600 / 60);
  const s = Math.floor(seconds % 60);
  if (h > 0) return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  return `${m}:${String(s).padStart(2, "0")}`;
}
function youtubeTimestamp(seconds) {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor(seconds % 3600 / 60);
  const s = Math.floor(seconds % 60);
  if (h > 0) return `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  return `${m}:${String(s).padStart(2, "0")}`;
}
function srtTimestamp(seconds) {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor(seconds % 3600 / 60);
  const s = Math.floor(seconds % 60);
  const ms = Math.round(seconds % 1 * 1e3);
  return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")},${String(ms).padStart(3, "0")}`;
}
async function ensureDir(dirPath) {
  await (0, import_promises.mkdir)(dirPath, { recursive: true });
}
async function writeOutputFile(filePath, content) {
  await ensureDir((0, import_node_path.dirname)(filePath));
  await (0, import_promises.writeFile)(filePath, content);
}
async function fileExists(filePath) {
  try {
    await (0, import_promises.stat)(filePath);
    return true;
  } catch {
    return false;
  }
}
async function readTextFile(filePath) {
  return (0, import_promises.readFile)(filePath, "utf-8");
}

// src/ffmpeg.ts
var exec = (0, import_node_util.promisify)(import_node_child_process.execFile);
async function checkFfmpeg() {
  const check = async (bin) => {
    try {
      await exec(bin, ["-version"]);
      return true;
    } catch {
      return false;
    }
  };
  const [ffmpeg, ffprobe] = await Promise.all([check("ffmpeg"), check("ffprobe")]);
  return { ffmpeg, ffprobe };
}
async function probeDuration(filePath) {
  try {
    const { stdout } = await exec("ffprobe", [
      "-v",
      "quiet",
      "-print_format",
      "json",
      "-show_format",
      filePath
    ]);
    const data = JSON.parse(stdout);
    const dur = parseFloat(data?.format?.duration);
    return isNaN(dur) ? null : dur;
  } catch {
    return null;
  }
}
async function stitchSegments(segmentPaths, outputPath) {
  const concatDir = (0, import_node_path2.join)(outputPath, "..", "..");
  const concatFile = (0, import_node_path2.join)(concatDir, "tmp", "concat.txt");
  await ensureDir((0, import_node_path2.join)(concatDir, "tmp"));
  const concatContent = segmentPaths.map((p) => `file '${p.replace(/'/g, "'\\''")}'`).join("\n");
  await (0, import_promises2.writeFile)(concatFile, concatContent);
  try {
    await exec("ffmpeg", [
      "-y",
      "-f",
      "concat",
      "-safe",
      "0",
      "-i",
      concatFile,
      "-c",
      "copy",
      outputPath
    ]);
    return true;
  } catch (err) {
    console.error(source_default.yellow(`   \u26A0 Stitch failed, trying re-encode\u2026`));
    try {
      await exec("ffmpeg", [
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        concatFile,
        "-ar",
        "22050",
        "-ac",
        "1",
        "-sample_fmt",
        "s16",
        outputPath
      ]);
      return true;
    } catch {
      return false;
    }
  }
}
async function encodeToMp3(inputPath, outputPath) {
  try {
    await exec("ffmpeg", ["-y", "-i", inputPath, "-codec:a", "libmp3lame", "-q:a", "2", outputPath]);
    return true;
  } catch {
    return false;
  }
}
async function normalizeLoudness(inputPath, outputPath) {
  try {
    const { stdout: analysisJson } = await exec("ffmpeg", [
      "-y",
      "-i",
      inputPath,
      "-af",
      "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
      "-f",
      "null",
      "-"
    ]);
    await exec("ffmpeg", [
      "-y",
      "-i",
      inputPath,
      "-af",
      "loudnorm=I=-16:TP=-1.5:LRA=11",
      outputPath
    ]);
    return true;
  } catch {
    return false;
  }
}
function buildMuxArgs(opts) {
  const args = ["-y", "-i", opts.videoPath, "-i", opts.audioPath];
  switch (opts.syncPolicy) {
    case "shortest":
      args.push("-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-map", "0:v:0", "-map", "1:a:0", "-shortest");
      break;
    case "pad":
      args.push("-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-map", "0:v:0", "-map", "1:a:0", "-af", "apad", "-shortest");
      break;
    case "trim":
      args.push("-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-map", "0:v:0", "-map", "1:a:0", "-shortest");
      break;
  }
  args.push(opts.outputPath);
  return args;
}
async function muxAudioVideo(opts) {
  const ffmpegArgs = buildMuxArgs(opts);
  const command = `ffmpeg ${ffmpegArgs.map((a) => a.includes(" ") ? `"${a}"` : a).join(" ")}`;
  const videoDuration = await probeDuration(opts.videoPath);
  const audioDuration = await probeDuration(opts.audioPath);
  console.log(source_default.cyan("\n\u{1F3AC} Muxing audio into video\u2026"));
  console.log(source_default.gray(`   Video: ${opts.videoPath} (${videoDuration?.toFixed(1) ?? "?"}s)`));
  console.log(source_default.gray(`   Audio: ${opts.audioPath} (${audioDuration?.toFixed(1) ?? "?"}s)`));
  console.log(source_default.gray(`   Sync:  ${opts.syncPolicy}`));
  try {
    await exec("ffmpeg", ffmpegArgs);
    console.log(source_default.green(`   \u2705 Muxed \u2192 ${opts.outputPath}`));
    return {
      success: true,
      outputPath: opts.outputPath,
      videoDuration,
      audioDuration,
      syncPolicy: opts.syncPolicy,
      ffmpegCommand: command
    };
  } catch (err) {
    const errMsg = err instanceof Error ? err.message : String(err);
    console.error(source_default.red(`   \u2717 Mux failed: ${errMsg}`));
    return {
      success: false,
      outputPath: opts.outputPath,
      videoDuration,
      audioDuration,
      syncPolicy: opts.syncPolicy,
      ffmpegCommand: command,
      error: errMsg
    };
  }
}
async function generateMuxScripts(videoPath, audioPath, outputPath, syncPolicy, outDir) {
  const ffmpegDir = (0, import_node_path2.join)(outDir, "ffmpeg");
  await ensureDir(ffmpegDir);
  const args = buildMuxArgs({ videoPath, audioPath, outputPath, syncPolicy });
  const cmdString = `ffmpeg ${args.map((a) => a.includes(" ") ? `"${a}"` : a).join(" ")}`;
  const bash = `#!/usr/bin/env bash
# Replace Audio \u2014 generated by voiceai-creator-voiceover-pipeline
# Sync policy: ${syncPolicy}
#
# Prerequisites: Install ffmpeg (https://ffmpeg.org/download.html)
#   macOS:   brew install ffmpeg
#   Ubuntu:  sudo apt install ffmpeg
#   Windows: choco install ffmpeg  OR  download from https://ffmpeg.org
#
# Usage: bash replace-audio.sh

set -euo pipefail

VIDEO_INPUT="${videoPath}"
AUDIO_INPUT="${audioPath}"
OUTPUT="${outputPath}"

echo "\u{1F3AC} Muxing audio into video\u2026"
echo "   Video: $VIDEO_INPUT"
echo "   Audio: $AUDIO_INPUT"
echo "   Sync:  ${syncPolicy}"
echo ""

${cmdString}

echo ""
echo "\u2705 Done \u2192 $OUTPUT"
`;
  const ps1 = `# Replace Audio \u2014 generated by voiceai-creator-voiceover-pipeline
# Sync policy: ${syncPolicy}
#
# Prerequisites: Install ffmpeg (https://ffmpeg.org/download.html)
#   Windows: choco install ffmpeg  OR  winget install ffmpeg
#
# Usage: .\\replace-audio.ps1

$ErrorActionPreference = "Stop"

$VideoInput = "${videoPath.replace(/\\/g, "\\\\")}"
$AudioInput = "${audioPath.replace(/\\/g, "\\\\")}"
$Output = "${outputPath.replace(/\\/g, "\\\\")}"

Write-Host "\u{1F3AC} Muxing audio into video\u2026"
Write-Host "   Video: $VideoInput"
Write-Host "   Audio: $AudioInput"
Write-Host "   Sync:  ${syncPolicy}"
Write-Host ""

${cmdString}

Write-Host ""
Write-Host "\u2705 Done \u2192 $Output"
`;
  await writeOutputFile((0, import_node_path2.join)(ffmpegDir, "replace-audio.sh"), bash);
  await writeOutputFile((0, import_node_path2.join)(ffmpegDir, "replace-audio.ps1"), ps1);
}

// src/api.ts
var BASE_URL = "https://dev.voice.ai";
var API_VERSION = "v1";
var MODELS = {
  TTS_V1_LATEST: "voiceai-tts-v1-latest",
  MULTILINGUAL_V1_LATEST: "voiceai-tts-multilingual-v1-latest"
};
var POPULAR_VOICES = [
  { id: "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513", name: "Ellie", language: "en", gender: "female", style: "Youthful, vibrant fashion vlogger", description: "Youthful, vibrant \u2014 perfect for vlogs and social content." },
  { id: "f9e6a5eb-a7fd-4525-9e92-75125249c933", name: "Oliver", language: "en", gender: "male", style: "Friendly British, conversational", description: "Friendly British tone \u2014 great for narration and tutorials." },
  { id: "4388040c-8812-42f4-a264-f457a6b2b5b9", name: "Lilith", language: "en", gender: "female", style: "Soft, feminine", description: "Soft, feminine \u2014 ideal for ASMR and calm content." },
  { id: "dbb271df-db25-4225-abb0-5200ba1426bc", name: "Smooth Calm Voice", language: "en", gender: "male", style: "Deep, smooth narrator", description: "Deep, smooth narrator \u2014 documentaries and audiobooks." },
  { id: "72d2a864-b236-402e-a166-a838ccc2c273", name: "Corpse Husband", language: "en", gender: "male", style: "Deep, distinctive YouTuber", description: "Deep, distinctive \u2014 gaming and entertainment." },
  { id: "559d3b72-3e79-4f11-9b62-9ec702a6c057", name: "Skadi", language: "en", gender: "female", style: "Anime, Arknights character", description: "Anime-style character voice." },
  { id: "ed751d4d-e633-4bb0-8f5e-b5c8ddb04402", name: "Zhongli", language: "en", gender: "male", style: "Deep, Genshin Impact character", description: "Deep, authoritative \u2014 gaming and dramatic content." },
  { id: "a931a6af-fb01-42f0-a8c0-bd14bc302bb1", name: "Flora", language: "en", gender: "female", style: "High pitch, cheerful", description: "Cheerful, upbeat \u2014 kids content and bright promos." },
  { id: "bd35e4e6-6283-46b9-86b6-7cfa3dd409b9", name: "Master Chief", language: "en", gender: "male", style: "Deep heroic, Halo character", description: "Heroic, commanding \u2014 gaming and action content." }
];
var VOICE_ALIASES = {
  ellie: "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513",
  oliver: "f9e6a5eb-a7fd-4525-9e92-75125249c933",
  lilith: "4388040c-8812-42f4-a264-f457a6b2b5b9",
  smooth: "dbb271df-db25-4225-abb0-5200ba1426bc",
  corpse: "72d2a864-b236-402e-a166-a838ccc2c273",
  skadi: "559d3b72-3e79-4f11-9b62-9ec702a6c057",
  zhongli: "ed751d4d-e633-4bb0-8f5e-b5c8ddb04402",
  flora: "a931a6af-fb01-42f0-a8c0-bd14bc302bb1",
  chief: "bd35e4e6-6283-46b9-86b6-7cfa3dd409b9"
};
function resolveVoiceId(input) {
  return VOICE_ALIASES[input.toLowerCase()] ?? input;
}
function generateMockWav(durationSeconds, sampleRate = 22050) {
  const numChannels = 1;
  const bitsPerSample = 16;
  const bytesPerSample = bitsPerSample / 8;
  const numSamples = Math.floor(sampleRate * durationSeconds);
  const dataSize = numSamples * numChannels * bytesPerSample;
  const headerSize = 44;
  const buffer = Buffer.alloc(headerSize + dataSize);
  buffer.write("RIFF", 0);
  buffer.writeUInt32LE(36 + dataSize, 4);
  buffer.write("WAVE", 8);
  buffer.write("fmt ", 12);
  buffer.writeUInt32LE(16, 16);
  buffer.writeUInt16LE(1, 20);
  buffer.writeUInt16LE(numChannels, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(sampleRate * numChannels * bytesPerSample, 28);
  buffer.writeUInt16LE(numChannels * bytesPerSample, 32);
  buffer.writeUInt16LE(bitsPerSample, 34);
  buffer.write("data", 36);
  buffer.writeUInt32LE(dataSize, 40);
  const amp = 6e3;
  const TWO_PI = 2 * Math.PI;
  for (let i = 0; i < numSamples; i++) {
    const t = i / sampleRate;
    const progress = i / numSamples;
    let envelope = 1;
    if (t < 0.05) envelope = t / 0.05;
    else if (progress > 0.9) envelope = (1 - progress) / 0.1;
    const vibrato = 1 + 0.15 * Math.sin(TWO_PI * 4 * t);
    const baseFreq = 180 * vibrato;
    let sample = Math.sin(TWO_PI * baseFreq * t);
    sample += 0.3 * Math.sin(TWO_PI * baseFreq * 1.5 * t);
    const cadence = 0.6 + 0.4 * Math.sin(TWO_PI * 2 * t);
    let cue = 0;
    if (t < 0.15) {
      const cueEnv = t < 0.02 ? t / 0.02 : (0.15 - t) / 0.13;
      cue = 0.7 * cueEnv * Math.sin(TWO_PI * 440 * t);
    }
    const value = Math.round(amp * envelope * (cadence * sample + cue));
    const clamped = Math.max(-32768, Math.min(32767, value));
    buffer.writeInt16LE(clamped, headerSize + i * 2);
  }
  return buffer;
}
var voiceCache = {};
var CACHE_TTL_MS = 10 * 60 * 1e3;
var MAX_TEXT_LENGTH = 490;
function getApiKey() {
  return process.env.VOICE_AI_API_KEY ?? process.env.VOICEAI_API_KEY;
}
function splitTextForApi(text, maxLen = MAX_TEXT_LENGTH) {
  if (text.length <= maxLen) return [text];
  const sentences = text.match(/[^.!?]+[.!?]+[\s]*/g);
  if (!sentences) {
    const words = text.split(/\s+/);
    const chunks2 = [];
    let current2 = "";
    for (const word of words) {
      if ((current2 + " " + word).trim().length > maxLen && current2) {
        chunks2.push(current2.trim());
        current2 = "";
      }
      current2 += (current2 ? " " : "") + word;
    }
    if (current2.trim()) chunks2.push(current2.trim());
    return chunks2.length ? chunks2 : [text.slice(0, maxLen)];
  }
  const chunks = [];
  let current = "";
  for (const sentence of sentences) {
    if ((current + sentence).length > maxLen && current) {
      chunks.push(current.trim());
      current = "";
    }
    current += sentence;
  }
  if (current.trim()) chunks.push(current.trim());
  return chunks;
}
function concatWavBuffers(buffers) {
  if (buffers.length === 1) return buffers[0];
  const headerSize = 44;
  const dataParts = buffers.map((b) => b.subarray(headerSize));
  const totalDataSize = dataParts.reduce((s, d) => s + d.length, 0);
  const out = Buffer.alloc(headerSize + totalDataSize);
  buffers[0].copy(out, 0, 0, headerSize);
  out.writeUInt32LE(36 + totalDataSize, 4);
  out.writeUInt32LE(totalDataSize, 40);
  let offset = headerSize;
  for (const part of dataParts) {
    part.copy(out, offset);
    offset += part.length;
  }
  return out;
}
function concatAudioBuffers(buffers) {
  return buffers.length === 1 ? buffers[0] : Buffer.concat(buffers);
}
async function estimateDuration(audioBuffer, text, tmpPath) {
  if (tmpPath) {
    const { writeFile: writeFile3, unlink } = await import("node:fs/promises");
    try {
      await writeFile3(tmpPath, audioBuffer);
      const dur = await probeDuration(tmpPath);
      await unlink(tmpPath).catch(() => {
      });
      if (dur !== null) return dur;
    } catch {
    }
  }
  const words = text.split(/\s+/).filter(Boolean).length;
  return Math.max(0.5, words / 2.5);
}
var VoiceAIClient = class {
  apiKey;
  mock;
  baseUrl;
  constructor(options) {
    this.apiKey = options.apiKey ?? null;
    this.mock = options.mock ?? false;
    this.baseUrl = process.env.VOICEAI_API_BASE ?? BASE_URL;
  }
  endpoint(path) {
    return `${this.baseUrl}/api/${API_VERSION}${path}`;
  }
  /* ---------- Voices ------------------------------------------------ */
  async listVoices(options) {
    if (this.mock) return this.mockListVoices(options);
    if (voiceCache.entry && Date.now() < voiceCache.entry.expiresAt) {
      return this.filterVoices(voiceCache.entry.data, options);
    }
    const params = new URLSearchParams();
    if (options?.limit) params.set("limit", String(options.limit));
    if (options?.offset) params.set("offset", String(options.offset));
    const url = `${this.endpoint("/tts/voices")}?${params.toString()}`;
    const res = await fetch(url, {
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        "User-Agent": "voiceai-creator-voiceover-pipeline/0.1.0"
      }
    });
    if (!res.ok) {
      const body = await res.text().catch(() => "");
      throw new Error(`Voice.ai API error ${res.status}: ${body}`);
    }
    const json = await res.json();
    const voices = (json.voices ?? []).map((v) => ({
      id: String(v.voice_id ?? v.id ?? ""),
      name: String(v.name ?? "Unnamed"),
      language: String(v.language ?? "en"),
      visibility: String(v.visibility ?? ""),
      status: String(v.status ?? "")
    }));
    const data = { voices, total: voices.length };
    voiceCache.entry = { data, expiresAt: Date.now() + CACHE_TTL_MS };
    return this.filterVoices(data, options);
  }
  /* ---------- TTS --------------------------------------------------- */
  async generateSpeech(request, tmpDir) {
    if (this.mock) return this.mockGenerateSpeech(request);
    const audioFormat = request.audio_format ?? "mp3";
    const language = request.language ?? "en";
    const model = request.model ?? (language !== "en" ? MODELS.MULTILINGUAL_V1_LATEST : MODELS.TTS_V1_LATEST);
    const textChunks = splitTextForApi(request.text);
    const audioBuffers = [];
    for (const chunk of textChunks) {
      const buf = await this.callTtsEndpoint(chunk, {
        voice_id: request.voice_id,
        audio_format: audioFormat,
        language,
        model,
        temperature: request.temperature,
        top_p: request.top_p
      });
      audioBuffers.push(buf);
    }
    const audioBuffer = audioFormat === "wav" ? concatWavBuffers(audioBuffers) : concatAudioBuffers(audioBuffers);
    const tmpPath = tmpDir ? `${tmpDir}/_probe_tmp.${audioFormat}` : void 0;
    const duration = await estimateDuration(audioBuffer, request.text, tmpPath);
    return {
      audio_data: audioBuffer,
      duration_seconds: duration,
      sample_rate: 32e3,
      format: audioFormat
    };
  }
  /** Single TTS API call (text must be ≤ 500 chars). */
  async callTtsEndpoint(text, opts) {
    const body = {
      text,
      audio_format: opts.audio_format,
      language: opts.language,
      model: opts.model
    };
    if (opts.voice_id) body.voice_id = opts.voice_id;
    if (opts.temperature !== void 0) body.temperature = opts.temperature;
    if (opts.top_p !== void 0) body.top_p = opts.top_p;
    const res = await fetch(this.endpoint("/tts/speech"), {
      method: "POST",
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        "Content-Type": "application/json",
        "User-Agent": "voiceai-creator-voiceover-pipeline/0.1.0"
      },
      body: JSON.stringify(body)
    });
    if (!res.ok) {
      const errBody = await res.text().catch(() => "");
      if (res.status === 401) throw new Error("Voice.ai: Invalid or missing API key (401).");
      if (res.status === 402) throw new Error("Voice.ai: Insufficient credits (402). Check your dashboard.");
      if (res.status === 429) throw new Error("Voice.ai: Rate limited (429). Wait and retry.");
      throw new Error(`Voice.ai TTS error ${res.status}: ${errBody}`);
    }
    return Buffer.from(await res.arrayBuffer());
  }
  /* ---------- Mock implementations ---------------------------------- */
  mockListVoices(options) {
    return this.filterVoices(
      { voices: POPULAR_VOICES, total: POPULAR_VOICES.length },
      options
    );
  }
  filterVoices(data, options) {
    let voices = [...data.voices];
    if (options?.query) {
      const q = options.query.toLowerCase();
      voices = voices.filter(
        (v) => v.name.toLowerCase().includes(q) || (v.style ?? "").toLowerCase().includes(q) || (v.description ?? "").toLowerCase().includes(q) || (v.gender ?? "").toLowerCase().includes(q)
      );
    }
    const total = voices.length;
    if (options?.limit) voices = voices.slice(0, options.limit);
    return { voices, total };
  }
  mockGenerateSpeech(request) {
    const wordCount = request.text.split(/\s+/).filter(Boolean).length;
    const duration = Math.max(0.5, wordCount / 2.5);
    const sampleRate = 22050;
    const audio = generateMockWav(duration, sampleRate);
    return {
      audio_data: audio,
      duration_seconds: duration,
      sample_rate: sampleRate,
      format: "wav"
    };
  }
};

// src/chunking.ts
var import_promises3 = require("node:fs/promises");
var import_node_path3 = require("node:path");
function parseMarkdownHeadings(content) {
  const lines = content.split("\n");
  const sections = [];
  let currentTitle = "";
  let currentLines = [];
  let h1Title = "";
  for (const line of lines) {
    const h2Match = line.match(/^##\s+(.+)$/);
    const h1Match = line.match(/^#\s+(.+)$/);
    if (h2Match) {
      if (currentTitle || currentLines.some((l) => l.trim())) {
        const fallbackTitle = h1Title || "Preamble";
        sections.push({
          title: currentTitle || fallbackTitle,
          text: currentLines.join("\n").trim()
        });
      }
      currentTitle = h2Match[1].trim();
      currentLines = [];
    } else if (h1Match && !currentTitle && sections.length === 0) {
      h1Title = h1Match[1].trim();
    } else {
      currentLines.push(line);
    }
  }
  if (currentTitle || currentLines.some((l) => l.trim())) {
    const fallbackTitle = h1Title || "Preamble";
    sections.push({
      title: currentTitle || fallbackTitle,
      text: currentLines.join("\n").trim()
    });
  }
  return sections.filter((s) => s.text.length > 0);
}
function autoChunk(content, maxChars) {
  const text = content.trim();
  if (text.length <= maxChars) {
    return [{ title: "Segment 1", text }];
  }
  const sentences = text.match(/[^.!?]+[.!?]+[\s]*/g) ?? [text];
  const chunks = [];
  let current = "";
  let chunkNum = 1;
  for (const sentence of sentences) {
    if (current.length + sentence.length > maxChars && current.length > 0) {
      chunks.push({ title: `Segment ${chunkNum}`, text: current.trim() });
      chunkNum++;
      current = "";
    }
    current += sentence;
  }
  if (current.trim()) {
    chunks.push({ title: `Segment ${chunkNum}`, text: current.trim() });
  }
  return chunks;
}
var TEMPLATE_MAP = {
  youtube: { intro: "youtube_intro.txt", outro: "youtube_outro.txt" },
  podcast: { intro: "podcast_intro.txt" },
  shortform: { intro: "shortform_hook.txt" }
};
async function loadTemplate(templateDir, filename) {
  const filePath = (0, import_node_path3.join)(templateDir, filename);
  if (await fileExists(filePath)) {
    const content = await (0, import_promises3.readFile)(filePath, "utf-8");
    return content.trim();
  }
  return null;
}
async function chunkScript(content, options) {
  let rawSections;
  if (options.mode === "headings") {
    const headingSections = parseMarkdownHeadings(content);
    const hasRealHeadings = headingSections.some(
      (s) => s.title !== "Preamble" && s.title !== "Untitled Section"
    );
    if (hasRealHeadings && headingSections.length > 0) {
      rawSections = headingSections.map((s) => ({ ...s, source: "heading" }));
    } else {
      rawSections = autoChunk(content, options.maxChars).map((s) => ({
        ...s,
        source: "auto"
      }));
    }
  } else {
    rawSections = autoChunk(content, options.maxChars).map((s) => ({
      ...s,
      source: "auto"
    }));
  }
  if (options.template && TEMPLATE_MAP[options.template]) {
    const tmpl = TEMPLATE_MAP[options.template];
    if (tmpl.intro) {
      const introText = await loadTemplate(options.templateDir, tmpl.intro);
      if (introText) {
        rawSections.unshift({ title: "Intro", text: introText, source: "template" });
      }
    }
    if (tmpl.outro) {
      const outroText = await loadTemplate(options.templateDir, tmpl.outro);
      if (outroText) {
        rawSections.push({ title: "Outro", text: outroText, source: "template" });
      }
    }
  }
  const segments = rawSections.map((section, i) => {
    const index = i + 1;
    const slug = slugify(section.title);
    const hash = contentHash(section.text, options.voiceId, options.language ?? "en");
    return {
      index,
      title: section.title,
      slug,
      text: section.text,
      source: section.source,
      hash
    };
  });
  return segments;
}

// src/render.ts
var import_node_path4 = require("node:path");
var import_promises4 = require("node:fs/promises");
function cacheManifestPath(outputDir) {
  return (0, import_node_path4.join)(outputDir, "segments", ".cache.json");
}
async function loadCacheManifest(outputDir) {
  const path = cacheManifestPath(outputDir);
  if (await fileExists(path)) {
    try {
      const raw = await (0, import_promises4.readFile)(path, "utf-8");
      return JSON.parse(raw);
    } catch {
      return {};
    }
  }
  return {};
}
async function saveCacheManifest(outputDir, manifest) {
  await writeOutputFile(cacheManifestPath(outputDir), JSON.stringify(manifest, null, 2));
}
function segmentFileName(segment) {
  return `${zeroPad(segment.index)}-${segment.slug || slugify(segment.title)}.wav`;
}
function segmentCacheKey(segment) {
  return `${zeroPad(segment.index)}-${segment.slug}`;
}
async function renderSegments(segments, client, options) {
  const segDir = (0, import_node_path4.join)(options.outputDir, "segments");
  await ensureDir(segDir);
  const cache = options.force ? {} : await loadCacheManifest(options.outputDir);
  const results = [];
  let cachedCount = 0;
  let newCount = 0;
  for (const segment of segments) {
    const key = segmentCacheKey(segment);
    const fileName = segmentFileName(segment);
    const filePath = (0, import_node_path4.join)(segDir, fileName);
    const currentHash = segment.hash;
    if (!options.force && cache[key]?.hash === currentHash && cache[key]?.file === fileName && await fileExists(filePath)) {
      cachedCount++;
      results.push({
        segment,
        filePath,
        fileName,
        cached: true,
        duration: cache[key].duration
      });
    } else {
      newCount++;
      results.push({
        segment,
        filePath,
        fileName,
        cached: false,
        duration: 0
      });
    }
  }
  const mockLabel = options.mock ? source_default.yellow(" [mock]") : "";
  console.log(
    source_default.cyan(`
\u{1F399}  Rendering ${segments.length} segments\u2026`) + source_default.gray(` (${cachedCount} cached, ${newCount} new)`) + mockLabel
  );
  const updatedCache = { ...cache };
  for (const result of results) {
    if (result.cached) {
      console.log(source_default.gray(`   \u2713 ${result.fileName} (cached)`));
      continue;
    }
    const { segment } = result;
    process.stdout.write(source_default.white(`   \u23F3 ${result.fileName}\u2026`));
    try {
      const ttsResponse = await client.generateSpeech({
        text: segment.text,
        voice_id: options.voiceId,
        audio_format: "wav",
        language: options.language
      });
      await writeOutputFile(result.filePath, ttsResponse.audio_data);
      const probed = await probeDuration(result.filePath);
      result.duration = probed ?? ttsResponse.duration_seconds;
      updatedCache[segmentCacheKey(segment)] = {
        hash: segment.hash,
        file: result.fileName,
        duration: ttsResponse.duration_seconds
      };
      process.stdout.write(
        `\r   ${source_default.green("\u2713")} ${result.fileName} ${source_default.gray(`(${ttsResponse.duration_seconds.toFixed(1)}s)`)}
`
      );
    } catch (err) {
      process.stdout.write(`\r   ${source_default.red("\u2717")} ${result.fileName}
`);
      throw new Error(`Failed to render segment "${segment.title}": ${err}`);
    }
  }
  await saveCacheManifest(options.outputDir, updatedCache);
  const totalDuration = results.reduce((sum, r) => sum + r.duration, 0);
  console.log(
    source_default.green(`
   \u2705 All segments rendered`) + source_default.gray(` \u2014 total duration: ${totalDuration.toFixed(1)}s`)
  );
  return results;
}

// src/outputs.ts
var import_node_path5 = require("node:path");
function buildManifest(title, voiceId, voiceName, template, language, mock, results) {
  const totalDuration = results.reduce((s, r) => s + r.duration, 0);
  return {
    title,
    voice_id: voiceId,
    voice_name: voiceName,
    template,
    language,
    mock,
    segments: results.map((r) => ({
      index: r.segment.index,
      title: r.segment.title,
      source_text: r.segment.text,
      text_hash: r.segment.hash,
      file_path: r.fileName,
      duration_seconds: r.duration
    })),
    created_at: (/* @__PURE__ */ new Date()).toISOString(),
    total_duration_seconds: totalDuration
  };
}
function buildTimeline(results) {
  const hasDurations = results.every((r) => r.duration > 0);
  let cursor = 0;
  const segments = results.map((r) => {
    const entry = {
      index: r.segment.index,
      title: r.segment.title,
      start_seconds: cursor,
      duration_seconds: r.duration,
      end_seconds: cursor + r.duration
    };
    cursor += r.duration;
    return entry;
  });
  return {
    segments,
    total_duration_seconds: cursor,
    has_durations: hasDurations
  };
}
function buildChapters(timeline) {
  if (!timeline.has_durations) return null;
  const lines = timeline.segments.map(
    (s) => `${youtubeTimestamp(s.start_seconds)} ${s.title}`
  );
  return lines.join("\n");
}
function buildCaptionsSrt(timeline, segments) {
  if (!timeline.has_durations) return null;
  const blocks = timeline.segments.map((t, i) => {
    const segText = segments[i]?.text ?? "";
    const captionText = segText.length > 200 ? segText.slice(0, 197) + "..." : segText;
    return `${i + 1}
${srtTimestamp(t.start_seconds)} --> ${srtTimestamp(t.end_seconds)}
${captionText}`;
  });
  return blocks.join("\n\n");
}
function buildDescription(title, chapters) {
  let desc = `${title}
${"=".repeat(title.length)}

`;
  if (chapters) {
    desc += `Chapters:
${chapters}

`;
  }
  desc += `---
Voiceover generated with Voice.ai \u2014 https://voice.ai
`;
  return desc;
}
function buildReviewHtml(title, results, timeline, hasMaster, voiceId, mock) {
  const segmentCards = results.map((r) => {
    const t = timeline.segments.find((s) => s.index === r.segment.index);
    const dur = t ? formatDuration(t.duration_seconds) : "\u2014";
    return `
      <div class="segment-card">
        <div class="segment-header">
          <span class="segment-num">${String(r.segment.index).padStart(2, "0")}</span>
          <h3>${escapeHtml(r.segment.title)}</h3>
          <span class="segment-dur">${dur}</span>
        </div>
        <audio controls preload="metadata" src="segments/${escapeHtml(r.fileName)}"></audio>
        <details>
          <summary>View script text</summary>
          <p class="segment-text">${escapeHtml(r.segment.text)}</p>
        </details>
        <code class="regen-hint">voiceai-vo build --input &lt;script&gt; --voice ${escapeHtml(voiceId)} --force</code>
      </div>`;
  }).join("\n");
  const masterSection = hasMaster ? `
    <section class="master-section">
      <h2>\u{1F3A7} Master Audio</h2>
      <audio controls preload="metadata" src="master.wav" style="width:100%"></audio>
    </section>` : "";
  const totalDur = formatDuration(timeline.total_duration_seconds);
  const mockBadge = mock ? '<span class="badge badge-mock">MOCK MODE</span>' : "";
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${escapeHtml(title)} \u2014 Voiceover Review</title>
  <style>
    :root {
      --bg: #0f0f13;
      --surface: #1a1a24;
      --border: #2a2a3a;
      --text: #e8e8f0;
      --text-dim: #8888a0;
      --accent: #6c5ce7;
      --accent-glow: #7c6cf7;
      --success: #00d2a0;
      --radius: 12px;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 2rem 1rem;
    }
    .container { max-width: 800px; margin: 0 auto; }
    header {
      text-align: center;
      margin-bottom: 2.5rem;
      padding: 2rem 1rem;
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
      border-radius: var(--radius);
      border: 1px solid var(--border);
    }
    header h1 {
      font-size: 1.8rem;
      font-weight: 700;
      margin-bottom: 0.5rem;
      background: linear-gradient(135deg, var(--accent-glow), var(--success));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    header .meta {
      color: var(--text-dim);
      font-size: 0.9rem;
    }
    .badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-left: 0.5rem;
    }
    .badge-mock { background: #ff9f43; color: #000; }
    .master-section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.5rem;
      margin-bottom: 2rem;
    }
    .master-section h2 { margin-bottom: 1rem; font-size: 1.2rem; }
    .segment-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 1.25rem;
      margin-bottom: 1rem;
      transition: border-color 0.2s;
    }
    .segment-card:hover { border-color: var(--accent); }
    .segment-header {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 0.75rem;
    }
    .segment-num {
      background: var(--accent);
      color: #fff;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.8rem;
      font-weight: 700;
      flex-shrink: 0;
    }
    .segment-header h3 { flex: 1; font-size: 1rem; font-weight: 600; }
    .segment-dur { color: var(--text-dim); font-size: 0.85rem; }
    audio {
      width: 100%;
      height: 36px;
      margin-bottom: 0.5rem;
      border-radius: 6px;
    }
    details { margin-top: 0.5rem; }
    details summary {
      cursor: pointer;
      color: var(--text-dim);
      font-size: 0.85rem;
      user-select: none;
    }
    details summary:hover { color: var(--text); }
    .segment-text {
      margin-top: 0.75rem;
      padding: 1rem;
      background: var(--bg);
      border-radius: 8px;
      font-size: 0.9rem;
      line-height: 1.7;
      white-space: pre-wrap;
    }
    .regen-hint {
      display: block;
      margin-top: 0.5rem;
      padding: 0.5rem 0.75rem;
      background: var(--bg);
      border-radius: 6px;
      font-size: 0.75rem;
      color: var(--text-dim);
      overflow-x: auto;
    }
    footer {
      text-align: center;
      margin-top: 3rem;
      padding-top: 1.5rem;
      border-top: 1px solid var(--border);
      color: var(--text-dim);
      font-size: 0.85rem;
    }
    footer a { color: var(--accent-glow); text-decoration: none; }
    footer a:hover { text-decoration: underline; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>${escapeHtml(title)}</h1>
      <p class="meta">
        ${results.length} segments \xB7 ${totalDur} total \xB7 voice: <code>${escapeHtml(voiceId)}</code>
        ${mockBadge}
      </p>
    </header>

    ${masterSection}

    <section>
      <h2 style="margin-bottom: 1rem; font-size: 1.2rem;">\u{1F4DD} Segments</h2>
      ${segmentCards}
    </section>

    <footer>
      <p>Generated by <a href="https://voice.ai">Voice.ai</a> Creator Voiceover Pipeline</p>
    </footer>
  </div>
</body>
</html>`;
}
function escapeHtml(text) {
  return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
async function writeAllOutputs(opts) {
  const {
    outputDir,
    title,
    voiceId,
    voiceName,
    template,
    language,
    mock,
    results,
    segments,
    hasMaster,
    muxResult
  } = opts;
  const manifest = buildManifest(title, voiceId, voiceName, template, language, mock, results);
  await writeOutputFile((0, import_node_path5.join)(outputDir, "manifest.json"), JSON.stringify(manifest, null, 2));
  const timeline = buildTimeline(results);
  await writeOutputFile((0, import_node_path5.join)(outputDir, "timeline.json"), JSON.stringify(timeline, null, 2));
  const chapters = buildChapters(timeline);
  if (chapters) {
    await writeOutputFile((0, import_node_path5.join)(outputDir, "chapters.txt"), chapters);
  }
  const captions = buildCaptionsSrt(timeline, segments);
  if (captions) {
    await writeOutputFile((0, import_node_path5.join)(outputDir, "captions.srt"), captions);
  }
  const description = buildDescription(title, chapters);
  await writeOutputFile((0, import_node_path5.join)(outputDir, "description.txt"), description);
  const reviewHtml = buildReviewHtml(title, results, timeline, hasMaster, voiceId, mock);
  await writeOutputFile((0, import_node_path5.join)(outputDir, "review.html"), reviewHtml);
  if (muxResult) {
    await writeOutputFile((0, import_node_path5.join)(outputDir, "mux_report.json"), JSON.stringify(muxResult, null, 2));
  }
}

// src/commands/build.ts
async function buildCommand(opts) {
  const startTime = Date.now();
  if (!opts.input) {
    console.error(source_default.red("\u2717 --input is required. Pass a .txt or .md script file."));
    process.exit(1);
  }
  const inputPath = (0, import_node_path6.resolve)(opts.input);
  if (!await fileExists(inputPath)) {
    console.error(source_default.red(`\u2717 Script not found: ${inputPath}`));
    process.exit(1);
  }
  const rawVoice = opts.voice;
  if (!rawVoice) {
    console.error(source_default.red("\u2717 --voice is required. Run `voiceai-vo voices` to see options."));
    process.exit(1);
  }
  const voiceId = resolveVoiceId(rawVoice);
  const isMock = opts.mock ?? false;
  const apiKey = getApiKey();
  if (!isMock && !apiKey) {
    console.error(
      source_default.red("\u2717 VOICE_AI_API_KEY not set.\n") + source_default.yellow("  Set it in .env or your environment, or use --mock for testing.\n") + source_default.gray("  Get your key at https://voice.ai/dashboard")
    );
    process.exit(1);
  }
  const ext = (0, import_node_path6.extname)(inputPath).toLowerCase();
  const template = opts.template;
  const mode = opts.mode ?? (ext === ".md" ? "headings" : "auto");
  const maxChars = parseInt(opts.maxChars ?? "1500", 10);
  const language = opts.language ?? "en";
  const force = opts.force ?? false;
  const syncPolicy = opts.sync ?? "shortest";
  const rawTitle = opts.title ?? inputPath.replace(/^.*[\\/]/, "").replace(/\.[^.]+$/, "");
  const titleSlug = slugify(rawTitle);
  const outputDir = opts.out ? (0, import_node_path6.resolve)(opts.out) : (0, import_node_path6.resolve)("out", titleSlug);
  await ensureDir(outputDir);
  const templateDir = (0, import_node_path6.resolve)(process.cwd(), "templates");
  console.log(source_default.bold("\n\u2554\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2557"));
  console.log(source_default.bold("\u2551") + source_default.cyan.bold("   Voice.ai Creator Voiceover Pipeline             ") + source_default.bold("\u2551"));
  console.log(source_default.bold("\u255A\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u255D"));
  if (isMock) console.log(source_default.yellow.bold("   \u26A1 Mock mode \u2014 no API calls will be made\n"));
  console.log(source_default.gray(`   Script:   ${inputPath}`));
  console.log(source_default.gray(`   Voice:    ${voiceId}`));
  console.log(source_default.gray(`   Mode:     ${mode} (max ${maxChars} chars)`));
  if (template) console.log(source_default.gray(`   Template: ${template}`));
  console.log(source_default.gray(`   Output:   ${outputDir}`));
  if (opts.video) console.log(source_default.gray(`   Video:    ${opts.video}`));
  const client = new VoiceAIClient({ apiKey: apiKey ?? void 0, mock: isMock });
  console.log(source_default.cyan("\n\u{1F4C4} Reading script\u2026"));
  const scriptContent = await readTextFile(inputPath);
  const segments = await chunkScript(scriptContent, {
    mode,
    maxChars,
    language,
    template,
    templateDir,
    voiceId
  });
  console.log(source_default.green(`   \u2705 ${segments.length} segments extracted`));
  for (const seg of segments) {
    const tag = seg.source === "template" ? source_default.yellow(" [template]") : "";
    console.log(source_default.gray(`      ${String(seg.index).padStart(2)}. ${seg.title}${tag}`));
  }
  const results = await renderSegments(segments, client, {
    voiceId,
    outputDir,
    force,
    mock: isMock,
    language
  });
  const ffAvail = await checkFfmpeg();
  let hasMaster = false;
  if (ffAvail.ffmpeg) {
    console.log(source_default.cyan("\n\u{1F3B6} Stitching master audio\u2026"));
    const segPaths = results.map((r) => r.filePath);
    const masterWav = (0, import_node_path6.join)(outputDir, "master.wav");
    const stitched = await stitchSegments(segPaths, masterWav);
    if (stitched) {
      hasMaster = true;
      console.log(source_default.green(`   \u2705 master.wav`));
      const masterMp3 = (0, import_node_path6.join)(outputDir, "master.mp3");
      const mp3Ok = await encodeToMp3(masterWav, masterMp3);
      if (mp3Ok) console.log(source_default.green(`   \u2705 master.mp3`));
      const normalizedWav = (0, import_node_path6.join)(outputDir, "master_normalized.wav");
      const normOk = await normalizeLoudness(masterWav, normalizedWav);
      if (normOk) console.log(source_default.green(`   \u2705 master_normalized.wav (loudnorm -16 LUFS)`));
    } else {
      console.log(source_default.yellow("   \u26A0 Stitching failed \u2014 segments are still available individually."));
    }
  } else {
    console.log(
      source_default.yellow("\n\u26A0 ffmpeg not found \u2014 skipping master stitch.") + source_default.gray("\n   Segments are available individually in segments/.") + source_default.gray("\n   Install ffmpeg for stitching: https://ffmpeg.org/download.html")
    );
  }
  let muxResult;
  if (opts.video || opts.mux) {
    const videoPath = opts.video ? (0, import_node_path6.resolve)(opts.video) : void 0;
    if (!videoPath || !await fileExists(videoPath)) {
      console.error(source_default.red(`
\u2717 Video file not found: ${videoPath ?? "(not specified)"}`));
    } else if (!hasMaster) {
      console.log(source_default.yellow("\n\u26A0 No master audio to mux. Skipping video muxing."));
    } else if (ffAvail.ffmpeg) {
      const muxedPath = (0, import_node_path6.join)(outputDir, "muxed.mp4");
      muxResult = await muxAudioVideo({
        videoPath,
        audioPath: (0, import_node_path6.join)(outputDir, "master.wav"),
        outputPath: muxedPath,
        syncPolicy
      });
    } else {
      console.log(source_default.yellow("\n\u26A0 ffmpeg required for muxing. Generating helper scripts\u2026"));
      const masterPath = (0, import_node_path6.join)(outputDir, "master.wav");
      const muxedPath = (0, import_node_path6.join)(outputDir, "muxed.mp4");
      await generateMuxScripts(videoPath, masterPath, muxedPath, syncPolicy, outputDir);
      console.log(source_default.green("   \u2705 Helper scripts generated in ffmpeg/"));
    }
  }
  console.log(source_default.cyan("\n\u{1F4E6} Generating output files\u2026"));
  await writeAllOutputs({
    outputDir,
    title: rawTitle,
    voiceId,
    template,
    language,
    mock: isMock,
    results,
    segments,
    hasMaster,
    muxResult
  });
  console.log(source_default.green("   \u2705 manifest.json"));
  console.log(source_default.green("   \u2705 timeline.json"));
  console.log(source_default.green("   \u2705 review.html"));
  console.log(source_default.green("   \u2705 description.txt"));
  if (results.some((r) => r.duration > 0)) {
    console.log(source_default.green("   \u2705 chapters.txt"));
    console.log(source_default.green("   \u2705 captions.srt"));
  }
  const elapsed = ((Date.now() - startTime) / 1e3).toFixed(1);
  const totalDur = results.reduce((s, r) => s + r.duration, 0).toFixed(1);
  console.log(source_default.bold("\n\u2554\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2557"));
  console.log(source_default.bold("\u2551") + source_default.green.bold("   \u2705 Build complete!                              ") + source_default.bold("\u2551"));
  console.log(source_default.bold("\u255A\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u255D"));
  console.log(source_default.gray(`   Output:    ${outputDir}`));
  console.log(source_default.gray(`   Segments:  ${results.length}`));
  console.log(source_default.gray(`   Duration:  ${totalDur}s`));
  console.log(source_default.gray(`   Time:      ${elapsed}s`));
  if (muxResult?.success) console.log(source_default.gray(`   Video:     ${muxResult.outputPath}`));
  console.log(source_default.gray(`   Review:    ${(0, import_node_path6.join)(outputDir, "review.html")}`));
  console.log("");
}

// src/commands/replace-audio.ts
var import_node_path7 = require("node:path");
async function replaceAudioCommand(opts) {
  if (!opts.video) {
    console.error(source_default.red("\u2717 --video is required. Pass the input video file."));
    process.exit(1);
  }
  if (!opts.audio) {
    console.error(source_default.red("\u2717 --audio is required. Pass the audio file to mux in."));
    process.exit(1);
  }
  const videoPath = (0, import_node_path7.resolve)(opts.video);
  const audioPath = (0, import_node_path7.resolve)(opts.audio);
  if (!await fileExists(videoPath)) {
    console.error(source_default.red(`\u2717 Video not found: ${videoPath}`));
    process.exit(1);
  }
  if (!await fileExists(audioPath)) {
    console.error(source_default.red(`\u2717 Audio not found: ${audioPath}`));
    process.exit(1);
  }
  const syncPolicy = opts.sync ?? "shortest";
  if (!["shortest", "pad", "trim"].includes(syncPolicy)) {
    console.error(
      source_default.red(`\u2717 Invalid sync policy: "${syncPolicy}". Use: shortest, pad, or trim.`)
    );
    process.exit(1);
  }
  const outputPath = opts.out ? (0, import_node_path7.resolve)(opts.out) : (0, import_node_path7.resolve)((0, import_node_path7.dirname)(audioPath), "muxed.mp4");
  await ensureDir((0, import_node_path7.dirname)(outputPath));
  console.log(source_default.bold("\n\u2554\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2557"));
  console.log(source_default.bold("\u2551") + source_default.cyan.bold("   Voice.ai \u2014 Replace Audio                        ") + source_default.bold("\u2551"));
  console.log(source_default.bold("\u255A\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u255D"));
  const ffAvail = await checkFfmpeg();
  if (ffAvail.ffmpeg) {
    const result = await muxAudioVideo({
      videoPath,
      audioPath,
      outputPath,
      syncPolicy
    });
    const reportPath = outputPath.replace(/\.[^.]+$/, "") + "_mux_report.json";
    await writeOutputFile(reportPath, JSON.stringify(result, null, 2));
    console.log(source_default.gray(`   Report:  ${reportPath}`));
    if (result.success) {
      console.log(
        source_default.bold("\n\u2705 Done!") + source_default.gray(` \u2192 ${result.outputPath}`)
      );
    } else {
      console.error(source_default.red("\n\u2717 Mux failed. Check the report for details."));
      process.exit(1);
    }
  } else {
    console.log(
      source_default.yellow("\n\u26A0 ffmpeg not found \u2014 cannot mux directly.") + source_default.gray("\n   Generating helper scripts instead\u2026")
    );
    const scriptDir = (0, import_node_path7.dirname)(outputPath);
    await generateMuxScripts(videoPath, audioPath, outputPath, syncPolicy, scriptDir);
    console.log(source_default.green("\n   \u2705 Helper scripts generated:"));
    console.log(source_default.gray(`      ${(0, import_node_path7.join)(scriptDir, "ffmpeg", "replace-audio.sh")}`));
    console.log(source_default.gray(`      ${(0, import_node_path7.join)(scriptDir, "ffmpeg", "replace-audio.ps1")}`));
    console.log(
      source_default.gray(
        "\n   Install ffmpeg, then run the script for your platform."
      )
    );
  }
  console.log("");
}

// src/commands/voices.ts
async function voicesCommand(opts) {
  const isMock = opts.mock ?? false;
  const apiKey = getApiKey();
  if (!isMock && !apiKey) {
    console.error(
      source_default.red("\u2717 VOICE_AI_API_KEY not set.\n") + source_default.yellow("  Set it in .env or your environment, or use --mock for testing.\n") + source_default.gray("  Get your key at https://voice.ai/dashboard")
    );
    process.exit(1);
  }
  const client = new VoiceAIClient({ apiKey, mock: isMock });
  const limit = opts.limit ? parseInt(opts.limit, 10) : 20;
  const query = opts.query;
  console.log(source_default.bold("\n\u2554\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2557"));
  console.log(source_default.bold("\u2551") + source_default.cyan.bold("   Voice.ai \u2014 Available Voices                     ") + source_default.bold("\u2551"));
  console.log(source_default.bold("\u255A\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u2550\u255D"));
  if (isMock) console.log(source_default.yellow("   \u26A1 Mock mode\n"));
  try {
    const { voices, total } = await client.listVoices({ limit, query });
    if (voices.length === 0) {
      console.log(source_default.yellow("   No voices found."));
      if (query) console.log(source_default.gray(`   Try a different search: --query "narrator"`));
      console.log("");
      return;
    }
    const idW = Math.max(4, ...voices.map((v) => v.id.length));
    const nameW = Math.max(4, ...voices.map((v) => v.name.length));
    console.log(
      source_default.gray(
        `   ${"ID".padEnd(idW)}  ${"NAME".padEnd(nameW)}  LANG  DESCRIPTION`
      )
    );
    console.log(source_default.gray(`   ${"\u2500".repeat(idW)}  ${"\u2500".repeat(nameW)}  \u2500\u2500\u2500\u2500  \u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500`));
    for (const v of voices) {
      const id = source_default.cyan(v.id.padEnd(idW));
      const name = source_default.white.bold(v.name.padEnd(nameW));
      const lang = source_default.gray((v.language ?? "").padEnd(4));
      const desc = source_default.gray(v.description ?? v.style ?? "");
      console.log(`   ${id}  ${name}  ${lang}  ${desc}`);
    }
    console.log(source_default.gray(`
   Showing ${voices.length} of ${total} voices.`));
    if (query) console.log(source_default.gray(`   Filter: "${query}"`));
    console.log(
      source_default.gray("\n   \u{1F4A1} Use a voice ID with: voiceai-vo build --voice <ID> --input <script>")
    );
  } catch (err) {
    console.error(source_default.red(`
\u2717 Failed to fetch voices: ${err}`));
    console.error(source_default.yellow("   Try --mock to see available mock voices."));
    process.exit(1);
  }
  console.log("");
}

// src/cli.ts
(0, import_dotenv.config)();
var program2 = new Command();
program2.name("voiceai-vo").description("Voice.ai Creator Voiceover Pipeline \u2014 script \u2192 segments \u2192 master \u2192 video").version("0.1.0");
program2.command("build").description("Build a voiceover from a script file").requiredOption("-i, --input <path>", "Path to script file (.txt or .md)").requiredOption("-v, --voice <id>", "Voice ID (run `voices` to discover)").option("-t, --title <title>", "Project title (defaults to filename)").option("--template <name>", "Template: youtube, podcast, or shortform").option("--mode <mode>", "Chunk mode: headings or auto (default: headings for .md)").option("--max-chars <n>", "Max characters per auto-chunk (default: 1500)").option("--language <code>", "Language code (default: en)").option("--video <path>", "Input video file for muxing").option("--mux", "Enable video muxing (requires --video)").option("--sync <policy>", "Sync policy: shortest, pad, trim (default: shortest)").option("--force", "Force re-render all segments (ignore cache)").option("--mock", "Run in mock mode (no real API calls)").option("-o, --out <dir>", "Custom output directory").action(buildCommand);
program2.command("replace-audio").description("Replace the audio track of a video with a voiceover").requiredOption("--video <path>", "Input video file").requiredOption("--audio <path>", "Audio file to mux in (e.g. master.wav)").option("--out <path>", "Output video path (default: muxed.mp4 next to audio)").option("--sync <policy>", "Sync policy: shortest, pad, trim (default: shortest)").action(replaceAudioCommand);
program2.command("voices").description("List available Voice.ai voices").option("-l, --limit <n>", "Max voices to show (default: 20)").option("-q, --query <term>", "Search voices by name or description").option("--mock", "Use mock voice catalog").action(voicesCommand);
program2.parse();
```

