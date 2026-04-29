---
name: reelwords-captions
description: Generate captions for short-form videos using the ReelWords (reelwords.ai) Caption API. Use when a user asks to create caption jobs, render stylized subtitles for Reels/TikTok/Shorts, poll caption-job status, or download the rendered captioned video via the ReelWords REST API endpoints (/api/v1/caption-jobs) using an x-api-key (rw_...).
metadata: {"clawdbot":{"emoji":"📝","requires":{"bins":["python3"],"env":["REELWORDS_API_KEY"]}}}
---

# ReelWords Captions

Generate stylized captions for videos using the ReelWords Caption API: create a caption render job, poll until complete, then download the rendered output.

## Setup

### 1) Create a ReelWords account + API key

1. Sign up / log in: https://reelwords.ai
2. Open the **account menu (top-right)** → **API Keys** → **New key**
3. Copy the key (it will look like `rw_...`).

### 2) Provide the API key to OpenClaw

Provide the API key to the process as `REELWORDS_API_KEY`.

Common options:
- Set `REELWORDS_API_KEY` as an environment variable (best when running the script directly)
- If you run via OpenClaw/Clawdbot, store it in `~/.clawdbot/openclaw.json` under `skills.entries.reelwords-captions.env` so the runtime can populate env vars for the skill.

#### Option A: environment variable

```bash
export REELWORDS_API_KEY="rw_..."
```

#### Option B: openclaw.json (recommended)

Edit `~/.clawdbot/openclaw.json` and add an entry:

```json
{
  "skills": {
    "entries": {
      "reelwords-captions": {
        "enabled": true,
        "env": {
          "REELWORDS_API_KEY": "rw_..."
        }
      }
    }
  }
}
```

### Security note

Treat your API key like a password:
- don’t commit it to git
- don’t paste it into public chats
- rotate it in ReelWords if you suspect it leaked

## Usage

Base URL: `https://api.reelwords.ai`

You can use either the included helper script (simplest), or call the REST endpoints directly.

### Option 1: All-in-one helper script (create → poll → download)

From this skill directory:

```bash
python3 scripts/reelwords_caption_job.py \
  --video-url "https://cdn.reelwords.ai/sample.mp4" \
  --style-id "style1" \
  --add-emojis \
  --max-words-per-line 6 \
  --position-y 82 \
  --font-size 54 \
  --highlight-color "#FFD803" \
  --hook-color "#FF5CAA" \
  --out captioned.mp4
```

Notes:
- The script prints the final job JSON to stdout.
- Download logic:
  - prefers `result.downloadUrl` when present
  - otherwise falls back to `GET /api/v1/caption-jobs/{id}/video` (which typically redirects to a signed URL)

### Option 2: Raw API examples (curl)

#### 1) Create job

```bash
curl -sS https://api.reelwords.ai/api/v1/caption-jobs \
  -H "x-api-key: $REELWORDS_API_KEY" \
  -H "content-type: application/json" \
  -d '{
    "videoUrl": "https://cdn.reelwords.ai/sample.mp4",
    "preferences": {
      "style": {
        "styleId": "style1"
      }
    }
  }'
```

Response includes an `id` (save it as `$JOB_ID`).

#### 2) Poll status

```bash
curl -sS https://api.reelwords.ai/api/v1/caption-jobs/$JOB_ID \
  -H "x-api-key: $REELWORDS_API_KEY" \
  -H "accept: application/json"
```

Poll until `status` becomes `completed` (or the response includes `failureReason`/`failureMessage`).

#### 3) Download rendered video

Preferred (when present):
- download from `result.downloadUrl`

Fallback (works in most tenants):

```bash
curl -L https://api.reelwords.ai/api/v1/caption-jobs/$JOB_ID/video \
  -H "x-api-key: $REELWORDS_API_KEY" \
  -o captioned.mp4
```

## Workflow (high level)

1. **Create caption job**: `POST /api/v1/caption-jobs`
   - `videoUrl` (required)
   - `preferences.style.styleId` (required)
   - optional preferences (emojis, max words per line, colors, font sizing, etc.)
2. **Poll job status**: `GET /api/v1/caption-jobs/{id}` until:
   - completed: `result.downloadUrl` is usually present (downloadable)
   - failed: `failureReason` / `failureMessage` present
3. **Download**:
   - `result.downloadUrl`, or
   - `GET /api/v1/caption-jobs/{id}/video` (redirects to a signed URL)

## References

- API summary + curl examples: `references/api.md`

## Notes

- Auth header is `x-api-key: <token>`.
- If you hit usage limits, treat HTTP `402` as “out of credits / limit reached” and surface the response cleanly.
- If ReelWords adds new fields, prefer passing them through in the JSON payload rather than hardcoding assumptions.

## [Additional Markdown]

### references/api.md

# ReelWords Caption API (minimal reference)

Base URL:
- `https://api.reelwords.ai`

Auth:
- Required header: `x-api-key: rw_...`

## Create a caption job

