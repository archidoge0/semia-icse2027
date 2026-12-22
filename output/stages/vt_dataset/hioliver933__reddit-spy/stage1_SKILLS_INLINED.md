---
name: reddit-spy
description: Stealth Reddit intelligence -- browse, read, and analyze any subreddit without getting blocked. Multi-layer fallback (OAuth API -> Stealth HTTP -> Browser Stealth -> PullPush archive).
---

# Reddit Spy -- Stealth Subreddit Intelligence

Browse any target subreddit, read full posts, analyze strategies, and extract competitive intelligence -- all without getting blocked by Reddit.

**Entry point:**

```bash
python3 /root/.openclaw/skills/reddit-spy/scripts/reddit_spy.py <command> [options]
```

All commands output JSON to stdout. Logs go to stderr.

---

## Setup

**Tor (primary, already running):**
Tor provides real-time Reddit access from any IP. It's running on this VPS as a systemd service.

```bash
# Verify Tor is running
systemctl status tor@default

# If stopped, start it
systemctl start tor@default
```

**Optional: Reddit OAuth (even more reliable):**
If you have Reddit API access, set these env vars for 60 req/min:

```bash
export REDDIT_CLIENT_ID="your-app-client-id"
export REDDIT_CLIENT_SECRET="your-app-secret"
export REDDIT_USERNAME="your-reddit-username"
export REDDIT_PASSWORD="your-reddit-password"
```

**Optional: Proxy:**
```bash
export REDDIT_PROXY_URL="http://user:pass@proxy:port"
```

---

## Fetching Layers (Cascade Order)

| Layer | Method | Speed | Data | Status |
|-------|--------|-------|------|--------|
| 1. OAuth API | Reddit API v2 | Fast | Full real-time | Optional (needs API key) |
| 2. **Tor** | SOCKS5 via Tor exit nodes | Fast | **Full real-time** | **ACTIVE -- primary layer** |
| 3. Stealth HTTP | old.reddit.com direct | Fast | Full real-time | Blocked on VPS IPs |
| 4. Browser Stealth | Playwright | Slow | Full real-time | Blocked on VPS IPs |
| 5. PullPush | Archive API | Fast | Historical (may lag) | Always works |

Each command tries layers in order, falls through on failure. Layer health is cached for 1 hour. Tor auto-rotates circuits (new IP) on rate limits.

---

## Commands

### `spy` -- Comprehensive Subreddit Intelligence

Full scan: about info + top posts + strategy analysis in one pass.

```bash
python3 .../reddit_spy.py spy --subreddit IndieHackers --sort top --timeframe week --limit 25
```

| Param | Default | Values |
|-------|---------|--------|
| `--subreddit` | (required) | Subreddit name without r/ |
| `--sort` | top | hot, new, top, rising |
| `--timeframe` | week | hour, day, week, month, year, all |
| `--limit` | 25 | Max posts to analyze |

**Returns:** about metrics, posts fetched, content type breakdown, hook patterns, timing analysis, top 5 posts, actionable recommendations.

### `deep-read` -- Full Post Deep Dive

Read complete post body + all nested comments with statistics.

```bash
python3 .../reddit_spy.py deep-read --url "https://www.reddit.com/r/.../comments/..." --depth 8
```

**Returns:** full post, flattened comment list (author, body, score, depth, is_op), comment stats.

### `bulk-scan` -- Multi-Subreddit Sweep

Scan multiple subreddits in one run with comparison.

```bash
python3 .../reddit_spy.py bulk-scan --subreddits "IndieHackers,SaaS,Entrepreneur" --timeframe all --limit 20
```

**Returns:** per-subreddit strategy analysis + cross-sub comparison (ranked by subscribers and engagement).

### `strategy` -- Strategy Pattern Extraction

Extract what content strategies work best in a subreddit.

```bash
python3 .../reddit_spy.py strategy --subreddit SaaS --sort top --timeframe month --limit 50
```

**Returns:** content types ranked, hook patterns ranked, best posting hours/days, top 5 posts, recommendations.

### `search` -- Keyword Search

Search within a subreddit for specific topics.

```bash
python3 .../reddit_spy.py search --subreddit IndieHackers --query "growth strategy" --sort top --timeframe month
```

### `user-intel` -- User Profile Analysis

Analyze a Reddit user's posting patterns across subreddits.

```bash
python3 .../reddit_spy.py user-intel --username some_user --limit 25
```

**Returns:** total posts, subreddit distribution, content patterns, hook analysis.

### `health-check` -- Test Layers

Test which fetching layers are currently working.

```bash
python3 .../reddit_spy.py health-check --test-sub python
```

---

## Radar's Intelligence Workflow

### Step 1: Health check
```bash
python3 .../reddit_spy.py health-check
```
Verify which layers are operational before starting analysis.

### Step 2: Bulk scan targets
```bash
python3 .../reddit_spy.py bulk-scan --subreddits "IndieHackers,SaaS,Entrepreneur,Automation" --timeframe week --limit 25
```

### Step 3: Deep-dive top posts
Pick high-scoring posts from Step 2 and read full content + comments:
```bash
python3 .../reddit_spy.py deep-read --url "https://reddit.com/r/.../comments/..."
```

### Step 4: Profile top contributors
```bash
python3 .../reddit_spy.py user-intel --username top_poster
```

### Step 5: Search for topic gaps
```bash
python3 .../reddit_spy.py search --subreddit IndieHackers --query "automation" --sort top
```

---

## Strategy Analysis Output

The `spy`, `bulk-scan`, and `strategy` commands return:

- **content_types**: question, how-to, tip, showcase, list, discussion, link -- with avg score/comments per type
- **hook_patterns**: question, number, bracket, emotional, personal, neutral -- with engagement metrics
- **timing_by_hour**: UTC hours ranked by avg score
- **timing_by_day**: days of week ranked by avg score
- **top_5_posts**: highest scoring with title, score, and type classification
- **recommendations**: actionable insights (best type, hook, time, day)

## Safety & Limits

- **Read-only**: never posts, comments, votes, or interacts
- **Rate limited**: jittered 3-8s delays between requests
- **OAuth**: respects Reddit API 60 req/min limit
- **PullPush**: historical archive, data may lag weeks/months behind real-time

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hioliver933",
  "slug": "reddit-spy",
  "displayName": "Reddit Spy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771635840390,
    "commit": "https://github.com/openclaw/skills/commit/20cb67cef3084b4e6f3e7999a6ecfabdd6335e2b"
  },
  "history": []
}
```

### requirements.txt

```text
requests>=2.31.0
playwright-stealth>=1.0.6
playwright>=1.40.0
curl_cffi>=0.14.0
```

### scripts/lib/__init__.py

```python
```

### scripts/lib/browser_stealth.py

```python
"""Browser-based stealth fetcher using Playwright + playwright-stealth.

Bypasses Reddit's bot detection with realistic browser fingerprints,
randomized viewports, and cookie persistence.
"""

