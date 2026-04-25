---
name: alicloud-ai-audio-tts-voice-clone
description: Voice cloning workflows with Alibaba Cloud Model Studio Qwen TTS VC models. Use when creating cloned voices from sample audio and synthesizing text with cloned timbre.
---

Category: provider

# Model Studio Qwen TTS Voice Clone

Use voice cloning models to replicate timbre from enrollment audio samples.

## Critical model names

Use one of these exact model strings:
- `qwen3-tts-vc-2026-01-22`
- `qwen3-tts-vc-realtime-2026-01-15`

## Prerequisites

- Install SDK in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```
- Set `DASHSCOPE_API_KEY` in your environment, or add `dashscope_api_key` to `~/.alibabacloud/credentials`.

## Normalized interface (tts.voice_clone)

### Request
- `text` (string, required)
- `voice_sample` (string | bytes, required) enrollment sample
- `voice_name` (string, optional)
- `stream` (bool, optional)

### Response
- `audio_url` (string) or streaming PCM chunks
- `voice_id` (string)
- `request_id` (string)

## Operational guidance

- Use clean speech samples with low background noise.
- Respect consent and policy requirements for cloned voices.
- Persist generated `voice_id` and reuse for future synthesis requests.

## Local helper script

Prepare a normalized request JSON and validate response schema:

```bash
.venv/bin/python skills/ai/audio/alicloud-ai-audio-tts-voice-clone/scripts/prepare_voice_clone_request.py \
  --text "欢迎来到语音复刻演示" \
  --voice-sample "https://example.com/voice-sample.wav"
```

## Output location

- Default output: `output/ai-audio-tts-voice-clone/audio/`
- Override base dir with `OUTPUT_DIR`.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

- https://help.aliyun.com/zh/model-studio/qwen-tts-voice-cloning
- https://help.aliyun.com/zh/model-studio/newly-released-models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-audio-tts-voice-clone",
  "displayName": "Alicloud Ai Audio Tts Voice Clone",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770973109098,
    "commit": "https://github.com/openclaw/skills/commit/4beceef3f37fc3ee0dc38e373510c85032956b65"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Audio TTS Voice Clone"
  short_description: "Qwen voice cloning workflows"
  default_prompt: "Use $alicloud-ai-audio-tts-voice-clone to complete this ai/audio voice cloning task on Alibaba Cloud."
```

### scripts/prepare_voice_clone_request.py

```python
#!/usr/bin/env python3
"""Prepare and validate normalized request/response for Qwen TTS voice clone."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare tts.voice_clone request and validate response shape")
    parser.add_argument("--text", required=True)
    parser.add_argument("--voice-sample", required=True)
    parser.add_argument("--voice-name")
    parser.add_argument("--stream", action="store_true")
    parser.add_argument("--output", default="output/ai-audio-tts-voice-clone/request.json")
    parser.add_argument("--validate-response", help="Path to JSON response file")
    args = parser.parse_args()

    req = {
        "text": args.text,
        "voice_sample": args.voice_sample,
        "stream": bool(args.stream),
    }
    if args.voice_name:
        req["voice_name"] = args.voice_name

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