- `POST /api/v1/caption-jobs`
- Body (application/json):
  - `videoUrl` (string, uri, required)
  - `preferences` (object, required)
    - `addEmojis` (bool, optional)
    - `maxWordsPerLine` (int, optional)
    - `style` (object)
      - `styleId` (string, required)
      - optional: `positionY`, `fontSize`, `mainColor`, `highlightColor`, `hookColor`, `highlightOpacity`, `highlightCornerRadius`, `highlightMode`, `highlightScale`, `fontFamily`, `styleClasses`

Example curl (from docs):

```bash
curl https://api.reelwords.ai/api/v1/caption-jobs \
  --request POST \
  --header 'Content-Type: application/json' \
  --header 'x-api-key: YOUR_SECRET_TOKEN' \
  --data '{
    "videoUrl": "https://cdn.reelwords.ai/sample.mp4",
    "preferences": {
      "addEmojis": true,
      "maxWordsPerLine": 6,
      "style": {
        "styleId": "style1",
        "positionY": 82,
        "fontSize": 54,
        "highlightColor": "#FFD803",
        "hookColor": "#FF5CAA"
      }
    }
  }'
```

Responses:
- 201 created
- 400 validation error
- 401 API key required or invalid
- 402 usage limit reached
- 404 style not found

## Get job status

- `GET /api/v1/caption-jobs/{id}`

## Download rendered video

- `GET /api/v1/caption-jobs/{id}/video`
- Redirects (302) to a signed storage URL once the job completes.
- Possible errors: 409 job not ready, 401 invalid key, 404 job not found.

Example curl:

```bash
curl https://api.reelwords.ai/api/v1/caption-jobs/123e4567-e89b-12d3-a456-426614174000 \
  --header 'x-api-key: YOUR_SECRET_TOKEN'
```

Responses:
- 200 status payload (includes `status`, optional failure info, and `result.downloadUrl` when complete)
- 400 invalid job id
- 401 API key required or invalid
- 404 job not found

Example curl (download endpoint):

```bash
curl -i https://api.reelwords.ai/api/v1/caption-jobs/123e4567-e89b-12d3-a456-426614174000/video \
  --header 'x-api-key: YOUR_SECRET_TOKEN'
```

