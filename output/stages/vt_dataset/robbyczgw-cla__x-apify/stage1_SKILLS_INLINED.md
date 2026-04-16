---
name: x-apify
version: 1.0.3
description: Fetch X/Twitter data via Apify actors. Search tweets, get user profiles, retrieve specific tweets with replies. Features local caching to save API costs. Works from any IP via Apify's proxy infrastructure.
tags: [twitter, x, apify, tweets, social-media, search, scraping, caching]
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":{"APIFY_API_TOKEN":{"required":true,"description":"Apify API token from https://console.apify.com/account/integrations"},"APIFY_ACTOR_ID":{"required":false,"default":"quacker~twitter-scraper","description":"Apify actor ID to use (default: quacker~twitter-scraper)"},"X_APIFY_CACHE_DIR":{"required":false,"description":"Custom cache directory (default: .cache/ in skill dir)"}}}}}
---

# x-apify

Fetch X/Twitter data via Apify API (search tweets, user profiles, specific tweets).

## Why Apify?

X/Twitter's official API is expensive and restrictive. Apify provides reliable access to public tweet data through its actor ecosystem, with residential proxy support.

## Free Tier

- **$5/month free credits** (no credit card required)
- Cost varies by actor usage
- Perfect for personal use

## Links

- [Apify Pricing](https://apify.com/pricing)
- [Get API Key](https://console.apify.com/account/integrations)
- [Twitter Scraper Actor](https://apify.com/quacker/twitter-scraper)

## Setup

1. Create free Apify account: https://apify.com/
2. Get your API token: https://console.apify.com/account/integrations
3. Set environment variable:

```bash
# Add to ~/.bashrc or ~/.zshrc
export APIFY_API_TOKEN="apify_api_YOUR_TOKEN_HERE"

# Or use .env file (never commit this!)
echo 'APIFY_API_TOKEN=apify_api_YOUR_TOKEN_HERE' >> .env
```

## Usage

### Search Tweets

```bash
# Search for tweets containing keywords
python3 scripts/fetch_tweets.py --search "artificial intelligence"

# Search with hashtags
python3 scripts/fetch_tweets.py --search "#AI #MachineLearning"

# Limit results
python3 scripts/fetch_tweets.py --search "OpenAI" --max-results 10
```

### User Profiles

```bash
# Get tweets from a specific user
python3 scripts/fetch_tweets.py --user "elonmusk"

# Multiple users (comma-separated)
python3 scripts/fetch_tweets.py --user "OpenAI,AnthropicAI"
```

### Specific Tweet

```bash
# Get a specific tweet and its replies
python3 scripts/fetch_tweets.py --url "https://x.com/user/status/123456789"

# Also works with twitter.com URLs
python3 scripts/fetch_tweets.py --url "https://twitter.com/user/status/123456789"
```

### Output Formats

```bash
# JSON output (default)
python3 scripts/fetch_tweets.py --search "query" --format json

# Summary format (human-readable)
python3 scripts/fetch_tweets.py --search "query" --format summary

# Save to file
python3 scripts/fetch_tweets.py --search "query" --output results.json
```

### Caching

Tweets are cached locally by default to save API costs.

```bash
# First request: fetches from Apify (costs credits)
python3 scripts/fetch_tweets.py --search "query"

# Second request: uses cache (FREE!)
python3 scripts/fetch_tweets.py --search "query"
# Output: [cached] Results for: query

# Bypass cache (force fresh fetch)
python3 scripts/fetch_tweets.py --search "query" --no-cache

# View cache stats
python3 scripts/fetch_tweets.py --cache-stats

# Clear all cached results
python3 scripts/fetch_tweets.py --clear-cache
```

Cache TTL:
- Search results: 1 hour
- User profiles: 24 hours
- Specific tweets: 24 hours

Cache location: `.cache/` in skill directory (override with `X_APIFY_CACHE_DIR` env var)

## Output Examples

### JSON Format

```json
{
  "query": "OpenAI",
  "mode": "search",
  "fetched_at": "2026-02-11T10:30:00Z",
  "count": 20,
  "tweets": [
    {
      "id": "1234567890",
      "text": "OpenAI just announced...",
      "author": "techreporter",
      "author_name": "Tech Reporter",
      "created_at": "2026-02-11T09:00:00Z",
      "likes": 1500,
      "retweets": 300,
      "replies": 50,
      "url": "https://x.com/techreporter/status/1234567890"
    }
  ]
}
```

### Summary Format

```
=== X/Twitter Search Results ===
Query: OpenAI
Fetched: 2026-02-11 10:30:00 UTC
Results: 20 tweets

---
@techreporter (Tech Reporter)
2026-02-11 09:00
OpenAI just announced...
[Likes: 1500 | RTs: 300 | Replies: 50]
https://x.com/techreporter/status/1234567890

---
...
```

## Error Handling

The script handles common errors:
- Invalid search query
- User not found
- Tweet not found
- API quota exceeded
- Network errors

## Metadata

```yaml
metadata:
  openclaw:
    emoji: "X"
    requires:
      env:
        APIFY_API_TOKEN: required
        APIFY_ACTOR_ID: optional
        X_APIFY_CACHE_DIR: optional
      bins:
        - python3
```

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.0.1] - 2026-02-11

### Fixed

- Switched default actor from `apidojo~tweet-scraper` (returning `{"noResults": true}`) to `quacker~twitter-scraper`
- Updated actor input payloads to match `quacker~twitter-scraper` API:
  - Search: `searchTerms` + `maxItems`
  - User: `startUrls` + `maxItems`
  - URL: `startUrls` + `maxItems`
- Updated tweet field mapping to match actor response shape:
  - `id_str` → `id`
  - `text` → `text`
  - `user.screen_name` → `author`
  - `user.name` → `author_name`
  - `created_at` → `created_at`
  - `favorite_count` → `likes`
  - `conversation_count` → `replies`
  - `retweets` set to `0` (field not provided by actor)
- URL generation now consistently builds `https://x.com/{screen_name}/status/{id_str}` when missing
- Updated docs/config metadata to reference `quacker~twitter-scraper`

## [1.0.0] - 2026-02-11

### Added

- **Tweet Search** - Search tweets by keywords, hashtags, mentions
- **User Profiles** - Get tweets from a specific user
- **Tweet Details** - Get a specific tweet + replies by URL
- **Local Caching** - Save API costs with local file cache
  - Search results: 1 hour TTL
  - User profiles: 24 hours TTL
  - Specific tweets: 24 hours TTL
- **Cache Management**
  - `--cache-stats` - View cache statistics
  - `--clear-cache` - Delete all cached results
  - `--no-cache` - Bypass cache for fresh fetch
- **Output Formats**
  - `--format json` - Structured JSON output
  - `--format summary` - Human-readable summary
- **Safety Features**
  - Bearer token auth (not in query string)
  - Query sanitization (control chars, length limits)
  - No hardcoded paths or personal data

### Technical

- Uses `apidojo~tweet-scraper` (Tweet Scraper V2) actor
- Supports `--max-results` to limit results (default 20)
- Supports `--output` to save to file

### README.md

# X/Twitter Data Fetcher (Apify)

Fetch X/Twitter data from anywhere using Apify actors.

## Features

- **Tweet Search** - Search tweets by keywords, hashtags, mentions
- **User Profiles** - Get tweets from specific users, bio, stats
- **Tweet Details** - Get a specific tweet and its replies by URL
- **Local caching** - Repeat requests are FREE (1h for searches, 24h for profiles)
- **Cache management** - `--cache-stats`, `--clear-cache`, `--no-cache`
- JSON or human-readable summary output
- Simple Python script, no SDK needed

## Free Tier

Apify offers **$5/month free credits** - no credit card required!

[Sign up here](https://apify.com/)

## Quick Start

```bash
# 1. Set your API token
export APIFY_API_TOKEN="apify_api_YOUR_TOKEN"

# 2. Search tweets
python3 scripts/fetch_tweets.py --search "artificial intelligence"

# 3. Get user's tweets
python3 scripts/fetch_tweets.py --user "OpenAI"

# 4. Get specific tweet
python3 scripts/fetch_tweets.py --url "https://x.com/user/status/123"
```

## Documentation

See [SKILL.md](SKILL.md) for full documentation, setup instructions, and usage examples.

## Links

- [Apify Free Tier](https://apify.com/pricing) - $5/month free
- [Get API Key](https://console.apify.com/account/integrations)
- [Twitter Scraper Actor](https://apify.com/quacker/twitter-scraper)

## Requirements

- Python 3.6+
- `requests` library (`pip install requests`)
- Apify API token (free)

## Legal Notice

This skill accesses publicly available data via Apify. Users are responsible for compliance with local data protection laws (GDPR etc.) and X/Twitter's Terms of Service.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "robbyczgw-cla",
  "slug": "x-apify",
  "displayName": "X Apify",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770898569426,
    "commit": "https://github.com/openclaw/skills/commit/a97fe5c7d315a98ce76fa70720be2a748797471e"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770835786347,
      "commit": "https://github.com/openclaw/skills/commit/1277bda87a15dd63893780ed15afa7619595f6a4"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770809599416,
      "commit": "https://github.com/openclaw/skills/commit/e02b5fc6cd974b320ca5ba2652e80fca16ce13d4"
    }
  ]
}
```

### package.json

```json
{
  "name": "@openclaw/x-apify",
  "version": "1.0.2",
  "description": "Fetch X/Twitter data via Apify actors. Search tweets, get user profiles, retrieve specific tweets with replies. Features local caching.",
  "author": "robbyczgw-cla",
  "license": "MIT",
  "keywords": [
    "openclaw",
    "skill",
    "twitter",
    "x",
    "apify",
    "tweets",
    "social-media",
    "search",
    "scraping",
    "caching"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/robbyczgw-cla/x-apify.git"
  },
  "homepage": "https://github.com/robbyczgw-cla/x-apify",
  "bugs": {
    "url": "https://github.com/robbyczgw-cla/x-apify/issues"
  },
  "openclaw": {
    "skill": true,
    "triggers": [
      "twitter search",
      "tweet search",
      "x search",
      "get tweets",
      "twitter user"
    ],
    "capabilities": [
      "tweet-search",
      "user-profiles",
      "tweet-retrieval",
      "caching"
    ],
    "requirements": {
      "bins": [
        "python3"
      ],
      "env": {
        "APIFY_API_TOKEN": {
          "required": true,
          "description": "Apify API token"
        },
        "APIFY_ACTOR_ID": {
          "required": false,
          "default": "quacker~twitter-scraper"
        },
        "X_APIFY_CACHE_DIR": {
          "required": false,
          "description": "Custom cache directory"
        }
      }
    }
  },
  "files": [
    "SKILL.md",
    "README.md",
    "scripts/"
  ]
}
```

### scripts/cache.py

```python
#!/usr/bin/env python3
"""
Local file cache for x-apify skill.

Features:
- TTL-based expiration (1h for searches, 24h for profiles)
- JSON file storage
- Cache stats and management
"""

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from config import get_cache_dir, CACHE_TTL_SEARCH, CACHE_TTL_PROFILE, CACHE_TTL_TWEET


def ensure_cache_dir():
    """Create cache directory if it doesn't exist."""
    cache_dir = get_cache_dir()
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir


def get_cache_key(mode, identifier):
    """
    Generate a cache key for the given mode and identifier.
    
    Args:
        mode: 'search', 'user', or 'url'
        identifier: query string, username, or tweet URL
    
    Returns:
        Cache filename (without path)
    """
    # Create a hash for the identifier to handle special characters
    id_hash = hashlib.sha256(identifier.encode('utf-8')).hexdigest()[:16]
    return f"{mode}_{id_hash}.json"


def get_cache_path(mode, identifier):
    """Get the full cache file path."""
    cache_dir = get_cache_dir()
    return cache_dir / get_cache_key(mode, identifier)


def get_ttl_for_mode(mode):
    """Get TTL in seconds for the given mode."""
    if mode == 'search':
        return CACHE_TTL_SEARCH
    elif mode == 'user':
        return CACHE_TTL_PROFILE
    else:  # url/tweet
        return CACHE_TTL_TWEET


def is_cache_valid(cache_data, mode):
    """Check if cached data is still valid (not expired)."""
    if not cache_data:
        return False
    
    fetched_at = cache_data.get('fetched_at')
    if not fetched_at:
        return False
    
    try:
        # Parse ISO format timestamp
        fetch_time = datetime.fromisoformat(fetched_at.replace('Z', '+00:00'))
        now = datetime.now(timezone.utc)
        age_seconds = (now - fetch_time).total_seconds()
        
        ttl = get_ttl_for_mode(mode)
        return age_seconds < ttl
    except (ValueError, TypeError):
        return False


def load_from_cache(mode, identifier):
    """
    Load data from cache if available and not expired.
    
    Returns:
        Cached data dict or None if not cached/expired
    """
    cache_path = get_cache_path(mode, identifier)
    
    if not cache_path.exists():
        return None
    
    try:
        with open(cache_path, 'r', encoding='utf-8') as f:
            cache_data = json.load(f)
        
        if is_cache_valid(cache_data, mode):
            return cache_data
        else:
            # Expired, delete the file
            cache_path.unlink(missing_ok=True)
            return None
            
    except (json.JSONDecodeError, IOError, OSError):
        return None


def save_to_cache(mode, identifier, data):
    """
    Save data to cache.
    
    Args:
        mode: 'search', 'user', or 'url'
        identifier: query string, username, or tweet URL
        data: Data to cache (will add metadata)
    """
    ensure_cache_dir()
    cache_path = get_cache_path(mode, identifier)
    
    # Add cache metadata
    cache_data = {
        'mode': mode,
        'identifier': identifier,
        'fetched_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        **data
    }
    
    try:
        with open(cache_path, 'w', encoding='utf-8') as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)
    except (IOError, OSError) as e:
        print(f"Warning: Could not save to cache: {e}", file=sys.stderr)


def clear_cache():
    """Delete all cached files."""
    cache_dir = get_cache_dir()
    
    if not cache_dir.exists():
        print("Cache directory does not exist.")
        return 0
    
    count = 0
    for cache_file in cache_dir.glob("*.json"):
        try:
            cache_file.unlink()
            count += 1
        except OSError:
            pass
    
    print(f"Cleared {count} cached result(s).")
    return count


def get_cache_stats():
    """Get cache statistics."""
    cache_dir = get_cache_dir()
    
    if not cache_dir.exists():
        return {'count': 0, 'total_size': 0, 'entries': [], 'expired': 0}
    
    entries = []
    total_size = 0
    expired = 0
    
    for cache_file in cache_dir.glob("*.json"):
        size = cache_file.stat().st_size
        total_size += size
        
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            mode = data.get('mode', 'unknown')
            is_valid = is_cache_valid(data, mode)
            
            if not is_valid:
                expired += 1
            
            entries.append({
                'mode': mode,
                'identifier': data.get('identifier', cache_file.stem)[:50],
                'fetched_at': data.get('fetched_at', 'Unknown'),
                'size': size,
                'valid': is_valid,
                'count': data.get('count', 0)
            })
        except (json.JSONDecodeError, IOError):
            entries.append({
                'mode': 'corrupt',
                'identifier': cache_file.stem,
                'fetched_at': 'Unknown',
                'size': size,
                'valid': False,
                'count': 0
            })
    
    return {
        'count': len(entries),
        'total_size': total_size,
        'expired': expired,
        'entries': sorted(entries, key=lambda x: x.get('fetched_at', ''), reverse=True)
    }


def print_cache_stats():
    """Print cache statistics to stderr."""
    stats = get_cache_stats()
    cache_dir = get_cache_dir()
    
    print(f"\nX/Twitter Cache Stats", file=sys.stderr)
    print(f"   Location: {cache_dir}", file=sys.stderr)
    print(f"   Cached entries: {stats['count']} ({stats['expired']} expired)", file=sys.stderr)
    print(f"   Total size: {stats['total_size']:,} bytes ({stats['total_size'] / 1024:.1f} KB)", file=sys.stderr)
    
    if stats['entries']:
        print(f"\n   Recent entries:", file=sys.stderr)
        for e in stats['entries'][:10]:
            status = "" if e['valid'] else " [expired]"
            print(f"   [{e['mode']}] {e['identifier']} ({e['count']} tweets){status}", file=sys.stderr)
        if len(stats['entries']) > 10:
            print(f"   ... and {len(stats['entries']) - 10} more", file=sys.stderr)
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""
Configuration helpers for x-apify skill.
"""

import os
import re
import sys
from pathlib import Path

# API configuration
APIFY_API_BASE = "https://api.apify.com/v2"
DEFAULT_ACTOR_ID = "quacker~twitter-scraper"

# Defaults
DEFAULT_MAX_RESULTS = 20
MAX_QUERY_LENGTH = 500

# Cache TTLs (seconds)
CACHE_TTL_SEARCH = 3600       # 1 hour for searches
CACHE_TTL_PROFILE = 86400     # 24 hours for user profiles
CACHE_TTL_TWEET = 86400       # 24 hours for specific tweets


def get_skill_dir():
    """Get the skill root directory."""
    return Path(__file__).parent.parent


def get_api_token():
    """Get Apify API token from environment."""
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        print("Error: APIFY_API_TOKEN environment variable not set.", file=sys.stderr)
        print("\nSetup instructions:", file=sys.stderr)
        print("1. Create free account: https://apify.com/", file=sys.stderr)
        print("2. Get API token: https://console.apify.com/account/integrations", file=sys.stderr)
        print("3. Export: export APIFY_API_TOKEN='apify_api_YOUR_TOKEN'", file=sys.stderr)
        sys.exit(1)
    return token


def get_actor_id():
    """Get Apify actor ID from environment or use default."""
    return os.environ.get("APIFY_ACTOR_ID", DEFAULT_ACTOR_ID)


def get_cache_dir():
    """Get cache directory from environment or use default."""
    env_dir = os.environ.get("X_APIFY_CACHE_DIR")
    if env_dir:
        return Path(env_dir)
    return get_skill_dir() / ".cache"


def sanitize_query(query):
    """
    Sanitize search query for safety.
    
    - Removes control characters
    - Limits length
    - Strips whitespace
    """
    if not query:
        return ""
    
    # Remove control characters (except normal whitespace)
    query = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', query)
    
    # Remove unicode control characters
    query = re.sub(r'[\u200b-\u200f\u2028-\u202f\u2060-\u206f\ufeff]', '', query)
    
    # Limit length
    if len(query) > MAX_QUERY_LENGTH:
        query = query[:MAX_QUERY_LENGTH]
    
    return query.strip()


def sanitize_username(username):
    """
    Sanitize Twitter/X username.
    
    - Removes @ prefix if present
    - Validates format
    - Limits length
    """
    if not username:
        return ""
    
    # Remove @ prefix
    username = username.lstrip('@')
    
    # Remove control characters
    username = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', username)
    
    # Twitter usernames: alphanumeric and underscores, max 15 chars
    username = re.sub(r'[^a-zA-Z0-9_]', '', username)
    
    return username[:15]


def extract_tweet_id(url):
    """
    Extract tweet ID from X/Twitter URL.
    
    Supports:
    - https://x.com/user/status/123456789
    - https://twitter.com/user/status/123456789
    - https://mobile.twitter.com/user/status/123456789
    """
    if not url:
        return None
    
    # Match status ID in URL
    match = re.search(r'/status/(\d+)', url)
    if match:
        return match.group(1)
    
    # Maybe it's just the tweet ID
    if re.match(r'^\d{10,}$', url):
        return url
    
    return None


def extract_username_from_url(url):
    """Extract username from X/Twitter profile URL."""
    if not url:
        return None
    
    # Match username in URL path
    match = re.search(r'(?:twitter\.com|x\.com)/([a-zA-Z0-9_]+)(?:/|$|\?)', url)
    if match:
        username = match.group(1)
        # Exclude reserved paths
        if username.lower() not in ('status', 'search', 'explore', 'home', 'i', 'intent'):
            return username
    
    return None
```

### scripts/fetch_tweets.py

```python
#!/usr/bin/env python3
"""
Fetch X/Twitter data via Apify API with local caching.

Usage:
    python3 fetch_tweets.py --search "query"
    python3 fetch_tweets.py --user "username"
    python3 fetch_tweets.py --url "https://x.com/user/status/123"
    python3 fetch_tweets.py --cache-stats
    python3 fetch_tweets.py --clear-cache

Requires:
    - APIFY_API_TOKEN environment variable
    - requests library (pip install requests)
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone

# Add scripts directory to path for imports
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import requests
except ImportError:
    print("Error: 'requests' library not installed.", file=sys.stderr)
    print("Install with: pip install requests", file=sys.stderr)
    sys.exit(1)

from config import (
    APIFY_API_BASE,
    DEFAULT_MAX_RESULTS,
    get_api_token,
    get_actor_id,
    sanitize_query,
    sanitize_username,
    extract_tweet_id,
    extract_username_from_url,
)
from cache import (
    load_from_cache,
    save_to_cache,
    clear_cache,
    print_cache_stats,
)


def run_apify_actor(input_data, api_token):
    """
    Run the Apify actor and return results.
    
    Args:
        input_data: Actor input configuration
        api_token: Apify API token
    
    Returns:
        List of tweet objects from the actor
    """
    actor_id = get_actor_id()
    run_url = f"{APIFY_API_BASE}/acts/{actor_id}/runs"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_token}"
    }
    
    try:
        # Start the run
        response = requests.post(
            run_url,
            headers=headers,
            json=input_data,
            timeout=30
        )
        
        if response.status_code == 401:
            print("Error: Invalid API token.", file=sys.stderr)
            sys.exit(1)
        
        if response.status_code == 402:
            print("Error: Apify quota exceeded. Check your billing:", file=sys.stderr)
            print("https://console.apify.com/billing", file=sys.stderr)
            sys.exit(1)
        
        response.raise_for_status()
        run_data = response.json()["data"]
        run_id = run_data["id"]
        
    except requests.exceptions.RequestException as e:
        print(f"Error starting Apify actor: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Wait for completion
    status_url = f"{APIFY_API_BASE}/actor-runs/{run_id}"
    max_wait = 180  # seconds (tweets can take longer)
    start_time = time.time()
    
    while time.time() - start_time < max_wait:
        try:
            response = requests.get(
                status_url,
                headers={"Authorization": f"Bearer {api_token}"},
                timeout=10
            )
            response.raise_for_status()
            status_data = response.json()["data"]
            status = status_data["status"]
            
            if status == "SUCCEEDED":
                break
            elif status in ("FAILED", "ABORTED", "TIMED-OUT"):
                print(f"Error: Apify actor {status.lower()}.", file=sys.stderr)
                sys.exit(1)
            
            time.sleep(3)
            
        except requests.exceptions.RequestException as e:
            print(f"Error checking status: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Error: Timeout waiting for Apify actor.", file=sys.stderr)
        sys.exit(1)
    
    # Get results from dataset
    dataset_id = status_data["defaultDatasetId"]
    dataset_url = f"{APIFY_API_BASE}/datasets/{dataset_id}/items"
    
    try:
        response = requests.get(
            dataset_url,
            headers={"Authorization": f"Bearer {api_token}"},
            timeout=30
        )
        response.raise_for_status()
        results = response.json()
        
        return results
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching results: {e}", file=sys.stderr)
        sys.exit(1)


def search_tweets(query, max_results, api_token, use_cache):
    """Search for tweets by query."""
    query = sanitize_query(query)
    if not query:
        print("Error: Empty search query.", file=sys.stderr)
        sys.exit(1)
    
    # Check cache
    if use_cache:
        cached = load_from_cache('search', query)
        if cached:
            print(f"[cached] Search results for: {query}", file=sys.stderr)
            return cached, True
    
    print(f"Searching tweets for: {query}", file=sys.stderr)
    
    input_data = {
        "searchTerms": [query],
        "maxItems": max_results,
    }
    
    results = run_apify_actor(input_data, api_token)
    
    # Format results
    formatted = format_results('search', query, results)
    
    # Save to cache
    if use_cache:
        save_to_cache('search', query, formatted)
    
    return formatted, False


def get_user_tweets(username, max_results, api_token, use_cache):
    """Get tweets from a specific user."""
    username = sanitize_username(username)
    if not username:
        print("Error: Invalid username.", file=sys.stderr)
        sys.exit(1)
    
    # Check cache
    if use_cache:
        cached = load_from_cache('user', username)
        if cached:
            print(f"[cached] Tweets from: @{username}", file=sys.stderr)
            return cached, True
    
    print(f"Fetching tweets from: @{username}", file=sys.stderr)
    
    input_data = {
        "startUrls": [{"url": f"https://x.com/{username}"}],
        "maxItems": max_results,
    }
    
    results = run_apify_actor(input_data, api_token)
    
    # Format results
    formatted = format_results('user', username, results)
    
    # Save to cache
    if use_cache:
        save_to_cache('user', username, formatted)
    
    return formatted, False


def get_tweet_by_url(url, api_token, use_cache):
    """Get a specific tweet and its replies by URL."""
    tweet_id = extract_tweet_id(url)
    if not tweet_id:
        print(f"Error: Could not extract tweet ID from: {url}", file=sys.stderr)
        sys.exit(1)
    
    # Check cache
    if use_cache:
        cached = load_from_cache('url', tweet_id)
        if cached:
            print(f"[cached] Tweet: {tweet_id}", file=sys.stderr)
            return cached, True
    
    print(f"Fetching tweet: {tweet_id}", file=sys.stderr)
    
    # Construct full URL if needed
    if not url.startswith('http'):
        url = f"https://x.com/i/status/{tweet_id}"
    
    input_data = {
        "startUrls": [{"url": url}],
        "maxItems": 50,  # Include replies when available
    }
    
    results = run_apify_actor(input_data, api_token)
    
    # Format results
    formatted = format_results('url', url, results)
    
    # Save to cache
    if use_cache:
        save_to_cache('url', tweet_id, formatted)
    
    return formatted, False


def format_results(mode, identifier, raw_results):
    """Format raw Apify results into standardized output."""
    tweets = []
    
    for item in raw_results:
        screen_name = item.get('user', {}).get('screen_name', '')
        tweet_id = item.get('id_str', item.get('id', ''))
        tweet = {
            'id': tweet_id,
            'text': item.get('text', item.get('full_text', '')),
            'author': screen_name,
            'author_name': item.get('user', {}).get('name', ''),
            'created_at': item.get('created_at', item.get('createdAt', '')),
            'likes': item.get('favorite_count', item.get('likeCount', 0)),
            'retweets': 0,
            'replies': item.get('conversation_count', item.get('replyCount', 0)),
            'url': item.get('url', ''),
        }
        
        # Build URL if not present
        if not tweet['url'] and tweet['author'] and tweet['id']:
            tweet['url'] = f"https://x.com/{tweet['author']}/status/{tweet['id']}"
        
        tweets.append(tweet)
    
    return {
        'query': identifier,
        'mode': mode,
        'fetched_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        'count': len(tweets),
        'tweets': tweets,
    }


def format_output_json(data):
    """Format data as JSON string."""
    return json.dumps(data, indent=2, ensure_ascii=False)


def format_output_summary(data):
    """Format data as human-readable summary."""
    lines = []
    
    mode_labels = {
        'search': 'Search Results',
        'user': 'User Tweets',
        'url': 'Tweet Details',
    }
    
    lines.append(f"=== X/Twitter {mode_labels.get(data['mode'], 'Results')} ===")
    lines.append(f"Query: {data['query']}")
    lines.append(f"Fetched: {data['fetched_at']}")
    lines.append(f"Results: {data['count']} tweets")
    lines.append("")
    
    for tweet in data['tweets']:
        lines.append("---")
        lines.append(f"@{tweet['author']} ({tweet['author_name']})")
        lines.append(f"{tweet['created_at']}")
        lines.append(tweet['text'])
        lines.append(f"[Likes: {tweet['likes']} | RTs: {tweet['retweets']} | Replies: {tweet['replies']}]")
        if tweet['url']:
            lines.append(tweet['url'])
        lines.append("")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Fetch X/Twitter data via Apify API with local caching"
    )
    
    # Mode arguments (mutually exclusive)
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--search", "-s",
        metavar="QUERY",
        help="Search tweets by keywords, hashtags, mentions"
    )
    mode_group.add_argument(
        "--user", "-u",
        metavar="USERNAME",
        help="Get tweets from a specific user"
    )
    mode_group.add_argument(
        "--url",
        metavar="URL",
        help="Get a specific tweet and replies by URL"
    )
    
    # Options
    parser.add_argument(
        "--max-results", "-n",
        type=int,
        default=DEFAULT_MAX_RESULTS,
        help=f"Maximum results to fetch (default: {DEFAULT_MAX_RESULTS})"
    )
    parser.add_argument(
        "--format", "-f",
        choices=["json", "summary"],
        default="json",
        help="Output format (default: json)"
    )
    parser.add_argument(
        "--output", "-o",
        metavar="FILE",
        help="Output file path (default: stdout)"
    )
    
    # Cache options
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Bypass cache (always fetch fresh)"
    )
    parser.add_argument(
        "--clear-cache",
        action="store_true",
        help="Clear all cached results and exit"
    )
    parser.add_argument(
        "--cache-stats",
        action="store_true",
        help="Show cache statistics and exit"
    )
    
    args = parser.parse_args()
    
    # Handle cache management commands (no API token needed)
    if args.clear_cache:
        clear_cache()
        return
    
    if args.cache_stats:
        print_cache_stats()
        return
    
    # Need at least one mode
    if not args.search and not args.user and not args.url:
        parser.print_help()
        print("\nError: Specify --search, --user, or --url", file=sys.stderr)
        sys.exit(1)
    
    # Get API token
    api_token = get_api_token()
    use_cache = not args.no_cache
    
    # Execute based on mode
    if args.search:
        data, from_cache = search_tweets(args.search, args.max_results, api_token, use_cache)
    elif args.user:
        data, from_cache = get_user_tweets(args.user, args.max_results, api_token, use_cache)
    else:  # args.url
        data, from_cache = get_tweet_by_url(args.url, api_token, use_cache)
    
    # Format output
    if args.format == "json":
        output = format_output_json(data)
    else:
        output = format_output_summary(data)
    
    # Write output (path-jailed to script directory for safety)
    if args.output:
        safe_dir = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.abspath(args.output)
        if not out_path.startswith(safe_dir) and not out_path.startswith("/tmp"):
            print(f"Error: output path must be under {safe_dir} or /tmp", file=sys.stderr)
            sys.exit(1)
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Results saved to: {out_path}", file=sys.stderr)
    else:
        print(output)
    
    if not from_cache:
        print("\n[Apify credits used - check https://console.apify.com/billing]", file=sys.stderr)


if __name__ == "__main__":
    main()
```