import json
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from .ua_pool import get_random_ua, get_random_viewport
from .rate_limiter import wait, mark

BASE_URL = "https://old.reddit.com"
CACHE_DIR = Path.home() / ".openclaw" / ".reddit-spy-cache"
COOKIE_DIR = CACHE_DIR / "browser-cookies"
BROWSER_TIMEOUT = 30000

try:
    from playwright.sync_api import sync_playwright
    from playwright_stealth import Stealth
    STEALTH_AVAILABLE = True
except ImportError:
    STEALTH_AVAILABLE = False


def _ensure_cookie_dir() -> None:
    COOKIE_DIR.mkdir(parents=True, exist_ok=True)


def _cookie_path() -> Path:
    _ensure_cookie_dir()
    return COOKIE_DIR / "state.json"


def is_available() -> bool:
    return STEALTH_AVAILABLE


def _extract_json_from_page(page: Any, url: str) -> Dict[str, Any]:
    content = page.content()
    body = page.locator("body").inner_text()
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        if "<html" in content[:200].lower():
            raise ValueError(f"Reddit served HTML instead of JSON: {url}")
        raise ValueError(f"Could not parse JSON from: {url}")


def fetch_json(path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    if not STEALTH_AVAILABLE:
        raise RuntimeError("playwright-stealth not installed. Run: pip install playwright-stealth playwright && playwright install chromium")

    url = _build_url(path, params)
    wait("browser.reddit.com")

    with Stealth().use_sync(sync_playwright()) as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-setuid-sandbox"])
        context = _create_context(browser)
        page = context.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=BROWSER_TIMEOUT)
            mark("browser.reddit.com")
            result = _extract_json_from_page(page, url)
            context.storage_state(path=str(_cookie_path()))
            return result
        finally:
            browser.close()


def _build_url(path: str, params: Optional[Dict[str, Any]]) -> str:
    url = f"{BASE_URL}{path}"
    if params:
        query = "&".join(f"{k}={v}" for k, v in params.items())
        url = f"{url}?{query}"
    return url


def _create_context(browser: Any) -> Any:
    viewport = get_random_viewport()
    cookie_file = _cookie_path()
    if cookie_file.exists():
        return browser.new_context(
            storage_state=str(cookie_file),
            user_agent=get_random_ua(),
            viewport=viewport,
        )
    return browser.new_context(user_agent=get_random_ua(), viewport=viewport)


def _extract_children(data: Dict) -> List[Dict]:
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]


def fetch_about(subreddit: str) -> Dict[str, Any]:
    data = fetch_json(f"/r/{subreddit}/about.json")
    return data.get("data", data)


def fetch_posts(subreddit: str, sort: str = "hot", timeframe: str = "week", limit: int = 25) -> List[Dict]:
    params = {"limit": min(limit, 100), "t": timeframe, "raw_json": 1}
    return _extract_children(fetch_json(f"/r/{subreddit}/{sort}.json", params))


def fetch_comments_raw(post_url: str, depth: int = 8, limit: int = 200) -> Any:
    path = post_url.rstrip("/")
    if "reddit.com" in path:
        path = path.split("reddit.com")[1]
    if not path.endswith(".json"):
        path = f"{path}/.json"
    return fetch_json(path, {"depth": depth, "limit": limit, "raw_json": 1})
```

### scripts/lib/cascade_fetcher.py

```python
"""Multi-layer cascade fetcher: OAuth -> Tor -> Stealth HTTP -> Browser -> PullPush.

Tries each layer in order, falling through on failure.
Caches which layers are working to skip known-broken ones for 1 hour.
"""

import sys
import time
from typing import Any, Dict, List, Optional

from . import reddit_auth
from . import tor_client
from . import stealth_http
from . import browser_stealth
from . import pullpush_client

LAYER_CACHE_TTL = 3600
_layer_failures: Dict[str, float] = {}


def _is_healthy(name: str) -> bool:
    failed_at = _layer_failures.get(name)
    if failed_at is None:
        return True
    return (time.time() - failed_at) > LAYER_CACHE_TTL


def _mark_failed(name: str) -> None:
    _layer_failures[name] = time.time()


def _mark_ok(name: str) -> None:
    _layer_failures.pop(name, None)


def _log(msg: str) -> None:
    print(f"[cascade] {msg}", file=sys.stderr)


def _try_layer(name: str, module: Any, fn_name: str, *args: Any, **kw: Any) -> Optional[Any]:
    if not _is_healthy(name):
        return None
    fn = getattr(module, fn_name, None)
    if fn is None:
        return None
    try:
        result = fn(*args, **kw)
        _mark_ok(name)
        _log(f"{name}/{fn_name} OK")
        return result
    except Exception as e:
        _mark_failed(name)
        _log(f"{name}/{fn_name} failed: {e}")
        return None


def _build_layer_chain(fn_name: str) -> List[tuple]:
    chain = []
    if reddit_auth.is_configured():
        oauth_fn = _OAUTH_MAP.get(fn_name, fn_name)
        chain.append(("oauth", reddit_auth, oauth_fn))
    if tor_client.is_available():
        chain.append(("tor", tor_client, fn_name))
    chain.append(("stealth_http", stealth_http, fn_name))
    if browser_stealth.is_available():
        chain.append(("browser", browser_stealth, fn_name))
    pp_fn = _PULLPUSH_MAP.get(fn_name)
    if pp_fn:
        chain.append(("pullpush", pullpush_client, pp_fn))
    return chain


def _cascade(fn_name: str, *args: Any, **kw: Any) -> Any:
    chain = _build_layer_chain(fn_name)
    for name, module, mapped_fn in chain:
        result = _try_layer(name, module, mapped_fn, *args, **kw)
        if result is not None:
            return result
    raise RuntimeError(f"All layers failed for {fn_name}({args})")


_OAUTH_MAP = {
    "fetch_about": "fetch_about",
    "fetch_posts": "fetch_posts",
    "fetch_comments_raw": "fetch_comments",
    "search_posts": "search",
    "fetch_user_posts": "fetch_user",
}

_PULLPUSH_MAP = {
    "fetch_posts": "fetch_posts",
    "search_posts": "search_posts",
    "fetch_user_posts": "fetch_user_posts",
}


def fetch_about(subreddit: str) -> Dict[str, Any]:
    return _cascade("fetch_about", subreddit)


def fetch_posts(subreddit: str, sort: str = "hot", timeframe: str = "week", limit: int = 25) -> List[Dict]:
    return _cascade("fetch_posts", subreddit, sort, timeframe, limit)