Responses:
- 302 redirect to signed video URL
- 409 job not ready


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kmasterrr",
  "slug": "video-captions-reelwords",
  "displayName": "Video Captioning by ReelWords",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771747155223,
    "commit": "https://github.com/openclaw/skills/commit/ce3904a05bac7dd305d6da08e5df1a12f3c4a819"
  },
  "history": []
}
```

### scripts/reelwords_caption_job.py

```python
#!/usr/bin/env python3
"""ReelWords caption job helper.

Creates a caption render job, polls until completion/failure, and optionally downloads
result.downloadUrl.

Env:
  REELWORDS_API_KEY: required
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from typing import Any, Dict, Optional

import requests

BASE_URL = "https://api.reelwords.ai"


class ReelWordsError(RuntimeError):
    pass


def _require_api_key(explicit: Optional[str]) -> str:
    key = explicit or os.environ.get("REELWORDS_API_KEY")
    if not key:
        raise ReelWordsError(
            "Missing API key. Set REELWORDS_API_KEY env var or pass --api-key. "
            "Expected token starting with 'rw_'."
        )
    return key


def _headers(api_key: str) -> Dict[str, str]:
    return {
        "x-api-key": api_key,
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def create_caption_job(api_key: str, payload: Dict[str, Any], timeout_s: int = 60) -> Dict[str, Any]:
    url = f"{BASE_URL}/api/v1/caption-jobs"
    r = requests.post(url, headers=_headers(api_key), json=payload, timeout=timeout_s)
    if r.status_code >= 400:
        raise ReelWordsError(f"POST {url} failed: HTTP {r.status_code}: {r.text}")
    return r.json()


def get_caption_job(api_key: str, job_id: str, timeout_s: int = 60) -> Dict[str, Any]:
    url = f"{BASE_URL}/api/v1/caption-jobs/{job_id}"
    r = requests.get(url, headers={"x-api-key": api_key, "Accept": "application/json"}, timeout=timeout_s)
    if r.status_code >= 400:
        raise ReelWordsError(f"GET {url} failed: HTTP {r.status_code}: {r.text}")
    return r.json()


def is_terminal_status(status: Optional[str]) -> bool:
    if not status:
        return False
    s = status.strip().lower()
    return s in {"completed", "complete", "done", "failed", "error", "cancelled", "canceled"}


def is_success_status(status: Optional[str]) -> bool:
    if not status:
        return False
    s = status.strip().lower()
    return s in {"completed", "complete", "done"}


def download_from_url(url: str, out_path: str, timeout_s: int = 300) -> None:
    with requests.get(url, stream=True, timeout=timeout_s) as r:
        if r.status_code >= 400:
            raise ReelWordsError(f"Download failed: HTTP {r.status_code}: {r.text}")
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)


def download_via_video_endpoint(api_key: str, job_id: str, out_path: str, timeout_s: int = 300) -> None:
    """Download via GET /api/v1/caption-jobs/{id}/video which 302-redirects to signed URL."""
    url = f"{BASE_URL}/api/v1/caption-jobs/{job_id}/video"
    with requests.get(url, headers={"x-api-key": api_key, "Accept": "application/json"}, stream=True, allow_redirects=True, timeout=timeout_s) as r:
        if r.status_code == 409:
            raise ReelWordsError(f"Job not ready for download yet (HTTP 409): {r.text}")
        if r.status_code >= 400:
            raise ReelWordsError(f"Download endpoint failed: HTTP {r.status_code}: {r.text}")
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)


def build_payload(args: argparse.Namespace) -> Dict[str, Any]:
    style: Dict[str, Any] = {"styleId": args.style_id}

    # Optional style fields
    if args.position_y is not None:
        style["positionY"] = args.position_y
    if args.font_size is not None:
        style["fontSize"] = args.font_size
    if args.main_color is not None:
        style["mainColor"] = args.main_color
    if args.highlight_color is not None:
        style["highlightColor"] = args.highlight_color
    if args.hook_color is not None:
        style["hookColor"] = args.hook_color
    if args.font_family is not None:
        style["fontFamily"] = args.font_family
    if args.style_classes is not None:
        style["styleClasses"] = args.style_classes

    preferences: Dict[str, Any] = {"style": style}

    # Optional preferences
    if args.add_emojis is not None:
        preferences["addEmojis"] = bool(args.add_emojis)
    if args.max_words_per_line is not None:
        preferences["maxWordsPerLine"] = args.max_words_per_line

    return {
        "videoUrl": args.video_url,
        "preferences": preferences,
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Create/poll ReelWords caption job and optionally download result.")
    p.add_argument("--api-key", default=None, help="ReelWords API key (or set REELWORDS_API_KEY env var)")
    p.add_argument("--video-url", required=True, help="Source video URL (must be reachable by ReelWords)")
    p.add_argument("--style-id", required=True, help="Style preset id (e.g., style1)")

    p.add_argument("--add-emojis", action=argparse.BooleanOptionalAction, default=None)
    p.add_argument("--max-words-per-line", type=int, default=None)

    # style fields
    p.add_argument("--position-y", type=int, default=None)
    p.add_argument("--font-size", type=int, default=None)
    p.add_argument("--main-color", default=None)
    p.add_argument("--highlight-color", default=None)
    p.add_argument("--hook-color", default=None)
    p.add_argument("--font-family", default=None)
    p.add_argument("--style-classes", default=None)

    p.add_argument("--poll-interval", type=float, default=3.0)
    p.add_argument("--timeout", type=float, default=15 * 60.0, help="Max seconds to poll before giving up")
    p.add_argument("--out", default=None, help="If set, download the rendered video to this path")
    p.add_argument(
        "--download-mode",
        choices=["auto", "result-url", "video-endpoint"],
        default="auto",
        help="Download strategy: auto (try result.downloadUrl then /video), result-url, or video-endpoint.",
    )
    p.add_argument("--print-every", type=int, default=5, help="Print status every N polls")

    args = p.parse_args()

    try:
        api_key = _require_api_key(args.api_key)
        payload = build_payload(args)

        created = create_caption_job(api_key, payload)
        job_id = created.get("id")
        if not job_id:
            raise ReelWordsError(f"Create response missing id: {json.dumps(created)[:2000]}")

        start = time.time()
        polls = 0
        latest = created
        while True:
            polls += 1
            latest = get_caption_job(api_key, job_id)
            status = latest.get("status")

            if polls % max(1, args.print_every) == 0:
                sys.stderr.write(f"poll={polls} status={status}\n")

            # Failure signals
            if latest.get("failureReason") or latest.get("failureMessage"):
                break

            # Terminal status strings
            if is_terminal_status(status):
                break

            if time.time() - start > args.timeout:
                raise ReelWordsError(f"Timed out after {args.timeout:.0f}s polling job {job_id}. Last status={status}")

            time.sleep(args.poll_interval)

        # Output final JSON
        print(json.dumps(latest, indent=2, sort_keys=True))

        # Optional download
        if args.out:
            status = latest.get("status")
            if not is_success_status(status):
                raise ReelWordsError(f"Job not successful (status={status}); not downloading.")

            job_id = latest.get("id") or job_id

            if args.download_mode in {"auto", "result-url"}:
                download_url = (latest.get("result") or {}).get("downloadUrl")
                if download_url:
                    download_from_url(download_url, args.out)
                    sys.stderr.write(f"Downloaded to: {args.out}\n")
                    return 0
                if args.download_mode == "result-url":
                    raise ReelWordsError("Missing result.downloadUrl; cannot download in result-url mode.")

            # Fallback or explicit mode
            download_via_video_endpoint(api_key, job_id, args.out)
            sys.stderr.write(f"Downloaded to: {args.out}\n")

        return 0

    except ReelWordsError as e:
        sys.stderr.write(f"ERROR: {e}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

