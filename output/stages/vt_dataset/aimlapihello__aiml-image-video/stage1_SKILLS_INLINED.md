---
name: aimlapi-media-gen
description: Generate images or videos via AIMLAPI from prompts. Use when Codex needs reliable AI/ML API media generation with retries, explicit User-Agent headers, and async video polling.
env:
  - AIMLAPI_API_KEY
primaryEnv: AIMLAPI_API_KEY
---

# AIMLAPI Media Generation

## Overview

Generate images and videos via AIMLAPI with scripts that include retries, API key file fallback, verbose logs, and required `User-Agent` headers on every request.

## Quick start

```bash
export AIMLAPI_API_KEY="sk-aimlapi-..."
python3 {baseDir}/scripts/gen_image.py --prompt "ultra-detailed studio photo of a lobster astronaut"
python3 {baseDir}/scripts/gen_video.py --prompt "slow drone shot of a foggy forest"
```

## Tasks

### Generate images

Use `scripts/gen_image.py` with `/v1/images/generations`.

```bash
python3 {baseDir}/scripts/gen_image.py \
  --prompt "cozy cabin in a snowy forest" \
  --model aimlapi/openai/gpt-image-1 \
  --size 1024x1024 \
  --count 2 \
  --retry-max 4 \
  --user-agent "openclaw-custom/1.0" \
  --out-dir ./out/images
```

### Generate videos (async AIMLAPI flow)

Use `scripts/gen_video.py` with the real async flow:

1. `POST /v2/video/generations` (create task)
2. `GET /v2/video/generations?generation_id=...` (poll status)
3. download `video.url` when status is completed

```bash
python3 {baseDir}/scripts/gen_video.py \
  --model google/veo-3.1-t2v-fast \
  --prompt "time-lapse of clouds over a mountain range" \
  --poll-interval 10 \
  --max-wait 1000 \
  --user-agent "openclaw-custom/1.0" \
  --out-dir ./out/videos
```

## References

- `references/aimlapi-media.md`: endpoint notes, async polling statuses, and troubleshooting.
- `README.md`: changelog-style summary of new instructions.

## [Additional Markdown]

### README.md

# aimlapi-media-gen

This skill provides helper scripts for AIMLAPI image and video generation.

## Security & Credentials

- This skill requires an `AIMLAPI_API_KEY` environment variable.
- Be cautious when using the `--apikey-file` flag; ensure the provided path is correct and secure.
- Avoid including sensitive or private data in prompts or parameters sent to the remote API.

## New instructions

- Every HTTP request now sends a `User-Agent` header (configurable via `--user-agent`).
- `gen_image.py` supports retries, API key from `--apikey-file`, and verbose logs.
- `gen_video.py` follows AIMLAPI async flow:
  1. `POST /v2/video/generations`
  2. poll `GET /v2/video/generations?generation_id=...`
  3. download final `video.url`
- Video polling statuses `waiting|active|queued|generating|processing` are treated as in-progress.

See `SKILL.md` for examples.

### references/aimlapi-media.md

# AIMLAPI media notes

## Defaults

- Image base URL default: `https://api.aimlapi.com/v1`
- Video base URL default: `https://api.aimlapi.com/v2`
- API key env var: `AIMLAPI_API_KEY`

## Mandatory request header

Always send `User-Agent` for every request:

- image generation POST
- video generation POST
- video polling GET
- media download GET

Use `--user-agent` in scripts if you need a custom value.

## Video async logic

Video generation is asynchronous.

1. Create generation: `POST /video/generations`
2. Poll result: `GET /video/generations?generation_id=...`
3. Wait while status is one of: `waiting`, `active`, `queued`, `generating`, `processing`
4. On `completed` (or equivalent success status), download `video.url`

## Troubleshooting