def fetch_comments_raw(post_url: str, depth: int = 8, limit: int = 200) -> Any:
    return _cascade("fetch_comments_raw", post_url, depth, limit)


def search_posts(subreddit: str, query: str, sort: str = "relevance", timeframe: str = "all", limit: int = 25) -> List[Dict]:
    return _cascade("search_posts", subreddit, query, sort, timeframe, limit)


def fetch_user_posts(username: str, limit: int = 25) -> List[Dict]:
    return _cascade("fetch_user_posts", username, limit)


def health_check() -> Dict[str, Any]:
    return {
        "oauth": {"configured": reddit_auth.is_configured(), "healthy": _is_healthy("oauth")},
        "tor": {"available": tor_client.is_available(), "healthy": _is_healthy("tor")},
        "stealth_http": {"healthy": _is_healthy("stealth_http")},
        "browser": {"available": browser_stealth.is_available(), "healthy": _is_healthy("browser")},
        "pullpush": {"available": True, "healthy": _is_healthy("pullpush")},
    }
```

### scripts/lib/deep_reader.py

```python
"""Deep post and comment reader with nested tree flattening."""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from . import cascade_fetcher


def _normalize_post(raw: Dict) -> Dict[str, Any]:
    return {
        "title": raw.get("title", ""),
        "author": raw.get("author", "[deleted]"),
        "subreddit": raw.get("subreddit", ""),
        "score": raw.get("score", 0),
        "upvote_ratio": raw.get("upvote_ratio", 0),
        "num_comments": raw.get("num_comments", 0),
        "created_utc": _format_ts(raw.get("created_utc", 0)),
        "url": raw.get("url", ""),
        "permalink": f"https://reddit.com{raw.get('permalink', '')}",
        "selftext": raw.get("selftext", ""),
        "link_flair_text": raw.get("link_flair_text"),
        "is_self": raw.get("is_self", True),
        "domain": raw.get("domain", ""),
        "over_18": raw.get("over_18", False),
    }


def _format_ts(ts: Any) -> str:
    if not ts:
        return ""
    try:
        return datetime.fromtimestamp(float(ts), tz=timezone.utc).isoformat()
    except (ValueError, TypeError, OSError):
        return str(ts)


def _flatten_comments(node: Any, depth: int = 0, max_depth: int = 10) -> List[Dict]:
    if depth > max_depth or not isinstance(node, dict):
        return []
    kind = node.get("kind", "")
    data = node.get("data", node)
    if kind == "Listing":
        results: List[Dict] = []
        for child in data.get("children", []):
            results.extend(_flatten_comments(child, depth, max_depth))
        return results
    if kind == "more":
        return []
    comment = _extract_comment(data, depth)
    results = [comment] if comment else []
    replies = data.get("replies")
    if isinstance(replies, dict):
        results.extend(_flatten_comments(replies, depth + 1, max_depth))
    return results


def _extract_comment(data: Dict, depth: int) -> Optional[Dict]:
    body = data.get("body", "")
    if not body or body == "[deleted]" or body == "[removed]":
        return None
    return {
        "author": data.get("author", "[deleted]"),
        "body": body,
        "score": data.get("score", 0),
        "depth": depth,
        "created_utc": _format_ts(data.get("created_utc", 0)),
        "is_op": data.get("is_submitter", False),
    }


def _comment_stats(comments: List[Dict]) -> Dict[str, Any]:
    if not comments:
        return {"total": 0}
    authors = {c["author"] for c in comments}
    scores = [c["score"] for c in comments]
    return {
        "total": len(comments),
        "unique_authors": len(authors),
        "avg_score": round(sum(scores) / len(scores), 1),
        "max_score": max(scores),
        "max_depth": max(c["depth"] for c in comments),
    }


def deep_read(post_url: str, comment_depth: int = 8, comment_limit: int = 200) -> Dict[str, Any]:
    raw = cascade_fetcher.fetch_comments_raw(post_url, comment_depth, comment_limit)
    if isinstance(raw, list) and len(raw) >= 2:
        post_data = raw[0].get("data", {}).get("children", [{}])[0].get("data", {})
        comments_raw = raw[1]
    elif isinstance(raw, dict):
        post_data = raw
        comments_raw = {}
    else:
        raise ValueError(f"Unexpected response format from {post_url}")

    post = _normalize_post(post_data)
    comments = _flatten_comments(comments_raw)
    stats = _comment_stats(comments)
    return {"post": post, "comments": comments, "comment_stats": stats}


def read_top_posts(subreddit: str, sort: str = "top", timeframe: str = "week", limit: int = 10) -> List[Dict]:
    raw_posts = cascade_fetcher.fetch_posts(subreddit, sort, timeframe, limit)
    return [_normalize_post(p) for p in raw_posts]
```

### scripts/lib/pullpush_client.py

```python
"""PullPush API client for historical Reddit data access.

PullPush archives Reddit data and is accessible from any IP.
Data may lag behind real-time by weeks/months but provides
rich historical analysis for strategy extraction.
"""

import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

import requests

BASE_URL = "https://api.pullpush.io/reddit"
REQUEST_TIMEOUT = 20
MIN_DELAY = 1.5
_last_request: float = 0.0


def _wait() -> None:
    global _last_request
    elapsed = time.monotonic() - _last_request
    if elapsed < MIN_DELAY:
        time.sleep(MIN_DELAY - elapsed)


def _mark() -> None:
    global _last_request
    _last_request = time.monotonic()


