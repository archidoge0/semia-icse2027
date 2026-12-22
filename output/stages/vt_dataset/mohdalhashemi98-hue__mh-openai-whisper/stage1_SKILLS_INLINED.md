---
name: openai-whisper
description: Local speech-to-text with the Whisper CLI (no API key).
homepage: https://openai.com/research/whisper
metadata:
  {
    "openclaw":
      {
        "emoji": "🎙️",
        "requires": { "bins": ["whisper"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "openai-whisper",
              "bins": ["whisper"],
              "label": "Install OpenAI Whisper (brew)",
            },
          ],
      },
  }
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
  "owner": "mohdalhashemi98-hue",
  "slug": "mh-openai-whisper",
  "displayName": "MH openai-whisper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771990992516,
    "commit": "https://github.com/openclaw/skills/commit/fbe2bce292b3698dcc74ce0b93897333c99b3469"
  },
  "history": []
}
```

