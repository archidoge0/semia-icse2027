---
name: volcengine-ai-audio-tts
description: Text-to-speech generation on Volcengine audio services. Use when users need narration, multi-language speech output, voice selection, or TTS troubleshooting.
---

# volcengine-ai-audio-tts

Synthesize speech from text with voice, language, and format controls.

## Execution Checklist

1. Confirm input text, language, and target voice.
2. Set output format and sample rate.
3. Execute TTS request and poll if async.
4. Return audio URL/path and reproducible parameters.

## Output Rules

- Prefer stable audio formats (`mp3` or `wav`).
- Keep text chunks short for long passages.
- Surface duration and file size when possible.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

# Sources

- Volcengine speech synthesis API documentation
- Volcengine audio output format and parameter references


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "volcengine-ai-audio-tts",
  "displayName": "Volcengine Ai Audio Tts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770769440390,
    "commit": "https://github.com/openclaw/skills/commit/be34ef5f41f4619afc4c2c7a08e4774a3bfdebd4"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Volcengine Audio TTS"
  short_description: "Synthesize speech from text on Volcengine"
  default_prompt: "Use $volcengine-ai-audio-tts to convert this text into speech output."
```