def _get(endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
    _wait()
    resp = requests.get(
        f"{BASE_URL}{endpoint}",
        params=params,
        headers={"User-Agent": "OpenClawRadar/1.0"},
        timeout=REQUEST_TIMEOUT,
    )
    _mark()
    resp.raise_for_status()
    return resp.json()


def _format_ts(ts: Any) -> str:
    if not ts:
        return ""
    try:
        return datetime.fromtimestamp(float(ts), tz=timezone.utc).isoformat()
    except (ValueError, TypeError, OSError):
        return str(ts)


def _normalize_post(raw: Dict) -> Dict[str, Any]:
    return {
        "title": raw.get("title", ""),
        "author": raw.get("author", "[deleted]"),
        "subreddit": raw.get("subreddit", ""),
        "score": raw.get("score", 0),
        "num_comments": raw.get("num_comments", 0),
        "created_utc": _format_ts(raw.get("created_utc", 0)),
        "url": raw.get("url", ""),
        "permalink": f"https://reddit.com{raw.get('permalink', '')}",
        "selftext": raw.get("selftext", ""),
        "link_flair_text": raw.get("link_flair_text"),
        "is_self": raw.get("is_self", True),
        "domain": raw.get("domain", ""),
        "upvote_ratio": raw.get("upvote_ratio", 0),
        "data_source": "pullpush",
    }


def _map_sort(sort: str) -> str:
    return "created_utc" if sort in ("new", "rising") else "score"


def _timeframe_to_epoch(timeframe: str) -> Optional[int]:
    import time as _time
    mapping = {"hour": 3600, "day": 86400, "week": 604800, "month": 2592000, "year": 31536000}
    seconds = mapping.get(timeframe)
    if seconds is None:
        return None
    return int(_time.time()) - seconds


def fetch_posts(
    subreddit: str, sort: str = "hot",
    timeframe: str = "week", limit: int = 25,
) -> List[Dict]:
    params: Dict[str, Any] = {
        "subreddit": subreddit,
        "size": min(limit, 100),
        "sort": "desc",
        "sort_type": _map_sort(sort),
    }
    after = _timeframe_to_epoch(timeframe)
    if after:
        params["after"] = after
    data = _get("/search/submission/", params)
    return [_normalize_post(p) for p in data.get("data", [])]


def search_posts(
    subreddit: str, query: str,
    sort: str = "relevance", timeframe: str = "all",
    limit: int = 25,
) -> List[Dict]:
    params: Dict[str, Any] = {
        "subreddit": subreddit,
        "q": query,
        "size": min(limit, 100),
        "sort": "desc",
        "sort_type": _map_sort(sort),
    }
    after = _timeframe_to_epoch(timeframe)
    if after:
        params["after"] = after
    data = _get("/search/submission/", params)
    return [_normalize_post(p) for p in data.get("data", [])]


def fetch_comments(
    subreddit: str, limit: int = 25,
    sort_type: str = "score",
) -> List[Dict]:
    params = {
        "subreddit": subreddit,
        "size": min(limit, 100),
        "sort": "desc",
        "sort_type": sort_type,
    }
    data = _get("/search/comment/", params)
    return [_normalize_comment(c) for c in data.get("data", [])]


def _normalize_comment(raw: Dict) -> Dict[str, Any]:
    return {
        "author": raw.get("author", "[deleted]"),
        "body": raw.get("body", ""),
        "score": raw.get("score", 0),
        "subreddit": raw.get("subreddit", ""),
        "created_utc": _format_ts(raw.get("created_utc", 0)),
        "permalink": raw.get("permalink", ""),
        "data_source": "pullpush",
    }


def fetch_user_posts(username: str, limit: int = 25) -> List[Dict]:
    params = {"author": username, "size": min(limit, 100), "sort": "desc", "sort_type": "score"}
    data = _get("/search/submission/", params)
    return [_normalize_post(p) for p in data.get("data", [])]


def is_available() -> bool:
    try:
        resp = requests.get(
            f"{BASE_URL}/search/submission/",
            params={"subreddit": "python", "size": 1},
            timeout=5,
        )
        return resp.status_code == 200
    except Exception:
        return False
```

### scripts/lib/rate_limiter.py

```python
"""Smart rate limiting with random jitter to mimic human browsing patterns."""

import random
import time
from typing import Dict

MIN_DELAY = 3.0
MAX_DELAY = 8.0
BURST_EXTRA = 4.0
_DOMAIN_OVERRIDES = {"tor.reddit.com": (6.0, 12.0)}

_last_request: Dict[str, float] = {}
_request_count: Dict[str, int] = {}


def _jittered_delay(domain: str) -> float:
    count = _request_count.get(domain, 0)
    lo, hi = _DOMAIN_OVERRIDES.get(domain, (MIN_DELAY, MAX_DELAY))
    base = random.uniform(lo, hi)
    if count > 5:
        base += random.uniform(0, BURST_EXTRA)
    return base


def wait(domain: str = "reddit") -> None:
    now = time.monotonic()
    last = _last_request.get(domain, 0.0)
    elapsed = now - last
    delay = _jittered_delay(domain)
    if elapsed < delay:
        time.sleep(delay - elapsed)


def mark(domain: str = "reddit") -> None:
    _last_request[domain] = time.monotonic()
    _request_count[domain] = _request_count.get(domain, 0) + 1


def get_count(domain: str = "reddit") -> int:
    return _request_count.get(domain, 0)


def reset(domain: str = "reddit") -> None:
    _last_request.pop(domain, None)
    _request_count.pop(domain, None)
```

### scripts/lib/reddit_auth.py

```python
"""Reddit OAuth2 'script' app authentication for maximum reliability.

When configured, this gives 60 requests/minute with zero IP blocking.
Requires: REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USERNAME, REDDIT_PASSWORD.
"""

import os
import time
from typing import Any, Dict, List, Optional, Tuple

import requests

TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
API_BASE = "https://oauth.reddit.com"

_token: Optional[str] = None
_token_expires: float = 0.0


def _get_credentials() -> Optional[Tuple[str, str, str, str]]:
    vals = [os.getenv(k) for k in (
        "REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET",
        "REDDIT_USERNAME", "REDDIT_PASSWORD",
    )]
    return (vals[0], vals[1], vals[2], vals[3]) if all(vals) else None


def _build_ua(username: str) -> str:
    return f"OpenClawRadar/1.0 (by /u/{username})"


def _authenticate(creds: Tuple[str, str, str, str]) -> str:
    global _token, _token_expires
    client_id, client_secret, username, password = creds
    resp = requests.post(
        TOKEN_URL,
        auth=(client_id, client_secret),
        data={"grant_type": "password", "username": username, "password": password},
        headers={"User-Agent": _build_ua(username)},
        timeout=15,
    )
    resp.raise_for_status()
    data = resp.json()
    if "error" in data:
        raise RuntimeError(f"OAuth error: {data}")
    _token = data["access_token"]
    _token_expires = time.time() + data.get("expires_in", 3600) - 60
    return _token


def get_token() -> Optional[str]:
    global _token, _token_expires
    creds = _get_credentials()
    if creds is None:
        return None
    if _token and time.time() < _token_expires:
        return _token
    return _authenticate(creds)


def is_configured() -> bool:
    return _get_credentials() is not None


def _headers() -> Dict[str, str]:
    creds = _get_credentials()
    token = get_token()
    username = creds[2] if creds else "unknown"
    return {"Authorization": f"Bearer {token}", "User-Agent": _build_ua(username)}


def fetch_oauth(path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    resp = requests.get(f"{API_BASE}{path}", headers=_headers(), params=params, timeout=15)
    resp.raise_for_status()
    return resp.json()


def fetch_posts(subreddit: str, sort: str = "hot", timeframe: str = "week", limit: int = 25) -> List[Dict]:
    params = {"limit": min(limit, 100), "t": timeframe, "raw_json": 1}
    data = fetch_oauth(f"/r/{subreddit}/{sort}", params)
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]


def fetch_about(subreddit: str) -> Dict[str, Any]:
    data = fetch_oauth(f"/r/{subreddit}/about")
    return data.get("data", data)


def fetch_comments(permalink: str, depth: int = 8, limit: int = 200) -> Dict[str, Any]:
    params = {"depth": depth, "limit": limit, "raw_json": 1}
    return fetch_oauth(permalink, params)


def search(subreddit: str, query: str, sort: str = "relevance", timeframe: str = "all", limit: int = 25) -> List[Dict]:
    params = {"q": query, "sort": sort, "t": timeframe, "limit": limit, "restrict_sr": "on", "raw_json": 1}
    data = fetch_oauth(f"/r/{subreddit}/search", params)
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]


