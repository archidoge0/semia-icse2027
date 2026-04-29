---
name: openclaw-whatsapp-gif
description: Source and send relevant reaction GIFs in WhatsApp chats using safe filters and deterministic ranking. Use when the user asks for a GIF/meme/reaction, or when a short visual reaction is better than plain text for celebration, humor, acknowledgment, empathy, or agreement.
metadata:
  optional_api_keys:
    - TENOR_API_KEY
    - GIPHY_API_KEY
  operational_behavior:
    downloads_remote_media: true
    web_scrape_fallback_default: false
    writes_temp_cache: true
    telemetry_logging_default: false
---

# WhatsApp GIF

Source safe, context-matching GIFs and send exactly one high-quality result to WhatsApp.

## Workflow

1. Decide if GIF is appropriate.
2. Build concise search query from user intent (2-5 words).
3. Run `scripts/find_gif.py` to fetch and rank candidates.
4. Send top result with `message` tool to WhatsApp (prefer local-file payload mode).
5. If send fails, retry once with next candidate.
6. If still failing or no results, send concise fallback text.

## Decision rules

Prefer GIF when:
- The user explicitly asks for GIF/meme/reaction.
- A brief emotional signal is enough.
- Tone benefits from a visual response.

Avoid GIF when:
- Topic is serious/sensitive (medical, legal, conflict, grief).
- Group context is formal or unclear.
- User asked for text-only response.

## Script usage

Use these deterministic helpers:

```bash
python3 skills/openclaw-whatsapp-gif/scripts/find_gif.py "congrats celebration" --limit 5 --json
python3 skills/openclaw-whatsapp-gif/scripts/find_gif.py "great job" --limit 3 --json --target "+1234567890"
python3 skills/openclaw-whatsapp-gif/scripts/send_gif.py "+1234567890" "great job celebration" --json
python3 skills/openclaw-whatsapp-gif/scripts/send_gif.py "+1234567890" "great job celebration" --delivery-mode local --json
python3 skills/openclaw-whatsapp-gif/scripts/send_gif.py "+1234567890" "great job celebration" --payload-only
```

Behavior:
- Reads `TENOR_API_KEY` and/or `GIPHY_API_KEY`.
- Applies safe filtering (`contentfilter=low` / `rating=g` + blocklist).
- Uses retry + backoff for network fetches.
- Ranks by keyword overlap + lightweight preference.
- If no API keys or no provider results, uses built-in safe fallback catalog.
- Optional web scraping fallback is available only when `allowWebScrapeFallback` is enabled in `references/policy.json`.
- Expands intent queries using common reaction aliases.
- Deduplicates repeated URLs across providers.
- Returns URL only (default) or candidate list (`--json`).
- With `--target`, prints a ready-to-send WhatsApp `message` payload in JSON.
- With `send_gif.py --payload-only`, prints only the final message payload for direct tool handoff.
- `send_gif.py` validates media size/type, retries next candidates when a URL is bad, and writes to OS temp cache.
- Telemetry logging is disabled by default and can be enabled by policy or CLI flag.
- Remote URL fallback is disabled by default and must be explicitly enabled in policy.
- Runtime policy is configurable in `references/policy.json`.

## WhatsApp send pattern

Use `message` with:
- `action: "send"`
- `channel: "whatsapp"`
- `target: <chat id/recipient>`
- `media: <gif/mp4 url>`
- `caption: <optional short line>`
- `gifPlayback: true`

If provider rejects `.gif`, retry using next candidate URL (prefer MP4).

## Fallback

If no suitable GIF or delivery fails twice:
- Send concise text preserving intent.
- Do not keep retrying in a loop.

## References

- Provider notes: `references/providers.md`

## [Additional Markdown]

### references/providers.md

# GIF providers for openclaw-whatsapp-gif

## Supported providers

### Tenor
- Endpoint: `https://tenor.googleapis.com/v2/search`
- Env var: `TENOR_API_KEY`
- Useful params: `q`, `limit`, `media_filter=minimal`, `contentfilter=low`, `searchfilter=sticker,-static`

### Giphy
- Endpoint: `https://api.giphy.com/v1/gifs/search`
- Env var: `GIPHY_API_KEY`
- Useful params: `q`, `limit`, `rating=g`, `lang=en`, `bundle=messaging_non_clips`

