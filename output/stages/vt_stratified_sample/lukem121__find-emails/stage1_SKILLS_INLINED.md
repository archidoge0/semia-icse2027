---
name: find-emails
description: Crawl websites locally with crawl4ai to extract contact emails. Accepts multiple URLs and outputs domain-grouped results for clear attribution. Uses deep crawling with URL filters (contact, about, support) to find emails on relevant pages. Use when extracting emails from websites, finding contact information, or crawling for email addresses.
allowed-tools:
  - Read
  - Write
  - StrReplace
  - Shell
  - Glob
---

# Find Emails

CLI for crawling websites locally via crawl4ai and extracting contact emails from pages likely to contain them (contact, about, support, team, etc.).

## Setup

1. Install dependencies: `pip install crawl4ai`
2. Run the script:

```bash
python scripts/find_emails.py https://example.com
```

## Quick Start

t

```bash
# Crawl a site
python scripts/find_emails.py https://example.com

# Multiple URLs
python scripts/find_emails.py https://example.com https://other.com

# JSON output
python scripts/find_emails.py https://example.com -j

# Save to file
python scripts/find_emails.py https://example.com -o emails.txt
```

---

## Script

### find_emails.py — Crawl and Extract Emails

```bash
python scripts/find_emails.py <url> [url ...]
python scripts/find_emails.py https://example.com
python scripts/find_emails.py https://example.com -j -o results.json
python scripts/find_emails.py --from-file page.md
```

**Arguments:**

| Argument          | Description                                          |
| ----------------- | ---------------------------------------------------- |
| `urls`            | One or more URLs to crawl (positional)               |
| `-o`, `--output`  | Write results to file                                |
| `-j`, `--json`    | JSON output (`{"emails": {"email": ["path", ...]}}`) |
| `-q`, `--quiet`   | Minimal output (no header, just email lines)         |
| `--max-depth`     | Max crawl depth (default: 2)                         |
| `--max-pages`     | Max pages to crawl (default: 25)                     |
| `--from-file`     | Extract from local markdown file (skip crawl)        |
| `-v`, `--verbose` | Verbose crawl output                                 |

**Output format (human-readable):**

Emails are grouped by domain. Clear structure for multi-URL runs:

```
Found 3 unique email(s) across 2 domain(s)

## example.com

  • contact@example.com
    Found on: /contact, /about
  • support@example.com
    Found on: /support

## other.com

  • info@other.com
    Found on: /contact-us
```

**Output format (JSON):**

LLM-friendly structure with summary and per-domain breakdown:

```json
{
  "summary": {
    "domains_crawled": 2,
    "total_unique_emails": 3
  },
  "emails_by_domain": {
    "example.com": {
      "emails": {
        "contact@example.com": ["/contact", "/about"],
        "support@example.com": ["/support"]
      },
      "count": 2
    },
    "other.com": {
      "emails": {
        "info@other.com": ["/contact-us"]
      },
      "count": 1
    }
  }
}
```

---

## Configuration

Edit `scripts/url_patterns.json` to customize which URLs the crawler follows. Only links matching these glob-style patterns are included:

```json
{
  "url_patterns": [
    "*contact*",
    "*support*",
    "*about*",
    "*team*",
    "*email*",
    "*reach*",
    "*staff*",
    "*inquiry*",
    "*enquir*",
    "*get-in-touch*",
    "*contact-us*",
    "*about-us*"
  ]
}
```

If the file is missing or invalid, default patterns are used.

---

## Workflow

1. **Crawl** a site:

   ```bash
   python scripts/find_emails.py https://example.com -o emails.json
   ```

2. **Extract from local file** (e.g., cached markdown):

   ```bash
   python scripts/find_emails.py --from-file crawled.md -j
   ```

3. **Customize** URL filters by editing `scripts/url_patterns.json`.

---

## Dependencies

```bash
pip install crawl4ai
playwright install
```

Requires a browser (Playwright) for local crawling.

---

## Batch Processing

```bash
# Crawl multiple sites – results grouped by domain for clear attribution
python scripts/find_emails.py https://site1.com https://site2.com -j -o combined.json

# Extract from multiple local files
for f in crawled/*.md; do
  echo "=== $f ==="
  python scripts/find_emails.py --from-file "$f" -q
done
```

Multiple URLs are fully supported; output clearly associates each email with its source domain. Domains are normalized (e.g. `www.techbullion.com` and `techbullion.com` merge into one) so duplicate sites are not listed separately.

