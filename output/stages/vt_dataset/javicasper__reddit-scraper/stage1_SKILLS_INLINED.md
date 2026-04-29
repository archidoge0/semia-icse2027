---
name: reddit
description: "Read and search Reddit posts via web scraping of old.reddit.com. Use when Clawdbot needs to browse Reddit content - read posts from subreddits, search for topics, monitor specific communities. Read-only access with no posting or comments."
---

# Reddit Skill 📰

Read and search Reddit posts using the public JSON API. No API key required.

## Quick Start

```bash
# Read top posts from a subreddit
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit LocalLLaMA --limit 5

# Search for posts
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --search "clawdbot" --limit 5

# Read newest posts
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit ClaudeAI --sort nuevos --limit 5
```

## Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--subreddit` | `-s` | Subreddit name (without r/) | - |
| `--search` | `-q` | Search query | - |
| `--sort` | - | Sort: hot, new, top, populares, nuevos, rising | top |
| `--time` | `-t` | Time filter: hour, day, week, month, year, all | day |
| `--limit` | `-n` | Number of posts (max 100) | 25 |
| `--json` | `-j` | Output as JSON | false |
| `--verbose` | `-v` | Show post preview text | false |

## Examples

### Read subreddit posts
```bash
# Top posts of the day (default)
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit programming

# Hot posts
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit programming --sort hot

# New posts
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit programming --sort nuevos

# Top posts of the week
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit programming --sort top --time week
```

### Search posts
```bash
# Search all of Reddit
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --search "machine learning"

# Search within a subreddit
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit selfhosted --search "docker"

# Search with time filter
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --search "AI news" --time week
```

### JSON output
```bash
# Get raw JSON data for processing
python3 /root/clawd/skills/reddit/scripts/reddit_scraper.py --subreddit technology --limit 3 --json
```

## Output Fields (JSON)

- `title`: Post title
- `author`: Username
- `score`: Upvotes (net)
- `num_comments`: Comment count
- `url`: Link URL
- `permalink`: Reddit discussion URL
- `subreddit`: Subreddit name
- `created_utc`: Unix timestamp
- `selftext`: Post text (first 200 chars)
- `upvote_ratio`: Upvote percentage (0-1)

## Limitations

- **Read-only**: Cannot post, comment, or vote
- **Rate limits**: Reddit may rate-limit if too many requests
- **No auth**: Some content may be restricted

## Technical Details

See [TECHNICAL.md](references/TECHNICAL.md) for implementation details.

## [Additional Markdown]

### references/TECHNICAL.md

# Reddit Skill - Technical Details

## Method

Uses Reddit's **public JSON API** (no authentication required).

**Endpoints:**
- Subreddit: `https://www.reddit.com/r/{subreddit}/{sort}.json`
- Search: `https://www.reddit.com/search.json?q={query}`
- Subreddit search: `https://www.reddit.com/r/{subreddit}/search.json?q={query}&restrict_sr=on`

## Dependencies

```bash
# System package (already installed)
apt-get install python3-requests
```

## How It Works

1. Sends HTTP GET request to Reddit's JSON API
2. Parses JSON response
3. Extracts post data: title, author, score, comments, URL, etc.
4. Filters out promoted posts
5. Formats output (text or JSON)

## API Response Format

Reddit returns JSON with this structure:
```json
{
  "kind": "Listing",
  "data": {
    "children": [
      {
        "kind": "t3",
        "data": {
          "title": "...",
          "author": "...",
          "score": 123,
          ...
        }
      }
    ]
  }
}
```

## Rate Limiting

Reddit's JSON API has rate limits:
- ~60 requests per minute (unauthenticated)
- Use `--limit` to reduce requests
- Add delays between multiple requests if needed

## Known Issues

### 403 Forbidden
- Reddit occasionally blocks requests
- Try again in a few minutes
- May need different User-Agent

### Empty Results
- Subreddit may be private or quarantined
- Search query may be too specific

## Previous Versions

**v1 (Web Scraping)**
- Scraped old.reddit.com HTML
- Issues with subreddit name extraction
- Search didn't work reliably

**v2 (JSON API) - Current**
- Uses public JSON API
- More reliable and faster
- Full search support


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "javicasper",
  "slug": "reddit-scraper",
  "displayName": "Reddit Scraper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769552693110,
    "commit": "https://github.com/clawdbot/skills/commit/d96697b414a0fb0a89bf6a78307f9e7297695956"
  },
  "history": []
}
```

### scripts/reddit_scraper.py

```python
#!/usr/bin/env python3
"""
Reddit Scraper - Read and search Reddit posts via Reddit's public JSON API (no API key needed)
"""

import argparse
import json
import sys
from datetime import datetime
import time

try:
    import requests
except ImportError:
    print("Error: Missing requests library")
    print("Install with: apt-get install python3-requests")
    sys.exit(1)


