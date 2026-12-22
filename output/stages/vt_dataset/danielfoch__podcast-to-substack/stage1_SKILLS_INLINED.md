---
name: podcast-to-substack
description: Publish podcast episodes from RSS + Notion to Substack with reliable Apple Podcasts embedding and image extraction, then generate LinkedIn-ready companion posts. Use when asked to run or improve podcast-to-substack workflows, fix Notion image fetch failures, prevent Substack embed-as-text issues, or cross-post episode summaries to LinkedIn.
---

# Podcast Substack + LinkedIn

Run this workflow when handling Realist podcast episode publishing.

## Inputs
- RSS feed URL
- Notion data source/database ID with episode scripts
- Notion API key (`NOTION_API_KEY` or `~/.config/notion/api_key`)
- Substack publish access

## Workflow
1. Fetch recent episodes:
```bash
python3 scripts/fetch_rss.py "$RSS_URL" 3
```
2. Fetch episode script + images from Notion (recursive block traversal, image downloads included):
```bash
python3 scripts/fetch_notion_episode.py "EPISODE_NUMBER"
```
3. Build Substack draft content from script text.
4. Publish with stable embed behavior using the playbook in `references/substack-embed-playbook.md`.
5. Generate LinkedIn post copy from the same content:
```bash
python3 scripts/render_linkedin_post.py --json-file episode.json
```
6. Post or queue the LinkedIn copy.

## Non-negotiable rules
- Do not use iframe code or markdown links for podcast embeds in Substack.
- Prefer duplicating the existing Substack draft template that already has a working embed block.
- If creating a fresh post, use `/embed` and confirm the player card renders before publishing.
- Use top-level Apple Podcasts show URL for reliable fallback.

## References
- Substack embed behavior: `references/substack-embed-playbook.md`
- LinkedIn formatting: `references/linkedin-playbook.md`

## [Additional Markdown]

### references/linkedin-playbook.md

# LinkedIn Playbook

## Objective
Repurpose each Substack post to LinkedIn with a concise, data-first summary and link back to Substack.

## Format
- 1-line hook
- 3 bullet points with concrete numbers
- Link to Substack post
- Optional Apple Podcasts link
- One discussion question
- 4-6 relevant hashtags

## Guardrails
- Keep under ~1,800 chars.
- Avoid overhype language.
- Use plain UTF-8 bullets or dashes.
- Mention source/report when quoting numbers.

### references/substack-embed-playbook.md

# Substack Embed Playbook

## Goal
Publish a post where the podcast player is an actual embed block, not plain link text.

## Rule 1: Never type Markdown embed code
Do not use iframe HTML or markdown links for the player.

## Rule 2: Use one of these two reliable methods

Method A (recommended): Duplicate the prepared Substack draft that already contains a working embed block.
- Open draft: `https://danielfoch.substack.com/publish/post/187957196`
- Duplicate it.
- Replace title/body content.
- Keep the existing embed block in place.

Method B: Insert a fresh embed block.
- In editor, add a new block (`+` menu or `/embed`).
- Paste the top-level Apple Podcasts show URL on its own.
- Press Enter and wait for unfurl.
- Confirm the block renders a player card (not plain URL text).

## URL to use for stable fallback
Use the show-level URL so it always plays the latest episode:
`https://podcasts.apple.com/ca/podcast/the-canadian-real-estate-investor/id1634197127`

