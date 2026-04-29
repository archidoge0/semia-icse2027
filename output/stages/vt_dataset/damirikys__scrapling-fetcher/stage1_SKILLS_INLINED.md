---
name: scrapling
description: "Web scraping using Scrapling — a Python framework with anti-bot bypass (Cloudflare Turnstile, fingerprint spoofing), adaptive element tracking, stealth headless browser, and full CSS/XPath extraction. Use when web_fetch fails (Cloudflare, JS-rendered pages), or when extracting structured data from websites (prices, articles, lists). Supports HTTP, stealth, and full browser modes. Source: github.com/D4Vinci/Scrapling (PyPI: scrapling). Only use on sites you have permission to scrape."
license: MIT
metadata:
  source: https://github.com/D4Vinci/Scrapling
  pypi: https://pypi.org/project/scrapling/
---

# Scrapling Skill

**Source:** https://github.com/D4Vinci/Scrapling (open source, MIT-like license)
**PyPI:** `scrapling` — install before first use (see below)

> ⚠️ Only scrape sites you have permission to access. Respect `robots.txt` and Terms of Service. Do not use stealth modes to bypass paywalls or access restricted content without authorization.

## Installation (one-time, confirm with user before running)

```bash
pip install scrapling[all]
patchright install chromium  # required for stealth/dynamic modes
```

- `scrapling[all]` installs `patchright` (a stealth fork of Playwright, bundled as a PyPI package — not a typo), `curl_cffi`, MCP server deps, and IPython shell.
- `patchright install chromium` downloads Chromium (~100 MB) via patchright's own installer (same mechanism as `playwright install chromium`).
- Confirm with user before running — installs ~200 MB of dependencies and browser binaries.

## Script

`scripts/scrape.py` — CLI wrapper for all three fetcher modes.

```bash
# Basic fetch (text output)
python3 ~/skills/scrapling/scripts/scrape.py <url> -q

# CSS selector extraction
python3 ~/skills/scrapling/scripts/scrape.py <url> --selector ".class" -q

# Stealth mode (Cloudflare bypass) — only on sites you're authorized to access
python3 ~/skills/scrapling/scripts/scrape.py <url> --mode stealth -q

# JSON output
python3 ~/skills/scrapling/scripts/scrape.py <url> --selector "h2" --json -q
```

## Fetcher Modes

- **http** (default) — Fast HTTP with browser TLS fingerprint spoofing. Most sites.
- **stealth** — Headless Chrome with anti-detect. For Cloudflare/anti-bot.
- **dynamic** — Full Playwright browser. For heavy JS SPAs.

## When to Use Each Mode

- `web_fetch` returns 403/429/Cloudflare challenge → use `--mode stealth`
- Page content requires JS execution → use `--mode dynamic`
- Regular site, just need text/data → use `--mode http` (default)

## Python Inline Usage

For custom logic beyond the CLI, write inline Python. See `references/patterns.md` for:
- Adaptive scraping (`auto_save` / `adaptive` — saves element fingerprints locally)
- Session/cookie handling
- Async usage
- XPath, find_similar, attribute extraction

## Notes

- **MCP server** (`scrapling mcp`): starts a local network service for AI-native scraping. Only start if explicitly needed and trusted — it exposes a local HTTP server.
- **`auto_save=True`**: persists element fingerprints to disk for adaptive re-scraping. Creates local state in working directory.
- Stealth/dynamic modes use Chromium headless — no `xvfb-run` needed.
- For large-scale crawls, use the Spider API (see Scrapling docs).

## [Additional Markdown]

### references/patterns.md

# Scrapling Patterns Reference

## Fetcher Selection Guide

| Scenario | Fetcher | Notes |
|---|---|---|
| Regular sites, APIs | `Fetcher` | Fastest, HTTP-only |
| Cloudflare, anti-bot | `StealthyFetcher` | Headless Chrome, fingerprint spoofing |
| Heavy JS rendering | `DynamicFetcher` | Full Playwright browser |
| Async pipeline | `AsyncFetcher` | Async equivalent of Fetcher |

## Python Quick Patterns

### Basic HTTP fetch
```python
from scrapling.fetchers import Fetcher
page = Fetcher.get('https://example.com')
print(page.status)  # 200
text = page.get_all_text(ignore_tags=('script', 'style'))
```

### Stealth fetch (bypass Cloudflare)
```python
from scrapling.fetchers import StealthyFetcher
page = StealthyFetcher.fetch('https://protected-site.com', headless=True, network_idle=True)
```

### Dynamic fetch (JS-rendered content)
```python
from scrapling.fetchers import DynamicFetcher
page = DynamicFetcher.fetch('https://spa-site.com', headless=True, network_idle=True)
```