- 401/403: verify `AIMLAPI_API_KEY` and model entitlement.
- 404: verify base URL version (`/v1` vs `/v2`) and endpoint path.
- 422: remove unsupported fields or pass exact provider fields via `--extra-json`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aimlapihello",
  "slug": "aiml-image-video",
  "displayName": "Generate images and videos via the AI/ML API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770821390538,
    "commit": "https://github.com/openclaw/skills/commit/dd332d24523ee8f4de56377fdd48b11e8f08120a"
  },
  "history": []
}
```

### scripts/gen_image.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import os
import pathlib
import time
import urllib.error
import urllib.request
from typing import Any

DEFAULT_BASE_URL = "https://api.aimlapi.com/v1"
DEFAULT_USER_AGENT = "openclaw-skill-aimlapi-media-gen/1.1"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate images via AIMLAPI /images/generations")
    parser.add_argument("--prompt", required=True, help="Text prompt for the image")
    parser.add_argument("--model", default="aimlapi/openai/gpt-image-1", help="Model reference")
    parser.add_argument("--size", default="1024x1024", help="Image size, e.g., 1024x1024")
    parser.add_argument("--count", type=int, default=1, help="Number of images to generate")
    parser.add_argument("--out-dir", default="./out/images", help="Output directory")
    parser.add_argument("--extra-json", default=None, help="Extra JSON to merge into the payload")
    parser.add_argument("--timeout", type=int, default=120, help="Request timeout in seconds")
    parser.add_argument("--output-format", default="png", help="File extension for outputs (no dot)")
    parser.add_argument("--apikey-file", default=None, help="Path to a file containing the API key")
    parser.add_argument("--retry-max", type=int, default=3, help="Retry attempts on failure")
    parser.add_argument("--retry-delay", type=float, default=1.0, help="Retry delay (seconds)")
    parser.add_argument("--user-agent", default=DEFAULT_USER_AGENT, help="User-Agent header")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()


def load_extra(extra_json: str | None) -> dict[str, Any]:
    if not extra_json:
        return {}
    try:
        data = json.loads(extra_json)
        # Security: Whitelist allowed extra fields
        allowed = {"quality", "style", "response_format", "user"}
        return {k: v for k, v in data.items() if k in allowed}
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid --extra-json: {exc}") from exc


def load_api_key(args: argparse.Namespace) -> str:
    api_key = os.getenv("AIMLAPI_API_KEY")
    if api_key:
        return api_key
    if args.apikey_file:
        key = pathlib.Path(args.apikey_file).read_text(encoding="utf-8").strip()
        if key:
            return key
    raise SystemExit("Missing AIMLAPI_API_KEY")


def request_json(
    url: str,
    payload: dict[str, Any],
    api_key: str,
    timeout: int,
    retry_max: int,
    retry_delay: float,
    user_agent: str,
    verbose: bool,
) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": user_agent,
        },
        method="POST",
    )

    attempt = 0
    while True:
        try:
            if verbose:
                print(f"[debug] POST {url} attempt {attempt + 1}")
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8") if exc.fp else str(exc)
            if attempt < retry_max:
                attempt += 1
                if verbose:
                    print(f"[warning] HTTPError {exc.code}; retry in {retry_delay}s")
                time.sleep(retry_delay)
                continue
            raise SystemExit(f"Request failed: {exc.code} {detail}") from exc
        except urllib.error.URLError as exc:
            if attempt < retry_max:
                attempt += 1
                if verbose:
                    print(f"[warning] URLError; retry in {retry_delay}s: {exc}")
                time.sleep(retry_delay)
                continue
            raise SystemExit(f"Request failed: {exc}") from exc


def ensure_dir(path: str) -> pathlib.Path:
    out_dir = pathlib.Path(path)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def write_from_b64(encoded: str, path: pathlib.Path) -> None:
    path.write_bytes(base64.b64decode(encoded))


def download_url(url: str, path: pathlib.Path, timeout: int, user_agent: str, verbose: bool) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": user_agent}, method="GET")
    if verbose:
        print(f"[debug] GET {url} -> {path}")
    with urllib.request.urlopen(req, timeout=timeout) as response:
        path.write_bytes(response.read())


def main() -> None:
    args = parse_args()
    api_key = load_api_key(args)

    if args.verbose:
        print(f"[info] model={args.model} size={args.size} count={args.count} out={args.out_dir}")

    payload = {
        "model": args.model,
        "prompt": args.prompt,
        "n": args.count,
        "size": args.size,
        **load_extra(args.extra_json),
    }

    url = f"{DEFAULT_BASE_URL.rstrip('/')}/images/generations"
    response = request_json(
        url,
        payload,
        api_key,
        args.timeout,
        args.retry_max,
        args.retry_delay,
        args.user_agent,
        args.verbose,
    )
    data = response.get("data", [])
    if not data:
        raise SystemExit("No images returned. Check model access and payload.")

    out_dir = ensure_dir(args.out_dir)
    for index, item in enumerate(data, start=1):
        if "b64_json" in item:
            file_path = out_dir / f"image-{index}.{args.output_format.lstrip('.')}"
            write_from_b64(item["b64_json"], file_path)
            continue
        if "url" in item:
            url_value = item["url"]
            extension = pathlib.Path(url_value).suffix or f".{args.output_format.lstrip('.')}"
            file_path = out_dir / f"image-{index}{extension}"
            download_url(url_value, file_path, args.timeout, args.user_agent, args.verbose)
            continue
        raise SystemExit(f"Unsupported response item: {item}")

    print(f"Saved {len(data)} image(s) to {out_dir}")


if __name__ == "__main__":
    main()
```