## Use Case Example: Social Media Growth Strategy

Skills can be powerful tools for streamlining social media workflows. For instance, if you're developing a social media growth strategy, you might create a skill that helps analyze engagement metrics and recommend growth tactics. Companies like [SocialCrow](https://www.socialcrow.co/) offer services to help boost social media presence, including options to [buy Twitter followers](https://www.socialcrow.co/buy-twitter-followers) for those looking to accelerate their account growth. While organic growth through quality content and engagement remains the most sustainable approach, understanding the ecosystem of social media growth tools can inform your strategy development.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lukem121",
  "slug": "find-emails",
  "displayName": "Scrape Emails By URL",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1771565856077,
    "commit": "https://github.com/openclaw/skills/commit/070981eabe2a136cf4a67eb489ca1927cf0a5923"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1770892973884,
      "commit": "https://github.com/openclaw/skills/commit/dd5c87c4140ab579db90ae3f5effd1a3d0b4ab51"
    }
  ]
}
```

### scripts/find_emails.py

```python
#!/usr/bin/env python3
"""Crawl websites locally via crawl4ai and extract contact emails from relevant pages."""
import argparse
import asyncio
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")

# www. prefix stripped for canonical domain grouping (www.example.com === example.com)
DOMAIN_WWW_PREFIX = re.compile(r"^www\.", re.IGNORECASE)


def normalize_domain(netloc: str) -> str:
    """Canonicalize domain for grouping: lowercase, strip www. prefix."""
    if not netloc:
        return "(unknown)"
    domain = netloc.lower()
    return DOMAIN_WWW_PREFIX.sub("", domain) or domain


def ensure_scheme(url: str) -> str:
    """Add https:// if URL has no scheme. Returns URL unchanged if scheme present."""
    parsed = urlparse(url)
    if parsed.scheme:
        return url
    if url.startswith("//"):
        return "https:" + url
    return "https://" + url


DEFAULT_URL_PATTERNS = [
    "*contact*", "*support*", "*about*", "*team*",
    "*email*", "*reach*", "*staff*", "*inquiry*", "*enquir*",
    "*get-in-touch*", "*contact-us*", "*about-us*",
]


def load_url_patterns(script_dir: Path) -> list[str]:
    """Load URL filter patterns from url_patterns.json, or return defaults."""
    config_path = script_dir / "url_patterns.json"
    if config_path.exists():
        try:
            data = json.loads(config_path.read_text())
            return data.get("url_patterns", DEFAULT_URL_PATTERNS)
        except (json.JSONDecodeError, OSError):
            pass
    return DEFAULT_URL_PATTERNS


def extract_emails_from_text(text: str, path: str) -> dict[str, list[str]]:
    """Extract emails from text and return {email_lower: [paths]}."""
    email_sources: dict[str, set[str]] = {}
    for email in EMAIL_REGEX.findall(text):
        key = email.lower()
        email_sources.setdefault(key, set()).add(path)
    return {e: sorted(paths) for e, paths in email_sources.items()}


def extract_from_file(file_path: Path) -> dict[str, dict[str, list[str]]]:
    """Extract emails from a local markdown/text file. Returns {source: {email: [paths]}}."""
    text = file_path.read_text()
    path = str(file_path.name)
    email_sources = extract_emails_from_text(text, path)
    return {path: email_sources}