class RedditScraper:
    BASE_URL = "https://www.reddit.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Clawdbot/1.0 (Reddit Reader; +https://github.com/clawdbot)'
        })

    def get_subreddit_posts(self, subreddit, sort='top', limit=25, time_filter='day'):
        """Fetch posts from a subreddit using JSON API"""
        sort_map = {
            'hot': 'hot',
            'new': 'new',
            'top': 'top',
            'populares': 'top',
            'nuevos': 'new',
            'rising': 'rising',
        }
        
        sort_param = sort_map.get(sort, 'top')
        url = f"{self.BASE_URL}/r/{subreddit}/{sort_param}.json"
        
        params = {'limit': limit}
        if sort_param == 'top':
            params['t'] = time_filter  # hour, day, week, month, year, all
            
        return self._fetch_json(url, params)

    def search_posts(self, query, subreddit=None, limit=25, sort='relevance', time_filter='all'):
        """Search for posts using JSON API"""
        if subreddit:
            url = f"{self.BASE_URL}/r/{subreddit}/search.json"
            params = {
                'q': query,
                'restrict_sr': 'on',
                'limit': limit,
                'sort': sort,
                't': time_filter
            }
        else:
            url = f"{self.BASE_URL}/search.json"
            params = {
                'q': query,
                'limit': limit,
                'sort': sort,
                't': time_filter
            }
            
        return self._fetch_json(url, params)

    def _fetch_json(self, url, params=None):
        """Fetch and parse posts from Reddit JSON API"""
        all_posts = []

        try:
            response = self.session.get(url, params=params, timeout=15)
            response.raise_for_status()
            
            data = response.json()
            
            # Handle different response formats
            if 'data' in data and 'children' in data['data']:
                children = data['data']['children']
            else:
                return all_posts
                
            for child in children:
                if child.get('kind') == 't3':  # t3 = link/post
                    post_data = child.get('data', {})
                    post = self._parse_post(post_data)
                    if post:
                        all_posts.append(post)

        except requests.RequestException as e:
            print(f"Error fetching {url}: {e}", file=sys.stderr)
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON: {e}", file=sys.stderr)

        return all_posts

    def _parse_post(self, data):
        """Extract relevant fields from post data"""
        try:
            # Skip promoted posts
            if data.get('promoted', False):
                return None
            
            # Get selftext (no truncation)
            selftext = data.get('selftext', '') or ''
                
            # Build short URL using redd.it
            post_id = data.get('id', '')
            short_url = f"https://redd.it/{post_id}" if post_id else f"https://reddit.com{data.get('permalink', '')}"
            
            return {
                'title': data.get('title', ''),
                'author': data.get('author', '[deleted]'),
                'score': data.get('score', 0),
                'num_comments': data.get('num_comments', 0),
                'url': short_url,
                'subreddit': data.get('subreddit', ''),
                'created_utc': int(data.get('created_utc', time.time())),
                'flair': data.get('link_flair_text', ''),
                'selftext': selftext,
                'is_self': data.get('is_self', False),
                'upvote_ratio': data.get('upvote_ratio', 0),
            }
        except Exception as e:
            print(f"Error parsing post: {e}", file=sys.stderr)
            return None


def format_posts(posts, as_json=False, verbose=False):
    """Format and display posts"""
    if not posts:
        print("No posts found.")
        return

    if as_json:
        print(json.dumps(posts, indent=2))
    else:
        for i, post in enumerate(posts, 1):
            created = datetime.fromtimestamp(post.get('created_utc', 0)).strftime('%Y-%m-%d %H:%M')
            subreddit = post.get('subreddit', 'unknown')
            author = post.get('author', 'unknown')
            ratio = post.get('upvote_ratio', 0)
            flair = post.get('flair', '')
            
            # Title with flair
            title = post.get('title', 'N/A')
            if flair:
                print(f"\n{i}. [{flair}] {title}")
            else:
                print(f"\n{i}. {title}")
                
            print(f"   r/{subreddit}")
            print(f"   🔼 {post.get('score', 0)} ({int(ratio*100)}%) • 💬 {post.get('num_comments', 0)} • {created}")
            
            # Always show post URL (permalink)
            print(f"   {post.get('url', '')}")
                
            # Show selftext summary if available
            selftext = post.get('selftext', '')
            if selftext:
                preview = selftext.replace('\n', ' ').strip()
                if preview:
                    print(f"   📝 {preview}")


def main():
    parser = argparse.ArgumentParser(description='Reddit Scraper - Read and search Reddit posts (JSON API)')
    parser.add_argument('--subreddit', '-s', help='Subreddit name (without r/)')
    parser.add_argument('--search', '-q', help='Search query')
    parser.add_argument('--sort', choices=['hot', 'new', 'top', 'populares', 'nuevos', 'rising'], default='top',
                    help='Sort order (default: top)')
    parser.add_argument('--time', '-t', choices=['hour', 'day', 'week', 'month', 'year', 'all'], default='day',
                    help='Time filter for top/search (default: day)')
    parser.add_argument('--limit', '-n', type=int, default=25,
                    help='Number of posts to fetch (default: 25)')
    parser.add_argument('--json', '-j', action='store_true',
                    help='Output as JSON')
    parser.add_argument('--verbose', '-v', action='store_true',
                    help='Show post preview text')

    args = parser.parse_args()

    scraper = RedditScraper()

    if args.search:
        posts = scraper.search_posts(args.search, args.subreddit, args.limit, 
                                     sort='relevance' if args.sort == 'top' else args.sort,
                                     time_filter=args.time)
        format_posts(posts, args.json, args.verbose)
    elif args.subreddit:
        posts = scraper.get_subreddit_posts(args.subreddit, args.sort, args.limit, args.time)
        format_posts(posts, args.json, args.verbose)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
```

