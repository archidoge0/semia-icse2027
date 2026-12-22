---
name: naver-news
description: Search Korean news articles using Naver Search API. Use when searching for Korean news, getting latest news updates, finding news about specific topics, or preparing daily news summaries. Supports relevance and date-based sorting.
homepage: https://developers.naver.com/docs/serviceapi/search/news/news.md
metadata: {"openclaw":{"emoji":"📰","requires":{"bins":["python3"],"env":["NAVER_CLIENT_ID","NAVER_CLIENT_SECRET"]}}}
---

# Naver News Search

Search Korean news articles using the Naver Search API.

## Quick Start

Use the provided script to search news:

```bash
python scripts/search_news.py "검색어" --display 10 --sort date
```

Options:
- `--display N`: Number of results per page (1-100, default: 10)
- `--start N`: Start position for pagination (1-1000, default: 1)
- `--sort sim|date`: Sort by relevance (sim) or date (date, default: date)
- `--after DATETIME`: Only show news published after this time (ISO 8601 format, e.g., `2026-01-29T09:00:00+09:00`)
- `--min-results N`: Minimum number of results to fetch (enables auto-pagination)
- `--max-pages N`: Maximum number of pages to try when auto-paginating (default: 5)
- `--json`: Output raw JSON instead of formatted text

## Setup

### Environment Variables

Required credentials from https://developers.naver.com/:

```bash
NAVER_CLIENT_ID=your_client_id
NAVER_CLIENT_SECRET=your_client_secret
```

**Configuration locations:**
- **Sandbox (default):** Add to `agents.defaults.sandbox.docker.env` in OpenClaw config
- **Host:** Add to `env.vars` in OpenClaw config

### Getting API Credentials

1. Visit https://developers.naver.com/
2. Register an application
3. Enable "검색" (Search) API
4. Copy Client ID and Client Secret
5. Add credentials to appropriate config section (see above)

## Common Use Cases

### Latest news on a topic

```bash
python scripts/search_news.py "AI 인공지능" --display 20 --sort date
```

### Search with relevance ranking

```bash
python scripts/search_news.py "삼성전자" --sort sim
```

### Filter by time (only recent news)

```bash
# News published after 9 AM today
python scripts/search_news.py "경제" --display 50 --sort sim --after "2026-01-29T09:00:00+09:00"

# News from the last hour (programmatic use)
python scripts/search_news.py "속보" --after "$(date -u -d '1 hour ago' '+%Y-%m-%dT%H:%M:%S%z')"
```

### Auto-pagination for guaranteed minimum results

```bash
# Fetch at least 30 results (automatically requests multiple pages if needed)
python scripts/search_news.py "AI" --sort sim --after "2026-01-29T09:00:00+09:00" --min-results 30 --display 50

# Limit to 3 pages maximum
python scripts/search_news.py "게임" --min-results 50 --max-pages 3
```

**How auto-pagination works:**
1. Fetches first page (e.g., 50 results)
2. Applies date filter (e.g., 10 results remain)
3. If below `--min-results`, automatically fetches next page
4. Stops when minimum is reached or `--max-pages` limit hit

### Pagination for more results

```bash
# First 10 results
python scripts/search_news.py "경제" --display 10 --start 1

# Next 10 results
python scripts/search_news.py "경제" --display 10 --start 11
```

## Using in Python Code

Import and use the search function directly:

```python
from scripts.search_news import search_news

result = search_news(
    query="경제 뉴스",
    display=10,
    sort="date"
)

for item in result["items"]:
    print(item["title"])
    print(item["description"])
    print(item["link"])
```

## API Details

For complete API reference including response structure, error codes, and rate limits, see:

**[references/api.md](references/api.md)**

## Notes

- Search queries must be UTF-8 encoded
- Results include `<b>` tags around search term matches (strip them for clean text)
- Daily limit: 25,000 API calls per application
- `link` field may point to Naver News or original source depending on availability

## [Additional Markdown]

### README.md

# 📰 Naver News Search