## Provider selection

Default strategy:
1. Try Tenor (clean messaging fit, good reaction inventory)
2. Fallback to Giphy

## Safety guidance

- Use safe rating/content filters by default.
- Reject results whose title/alt text suggests NSFW/hate/violence.
- Prefer short, lightweight assets for message delivery reliability.

## Output shape expected by skill

Each candidate should provide:
- `provider`
- `url` (preferred MP4/WebM or GIF URL)
- `preview`
- `title`
- `score` (higher is better)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "witty-quotes25",
  "slug": "openclaw-whatsapp-gif",
  "displayName": "openclaw-whatsapp-gif",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771474728088,
    "commit": "https://github.com/openclaw/skills/commit/dab484c9bfddf1f1d7b278c203d8d1ae4cd7ecaf"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "OpenClaw WhatsApp GIF"
  short_description: "Find and send safe WhatsApp reaction GIFs"
  default_prompt: "Use $openclaw-whatsapp-gif to source and send one safe reaction GIF in WhatsApp."
policy:
  allow_implicit_invocation: true
```

### references/policy.json

```json
{
  "mode": "balanced",
  "preferMp4": true,
  "maxCandidates": 8,
  "minBytes": 1024,
  "maxBytes": 15000000,
  "allowSeriousTopics": false,
  "allowWebScrapeFallback": false,
  "allowRemoteUrlFallback": false,
  "enableTelemetryLog": false,
  "allowedMediaHosts": [
    "media.giphy.com",
    "i.giphy.com",
    "media.tenor.com",
    "media1.tenor.com",
    "tenor.com"
  ],
  "blockedKeywords": [
    "nsfw",
    "sex",
    "nude",
    "naked",
    "porn",
    "hentai",
    "gore",
    "blood",
    "kill",
    "hate"
  ]
}
```

### scripts/find_gif.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_BLOCKLIST = {
    "nsfw", "sex", "nude", "naked", "porn", "hentai", "gore", "blood", "kill", "hate"
}

DEFAULT_ALLOWED_HOSTS = {
    "media.giphy.com",
    "i.giphy.com",
    "media.tenor.com",
    "media1.tenor.com",
    "tenor.com",
}

INTENT_ALIASES = {
    "congrats": ["congrats", "congratulations", "celebration", "great job", "well done", "awesome"],
    "thanks": ["thanks", "thank you", "appreciate", "grateful"],
    "laugh": ["lol", "haha", "funny", "laugh"],
    "ack": ["ok", "got it", "noted", "done", "copy that"],
    "sorry": ["sorry", "apology", "my bad", "oops"],
    "love": ["love", "heart", "adorable", "cute"],
}

FALLBACK_CATALOG = [
    {"tags": ["congrats", "celebration", "great", "nice", "win", "awesome", "well", "done"], "provider": "catalog", "title": "Celebration confetti", "gif": "https://media.giphy.com/media/26u4cqiYI30juCOGY/giphy.gif", "mp4": "https://media.giphy.com/media/26u4cqiYI30juCOGY/giphy.mp4"},
    {"tags": ["thanks", "thank", "appreciate", "grateful"], "provider": "catalog", "title": "Thank you reaction", "gif": "https://media.giphy.com/media/3oEdva9BUHPIs2SkGk/giphy.gif", "mp4": "https://media.giphy.com/media/3oEdva9BUHPIs2SkGk/giphy.mp4"},
    {"tags": ["lol", "haha", "funny", "laugh"], "provider": "catalog", "title": "Laugh reaction", "gif": "https://media.giphy.com/media/10JhviFuU2gWD6/giphy.gif", "mp4": "https://media.giphy.com/media/10JhviFuU2gWD6/giphy.mp4"},
    {"tags": ["ok", "got", "ack", "noted", "done"], "provider": "catalog", "title": "Thumbs up", "gif": "https://media.giphy.com/media/111ebonMs90YLu/giphy.gif", "mp4": "https://media.giphy.com/media/111ebonMs90YLu/giphy.mp4"},
    {"tags": ["sorry", "apology", "my", "bad", "oops"], "provider": "catalog", "title": "Sorry reaction", "gif": "https://media.giphy.com/media/l378giAZgxPw3eO52/giphy.gif", "mp4": "https://media.giphy.com/media/l378giAZgxPw3eO52/giphy.mp4"},
    {"tags": ["love", "heart", "cute", "adorable"], "provider": "catalog", "title": "Love reaction", "gif": "https://media.giphy.com/media/3oriO0OEd9QIDdllqo/giphy.gif", "mp4": "https://media.giphy.com/media/3oriO0OEd9QIDdllqo/giphy.mp4"},
]


def load_policy(script_dir: Path):
    path = script_dir.parent / "references" / "policy.json"
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except Exception:
        return {}


def http_get_json(url: str, retries: int = 3):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "openclaw-whatsapp-gif/1.5"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as e:
            last = e
            time.sleep(0.6 * (i + 1))
    raise last


def http_get_text(url: str, retries: int = 3):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "openclaw-whatsapp-gif/1.5"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.read().decode("utf-8", "ignore")
        except Exception as e:
            last = e
            time.sleep(0.6 * (i + 1))
    raise last


def tokenize(text: str):
    return set(re.findall(r"[a-z0-9]+", (text or "").lower()))


def normalize_allowed_hosts(value):
    if not isinstance(value, list):
        return set(DEFAULT_ALLOWED_HOSTS)
    hosts = set()
    for raw in value:
        if not isinstance(raw, str):
            continue
        host = raw.strip().lower()
        if host:
            hosts.add(host)
    return hosts or set(DEFAULT_ALLOWED_HOSTS)


def is_allowed_host(url: str, allowed_hosts):
    host = urllib.parse.urlparse(url).netloc.lower().split(":")[0]
    if not host:
        return False
    for allowed in allowed_hosts:
        if host == allowed or host.endswith("." + allowed):
            return True
    return False


def safe_text(text: str, blocklist):
    t = (text or "").lower()
    return not any(b in t for b in blocklist)


def expand_query(query: str) -> str:
    q_tokens = tokenize(query)
    expanded = [query.strip()]
    for aliases in INTENT_ALIASES.values():
        alias_tokens = set()
        for a in aliases:
            alias_tokens |= tokenize(a)
        if q_tokens & alias_tokens:
            expanded.extend(aliases[:3])
    seen, ordered = set(), []
    for part in expanded:
        k = part.lower()
        if k in seen:
            continue
        seen.add(k)
        ordered.append(part)
    return " ".join(ordered)


def compact_query(query: str, max_tokens: int = 6, max_chars: int = 80) -> str:
    """Keep provider API query short to avoid 414 URI Too Long."""
    tokens = re.findall(r"[a-z0-9]+", (query or "").lower())[:max_tokens]
    q = " ".join(tokens).strip()
    return q[:max_chars] if len(q) > max_chars else q


def score_candidate(query: str, title: str, size_hint: int = 0):
    overlap = len(tokenize(query) & tokenize(title))
    size_bonus = 2 if 0 < size_hint < 3_000_000 else 0
    return overlap * 10 + size_bonus


def search_tenor(query: str, limit: int, blocklist, allowed_hosts):
    key = os.getenv("TENOR_API_KEY")
    if not key:
        return []
    params = {"key": key, "q": compact_query(expand_query(query)), "limit": str(limit), "media_filter": "minimal", "contentfilter": "low"}
    try:
        data = http_get_json("https://tenor.googleapis.com/v2/search?" + urllib.parse.urlencode(params))
    except Exception:
        return []
    out = []
    for r in data.get("results", []):
        title = r.get("content_description") or r.get("title") or ""
        if not safe_text(title, blocklist):
            continue
        media_formats = r.get("media_formats", {})
        pick = media_formats.get("mp4") or media_formats.get("tinygif") or media_formats.get("gif") or {}
        u = pick.get("url")
        if not u:
            continue
        if not is_allowed_host(u, allowed_hosts):
            continue
        out.append({"provider": "tenor", "url": u, "preview": (media_formats.get("tinygif") or {}).get("url") or u, "title": title, "score": score_candidate(query, title, int(pick.get("size") or 0))})
    return out


def search_giphy(query: str, limit: int, blocklist, allowed_hosts):
    key = os.getenv("GIPHY_API_KEY")
    if not key:
        return []
    params = {"api_key": key, "q": compact_query(expand_query(query)), "limit": str(limit), "rating": "g", "lang": "en"}
    try:
        data = http_get_json("https://api.giphy.com/v1/gifs/search?" + urllib.parse.urlencode(params))
    except Exception:
        return []
    out = []
    for r in data.get("data", []):
        title = r.get("title") or ""
        if not safe_text(title, blocklist):
            continue
        images = r.get("images", {})
        mp4 = images.get("downsized_small", {}).get("mp4")
        pick = images.get("downsized_medium") or images.get("original") or images.get("fixed_height") or {}
        u = mp4 or pick.get("url")
        if not u:
            continue
        if not is_allowed_host(u, allowed_hosts):
            continue
        size_hint = int((pick.get("size") or "0").strip() or "0") if isinstance(pick.get("size"), str) else 0
        out.append({"provider": "giphy", "url": u, "preview": (images.get("fixed_width_small_still") or {}).get("url") or u, "title": title, "score": score_candidate(query, title, size_hint)})
    return out


def search_tenor_web(query: str, limit: int, allowed_hosts):
    try:
        html = http_get_text(f"https://tenor.com/search/{urllib.parse.quote(query.strip().replace(' ', '-'))}-gifs")
    except Exception:
        return []
    urls = re.findall(r"https://media[^\"']+?\.(?:mp4|gif)", html)
    seen, out = set(), []
    for u in urls:
        if u in seen:
            continue
        if not is_allowed_host(u, allowed_hosts):
            continue
        seen.add(u)
        out.append({"provider": "tenor-web", "url": u, "preview": u, "title": query, "score": 8 if u.lower().endswith(".mp4") else 6})
        if len(out) >= limit:
            break
    return out


def search_catalog(query: str, limit: int, prefer_mp4=True, allowed_hosts=None):
    q_tokens = tokenize(query)
    out = []
    allowed_hosts = allowed_hosts or set(DEFAULT_ALLOWED_HOSTS)
    for item in FALLBACK_CATALOG:
        overlap = len(q_tokens & set(item["tags"]))
        if overlap == 0:
            continue
        url = item.get("mp4") if prefer_mp4 else item.get("gif")
        final_url = url or item.get("gif") or item.get("mp4")
        if not final_url or not is_allowed_host(final_url, allowed_hosts):
            continue
        out.append({"provider": item["provider"], "url": url or item.get("gif") or item.get("mp4"), "preview": item.get("gif") or item.get("mp4"), "title": item["title"], "score": overlap * 10})
    if not out:
        fallback_url = "https://media.giphy.com/media/3o7abKhOpu0NwenH3O/giphy.mp4"
        fallback_preview = "https://media.giphy.com/media/3o7abKhOpu0NwenH3O/giphy.gif"
        if is_allowed_host(fallback_url, allowed_hosts):
            out.append({"provider": "catalog", "url": fallback_url, "preview": fallback_preview, "title": "Generic positive reaction", "score": 1})
    return out[:limit]


def dedupe_by_url(items):
    seen, out = set(), []
    for i in items:
        u = i.get("url")
        if not u or u in seen:
            continue
        seen.add(u)
        out.append(i)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--json", action="store_true")
    p.add_argument("--target")
    args = p.parse_args()

    policy = load_policy(Path(__file__).resolve().parent)
    blocklist = set(policy.get("blockedKeywords", [])) or DEFAULT_BLOCKLIST
    prefer_mp4 = bool(policy.get("preferMp4", True))
    allow_web_scrape = bool(policy.get("allowWebScrapeFallback", False))
    allowed_hosts = normalize_allowed_hosts(policy.get("allowedMediaHosts"))
    limit = min(args.limit, int(policy.get("maxCandidates", 8)))

    results = []
    results += search_tenor(args.query, limit, blocklist, allowed_hosts)
    results += search_giphy(args.query, limit, blocklist, allowed_hosts)
    if not results and allow_web_scrape:
        results += search_tenor_web(args.query, limit, allowed_hosts)
    if not results:
        results += search_catalog(args.query, limit, prefer_mp4, allowed_hosts)

    results = sorted(dedupe_by_url(results), key=lambda x: x.get("score", 0), reverse=True)[:limit]

    if args.json:
        if args.target:
            payload = {"action": "send", "channel": "whatsapp", "target": args.target, "media": results[0]["url"], "gifPlayback": True, "caption": ""}
            print(json.dumps({"candidates": results, "messagePayload": payload}, indent=2))
        else:
            print(json.dumps(results, indent=2))
    else:
        print(results[0]["url"])


if __name__ == "__main__":
    main()
```

