---
name: alicloud-ai-video-wan-video
description: Generate videos with Model Studio DashScope SDK using the wan2.6-i2v-flash model. Use when implementing or documenting video.generate requests/responses, mapping prompt/negative_prompt/duration/fps/size/seed/reference_image/motion_strength, or integrating video generation into the video-agent pipeline.
---

Category: provider

# Model Studio Wan Video

Provide consistent video generation behavior for the video-agent pipeline by standardizing `video.generate` inputs/outputs and using DashScope SDK (Python) with the exact model name.

## Critical model name

Use ONLY this exact model string:
- `wan2.6-i2v-flash`

Do not add date suffixes or aliases.

## Prerequisites

- Install SDK (recommended in a venv to avoid PEP 668 limits):

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```
- Set `DASHSCOPE_API_KEY` in your environment, or add `dashscope_api_key` to `~/.alibabacloud/credentials` (env takes precedence).

## Normalized interface (video.generate)

### Request
- `prompt` (string, required)
- `negative_prompt` (string, optional)
- `duration` (number, required) seconds
- `fps` (number, required)
- `size` (string, required) e.g. `1280*720`
- `seed` (int, optional)
- `reference_image` (string | bytes, required for `wan2.6-i2v-flash`)
- `motion_strength` (number, optional)

### Response
- `video_url` (string)
- `duration` (number)
- `fps` (number)
- `seed` (int)

## Quick start (Python + DashScope SDK)

Video generation is usually asynchronous. Expect a task ID and poll until completion.
Note: `wan2.6-i2v-flash` requires an input image; map `reference_image` to `img_url`.

```python
import os
from dashscope import VideoSynthesis

# Prefer env var for auth: export DASHSCOPE_API_KEY=...
# Or use ~/.alibabacloud/credentials with dashscope_api_key under [default].

def generate_video(req: dict) -> dict:
    payload = {
        "model": "wan2.6-i2v-flash",
        "prompt": req["prompt"],
        "negative_prompt": req.get("negative_prompt"),
        "duration": req.get("duration", 4),
        "fps": req.get("fps", 24),
        "size": req.get("size", "1280*720"),
        "seed": req.get("seed"),
        "motion_strength": req.get("motion_strength"),
        "api_key": os.getenv("DASHSCOPE_API_KEY"),
    }

    if req.get("reference_image"):
        # DashScope expects img_url for i2v models; local files are auto-uploaded.
        payload["img_url"] = req["reference_image"]

    response = VideoSynthesis.call(**payload)

    # Some SDK versions require polling for the final result.
    # If a task_id is returned, poll until status is SUCCEEDED.
    result = response.output.get("results", [None])[0]

    return {
        "video_url": None if not result else result.get("url"),
        "duration": response.output.get("duration"),
        "fps": response.output.get("fps"),
        "seed": response.output.get("seed"),
    }
```

## Async handling (polling)

```python
import os
from dashscope import VideoSynthesis

task = VideoSynthesis.async_call(
    model="wan2.6-i2v-flash",
    prompt=req["prompt"],
    img_url=req["reference_image"],
    duration=req.get("duration", 4),
    fps=req.get("fps", 24),
    size=req.get("size", "1280*720"),
    api_key=os.getenv("DASHSCOPE_API_KEY"),
)

final = VideoSynthesis.wait(task)
video_url = final.output.get("video_url")
```

## Operational guidance

- Video generation can take minutes; expose progress and allow cancel/retry.
- Cache by `(prompt, negative_prompt, duration, fps, size, seed, reference_image hash, motion_strength)`.
- Store video assets in object storage and persist only URLs in metadata.
- `reference_image` can be a URL or local path; the SDK auto-uploads local files.
- If you get `Field required: input.img_url`, the reference image is missing or not mapped.

## Size notes

- Use `WxH` format (e.g. `1280*720`).
- Prefer common sizes; unsupported sizes can return 400.

## Output location

- Default output: `output/ai-video-wan-video/videos/`
- Override base dir with `OUTPUT_DIR`.

## Anti-patterns

- Do not invent model names or aliases; use `wan2.6-i2v-flash` only.
- Do not block the UI without progress updates.
- Do not retry blindly on 4xx; handle validation failures explicitly.

## References

- See `references/api_reference.md` for DashScope SDK mapping and async handling notes.

- Source list: `references/sources.md`

## [Additional Markdown]

### references/api_reference.md

# DashScope SDK Reference (Wan Video)

Keep this reference minimal and update it only when the DashScope SDK behavior changes.

## Install

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashscope
```