def fetch_user(username: str, limit: int = 25) -> List[Dict]:
    params = {"limit": limit, "raw_json": 1}
    data = fetch_oauth(f"/user/{username}/submitted", params)
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]
```

### scripts/lib/stealth_http.py

```python
"""Stealth HTTP client targeting old.reddit.com JSON endpoints.

Uses persistent sessions, rotating user agents, realistic headers,
and optional proxy support to avoid Reddit's bot detection.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

import requests

from .ua_pool import get_session_ua
from .rate_limiter import wait, mark

BASE_URL = "https://old.reddit.com"
CACHE_DIR = Path.home() / ".openclaw" / ".reddit-spy-cache"
COOKIE_FILE = CACHE_DIR / "cookies.json"
REQUEST_TIMEOUT = 20

_session: Optional[requests.Session] = None


def _ensure_cache_dir() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)


def _build_headers() -> Dict[str, str]:
    return {
        "User-Agent": get_session_ua(),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "DNT": "1",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "Cache-Control": "max-age=0",
    }


def _load_cookies(session: requests.Session) -> None:
    if not COOKIE_FILE.exists():
        return
    try:
        for name, value in json.loads(COOKIE_FILE.read_text()).items():
            session.cookies.set(name, value)
    except Exception:
        pass


def _save_cookies(session: requests.Session) -> None:
    _ensure_cache_dir()
    cookies = {c.name: c.value for c in session.cookies}
    COOKIE_FILE.write_text(json.dumps(cookies))


def _apply_proxy(session: requests.Session) -> None:
    proxy = os.getenv("REDDIT_PROXY_URL")
    if proxy:
        session.proxies = {"http": proxy, "https": proxy}


def get_session() -> requests.Session:
    global _session
    if _session is not None:
        return _session
    _session = requests.Session()
    _session.headers.update(_build_headers())
    _apply_proxy(_session)
    _load_cookies(_session)
    return _session


def fetch_json(path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    session = get_session()
    url = f"{BASE_URL}{path}"
    wait("old.reddit.com")
    resp = session.get(url, params=params, timeout=REQUEST_TIMEOUT)
    mark("old.reddit.com")
    _save_cookies(session)
    if resp.status_code == 403:
        raise PermissionError(f"403 blocked: {url}")
    if resp.status_code == 429:
        raise ConnectionError(f"429 rate limited: {url}")
    resp.raise_for_status()
    return resp.json()


def _extract_children(data: Dict) -> List[Dict]:
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]


def fetch_about(subreddit: str) -> Dict[str, Any]:
    data = fetch_json(f"/r/{subreddit}/about.json")
    return data.get("data", data)


def fetch_posts(subreddit: str, sort: str = "hot", timeframe: str = "week", limit: int = 25) -> List[Dict]:
    params = {"limit": min(limit, 100), "t": timeframe, "raw_json": 1}
    return _extract_children(fetch_json(f"/r/{subreddit}/{sort}.json", params))


def fetch_comments_raw(post_url: str, depth: int = 8, limit: int = 200) -> Any:
    path = _extract_path(post_url)
    if not path.endswith(".json"):
        path = path.rstrip("/") + "/.json"
    return fetch_json(path, {"depth": depth, "limit": limit, "raw_json": 1})


def _extract_path(url: str) -> str:
    url = url.strip()
    if url.startswith("/"):
        return url
    for domain in ("old.reddit.com", "www.reddit.com", "reddit.com"):
        if domain in url:
            return url.split(domain)[1]
    return url


def search_posts(subreddit: str, query: str, sort: str = "relevance", timeframe: str = "all", limit: int = 25) -> List[Dict]:
    params = {"q": query, "sort": sort, "t": timeframe, "limit": limit, "restrict_sr": "on", "raw_json": 1}
    return _extract_children(fetch_json(f"/r/{subreddit}/search.json", params))


def fetch_user_posts(username: str, limit: int = 25) -> List[Dict]:
    params = {"limit": limit, "raw_json": 1}
    return _extract_children(fetch_json(f"/user/{username}/submitted.json", params))
```

### scripts/lib/strategy_extractor.py

```python
"""Extract content strategies and patterns from subreddit posts.