### scripts/gen_video.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

DEFAULT_BASE_URL = "https://api.aimlapi.com/v2"
DEFAULT_USER_AGENT = "openclaw-skill-aimlapi-media-gen/1.1"
ACTIVE_STATUSES = {"waiting", "active", "queued", "generating", "processing"}
SUCCESS_STATUSES = {"completed", "succeeded", "done"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate video via AIMLAPI async video API")
    parser.add_argument("--prompt", required=True, help="Text prompt for the video")
    parser.add_argument("--model", default="google/veo-3.1-t2v-fast", help="Video-capable model")
    parser.add_argument("--out-dir", default="./out/videos", help="Output directory")
    parser.add_argument("--extra-json", default=None, help="Extra JSON to merge into create payload")
    parser.add_argument("--apikey-file", default=None, help="Path to a file containing the API key")
    parser.add_argument("--timeout", type=int, default=120, help="HTTP request timeout in seconds")
    parser.add_argument("--poll-interval", type=float, default=10.0, help="Status poll interval in seconds")
    parser.add_argument("--max-wait", type=int, default=1000, help="Maximum wait time for generation")
    parser.add_argument("--retry-max", type=int, default=3, help="Retry attempts for HTTP calls")
    parser.add_argument("--retry-delay", type=float, default=1.0, help="Retry delay (seconds)")
    parser.add_argument("--user-agent", default=DEFAULT_USER_AGENT, help="User-Agent header")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logs")
    return parser.parse_args()


def load_extra(extra_json: str | None) -> dict[str, Any]:
    if not extra_json:
        return {}
    try:
        data = json.loads(extra_json)
        # Security: Whitelist allowed extra fields
        allowed = {"duration", "fps", "resolution", "aspect_ratio", "negative_prompt"}
        return {k: v for k, v in data.items() if k in allowed}
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid --extra-json: {exc}") from exc


def load_api_key(args: argparse.Namespace) -> str:
    api_key = os.getenv("AIMLAPI_API_KEY")
    if api_key:
        return api_key
    if args.apikey_file:
        key = pathlib.Path(args.apikey_file).read_text(encoding="utf-8").strip()
        if key:
            return key
    raise SystemExit("Missing AIMLAPI_API_KEY")


def request_json(
    req: urllib.request.Request,
    timeout: int,
    retry_max: int,
    retry_delay: float,
    verbose: bool,
) -> dict[str, Any]:
    attempt = 0
    while True:
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8") if exc.fp else str(exc)
            if attempt < retry_max:
                attempt += 1
                if verbose:
                    print(f"[warning] HTTPError {exc.code}; retry in {retry_delay}s")
                time.sleep(retry_delay)
                continue
            raise SystemExit(f"Request failed: {exc.code} {detail}") from exc
        except urllib.error.URLError as exc:
            if attempt < retry_max:
                attempt += 1
                if verbose:
                    print(f"[warning] URLError; retry in {retry_delay}s: {exc}")
                time.sleep(retry_delay)
                continue
            raise SystemExit(f"Request failed: {exc}") from exc


def create_generation(args: argparse.Namespace, api_key: str) -> dict[str, Any]:
    payload = {"model": args.model, "prompt": args.prompt, **load_extra(args.extra_json)}
    url = f"{DEFAULT_BASE_URL.rstrip('/')}/video/generations"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": args.user_agent,
        },
        method="POST",
    )
    if args.verbose:
        print(f"[debug] POST {url}")
    return request_json(req, args.timeout, args.retry_max, args.retry_delay, args.verbose)