## Environment

```bash
export DASHSCOPE_API_KEY=your_key
```

If env vars are not set, you can also place `dashscope_api_key` under `[default]` in `~/.alibabacloud/credentials`.

## Suggested mapping

```python
import os
from dashscope import VideoSynthesis

payload = {
    "model": "wan2.6-i2v-flash",
    "prompt": prompt,
    "negative_prompt": negative_prompt,
    "duration": duration,
    "fps": fps,
    "size": size,
    "seed": seed,
    "motion_strength": motion_strength,
    "api_key": os.getenv("DASHSCOPE_API_KEY"),
}

if reference_image:
    # DashScope expects img_url for i2v models; local files are auto-uploaded.
    payload["img_url"] = reference_image

response = VideoSynthesis.call(**payload)
```

## Async handling

If the SDK returns a task ID rather than a direct result URL, poll until completion. Use exponential backoff and a hard timeout; fail gracefully with the task ID for later resumption.

```python
task = VideoSynthesis.async_call(**payload)
final = VideoSynthesis.wait(task)
video_url = final.output.get("video_url")
```

## Response parsing

Normalize to:

- `video_url`
- `duration`
- `fps`
- `seed`

Prefer the first result URL if multiple are returned.

## Notes

- `wan2.6-i2v-flash` requires `img_url`; missing it yields `Field required: input.img_url`.
- `reference_image` can be a URL or local path; the SDK auto-uploads local files.

### references/sources.md

官方文档来源（用于后续更新）
============================

- （暂无外部文档链接）


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-video-wan-video",
  "displayName": "Alicloud Ai Video Wan Video",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770768483543,
    "commit": "https://github.com/openclaw/skills/commit/c7e1879e247b79ff3fa0adea8b421fdaf2a73e81"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Video Wan Video"
  short_description: "AI video generation and orchestration"
  default_prompt: "Use $alicloud-ai-video-wan-video to complete this ai/video task on Alibaba Cloud."
```

### scripts/generate_video.py

```python
#!/usr/bin/env python3
"""Generate a video using DashScope (wan2.6-i2v-flash) from a normalized request.

Usage:
  python scripts/generate_video.py --request '{"prompt":"...","reference_image":"./ref.png"}'
  python scripts/generate_video.py --file request.json --output output/ai-video-wan-video/videos/output.mp4
"""

from __future__ import annotations

import argparse
import configparser
import json
import os
import sys
import time
import urllib.request
from pathlib import Path
from typing import Any

try:
    from dashscope import VideoSynthesis
except ImportError:
    print("Error: dashscope is not installed. Run: pip install dashscope", file=sys.stderr)
    sys.exit(1)


MODEL_NAME = "wan2.6-i2v-flash"
DEFAULT_SIZE = "1280*720"
DEFAULT_FPS = 24
DEFAULT_DURATION = 4


def _find_repo_root(start: Path) -> Path | None:
    for parent in [start] + list(start.parents):
        if (parent / ".git").exists():
            return parent
    return None


def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def _load_env() -> None:
    _load_dotenv(Path.cwd() / ".env")
    repo_root = _find_repo_root(Path(__file__).resolve())
    if repo_root:
        _load_dotenv(repo_root / ".env")