### CSS selector extraction
```python
titles = page.css('h2.title')
for t in titles:
    print(t.text)

# Get attribute
links = page.css('a.product-link')
for a in links:
    print(a.attrib['href'])
```

### XPath extraction
```python
items = page.xpath('//div[@class="item"]/span/text()')
```

### Adaptive scraping (survives site redesigns)
```python
# First run: auto_save=True saves element fingerprints
products = page.css('.product-card', auto_save=True)
# Later runs: adaptive=True finds them even if CSS changed
products = page.css('.product-card', adaptive=True)
```

### Find similar elements
```python
first = page.css('.price')[0]
all_prices = first.find_similar()
```

### Session with cookies
```python
from scrapling.fetchers import FetcherSession
session = FetcherSession()
session.get('https://example.com/login', data={'user': 'x', 'pass': 'y'})
page = session.get('https://example.com/dashboard')
```

### Async usage
```python
import asyncio
from scrapling.fetchers import AsyncFetcher

async def scrape():
    page = await AsyncFetcher.get('https://example.com')
    return page.css('h1')[0].text

asyncio.run(scrape())
```

## CLI Usage

```bash
# Simple text extraction
python3 scrape.py https://example.com

# CSS selector extraction
python3 scrape.py https://example.com --selector "h2.title"

# Extract attribute value
python3 scrape.py https://example.com --selector "a.product" --attr href

# Stealth mode for protected sites
python3 scrape.py https://cloudflare-site.com --mode stealth

# JSON output
python3 scrape.py https://example.com --selector ".price" --json

# Quiet mode (no INFO logs)
python3 scrape.py https://example.com -q
```

## MCP Server Setup

> ⚠️ The MCP server starts a local HTTP service. Only use in trusted environments.

```bash
scrapling mcp
# or
python3 -m scrapling.mcp
```

Add to OpenClaw MCP config (mcporter) to get scraping as a native tool. Confirm with user before starting.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "damirikys",
  "slug": "scrapling-fetcher",
  "displayName": "Scrapling - Stealth Web Scraper",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1772005672031,
    "commit": "https://github.com/openclaw/skills/commit/1c3a77a81247ed0f45a6ea78033faeaf9cd488e2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1772005168007,
      "commit": "https://github.com/openclaw/skills/commit/3cbe11637d6e49e2389f0da31759efe4b6b3c3bf"
    }
  ]
}
```

### scripts/scrape.py

```python
#!/usr/bin/env python3
"""
Scrapling fetch script - fetches a URL with stealth capabilities.

Usage:
  python3 scrape.py <url> [options]

Options:
  --mode     http | stealth | dynamic (default: http)
  --selector CSS selector to extract specific elements
  --attr     Attribute to extract from elements (default: text)
  --json     Output as JSON array
  --text     Extract all visible text (default if no selector)
  -q         Quiet mode (suppress INFO logs)
"""

import argparse
import sys
import logging


def main():
    parser = argparse.ArgumentParser(description='Scrapling fetch')
    parser.add_argument('url', help='URL to fetch')
    parser.add_argument('--mode', choices=['http', 'stealth', 'dynamic'], default='http',
                        help='Fetcher mode: http (fast), stealth (anti-bot), dynamic (JS rendering)')
    parser.add_argument('--selector', '-s', help='CSS selector to extract elements')
    parser.add_argument('--attr', default='text', help='Attribute to extract (text, href, src, etc.)')
    parser.add_argument('--json', action='store_true', help='Output as JSON array')
    parser.add_argument('-q', '--quiet', action='store_true', help='Suppress INFO logs')
    args = parser.parse_args()

    if args.quiet:
        logging.disable(logging.INFO)

    try:
        page = _fetch(args.url, args.mode)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    if not args.selector:
        # Default: return all visible text
        text = page.get_all_text(' ', ignore_tags=('script', 'style', 'noscript'))
        print(text)
        return

    elements = page.css(args.selector)
    if not elements:
        print(f"No elements matched: {args.selector}", file=sys.stderr)
        sys.exit(1)

    results = []
    for el in elements:
        if args.attr == 'text':
            val = el.text or el.get_all_text()
        elif args.attr == 'html':
            val = el.html_content
        else:
            val = el.attrib.get(args.attr, '')
        results.append(val.strip())

    if args.json:
        import json
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if r:
                print(r)


def _fetch(url, mode):
    if mode == 'http':
        from scrapling.fetchers import Fetcher
        return Fetcher.get(url)
    elif mode == 'stealth':
        from scrapling.fetchers import StealthyFetcher
        return StealthyFetcher.fetch(url, headless=True, network_idle=True)
    elif mode == 'dynamic':
        from scrapling.fetchers import DynamicFetcher
        return DynamicFetcher.fetch(url, headless=True, network_idle=True)


if __name__ == '__main__':
    main()
```

