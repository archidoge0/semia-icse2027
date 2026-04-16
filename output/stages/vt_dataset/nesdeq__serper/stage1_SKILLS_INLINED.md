---
name: serper
description: Google search via Serper API with full page content extraction. Fast API lookup + concurrent page scraping (3s timeout). One well-crafted query returns rich results — avoid multiple calls. Two modes, explicit locale control. API key via .env.
metadata: {"version": "3.0.1", "tags": ["search", "web-search", "serper", "google", "content-extraction"]}
---

# Serper

Google search via Serper API. Fetches results AND reads the actual web pages to extract clean full-text content via trafilatura. Not just snippets — full article text.

### How It Works

1. **Serper API call** — fast Google search, returns result URLs instantly
2. **Concurrent page scraping** — all result pages are fetched and extracted in parallel using trafilatura with a **3-second timeout per page**
3. **Streamed output** — results print one at a time as each page finishes

Each invocation gives you 5 results (default mode) or up to 6 results (current mode), each with full page content. This is already a lot of information.

---

## Query Discipline

**Craft ONE good search query. That is almost always enough.**

Each call returns multiple results with full page text — you get broad coverage from a single query. Do not run multiple searches to "explore" a topic. One well-chosen query with the right mode covers it.

**At most two calls** if the user's request genuinely spans two distinct topics (e.g. "compare X vs Y" where X and Y need separate searches, or one `default` + one `current` call for different aspects). Never more than two.

**Do NOT:**
- Run the same query with different wording to "get more results"
- Run sequential searches to "dig deeper" — the full page content is already deep
- Run one search to find something, then another to follow up — read the content you already have

---

## When to Use This Skill

**Use serper when:**
- Any question that needs current, factual information from the web
- Research topics that need full article content, not just snippets
- News and current events
- Product info, prices, comparisons, reviews
- Technical docs, how-to guides
- Anything where reading the actual page matters

**Do NOT use this skill for:**
- Questions you can answer from your training data
- Pure math, code execution, creative writing
- Greetings, chitchat

**IMPORTANT: This skill already fetches and extracts full page content. Do NOT use web_fetch, WebFetch, or any other URL-fetching tool on the URLs returned by this skill. The content is already included in the output.**

---

## Two Search Modes

There are exactly two modes. Pick the right one based on the query:

### `default` — General search (all-time)
- All-time Google web search, **5 results**, each enriched with full page content
- Use for: general questions, research, how-to, evergreen topics, product info, technical docs, comparisons, tutorials, anything NOT time-sensitive

### `current` — News and recent info
- Past-week Google web search (3 results) + Google News (3 results), each enriched with full page content
- Use for: news, current events, recent developments, breaking news, announcements, anything time-sensitive

#### Mode Selection Guide

| Query signals | Mode |
|---------------|------|
| "how does X work", "what is X", "explain X" | `default` |
| Product research, comparisons, tutorials | `default` |
| Technical documentation, guides | `default` |
| Historical topics, evergreen content | `default` |
| "news", "latest", "today", "this week", "recent" | `current` |
| "what happened", "breaking", "announced", "released" | `current` |
| Current events, politics, sports scores, stock prices | `current` |

---

## Locale (REQUIRED for non-English queries)

**Default is global** — no country filter, English results. This ONLY works for English queries.

**You MUST ALWAYS set `--gl` and `--hl` when ANY of these are true:**
- The user's message is in a non-English language
- The search query you construct is in a non-English language
- The user mentions a specific country, city, or region
- The user asks for local results (prices, news, stores, etc.) in a non-English context

**If the user writes in German, you MUST pass `--gl de --hl de`. No exceptions.**

| Scenario | Flags |
|----------|-------|
| English query, no country target | *(omit --gl and --hl)* |
| German query OR user writes in German OR targeting DE/AT/CH | `--gl de --hl de` |
| French query OR user writes in French OR targeting France | `--gl fr --hl fr` |
| Any other non-English language/country | `--gl XX --hl XX` (ISO codes) |

**Rule of thumb:** If the query string contains non-English words, set `--gl` and `--hl` to match that language.

---

## How to Invoke

```bash
python3 scripts/search.py -q "QUERY" [--mode MODE] [--gl COUNTRY] [--hl LANG]
```

### Examples

