---
name: alicloud-ai-video-wan-r2v
description: Generate reference-based videos with Alibaba Cloud Model Studio Wan R2V (wan2.6-r2v-flash). Use when creating multi-shot videos from reference video/image material, preserving character style, or documenting reference-to-video request/response flows.
---

Category: provider

# Model Studio Wan R2V

Use Wan R2V for reference-to-video generation. This is different from i2v (single image to video).

## Critical model name

Use ONLY this exact model string:
- `wan2.6-r2v-flash`

## Prerequisites

- Install SDK in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```
- Set `DASHSCOPE_API_KEY` in your environment, or add `dashscope_api_key` to `~/.alibabacloud/credentials`.

## Normalized interface (video.generate_reference)

### Request
- `prompt` (string, required)
- `reference_video` (string | bytes, required)
- `reference_image` (string | bytes, optional)
- `duration` (number, optional)
- `fps` (number, optional)
- `size` (string, optional)
- `seed` (int, optional)

### Response
- `video_url` (string)
- `task_id` (string, when async)
- `request_id` (string)

## Async handling

- Prefer async submission for production traffic.
- Poll task result with 15-20s intervals.
- Stop polling when `SUCCEEDED` or terminal failure status is returned.

## Local helper script

Prepare a normalized request JSON and validate response schema:

```bash
.venv/bin/python skills/ai/video/alicloud-ai-video-wan-r2v/scripts/prepare_r2v_request.py \
  --prompt "Generate a short montage with consistent character style" \
  --reference-video "https://example.com/reference.mp4"
```

## Output location

- Default output: `output/ai-video-wan-r2v/videos/`
- Override base dir with `OUTPUT_DIR`.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

- https://help.aliyun.com/zh/model-studio/wan-video-to-video-api-reference
- https://help.aliyun.com/zh/model-studio/newly-released-models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-video-wan-r2v",
  "displayName": "Alicloud Ai Video Wan R2v",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770973195512,
    "commit": "https://github.com/openclaw/skills/commit/38fed39df3c112740aca7c6926a2e8592294b1ef"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Video Wan R2V"
  short_description: "Wan reference-to-video workflows"
  default_prompt: "Use $alicloud-ai-video-wan-r2v to complete this ai/video reference-based generation task on Alibaba Cloud."
```

### scripts/prepare_r2v_request.py

```python
#!/usr/bin/env python3
"""Prepare and validate normalized request/response for Wan R2V."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare video.generate_reference request and validate response shape")
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--reference-video", required=True)
    parser.add_argument("--reference-image")
    parser.add_argument("--duration", type=float)
    parser.add_argument("--fps", type=float)
    parser.add_argument("--size")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--output", default="output/ai-video-wan-r2v/request.json")
    parser.add_argument("--validate-response", help="Path to JSON response file")
    args = parser.parse_args()

    req = {
        "prompt": args.prompt,
        "reference_video": args.reference_video,
    }
    if args.reference_image:
        req["reference_image"] = args.reference_image
    if args.duration is not None:
        req["duration"] = args.duration
    if args.fps is not None:
        req["fps"] = args.fps
    if args.size:
        req["size"] = args.size
    if args.seed is not None:
        req["seed"] = args.seed

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(req, ensure_ascii=False, indent=2), encoding="utf-8")

    result = {"ok": True, "request_path": str(out)}

    if args.validate_response:
        resp = _load_json(args.validate_response)
        if "video_url" not in resp and "task_id" not in resp:
            print(json.dumps({"ok": False, "error": "missing video_url and task_id"}, ensure_ascii=False))
            sys.exit(1)
        result["response_valid"] = True

    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