Search Korean news articles using the Naver Search API.

## What is this?

This skill enables OpenClaw agents to search, filter, and collect Korean news articles from Naver News. It's designed for building automated workflows like daily news summaries, topic monitoring, and news aggregation.

## Key Capabilities

- Search news by keywords with relevance or date-based sorting
- Filter articles by publication time to avoid duplicates
- Auto-pagination to ensure sufficient results
- JSON output for easy integration with automation systems
- Support for up to 25,000 API calls per day

## Use Cases

- **Daily news summaries**: Automatically collect and curate news across multiple topics
- **Topic monitoring**: Track specific subjects with time-based filtering
- **Breaking news alerts**: Monitor recent articles in near real-time
- **Custom news feeds**: Aggregate news for specific interests

## Documentation

- **[SKILL.md](SKILL.md)** - Complete technical reference and usage guide
- **[examples/daily-summary.md](examples/daily-summary.md)** - Real-world automation workflow
- **[references/api.md](references/api.md)** - Naver News API documentation

## Getting Started

See [SKILL.md](SKILL.md) for setup instructions, API credentials, and detailed usage examples.

## Real-World Example

The [examples/daily-summary.md](examples/daily-summary.md) document shows a complete production workflow that collects 100+ articles, filters by time, selects top stories using priority criteria, and formats them as a daily summary. This is the actual workflow used for automated morning news digests.

### examples/daily-summary.md

# Daily News Summary Example

This is a real-world example of how the naver-news skill is used for automated daily news summaries.

## Workflow Overview

1. **Collect** news articles by category using time filters
2. **Select** top articles based on priority criteria
3. **Format** as a concise summary for daily consumption

## Step 1: Collect News Articles

Collect sufficient recent articles using auto-pagination:

### IT News (Target: 30+ articles → Select 3)

```bash
python3 scripts/search_news.py "인공지능 IT" \
  --display 50 \
  --sort sim \
  --after "2026-01-31T09:00:00+09:00" \
  --min-results 30 \
  --json
```

### Game News (Target: 30+ articles → Select 3)

```bash
python3 scripts/search_news.py "게임" \
  --display 50 \
  --sort sim \
  --after "2026-01-31T09:00:00+09:00" \
  --min-results 30 \
  --json
```

### General News (Target: 50+ articles → Select 5)

```bash
python3 scripts/search_news.py "경제 정치 외교" \
  --display 50 \
  --sort sim \
  --after "2026-01-31T09:00:00+09:00" \
  --min-results 50 \
  --json
```

### Why These Parameters Work

- `--sort sim`: Prioritizes **relevance** over recency (finds most important recent news)
- `--after`: Filters out articles published before the last run (no duplicates)
- `--min-results`: Auto-fetches multiple pages if time filter reduces results
- `--display 50`: Balances API efficiency with pagination needs
- `--json`: Enables programmatic processing for selection

## Step 2: Selection Criteria

From collected articles, select only the most important ones:

### IT News Priority

**High Priority:**
- AI/ML technological advances, new model releases
- Major product launches from key tech companies
- IT policy and regulatory changes
- Security incidents, large-scale cyberattacks
- Cloud/SaaS infrastructure news

**Low Priority:**
- Routine personnel announcements (except C-level)
- Minor company activities
- Repetitive earnings reports

### Game News Priority

**High Priority:**
- Major game releases, large-scale updates
- Industry policy and regulatory changes
- Esports tournaments, league news
- M&A deals, strategic partnerships
- Global hit records, awards

**Low Priority:**
- Small patches, event announcements
- Indie game releases (except award-winners)
- Marketing-focused articles

### General News Priority

**High Priority:**
- Economic policy affecting Korea (interest rates, exchange rates)
- Diplomatic summits, international relations
- Global economic issues (US/China/Japan policy)
- Major legislation, policy announcements
- International conflicts, security issues
- Major corporate announcements

**Low Priority:**
- Local news without national impact
- Routine events, commemorations
- Entertainment, sports (except historic events)