```bash
# English, general research
python3 scripts/search.py -q "how does HTTPS work"

# English, time-sensitive
python3 scripts/search.py -q "OpenAI latest announcements" --mode current

# German query — set locale + current mode for news/prices
python3 scripts/search.py -q "aktuelle Preise iPhone" --mode current --gl de --hl de

# German news
python3 scripts/search.py -q "Nachrichten aus Berlin" --mode current --gl de --hl de

# French product research
python3 scripts/search.py -q "meilleur smartphone 2026" --gl fr --hl fr

```

---

## Output Format

The output is a **streamed JSON array** — elements print one at a time as each page is scraped:

```json
[{"query": "...", "mode": "default", "locale": {"gl": "world", "hl": "en"}, "results": [{"title": "...", "url": "...", "source": "web"}, ...]}
,{"title": "...", "url": "...", "source": "web", "content": "Full extracted page text..."}
,{"title": "...", "url": "...", "source": "news", "date": "2 hours ago", "content": "Full article text..."}
]
```

The first element is search metadata. Each following element contains a result with full extracted content.

Result fields:
- `title` — page title
- `url` — source URL
- `source` — `"web"`, `"news"`, or `"knowledge_graph"`
- `content` — full extracted page text (falls back to search snippet if extraction fails)
- `date` — present when available (news results always, web results sometimes)

---

## CLI Reference

| Flag | Description |
|------|-------------|
| `-q, --query` | Search query (required) |
| `-m, --mode` | `default` (all-time, 5 results) or `current` (past week + news, 3 each) |
| `--gl` | Country code (e.g. `de`, `us`, `fr`, `at`, `ch`) |
| `--hl` | Language code (e.g. `en`, `de`, `fr`) |

## [Additional Markdown]

### README.md

# Serper

Google search via Serper API with full page content extraction. Fast API lookup, then concurrent page scraping (3s timeout per page) via trafilatura. Not just snippets — full article text from every result.

