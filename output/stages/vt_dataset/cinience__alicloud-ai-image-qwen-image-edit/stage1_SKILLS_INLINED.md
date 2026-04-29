---
name: alicloud-ai-image-qwen-image-edit
description: Edit images with Alibaba Cloud Model Studio Qwen Image Edit Max (qwen-image-edit-max). Use when modifying existing images (inpaint, replace, style transfer, local edits), preserving subject consistency, or documenting image edit request/response mappings.
---

Category: provider

# Model Studio Qwen Image Edit

Use Qwen Image Edit models for instruction-based image editing instead of text-to-image generation.

## Critical model names

Use one of these exact model strings:
- `qwen-image-edit-max`
- `qwen-image-edit-max-2026-01-16`

## Prerequisites

- Install SDK in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```
- Set `DASHSCOPE_API_KEY` in your environment, or add `dashscope_api_key` to `~/.alibabacloud/credentials`.

## Normalized interface (image.edit)

### Request
- `prompt` (string, required)
- `image` (string | bytes, required) source image URL/path/bytes
- `mask` (string | bytes, optional) inpaint region mask
- `size` (string, optional) e.g. `1024*1024`
- `seed` (int, optional)

### Response
- `image_url` (string)
- `seed` (int)
- `request_id` (string)

## Operational guidance

- Keep prompts task-oriented: describe what to change and what to preserve.
- Use masks for deterministic local edits.
- Save output assets to object storage and persist only URLs.
- For subject consistency, provide explicit constraints in prompt.

## Local helper script

Prepare a normalized request JSON and validate response schema:

```bash
.venv/bin/python skills/ai/image/alicloud-ai-image-qwen-image-edit/scripts/prepare_edit_request.py \
  --prompt "Replace the sky with sunset, keep buildings unchanged" \
  --image "https://example.com/input.png"
```

## Output location

- Default output: `output/ai-image-qwen-image-edit/images/`
- Override base dir with `OUTPUT_DIR`.

## References

- `references/sources.md`

## [Additional Markdown]

### references/sources.md

- https://help.aliyun.com/zh/model-studio/qwen-image-edit-guide
- https://help.aliyun.com/zh/model-studio/newly-released-models


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-image-qwen-image-edit",
  "displayName": "Alicloud Ai Image Qwen Image Edit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770973130306,
    "commit": "https://github.com/openclaw/skills/commit/c73eaff16b4eaa53c29b3da175022af1b6744994"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Image Qwen Image Edit"
  short_description: "Qwen Image Edit (Max) workflows"
  default_prompt: "Use $alicloud-ai-image-qwen-image-edit to complete this ai/image editing task on Alibaba Cloud."
```

### scripts/prepare_edit_request.py

```python
#!/usr/bin/env python3
"""Prepare and validate normalized request/response for Qwen Image Edit."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare image.edit request and validate response shape")
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--image", required=True)
    parser.add_argument("--mask")
    parser.add_argument("--size", default="1024*1024")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--output", default="output/ai-image-qwen-image-edit/request.json")
    parser.add_argument("--validate-response", help="Path to JSON response file")
    args = parser.parse_args()

    req = {
        "prompt": args.prompt,
        "image": args.image,
        "size": args.size,
    }
    if args.mask:
        req["mask"] = args.mask
    if args.seed is not None:
        req["seed"] = args.seed

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(req, ensure_ascii=False, indent=2), encoding="utf-8")

    result = {"ok": True, "request_path": str(out)}

    if args.validate_response:
        resp = _load_json(args.validate_response)
        missing = [k for k in ["image_url"] if k not in resp]
        if missing:
            result = {"ok": False, "error": f"missing keys: {missing}"}
            print(json.dumps(result, ensure_ascii=False))
            sys.exit(1)
        result["response_valid"] = True

    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
```

