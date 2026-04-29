---
name: meshy-ai
description: "Use the Meshy.ai REST API to generate assets: (1) text-to-2d (Meshy Text to Image) and (2) image-to-3d, then download outputs locally. Use when the user wants Meshy generations, needs polling async tasks, and especially when they want the resulting OBJ saved to disk. Requires MESHY_API_KEY in the environment."
---

# Meshy.ai

Generate Meshy assets via API and save outputs locally.

## Setup

- Add env var: `MESHY_API_KEY=msy-...`
- Optional: `MESHY_BASE_URL` (defaults to `https://api.meshy.ai`)

## Text → 2D (Text to Image)

Use `scripts/text_to_image.py`.

```bash
python3 skills/public/meshy-ai/scripts/text_to_image.py \
  --prompt "a cute robot mascot, flat vector style" \
  --out-dir ./meshy-out
```

- Downloads one or more images (if multi-view) into `./meshy-out/text-to-image_<taskId>_<slug>/`.

## Image → 3D (always save OBJ)

Use `scripts/image_to_3d_obj.py`.

### Local image

```bash
python3 skills/public/meshy-ai/scripts/image_to_3d_obj.py \
  --image ./input.png \
  --out-dir ./meshy-out
```

### Public URL

```bash
python3 skills/public/meshy-ai/scripts/image_to_3d_obj.py \
  --image-url "https://.../input.png" \
  --out-dir ./meshy-out
```

- Always downloads `model.obj` (and `model.mtl` if provided by Meshy) into `./meshy-out/image-to-3d_<taskId>_<slug>/`.

## Notes

- Meshy tasks are async: create → poll until `status=SUCCEEDED` → download URLs.
- API reference for this skill: `references/api-notes.md`.

## [Additional Markdown]

### README.md

# meshy-ai

Small Python helpers for the Meshy.ai REST API. The scripts create async tasks, poll until completion, and download outputs locally.

## Features

- Text-to-Image (2D) generation with optional multi-view output.
- Image-to-3D generation with OBJ (and optional MTL) download.
- Simple polling + download helpers in a shared client.

## Requirements

- Python 3.8+ (no third-party dependencies)
- Meshy API key

## Setup

Set the API key in your environment:

```bash
export MESHY_API_KEY=msy-...
```

Optional base URL override:

```bash
export MESHY_BASE_URL=https://api.meshy.ai
```

## Usage

### Text → Image

```bash
python3 scripts/text_to_image.py \
  --prompt "a cute robot mascot, flat vector style" \
  --out-dir ./meshy-out
```

Optional flags:

- `--ai-model` (default: `nano-banana`)
- `--aspect-ratio` (only when not using multi-view)
- `--generate-multi-view`
- `--timeout` (seconds; default 900)

Outputs are saved to:

```sh
./meshy-out/text-to-image_<taskId>_<slug>/image_1.png
```

### Image → 3D (OBJ)

Local file:

```bash
python3 scripts/image_to_3d_obj.py \
  --image ./input.png \
  --out-dir ./meshy-out
```

Public URL:

```bash
python3 scripts/image_to_3d_obj.py \
  --image-url "https://example.com/input.png" \
  --out-dir ./meshy-out
```

Optional flags:

- `--ai-model` (default: `latest`)
- `--model-type` (`standard` | `lowpoly`)
- `--topology` (`triangle` | `quad`)
- `--target-polycount` (int)
- `--should-texture` / `--no-texture`
- `--timeout` (seconds; default 1800)

Outputs are saved to:

```sh
./meshy-out/image-to-3d_<taskId>_<slug>/model.obj
./meshy-out/image-to-3d_<taskId>_<slug>/model.mtl   # if provided
```

## Notes

- Tasks are asynchronous: create → poll → download when `status=SUCCEEDED`.
- API docs: <https://docs.meshy.ai/en>

### references/api-notes.md

# Meshy API notes (for this skill)

Docs: <https://docs.meshy.ai/en>

## Auth

- Header: `Authorization: Bearer $MESHY_API_KEY`

## Base URL

- Default assumed: `https://api.meshy.ai`
- Override with env: `MESHY_BASE_URL`

## Endpoints used

### Text → 2D (Text to Image)

- Create: `POST /openapi/v1/text-to-image`
- Get: `GET /openapi/v1/text-to-image/{id}`
- Result: `image_urls: string[]`

### Image → 3D

- Create: `POST /openapi/v1/image-to-3d`
- Get: `GET /openapi/v1/image-to-3d/{id}`
- Result: `model_urls.obj` (and sometimes `model_urls.mtl`)

