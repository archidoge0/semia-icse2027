---
name: alicloud-ai-audio-tts-voice-design
description: Voice design workflows with Alibaba Cloud Model Studio Qwen TTS VD models. Use when creating custom synthetic voices from text descriptions and using them for speech synthesis.
---

Category: provider

# Model Studio Qwen TTS Voice Design

Use voice design models to create controllable synthetic voices from natural language descriptions.

## Critical model names

Use one of these exact model strings:
- `qwen3-tts-vd-2026-01-26`
- `qwen3-tts-vd-realtime-2025-12-16`

## Prerequisites

- Install SDK in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```
- Set `DASHSCOPE_API_KEY` in your environment, or add `dashscope_api_key` to `~/.alibabacloud/credentials`.

## Normalized interface (tts.voice_design)

### Request
- `voice_prompt` (string, required) target voice description
- `text` (string, required)
- `stream` (bool, optional)

### Response
- `audio_url` (string) or streaming PCM chunks
- `voice_id` (string)
- `request_id` (string)

## Operational guidance

- Write voice prompts with tone, pace, emotion, and timbre constraints.
- Build a reusable voice prompt library for product consistency.
- Validate generated voice in short utterances before long scripts.

## Local helper script

Prepare a normalized request JSON and validate response schema:

```bash
.venv/bin/python skills/ai/audio/alicloud-ai-audio-tts-voice-design/scripts/prepare_voice_design_request.py \
  --voice-prompt "A warm female host voice, clear articulation, medium pace" \
  --text "这是音色设计演示"
```

## Output location

- Default output: `output/ai-audio-tts-voice-design/audio/`
- Override base dir with `OUTPUT_DIR`.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

- https://help.aliyun.com/zh/model-studio/qwen-tts-voice-design
- https://help.aliyun.com/zh/model-studio/newly-released-models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-audio-tts-voice-design",
  "displayName": "Alicloud Ai Audio Tts Voice Design",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770973114382,
    "commit": "https://github.com/openclaw/skills/commit/507dfd41d42975316d79ecce64b1c0fa410e1146"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Audio TTS Voice Design"
  short_description: "Qwen voice design workflows"
  default_prompt: "Use $alicloud-ai-audio-tts-voice-design to complete this ai/audio voice design task on Alibaba Cloud."
```

### scripts/prepare_voice_design_request.py

```python
#!/usr/bin/env python3
"""Prepare and validate normalized request/response for Qwen TTS voice design."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare tts.voice_design request and validate response shape")
    parser.add_argument("--voice-prompt", required=True)
    parser.add_argument("--text", required=True)
    parser.add_argument("--stream", action="store_true")
    parser.add_argument("--output", default="output/ai-audio-tts-voice-design/request.json")
    parser.add_argument("--validate-response", help="Path to JSON response file")
    args = parser.parse_args()

    req = {
        "voice_prompt": args.voice_prompt,
        "text": args.text,
        "stream": bool(args.stream),
    }

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(req, ensure_ascii=False, indent=2), encoding="utf-8")

    result = {"ok": True, "request_path": str(out)}

    if args.validate_response:
        resp = _load_json(args.validate_response)
        if "audio_url" not in resp and "audio_base64_pcm" not in resp:
            print(json.dumps({"ok": False, "error": "missing audio_url/audio_base64_pcm"}, ensure_ascii=False))
            sys.exit(1)
        result["response_valid"] = True

    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