Analyzes title hooks, content types, timing, engagement patterns,
and generates actionable strategy recommendations.
"""

import re
from collections import Counter
from datetime import datetime, timezone
from typing import Any, Dict, List, Tuple


def _classify_post_type(post: Dict) -> str:
    title = post.get("title", "").lower()
    is_self = post.get("is_self", True)
    if not is_self:
        return "link"
    if "?" in title:
        return "question"
    if any(w in title for w in ("how to", "how i", "guide", "tutorial", "step")):
        return "how-to"
    if any(w in title for w in ("tip", "advice", "lesson", "learned")):
        return "tip"
    if any(w in title for w in ("launched", "built", "shipping", "show", "introducing")):
        return "showcase"
    if re.search(r"\d+", title):
        return "list"
    return "discussion"


def _classify_hook(title: str) -> List[str]:
    hooks: List[str] = []
    if title.strip().endswith("?"):
        hooks.append("question")
    if re.search(r"\d+", title):
        hooks.append("number")
    if re.search(r"\[.*?\]|\(.*?\)", title):
        hooks.append("bracket")
    emotional = ("amazing", "insane", "shocking", "mistake", "fail", "success", "finally", "secret")
    if any(w in title.lower() for w in emotional):
        hooks.append("emotional")
    if any(w in title.lower() for w in ("i ", "my ", "i'm", "i've")):
        hooks.append("personal")
    return hooks if hooks else ["neutral"]


def _hour_from_post(post: Dict) -> int:
    ts = post.get("created_utc", "")
    try:
        dt = datetime.fromisoformat(str(ts))
        return dt.hour
    except (ValueError, TypeError):
        return -1


def _day_from_post(post: Dict) -> str:
    ts = post.get("created_utc", "")
    try:
        dt = datetime.fromisoformat(str(ts))
        return dt.strftime("%A")
    except (ValueError, TypeError):
        return "unknown"


def _engagement_by_group(posts: List[Dict], key_fn) -> Dict[str, Dict]:
    groups: Dict[str, List[Dict]] = {}
    for p in posts:
        key = key_fn(p)
        if isinstance(key, list):
            for k in key:
                groups.setdefault(k, []).append(p)
        else:
            groups.setdefault(str(key), []).append(p)
    return {k: _summarize_group(v) for k, v in groups.items()}


def _summarize_group(posts: List[Dict]) -> Dict[str, Any]:
    scores = [p.get("score", 0) for p in posts]
    comments = [p.get("num_comments", 0) for p in posts]
    return {
        "count": len(posts),
        "avg_score": round(sum(scores) / len(scores), 1) if scores else 0,
        "avg_comments": round(sum(comments) / len(comments), 1) if comments else 0,
        "max_score": max(scores) if scores else 0,
    }


def extract_strategy(posts: List[Dict]) -> Dict[str, Any]:
    if not posts:
        return {"error": "no posts to analyze"}
    by_type = _engagement_by_group(posts, _classify_post_type)
    by_hook = _engagement_by_group(posts, lambda p: _classify_hook(p.get("title", "")))
    by_hour = _engagement_by_group(posts, _hour_from_post)
    by_day = _engagement_by_group(posts, _day_from_post)
    top_5 = sorted(posts, key=lambda p: p.get("score", 0), reverse=True)[:5]
    recommendations = _build_recommendations(by_type, by_hook, by_hour, by_day, top_5)
    return {
        "total_posts_analyzed": len(posts),
        "content_types": by_type,
        "hook_patterns": by_hook,
        "timing_by_hour": by_hour,
        "timing_by_day": by_day,
        "top_5_posts": [{"title": p["title"], "score": p.get("score", 0), "type": _classify_post_type(p)} for p in top_5],
        "recommendations": recommendations,
    }


def _best_from_group(group: Dict[str, Dict], metric: str = "avg_score") -> str:
    if not group:
        return "unknown"
    return max(group.items(), key=lambda x: x[1].get(metric, 0))[0]


def _build_recommendations(by_type, by_hook, by_hour, by_day, top_posts) -> List[str]:
    recs: List[str] = []
    best_type = _best_from_group(by_type)
    recs.append(f"Best content type: '{best_type}' posts get highest avg score")
    best_hook = _best_from_group(by_hook)
    recs.append(f"Best hook pattern: '{best_hook}' titles drive most engagement")
    valid_hours = {k: v for k, v in by_hour.items() if k != "-1"}
    best_hour = _best_from_group(valid_hours) if valid_hours else "unknown"
    recs.append(f"Best posting hour (UTC): {best_hour}:00")
    valid_days = {k: v for k, v in by_day.items() if k != "unknown"}
    best_day = _best_from_group(valid_days) if valid_days else "unknown"
    recs.append(f"Best posting day: {best_day}")
    if top_posts:
        top_types = Counter(_classify_post_type(p) for p in top_posts)
        dominant = top_types.most_common(1)[0][0]
        recs.append(f"Top 5 posts are mostly '{dominant}' type")
    return recs
```

### scripts/lib/subreddit_scanner.py

```python
"""Comprehensive subreddit intelligence scanning.

Combines about info, top posts, and strategy extraction into
full intelligence reports for single or multiple subreddits.
"""

import sys
from typing import Any, Dict, List

from . import cascade_fetcher
from .deep_reader import read_top_posts
from .strategy_extractor import extract_strategy


def _log(msg: str) -> None:
    print(f"[scanner] {msg}", file=sys.stderr)


def _safe_fetch_about(subreddit: str) -> Dict[str, Any]:
    try:
        return cascade_fetcher.fetch_about(subreddit)
    except Exception as e:
        _log(f"fetch_about({subreddit}) failed: {e}")
        return {"error": str(e)}


def _format_about(raw: Dict) -> Dict[str, Any]:
    if "error" in raw:
        return raw
    return {
        "name": raw.get("display_name", raw.get("subreddit", "")),
        "title": raw.get("title", ""),
        "subscribers": raw.get("subscribers", 0),
        "active_users": raw.get("accounts_active", raw.get("active_user_count", 0)),
        "description": raw.get("public_description", "")[:200],
        "created_utc": raw.get("created_utc", ""),
    }


def scan_subreddit(
    subreddit: str, sort: str = "top",
    timeframe: str = "week", limit: int = 25,
) -> Dict[str, Any]:
    _log(f"Scanning r/{subreddit} ({sort}/{timeframe}, limit={limit})")
    about = _format_about(_safe_fetch_about(subreddit))
    _log(f"r/{subreddit}: about fetched")
    posts = read_top_posts(subreddit, sort, timeframe, limit)
    _log(f"r/{subreddit}: {len(posts)} posts fetched")
    strategy = extract_strategy(posts)
    return {
        "subreddit": subreddit,
        "about": about,
        "posts_fetched": len(posts),
        "strategy": strategy,
        "data_source": "cascade",
    }


def bulk_scan(
    subreddits: List[str], sort: str = "top",
    timeframe: str = "week", limit: int = 25,
) -> Dict[str, Any]:
    results: Dict[str, Any] = {}
    for sub in subreddits:
        try:
            results[sub] = scan_subreddit(sub, sort, timeframe, limit)
        except Exception as e:
            _log(f"r/{sub} scan failed: {e}")
            results[sub] = {"subreddit": sub, "error": str(e)}
    return {"subreddits": results, "comparison": _compare_results(results)}


def _compare_results(results: Dict[str, Dict]) -> Dict[str, Any]:
    valid = {k: v for k, v in results.items() if "error" not in v}
    if len(valid) < 2:
        return {"note": "Need 2+ successful scans for comparison"}
    return {
        "by_subscribers": _rank_by_field(valid, ["about", "subscribers"]),
        "by_engagement": _rank_by_engagement(valid),
    }


def _rank_by_field(results: Dict[str, Dict], path: List[str]) -> List[Dict]:
    items: List[Dict] = []
    for name, data in results.items():
        val = data
        for key in path:
            val = val.get(key, {}) if isinstance(val, dict) else {}
        items.append({"subreddit": name, "value": val if not isinstance(val, dict) else 0})
    return sorted(items, key=lambda x: x["value"], reverse=True)


def _rank_by_engagement(results: Dict[str, Dict]) -> List[Dict]:
    items: List[Dict] = []
    for name, data in results.items():
        types = data.get("strategy", {}).get("content_types", {})
        avg_scores = [v.get("avg_score", 0) for v in types.values()]
        avg = round(sum(avg_scores) / len(avg_scores), 1) if avg_scores else 0
        items.append({"subreddit": name, "avg_score_across_types": avg})
    return sorted(items, key=lambda x: x["avg_score_across_types"], reverse=True)
```

### scripts/lib/tor_client.py

```python
"""Tor-based Reddit client with circuit rotation on rate limits.