## Verification checklist
- Player card is visible in editor before publish.
- URL is not inside a paragraph block.
- Publish preview still shows player card.
- Email distribution toggle is enabled.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "danielfoch",
  "slug": "podcast-to-substack",
  "displayName": "Podcast to Substack",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771089245861,
    "commit": "https://github.com/openclaw/skills/commit/d8a633f98bd8459a9df70737cc83241ccf69bba0"
  },
  "history": []
}
```

### scripts/fetch_notion_episode.py

```python
#!/usr/bin/env python3
"""Fetch a podcast episode page from Notion and export text + images.

- Resolves page by episode number/title from a Notion data source.
- Recursively traverses child blocks (handles nested lists/toggles/callouts).
- Extracts image URLs and downloads them immediately to local files.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

API = "https://api.notion.com/v1"
NOTION_VERSION = "2025-09-03"
USER_AGENT = "podcast-to-substack-notion-fetcher/1.0"


def env_api_key() -> str:
    key = os.getenv("NOTION_API_KEY", "").strip()
    if key:
        return key
    key_file = Path.home() / ".config" / "notion" / "api_key"
    if key_file.exists():
        return key_file.read_text(encoding="utf-8").strip()
    raise RuntimeError("Missing NOTION_API_KEY and ~/.config/notion/api_key")


def api_request(method: str, path: str, key: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    body = None
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url=f"{API}{path}",
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {key}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw)
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Notion API error {exc.code} on {path}: {details}") from exc


def find_title_property(schema: dict[str, Any]) -> str:
    for name, prop in schema.items():
        if isinstance(prop, dict) and prop.get("type") == "title":
            return name
    return "Name"


def candidate_episode_props(schema: dict[str, Any]) -> list[str]:
    names: list[str] = []
    for name, prop in schema.items():
        ptype = prop.get("type") if isinstance(prop, dict) else None
        lname = name.lower()
        if ptype in {"number", "rich_text", "title"} and ("episode" in lname or lname in {"ep", "ep #", "ep#"}):
            names.append(name)
    return names


def query_datasource(key: str, ds_id: str, query_text: str) -> dict[str, Any]:
    # Pull schema so we can construct a robust filter for this workspace.
    schema_resp = api_request("GET", f"/data_sources/{ds_id}", key)
    props = schema_resp.get("properties", {}) if isinstance(schema_resp, dict) else {}

    title_prop = find_title_property(props)
    ep_props = candidate_episode_props(props)

    filters: list[dict[str, Any]] = []
    if query_text.isdigit():
        filters.append({"property": title_prop, "title": {"contains": query_text}})
        for ep_name in ep_props:
            prop_type = props.get(ep_name, {}).get("type")
            if prop_type == "number":
                filters.append({"property": ep_name, "number": {"equals": int(query_text)}})
            elif prop_type == "rich_text":
                filters.append({"property": ep_name, "rich_text": {"contains": query_text}})
    else:
        filters.append({"property": title_prop, "title": {"contains": query_text}})

    payload: dict[str, Any] = {"page_size": 25}
    if filters:
        payload["filter"] = {"or": filters} if len(filters) > 1 else filters[0]

    return api_request("POST", f"/data_sources/{ds_id}/query", key, payload)


def score_page(page: dict[str, Any], query_text: str) -> tuple[int, str]:
    props = page.get("properties", {})
    title = "Untitled"
    for p in props.values():
        if isinstance(p, dict) and p.get("type") == "title":
            title = "".join(t.get("plain_text", "") for t in p.get("title", [])) or "Untitled"
            break

    s = 0
    q = query_text.lower().strip()
    t = title.lower()
    if q and q in t:
        s += 20
    if q.isdigit() and re.search(rf"(?:episode\s+)?#?{re.escape(q)}\b", t):
        s += 80

    for name, p in props.items():
        if not isinstance(p, dict):
            continue
        ptype = p.get("type")
        lname = name.lower()
        if "episode" not in lname and lname not in {"ep", "ep #", "ep#"}:
            continue
        if ptype == "number" and q.isdigit() and p.get("number") == int(q):
            s += 100
        elif ptype == "rich_text":
            txt = "".join(x.get("plain_text", "") for x in p.get("rich_text", []))
            if q and q in txt.lower():
                s += 50

    return s, title


def choose_page(results: list[dict[str, Any]], query_text: str) -> tuple[dict[str, Any], str]:
    if not results:
        raise RuntimeError("No matching page found in Notion data source")
    ranked = sorted(((score_page(p, query_text), p) for p in results), key=lambda x: x[0][0], reverse=True)
    top_score, top_title = ranked[0][0]
    if top_score <= 0:
        # Fall back to first result if scoring is weak.
        p = results[0]
        fallback_title = score_page(p, query_text)[1]
        return p, fallback_title
    return ranked[0][1], top_title


def list_children(key: str, block_id: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    cursor = None
    while True:
        qs = "?page_size=100"
        if cursor:
            qs += "&start_cursor=" + urllib.parse.quote(cursor)
        resp = api_request("GET", f"/blocks/{block_id}/children{qs}", key)
        results = resp.get("results", [])
        out.extend(results)
        if not resp.get("has_more"):
            break
        cursor = resp.get("next_cursor")
    return out


def walk_blocks_recursive(key: str, root_id: str) -> list[dict[str, Any]]:
    all_blocks: list[dict[str, Any]] = []

    def walk(parent_id: str) -> None:
        for block in list_children(key, parent_id):
            all_blocks.append(block)
            if block.get("has_children"):
                walk(block.get("id"))

    walk(root_id)
    return all_blocks


def rich_text_text(block: dict[str, Any], field: str) -> str:
    node = block.get(field, {})
    rich = node.get("rich_text", []) if isinstance(node, dict) else []
    return "".join(item.get("plain_text", "") for item in rich).strip()


def extract_script_text(blocks: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for b in blocks:
        btype = b.get("type")
        if btype == "paragraph":
            txt = rich_text_text(b, "paragraph")
        elif btype in {"heading_1", "heading_2", "heading_3"}:
            txt = rich_text_text(b, btype)
        elif btype == "bulleted_list_item":
            base = rich_text_text(b, "bulleted_list_item")
            txt = f"• {base}" if base else ""
        elif btype == "numbered_list_item":
            base = rich_text_text(b, "numbered_list_item")
            txt = f"- {base}" if base else ""
        elif btype == "quote":
            base = rich_text_text(b, "quote")
            txt = f"> {base}" if base else ""
        elif btype == "callout":
            txt = rich_text_text(b, "callout")
        elif btype == "toggle":
            txt = rich_text_text(b, "toggle")
        else:
            txt = ""
        if txt:
            lines.append(txt)
    return "\n".join(lines).strip()


def extract_image_urls(page: dict[str, Any], blocks: list[dict[str, Any]]) -> list[str]:
    urls: list[str] = []

    # 1) Inline image blocks.
    for b in blocks:
        if b.get("type") != "image":
            continue
        image = b.get("image", {})
        itype = image.get("type")
        if itype == "file":
            u = image.get("file", {}).get("url")
        elif itype == "external":
            u = image.get("external", {}).get("url")
        else:
            u = None
        if u:
            urls.append(u)

    # 2) Files properties on the page (covers thumbnail/cover-type properties).
    props = page.get("properties", {})
    for p in props.values():
        if not isinstance(p, dict) or p.get("type") != "files":
            continue
        for item in p.get("files", []):
            itype = item.get("type")
            if itype == "file":
                u = item.get("file", {}).get("url")
            elif itype == "external":
                u = item.get("external", {}).get("url")
            else:
                u = None
            if u:
                urls.append(u)

    # Deduplicate while preserving order.
    seen: set[str] = set()
    ordered: list[str] = []
    for u in urls:
        if u in seen:
            continue
        seen.add(u)
        ordered.append(u)
    return ordered


def infer_ext(url: str, content_type: str | None) -> str:
    if content_type:
        guessed = mimetypes.guess_extension(content_type.split(";")[0].strip())
        if guessed:
            return guessed
    parsed = urllib.parse.urlparse(url)
    path_ext = Path(parsed.path).suffix
    if path_ext:
        return path_ext
    return ".jpg"


def download_images(urls: list[str], out_dir: Path) -> list[str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    local_paths: list[str] = []
    for idx, u in enumerate(urls, start=1):
        req = urllib.request.Request(u, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                content = resp.read()
                ext = infer_ext(u, resp.headers.get("Content-Type"))
        except Exception as exc:  # pragma: no cover - best effort download
            print(f"warning: failed to download image {u}: {exc}", file=sys.stderr)
            continue
        out_path = out_dir / f"podcast-image-{idx:02d}{ext}"
        out_path.write_bytes(content)
        local_paths.append(str(out_path))
    return local_paths


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch episode content + images from Notion")
    parser.add_argument("query", help="Episode number or title keyword")
    parser.add_argument("--download-dir", default="/tmp/podcast-to-substack-images", help="Directory for downloaded images")
    parser.add_argument("--no-download", action="store_true", help="Skip downloading image URLs")
    args = parser.parse_args()

    try:
        key = env_api_key()
        ds_id = (os.getenv("NOTION_DATA_SOURCE_ID") or os.getenv("NOTION_DATABASE_ID") or "").strip()
        if not ds_id:
            raise RuntimeError("Set NOTION_DATA_SOURCE_ID or NOTION_DATABASE_ID")

        query_resp = query_datasource(key, ds_id, args.query)
        results = query_resp.get("results", [])
        page, title = choose_page(results, args.query)
        page_id = page.get("id")
        if not page_id:
            raise RuntimeError("Matched page missing id")

        blocks = walk_blocks_recursive(key, page_id)
        script = extract_script_text(blocks)
        image_urls = extract_image_urls(page, blocks)
        image_paths: list[str] = []
        if not args.no_download and image_urls:
            image_paths = download_images(image_urls, Path(args.download_dir) / str(page_id))

        out = {
            "page_id": page_id,
            "title": title,
            "script": script,
            "image_urls": image_urls,
            "image_paths": image_paths,
            "apple_podcasts_link": os.getenv(
                "APPLE_PODCASTS_URL",
                "https://podcasts.apple.com/ca/podcast/the-canadian-real-estate-investor/id1634197127",
            ),
        }
        print(json.dumps(out, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/fetch_rss.py

```python
#!/usr/bin/env python3
"""Fetch recent podcast episodes from an RSS feed."""

import sys
import json
import re
from datetime import datetime, timedelta, timezone

try:
    import feedparser
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "feedparser", "-q"])
    import feedparser


def extract_episode_number(title: str) -> str:
    """Extract episode number from title like 'Episode 123: ...' or '123 - ...'."""
    m = re.match(r"(?:Episode\s+)?#?(\d+)", title, re.IGNORECASE)
    return m.group(1) if m else ""


def fetch_episodes(rss_url: str, days_back: int = 7) -> list:
    feed = feedparser.parse(rss_url)
    cutoff = datetime.now(timezone.utc) - timedelta(days=days_back)
    episodes = []

    for entry in feed.entries:
        published = None
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            published = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
        elif hasattr(entry, "updated_parsed") and entry.updated_parsed:
            published = datetime(*entry.updated_parsed[:6], tzinfo=timezone.utc)

        if published and published < cutoff:
            continue

        title = entry.get("title", "")
        episodes.append({
            "title": title,
            "episode_number": extract_episode_number(title),
            "published": published.isoformat() if published else "",
            "link": entry.get("link", ""),
            "description": entry.get("summary", entry.get("description", "")),
        })

    return episodes


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: fetch_rss.py <RSS_URL> [days_back]", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    days = int(sys.argv[2]) if len(sys.argv) > 2 else 7

    result = fetch_episodes(url, days)
    print(json.dumps(result, indent=2))
```

### scripts/get_apple_podcast_link.sh

```shell
#!/usr/bin/env bash
# Output the Apple Podcasts URL for The Canadian Real Estate Investor podcast.
# Usage: get_apple_podcast_link.sh [episode_title]
# The episode title arg is accepted but unused — we always return the base show URL.

APPLE_PODCASTS_URL="${APPLE_PODCASTS_URL:-https://podcasts.apple.com/ca/podcast/the-canadian-real-estate-investor/id1634197127}"
echo "$APPLE_PODCASTS_URL"
```

### scripts/render_linkedin_post.py

```python
#!/usr/bin/env python3
"""Render a LinkedIn-ready post from episode metadata/body.

