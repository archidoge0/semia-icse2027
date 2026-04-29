---
name: publer-post
description: Post content to social media via the Publer API. Use when scheduling or publishing posts to TikTok (carousels, videos), Instagram, Facebook, Twitter/X, or any Publer-supported platform. Handles media upload, post creation, scheduling, and job polling. Use for any task involving "post to TikTok", "schedule a post", "publish to social media", or "upload to Publer".
metadata:
  openclaw:
    emoji: 📱
    requires:
      bins: ["python3"]
      env: ["PUBLER_API_KEY", "PUBLER_WORKSPACE_ID"]
      packages: ["requests"]
    primaryEnv: PUBLER_API_KEY
    install:
      - id: python-requests
        kind: pip
        package: requests
        label: Install Python requests library
---

# Publer Post

Post and schedule social media content via the Publer API.

## Prerequisites

**Python Dependencies:**
```bash
pip install -r requirements.txt
```

**Environment Variables** (store in TOOLS.md or set before running):
- `PUBLER_API_KEY` — API key from Publer (Business plan required)
- `PUBLER_WORKSPACE_ID` — Your workspace ID
- `PUBLER_TIKTOK_ACCOUNT_ID` — TikTok account ID (optional, get via `accounts` command)

## Script: `scripts/publer.py`

### List accounts
```bash
python3 scripts/publer.py accounts
```
Use this first to discover account IDs.

### Upload media
```bash
python3 scripts/publer.py upload slide_1.jpg slide_2.jpg slide_3.jpg
```
Returns media IDs (one per line as JSON). Collect these for the post command.

### Post TikTok carousel (immediate)
```bash
python3 scripts/publer.py post \
  --account-id $PUBLER_TIKTOK_ACCOUNT_ID \
  --type photo \
  --title "Post title (max 90 chars)" \
  --text "Caption with #hashtags" \
  --media-ids id1,id2,id3,id4,id5,id6,id7,id8
```

### Schedule TikTok carousel
```bash
python3 scripts/publer.py post \
  --account-id $PUBLER_TIKTOK_ACCOUNT_ID \
  --type photo \
  --title "Post title" \
  --text "Caption" \
  --media-ids id1,id2,id3 \
  --schedule "2025-06-01T09:00:00Z"
```

### Dry run (preview payload)
Add `--dry-run` to print the JSON payload without sending.

### Check job status
```bash
python3 scripts/publer.py job-status <job_id>
```

## Workflow: Post a TikTok Carousel

1. Upload all slide images → collect media IDs
2. Run `post` with `--type photo`, title, caption+hashtags, and comma-separated media IDs
3. Script polls job until complete — confirm success

## Options
- `--privacy`: PUBLIC_TO_EVERYONE (default), MUTUAL_FOLLOW_FRIENDS, FOLLOWER_OF_CREATOR, SELF_ONLY
- `--auto-music` / `--no-auto-music`: auto-add music to carousel (default: on)
- `--no-poll`: submit without waiting for completion

## API Reference
For full endpoint details, see [references/api.md](references/api.md).

## [Additional Markdown]

### references/api.md

# Publer API Reference

## Authentication
Every request requires:
```
Authorization: Bearer-API <API_KEY>
Publer-Workspace-Id: <WORKSPACE_ID>
Content-Type: application/json
```

## Endpoints

### List Accounts
`GET /api/v1/accounts`
Returns connected social accounts with IDs, types, network providers.

### Upload Media (Direct)
`POST /api/v1/media` (multipart/form-data)
- `file`: the file to upload
- `direct_upload`: boolean (optional, default false)
- `in_library`: boolean (optional, default false)

Response includes: `id`, `path`, `thumbnail`, `width`, `height`, `type`, `validity`

### Upload Media (from URL)
`POST /api/v1/media/from-url` (JSON)
```json
{
  "media": [{"url": "...", "name": "..."}],
  "type": "single"
}
```
Returns `job_id` — poll `/api/v1/job_status/{job_id}` until complete.

### Schedule Post
`POST /api/v1/posts/schedule`

### Publish Immediately
`POST /api/v1/posts/schedule/publish`

### Poll Job Status
`GET /api/v1/job_status/{job_id}`

## TikTok Carousel (Multi-Photo) Payload
```json
{
  "bulk": {
    "state": "scheduled",
    "posts": [{
      "accounts": [{"id": "<tiktok_account_id>", "scheduled_at": "ISO8601"}],
      "networks": {
        "tiktok": {
          "type": "photo",
          "title": "max 90 chars",
          "text": "description max 4000 chars",
          "media": [
            {"id": "media_id_1", "caption": "optional"},
            {"id": "media_id_2"}
          ],
          "details": {
            "privacy": "PUBLIC_TO_EVERYONE",
            "comment": true,
            "auto_add_music": true,
            "promotional": false,
            "paid": false
          }
        }
      }
    }]
  }
}
```
For immediate publish: use `/posts/schedule/publish` and omit `scheduled_at`.

## TikTok Video Payload
Same structure but `type: "video"`, single media item, and video-specific details (duet, stitch).

## Notes
- TikTok: one account per post, no duplicate content
- Carousel: up to 35 photos
- Video post URL not available immediately — poll later
- `state` must be `"scheduled"` even for immediate publishing


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "imamark",
  "slug": "publer",
  "displayName": "Publer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771334180169,
    "commit": "https://github.com/openclaw/skills/commit/aac87f1ab71d32b6321fcbff2bb58faac04ccbe4"
  },
  "history": []
}
```

### requirements.txt

```text
requests>=2.31.0
```

### scripts/publer.py

```python
#!/usr/bin/env python3
"""Publer API client — upload media, schedule/publish posts, check job status."""