### Selection Guidelines

1. **Timeliness**: Recent events take priority
2. **Impact**: News affecting many people
3. **Novelty**: First announcements, exclusive reports
4. **Continuity**: New developments in ongoing major issues

## Step 3: Output Format

Format selected articles as a concise summary:

```markdown
# 🌅 Morning News Summary - January 31, 2026

## 🤖 IT News

### 1. [Article Title]
Key summary (1-2 sentences, must explain why it matters)
Published: 09:30 | Source: <https://example.com>

### 2. [Article Title]
Key summary...
Published: 10:15 | Source: <https://example.com>

### 3. [Article Title]
Key summary...
Published: 11:20 | Source: <https://example.com>

***

## 🎮 Game News

### 1. [Article Title]
Key summary...
Published: 09:00 | Source: <https://example.com>

### 2. [Article Title]
Key summary...
Published: 10:30 | Source: <https://example.com>

### 3. [Article Title]
Key summary...
Published: 11:00 | Source: <https://example.com>

***

## 📰 General News (Economy, Politics, Diplomacy)

### 1. [Article Title]
Key summary...
Published: 08:00 | Source: <https://example.com>

### 2. [Article Title]
Key summary...
Published: 09:15 | Source: <https://example.com>

### 3. [Article Title]
Key summary...
Published: 10:00 | Source: <https://example.com>

### 4. [Article Title]
Key summary...
Published: 10:45 | Source: <https://example.com>

### 5. [Article Title]
Key summary...
Published: 11:30 | Source: <https://example.com>

***

## 🔍 Summary
Concise overview of today's key trends and insights...
```

## Best Practices

1. **Include links**: Always provide source URLs (wrapped in `<>` to prevent embeds)
2. **Explain importance**: Each article should mention *why* it matters
3. **Be concise**: 1-2 sentences per article, focus on essentials
4. **Simplify technical terms**: Make content accessible
5. **No process talk**: Deliver results only, skip explanations like "I collected..." or "I will select..."

## Automation Integration

This workflow can be automated using OpenClaw's cron system:

- **Schedule**: Run at a specific time daily (e.g., 9:00 AM)
- **State tracking**: Store last execution time in `memory/news-state.json`
- **Configuration**: Define collection and selection criteria in prompt files
- **Output**: Format and deliver summary message automatically

Example `memory/news-state.json`:
```json
{
  "lastRunAt": "2026-01-31T09:00:00+09:00"
}
```

Read this file at the start of each run and use the timestamp as the `--after` parameter to avoid duplicate articles. After completing the summary, update the file with the current timestamp.

### references/api.md

# Naver News Search API Reference

## API Endpoint

```
https://openapi.naver.com/v1/search/news.json
```

## Authentication

Required HTTP Headers:
- `X-Naver-Client-Id`: Application Client ID
- `X-Naver-Client-Secret`: Application Client Secret

Get credentials at: https://developers.naver.com/

## Request Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| query | String | Yes | Search query (UTF-8 encoded) |
| display | Integer | No | Results per page (1-100, default: 10) |
| start | Integer | No | Start position (1-1000, default: 1) |
| sort | String | No | Sort method: `sim` (relevance) or `date` (date, default) |

## Response Structure

```json
{
  "lastBuildDate": "Mon, 26 Sep 2016 11:01:35 +0900",
  "total": 2566589,
  "start": 1,
  "display": 10,
  "items": [
    {
      "title": "기사 제목 (<b> 태그로 검색어 강조)",
      "originallink": "http://example.com/article",
      "link": "http://openapi.naver.com/...",
      "description": "기사 요약 (<b> 태그로 검색어 강조)",
      "pubDate": "Mon, 26 Sep 2016 07:50:00 +0900"
    }
  ]
}
```

## Response Fields