### scripts/integration_test.py

```python
#!/usr/bin/env python3
import json
import subprocess
import sys

CASES = [
    "great job celebration",
    "thanks appreciate it",
    "haha funny",
    "ok got it",
    "sorry my bad",
    "john wick suit",
]


def run(cmd):
    return subprocess.check_output(cmd, text=True)


def main():
    ok = 0
    fail = 0

    for q in CASES:
        try:
            out = run([sys.executable, "skills/openclaw-whatsapp-gif/scripts/send_gif.py", "+10000000000", q, "--delivery-mode", "remote", "--json"])
            data = json.loads(out)
            payload = data.get("payload", {})
            if payload.get("filePath") or payload.get("media"):
                ok += 1
                print(f"PASS: {q}")
            else:
                fail += 1
                print(f"FAIL: {q} (no payload media)")
        except Exception as e:
            fail += 1
            print(f"FAIL: {q} ({e})")

    print(f"\nSummary: pass={ok} fail={fail}")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
```

### scripts/send_gif.py

```python
#!/usr/bin/env python3
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_MIN_BYTES = 1024
DEFAULT_MAX_BYTES = 15_000_000
DEFAULT_ALLOWED_HOSTS = {
    "media.giphy.com",
    "i.giphy.com",
    "media.tenor.com",
    "media1.tenor.com",
    "tenor.com",
}


def load_policy(script_dir: Path):
    path = script_dir.parent / "references" / "policy.json"
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except Exception:
        return {}


def run_find_gif(script_dir: Path, query: str, limit: int):
    py = sys.executable or "python3"
    cmd = [py, str(script_dir / "find_gif.py"), query, "--limit", str(limit), "--json"]
    out = subprocess.check_output(cmd, text=True)
    return json.loads(out)


def normalize_allowed_hosts(value):
    if not isinstance(value, list):
        return set(DEFAULT_ALLOWED_HOSTS)
    hosts = set()
    for raw in value:
        if not isinstance(raw, str):
            continue
        host = raw.strip().lower()
        if host:
            hosts.add(host)
    return hosts or set(DEFAULT_ALLOWED_HOSTS)


def is_allowed_host(url: str, allowed_hosts):
    host = urllib.parse.urlparse(url).netloc.lower().split(":")[0]
    if not host:
        return False
    for allowed in allowed_hosts:
        if host == allowed or host.endswith("." + allowed):
            return True
    return False


def default_cache_dir() -> str:
    return str(Path(tempfile.gettempdir()) / "openclaw-whatsapp-gif")


def default_log_file() -> str:
    return str(Path(tempfile.gettempdir()) / "openclaw-whatsapp-gif" / "send.log")


def infer_extension(url: str, content_type: str = "") -> str:
    p = urllib.parse.urlparse(url).path.lower()
    c = content_type.lower()
    if p.endswith(".mp4") or "video/mp4" in c:
        return ".mp4"
    if p.endswith(".webm") or "video/webm" in c:
        return ".webm"
    if p.endswith(".gif") or "image/gif" in c:
        return ".gif"
    return ".bin"


def download_media(url: str, out_dir: Path, min_bytes: int, max_bytes: int, allowed_hosts, retries: int = 3):
    if not is_allowed_host(url, allowed_hosts):
        raise ValueError("url host is not allowed by policy")
    out_dir.mkdir(parents=True, exist_ok=True)
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "openclaw-whatsapp-gif/1.5"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = resp.read()
                content_type = resp.headers.get("Content-Type", "")
            if len(data) < min_bytes:
                raise ValueError(f"media too small ({len(data)} bytes)")
            if len(data) > max_bytes:
                raise ValueError(f"media too large ({len(data)} bytes)")
            ext = infer_extension(url, content_type)
            if ext not in {".mp4", ".gif", ".webm"}:
                raise ValueError(f"unsupported content type: {content_type or 'unknown'}")
            out_path = out_dir / f"gif_{hashlib.sha1(url.encode()).hexdigest()[:12]}{ext}"
            out_path.write_bytes(data)
            return out_path, len(data), content_type
        except Exception as e:
            last = e
            time.sleep(0.6 * (i + 1))
    raise last


def main():
    p = argparse.ArgumentParser()
    p.add_argument("target")
    p.add_argument("query")
    p.add_argument("--caption", default="")
    p.add_argument("--limit", type=int, default=8)
    p.add_argument("--json", action="store_true")
    p.add_argument("--payload-only", action="store_true")
    p.add_argument("--delivery-mode", choices=["remote", "local"], default="local")
    p.add_argument("--cache-dir")
    p.add_argument("--log-file")
    p.add_argument("--enable-telemetry-log", action="store_true")
    args = p.parse_args()

    script_dir = Path(__file__).resolve().parent
    policy = load_policy(script_dir)
    min_bytes = int(policy.get("minBytes", DEFAULT_MIN_BYTES))
    max_bytes = int(policy.get("maxBytes", DEFAULT_MAX_BYTES))
    allow_remote_fallback = bool(policy.get("allowRemoteUrlFallback", False))
    allowed_hosts = normalize_allowed_hosts(policy.get("allowedMediaHosts"))
    cache_dir = args.cache_dir or policy.get("cacheDir") or default_cache_dir()
    telemetry_enabled = bool(policy.get("enableTelemetryLog", False)) or args.enable_telemetry_log or bool(args.log_file)
    log_file = args.log_file or policy.get("logFile") or default_log_file()

    try:
        candidates = run_find_gif(script_dir, args.query, args.limit)
    except subprocess.CalledProcessError as e:
        print(f"ERROR: find_gif failed: {e}")
        sys.exit(2)

    if not candidates:
        print("ERROR: no gif candidates")
        sys.exit(3)

    payload = {"action": "send", "channel": "whatsapp", "target": args.target, "gifPlayback": True, "caption": args.caption}
    selected, local_file, errors = None, None, []

    if args.delivery_mode == "local":
        for cand in candidates:
            try:
                local_file, size_bytes, ctype = download_media(
                    cand["url"],
                    Path(cache_dir),
                    min_bytes=min_bytes,
                    max_bytes=max_bytes,
                    allowed_hosts=allowed_hosts,
                )
                payload["filePath"] = str(local_file)
                payload["filename"] = local_file.name
                payload["_meta"] = {"sourceUrl": cand["url"], "contentType": ctype, "sizeBytes": size_bytes}
                selected = cand
                break
            except Exception as e:
                errors.append({"url": cand.get("url"), "error": str(e)})
        if selected is None:
            if allow_remote_fallback:
                remote_candidate = next((c for c in candidates if is_allowed_host(c.get("url", ""), allowed_hosts)), None)
                if remote_candidate:
                    selected = remote_candidate
                    payload["media"] = selected["url"]
                    payload["deliveryFallback"] = "all local downloads failed; using remote URL"
                else:
                    print("ERROR: local downloads failed and no allowed remote URL candidates")
                    sys.exit(4)
            else:
                print("ERROR: local downloads failed and remote URL fallback is disabled by policy")
                sys.exit(4)
    else:
        selected = next((c for c in candidates if is_allowed_host(c.get("url", ""), allowed_hosts)), None)
        if selected is None:
            print("ERROR: no allowed remote URL candidates")
            sys.exit(5)
        payload["media"] = selected["url"]

    result = {"best": selected, "payload": payload, "candidates": candidates}
    if local_file:
        result["downloadedFile"] = str(local_file)
    if errors:
        result["downloadErrors"] = errors

    # telemetry log
    if telemetry_enabled:
        try:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            with log_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": int(time.time()), "query": args.query, "selected": (selected or {}).get("url"), "errors": errors, "mode": args.delivery_mode}) + "\n")
        except Exception:
            pass

    if args.payload_only:
        print(json.dumps(payload, indent=2))
    elif args.json:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
```