Input can be:
- --json-file with fields: title, body (or script), substack_url, apple_podcasts_link
- stdin JSON with same fields.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def first_sentence(text: str, fallback: str) -> str:
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return fallback
    m = re.split(r"(?<=[.!?])\s+", clean)
    return (m[0] if m else clean)[:240].strip()


def key_points(text: str, limit: int = 3) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", text).strip())
    points: list[str] = []
    for s in sentences:
        s = s.strip(" -•\t")
        if len(s) < 40:
            continue
        if not re.search(r"\d", s):
            continue
        points.append(s[:180].rstrip(" .") + ".")
        if len(points) >= limit:
            break
    if not points:
        points = [first_sentence(text, "New episode is live.")]
    return points


def hashtags(title: str) -> str:
    base = ["#RealEstate", "#CanadaHousing", "#CREI", "#Investing", "#Multifamily"]
    low = title.lower()
    if "rent" in low:
        base.append("#RentalMarket")
    if "vacanc" in low:
        base.append("#Vacancy")
    return " ".join(base[:6])


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--json-file")
    args = p.parse_args()

    if args.json_file:
        data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
    else:
        raw = sys.stdin.read().strip()
        data = json.loads(raw) if raw else {}

    title = str(data.get("title") or "New Podcast Episode").strip()
    body = str(data.get("body") or data.get("script") or "").strip()
    substack_url = str(data.get("substack_url") or "").strip()
    apple = str(data.get("apple_podcasts_link") or "").strip()

    hook = first_sentence(body, f"{title} is now live.")
    points = key_points(body, 3)

    lines: list[str] = []
    lines.append(f"🎙️ {title}")
    lines.append("")
    lines.append(hook)
    lines.append("")
    lines.append("What stood out:")
    for pt in points:
        lines.append(f"• {pt}")
    lines.append("")
    if substack_url:
        lines.append(f"Full breakdown on Substack: {substack_url}")
    if apple:
        lines.append(f"Listen on Apple Podcasts: {apple}")
    lines.append("")
    lines.append("What are you seeing in your market right now?")
    lines.append(hashtags(title))

    print("\n".join(lines).strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

