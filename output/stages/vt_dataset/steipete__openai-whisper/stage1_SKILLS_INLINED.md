---
name: openai-whisper
description: Local speech-to-text with the Whisper CLI (no API key).
homepage: https://openai.com/research/whisper
metadata: {"clawdbot":{"emoji":"🎙️","requires":{"bins":["whisper"]},"install":[{"id":"brew","kind":"brew","formula":"openai-whisper","bins":["whisper"],"label":"Install OpenAI Whisper (brew)"}]}}
---

# Whisper (CLI)

Use `whisper` to transcribe audio locally.

Quick start
- `whisper /path/audio.mp3 --model medium --output_format txt --output_dir .`
- `whisper /path/audio.m4a --task translate --output_format srt`

Notes
- Models download to `~/.cache/whisper` on first run.
- `--model` defaults to `turbo` on this install.
- Use smaller models for speed, larger for accuracy.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "steipete",
  "slug": "openai-whisper",
  "displayName": "Openai Whisper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1767545365755,
    "commit": "https://github.com/clawdbot/skills/commit/57cf688222b5453fa855631ce2d7f4adce615bc3"
  },
  "history": []
}
```