[![GitHub](https://img.shields.io/badge/GitHub-openclaw--serper-blue)](https://github.com/nesdeq/openclaw-serper)
[![Version](https://img.shields.io/badge/version-3.0.1-green)](https://github.com/nesdeq/openclaw-serper)
[![License](https://img.shields.io/badge/license-MIT-blue)](https://github.com/nesdeq/openclaw-serper/blob/main/LICENSE)

---

## How It Works

1. **Serper API call** — fast Google search, returns result URLs instantly
2. **Concurrent page scraping** — all result pages fetched and extracted in parallel via trafilatura (3s timeout per page)
3. **Streamed output** — results print one at a time as each page finishes

One query returns 5 results (default mode) or up to 6 (current mode), each with full page content.

---

## Install

### 1. Clone

```bash
git clone https://github.com/nesdeq/openclaw-serper.git ~/.openclaw/skills/serper
```

### 2. Install trafilatura

trafilatura is the only dependency. It must be installed for the same Python that will run the script — install as your user, not with sudo.

```bash
# Install for your user
pip install --user trafilatura

# Or if you use pip3 explicitly
pip3 install --user trafilatura
```

If `python3` on your system points to a Homebrew/pyenv/asdf-managed Python, `pip install trafilatura` (without `--user`) is fine — those are already user-scoped. The `--user` flag matters on system Python (e.g. Debian/Ubuntu) where global installs require root.

**Verify it's importable by the Python that will run the script:**

```bash
python3 -c "import trafilatura; print('ok')"
```

### 3. API key

Get a free key at [serper.dev](https://serper.dev) (2,500 queries free). Add `SERPER_API_KEY` (or `SERP_API_KEY`) to `~/.openclaw/.env` or `~/.openclaw/skills/serper/.env`:

```bash
echo 'SERPER_API_KEY="your-key"' >> ~/.openclaw/.env
```

### 4. Search

```bash
python3 ~/.openclaw/skills/serper/scripts/search.py -q "how does HTTPS work"
```

---

## Search Modes

### `default` — General search (all-time)

All-time Google web search, **5 results**, each enriched with full page content.

Use for: general questions, research, how-to, evergreen topics, product info, technical docs, comparisons, tutorials.

```bash
python3 scripts/search.py -q "how does HTTPS work"
python3 scripts/search.py -q "best mechanical keyboards 2026"
```

### `current` — News and recent info

Past-week Google web search (3 results) + Google News (3 results), each enriched with full page content. Results are deduplicated by URL.

Use for: news, current events, recent developments, breaking news, announcements.

```bash
python3 scripts/search.py -q "OpenAI latest announcements" --mode current
python3 scripts/search.py -q "tech layoffs this week" --mode current
```

### Mode Selection Guide

| Query signals | Mode |
|---------------|------|
| "how does X work", "what is X", "explain X" | `default` |
| Product research, comparisons, tutorials | `default` |
| Technical documentation, guides | `default` |
| Historical topics, evergreen content | `default` |
| "news", "latest", "today", "this week", "recent" | `current` |
| "what happened", "breaking", "announced", "released" | `current` |
| Current events, politics, sports scores, stock prices | `current` |

---

## Locale

**Default is global** — no country filter, English results.

Set `--gl` (country) and `--hl` (language) when the query is non-English or targets a specific region.

| Scenario | Flags |
|----------|-------|
| English query, no country target | *(omit --gl and --hl)* |
| German query or targeting DE/AT/CH | `--gl de --hl de` |
| French query or targeting France | `--gl fr --hl fr` |
| Any other language/country | `--gl XX --hl XX` (ISO codes) |

```bash
# German news
python3 scripts/search.py -q "Nachrichten aus Berlin" --mode current --gl de --hl de

# French product research
python3 scripts/search.py -q "meilleur smartphone 2026" --gl fr --hl fr
```

---

## Output Format

Streamed JSON array — elements print one at a time as each page is scraped:

```json
[{"query": "how does HTTPS work", "mode": "default", "locale": {"gl": "world", "hl": "en"}, "results": [{"title": "...", "url": "...", "source": "web"}]}
,{"title": "Page Title", "url": "https://example.com", "source": "web", "content": "Full extracted page text..."}
,{"title": "News Article", "url": "https://news.com", "source": "news", "date": "2 hours ago", "content": "Full article text..."}
]
```

The first element is search metadata. Each following element contains a result with full extracted content.

### Result Fields

| Field | Description |
|-------|-------------|
| `title` | Page title |
| `url` | Source URL |
| `source` | `"web"`, `"news"`, or `"knowledge_graph"` |
| `content` | Full extracted page text (falls back to snippet if extraction fails) |
| `date` | Present when available (news results always, web results sometimes) |

---

## CLI Reference

| Flag | Description |
|------|-------------|
| `-q, --query` | Search query (required) |
| `-m, --mode` | `default` (all-time, 5 results) or `current` (past week + news, 3 each) |
| `--gl` | Country code (e.g. `de`, `us`, `fr`, `at`, `ch`). Default: `world` |
| `--hl` | Language code (e.g. `en`, `de`, `fr`). Default: `en` |

---

## FAQ & Troubleshooting

**Q: Do I need a paid Serper account?**
> No. Serper offers 2,500 free queries at [serper.dev](https://serper.dev).

**Q: Why is content empty or just a snippet for some results?**
> Some sites block scraping. When trafilatura can't extract content, the skill falls back to the search snippet.

**Q: Does this work on Windows?**
> Yes. The script uses thread-based timeouts and works on all platforms.

**Error: "trafilatura is required but not installed"**
```bash
pip install --user trafilatura
# Then verify: python3 -c "import trafilatura; print('ok')"
```

**Error: "Missing Serper API key"**
```bash
# Add to ~/.openclaw/.env or ~/.openclaw/skills/serper/.env
echo 'SERPER_API_KEY="your-key"' >> ~/.openclaw/.env
```

**Error: "Invalid or expired API key" (401)**
> Generate a new key at [serper.dev](https://serper.dev).

**Error: "Rate limit exceeded" (429)**
> Wait and retry, or upgrade your Serper plan.

---

## License

MIT

---

## Links

- [Serper](https://serper.dev) — Google Search API (2,500 free queries)
- [ClawHub](https://www.clawhub.ai/nesdeq/serper) — Skill page
- [GitHub](https://github.com/nesdeq/openclaw-serper) — Source code & issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nesdeq",
  "slug": "serper",
  "displayName": "serper",
  "latest": {
    "version": "3.0.2",
    "publishedAt": 1769895947216,
    "commit": "https://github.com/clawdbot/skills/commit/23cfc35b945d4ed718f150012214efbde830ca87"
  },
  "history": [
    {
      "version": "3.0.0",
      "publishedAt": 1769869400640,
      "commit": "https://github.com/clawdbot/skills/commit/f4da9c23de72b75a11549882af74aaf9c3a03522"
    }
  ]
}
```

### scripts/search.py

```python
#!/usr/bin/env -S python3 -u
"""
Serper — Google search with full page content extraction via trafilatura.

Two search modes:
  - default:  all time web search (5 results, enriched)
  - current:  past week web + news (3 results each, enriched)

Locale is controlled via --gl and --hl flags.
"""

import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Optional, List, Dict, Any

from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

try:
    import trafilatura
except ImportError:
    print(json.dumps({
        "error": "trafilatura is required but not installed",
        "fix": "pip install trafilatura",
    }, indent=2), flush=True)
    sys.exit(1)


# =============================================================================
# Auto-load .env from skill directory
# =============================================================================
def _load_env_file():
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    if line.startswith("export "):
                        line = line[7:]
                    key, _, value = line.partition("=")
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    if key and key not in os.environ:
                        os.environ[key] = value

_load_env_file()


# =============================================================================
# Configuration
# =============================================================================

FETCH_TIMEOUT = 3
USER_AGENT = "Mozilla/5.0 (compatible; Serper/3.0)"

SERP_SEARCH_URL = "https://google.serper.dev/search"
SERP_NEWS_URL = "https://google.serper.dev/news"

# Trafilatura config — shared across all threads
_traf_config = trafilatura.settings.use_config()
_traf_config.set("DEFAULT", "DOWNLOAD_TIMEOUT", str(FETCH_TIMEOUT))


def get_api_key() -> str:
    key = os.environ.get("SERPER_API_KEY") or os.environ.get("SERP_API_KEY")
    if not key:
        print(json.dumps({
            "error": "Missing Serper API key",
            "how_to_fix": [
                "1. Get a free key at https://serper.dev (2,500 queries free)",
                '2. Add SERPER_API_KEY="your-key" to .env in the skill directory',
            ],
        }, indent=2), flush=True)
        sys.exit(1)
    if len(key) < 10:
        print(json.dumps({"error": "Serper API key appears invalid (too short)"}), flush=True)
        sys.exit(1)
    return key


# =============================================================================
# Content extraction via trafilatura
# =============================================================================

def _extract_content(url: str) -> Optional[str]:
    """Fetch a URL and extract clean readable text using trafilatura."""
    try:
        downloaded = trafilatura.fetch_url(url, config=_traf_config)
        if not downloaded:
            return None
        return trafilatura.extract(downloaded, include_links=False, include_images=False,
                                   include_tables=True, deduplicate=True) or None
    except Exception:
        return None


# =============================================================================
# Serper API
# =============================================================================

def _serper_post(endpoint: str, api_key: str, payload: dict) -> dict:
    """POST to Serper API and return parsed JSON."""
    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json",
        "User-Agent": USER_AGENT,
    }
    data = json.dumps(payload).encode("utf-8")
    req = Request(endpoint, data=data, headers=headers, method="POST")
    try:
        with urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as e:
        body = e.read().decode("utf-8", errors="replace") if e.fp else ""
        msgs = {
            401: "Invalid or expired API key.",
            429: "Rate limit exceeded. Wait and retry.",
        }
        raise Exception(msgs.get(e.code, f"Serper HTTP {e.code}: {body[:300]}"))
    except URLError as e:
        raise Exception(f"Network error: {e.reason}")
    except Exception as e:
        raise Exception(f"Request failed: {e}")


def serper_web_search(query: str, api_key: str, num: int = 5,
                      gl: Optional[str] = None, hl: str = "en",
                      tbs: Optional[str] = None) -> List[Dict[str, Any]]:
    """Web search via Serper. Returns list of result dicts."""
    payload: Dict[str, Any] = {"q": query, "num": num, "hl": hl, "autocorrect": True}
    if gl and gl != "world":
        payload["gl"] = gl
    if tbs:
        payload["tbs"] = tbs

    data = _serper_post(SERP_SEARCH_URL, api_key, payload)
    results = []

    kg = data.get("knowledgeGraph")
    if kg and "title" in kg:
        attrs = ""
        if "attributes" in kg:
            attrs = " | ".join(f"{k}: {v}" for k, v in kg["attributes"].items())
        results.append({
            "title": kg["title"],
            "snippet": attrs or kg.get("description", ""),
            "source": "knowledge_graph",
        })

    for item in data.get("organic", [])[:num]:
        r = {
            "title": item.get("title", ""),
            "url": item.get("link", ""),
            "snippet": item.get("snippet", ""),
            "source": "web",
        }
        if item.get("date"):
            r["date"] = item["date"]
        results.append(r)

    return results


def serper_news_search(query: str, api_key: str, num: int = 3,
                       gl: Optional[str] = None, hl: str = "en") -> List[Dict[str, Any]]:
    """News search via Serper. Returns list of result dicts."""
    payload: Dict[str, Any] = {"q": query, "num": num, "hl": hl}
    if gl and gl != "world":
        payload["gl"] = gl

    data = _serper_post(SERP_NEWS_URL, api_key, payload)
    results = []
    for item in data.get("news", [])[:num]:
        r = {
            "title": item.get("title", ""),
            "url": item.get("link", ""),
            "snippet": item.get("snippet", ""),
            "source": "news",
        }
        if item.get("date"):
            r["date"] = item["date"]
        results.append(r)
    return results


# =============================================================================
# Content enrichment — concurrent fetch, streamed as JSON array
# =============================================================================

def enrich_and_stream(results: List[Dict[str, Any]]):
    """Fetch full page content concurrently, print each as JSON array element in order."""
    futures = {}
    pool = ThreadPoolExecutor(max_workers=max(1, len(results)))
    for i, r in enumerate(results):
        if r.get("url"):
            futures[i] = pool.submit(_extract_content, r["url"])

    for i, r in enumerate(results):
        out: Dict[str, Any] = {"title": r["title"]}
        if r.get("url"):
            out["url"] = r["url"]
        out["source"] = r["source"]
        if r.get("date"):
            out["date"] = r["date"]

        if r["source"] == "knowledge_graph":
            out["content"] = r["snippet"]
        else:
            content = None
            if i in futures:
                try:
                    content = futures[i].result(timeout=FETCH_TIMEOUT)
                except Exception:
                    content = None
            out["content"] = content if content else r["snippet"]

        print("," + json.dumps(out, ensure_ascii=False), flush=True)

    pool.shutdown(wait=False)


def search_current(query: str, api_key: str, locale: Dict[str, Optional[str]]) -> List[Dict[str, Any]]:
    """Current/news mode: past week web + news search, 3 results each."""
    all_results = []
    seen_urls = set()

    for r in serper_web_search(query, api_key, num=3, gl=locale["gl"], hl=locale["hl"], tbs="qdr:w"):
        if r["source"] == "knowledge_graph":
            all_results.append(r)
        elif r["url"] not in seen_urls:
            seen_urls.add(r["url"])
            all_results.append(r)

    for r in serper_news_search(query, api_key, num=3, gl=locale["gl"], hl=locale["hl"]):
        url = r.get("url", "")
        if url not in seen_urls:
            seen_urls.add(url)
            all_results.append(r)

    return all_results


# =============================================================================
# CLI
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Serper — Google search with full content extraction",
    )
    parser.add_argument("--query", "-q", required=True, help="Search query")
    parser.add_argument(
        "--mode", "-m",
        default="default",
        choices=["default", "current"],
        help="Search mode: default (all-time, 5 results) or current (past week + news, 3 each)",
    )
    parser.add_argument("--gl", default="world", help="Country code for Google (e.g. de, us, at, ch). Default: world")
    parser.add_argument("--hl", default="en", help="Language code for results (e.g. en, de)")

    args = parser.parse_args()
    api_key = get_api_key()
    locale = {"gl": args.gl, "hl": args.hl}

    if args.mode == "current":
        results = search_current(args.query, api_key, locale)
    else:
        results = serper_web_search(args.query, api_key, num=5, gl=locale["gl"], hl=locale["hl"])

    if not results:
        print(json.dumps({"error": "No results found", "query": args.query}), flush=True)
        sys.exit(1)

    # JSON array — first element is search metadata
    meta = {
        "query": args.query,
        "mode": args.mode,
        "locale": locale,
        "results": [
            {k: r[k] for k in ("title", "url", "source") if k in r}
            for r in results
        ],
    }
    print("[" + json.dumps(meta, ensure_ascii=False), flush=True)
    enrich_and_stream(results)
    print("]", flush=True)


if __name__ == "__main__":
    main()
```