- `lastBuildDate`: Search timestamp
- `total`: Total number of results
- `start`: Start position
- `display`: Number of results returned
- `items`: Array of news articles
  - `title`: Article title (search terms wrapped in `<b>` tags)
  - `originallink`: Original article URL
  - `link`: Naver News URL (or original if not on Naver)
  - `description`: Article summary (search terms wrapped in `<b>` tags)
  - `pubDate`: Publication date

## Error Codes

| Code | HTTP Status | Message | Description |
|------|-------------|---------|-------------|
| SE01 | 400 | Incorrect query request | Check URL protocol/parameters |
| SE02 | 400 | Invalid display value | display must be 1-100 |
| SE03 | 400 | Invalid start value | start must be 1-1000 |
| SE04 | 400 | Invalid sort value | sort must be 'sim' or 'date' |
| SE06 | 400 | Malformed encoding | Query must be UTF-8 |
| SE05 | 404 | Invalid search api | Check API URL |
| SE99 | 500 | System Error | Server error |

## Rate Limits

- 25,000 calls per day per application

## Example Request

```bash
curl "https://openapi.naver.com/v1/search/news.json?query=주식&display=10&start=1&sort=date" \
  -H "X-Naver-Client-Id: YOUR_CLIENT_ID" \
  -H "X-Naver-Client-Secret: YOUR_CLIENT_SECRET"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "steamb23",
  "slug": "naver-news",
  "displayName": "Naver news Search",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769876205471,
    "commit": "https://github.com/clawdbot/skills/commit/beb2693a8fae9c9292d4595444158c706eda9971"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769699280291,
      "commit": "https://github.com/clawdbot/skills/commit/4f14c531215d62535989ed556546132cfab9190d"
    }
  ]
}
```

### scripts/search_news.py