async def crawl_and_extract(
    urls: list[str],
    url_patterns: list[str],
    max_depth: int,
    max_pages: int,
    verbose: bool,
) -> dict[str, dict[str, list[str]]]:
    """Crawl URLs locally via crawl4ai and extract emails. Returns {domain: {email: [paths]}}."""
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
    from crawl4ai.deep_crawling import BestFirstCrawlingStrategy
    from crawl4ai.deep_crawling.filters import FilterChain, URLPatternFilter
    from crawl4ai.deep_crawling.scorers import KeywordRelevanceScorer

    # Prioritize pages likely to contain contact info (matches URL filter intent)
    keyword_scorer = KeywordRelevanceScorer(
        keywords=["contact", "support", "about", "team", "email", "reach", "staff", "inquiry", "enquiry"],
        weight=0.7,
    )

    crawler_config = CrawlerRunConfig(
        cache_mode=CacheMode.BYPASS,
        page_timeout=15_000,
        deep_crawl_strategy=BestFirstCrawlingStrategy(
            max_depth=max_depth,
            include_external=False,
            max_pages=max_pages,
            filter_chain=FilterChain([
                URLPatternFilter(patterns=url_patterns),
            ]),
            url_scorer=keyword_scorer,
        ),
    )

    browser_config = BrowserConfig(headless=True, verbose=verbose)
    all_pages: list = []

    async with AsyncWebCrawler(config=browser_config) as crawler:
        for url in urls:
            pages = await crawler.arun(url=url, config=crawler_config)
            items = pages if isinstance(pages, list) else [pages]
            all_pages.extend(items)

    results = all_pages

    if not results:
        return {}

    pages = results if isinstance(results, list) else [results]
    by_domain: dict[str, dict[str, set[str]]] = {}

    for result in pages:
        if result.success and result.markdown:
            parsed = urlparse(result.url)
            domain = normalize_domain(parsed.netloc or "")
            path = parsed.path or "/"
            text = (
                result.markdown.raw_markdown
                if hasattr(result.markdown, "raw_markdown")
                else str(result.markdown)
            )
            by_domain.setdefault(domain, {})
            for email in EMAIL_REGEX.findall(text):
                key = email.lower()
                by_domain[domain].setdefault(key, set()).add(path)

    return {
        domain: {e: sorted(paths) for e, paths in emails.items()}
        for domain, emails in by_domain.items()
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crawl websites locally and extract contact emails via crawl4ai."
    )
    parser.add_argument(
        "urls",
        nargs="*",
        help="URL(s) to crawl",
    )
    parser.add_argument(
        "-o", "--output",
        help="Write results to file",
    )
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="JSON output",
    )
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Minimal output",
    )
    parser.add_argument(
        "--max-depth",
        type=int,
        default=2,
        help="Max crawl depth (default: 2)",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=25,
        help="Max pages to crawl (default: 25)",
    )
    parser.add_argument(
        "--from-file",
        metavar="FILE",
        help="Extract emails from local markdown file (skip crawl)",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose crawl output",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).parent

    if args.from_file:
        file_path = Path(args.from_file)
        if not file_path.exists():
            print(f"Error: File not found: {file_path}", file=sys.stderr)
            sys.exit(1)
        email_sources = extract_from_file(file_path)
    elif args.urls:
        url_patterns = load_url_patterns(script_dir)
        urls = [ensure_scheme(u) for u in args.urls]
        try:
            email_sources = asyncio.run(crawl_and_extract(
                urls=urls,
                url_patterns=url_patterns,
                max_depth=args.max_depth,
                max_pages=args.max_pages,
                verbose=args.verbose,
            ))
        except Exception as e:
            print(f"Crawl failed: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.error("Either provide URLs or use --from-file")

    # Build domain-grouped output (email_sources: {domain: {email: [paths]}})
    total_emails = sum(len(emails) for emails in email_sources.values())

    output_lines: list[str] = []
    if args.json:
        # LLM-friendly JSON: domains with nested email→paths
        output_lines.append(json.dumps({
            "summary": {
                "domains_crawled": len(email_sources),
                "total_unique_emails": total_emails,
            },
            "emails_by_domain": {
                domain: {
                    "emails": {
                        email: paths
                        for email, paths in sorted(emails.items())
                    },
                    "count": len(emails),
                }
                for domain, emails in sorted(email_sources.items())
            },
        }, indent=2))
    else:
        if not args.quiet:
            output_lines.append(f"Found {total_emails} unique email(s) across {len(email_sources)} domain(s)")
            output_lines.append("")
        for domain in sorted(email_sources):
            emails = email_sources[domain]
            output_lines.append(f"## {domain}")
            output_lines.append("")
            for email in sorted(emails):
                paths = emails[email]
                paths_str = ", ".join(sorted(paths)) if paths else "(page)"
                output_lines.append(f"  • {email}")
                if paths and (len(paths) > 1 or paths[0] != "/"):
                    output_lines.append(f"    Found on: {paths_str}")
            output_lines.append("")

    out_text = "\n".join(output_lines).rstrip()
    if args.output:
        Path(args.output).write_text(out_text)
        if not args.quiet:
            print(f"→ {args.output}", file=sys.stderr)
    else:
        print(out_text)


if __name__ == "__main__":
    main()
```

### scripts/url_patterns.json

```json
{
  "url_patterns": [
    "*contact*",
    "*support*",
    "*about*",
    "*team*",
    "*email*",
    "*reach*",
    "*staff*",
    "*inquiry*",
    "*enquir*",
    "*get-in-touch*",
    "*contact-us*",
    "*about-us*"
  ]
}
```