def _load_dashscope_api_key_from_credentials() -> None:
    if os.environ.get("DASHSCOPE_API_KEY"):
        return
    credentials_path = Path(os.path.expanduser("~/.alibabacloud/credentials"))
    if not credentials_path.exists():
        return
    config = configparser.ConfigParser()
    try:
        config.read(credentials_path)
    except configparser.Error:
        return
    profile = os.getenv("ALIBABA_CLOUD_PROFILE") or os.getenv("ALICLOUD_PROFILE") or "default"
    if not config.has_section(profile):
        return
    key = config.get(profile, "dashscope_api_key", fallback="").strip()
    if not key:
        key = config.get(profile, "DASHSCOPE_API_KEY", fallback="").strip()
    if key:
        os.environ["DASHSCOPE_API_KEY"] = key


def load_request(args: argparse.Namespace) -> dict[str, Any]:
    if args.request:
        return json.loads(args.request)
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            return json.load(f)
    raise ValueError("Either --request or --file must be provided")


def resolve_reference_image(value: str) -> Any:
    if value.startswith("http://") or value.startswith("https://"):
        return value
    path = Path(value)
    if path.exists():
        return str(path)
    return value


def call_generate(req: dict[str, Any]) -> dict[str, Any]:
    prompt = req.get("prompt")
    if not prompt:
        raise ValueError("prompt is required")

    reference_image = req.get("reference_image")
    if not reference_image:
        raise ValueError("reference_image is required for wan2.6-i2v-flash")

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "negative_prompt": req.get("negative_prompt"),
        "duration": req.get("duration", DEFAULT_DURATION),
        "fps": req.get("fps", DEFAULT_FPS),
        "size": req.get("size", DEFAULT_SIZE),
        "seed": req.get("seed"),
        "motion_strength": req.get("motion_strength"),
        "api_key": os.getenv("DASHSCOPE_API_KEY"),
        "img_url": resolve_reference_image(reference_image),
    }

    task = VideoSynthesis.async_call(**payload)

    timeout_s = req.get("timeout_s", 600)
    poll_interval = req.get("poll_interval_s", 5)
    start = time.time()

    while True:
        final = VideoSynthesis.wait(task)
        output = getattr(final, "output", None) or {}
        status = output.get("status")
        if status in ("SUCCEEDED", "FAILED") or output.get("video_url"):
            break
        if time.time() - start > timeout_s:
            raise TimeoutError(f"Video generation timed out after {timeout_s}s")
        time.sleep(poll_interval)

    output = getattr(final, "output", None) or {}
    video_url = output.get("video_url")
    if not video_url:
        results = output.get("results") or []
        if results and isinstance(results, list):
            video_url = results[0].get("url")

    if not video_url:
        raise RuntimeError("No video URL returned by DashScope")

    return {
        "video_url": video_url,
        "duration": output.get("duration"),
        "fps": output.get("fps"),
        "seed": output.get("seed"),
    }


def download_video(video_url: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(video_url) as response:
        output_path.write_bytes(response.read())


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate video with wan2.6-i2v-flash")
    parser.add_argument("--request", help="Inline JSON request string")
    parser.add_argument("--file", help="Path to JSON request file")
    default_output_dir = Path(os.getenv("OUTPUT_DIR", "output")) / "ai-video-wan-video" / "videos"
    parser.add_argument(
        "--output",
        default=str(default_output_dir / "output.mp4"),
        help="Output video path",
    )
    parser.add_argument("--print-response", action="store_true", help="Print normalized response JSON")
    args = parser.parse_args()

    _load_env()
    _load_dashscope_api_key_from_credentials()
    if not os.environ.get("DASHSCOPE_API_KEY"):
        print(
            "Error: DASHSCOPE_API_KEY is not set. Configure it via env/.env or ~/.alibabacloud/credentials.",
            file=sys.stderr,
        )
        print("Example .env:\n  DASHSCOPE_API_KEY=your_key_here", file=sys.stderr)
        print(
            "Example credentials:\n  [default]\n  dashscope_api_key=your_key_here",
            file=sys.stderr,
        )
        sys.exit(1)

    req = load_request(args)
    result = call_generate(req)
    download_video(result["video_url"], Path(args.output))

    if args.print_response:
        print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
```