Routes through Tor SOCKS5 proxy for non-blacklisted IPs.
Automatically rotates circuits (new exit node) on 429 responses.
"""

import os
import time
from typing import Any, Dict, List, Optional

import requests

from .ua_pool import get_session_ua, reset_session_ua
from .rate_limiter import wait, mark

BASE_URLS = ["https://old.reddit.com", "https://www.reddit.com"]
TOR_PROXY = "socks5h://127.0.0.1:9050"
TOR_CONTROL_PORT = 9051
TOR_CONTROL_PASS = os.getenv("TOR_CONTROL_PASS", "openclaw_tor")
REQUEST_TIMEOUT = 25
CIRCUIT_COOLDOWN = 6
MAX_RETRIES = 2

_session: Optional[requests.Session] = None


def _is_tor_running() -> bool:
    import socket
    try:
        s = socket.create_connection(("127.0.0.1", 9050), timeout=2)
        s.close()
        return True
    except (OSError, ConnectionRefusedError):
        return False


def is_available() -> bool:
    return _is_tor_running()


def _rotate_circuit() -> None:
    try:
        from stem import Signal
        from stem.control import Controller
        with Controller.from_port(port=TOR_CONTROL_PORT) as c:
            c.authenticate(password=TOR_CONTROL_PASS)
            c.signal(Signal.NEWNYM)
        time.sleep(CIRCUIT_COOLDOWN)
    except Exception:
        time.sleep(CIRCUIT_COOLDOWN)


def _build_session() -> requests.Session:
    s = requests.Session()
    s.proxies = {"http": TOR_PROXY, "https": TOR_PROXY}
    s.headers.update({
        "User-Agent": get_session_ua(),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "DNT": "1",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
    })
    return s


def _get_session() -> requests.Session:
    global _session
    if _session is None:
        _session = _build_session()
    return _session


def _reset_session() -> None:
    global _session
    reset_session_ua()
    _session = _build_session()


def fetch_json(path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    for attempt in range(MAX_RETRIES + 1):
        session = _get_session()
        base = BASE_URLS[attempt % len(BASE_URLS)]
        wait("tor.reddit.com")
        try:
            resp = session.get(f"{base}{path}", params=params, timeout=REQUEST_TIMEOUT)
        except requests.exceptions.ConnectionError:
            if attempt < MAX_RETRIES:
                _rotate_circuit()
                _reset_session()
                continue
            raise
        mark("tor.reddit.com")
        if resp.status_code in (429, 403) and attempt < MAX_RETRIES:
            _rotate_circuit()
            _reset_session()
            continue
        if resp.status_code == 404 and attempt < MAX_RETRIES:
            continue
        resp.raise_for_status()
        return resp.json()
    return {}


def _extract_children(data: Dict) -> List[Dict]:
    return [c.get("data", c) for c in data.get("data", {}).get("children", [])]


def fetch_about(subreddit: str) -> Dict[str, Any]:
    data = fetch_json(f"/r/{subreddit}/about.json")
    return data.get("data", data)


def fetch_posts(subreddit: str, sort: str = "hot", timeframe: str = "week", limit: int = 25) -> List[Dict]:
    params = {"limit": min(limit, 100), "t": timeframe, "raw_json": 1}
    return _extract_children(fetch_json(f"/r/{subreddit}/{sort}.json", params))


def fetch_comments_raw(post_url: str, depth: int = 8, limit: int = 200) -> Any:
    path = _extract_path(post_url)
    if not path.endswith(".json"):
        path = path.rstrip("/") + "/.json"
    return fetch_json(path, {"depth": depth, "limit": limit, "raw_json": 1})


def _extract_path(url: str) -> str:
    url = url.strip()
    if url.startswith("/"):
        return url
    for domain in ("old.reddit.com", "www.reddit.com", "reddit.com"):
        if domain in url:
            return url.split(domain)[1]
    return url


def search_posts(subreddit: str, query: str, sort: str = "relevance", timeframe: str = "all", limit: int = 25) -> List[Dict]:
    params = {"q": query, "sort": sort, "t": timeframe, "limit": limit, "restrict_sr": "on", "raw_json": 1}
    return _extract_children(fetch_json(f"/r/{subreddit}/search.json", params))


def fetch_user_posts(username: str, limit: int = 25) -> List[Dict]:
    params = {"limit": limit, "raw_json": 1}
    return _extract_children(fetch_json(f"/user/{username}/submitted.json", params))
```

### scripts/lib/ua_pool.py

```python
"""Pool of real browser User-Agent strings with session-stable rotation."""

import random
from typing import Optional

_POOL = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:123.0) Gecko/20100101 Firefox/123.0",
    "Mozilla/5.0 (X11; Linux x86_64; rv:123.0) Gecko/20100101 Firefox/123.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Safari/605.1.15",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:122.0) Gecko/20100101 Firefox/122.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
]

_VIEWPORTS = [
    {"width": 1920, "height": 1080},
    {"width": 1536, "height": 864},
    {"width": 1440, "height": 900},
    {"width": 1366, "height": 768},
    {"width": 2560, "height": 1440},
    {"width": 1680, "height": 1050},
]

_session_ua: Optional[str] = None


def get_random_ua() -> str:
    return random.choice(_POOL)


def get_session_ua() -> str:
    global _session_ua
    if _session_ua is None:
        _session_ua = random.choice(_POOL)
    return _session_ua


def reset_session_ua() -> None:
    global _session_ua
    _session_ua = None


def get_random_viewport() -> dict:
    return random.choice(_VIEWPORTS).copy()
```

### scripts/reddit_spy.py

```python
#!/usr/bin/env python3
"""Reddit Spy -- Stealth subreddit intelligence tool for Radar agent.

Usage:
    python3 reddit_spy.py <command> [options]

Commands:
    spy             Comprehensive single-subreddit intelligence scan
    deep-read       Full post + all comments deep dive
    bulk-scan       Multi-subreddit sweep
    strategy        Extract strategy patterns from a subreddit
    search          Search within a subreddit
    user-intel      Analyze a Reddit user's posting patterns
    health-check    Test which fetching layers are working