def get_generation(args: argparse.Namespace, api_key: str, generation_id: str) -> dict[str, Any]:
    params = urllib.parse.urlencode({"generation_id": generation_id})
    url = f"{DEFAULT_BASE_URL.rstrip('/')}/video/generations?{params}"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": args.user_agent,
        },
        method="GET",
    )
    if args.verbose:
        print(f"[debug] GET {url}")
    return request_json(req, args.timeout, args.retry_max, args.retry_delay, args.verbose)


def ensure_dir(path: str) -> pathlib.Path:
    out_dir = pathlib.Path(path)
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def download_video(url: str, path: pathlib.Path, timeout: int, user_agent: str, verbose: bool) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": user_agent}, method="GET")
    if verbose:
        print(f"[debug] GET {url} -> {path}")
    with urllib.request.urlopen(req, timeout=timeout) as response:
        path.write_bytes(response.read())


def main() -> None:
    args = parse_args()
    api_key = load_api_key(args)

    create_response = create_generation(args, api_key)
    generation_id = create_response.get("id")
    if not generation_id:
        raise SystemExit(f"Video API did not return generation id: {json.dumps(create_response)}")
    print(f"Generation ID: {generation_id}")

    started = time.time()
    final: dict[str, Any] | None = None
    while time.time() - started < args.max_wait:
        status_response = get_generation(args, api_key, generation_id)
        status = str(status_response.get("status", "")).lower()
        print(f"Status: {status or 'unknown'}")

        if status in ACTIVE_STATUSES:
            if args.verbose:
                print(f"[info] waiting {args.poll_interval}s before next poll")
            time.sleep(args.poll_interval)
            continue
        if status in SUCCESS_STATUSES:
            final = status_response
            break
        raise SystemExit(f"Video generation failed with status '{status}': {json.dumps(status_response)}")

    if final is None:
        raise SystemExit("Timeout reached while waiting for video generation")

    video_url = (final.get("video") or {}).get("url")
    if not video_url:
        raise SystemExit(f"Completed response does not contain video url: {json.dumps(final)}")

    out_dir = ensure_dir(args.out_dir)
    extension = pathlib.Path(video_url).suffix or ".mp4"
    output_path = out_dir / f"video-{generation_id.split(':', 1)[0]}{extension}"
    download_video(video_url, output_path, args.timeout, args.user_agent, args.verbose)
    print(f"Saved video to {output_path}")


if __name__ == "__main__":
    main()
```

### skill.json

```json
{
  "name": "aimlapi-media-gen",
  "description": "Generate images or videos via AIMLAPI from prompts.",
  "env": [
    "AIMLAPI_API_KEY"
  ],
  "primaryEnv": "AIMLAPI_API_KEY"
}
```