## Status polling

Poll until `status` is one of: `SUCCEEDED | FAILED | CANCELED`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sabatesduran",
  "slug": "clawdbot-meshyai-skill",
  "displayName": "Meshy AI",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769191419840,
    "commit": "https://github.com/clawdbot/skills/commit/cc58dfaf6efa8db449f2f400185c427a25d35d0f"
  },
  "history": []
}
```

### scripts/image_to_3d_obj.py

```python
#!/usr/bin/env python3
"""Create a Meshy Image-to-3D task and download the resulting OBJ (and MTL if present).

Usage:
  # Local image file
  python3 image_to_3d_obj.py --image ./input.png --out-dir ./out

  # Public URL
  python3 image_to_3d_obj.py --image-url "https://example.com/input.png" --out-dir ./out

Env:
  MESHY_API_KEY (required)
  MESHY_BASE_URL (optional)

Docs:
  https://docs.meshy.ai/en/api/image-to-3d
"""

from __future__ import annotations

import argparse
import os
import re

from meshy_client import MeshyError, create_task, poll_task, download, file_to_data_uri


def _slug(path_or_url: str, max_len: int = 64) -> str:
    s = path_or_url.strip().lower()
    s = re.sub(r"^https?://", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return (s[:max_len] or "meshy")


def main() -> None:
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--image", help="Local .png/.jpg/.jpeg path")
    src.add_argument("--image-url", help="Public URL or data: URI")

    ap.add_argument("--ai-model", default="latest")
    ap.add_argument("--model-type", default=None, choices=[None, "standard", "lowpoly"], help="standard|lowpoly")
    ap.add_argument("--topology", default=None, choices=[None, "triangle", "quad"])
    ap.add_argument("--target-polycount", type=int, default=None)
    ap.add_argument("--should-texture", action="store_true", help="Force should_texture=true")
    ap.add_argument("--no-texture", action="store_true", help="Force should_texture=false")

    ap.add_argument("--out-dir", default="./meshy-out")
    ap.add_argument("--timeout", type=int, default=1800)
    args = ap.parse_args()

    image_url = args.image_url
    if args.image:
        image_url = file_to_data_uri(args.image)

    payload = {
        "image_url": image_url,
        "ai_model": args.ai_model,
    }
    if args.model_type:
        payload["model_type"] = args.model_type
    if args.topology:
        payload["topology"] = args.topology
    if args.target_polycount is not None:
        payload["target_polycount"] = args.target_polycount

    if args.should_texture and args.no_texture:
        raise MeshyError("Choose only one of --should-texture or --no-texture")
    if args.should_texture:
        payload["should_texture"] = True
    if args.no_texture:
        payload["should_texture"] = False

    task_id = create_task("/openapi/v1/image-to-3d", payload)
    task = poll_task(f"/openapi/v1/image-to-3d/{task_id}", timeout_s=args.timeout)

    status = str(task.get("status", "")).upper()
    if status != "SUCCEEDED":
        raise MeshyError(f"Image-to-3D task did not succeed. status={status} task={task}")

    model_urls = task.get("model_urls") or {}
    if not isinstance(model_urls, dict) or not model_urls.get("obj"):
        raise MeshyError(f"No model_urls.obj in task response: {task}")

    out_dir = os.path.join(args.out_dir, f"image-to-3d_{task_id}_{_slug(args.image or args.image_url)}")
    os.makedirs(out_dir, exist_ok=True)

    obj_path = os.path.join(out_dir, "model.obj")
    download(str(model_urls["obj"]), obj_path)
    print(obj_path)

    # If present, also download MTL.
    if model_urls.get("mtl"):
        mtl_path = os.path.join(out_dir, "model.mtl")
        download(str(model_urls["mtl"]), mtl_path)
        print(mtl_path)


if __name__ == "__main__":
    main()
```

### scripts/meshy_client.py

```python
#!/usr/bin/env python3
"""Meshy API helper.

Environment:
- MESHY_API_KEY (required)
- MESHY_BASE_URL (optional) default: https://api.meshy.ai

Implements:
- create_task(path, payload)
- get_task(path_with_id)
- poll_task(get_path, *, timeout_s, interval_s)
- download(url, out_path)

API docs: https://docs.meshy.ai/en
"""

from __future__ import annotations

import base64
import json
import os
import time
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = "https://api.meshy.ai"


class MeshyError(RuntimeError):
    pass


def _get_env(name: str) -> str:
    v = os.environ.get(name, "").strip()
    if not v:
        raise MeshyError(f"Missing env var: {name}")
    return v


def _headers_json() -> Dict[str, str]:
    api_key = _get_env("MESHY_API_KEY")
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def _base_url() -> str:
    return os.environ.get("MESHY_BASE_URL", DEFAULT_BASE_URL).rstrip("/")


def _request(method: str, path: str, *, body: Optional[dict] = None) -> Any:
    url = f"{_base_url()}{path}"
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(url, method=method, headers=_headers_json(), data=data)

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            if not raw:
                return None
            # Meshy returns JSON for API endpoints.
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise MeshyError(f"HTTP {e.code} calling {method} {path}: {raw}") from e
    except urllib.error.URLError as e:
        raise MeshyError(f"Network error calling {method} {path}: {e}") from e


def create_task(path: str, payload: dict) -> str:
    """POST and return task id (response.result)."""
    data = _request("POST", path, body=payload)
    if not isinstance(data, dict) or "result" not in data:
        raise MeshyError(f"Unexpected create response: {data!r}")
    return str(data["result"])


def get_task(path: str) -> dict:
    data = _request("GET", path)
    if not isinstance(data, dict):
        raise MeshyError(f"Unexpected task response: {data!r}")
    return data


def poll_task(get_path: str, *, timeout_s: int = 900, interval_s: float = 3.0) -> dict:
    """Poll until status is SUCCEEDED/FAILED/CANCELED or timeout."""
    deadline = time.time() + timeout_s
    last = None
    while time.time() < deadline:
        last = get_task(get_path)
        status = str(last.get("status", "")).upper()
        if status in {"SUCCEEDED", "FAILED", "CANCELED"}:
            return last
        time.sleep(interval_s)
    raise MeshyError(f"Timed out after {timeout_s}s polling {get_path}. Last: {last}")


def download(url: str, out_path: str) -> None:
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = resp.read()
        with open(out_path, "wb") as f:
            f.write(data)
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        raise MeshyError(f"HTTP {e.code} downloading {url}: {raw}") from e


def file_to_data_uri(path: str) -> str:
    """Convert a local .png/.jpg/.jpeg file to a data: URI for Meshy inputs."""
    ext = os.path.splitext(path)[1].lower()
    if ext not in {".png", ".jpg", ".jpeg"}:
        raise MeshyError("Only .png/.jpg/.jpeg supported for data URI upload")
    mime = "image/png" if ext == ".png" else "image/jpeg"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"
```

### scripts/text_to_image.py

```python
#!/usr/bin/env python3
"""Create a Meshy Text-to-Image task and download the resulting image(s).

Usage:
  python3 text_to_image.py --prompt "a cute robot" --out-dir ./out

Env:
  MESHY_API_KEY (required)
  MESHY_BASE_URL (optional)

Docs:
  https://docs.meshy.ai/en/api/text-to-image
"""

from __future__ import annotations

import argparse
import os
import re

from meshy_client import MeshyError, create_task, poll_task, download


def _slug(s: str, max_len: int = 64) -> str:
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return (s[:max_len] or "meshy")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--ai-model", default="nano-banana")
    ap.add_argument("--aspect-ratio", default=None)
    ap.add_argument("--generate-multi-view", action="store_true")
    ap.add_argument("--out-dir", default="./meshy-out")
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    payload = {
        "ai_model": args.ai_model,
        "prompt": args.prompt,
    }
    if args.generate_multi_view:
        payload["generate_multi_view"] = True
    if args.aspect_ratio and not args.generate_multi_view:
        payload["aspect_ratio"] = args.aspect_ratio

    task_id = create_task("/openapi/v1/text-to-image", payload)
    task = poll_task(f"/openapi/v1/text-to-image/{task_id}", timeout_s=args.timeout)

    status = str(task.get("status", "")).upper()
    if status != "SUCCEEDED":
        raise MeshyError(f"Text-to-Image task did not succeed. status={status} task={task}")

    urls = task.get("image_urls") or []
    if not isinstance(urls, list) or not urls:
        raise MeshyError(f"No image_urls in task response: {task}")

    out_dir = os.path.join(args.out_dir, f"text-to-image_{task_id}_{_slug(args.prompt)}")
    os.makedirs(out_dir, exist_ok=True)

    for i, url in enumerate(urls, start=1):
        out_path = os.path.join(out_dir, f"image_{i}.png")
        download(str(url), out_path)
        print(out_path)


if __name__ == "__main__":
    main()
```