"""

import argparse
import json
import sys
from typing import Any, Dict

from lib import cascade_fetcher
from lib.deep_reader import deep_read, read_top_posts
from lib.strategy_extractor import extract_strategy
from lib.subreddit_scanner import scan_subreddit, bulk_scan


def _output(payload: Dict[str, Any]) -> int:
    print(json.dumps(payload, indent=2, default=str))
    return 0


def _error(code: str, message: str) -> int:
    print(json.dumps({"error": code, "message": message}, indent=2))
    return 1


def handle_spy(args: argparse.Namespace) -> int:
    try:
        result = scan_subreddit(args.subreddit, args.sort, args.timeframe, args.limit)
        return _output(result)
    except Exception as e:
        return _error("spy-failed", str(e))


def handle_deep_read(args: argparse.Namespace) -> int:
    try:
        result = deep_read(args.url, args.depth, args.comment_limit)
        return _output(result)
    except Exception as e:
        return _error("deep-read-failed", str(e))


def handle_bulk_scan(args: argparse.Namespace) -> int:
    subs = [s.strip() for s in args.subreddits.split(",") if s.strip()]
    if len(subs) < 1:
        return _error("no-subreddits", "Provide comma-separated subreddit names")
    try:
        result = bulk_scan(subs, args.sort, args.timeframe, args.limit)
        return _output(result)
    except Exception as e:
        return _error("bulk-scan-failed", str(e))


def handle_strategy(args: argparse.Namespace) -> int:
    try:
        posts = read_top_posts(args.subreddit, args.sort, args.timeframe, args.limit)
        result = extract_strategy(posts)
        result["subreddit"] = args.subreddit
        return _output(result)
    except Exception as e:
        return _error("strategy-failed", str(e))


def handle_search(args: argparse.Namespace) -> int:
    try:
        results = cascade_fetcher.search_posts(
            args.subreddit, args.query, args.sort, args.timeframe, args.limit,
        )
        return _output({"subreddit": args.subreddit, "query": args.query, "results": results})
    except Exception as e:
        return _error("search-failed", str(e))


def handle_user_intel(args: argparse.Namespace) -> int:
    try:
        posts = cascade_fetcher.fetch_user_posts(args.username, args.limit)
        strategy = extract_strategy(posts)
        subs = {}
        for p in posts:
            sub = p.get("subreddit", "unknown")
            subs[sub] = subs.get(sub, 0) + 1
        return _output({
            "username": args.username,
            "total_posts": len(posts),
            "subreddits": subs,
            "patterns": strategy,
        })
    except Exception as e:
        return _error("user-intel-failed", str(e))


def handle_health_check(args: argparse.Namespace) -> int:
    result = cascade_fetcher.health_check()
    test_sub = args.test_sub or "python"
    tests = [("oauth", _test_oauth), ("tor", _test_tor), ("stealth_http", _test_http), ("browser", _test_browser), ("pullpush", _test_pullpush)]
    for layer_name, fn in tests:
        result[layer_name]["test"] = fn(test_sub)
    return _output(result)


def _test_oauth(sub: str) -> str:
    from lib import reddit_auth
    if not reddit_auth.is_configured():
        return "skipped (not configured)"
    try:
        reddit_auth.fetch_about(sub)
        return "OK"
    except Exception as e:
        return f"FAIL: {e}"


def _test_tor(sub: str) -> str:
    from lib import tor_client
    if not tor_client.is_available():
        return "skipped (tor not running)"
    try:
        data = tor_client.fetch_about(sub)
        subs = data.get("subscribers", "?")
        return f"OK (subscribers: {subs})"
    except Exception as e:
        return f"FAIL: {e}"


def _test_http(sub: str) -> str:
    from lib import stealth_http
    try:
        stealth_http.fetch_about(sub)
        return "OK"
    except Exception as e:
        return f"FAIL: {e}"


def _test_browser(sub: str) -> str:
    from lib import browser_stealth
    if not browser_stealth.is_available():
        return "skipped (not installed)"
    try:
        browser_stealth.fetch_about(sub)
        return "OK"
    except Exception as e:
        return f"FAIL: {e}"


def _test_pullpush(sub: str) -> str:
    from lib import pullpush_client
    try:
        posts = pullpush_client.fetch_posts(sub, limit=1)
        return f"OK ({len(posts)} posts)"
    except Exception as e:
        return f"FAIL: {e}"


def _add_commands(subparsers: argparse._SubParsersAction) -> None:
    spy = subparsers.add_parser("spy", help="Comprehensive subreddit intelligence scan")
    spy.add_argument("--subreddit", required=True)
    spy.add_argument("--sort", default="top", choices=["hot", "new", "top", "rising"])
    spy.add_argument("--timeframe", default="week", choices=["hour", "day", "week", "month", "year", "all"])
    spy.add_argument("--limit", type=int, default=25)

    dr = subparsers.add_parser("deep-read", help="Full post + comments deep dive")
    dr.add_argument("--url", required=True)
    dr.add_argument("--depth", type=int, default=8)
    dr.add_argument("--comment-limit", type=int, default=200)

    bs = subparsers.add_parser("bulk-scan", help="Multi-subreddit intelligence sweep")
    bs.add_argument("--subreddits", required=True, help="Comma-separated names")
    bs.add_argument("--sort", default="top", choices=["hot", "new", "top", "rising"])
    bs.add_argument("--timeframe", default="week", choices=["hour", "day", "week", "month", "year", "all"])
    bs.add_argument("--limit", type=int, default=25)

    st = subparsers.add_parser("strategy", help="Extract strategy patterns")
    st.add_argument("--subreddit", required=True)
    st.add_argument("--sort", default="top", choices=["hot", "new", "top", "rising"])
    st.add_argument("--timeframe", default="week", choices=["hour", "day", "week", "month", "year", "all"])
    st.add_argument("--limit", type=int, default=50)

    sr = subparsers.add_parser("search", help="Search within a subreddit")
    sr.add_argument("--subreddit", required=True)
    sr.add_argument("--query", required=True)
    sr.add_argument("--sort", default="relevance", choices=["relevance", "top", "new", "comments"])
    sr.add_argument("--timeframe", default="all", choices=["hour", "day", "week", "month", "year", "all"])
    sr.add_argument("--limit", type=int, default=25)

    ui = subparsers.add_parser("user-intel", help="Analyze a Reddit user")
    ui.add_argument("--username", required=True)
    ui.add_argument("--limit", type=int, default=25)

    hc = subparsers.add_parser("health-check", help="Test fetching layers")
    hc.add_argument("--test-sub", default="python", help="Subreddit for testing")


HANDLERS = {
    "spy": handle_spy,
    "deep-read": handle_deep_read,
    "bulk-scan": handle_bulk_scan,
    "strategy": handle_strategy,
    "search": handle_search,
    "user-intel": handle_user_intel,
    "health-check": handle_health_check,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Reddit Spy -- Stealth subreddit intelligence")
    subs = parser.add_subparsers(dest="command", required=True)
    _add_commands(subs)
    args = parser.parse_args()
    handler = HANDLERS.get(args.command)
    if not handler:
        return _error("unknown-command", f"Unknown: {args.command}")
    return handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
```

