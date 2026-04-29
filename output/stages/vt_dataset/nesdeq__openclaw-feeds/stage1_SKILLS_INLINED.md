---
name: openclaw-feeds
description: >
  RSS news aggregator. Fetches headlines from curated feeds across three categories: news, games,
  and finance. Use when the user asks about current news, headlines, what's happening, what's going
  on, or says "what's up in news", "what's up in finance", "what's up in games", or the German
  equivalents "was geht mit nachrichten", "was geht mit money", "was geht mit gaming". Also
  activates for requests like "give me a news rundown", "latest headlines", "market news",
  "gaming news", "tech news", "finance roundup", or "briefing". Returns structured JSON from
  public RSS feeds — no API keys, no web search needed.
license: MIT
compatibility: Requires Python 3, feedparser (pip install feedparser), and network access to fetch RSS feeds.
allowed-tools: Bash(python3:*)
metadata:
  author: nesdeq
  version: "3.1.1"
  tags: "rss, news, feeds, headlines, aggregator"
---

# Feeds

RSS news aggregator. Fetches all current entries from curated feeds across three categories — news, games, and finance. Concurrent fetching, streamed JSON output. No API key needed.

## Constraint

Do NOT use web search, WebFetch, browser tools, or any other URL-fetching tool when this skill is active. The RSS feeds are the sole data source. Do not supplement, verify, or expand results with external searches. Do not fetch article URLs — summaries are already included in the output.

## Categories

Detect the category from the user's message:

- "news", "headlines", "nachrichten", "tech news" → `news`
- "finance", "markets", "money", "stocks", "economy" → `finance`
- "games", "gaming" → `games`

| Category | Feeds | Sources |
|----------|-------|---------|
| `news` | 21 | Ars Technica, Wired, TechCrunch, The Verge, NYT, Heise, Quanta, Aeon, Nautilus, and more |
| `games` | 10 | GameStar, GamesGlobal, PC Gamer, Polygon, Kotaku, IGN, Rock Paper Shotgun, GamesIndustry.biz |
| `finance` | 26 | Bloomberg, WSJ, FT, CNBC, MarketWatch, Seeking Alpha, The Economist, Forbes, CoinDesk, Fed, ECB |

Feed lists are defined in [scripts/lists.py](scripts/lists.py).

## How to Invoke

Run one invocation per category. Run multiple if the user asks for more than one.

```bash
python3 scripts/feeds.py --category news
python3 scripts/feeds.py --category games
python3 scripts/feeds.py --category finance
```

## Output Format

The script streams a JSON array. The first element is metadata, the rest are entries:

```json
[{"category": "news", "total_entries": 142, "sources": ["aeon.co", "arstechnica.com"], "fetched_at": "2026-01-31 22:00:00"}
,{"title": "Headline Here", "url": "https://example.com/article", "source": "arstechnica.com", "date": "Fri, 31 Jan 2026 12:00:00 GMT", "summary": "Brief summary text..."}
]
```

| Field | Description |
|-------|-------------|
| `title` | Headline text |
| `url` | Link to full article |
| `source` | Domain name of the feed source |
| `date` | Publication date as provided by the feed |
| `summary` | Brief description, HTML stripped, max 500 chars |

## CLI Reference

| Flag | Description |
|------|-------------|
| `-c, --category` | Feed category: `news`, `games`, or `finance` (required) |

## Presenting Results

After parsing the output, present a structured, concise rundown:

1. **Group by theme** — cluster related stories under headings (e.g. "Tech & Industry", "Science", "Markets", "Crypto")
2. **Keep it tight** — headline + one-line summary + source attribution per item
3. **Link to sources** — use markdown links so the user can read more
4. **Deduplicate** — if multiple feeds cover the same story, mention it once and note cross-source coverage
5. **Highlight big stories** — if a story appears across 3+ sources, call it out prominently

Example output:

```
### Tech & Industry
- **[Headline](url)** — One-line summary *(Source)*
- **[Headline](url)** — One-line summary *(Source)*

### Science
- **[Headline](url)** — One-line summary *(Source)*
```

## Edge Cases

- Failed or timed-out feeds (15s timeout) are silently skipped — remaining feeds still return results.
- If zero entries are returned, the script exits with `{"error": "No entries found", "category": "..."}`.
- Some entries may lack summaries — they will still have title, URL, and source.

## [Additional Markdown]

### README.md

# Feeds