```python
#!/usr/bin/env python3
"""
Naver News Search Script
Search Naver News using the Naver Search API.

Usage:
    python search_news.py <query> [--display N] [--start N] [--sort sim|date]

Environment Variables:
    NAVER_CLIENT_ID: Naver API Client ID (required)
    NAVER_CLIENT_SECRET: Naver API Client Secret (required)
"""

import os
import sys
import json
import urllib.request
import urllib.parse
import argparse
from typing import Optional
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

def search_news(
    query: str,
    display: int = 10,
    start: int = 1,
    sort: str = "date",
    client_id: Optional[str] = None,
    client_secret: Optional[str] = None
) -> dict:
    """
    Search Naver News API.
    
    Args:
        query: Search query (UTF-8)
        display: Number of results (1-100, default: 10)
        start: Start position (1-1000, default: 1)
        sort: Sort method ('sim' for relevance, 'date' for date, default: 'date')
        client_id: Naver API Client ID (defaults to env var NAVER_CLIENT_ID)
        client_secret: Naver API Client Secret (defaults to env var NAVER_CLIENT_SECRET)
    
    Returns:
        dict: API response containing news items
    """
    # Get credentials
    client_id = client_id or os.environ.get("NAVER_CLIENT_ID")
    client_secret = client_secret or os.environ.get("NAVER_CLIENT_SECRET")
    
    if not client_id or not client_secret:
        raise ValueError(
            "Naver API credentials not found. "
            "Set NAVER_CLIENT_ID and NAVER_CLIENT_SECRET environment variables."
        )
    
    # Validate parameters
    if not (1 <= display <= 100):
        raise ValueError(f"display must be between 1 and 100, got {display}")
    if not (1 <= start <= 1000):
        raise ValueError(f"start must be between 1 and 1000, got {start}")
    if sort not in ["sim", "date"]:
        raise ValueError(f"sort must be 'sim' or 'date', got {sort}")
    
    # Build URL
    enc_query = urllib.parse.quote(query)
    url = f"https://openapi.naver.com/v1/search/news.json?query={enc_query}&display={display}&start={start}&sort={sort}"
    
    # Make request
    request = urllib.request.Request(url)
    request.add_header("X-Naver-Client-Id", client_id)
    request.add_header("X-Naver-Client-Secret", client_secret)
    
    try:
        with urllib.request.urlopen(request) as response:
            if response.status == 200:
                return json.loads(response.read().decode("utf-8"))
            else:
                raise Exception(f"API request failed with status {response.status}")
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        raise Exception(f"API error {e.code}: {error_body}")

def filter_by_date(items: list, after: Optional[str] = None) -> list:
    """
    Filter news items by publication date.
    
    Args:
        items: List of news items from API
        after: ISO 8601 datetime string (e.g., "2026-01-29T09:00:00+09:00")
               Only items published after this time will be included.
    
    Returns:
        list: Filtered news items
    """
    if not after:
        return items
    
    # Parse the after datetime
    try:
        after_dt = datetime.fromisoformat(after)
    except ValueError:
        raise ValueError(f"Invalid datetime format for --after: {after}. Use ISO 8601 format (e.g., 2026-01-29T09:00:00+09:00)")
    
    filtered = []
    for item in items:
        pub_date_str = item.get("pubDate", "")
        if not pub_date_str:
            continue
        
        try:
            # Parse RFC 2822 date format (e.g., "Wed, 29 Jan 2026 09:00:00 +0900")
            pub_dt = parsedate_to_datetime(pub_date_str)
            
            # Compare datetimes
            if pub_dt > after_dt:
                filtered.append(item)
        except (ValueError, TypeError):
            # If parsing fails, include the item to be safe
            filtered.append(item)
    
    return filtered

def format_news_item(item: dict, index: int) -> str:
    """Format a single news item for display."""
    title = item.get("title", "").replace("<b>", "").replace("</b>", "")
    description = item.get("description", "").replace("<b>", "").replace("</b>", "")
    link = item.get("link", "")
    pub_date = item.get("pubDate", "")
    
    return f"""
[{index}] {title}
    발행: {pub_date}
    요약: {description}
    링크: {link}
""".strip()

def main():
    parser = argparse.ArgumentParser(description="Search Naver News")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--display", type=int, default=10, help="Number of results per page (1-100)")
    parser.add_argument("--start", type=int, default=1, help="Start position (1-1000)")
    parser.add_argument("--sort", choices=["sim", "date"], default="date", help="Sort method")
    parser.add_argument("--after", help="Only show news published after this time (ISO 8601 format, e.g., 2026-01-29T09:00:00+09:00)")
    parser.add_argument("--min-results", type=int, help="Minimum number of results to fetch (auto-pagination if needed)")
    parser.add_argument("--max-pages", type=int, default=5, help="Maximum number of pages to try (default: 5)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    
    args = parser.parse_args()
    
    try:
        all_items = []
        current_start = args.start
        page_count = 0
        total = 0
        
        # Auto-pagination loop if min-results is specified
        while True:
            page_count += 1
            
            # Fetch current page
            result = search_news(
                query=args.query,
                display=args.display,
                start=current_start,
                sort=args.sort
            )
            
            total = result.get("total", 0)
            items = result.get("items", [])
            
            # Filter by date if --after is specified
            if args.after:
                items = filter_by_date(items, args.after)
            
            all_items.extend(items)
            
            # Check if we should continue pagination
            should_continue = False
            if args.min_results and len(all_items) < args.min_results:
                # Need more results
                if page_count < args.max_pages and len(result.get("items", [])) > 0:
                    # More pages available
                    should_continue = True
            
            if not should_continue:
                break
            
            # Move to next page
            current_start += args.display
            
            # Don't exceed API limit (start max is 1000)
            if current_start > 1000:
                break
        
        # Output results
        if args.json:
            output = {
                "total": total,
                "items": all_items,
                "filtered_count": len(all_items),
                "pages_fetched": page_count
            }
            print(json.dumps(output, ensure_ascii=False, indent=2))
        else:
            print(f"검색 결과: 총 {total:,}건 (표시: {len(all_items)}건, {page_count}페이지)\n")
            
            for i, item in enumerate(all_items, 1):
                print(format_news_item(item, i))
                if i < len(all_items):
                    print("\n" + "-" * 80 + "\n")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
```

