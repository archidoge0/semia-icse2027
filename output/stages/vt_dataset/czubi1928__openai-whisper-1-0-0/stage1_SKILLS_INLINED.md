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
  "owner": "czubi1928",
  "slug": "openai-whisper-1-0-0",
  "displayName": "Openai Whisper 1.0.0",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771492655238,
    "commit": "https://github.com/openclaw/skills/commit/8236d524764ad3e56c250cc592b64bd4933cf602"
  },
  "history": []
}
```