import argparse, json, os, sys, time, requests

BASE = "https://app.publer.com/api/v1"

def headers():
    key = os.environ.get("PUBLER_API_KEY")
    ws = os.environ.get("PUBLER_WORKSPACE_ID")
    if not key:
        sys.exit("PUBLER_API_KEY not set")
    if not ws:
        sys.exit("PUBLER_WORKSPACE_ID not set")
    return {
        "Authorization": f"Bearer-API {key}",
        "Publer-Workspace-Id": ws,
    }

def accounts(args):
    """List connected accounts."""
    r = requests.get(f"{BASE}/accounts", headers=headers())
    r.raise_for_status()
    for a in r.json():
        print(json.dumps({"id": a.get("id"), "name": a.get("name"), "network": a.get("network"), "type": a.get("type")}, indent=2))

def upload(args):
    """Upload local files, return media IDs."""
    h = headers()
    # Remove Content-Type so requests sets multipart boundary
    results = []
    for fp in args.files:
        filename = os.path.basename(fp)
        # Determine MIME type
        ext = filename.rsplit(".", 1)[-1].lower()
        mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png",
                "gif": "image/gif", "mp4": "video/mp4", "mov": "video/quicktime"}.get(ext, "application/octet-stream")
        with open(fp, "rb") as f:
            r = requests.post(f"{BASE}/media", headers=h, 
                              files={"file": (filename, f, mime)},
                              data={"direct_upload": "false", "in_library": "false"})
        r.raise_for_status()
        data = r.json()
        results.append({"id": data.get("id"), "path": data.get("path"), "name": os.path.basename(fp)})
        print(json.dumps(results[-1]))
    return results

def poll_job(job_id, h, timeout=120):
    """Poll job until completed or failed."""
    for _ in range(timeout // 3):
        r = requests.get(f"{BASE}/job_status/{job_id}", headers=h)
        r.raise_for_status()
        data = r.json()
        status = data.get("status")
        if status == "completed":
            return data
        if status in ("failed", "error"):
            sys.exit(f"Job failed: {json.dumps(data)}")
        time.sleep(3)
    sys.exit("Job timed out")

def post(args):
    """Create a TikTok carousel or video post.
    
    Usage:
      publer.py post --account-id ID --type photo --title "Title" --text "Caption" --media-ids id1,id2,id3 [--schedule ISO8601] [--auto-music] [--privacy PUBLIC_TO_EVERYONE]
    """
    h = headers()
    h["Content-Type"] = "application/json"

    media_ids = args.media_ids.split(",")
    
    if args.type == "photo":
        # Carousel
        media_arr = [{"id": mid.strip()} for mid in media_ids]
        network = {
            "type": "photo",
            "title": args.title or "",
            "text": args.text or "",
            "media": media_arr,
            "details": {
                "privacy": args.privacy,
                "comment": True,
                "auto_add_music": args.auto_music,
                "promotional": False,
                "paid": False,
            }
        }
    else:
        # Video
        media_arr = [{"id": media_ids[0].strip()}]
        network = {
            "type": "video",
            "text": args.text or "",
            "media": media_arr,
            "details": {
                "privacy": args.privacy,
                "comment": True,
                "duet": True,
                "stitch": True,
                "promotional": False,
                "paid": False,
            }
        }

    account = {"id": args.account_id}
    if args.schedule:
        account["scheduled_at"] = args.schedule
        endpoint = f"{BASE}/posts/schedule"
    else:
        endpoint = f"{BASE}/posts/schedule/publish"

    payload = {
        "bulk": {
            "state": "scheduled",
            "posts": [{
                "accounts": [account],
                "networks": {"tiktok": network}
            }]
        }
    }

    if args.dry_run:
        print(json.dumps(payload, indent=2))
        return

    r = requests.post(endpoint, headers=h, json=payload)
    r.raise_for_status()
    data = r.json()
    job_id = data.get("job_id")
    print(f"Job submitted: {job_id}")
    
    if not args.no_poll and job_id:
        result = poll_job(job_id, {k: v for k, v in h.items() if k != "Content-Type"})
        print(f"Job completed: {json.dumps(result, indent=2)}")

def job_status(args):
    """Check a job status."""
    h = headers()
    r = requests.get(f"{BASE}/job_status/{args.job_id}", headers=h)
    r.raise_for_status()
    print(json.dumps(r.json(), indent=2))

def main():
    p = argparse.ArgumentParser(description="Publer API client")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("accounts", help="List connected accounts")

    up = sub.add_parser("upload", help="Upload media files")
    up.add_argument("files", nargs="+", help="File paths to upload")

    pp = sub.add_parser("post", help="Create a TikTok post")
    pp.add_argument("--account-id", required=True)
    pp.add_argument("--type", choices=["photo", "video"], default="photo")
    pp.add_argument("--title", help="Carousel title (max 90 chars)")
    pp.add_argument("--text", help="Description/caption")
    pp.add_argument("--media-ids", required=True, help="Comma-separated media IDs")
    pp.add_argument("--schedule", help="ISO 8601 timestamp for scheduling")
    pp.add_argument("--privacy", default="PUBLIC_TO_EVERYONE")
    pp.add_argument("--auto-music", action="store_true", default=True)
    pp.add_argument("--no-poll", action="store_true")
    pp.add_argument("--dry-run", action="store_true", help="Print payload without sending")

    js = sub.add_parser("job-status", help="Check job status")
    js.add_argument("job_id")

    args = p.parse_args()
    {"accounts": accounts, "upload": upload, "post": post, "job-status": job_status}[args.cmd](args)

if __name__ == "__main__":
    main()
```