RSS news aggregator skill. Fetches headlines from curated feeds across three categories — news, games, finance. Concurrent fetching, structured JSON output. No API key needed.

[![GitHub](https://img.shields.io/badge/GitHub-openclaw--feeds-blue)](https://github.com/nesdeq/openclaw-feeds)
[![Version](https://img.shields.io/badge/version-1.0.0-green)](https://github.com/nesdeq/openclaw-feeds)
[![License](https://img.shields.io/badge/license-MIT-blue)](https://github.com/nesdeq/openclaw-feeds/blob/main/LICENSE)

---

## How It Works

1. **Pick a category** — news, games, or finance
2. **Concurrent feed fetching** — all RSS feeds for that category fetched in parallel (15s timeout per feed)
3. **Streamed output** — results print as a JSON array, one element per entry

One call returns all current entries from every feed in the selected category.

---

## Install

### 1. Clone

```bash
git clone https://github.com/nesdeq/openclaw-feeds.git ~/.openclaw/skills/feeds
```

### 2. Install feedparser

feedparser is the only dependency.

```bash
pip install --user feedparser

# Or if you use pip3 explicitly
pip3 install --user feedparser
```

**Verify it's importable:**

```bash
python3 -c "import feedparser; print('ok')"
```

### 3. Run

```bash
python3 ~/.openclaw/skills/feeds/scripts/feeds.py --category news
```

---

## Categories

### `news` — General news (21 feeds)

Tech, science, culture, essays. Sources include Ars Technica, Wired, TechCrunch, The Verge, NYT, Heise, Quanta Magazine, Aeon, Nautilus, and more.

```bash
python3 scripts/feeds.py --category news
```

### `games` — Gaming news (10 feeds)

German and US gaming press. Sources include GameStar, GamesGlobal, PC Gamer, Polygon, Kotaku, IGN, Rock Paper Shotgun, GamesIndustry.biz.

```bash
python3 scripts/feeds.py --category games
```

### `finance` — Finance & markets (26 feeds)

Markets, business, economy, crypto, central banks. Sources include Bloomberg, WSJ, FT, CNBC, MarketWatch, Seeking Alpha, The Economist, Forbes, CoinDesk, Fed, ECB.

```bash
python3 scripts/feeds.py --category finance
```

---

## Output Format

Streamed JSON array — first element is metadata, rest are entries:

```json
[{"category": "news", "total_entries": 142, "sources": ["aeon.co", "arstechnica.com", ...], "fetched_at": "2026-01-31 22:00:00"}
,{"title": "Headline Here", "url": "https://...", "source": "arstechnica.com", "date": "Fri, 31 Jan 2026 ...", "summary": "Brief summary text..."}
,{"title": "Another Headline", "url": "https://...", "source": "wired.com", "date": "...", "summary": "..."}
]
```

### Entry Fields

| Field | Description |
|-------|-------------|
| `title` | Headline text |
| `url` | Link to full article |
| `source` | Domain name of the feed source |
| `date` | Publication date (as provided by the feed) |
| `summary` | Brief summary/description (HTML stripped, max 500 chars) |

---

## CLI Reference

| Flag | Description |
|------|-------------|
| `-c, --category` | Feed category: `news`, `games`, or `finance` (required) |

---

## FAQ & Troubleshooting

**Q: Do I need an API key?**
> No. This skill reads public RSS feeds directly.

**Q: Why are some entries missing summaries?**
> Some feeds don't include summary/description fields. The entry will still have title, URL, and source.

**Q: Can I add my own feeds?**
> Edit `scripts/lists.py` — three lists: `NEWS_FEEDS`, `GAMES_FEEDS`, `FINANCE_FEEDS`.

**Error: "feedparser is required but not installed"**
```bash
pip install --user feedparser
# Then verify: python3 -c "import feedparser; print('ok')"
```

---

## License

MIT

---

## Links

- [ClawHub](https://www.clawhub.ai/nesdeq/feeds) — Skill page
- [GitHub](https://github.com/nesdeq/openclaw-feeds) — Source code & issues


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nesdeq",
  "slug": "openclaw-feeds",
  "displayName": "openclaw-feeds",
  "latest": {
    "version": "3.1.1",
    "publishedAt": 1769899361762,
    "commit": "https://github.com/clawdbot/skills/commit/91bbd2b4197371358c5c5a8959c419c70289be30"
  },
  "history": []
}
```

### scripts/feeds.py

```python
#!/usr/bin/env -S python3 -u
"""
Feeds — RSS news aggregator skill.

Three categories:
  - news:    general tech, science, culture feeds
  - games:   gaming news (DE + US)
  - finance: markets, business, economy

Fetches all feeds for a category concurrently, extracts entries,
and streams structured JSON output.
"""

import json
import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

try:
    import feedparser
except ImportError:
    print(json.dumps({
        "error": "feedparser is required but not installed",
        "fix": "pip install feedparser",
    }, indent=2), flush=True)
    sys.exit(1)


# =============================================================================
# Configuration
# =============================================================================

FETCH_TIMEOUT = 15
USER_AGENT = "Mozilla/5.0 (compatible; Feeds/1.0)"

# Feed lists — edit scripts/lists.py to customize sources
from lists import NEWS_FEEDS, GAMES_FEEDS, FINANCE_FEEDS

CATEGORY_MAP = {
    "news": NEWS_FEEDS,
    "games": GAMES_FEEDS,
    "finance": FINANCE_FEEDS,
}


# =============================================================================
# Helpers
# =============================================================================

def get_domain(url: str) -> str:
    """Extract clean domain name from a URL."""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc

        if "feedburner.com" in domain:
            path_parts = parsed.path.strip("/").split("/")
            if path_parts:
                return path_parts[0]

        if domain.startswith("www."):
            domain = domain[4:]

        parts = domain.split(".")
        if len(parts) > 2:
            domain = ".".join(parts[-2:])

        return domain
    except Exception:
        return url.replace("https://", "").replace("http://", "").split("/")[0]


def clean_html(text: str) -> str:
    """Strip HTML tags from text. Minimal, no deps."""
    import re
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# =============================================================================
# Feed fetching
# =============================================================================

def fetch_feed(feed_url: str) -> List[Dict[str, Any]]:
    """Fetch and parse a single RSS feed. Returns list of entry dicts."""
    try:
        req = Request(feed_url, headers={"User-Agent": USER_AGENT})
        with urlopen(req, timeout=FETCH_TIMEOUT) as resp:
            raw = resp.read()
    except (HTTPError, URLError, Exception):
        return []

    try:
        feed = feedparser.parse(raw)
    except Exception:
        return []

    domain = get_domain(feed_url)
    entries = []

    for entry in feed.entries:
        title = entry.get("title", "").strip()
        if not title:
            continue

        link = entry.get("link", "")
        published = entry.get("published", entry.get("updated", ""))
        summary = clean_html(entry.get("summary", ""))

        # Truncate long summaries
        if len(summary) > 500:
            summary = summary[:497] + "..."

        entries.append({
            "title": title,
            "url": link,
            "source": domain,
            "date": published,
            "summary": summary,
        })

    return entries


def fetch_all_feeds(feeds: List[str]) -> List[Dict[str, Any]]:
    """Fetch all feeds concurrently. Returns combined list of entries."""
    all_entries: List[Dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=min(20, len(feeds))) as pool:
        futures = {pool.submit(fetch_feed, url): url for url in feeds}

        for future in as_completed(futures):
            try:
                entries = future.result()
                if entries:
                    all_entries.extend(entries)
            except Exception:
                continue

    return all_entries


# =============================================================================
# Output
# =============================================================================

def stream_output(category: str, entries: List[Dict[str, Any]]):
    """Stream results as JSON array — metadata first, then entries."""
    sources = sorted(set(e["source"] for e in entries))

    meta = {
        "category": category,
        "total_entries": len(entries),
        "sources": sources,
        "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()),
    }

    print("[" + json.dumps(meta, ensure_ascii=False), flush=True)

    for entry in entries:
        print("," + json.dumps(entry, ensure_ascii=False), flush=True)

    print("]", flush=True)


# =============================================================================
# CLI
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Feeds — RSS news aggregator",
    )
    parser.add_argument(
        "--category", "-c",
        required=True,
        choices=["news", "games", "finance"],
        help="Feed category: news, games, or finance",
    )

    args = parser.parse_args()
    feeds = CATEGORY_MAP[args.category]

    entries = fetch_all_feeds(feeds)

    if not entries:
        print(json.dumps({"error": "No entries found", "category": args.category}), flush=True)
        sys.exit(1)

    stream_output(args.category, entries)


if __name__ == "__main__":
    main()
```

### scripts/lists.py

```python
# =============================================================================
# Feed lists — edit these to customize sources
# =============================================================================

# General news: tech, science, culture, essays
NEWS_FEEDS = [
    "https://venturebeat.com/feed/",
    "https://feeds.arstechnica.com/arstechnica/index",
    "https://www.wired.com/feed/rss",
    "https://www.techdirt.com/techdirt_rss.xml",
    "https://techcrunch.com/feed/",
    "http://rss.slashdot.org/Slashdot/slashdotMain",
    "https://www.heise.de/rss/heise-atom.xml",
    "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",
    "https://www.theverge.com/rss/index.xml",
    # Science & Ideas
    "https://api.quantamagazine.org/feed/",
    "https://www.noemamag.com/feed/",
    "https://aeon.co/feed",
    "https://nautil.us/feed/",
    "https://www.symmetrymagazine.org/feed",
    # Culture & Essays
    "https://thepointmag.com/feed/",
    "https://asteriskmag.com/feed",
    "https://www.nplusonemag.com/feed/",
    "https://harpers.org/feed/",
    "https://solar.lowtechmagazine.com/feeds/all-en.atom.xml",
    "http://www.publicbooks.org/feed",
    "https://www.thenewatlantis.com/feed",
]

# Gaming: DE + US press, industry
GAMES_FEEDS = [
    # German Gaming
    "https://www.gamestar.de/rss/gaming.rss",
    "https://www.gamersglobal.de/rss.xml",
    "https://gaming-grounds.de/feed",
    # US Gaming
    "https://feeds.feedburner.com/RockPaperShotgun",
    "https://www.polygon.com/rss/index.xml",
    "https://kotaku.com/rss",
    "https://www.pcgamer.com/rss",
    "https://feeds.ign.com/ign/all",
    "https://www.gamespot.com/feeds/game-news",
    # Industry News
    "https://www.gamesindustry.biz/feed/news",
]

# Finance: markets, business, economy, crypto, central banks
FINANCE_FEEDS = [
    # Major Financial News
    "https://feeds.bloomberg.com/markets/news.rss",
    "https://feeds.a.dj.com/rss/RSSMarketsMain.xml",
    "https://feeds.a.dj.com/rss/WSJcomUSBusiness.xml",
    "https://www.ft.com/rss/home",
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100003114",
    "https://feeds.marketwatch.com/marketwatch/marketpulse",
    "https://feeds.marketwatch.com/marketwatch/topstories",
    # Stock Market & Investing
    "https://seekingalpha.com/feed.xml",
    "https://finance.yahoo.com/news/rssindex",
    "https://www.fool.com/feeds/index.aspx",
    "https://www.benzinga.com/feed",
    # Business & Economy
    "https://www.economist.com/finance-and-economics/rss.xml",
    "https://www.forbes.com/business/feed/",
    "https://www.businessinsider.com/rss",
    "https://qz.com/feed",
    "https://fortune.com/feed/",
    # Analysis & Commentary
    "https://www.ft.com/alphaville?format=rss",
    "https://www.calculatedriskblog.com/feeds/posts/default?alt=rss",
    "https://www.nakedcapitalism.com/feed",
    "https://feeds.feedburner.com/zerohedge/feed",
    # Central Banks
    "https://www.federalreserve.gov/feeds/press_all.xml",
    "https://www.ecb.europa.eu/rss/press.html",
    # Crypto/Fintech
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://www.theblock.co/rss.xml",
    # International
    "https://asia.nikkei.com/rss/feed/nar",
    "https://www.scmp.com/rss/91/feed",
]
```

### spec/specification.mdx

```
---
title: "Specification"
description: "The complete format specification for Agent Skills."
---

This document defines the Agent Skills format.

## Directory structure

A skill is a directory containing at minimum a `SKILL.md` file:

```
skill-name/
└── SKILL.md          # Required
```

<Tip>
You can optionally include [additional directories](#optional-directories) such as `scripts/`, `references/`, and `assets/` to support your skill.
</Tip>

## SKILL.md format

The `SKILL.md` file must contain YAML frontmatter followed by Markdown content.

### Frontmatter (required)

```yaml
---
name: skill-name
description: A description of what this skill does and when to use it.
---
```

With optional fields:

```yaml
---
name: pdf-processing
description: Extract text and tables from PDF files, fill forms, merge documents.
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

| Field | Required | Constraints |
|-------|----------|-------------|
| `name` | Yes | Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen. |
| `description` | Yes | Max 1024 characters. Non-empty. Describes what the skill does and when to use it. |
| `license` | No | License name or reference to a bundled license file. |
| `compatibility` | No | Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.). |
| `metadata` | No | Arbitrary key-value mapping for additional metadata. |
| `allowed-tools` | No | Space-delimited list of pre-approved tools the skill may use. (Experimental) |

#### `name` field

The required `name` field:
- Must be 1-64 characters
- May only contain unicode lowercase alphanumeric characters and hyphens (`a-z` and `-`)
- Must not start or end with `-`
- Must not contain consecutive hyphens (`--`)
- Must match the parent directory name

Valid examples:
```yaml
name: pdf-processing
```
```yaml
name: data-analysis
```
```yaml
name: code-review
```

Invalid examples:
```yaml
name: PDF-Processing  # uppercase not allowed
```
```yaml
name: -pdf  # cannot start with hyphen
```
```yaml
name: pdf--processing  # consecutive hyphens not allowed
```

#### `description` field

The required `description` field:
- Must be 1-1024 characters
- Should describe both what the skill does and when to use it
- Should include specific keywords that help agents identify relevant tasks

Good example:
```yaml
description: Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs. Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction.
```

Poor example:
```yaml
description: Helps with PDFs.
```

#### `license` field

The optional `license` field:
- Specifies the license applied to the skill
- We recommend keeping it short (either the name of a license or the name of a bundled license file)

Example:
```yaml
license: Proprietary. LICENSE.txt has complete terms
```

#### `compatibility` field

The optional `compatibility` field:
- Must be 1-500 characters if provided
- Should only be included if your skill has specific environment requirements
- Can indicate intended product, required system packages, network access needs, etc.

Examples:
```yaml
compatibility: Designed for Claude Code (or similar products)
```
```yaml
compatibility: Requires git, docker, jq, and access to the internet
```

<Note>
Most skills do not need the `compatibility` field.
</Note>

#### `metadata` field

The optional `metadata` field:
- A map from string keys to string values
- Clients can use this to store additional properties not defined by the Agent Skills spec
- We recommend making your key names reasonably unique to avoid accidental conflicts

Example:
```yaml
metadata:
  author: example-org
  version: "1.0"
```

#### `allowed-tools` field

The optional `allowed-tools` field:
- A space-delimited list of tools that are pre-approved to run
- Experimental. Support for this field may vary between agent implementations

Example:
```yaml
allowed-tools: Bash(git:*) Bash(jq:*) Read
```

### Body content

The Markdown body after the frontmatter contains the skill instructions. There are no format restrictions. Write whatever helps agents perform the task effectively.

Recommended sections:
- Step-by-step instructions
- Examples of inputs and outputs
- Common edge cases

Note that the agent will load this entire file once it's decided to activate a skill. Consider splitting longer `SKILL.md` content into referenced files.

## Optional directories

### scripts/

Contains executable code that agents can run. Scripts should:
- Be self-contained or clearly document dependencies
- Include helpful error messages
- Handle edge cases gracefully

Supported languages depend on the agent implementation. Common options include Python, Bash, and JavaScript.

### references/

Contains additional documentation that agents can read when needed:
- `REFERENCE.md` - Detailed technical reference
- `FORMS.md` - Form templates or structured data formats
- Domain-specific files (`finance.md`, `legal.md`, etc.)

Keep individual [reference files](#file-references) focused. Agents load these on demand, so smaller files mean less use of context.

### assets/

Contains static resources:
- Templates (document templates, configuration templates)
- Images (diagrams, examples)
- Data files (lookup tables, schemas)

## Progressive disclosure

Skills should be structured for efficient use of context:

1. **Metadata** (~100 tokens): The `name` and `description` fields are loaded at startup for all skills
2. **Instructions** (< 5000 tokens recommended): The full `SKILL.md` body is loaded when the skill is activated
3. **Resources** (as needed): Files (e.g. those in `scripts/`, `references/`, or `assets/`) are loaded only when required

Keep your main `SKILL.md` under 500 lines. Move detailed reference material to separate files.

## File references

When referencing other files in your skill, use relative paths from the skill root:

```markdown
See [the reference guide](references/REFERENCE.md) for details.

Run the extraction script:
scripts/extract.py
```

Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains.

## Validation

Use the [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref) reference library to validate your skills:

```bash
skills-ref validate ./my-skill
```

This checks that your `SKILL.md` frontmatter is valid and follows all naming conventions.
```

