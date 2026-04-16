---
name: youtube-voice-summarizer
version: 1.0.0
description: Transform YouTube videos into podcast-style voice summaries using ElevenLabs TTS
author: Francisco Cordoba
homepage: https://github.com/Franciscomoney/elevenlabs-moltbot
license: MIT
user-invocable: true
metadata: {"openclaw":{"emoji":"🎙️","autoTrigger":{"patterns":["youtube.com/watch","youtu.be/","youtube.com/shorts"]}}}
---

# YouTube Voice Summarizer

Transform any YouTube video into a professional voice summary delivered in under 60 seconds.

## What It Does

When a user sends a YouTube URL, this skill:
1. Extracts the video transcript via Supadata
2. Generates a concise AI summary via OpenRouter/Cerebras
3. Converts the summary to natural speech via ElevenLabs
4. Returns an audio file the user can listen to

## Requirements

This skill requires a running backend server. Deploy the summarizer service:

```bash
git clone https://github.com/Franciscomoney/elevenlabs-moltbot.git
cd elevenlabs-moltbot
npm install
cp .env.example .env
# Add your API keys to .env
npm start
```

### Required API Keys

| Service | Purpose | Get Key |
|---------|---------|---------|
| ElevenLabs | Text-to-speech | https://elevenlabs.io |
| Supadata | YouTube transcripts | https://supadata.ai |
| OpenRouter | AI summarization | https://openrouter.ai |

## How to Use

When user sends a YouTube URL:

### Step 1: Start the voice summary job

```bash
curl -s -X POST http://127.0.0.1:3050/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"url":"YOUTUBE_URL","length":"short","voice":"podcast"}'
```

Returns: `{"jobId": "job_xxx", "status": "processing"}`

### Step 2: Poll for completion (wait 3-5 seconds between checks)

```bash
curl -s http://127.0.0.1:3050/api/status/JOB_ID
```

Keep polling until status is "completed".

### Step 3: Return the audio to user

When complete, the response includes:
- `result.audioUrl` - The MP3 audio URL (send this to the user!)
- `result.teaser` - Short hook text about the content
- `result.summary` - Full text summary
- `result.keyPoints` - Array of key takeaways

Send the user:
1. The teaser text as a message
2. The audio URL so they can listen

## Voice Options

| Voice | Style |
|-------|-------|
| `podcast` | Deep male narrator (default) |
| `news` | British authoritative |
| `casual` | Friendly conversational |
| `female_warm` | Warm female voice |

## Summary Lengths

| Length | Duration | Best For |
|--------|----------|----------|
| `short` | 1-2 min | Quick overview |
| `medium` | 3-5 min | Balanced detail |
| `detailed` | 5-10 min | Comprehensive |

## Example Flow

User: "Summarize this: https://www.youtube.com/watch?v=dQw4w9WgXcQ"

1. Start job:
```bash
curl -s -X POST http://127.0.0.1:3050/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ","length":"short","voice":"podcast"}'
```

2. Poll status with the returned jobId
3. When complete, send the audioUrl to the user

## Text-Only Summary (No Audio)

For faster, cheaper text-only summaries:

```bash
curl -s -X POST http://127.0.0.1:3050/api/quick-summary \
  -H "Content-Type: application/json" \
  -d '{"url":"YOUTUBE_URL","length":"short"}'
```

## Troubleshooting

**"Video may not have captions"**
- The video needs subtitles enabled on YouTube
- Auto-generated captions may take time on new videos

**Audio URL not working**
- Ensure BASE_URL in .env is publicly accessible
- Check firewall allows traffic on port 3050

## Cost Per Summary

| Service | Cost |
|---------|------|
| Supadata | ~$0.001 |
| OpenRouter | ~$0.005-0.02 |
| ElevenLabs | ~$0.05-0.15 |
| **Total** | **~$0.06-0.17** |

## [Additional Markdown]

### README.md

# YouTube Voice Summarizer

Transform any YouTube video into a podcast-style voice summary in under 60 seconds.

## Features

- **Fast** - Full voice summary in ~60 seconds
- **Natural Voice** - ElevenLabs multilingual v2
- **Any Video Length** - Works with 10 minutes or 10 hours
- **Multiple Voices** - 4 voice styles to choose from
- **Customizable Length** - Short, medium, or detailed summaries

## Quick Start

1. Deploy the backend server from [GitHub](https://github.com/Franciscomoney/elevenlabs-moltbot)
2. Configure your API keys (ElevenLabs, Supadata, OpenRouter)
3. Add this skill to your OpenClaw bot
4. Send YouTube links and receive voice summaries!

## How It Works

```
YouTube URL → Supadata (transcript) → AI (summary) → ElevenLabs (voice) → You
```

## API Keys Required

| Service | Purpose | Link |
|---------|---------|------|
| ElevenLabs | Text-to-speech | https://elevenlabs.io |
| Supadata | YouTube transcripts | https://supadata.ai |
| OpenRouter | AI summarization | https://openrouter.ai |

## License

MIT - Francisco Cordoba


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "franciscoandsam",
  "slug": "youtube-voice-summarizer-elevenlabs",
  "displayName": "Youtube Podcast summarizer via Elevenlabs",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769966158524,
    "commit": "https://github.com/clawdbot/skills/commit/efbb6f5a6b2386c503bd9343faf5c8818b3fb0d2"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "youtube-voice-summarizer",
  "version": "1.0.0",
  "description": "Transform YouTube videos into podcast-style voice summaries using ElevenLabs TTS",
  "author": "Francisco Cordoba",
  "repository": "https://github.com/Franciscomoney/elevenlabs-moltbot",
  "license": "MIT",
  "homepage": "https://github.com/Franciscomoney/elevenlabs-moltbot",
  "keywords": ["youtube", "podcast", "summarizer", "elevenlabs", "tts", "voice", "audio"],
  "triggers": {
    "patterns": ["youtube.com/watch", "youtu.be/", "youtube.com/shorts"]
  },
  "tools": [
    {
      "name": "summarize_video",
      "description": "Create a voice audio summary of a YouTube video",
      "endpoint": "POST /api/summarize",
      "input_schema": {
        "type": "object",
        "properties": {
          "url": {
            "type": "string",
            "description": "YouTube video URL to summarize"
          },
          "length": {
            "type": "string",
            "enum": ["short", "medium", "detailed"],
            "default": "short",
            "description": "Summary length: short (1-2 min), medium (3-5 min), detailed (5-10 min)"
          },
          "voice": {
            "type": "string",
            "enum": ["podcast", "news", "casual", "female_warm"],
            "default": "podcast",
            "description": "Voice style for the audio summary"
          }
        },
        "required": ["url"]
      }
    },
    {
      "name": "quick_summary",
      "description": "Get a text-only summary of a YouTube video (no audio, faster)",
      "endpoint": "POST /api/quick-summary",
      "input_schema": {
        "type": "object",
        "properties": {
          "url": {
            "type": "string",
            "description": "YouTube video URL to summarize"
          },
          "length": {
            "type": "string",
            "enum": ["short", "medium", "detailed"],
            "default": "short"
          }
        },
        "required": ["url"]
      }
    },
    {
      "name": "check_status",
      "description": "Check the status of a voice summary job",
      "endpoint": "GET /api/status/:jobId"
    }
  ],
  "required_env": [
    "ELEVENLABS_API_KEY",
    "SUPADATA_API_KEY",
    "OPENROUTER_API_KEY"
  ],
  "optional_env": [
    "BASE_URL",
    "PORT"
  ],
  "default_port": 3050
}
```

